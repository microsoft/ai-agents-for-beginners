# Agentidevaheliste suhtlussüsteemide loomine MCP abil

> Selles näites kasutatakse MCP Python SDK versiooni 2.3.0, et demonstreerida Streamable HTTP-d, edenemisteavitusi, kasutajalt lisateabe küsimist ja mälusisest sündmuste poodi. Kliendiseansse ei säilitata protsessi taaskäivitamise korral. Serveri algatatud näidispäringuid ei kasutata; kui server vajab mudeli loodud sisu, ühendage otse mudelipakkujaga.

MCP pakub standardset viisi, kuidas hostid saavad tööriistade ja andmetega ühenduda. See näide keskendub SDK praegustele mustritele, mis puudutavad Streamable HTTP-d, edenemisteavitusi ja kasutajalt lisateabe küsimist. Praegused juhised Agent Frameworkiga integreerimiseks leiate dokumendist [MCP SDK 2.x-i migreerimisjuhend](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Eraldiseisev klient kasutab `ClientSession` et demonstreerida protokollitaseme edenemis- ja lisateabepäringute tagasihelistusi otse. See erineb madala taseme seansi lisamisest Agent Frameworki MCP-tööriistale; raamistiku hallatavate MCP-tööriistade puhul kasutage kõrgtaseme `mcp.Client` elutsüklit, mida kirjeldatakse migreerimisjuhendis.

## Agendi ja/tööriista väärarusaam

Kuna üha rohkem arendajaid uurib agentse käitumisega tööriistu (töötavad kaua, võivad täitmise ajal vajada lisasisendit jne), on levinud väärarusaam, et MCP ei sobi selleks peamiselt seetõttu, et selle tööriistaprimitiivi varasemad näited keskendusid lihtsatele päringu-vastuse mustritele.

MCP tööriistad saavad toetada pikaajalist agentset käitumist, kui host ja server rakendavad asjakohaseid protokollifunktsioone:

- **Voogedastus ja osalised tulemused**: Reaalajas edenemisteavitused täitmise ajal
- **Sündmuste taasesitus**: Server saab toetatud taasühendumisvoogude jaoks pakkuda sündmuste poodi; selle näite pood on mälusisene ega ole püsiv.
- **Püsivus**: Püsivad ressursid saavad vastupidava salvestusruumi toel hoida ülesande olekut üle serveri taaskäivituste.
- **Mitu suhtlusvooru**: Lisateabepäring võimaldab serveril küsida inimeselt sisendit. Mudeli loodud sisu saamiseks kutsuge uute serveri algatatud näidispäringu integratsioonide asemel otse teenusepakkujat.

Neid funktsioone saab kombineerida, et võimaldada keerukaid agentseid ja mitme agendiga rakendusi, mis kõik juurutatakse MCP-protokollil.

Viitamise hõlbustamiseks nimetame agendiks „tööriista“, mis on MCP-serveris saadaval. See eeldab hostrakendust, mis rakendab MCP-klienti, loob MCP-serveriga seansi ja saab agenti kutsuda.

## Mis muudab MCP-tööriista „agentseks“?

Enne teostuse juurde asumist selgitame välja, milliseid taristuvõimalusi on vaja pikaajaliste agentide toetamiseks.

> Määratleme agendi üksusena, mis suudab pikema aja jooksul autonoomselt tegutseda ja tulla toime keerukate ülesannetega, mis võivad nõuda mitut suhtlusvooru või reaalajas tagasiside põhjal tehtavaid muudatusi.

### 1. Voogedastus ja osalised tulemused

Traditsioonilised päringu-vastuse mustrid ei sobi pikaajaliste ülesannete jaoks. Agendid peavad pakkuma järgmist:

- Reaalajas edenemisteavitused
- Vahetulemused

**MCP tugi**: Ressursi uuendamise teavitused võimaldavad voogedastada osalisi tulemusi, kuid konfliktide vältimiseks JSON-RPC 1:1 päringu/ja vastuse mudeliga tuleb seda hoolikalt kavandada.

| Funktsioon                    | Kasutusjuht                                                                                                                                                                       | MCP tugi                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Reaalajas edenemisteavitused | Kasutaja palub koodibaasi migreerida. Agent voogedastab edenemise: „10% – sõltuvuste analüüsimine... 25% – TypeScripti failide teisendamine... 50% – importide uuendamine...“          | ✅ Edenemisteavitused                                                                  |
| Osalised tulemused            | „Raamatu loomise“ ülesanne voogedastab osalisi tulemusi, näiteks 1) Süžee ülevaade, 2) peatükkide loend, 3) iga valminud peatükk. Host saab igas etapis tulemust kontrollida, tühistada või suunda muuta. | ✅ Teavitusi saab „laiendada“, et lisada osalisi tulemusi; vaadake ettepanekuid PR-ides 383 ja 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Joonis 1:</strong> Joonisel on kujutatud, kuidas MCP-agent voogedastab pikaajalise ülesande ajal hostrakendusele reaalajas edenemisteavitusi ja osalisi tulemusi, võimaldades kasutajal täitmist reaalajas jälgida.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Start long task
    Host->>Server: Call agent_tool()

    loop Progress Updates
        Server-->>Host: Progress + partial results
        Host-->>User: Stream updates
    end

    Server-->>Host: ✅ Final result
    Host-->>User: Complete
