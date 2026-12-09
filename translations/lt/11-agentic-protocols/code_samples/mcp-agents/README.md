# Agentų tarpusavio komunikacijos sistemų kūrimas naudojant MCP

> Šiame pavyzdyje naudojamas MCP Python SDK 2.3.0, siekiant pademonstruoti Streamable HTTP, eigos atnaujinimus, žmogaus įvesties užklausas ir atmintyje saugomų įvykių saugyklą. Klientų sesijos neišsaugomos paleidus procesą iš naujo. Serverio inicijuojamas ėminių ėmimas nenaudojamas; kai serveriui reikia modelio sugeneruoto turinio, tiesiogiai prisijunkite prie modelio teikėjo.

MCP suteikia standartinį būdą pagrindinėms programoms prisijungti prie įrankių ir duomenų. Šiame pavyzdyje daugiausia dėmesio skiriama dabartiniams SDK šablonams, skirtiems Streamable HTTP, eigos pranešimams ir įvesties užklausoms. Dabartinių Agent Framework integravimo rekomendacijų ieškokite [MCP SDK 2.x perkėlimo vadove](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Savarankiškas klientas naudoja `ClientSession`, kad tiesiogiai pademonstruotų protokolo lygmens eigos ir įvesties užklausų atgalinio iškvietimo funkcijas. Tai nėra tas pats, kas žemo lygmens sesijos perdavimas Agent Framework MCP įrankiui; sistemai valdomiems MCP įrankiams naudokite perkėlimo vadove aprašytą aukšto lygmens `mcp.Client` gyvavimo ciklą.

## Klaidinga nuomonė apie agentus ir įrankius

Vis daugiau kūrėjų nagrinėjant įrankius, pasižyminčius agentiniu elgesiu (veikiančius ilgą laiką, galinčius vykdymo metu pareikalauti papildomos įvesties ir pan.), dažnai klaidingai manoma, kad MCP netinka visų pirma todėl, jog ankstyvuosiuose jo įrankių primityvų pavyzdžiuose daugiausia dėmesio buvo skiriama paprastiems užklausos ir atsakymo šablonams.

MCP įrankiai gali palaikyti ilgai veikiančių agentų elgseną, jei pagrindinė programa ir serveris įgyvendina atitinkamas protokolo funkcijas:

- **Srautinis perdavimas ir daliniai rezultatai**: vykdymo metu realiuoju laiku pateikiami eigos atnaujinimai
- **Įvykių atkūrimas**: serveris gali pateikti įvykių saugyklą palaikomiems pakartotinio prisijungimo srautams; šiame pavyzdyje naudojama saugykla yra atmintyje ir nėra patvari.
- **Patvarumas**: patvarūs ištekliai gali išsaugoti užduoties būseną po serverio paleidimo iš naujo, jei naudojama patvari saugykla.
- **Keli etapai**: įvesties užklausos leidžia serveriui paprašyti žmogaus įvesties. Modelio sugeneruotam turiniui gauti tiesiogiai iškvieskite teikėją, užuot pradėję naujas serverio inicijuojamo ėminių ėmimo integracijas.

Šias funkcijas galima derinti kuriant sudėtingas agentines ir kelių agentų programas, veikiančias naudojant MCP protokolą.

Toliau agentą vadinsime „įrankiu“, pasiekiamu MCP serveryje. Tai reiškia, kad yra pagrindinė programa, įgyvendinanti MCP klientą, kuris užmezga sesiją su MCP serveriu ir gali iškviesti agentą.

## Kas MCP įrankį paverčia „agentiniu“?

Prieš pradėdami nagrinėti įgyvendinimą, aptarkime, kokios infrastruktūros funkcijos reikalingos ilgai veikiantiems agentams palaikyti.

> Agentą apibrėšime kaip esybę, galinčią savarankiškai veikti ilgą laiką ir atlikti sudėtingas užduotis, kurioms gali prireikti kelių sąveikų arba koregavimų pagal grįžtamąjį ryšį realiuoju laiku.

### 1. Srautinis perdavimas ir daliniai rezultatai

Tradiciniai užklausos ir atsakymo šablonai netinka ilgai trunkančioms užduotims. Agentai turi pateikti:

- Eigos atnaujinimus realiuoju laiku
- Tarpinius rezultatus

**MCP palaikymas**: išteklių atnaujinimo pranešimai leidžia srautiniu būdu perduoti dalinius rezultatus, nors tam reikia kruopštaus projektavimo, kad būtų išvengta konfliktų su JSON-RPC 1:1 užklausos ir atsakymo modeliu.

| Funkcija                    | Naudojimo atvejis                                                                                                                                                                       | MCP palaikymas                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Eigos atnaujinimai realiuoju laiku | Naudotojas pateikia užduotį perkelti kodų bazę. Agentas srautiniu būdu pateikia eigą: „10 % – analizuojamos priklausomybės... 25 % – konvertuojami TypeScript failai... 50 % – atnaujinami importai...“          | ✅ Eigos pranešimai                                                                  |
| Daliniai rezultatai            | Užduoties „Sugeneruoti knygą“ daliniai rezultatai perduodami srautiniu būdu, pvz.: 1) siužeto santrauka, 2) skyrių sąrašas, 3) kiekvienas užbaigtas skyrius. Pagrindinė programa gali bet kuriame etape peržiūrėti, atšaukti arba nukreipti procesą. | ✅ Pranešimus galima „išplėsti“, kad juose būtų dalinių rezultatų; žr. pasiūlymus PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>1 pav.:</strong> Diagramoje pavaizduota, kaip MCP agentas ilgai trunkančios užduoties metu pagrindinei programai srautiniu būdu perduoda eigos atnaujinimus ir dalinius rezultatus realiuoju laiku, kad naudotojas galėtų stebėti vykdymą realiuoju laiku.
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

