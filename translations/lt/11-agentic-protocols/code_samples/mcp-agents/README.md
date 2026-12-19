# Agentų tarpusavio komunikacijos sistemų kūrimas naudojant MCP

> Šiame pavyzdyje naudojamas MCP Python SDK 2.3.0, siekiant pademonstruoti srautiniu būdu perduodamą HTTP, eigos atnaujinimus, žmogaus įvesties užklausas ir atmintyje saugomų įvykių saugyklą. Kliento seansai neišsaugomi programos procesui paleidus iš naujo. Serverio inicijuojamas mėginių ėmimas nenaudojamas; kai serveriui reikia modelio sugeneruoto turinio, tiesiogiai prisijunkite prie modelio teikėjo.

MCP suteikia standartinį būdą pagrindinėms programoms prisijungti prie įrankių ir duomenų. Šiame pavyzdyje daugiausia dėmesio skiriama dabartiniams SDK šablonams, skirtiems srautiniu būdu perduodamam HTTP, eigos pranešimams ir įvesties užklausoms. Naujausias Agent Framework integravimo rekomendacijas rasite [MCP SDK 2.x migravimo vadove](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Atskiras klientas naudoja `ClientSession` tiesiogiai protokolo lygmens eigos ir įvesties užklausų iškvietimams pademonstruoti. Tai skiriasi nuo žemo lygmens seanso perdavimo Agent Framework MCP įrankiui; jei naudojate sistemos valdomus MCP įrankius, taikykite aukšto lygmens `mcp.Client` gyvavimo ciklą, aprašytą migravimo vadove.

## Agento/įrankio klaidinga samprata

Vis daugiau kūrėjų domintis įrankiais, pasižyminčiais agentų elgsena (veikia ilgai, vykdymo metu gali prireikti papildomos įvesties ir pan.), dažnai klaidingai manoma, kad MCP iš esmės netinka, nes ankstyvuosiuose įrankių primityvo pavyzdžiuose daugiausia dėmesio skirta paprastiems užklausos ir atsakymo šablonams.

MCP įrankiai gali palaikyti ilgai veikiančių agentų elgseną, kai pagrindinė programa ir serveris įgyvendina atitinkamas protokolo funkcijas:

- **Srautinis perdavimas ir daliniai rezultatai**: Vykdymo metu realiuoju laiku teikiami eigos atnaujinimai
- **Įvykių atkūrimas**: Serveris gali pateikti įvykių saugyklą palaikomiems prisijungimo iš naujo scenarijams; šiame pavyzdyje saugykla veikia atmintyje ir nėra patvari.
- **Patvarumas**: Patvarūs ištekliai gali išsaugoti užduoties būseną serveriui paleidus iš naujo, jei naudojama patvari saugykla.
- **Kelių etapų sąveika**: Įvesties užklausa leidžia serveriui prašyti žmogaus įvesties. Modelio generuojamam turiniui gauti kreipkitės tiesiogiai į teikėją, o ne kurkite naujas serverio inicijuojamo mėginių ėmimo integracijas.

Šias funkcijas galima derinti ir taip kurti sudėtingas agentines bei kelių agentų programas, visas veikiančias pagal MCP protokolą.

Toliau agentu vadinsime „įrankį“, pasiekiamą MCP serveryje. Tai reiškia, kad yra pagrindinė programa, kurioje įgyvendintas MCP klientas, užmezgantis seansą su MCP serveriu ir galintis iškviesti agentą.

## Kuo MCP įrankis yra „agentinis“?

Prieš pradėdami nagrinėti įgyvendinimą, aptarkime, kokių infrastruktūros galimybių reikia ilgai veikiantiems agentams palaikyti.

> Agentą apibrėšime kaip subjektą, galintį ilgą laiką veikti autonomiškai ir atlikti sudėtingas užduotis, kurioms gali reikėti kelių sąveikų arba koregavimų, atsižvelgiant į grįžtamąjį ryšį realiuoju laiku.

### 1. Srautinis perdavimas ir daliniai rezultatai

Tradiciniai užklausos ir atsakymo šablonai netinka ilgai trunkančioms užduotims. Agentai turi pateikti:

- Eigos atnaujinimus realiuoju laiku
- Tarpinius rezultatus

**MCP palaikymas**: Išteklių atnaujinimo pranešimai leidžia srautiniu būdu perduoti dalinius rezultatus, tačiau reikia kruopščiai suprojektuoti, kad nekiltų konfliktų su JSON-RPC 1:1 užklausos/ir atsakymo modeliu.

| Funkcija                    | Naudojimo atvejis                                                                                                                                                                       | MCP palaikymas                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Eigos atnaujinimai realiuoju laiku | Naudotojas pateikia užduotį perkelti kodų bazę. Agentas srautiniu būdu teikia eigos informaciją: „10 % – analizuojamos priklausomybės... 25 % – konvertuojami TypeScript failai... 50 % – atnaujinami importai...“          | ✅ Eigos pranešimai                                                                  |
| Daliniai rezultatai            | Užduoties „Sugeneruoti knygą“ rezultatai teikiami srautiniu būdu, pvz., 1) Istorijos siužeto planas, 2) Skyrių sąrašas, 3) Kiekvienas užbaigtas skyrius. Pagrindinė programa gali bet kuriame etape peržiūrėti, atšaukti arba pakeisti kryptį. | ✅ Pranešimus galima „išplėsti“, kad juose būtų daliniai rezultatai; žr. pasiūlymus PR 383 ir 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>1 pav.:</strong> Šioje diagramoje pavaizduota, kaip MCP agentas per ilgai trunkančią užduotį pagrindinei programai srautiniu būdu perduoda eigos atnaujinimus ir dalinius rezultatus realiuoju laiku, kad naudotojas galėtų stebėti vykdymą realiuoju laiku.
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

