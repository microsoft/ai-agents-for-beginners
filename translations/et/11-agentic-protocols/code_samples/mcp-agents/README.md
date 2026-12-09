# MCP-ga agentidevahelise suhtluse süsteemide loomine

> Selles näites kasutatakse MCP Python SDK-d 2.3.0, et tutvustada Streamable HTTP-d, edenemisteavitusi, inimese sisendi küsimist ja mälusisest sündmuste salvestit. Kliendisessioone ei säilitata protsessi taaskäivitamise korral. Serveri algatatud näidiste võtmist ei kasutata; kui server vajab mudeli loodud sisu, ühendage mudelipakkuja otse.

MCP pakub standardset viisi hostide ühendamiseks tööriistade ja andmetega. See näidis keskendub praegustele SDK mustritele Streamable HTTP, edenemisteavituste ja sisendi küsimise jaoks. Agent Frameworki praeguste integreerimisjuhiste kohta vaadake [MCP SDK 2.x migratsioonijuhendit](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Eraldiseisev klient kasutab `ClientSession`, et tutvustada otse protokollitaseme edenemise ja sisendi küsimise tagasihelistusfunktsioone. See erineb madala taseme sessiooni sisestamisest Agent Frameworki MCP-tööriista; raamistiku hallatavate MCP-tööriistade puhul kasutage migratsioonijuhendis kirjeldatud kõrgetasemelist elutsüklit `mcp.Client`.

## Väärarusaam agendi ja tööriista kohta

Kui üha rohkem arendajaid uurib agentsete käitumisviisidega tööriistu (töötavad pikka aega, võivad töö käigus vajada lisasisendit jne), on levinud väärarusaam, et MCP ei sobi selleks peamiselt seetõttu, et tööriistade primitiivi varased näited keskendusid lihtsatele päringu-vastuse mustritele.

MCP tööriistad saavad toetada pikaajalist agentset käitumist, kui host ja server rakendavad asjakohaseid protokollifunktsioone:

- **Voogedastus ja osalised tulemused**: Reaalajas edenemisteavitused käivitamise ajal
- **Sündmuste taasesitus**: Server saab toetatud taasühendumise töövoogude jaoks pakkuda sündmuste salvestit; selle näidise salvesti on mälusisene ega ole püsiv.
- **Püsivus**: Püsivad ressursid saavad hoida ülesande olekut serveri taaskäivituste ajal, kui nende aluseks on püsisalvestus.
- **Mitme vooruga suhtlus**: Sisendi küsimine võimaldab serveril küsida inimeselt sisendit. Mudeli loodud sisu saamiseks kutsuge otse pakkujat, selle asemel et alustada uusi serveri algatatud näidiste võtmise integratsioone.

Neid funktsioone saab kombineerida, et võimaldada keerukaid agentseid ja mitme agendiga rakendusi, mis kõik on juurutatud MCP-protokolli abil.

Viitamise hõlbustamiseks nimetame agendiks MCP-serveris saadaolevat „tööriista“. See eeldab hostrakenduse olemasolu, mis rakendab MCP-klienti, loob MCP-serveriga seansi ja saab agenti kutsuda.

## Mis muudab MCP tööriista „agentseks“?

Enne rakendusse süvenemist selgitame välja, milliseid taristuvõimalusi on vaja pikaajaliselt töötavate agentide toetamiseks.

> Defineerime agendi üksusena, mis suudab pikema aja jooksul autonoomselt tegutseda ning täita keerukaid ülesandeid, mis võivad nõuda mitut suhtlusvooru või reaalajas tagasisidel põhinevaid muudatusi.

### 1. Voogedastus ja osalised tulemused

Traditsioonilised päringu-vastuse mustrid ei sobi pikaajaliste ülesannete jaoks. Agendid peavad pakkuma:

- Reaalajas edenemisteavitusi
- Vahetulemusi

**MCP tugi**: Ressursi värskendamise teavitused võimaldavad voogedastada osalisi tulemusi, kuid see nõuab hoolikat kavandamist, et vältida konflikte JSON-RPC 1:1 päringu/vastuse mudeliga.

| Funktsioon                  | Kasutusjuht                                                                                                                                                                       | MCP tugi                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Reaalajas edenemisteavitused | Kasutaja palub koodibaasi migreerida. Agent voogedastab edenemist: „10% – sõltuvuste analüüsimine... 25% – TypeScripti failide teisendamine... 50% – importide värskendamine...“ | ✅ Edenemisteavitused                                                                  |
| Osalised tulemused            | „Raamatu loomise“ ülesanne voogedastab osalisi tulemusi, nt 1) loo kaarjoone ülevaade, 2) peatükkide loend, 3) iga valminud peatükk. Host saab igas etapis tulemusi kontrollida, tühistada või suunda muuta. | ✅ Teavitusi saab „laiendada“, et need sisaldaksid osalisi tulemusi; vaadake PR-ide 383 ja 776 ettepanekuid |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Joonis 1:</strong> Diagramm näitab, kuidas MCP-agent voogedastab pikaajalise ülesande ajal hostrakendusele reaalajas edenemisteavitusi ja osalisi tulemusi, võimaldades kasutajal käivitamist reaalajas jälgida.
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