### 2. Tęstinumas

Agentai turi sklandžiai tvarkytis su tinklo sutrikimais:

- Prisijungti iš naujo po (kliento) atsijungimo
- Tęsti nuo tos vietos, kurioje sustojo (pakartotinis pranešimų pristatymas)

**MCP palaikymas**: Streamable HTTP gali atkurti išsaugotus įvykius, jei serveris pateikia įvykių saugyklą. Šios saugyklos `SimpleEventStore` duomenys saugomi atmintyje, todėl išnyksta serveriui sustojus. Čia pateikti SDK 2.x klientų pavyzdžiai apima aktyvius ryšius; jie neišsaugo klientų sesijų ID ir neatkuria kliento proceso po perkrovimo.

| Funkcija      | Naudojimo atvejis                                                                                                                                                   | MCP palaikymas                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Įvykių atkūrimas | Klientas prisijungia iš naujo, kol serveris vis dar veikia, ir prašo įvykių, įvykusių po išsaugoto įvykio ID. | ✅ Streamable HTTP gali atkurti įvykius, kai sukonfigūruota įvykių saugykla; šiame pavyzdyje naudojama atminties saugykla. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>2 pav.:</strong> Diagramoje parodytas serverio pusėje taikomas įvykių atkūrimo šablonas. Pavyzdyje naudojama atminties saugykla neišlieka serverį paleidus iš naujo, o klientas neišsaugo sesijos būsenos.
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

### 3. Patvarumas

Ilgai veikiantiems agentams reikia išsaugomos būsenos:

- Rezultatai išlieka serverį paleidus iš naujo
- Būseną galima gauti nepriklausomai nuo pagrindinio proceso
- Eigos stebėjimas įvairiose sesijose

**MCP palaikymas**: MCP dabar palaiko įrankių iškvietimų grąžinimo tipą – ištekliaus nuorodą. Šiuo metu galima taikyti šabloną, pagal kurį suprojektuojamas įrankis, sukuriantis išteklių ir iš karto grąžinantis nuorodą į jį. Įrankis gali toliau apdoroti užduotį fone ir atnaujinti išteklių. Klientas gali pasirinkti periodiškai tikrinti šio ištekliaus būseną, kad gautų dalinius arba visus rezultatus (atsižvelgdamas į tai, kokius išteklių atnaujinimus pateikia serveris), arba užsiprenumeruoti išteklių atnaujinimo pranešimus.