Agentai turi tinkamai tvarkytis su tinklo trikdžiais:

- Prisijungti iš naujo po (kliento) atsijungimo
- Tęsti nuo tos vietos, kur buvo sustota (pranešimų pakartotinio pristatymo)

**MCP palaikymas**: Srautiniu būdu perduodamas HTTP gali atkurti saugomus įvykius, jei serveris pateikia įvykių saugyklą. Šioje saugykloje `SimpleEventStore` duomenys laikomi atmintyje, todėl serveriui sustojus jie prarandami. Čia pateikti SDK 2.x kliento pavyzdžiai apima aktyvius ryšius; juose neišsaugomi kliento seansų ID ir klientas neatnaujinamas iš naujo paleidus procesą.

| Funkcija      | Naudojimo atvejis                                                                                                                                                   | MCP palaikymas                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Įvykių atkūrimas | Klientas prisijungia iš naujo, kol serveris vis dar veikia, ir prašo įvykių, einančių po saugomo įvykio ID. | ✅ Srautiniu būdu perduodamas HTTP gali atkurti įvykius, kai sukonfigūruota įvykių saugykla; šiame pavyzdyje naudojama atmintyje veikianti saugykla. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>2 pav.:</strong> Šioje diagramoje pavaizduotas serverio pusės įvykių atkūrimo šablonas. Pavyzdyje naudojama atmintyje veikianti saugykla neišlieka serverį paleidus iš naujo, o klientas neišsaugo seanso būsenos.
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

Ilgai veikiantiems agentams reikia patvarios būsenos:

- Rezultatai išlieka serverį paleidus iš naujo
- Būseną galima gauti kitu būdu
- Eigos stebėjimas tarp seansų

**MCP palaikymas**: MCP dabar palaiko įrankių iškvietimų grąžinamąjį tipą „Resource link“. Vienas iš galimų šablonų – sukurti įrankį, kuris sukuria išteklių ir iškart grąžina nuorodą į jį. Įrankis gali toliau vykdyti užduotį fone ir atnaujinti išteklių. Tada klientas gali pasirinkti periodiškai tikrinti šio ištekliaus būseną ir gauti dalinius arba visus rezultatus (atsižvelgdamas į serverio pateikiamus išteklių atnaujinimus) arba užsiprenumeruoti išteklių atnaujinimo pranešimus.