```

### 2. Jätkatavus

Agendid peavad võrgukatkestustega sujuvalt toime tulema:

- Ühendu uuesti pärast (kliendi) ühenduse katkemist
- Jätka sealt, kus pooleli jäi (sõnumi uuesti edastamine)

**MCP tugi**: Streamable HTTP saab salvestatud sündmusi taasesitada, kui server pakub sündmuste poodi. Selle hoidla `SimpleEventStore` on mälusisene, seega kaob selle sisu serveri seiskamisel. Siinsed SDK 2.x-i klientide näited käsitlevad aktiivseid ühendusi; neis ei säilitata kliendi seansi ID-sid ega jätkata kliendi protsessi pärast taaskäivitamist.

| Funktsioon      | Kasutusjuht                                                                                                                                                   | MCP tugi                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Sündmuste taasesitus | Klient loob ühenduse uuesti ajal, mil server töötab, ja küsib sündmusi pärast salvestatud sündmuse ID-d. | ✅ Streamable HTTP saab sündmusi taasesitada, kui sündmuste pood on seadistatud; selles näites kasutatakse mälusisest salvestust. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Joonis 2:</strong> Joonisel on kujutatud serveripoolset sündmuste taasesituse mustrit. Näite mälusisene pood ei säili serveri taaskäivitamisel ning klient ei säilita seansi olekut.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant Store as Event Store

    User->>Host: Start task
    Host->>Server: Call tool [session: abc123]
    Server->>Store: Save events

    Note over Host,Server: 💥 Connection lost

    Host->>Server: Reconnect [session: abc123]
    Store-->>Server: Replay events
    Server-->>Host: Catch up + continue
    Host-->>User: ✅ Complete
```

### 3. Püsivus

Pikaajalised agendid vajavad püsivat olekut:

- Tulemused säilivad serveri taaskäivitamisel
- Olekut saab hankida kõrvalt
- Edenemise jälgimine seansside vahel

**MCP tugi**: MCP toetab nüüd tööriistakutsete tagastustüübina ressursilinki. Praegu on üks võimalik muster kavandada tööriist, mis loob ressursi ja tagastab kohe ressursilingi. Tööriist saab taustal ülesandega edasi tegeleda ja ressurssi uuendada. Klient võib omakorda ressursi olekut küsitleda, et saada osalisi või täielikke tulemusi (serveri pakutavate ressursiuuenduste põhjal) või tellida ressursi uuendamise teavitusi.