Vienas iš apribojimų yra tai, kad išteklių būsenos tikrinimas arba atnaujinimų prenumerata gali naudoti skaičiavimo išteklius, o dideliu mastu tai gali turėti pasekmių. Šiuo metu svarstomas bendruomenės pasiūlymas (įskaitant #992), kuriame nagrinėjama galimybė įtraukti saityno kabliukus arba paleidiklius, kuriais serveris galėtų pranešti klientui ar pagrindinei programai apie atnaujinimus.

| Funkcija    | Naudojimo atvejis                                                                                                                                        | MCP palaikymas                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Patvarumas | Serveris sugenda vykdant duomenų perkėlimo užduotį. Rezultatai ir eiga išlieka po paleidimo iš naujo, klientas gali patikrinti būseną ir tęsti darbą iš patvaraus ištekliaus. | ✅ Išteklių nuorodos su patvaria saugykla ir būsenos pranešimais |

Šiuo metu dažnai taikomas šablonas – suprojektuoti įrankį, kuris sukuria išteklių ir iš karto grąžina nuorodą į jį. Įrankis gali apdoroti užduotį fone, siųsti išteklių pranešimus, kurie pateikia eigos atnaujinimus arba dalinius rezultatus, ir prireikus atnaujinti ištekliaus turinį.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>3 pav.:</strong> Diagramoje parodyta, kaip MCP agentai naudoja patvarius išteklius ir būsenos pranešimus, kad ilgai trunkančios užduotys išliktų po serverio paleidimo iš naujo, todėl klientai gali tikrinti eigą ir gauti rezultatus net ir po gedimų.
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

### 4. Kelių etapų sąveika

Vykdymo metu agentams dažnai reikia papildomos įvesties:

- Žmogaus paaiškinimo arba patvirtinimo
- DI pagalbos priimant sudėtingus sprendimus
- Dinaminio parametrų koregavimo

**MCP palaikymas**: įvesties užklausos leidžia gauti žmogaus įvestį. Agent Framework perkėlimo vadove nerekomenduojama kurti naujų serverio inicijuojamo ėminių ėmimo integracijų; kai reikia DI sugeneruoto turinio, iš serverio tiesiogiai iškvieskite modelio teikėją.

| Funkcija                 | Naudojimo atvejis                                                                                                                                     | MCP palaikymas                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Kelių etapų sąveika | Kelionės užsakymo agentas prieš užbaigdamas užsakymo operaciją paprašo naudotojo patvirtinti kainą. | ✅ Įvesties užklausos žmogaus įvesčiai |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>4 pav.:</strong> Diagramoje parodyta, kaip MCP serveris gali vykdymo metu paprašyti žmogaus įvesties; atsakomybė už modelio iškvietimus ir toliau tenka programai ar teikėjui.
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

## Ilgai veikiančių agentų įgyvendinimas naudojant MCP – kodo apžvalga

Šiame pavyzdyje naudojamas MCP Python SDK 2.3.0 su Streamable HTTP. Jame demonstruojami eigos pranešimai ir įvesties užklausos; serveryje taip pat yra atmintyje saugomų įvykių saugykla, skirta įvykių atkūrimui pademonstruoti. Interaktyvusis klientas neišsaugo sesijų ID ir neatkuria sesijos po proceso paleidimo iš naujo.

Konkrečiai įgyvendinamas serveris su dviem pagrindiniais agentų įrankiais:

- **Kelionių agentas** – imituoja kelionių užsakymo paslaugą, kurioje kaina patvirtinama naudojant įvesties užklausą
- **Tyrimų agentas** – imituoja tyrimų darbo eigą ir praneša, kad neužklausia šaltinių ar modelio

Abu įrankiai demonstruoja eigos atnaujinimus. Kelionių įrankis taip pat prašo žmogaus patvirtinimo naudodamas įvesties užklausą. Tyrimų įrankis sąmoningai nenaudoja serverio inicijuojamo ėminių ėmimo; gamybinėje aplinkoje serveriai turėtų tiesiogiai iškviesti savo modelio teikėją.

### Pagrindinės įgyvendinimo sąvokos

Tolesniuose skyriuose pateikiamas serverio pusės agento įgyvendinimas ir kliento pusės pagrindinės programos veikimas kiekvienai funkcijai:

#### Srautinis perdavimas ir eigos atnaujinimai – užduoties būsena realiuoju laiku

Srautinis perdavimas leidžia agentams ilgai trunkančių užduočių metu pateikti eigos atnaujinimus realiuoju laiku, kad naudotojai žinotų užduoties būseną ir matytų tarpinius rezultatus.

**Serverio įgyvendinimas (agentas siunčia eigos pranešimus):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Kliento įgyvendinimas (pagrindinė programa gauna eigos atnaujinimus):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Įvesties užklausos – naudotojo įvesties prašymas

Įvesties užklausos leidžia agentams vykdymo metu prašyti naudotojo įvesties. Tai būtina norint gauti patvirtinimus, paaiškinimus ar pritarimą vykdant ilgai trunkančias užduotis.

**Serverio įgyvendinimas (agentas prašo patvirtinimo):**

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

**Kliento įgyvendinimas (pagrindinė programa pateikia įvesties užklausos atgalinio iškvietimo funkciją):**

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

#### Modelio iškvietimai

Šio pavyzdžio tyrimų įrankis yra protokolo demonstracija, o ne DI tyrėjas: jis imituoja eigą ir aiškiai praneša, kad neužklausė šaltinių ar modelio. Kai serveriui reikia modelio sugeneruoto turinio, tiesiogiai iškvieskite jo sukonfigūruotą teikėją. Dabartiniame Agent Framework perkėlimo vadove nerekomenduojama kurti naujų serverio inicijuojamo MCP ėminių ėmimo integracijų.

#### Įvykių atkūrimas naudojant įvykių saugyklą

Serveris perduoda `EventStore` į `MCPServer.streamable_http_app`, kad transportas galėtų atkurti išsaugotus įvykius. `SimpleEventStore` saugomi atmintyje ir išlieka tik tol, kol veikia serverio procesas. Šio pavyzdžio SDK 2.x klientai neišsaugo sesijų ID ir neatkuria sesijos po kliento proceso paleidimo iš naujo.

**Įvykių saugyklos įgyvendinimas (serveris saugo sesijos būseną):**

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

Pagrindinė programa gali prisijungti iš naujo ir paprašyti atkurti įvykius, jei išsaugo reikiamą transporto būseną. Šiame pavyzdyje sąmoningai neįgyvendinamas kliento būsenos išsaugojimas; gamybinėse programose reikėtų naudoti dabartinį SDK gyvavimo ciklą ir patvarią užduočių saugyklą, o ne kopijuoti pasenusį žetonų failo šabloną.

### Kodo struktūra

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>5 pav.:</strong> MCP pagrįstos agentų sistemos architektūra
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

**Pagrindiniai failai:**

- **`server/server.py`** – MCP serveris su kelionių patvirtinimu, imituojamais tyrimais, eigos atnaujinimais ir pasirinktine įvykių saugykla
- **`client/client.py`** – interaktyvus MCP SDK 2.x klientas su dabartinėmis Streamable HTTP, eigos ir įvesties užklausų API
- **`client/long_running_client.py`** – neinteraktyvi eigos pranešimų demonstracija
- **`server/event_store.py`** – atmintyje ir SQLite įgyvendintos įvykių saugyklos

## MCP pagrįstos kelių agentų komunikacijos išplėtimas

Pirmiau pateiktą įgyvendinimą galima išplėsti iki kelių agentų sistemų, padidinant pagrindinės programos intelektą ir veikimo sritį:

- **Išmanus užduočių skaidymas**: pagrindinė programa analizuoja sudėtingas naudotojų užklausas ir suskaido jas į po užduotis, kurias atlieka skirtingi specializuoti agentai
- **Kelių serverių koordinavimas**: pagrindinė programa palaiko ryšius su keliais MCP serveriais, kurių kiekvienas pateikia skirtingų agentų galimybes
- **Užduočių būsenos valdymas**: pagrindinė programa stebi kelių vienu metu vykdomų agentų užduočių eigą, tvarko priklausomybes ir seką
- **Atsparumas ir pakartotiniai bandymai**: pagrindinė programa tvarko gedimus, įgyvendina pakartotinių bandymų logiką ir nukreipia užduotis iš naujo, kai agentai tampa nepasiekiami
- **Rezultatų apibendrinimas**: pagrindinė programa sujungia kelių agentų rezultatus į nuoseklius galutinius atsakymus

Pagrindinė programa iš paprasto kliento tampa išmaniuoju orkestratoriumi, koordinuojančiu paskirstytų agentų galimybes ir kartu naudojančiu tą patį MCP protokolo pagrindą.

## Išvada

MCP įrankiai gali pateikti eigos informaciją ir prašyti naudotojo įvesties, neperimdami iš pagrindinės programos atsakomybės už modelio teikėją. Aiškiai apibrėžkite kliento ir serverio būseną, o kai užduotis turi išlikti po procesų paleidimo iš naujo, naudokite patvarią saugyklą.

## Pradžia

Norite sukurti savo agentų tarpusavio sistemą? Atlikite šiuos veiksmus:

### 1. Paleiskite demonstraciją

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Interaktyviojo režimo galimos komandos:**

- `travel_agent` – užsakyti kelionę su kainos patvirtinimu naudojant įvesties užklausą
- `research_agent` – imituoti tyrimų darbo eigą (šaltiniai ar modelis neužklausiami)
- `list` – rodyti visus galimus įrankius
- `help` – rodyti išsamią komandų pagalbą
- `quit` – uždaryti klientą

Paleiskite trumpą eigos demonstraciją kitame terminale:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Atmintyje saugomi įvykių duomenys prarandami serveriui sustojus. Pavyzdyje klientas neatkuriamas po proceso paleidimo iš naujo.

### 2. Išnagrinėkite ir išplėskite

- **Išnagrinėkite pavyzdžius**: peržiūrėkite šį [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Prisijunkite prie bendruomenės**: dalyvaukite MCP diskusijose „GitHub“
- **Eksperimentuokite**: pradėkite nuo paprasto įrankio ir pridėkite eigos pranešimus, įvesties užklausas bei kelių agentų koordinavimą

Tai parodo, kaip MCP įgalina išmaniųjų agentų elgseną, kartu išlaikydamas įrankiais pagrįstą paprastumą.

Apskritai MCP protokolo specifikacija sparčiai kinta; skaitytojui rekomenduojama peržiūrėti oficialią dokumentacijos svetainę, kurioje pateikiami naujausi atnaujinimai - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->