Agendid peavad võrgukatkestustega toime tulema:

- Taasühendumine pärast (kliendi) ühenduse katkemist
- Jätkamine sealt, kus pooleli jäädi (sõnumite uuesti edastamine)

**MCP tugi**: Streamable HTTP saab salvestatud sündmusi taasesitada, kui server pakub sündmuste salvestit. Selle hoidla `SimpleEventStore` on mälusisene, seega lähevad selle andmed serveri seiskamisel kaotsi. Siinsed SDK 2.x kliendinäited käsitlevad aktiivseid ühendusi; need ei säilita kliendi seansi ID-sid ega jätka kliendiprotsessi tööd pärast taaskäivitamist.

| Funktsioon      | Kasutusjuht                                                                                                                                                   | MCP tugi                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Sündmuste taasesitus | Klient loob ühenduse uuesti ajal, mil server veel töötab, ja küsib sündmusi pärast salvestatud sündmuse ID-d. | ✅ Streamable HTTP saab sündmusi taasesitada, kui sündmuste salvesti on seadistatud; selles näidises kasutatakse mälusisest salvestust. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Joonis 2:</strong> Diagramm näitab serveripoolset sündmuste taasesituse mustrit. Näidise mälusisene salvesti ei säili serveri taaskäivitamisel ning selle klient ei säilita seansi olekut.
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

Pikaajaliselt töötavad agendid vajavad püsivat olekut:

- Tulemused säilivad serveri taaskäivitamisel
- Oleku saab hankida kõrvalkanali kaudu
- Edenemise jälgimine seansside üleselt

**MCP tugi**: MCP toetab nüüd tööriistakutsete jaoks ressursilingi tagastustüüpi. Praegu on üheks võimalikuks mustriks kavandada tööriist, mis loob ressursi ja tagastab kohe ressursilingi. Tööriist saab taustal ülesandega jätkata ja ressurssi värskendada. Klient saab omakorda valida, kas küsida selle ressursi olekut osaliste või täielike tulemuste saamiseks (olenevalt sellest, milliseid ressursivärskendusi server pakub) või tellida ressursi värskendamise teavitused.