Üks piirang on see, et ressursside küsitlemine või uuenduste tellimine võib kulutada ressursse ning suure koormuse korral tagajärgi põhjustada. Kogukonnas on avatud ettepanek, (sealhulgas #992) võimaluse uurimine lisada veebikonksud või päästikud, mille abil server saab klienti teavitada/hostrakendust uuendustest.

| Funktsioon    | Kasutusjuht                                                                                                                                        | MCP tugi                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Püsivus | Server jookseb andmete migreerimise ajal kokku. Tulemused ja edenemine säilivad taaskäivitamisel; klient saab olekut kontrollida ja püsivast ressursist jätkata. | ✅ Püsiva salvestusruumi ja olekuteavitustega ressursilingid |

Praegu on levinud muster kavandada tööriist, mis loob ressursi ja tagastab kohe ressursilingi. Tööriist saab ülesandega taustal tegeleda, saata edenemisena toimivaid ressursiteavitusi või lisada osalisi tulemusi ning vajaduse korral ressursi sisu uuendada.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Joonis 3:</strong> Joonisel on näidatud, kuidas MCP-agendid kasutavad püsivaid ressursse ja olekuteavitusi, et tagada pikaajaliste ülesannete säilimine serveri taaskäivitamisel ning võimaldada klientidel edenemist kontrollida ja tulemusi hankida ka pärast tõrkeid.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant DB as Persistent Storage

    User->>Host: Start task
    Host->>Server: Call tool
    Server->>DB: Create resource + updates
    Server-->>Host: 🔗 Resource link

    Note over Server: 💥 Server restart

    User->>Host: Check status
    Host->>Server: Get resource
    Server->>DB: Load state
    Server-->>Host: Current progress
    Server->>DB: Complete + notify
    Host-->>User: ✅ Complete
```

### 4. Mitmevooruline suhtlus

Agendid vajavad sageli täitmise ajal lisasisendit:

- Inimese täpsustus või heakskiit
- Tehisintellekti abi keerukate otsuste tegemisel
- Parameetrite dünaamiline kohandamine

**MCP tugi**: Lisateabepäring toetab inimese sisendit. Agent Frameworki migreerimisjuhendis ei soovitata enam uusi serveri algatatud näidispäringu integratsioone; tehisintellekti loodud sisu vajaduse korral kutsuge serverist otse mudelipakkujat.

| Funktsioon                 | Kasutusjuht                                                                                                                                     | MCP tugi                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Mitmevooruline suhtlus | Reisi broneerimise agent küsib enne broneeringu sooritamist kasutajalt hinna kinnitust. | ✅ Lisateabepäring inimese sisendi saamiseks |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Joonis 4:</strong> Joonisel on kujutatud, kuidas MCP-server saab täitmise ajal inimeselt sisendit küsida; mudeli väljakutsete eest vastutab rakenduse/pakkuja.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Book flight
    Host->>Server: Call travel_agent

    Server->>Host: Elicitation: "Confirm $500?"
    Note over Host: Elicitation callback (if available)
    Host->>User: 💰 Confirm price?
    User->>Host: "Yes"
    Host->>Server: Confirmed

    Server->>Host: ✅ Flight booked
```

## Pikaajaliste agentide rakendamine MCP-s – koodi ülevaade

Selles näites kasutatakse MCP Python SDK versiooni 2.3.0 koos Streamable HTTP-ga. Näide demonstreerib edenemisteavitusi ja lisateabepäringuid; server sisaldab sündmuste taasesituse illustreerimiseks ka mälusisest sündmuste poodi. Interaktiivne klient ei säilita seansi ID-sid ega jätka pärast protsessi taaskäivitamist.

Täpsemalt rakendame serveri, millel on kaks peamist agenditööriista:

- **Reisiagent** - Simuleerib reiside broneerimise teenust, mis küsib lisateabepäringu kaudu hinna kinnitust
- **Uurimisagent** - Simuleerib uurimistöövoogu ja annab teada, et ei päri allikaid ega mudelit

Mõlemad tööriistad demonstreerivad edenemisteavitusi. Reisitööriist küsib lisaks lisateabepäringu kaudu inimeselt kinnitust. Uurimistööriist väldib teadlikult serveri algatatud näidispäringuid; päriskeskkonna serverid peaksid kutsuma otse oma mudelipakkujat.

### Rakenduse põhimõisted

Järgmistes jaotistes tutvustatakse serveripoolset agendi rakendust ja kliendipoolset hosti käsitlust iga võimaluse korral:

#### Voogedastus ja edenemisteavitused – ülesande olek reaalajas

Voogedastus võimaldab agentidel pikaajaliste ülesannete ajal reaalajas edenemisteavitusi pakkuda, hoides kasutajaid kursis ülesande oleku ja vahetulemustega.

**Serveri rakendus (agent saadab edenemisteavitusi):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Kliendi rakendus (host võtab edenemisteavitusi vastu):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Lisateabepäring – kasutajalt sisendi küsimine

Lisateabepäring võimaldab agentidel täitmise ajal kasutajalt sisendit küsida. See on pikaajaliste ülesannete korral oluline kinnituste, täpsustuste ja heakskiitude saamiseks.

**Serveri rakendus (agent küsib kinnitust):**

```python
# From server/server.py - Travel agent requesting price confirmation
elicit_result = await ctx.elicit(
    message=f"Please confirm the estimated price of $1200 for your trip to {destination}",
    schema=PriceConfirmationSchema,
)

if elicit_result.action == "accept":
    # Continue with booking
    logger.info("User confirmed price: %s", elicit_result.data)
elif elicit_result.action == "decline":
    # Cancel the booking
    booking_cancelled = True
```

**Kliendi rakendus (host pakub lisateabepäringu tagasihelistusfunktsiooni):**

```python
# From client/client.py - Client handling elicitation requests
async def elicitation_callback(context, params):
    console.print(f"💬 Server is asking for confirmation:")
    console.print(f"   {params.message}")

    response = console.input("Do you accept? (y/n): ").strip().lower()

    if response in ['y', 'yes']:
        return types.ElicitResult(
            action="accept",
            content={"confirm": True, "notes": "Confirmed by user"}
        )
    else:
        return types.ElicitResult(action="decline")

# Register the callback when creating the session
async with ClientSession(
    read_stream, write_stream,
    elicitation_callback=elicitation_callback
) as session:
```

#### Mudeli väljakutsed

Selle näite uurimistööriist on protokolli demonstratsioon, mitte tehisintellekti kasutav uurija: see simuleerib edenemist ja annab selgesõnaliselt teada, et ei pärinud allikaid ega mudelit. Kui server vajab mudeli loodud sisu, kutsuge otse selle seadistatud teenusepakkujat. Praegune Agent Frameworki migreerimisjuhend ei soovita enam uusi serveri algatatud MCP näidispäringu integratsioone.

#### Sündmuste taasesitus sündmuste poe abil

Server edastab `EventStore` objekti `MCPServer.streamable_http_app` et transport saaks salvestatud sündmusi taasesitada. `SimpleEventStore` on mälusisene ja säilib ainult serveriprotsessi tööaja jooksul. Selle näite SDK 2.x-i kliendid ei säilita seansi ID-sid ega jätka pärast kliendiprotsessi taaskäivitamist.

**Sündmuste poe rakendus (server hoiab seansi olekut):**

```python
# From server/event_store.py - Simple in-memory event store
class SimpleEventStore(EventStore):
    def __init__(self):
        self._events: list[tuple[StreamId, EventId, JSONRPCMessage]] = []
        self._event_id_counter = 0

    async def store_event(self, stream_id: StreamId, message: JSONRPCMessage) -> EventId:
        """Store an event and return its ID."""
        self._event_id_counter += 1
        event_id = str(self._event_id_counter)
        self._events.append((stream_id, event_id, message))
        return event_id

    async def replay_events_after(self, last_event_id: EventId, send_callback: EventCallback) -> StreamId | None:
        """Replay events after the specified ID for resumption."""
        start_index = None
        stream_id = None
        for index, (event_stream_id, event_id, _) in enumerate(self._events):
            if event_id == last_event_id:
                start_index = index + 1
                stream_id = event_stream_id
                break

        if start_index is None:
            return None

        # Replay only later events from the session's original stream.
        for event_stream_id, event_id, message in self._events[start_index:]:
            if event_stream_id != stream_id:
                continue
            await send_callback(EventMessage(message, event_id))

        return stream_id

# From server/server.py - Passing the event store to MCPServer
def create_server_app(event_store: EventStore | None = None) -> Starlette:
    server = ResumableServer()
    return server.streamable_http_app(
        event_store=event_store,
        json_response=False,
        transport_security=security_settings,
    )

# Usage: Initialize with event store
event_store = SimpleEventStore()
app = create_server_app(event_store)
```

Hostrakendus saab uuesti ühenduse luua ja taasesitust küsida, kui tal on vajalik transpordiolek alles. See näide ei rakenda teadlikult kliendipoolse oleku püsivat salvestamist; pärisrakendused peaksid kasutama praegust SDK elutsüklit ja püsivat ülesannete salvestusruumi, mitte kopeerima aegunud tokenifaili mustrit.

### Koodi ülesehitus

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Joonis 5:</strong> MCP-põhise agendisüsteemi arhitektuur
</div>

```mermaid
graph LR
    User([User]) -->|"Task"| Host["Host<br/>(MCP Client)"]
    Host -->|list tools| Server[MCP Server]
    Server -->|Exposes| AgentsTools[Agents as Tools]
    AgentsTools -->|Task| AgentA[Travel Agent]
    AgentsTools -->|Task| AgentB[Research Agent]

    Host -->|Monitors| StateUpdates[Progress & State Updates]
    Server -->|Publishes| StateUpdates

    class User user;
    class AgentA,AgentB agent;
    class Host,Server,StateUpdates core;
```

**Põhifailid:**

- **`server/server.py`** - MCP-server reisi kinnitamise, simuleeritud uurimistöö, edenemisteavituste ja valikulise sündmuste salvestamisega
- **`client/client.py`** - Interaktiivne MCP SDK 2.x-i klient praeguste Streamable HTTP, edenemise ja lisateabepäringu API-dega
- **`client/long_running_client.py`** - Mitteinteraktiivne edenemisteavituste demo
- **`server/event_store.py`** - Mälusisese ja SQLite'i sündmuste poe teostused

## MCP mitme agendiga suhtluse laiendamine

Ülaltoodud teostust saab laiendada mitme agendiga süsteemideks, suurendades hostrakenduse nutikust ja ulatust:

- **Nutikas ülesannete jaotamine**: Host analüüsib keerukaid kasutajapäringuid ja jagab need eri spetsialiseerunud agentide alamülesanneteks
- **Mitme serveri koordineerimine**: Host hoiab ühendusi mitme MCP-serveriga, millest igaüks pakub erinevaid agendivõimalusi
- **Ülesannete oleku haldamine**: Host jälgib mitme samaaegse agendiülesande edenemist ning haldab sõltuvusi ja järjestust
- **Tõrketaluvus ja korduskatsed**: Host haldab tõrkeid, rakendab korduskatsete loogikat ja suunab ülesanded ümber, kui agendid pole saadaval
- **Tulemuste süntees**: Host ühendab mitme agendi väljundid sidusateks lõpptulemusteks

Host areneb lihtsast kliendist intelligentseks orkestreerijaks, kes koordineerib hajutatud agentide võimalusi, säilitades samal ajal sama MCP-protokolli aluse.

## Kokkuvõte

MCP-tööriistad saavad kuvada edenemist ja küsida kasutajalt sisendit, võtmata üle hosti vastutust mudelipakkuja eest. Hoidke kliendi/ja serveri olek selgesõnalisena ning kasutage püsivat salvestusruumi, kui ülesanne peab protsessi taaskäivitamise üle elama.

## Alustamine

Kas olete valmis looma oma agentidevahelise süsteemi? Järgige neid samme:

### 1. Käivitage demo

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Interaktiivses režiimis saadaolevad käsud:**

- `travel_agent` - Broneerige reis, kinnitades hinna lisateabepäringu kaudu
- `research_agent` - Simuleerige uurimistöövoogu (allikaid ega mudelit ei pärita)
- `list` - Kuvage kõik saadaolevad tööriistad
- `help` - Kuvage üksikasjalik käsuabi
- `quit` - Sulgege klient

Käivitage lühike edenemisdemo teises terminalis järgmise käsuga:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Mälusisene sündmuste pood läheb serveri seiskamisel kaotsi. Näide ei jätka kliendi tööd pärast protsessi taaskäivitamist.

### 2. Uurige ja laiendage

- **Tutvuge näidetega**: Vaadake seda [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Liituge kogukonnaga**: Osalege GitHubis MCP-teemalistes aruteludes
- **Katsetage**: Alustage lihtsast tööriistast ning lisage edenemisteavitused, lisateabepäring ja mitme agendi koordineerimine

See näitab, kuidas MCP võimaldab intelligentsetel agentidel toimida, säilitades samal ajal tööriistapõhise lihtsuse.

Üldiselt areneb MCP-protokolli spetsifikatsioon kiiresti; lugejal soovitatakse kõige värskemate uuenduste saamiseks tutvuda ametliku dokumentatsiooni veebisaidiga - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->