Vienas iš apribojimų – periodinis išteklių tikrinimas arba atnaujinimų prenumerata gali naudoti daug išteklių, ypač dideliu mastu. Bendruomenėje svarstomas atviras pasiūlymas, (įskaitant #992) galimybę įtraukti žiniatinklio kablius arba trigerius, kuriais serveris galėtų pranešti klientui/pagrindinei programai apie atnaujinimus.

| Funkcija    | Naudojimo atvejis                                                                                                                                        | MCP palaikymas                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Patvarumas | Serveris sugenda vykdant duomenų perkėlimo užduotį. Rezultatai ir eiga išlieka paleidus serverį iš naujo; klientas gali patikrinti būseną ir tęsti darbą iš patvaraus ištekliaus. | ✅ Išteklių nuorodos su patvaria saugykla ir būsenos pranešimais |

Šiuo metu įprastas šablonas – sukurti įrankį, kuris sukuria išteklių ir iškart grąžina nuorodą į jį. Įrankis gali vykdyti užduotį fone, siųsti eigos atnaujinimams skirtus išteklių pranešimus arba įtraukti dalinius rezultatus ir prireikus atnaujinti ištekliaus turinį.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>3 pav.:</strong> Šioje diagramoje pavaizduota, kaip MCP agentai naudoja patvarius išteklius ir būsenos pranešimus, kad ilgai trunkančios užduotys išliktų serverį paleidus iš naujo, o klientai galėtų tikrinti eigą ir gauti rezultatus net po gedimų.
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

Vykdant užduotį agentams dažnai reikia papildomos įvesties:

- Žmogaus patikslinimo arba patvirtinimo
- DI pagalbos sprendžiant sudėtingus klausimus
- Dinaminio parametrų koregavimo

**MCP palaikymas**: Įvesties užklausa leidžia gauti žmogaus įvestį. Agent Framework migravimo vadove nerekomenduojama kurti naujų serverio inicijuojamo mėginių ėmimo integracijų; kai reikia DI sugeneruoto turinio, kreipkitės į modelio teikėją tiesiogiai iš serverio.

| Funkcija                 | Naudojimo atvejis                                                                                                                                     | MCP palaikymas                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Kelių etapų sąveika | Kelionių užsakymo agentas prieš užbaigdamas užsakymo operaciją prašo naudotojo patvirtinti kainą. | ✅ Įvesties užklausa žmogaus įvesčiai gauti |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>4 pav.:</strong> Šioje diagramoje pavaizduota, kaip MCP serveris gali vykdymo metu paprašyti žmogaus įvesties; modelio iškvietimai lieka programos/teikėjo atsakomybė.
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

## Ilgai veikiančių agentų įgyvendinimas MCP naudojant – kodo apžvalga

Šiame pavyzdyje naudojamas MCP Python SDK 2.3.0 su srautiniu būdu perduodamu HTTP. Jame pademonstruojami eigos pranešimai ir įvesties užklausa; serveryje taip pat yra atmintyje veikianti įvykių saugykla, iliustruojanti įvykių atkūrimą. Interaktyvusis klientas neišsaugo seansų ID ir neatnaujina darbo iš naujo paleidus procesą.

Konkrečiai įgyvendiname serverį su dviem pagrindiniais agentų įrankiais:

- **Kelionių agentas** - Imituoja kelionių užsakymo paslaugą, kurioje kaina patvirtinama pateikiant įvesties užklausą
- **Tyrimų agentas** - Imituoja tyrimų darbo eigą ir nurodo, kad neatlieka užklausų šaltiniams ar modeliui

Abu įrankiai demonstruoja eigos atnaujinimus. Kelionių įrankis taip pat prašo žmogaus patvirtinimo pateikdamas įvesties užklausą. Tyrimų įrankis sąmoningai nenaudoja serverio inicijuojamo mėginių ėmimo; produkciniai serveriai turėtų tiesiogiai kreiptis į savo modelio teikėją.

### Pagrindinės įgyvendinimo sąvokos

Tolesniuose skyriuose parodytas serverio pusės agentų įgyvendinimas ir kliento pusės pagrindinės programos veiksmai kiekvienai galimybei:

#### Srautinis perdavimas ir eigos atnaujinimai – užduoties būsena realiuoju laiku

Srautinis perdavimas leidžia agentams teikti eigos atnaujinimus realiuoju laiku vykdant ilgai trunkančias užduotis, kad naudotojai žinotų užduoties būseną ir tarpinius rezultatus.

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

#### Įvesties užklausa – naudotojo įvesties prašymas

Įvesties užklausa leidžia agentams vykdymo metu prašyti naudotojo įvesties. Tai būtina norint gauti patvirtinimus, patikslinimus ar pritarimus vykdant ilgai trunkančias užduotis.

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

Šiame pavyzdyje tyrimų įrankis yra protokolo demonstracija, o ne DI tyrėjas: jis imituoja eigą ir aiškiai nurodo, kad neieškojo šaltinių ir neklausė modelio. Kai serveriui reikia modelio sugeneruoto turinio, jis turi tiesiogiai kreiptis į sukonfigūruotą teikėją. Naujausiame Agent Framework migravimo vadove nerekomenduojama kurti naujų serverio inicijuojamo MCP mėginių ėmimo integracijų.

#### Įvykių atkūrimas naudojant įvykių saugyklą

Serveris perduoda `EventStore` į `MCPServer.streamable_http_app` kad transportas galėtų atkurti saugomus įvykius. `SimpleEventStore` veikia atmintyje ir išlieka tik tol, kol veikia serverio procesas. Šiame pavyzdyje naudojami SDK 2.x klientai neišsaugo seansų ID ir neatnaujina darbo iš naujo paleidus kliento procesą.

**Įvykių saugyklos įgyvendinimas (serveris saugo seanso būseną):**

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

Pagrindinė programa gali prisijungti iš naujo ir paprašyti atkurti įvykius, jei išsaugo reikiamą transporto būseną. Šiame pavyzdyje sąmoningai neįgyvendintas kliento pusės būsenos išsaugojimas; produkcinėse programose reikėtų naudoti dabartinį SDK gyvavimo ciklą ir patvarią užduočių saugyklą, o ne kopijuoti pasenusį žetonų failų šabloną.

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

- **`server/server.py`** - MCP serveris su kelionės patvirtinimu, imituojamais tyrimais, eigos atnaujinimais ir pasirenkama įvykių saugykla
- **`client/client.py`** - Interaktyvus MCP SDK 2.x klientas su dabartinėmis srautinio HTTP, eigos ir įvesties užklausų API
- **`client/long_running_client.py`** - Neinteraktyvi eigos pranešimų demonstracija
- **`server/event_store.py`** - Atmintyje veikiantys ir SQLite įvykių saugyklų įgyvendinimai

## MCP pagrįstos kelių agentų komunikacijos išplėtimas

Aukščiau pateiktą įgyvendinimą galima išplėsti į kelių agentų sistemas, padidinant pagrindinės programos išmanumą ir aprėptį:

- **Išmanus užduočių skaidymas**: Pagrindinė programa analizuoja sudėtingas naudotojo užklausas ir suskaido jas į paprastesnes užduotis, kurias atlieka skirtingi specializuoti agentai
- **Kelių serverių koordinavimas**: Pagrindinė programa palaiko ryšius su keliais MCP serveriais, kurių kiekvienas teikia skirtingas agentų galimybes
- **Užduočių būsenos valdymas**: Pagrindinė programa stebi kelių vienu metu vykdomų agentų užduočių eigą, valdo priklausomybes ir jų seką
- **Atsparumas ir pakartotiniai bandymai**: Pagrindinė programa valdo gedimus, įgyvendina pakartotinių bandymų logiką ir nukreipia užduotis iš naujo, kai agentai tampa nepasiekiami
- **Rezultatų sintezė**: Pagrindinė programa sujungia kelių agentų rezultatus į nuoseklius galutinius atsakymus

Pagrindinė programa iš paprasto kliento tampa išmaniu orkestratoriumi: ji koordinuoja paskirstytas agentų galimybes ir kartu išlaiko tą patį MCP protokolo pagrindą.

## Išvada

MCP įrankiai gali pateikti eigos informaciją ir prašyti naudotojo įvesties, neperimdami pagrindinės programos atsakomybės už modelio teikėjus. Aiškiai apibrėžkite kliento/ir serverio būseną, o užduotims, kurios turi išlikti iš naujo paleidus procesą, naudokite patvarią saugyklą.

## Darbo pradžia

Norite sukurti savo agentų tarpusavio sistemą? Atlikite šiuos veiksmus:

### 1. Paleiskite demonstraciją

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Interaktyviuoju režimu galimos komandos:**

- `travel_agent` - Užsakyti kelionę ir patvirtinti kainą pateikiant įvesties užklausą
- `research_agent` - Imituoti tyrimų darbo eigą (neatliekamos užklausos šaltiniams ar modeliui)
- `list` - Rodyti visus galimus įrankius
- `help` - Rodyti išsamią komandų žinyną
- `quit` - Uždaryti klientą

Trumpą eigos demonstraciją paleiskite kitame terminale naudodami:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Atmintyje veikianti įvykių saugykla prarandama serveriui sustojus. Pavyzdyje klientas neatnaujinamas iš naujo paleidus procesą.

### 2. Tyrinėkite ir plėskite

- **Peržiūrėkite pavyzdžius**: Peržiūrėkite šį [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Prisijunkite prie bendruomenės**: Dalyvaukite MCP diskusijose GitHub
- **Eksperimentuokite**: Pradėkite nuo paprasto įrankio ir pridėkite eigos pranešimus, įvesties užklausą bei kelių agentų koordinavimą

Tai parodo, kaip MCP leidžia agentams veikti išmaniai, išlaikant įrankiais pagrįstą paprastumą.

Apskritai MCP protokolo specifikacija sparčiai tobulėja; skaitytojui rekomenduojama apsilankyti oficialioje dokumentacijos svetainėje ir susipažinti su naujausiais atnaujinimais - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->