Üks piirang on see, et ressursside küsitlemine või värskenduste tellimine võib kulutada ressursse, mis võib suure koormuse korral probleeme tekitada. Kogukonnas on pooleli ettepanek (sealhulgas #992), milles uuritakse võimalust lisada veebikonksud või päästikud, mida server saab kasutada kliendi/hostrakenduse värskendustest teavitamiseks.

| Funktsioon    | Kasutusjuht                                                                                                                                        | MCP tugi                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Püsivus | Server jookseb andmete migreerimise ajal kokku. Tulemused ja edenemine säilivad taaskäivitamisel, klient saab olekut kontrollida ja jätkata püsiva ressursi abil. | ✅ Püsiva salvestuse ja olekuteavitustega ressursilingid |

Tänapäeval on levinud muster kavandada tööriist, mis loob ressursi ja tagastab kohe ressursilingi. Tööriist saab ülesandega taustal tegeleda, saata ressursiteavitusi, mis annavad edenemisest teada või sisaldavad osalisi tulemusi, ning vajaduse korral ressursi sisu värskendada.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Joonis 3:</strong> Diagramm näitab, kuidas MCP-agendid kasutavad püsivaid ressursse ja olekuteavitusi, et pikaajalised ülesanded säiliksid serveri taaskäivitamisel. Nii saavad kliendid edenemist kontrollida ja tulemusi hankida ka pärast tõrkeid.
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

### 4. Mitme vooruga suhtlus

Agendid vajavad töö käigus sageli lisasisendit:

- Inimese täpsustus või heakskiit
- Tehisintellekti abi keerukate otsuste tegemisel
- Parameetrite dünaamiline kohandamine

**MCP tugi**: Sisendi küsimine võimaldab küsida inimeselt sisendit. Agent Frameworki migratsioonijuhend ei soovita uusi serveri algatatud näidiste võtmise integratsioone; kui tehisintellekti loodud sisu on vajalik, kutsuge mudelipakkujat otse serverist.

| Funktsioon                 | Kasutusjuht                                                                                                                                     | MCP tugi                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Mitme vooruga suhtlus | Reisibroneeringu agent küsib kasutajalt hinna kinnitust enne broneeringutehingu lõpuleviimist. | ✅ Inimeselt sisendi küsimine |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Joonis 4:</strong> Diagramm kujutab, kuidas MCP-server saab töö käigus inimeselt sisendit küsida; mudelikutsed jäävad rakenduse/pakkuja vastutusalasse.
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

## MCP pikaajaliselt töötavate agentide rakendamine – koodi ülevaade

Selles näidises kasutatakse MCP Python SDK-d 2.3.0 ja Streamable HTTP-d. See tutvustab edenemisteavitusi ja sisendi küsimist; server sisaldab ka mälusisest sündmuste salvestit sündmuste taasesituse näitlikustamiseks. Interaktiivne klient ei säilita seansi ID-sid ega jätka tööd pärast protsessi taaskäivitamist.

Täpsemalt rakendame serveri kahe peamise agenditööriistaga:

- **Reisiagent** – simuleerib reisibroneerimisteenust ja küsib sisendi kaudu hinna kinnitust
- **Uurimisagent** – simuleerib uurimistöövoogu ja teatab, et ei päri andmeallikaid ega mudelit

Mõlemad tööriistad näitavad edenemisteavitusi. Reisitööriist küsib sisendi kaudu ka inimeselt kinnitust. Uurimistööriist väldib tahtlikult serveri algatatud näidiste võtmist; tootmiskeskkonna serverid peaksid otse oma mudelipakkujat kutsuma.

### Peamised rakenduskontseptsioonid

Järgmistes jaotistes käsitletakse serveripoolset agendi rakendust ja kliendipoolset hosti käsitlust iga võimaluse jaoks:

#### Voogedastus ja edenemisteavitused – reaalajas ülesande olek

Voogedastus võimaldab agentidel pikaajaliste ülesannete ajal reaalajas edenemisteavitusi saata, hoides kasutajaid kursis ülesande oleku ja vahetulemustega.

**Serveri rakendus (agent saadab edenemisteavitusi):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Kliendi rakendus (host võtab edenemisteavitused vastu):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Sisendi küsimine – kasutajalt sisendi küsimine

Sisendi küsimine võimaldab agentidel töö käigus kasutajalt sisendit küsida. See on pikaajaliste ülesannete ajal hädavajalik kinnituste, täpsustuste või heakskiitude saamiseks.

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

**Kliendi rakendus (host pakub sisendi küsimise tagasihelistusfunktsiooni):**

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

#### Mudelikutsed

Selle näidise uurimistööriist on protokolli tutvustav näidis, mitte tehisintellektiga uurija: see simuleerib edenemist ja teatab sõnaselgelt, et ei pärinud andmeallikaid ega mudelit. Kui server vajab mudeli loodud sisu, kutsuge otse selle seadistatud pakkujat. Agent Frameworki praegune migratsioonijuhend ei soovita uusi serveri algatatud MCP näidiste võtmise integratsioone.

#### Sündmuste taasesitus sündmuste salvesti abil

Server edastab `EventStore` funktsioonile `MCPServer.streamable_http_app`, et transport saaks salvestatud sündmusi taasesitada. `SimpleEventStore` on mälusisene ja säilib ainult serveriprotsessi eluea jooksul. Selle näidise SDK 2.x kliendid ei säilita seansi ID-sid ega jätka tööd pärast kliendiprotsessi taaskäivitamist.

**Sündmuste salvesti rakendus (server hoiab seansi olekut):**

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

Hostrakendus saab uuesti ühenduda ja taasesitust küsida, kui säilitab vajaliku transpordi oleku. See näidis ei rakenda tahtlikult kliendipoolset oleku säilitamist; tootmisrakendused peaksid kasutama praegust SDK elutsüklit ja püsivat ülesannete salvestit, mitte kopeerima pärandina kasutatavat loa-faili mustrit.

### Koodi korraldus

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

- **`server/server.py`** – MCP-server reisi kinnitamise, simuleeritud uurimise, edenemisteavituste ja valikulise sündmuste salvestusega
- **`client/client.py`** – interaktiivne MCP SDK 2.x klient praeguste Streamable HTTP, edenemise ja sisendi küsimise API-dega
- **`client/long_running_client.py`** – mitteinteraktiivne edenemisteavituste näidis
- **`server/event_store.py`** – mälusisese ja SQLite’i sündmuste salvesti teostused

## MCP-põhise mitme agendiga suhtluse laiendamine

Eespool kirjeldatud rakendust saab laiendada mitme agendiga süsteemideks, täiustades hostrakenduse nutikust ja ulatust:

- **Arukas ülesannete jaotamine**: Host analüüsib keerukaid kasutajapäringuid ja jagab need eri spetsialiseeritud agentide vahel alamülesanneteks
- **Mitme serveri koordineerimine**: Host hoiab ühendusi mitme MCP-serveriga, millest igaüks pakub eri agendivõimalusi
- **Ülesande oleku haldamine**: Host jälgib edenemist mitme samaaegse agendiülesande puhul ning käsitleb sõltuvusi ja järjestamist
- **Tõrketaluvus ja korduskatsed**: Host haldab tõrkeid, rakendab korduskatsete loogikat ja suunab ülesandeid ümber, kui agendid pole saadaval
- **Tulemuste süntees**: Host ühendab mitme agendi väljundid sidusateks lõpptulemusteks

Host areneb lihtsast kliendist arukaks orkestreerijaks, koordineerides hajutatud agendivõimalusi, säilitades samal ajal sama MCP-protokolli aluse.

## Kokkuvõte

MCP tööriistad saavad edenemisest teada anda ja kasutajalt sisendit küsida, võtmata üle hosti vastutust mudelipakkuja eest. Hoidke kliendi/serveri olek selgesõnalisena ning kasutage püsisalvestust, kui ülesanne peab protsessi taaskäivitamise üle elama.

## Alustamine

Kas olete valmis looma oma agentidevahelise süsteemi? Järgige neid samme:

### 1. Käivitage näidis

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Interaktiivses režiimis saadaolevad käsud:**

- `travel_agent` – broneeri reis ja küsi sisendi kaudu hinna kinnitust
- `research_agent` – simuleeri uurimistöövoogu (andmeallikaid ega mudelit ei pärita)
- `list` – kuva kõik saadaolevad tööriistad
- `help` – kuva üksikasjalik käskude abi
- `quit` – välju kliendist

Käivitage lühike edenemise näidis teises terminalis käsuga:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Mälusisene sündmuste salvesti läheb serveri seiskamisel kaotsi. Näidis ei jätka kliendi tööd pärast protsessi taaskäivitamist.

### 2. Uurige ja laiendage

- **Tutvuge näidetega**: Vaadake seda [mcp-agentsi](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Liituge kogukonnaga**: Osalege GitHubis MCP-aruteludes
- **Katsetage**: Alustage lihtsa tööriistaga ja lisage edenemisteavitused, sisendi küsimine ning mitme agendi koordineerimine

See näitab, kuidas MCP võimaldab intelligentsete agentide käitumist, säilitades samal ajal tööriistapõhise lihtsuse.

Üldiselt areneb MCP protokolli spetsifikatsioon kiiresti; lugejal soovitatakse kõige uuemate uuenduste saamiseks vaadata ametlikku dokumentatsiooni veebisaiti - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->