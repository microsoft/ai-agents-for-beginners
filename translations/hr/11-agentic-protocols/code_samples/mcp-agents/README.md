# Izgradnja sustava komunikacije agent-agent uz MCP

> Ovaj primjer koristi MCP Python SDK 2.3.0 za demonstraciju Streamable HTTP-a, ažuriranja napretka, traženja ljudskog unosa i pohrane događaja u memoriji. Ne pohranjuje klijentske sesije nakon ponovnog pokretanja procesa. Uzorkovanje koje pokreće poslužitelj ne koristi se; izravno povežite pružatelja modela kada poslužitelju treba sadržaj generiran modelom.

MCP pruža standardni način na koji se hostovi mogu povezati s alatima i podacima. Ovaj primjer usredotočen je na aktualne obrasce SDK-a za Streamable HTTP, obavijesti o napretku i traženje unosa. Za aktualne smjernice o integraciji s Agent Frameworkom pogledajte [vodič za migraciju MCP SDK-a 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Samostalni klijent koristi `ClientSession` za izravnu demonstraciju povratnih poziva za napredak i traženje unosa na razini protokola. To je odvojeno od ubrizgavanja sesije niske razine u alat MCP-a za Agent Framework; za alate MCP-a kojima upravlja framework koristite pristup visoke razine `mcp.Client` opisan u vodiču za migraciju.

## Zabluda o/agentima i alatima

Kako sve više programera istražuje alate s agentskim ponašanjem (koji rade dulje vrijeme, mogu zahtijevati dodatne podatke tijekom izvođenja itd.), česta je zabluda da MCP nije prikladan, prvenstveno zato što su se rani primjeri njegova primitiva alata usredotočili na jednostavne obrasce zahtjeva i odgovora.

MCP alati mogu podržati dugotrajno agentsko ponašanje ako host i poslužitelj implementiraju odgovarajuće značajke protokola:

- **Strujanje i djelomični rezultati**: Ažuriranja napretka u stvarnom vremenu tijekom izvođenja
- **Ponovna reprodukcija događaja**: Poslužitelj može omogućiti pohranu događaja za podržane scenarije ponovnog povezivanja; pohrana u ovom primjeru nalazi se u memoriji i nije trajna.
- **Trajnost**: Trajni resursi mogu čuvati stanje zadatka nakon ponovnog pokretanja poslužitelja ako se koriste zajedno s trajnom pohranom.
- **Interakcije u više koraka**: Traženjem unosa poslužitelj može zatražiti unos od čovjeka. Za sadržaj koji generira model pozovite pružatelja izravno umjesto pokretanja novih integracija uzorkovanja koje inicira poslužitelj.

Te se značajke mogu kombinirati kako bi omogućile složene agentske aplikacije i aplikacije s više agenata, a sve se implementiraju na MCP protokolu.

Radi lakšeg snalaženja, agenta ćemo definirati kao „alat” dostupan na MCP poslužitelju. To podrazumijeva postojanje aplikacije hosta koja implementira MCP klijent, uspostavlja sesiju s MCP poslužiteljem i može pozivati agenta.

## Što MCP alat čini „agentskim”?

Prije nego što prijeđemo na implementaciju, utvrdimo koje su mogućnosti infrastrukture potrebne za podršku dugotrajnim agentima.

> Agenta ćemo definirati kao entitet koji može autonomno djelovati dulje vrijeme i nositi se sa složenim zadacima koji mogu zahtijevati više interakcija ili prilagodbe na temelju povratnih informacija u stvarnom vremenu.

### 1. Strujanje i djelomični rezultati

Tradicionalni obrasci zahtjeva i odgovora nisu prikladni za dugotrajne zadatke. Agenti trebaju omogućiti:

- Ažuriranja napretka u stvarnom vremenu
- Međurezultate

**Podrška u MCP-u**: Obavijesti o ažuriranju resursa omogućuju strujanje djelomičnih rezultata, no to zahtijeva pažljivo osmišljavanje kako bi se izbjegli sukobi s modelom zahtjeva i/odgovora 1:1 u JSON-RPC-u.

| Značajka                    | Primjena                                                                                                                                                                       | Podrška u MCP-u                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Ažuriranja napretka u stvarnom vremenu | Korisnik zatraži migraciju baze koda. Agent struji napredak: „10 % – Analiza ovisnosti... 25 % – Pretvaranje datoteka TypeScript... 50 % – Ažuriranje uvoza...”          | ✅ Obavijesti o napretku                                                                  |
| Djelomični rezultati            | Zadatak „Napiši knjigu” struji djelomične rezultate, npr. 1) skica fabule, 2) popis poglavlja, 3) svako poglavlje čim bude dovršeno. Host može pregledati, otkazati ili preusmjeriti zadatak u bilo kojoj fazi. | ✅ Obavijesti se mogu „proširiti” tako da uključuju djelomične rezultate; pogledajte prijedloge u PR-ovima 383 i 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 1:</strong> Ovaj dijagram prikazuje kako MCP agent tijekom dugotrajnog zadatka struji ažuriranja napretka i djelomične rezultate aplikaciji hosta u stvarnom vremenu, omogućujući korisniku praćenje izvođenja.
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

### 2. Mogućnost nastavka

Agenti se moraju moći dobro nositi s prekidima mrežne veze:

- Ponovno povezivanje nakon (klijentova) prekida veze
- Nastavak od mjesta na kojem su stali (ponovna isporuka poruka)

**Podrška u MCP-u**: Streamable HTTP može ponovno reproducirati pohranjene događaje ako poslužitelj ima pohranu događaja. Ova je pohrana u ovom repozitoriju `SimpleEventStore` u memoriji, pa se njezin sadržaj gubi kada se poslužitelj zaustavi. Primjeri klijenta SDK-a 2.x ovdje obuhvaćaju aktivne veze; ne pohranjuju ID-jeve klijentskih sesija niti nastavljaju rad klijentskog procesa nakon ponovnog pokretanja.

| Značajka      | Primjena                                                                                                                                                   | Podrška u MCP-u                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Ponovna reprodukcija događaja | Klijent se ponovno povezuje dok poslužitelj još radi i traži događaje nastale nakon pohranjenog ID-a događaja. | ✅ Streamable HTTP može ponovno reproducirati događaje ako je konfigurirana pohrana događaja; ovaj primjer koristi pohranu u memoriji. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 2:</strong> Ovaj dijagram prikazuje obrazac ponovne reprodukcije događaja na strani poslužitelja. Pohrana u memoriji u ovom primjeru ne ostaje sačuvana nakon ponovnog pokretanja poslužitelja, a klijent ne pohranjuje stanje sesije.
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

### 3. Trajnost

Dugotrajni agenti trebaju trajno stanje:

- Rezultati ostaju sačuvani nakon ponovnog pokretanja poslužitelja
- Status se može dohvatiti izvan osnovnog tijeka rada
- Praćenje napretka kroz sesije

**Podrška u MCP-u**: MCP sada podržava vrstu povratne vrijednosti poveznice na resurs za pozive alata. Jedan od mogućih obrazaca jest osmisliti alat koji stvara resurs i odmah vraća poveznicu na njega. Alat može nastaviti raditi na zadatku u pozadini i ažurirati resurs. Klijent zatim može odabrati povremeno provjeravanje stanja resursa kako bi dobio djelomične ili potpune rezultate (na temelju ažuriranja resursa koje poslužitelj pruža) ili se pretplatiti na resurs radi obavijesti o ažuriranjima.

Jedno je ograničenje to što povremeno provjeravanje resursa ili pretplata na ažuriranja mogu trošiti resurse, što ima posljedice pri velikom opsegu. Postoji otvoreni prijedlog zajednice (koji, među ostalim, #992) istražuje mogućnost uključivanja web-dojavnika ili okidača koje poslužitelj može pozvati kako bi obavijestio klijentsku/aplikaciju hosta o ažuriranjima.

| Značajka    | Primjena                                                                                                                                        | Podrška u MCP-u                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Trajnost | Poslužitelj se sruši tijekom zadatka migracije podataka. Rezultati i napredak ostaju sačuvani nakon ponovnog pokretanja, a klijent može provjeriti status i nastaviti rad s trajnog resursa. | ✅ Poveznice na resurse s trajnom pohranom i obavijestima o statusu |

Danas je uobičajen obrazac osmisliti alat koji stvara resurs i odmah vraća poveznicu na njega. Alat može obrađivati zadatak u pozadini, slati obavijesti o resursu koje služe kao ažuriranja napretka ili sadrže djelomične rezultate te po potrebi ažurirati sadržaj resursa.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 3:</strong> Ovaj dijagram prikazuje kako MCP agenti koriste trajne resurse i obavijesti o statusu kako bi dugotrajni zadaci ostali sačuvani nakon ponovnog pokretanja poslužitelja, omogućujući klijentima provjeru napretka i dohvat rezultata čak i nakon kvara.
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

### 4. Interakcije u više koraka

Agentima je često potreban dodatni unos tijekom izvođenja:

- Pojašnjenje ili odobrenje čovjeka
- Pomoć umjetne inteligencije pri složenim odlukama
- Dinamička prilagodba parametara

**Podrška u MCP-u**: Traženje unosa omogućuje unos od čovjeka. Vodič za migraciju Agent Frameworka zastarjelim proglašava nove integracije uzorkovanja MCP-a koje inicira poslužitelj; kada je potreban sadržaj generiran umjetnom inteligencijom, pozovite pružatelja modela izravno s poslužitelja.

| Značajka                 | Primjena                                                                                                                                     | Podrška u MCP-u                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interakcije u više koraka | Agent za rezervaciju putovanja od korisnika traži potvrdu cijene prije dovršetka rezervacije. | ✅ Traženje unosa od čovjeka |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 4:</strong> Ovaj dijagram prikazuje kako MCP poslužitelj može zatražiti unos od čovjeka tijekom izvođenja; pozivi modela ostaju odgovornost/pružatelja aplikacije.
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

## Implementacija dugotrajnih agenata na MCP-u – pregled koda

Ovaj primjer koristi MCP Python SDK 2.3.0 sa Streamable HTTP-om. Prikazuje obavijesti o napretku i traženje unosa; poslužitelj uključuje i pohranu događaja u memoriji radi prikaza njihove ponovne reprodukcije. Interaktivni klijent ne pohranjuje ID-jeve sesija niti nastavlja rad nakon ponovnog pokretanja procesa.

Konkretno, implementiramo poslužitelj s dva primarna agentska alata:

- **Agent za putovanja** - Simulira uslugu rezervacije putovanja uz potvrdu cijene putem traženja unosa
- **Istraživački agent** - Simulira istraživački tijek rada i navodi da ne pretražuje izvore niti poziva model

Oba alata prikazuju ažuriranja napretka. Alat za putovanja traži i ljudsku potvrdu putem traženja unosa. Istraživački alat namjerno izbjegava uzorkovanje koje pokreće poslužitelj; produkcijski poslužitelji trebali bi izravno pozivati svojeg pružatelja modela.

### Ključni koncepti implementacije

Sljedeći odjeljci prikazuju implementaciju agenta na strani poslužitelja i obradu na strani hosta za svaku mogućnost:

#### Strujanje i ažuriranja napretka – status zadatka u stvarnom vremenu

Strujanje omogućuje agentima slanje ažuriranja napretka u stvarnom vremenu tijekom dugotrajnih zadataka, čime korisnici dobivaju informacije o statusu zadatka i međurezultatima.

**Implementacija poslužitelja (agent šalje obavijesti o napretku):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementacija klijenta (host prima ažuriranja napretka):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Traženje unosa – zahtjev za unos korisnika

Traženje unosa omogućuje agentima da zatraže unos korisnika tijekom izvođenja. To je ključno za potvrde, pojašnjenja ili odobrenja tijekom dugotrajnih zadataka.

**Implementacija poslužitelja (agent traži potvrdu):**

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

**Implementacija klijenta (host pruža povratni poziv za traženje unosa):**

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

#### Pozivi modela

Istraživački alat u ovom primjeru služi za demonstraciju protokola, a ne kao istraživač umjetne inteligencije: simulira napredak i izričito navodi da nije pretraživao izvore niti pozivao model. Kada poslužitelju treba sadržaj generiran modelom, izravno pozovite konfiguriranog pružatelja. Aktualni vodič za migraciju Agent Frameworka zastarjelim proglašava nove integracije uzorkovanja MCP-a koje inicira poslužitelj.

#### Ponovna reprodukcija događaja uz pohranu događaja

Poslužitelj prosljeđuje `EventStore` kako bi `MCPServer.streamable_http_app` transport mogao ponovno reproducirati pohranjene događaje. `SimpleEventStore` nalazi se u memoriji i postoji samo dok je poslužiteljski proces aktivan. Klijenti SDK-a 2.x u ovom primjeru ne pohranjuju ID-jeve sesija niti nastavljaju rad nakon ponovnog pokretanja klijentskog procesa.

**Implementacija pohrane događaja (poslužitelj čuva stanje sesije):**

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

Aplikacija hosta može se ponovno povezati i zatražiti ponovnu reprodukciju ako zadrži potrebno stanje transporta. Ovaj primjer namjerno ne implementira pohranu stanja na strani klijenta; produkcijske aplikacije trebale bi koristiti aktualni životni ciklus SDK-a i trajnu pohranu zadataka umjesto kopiranja naslijeđenog obrasca s datotekama tokena.

### Organizacija koda

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 5:</strong> Arhitektura agentskog sustava temeljenog na MCP-u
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

**Ključne datoteke:**

- **`server/server.py`** - MCP poslužitelj s potvrdom putovanja, simuliranim istraživanjem, ažuriranjima napretka i neobaveznom pohranom događaja
- **`client/client.py`** - Interaktivni klijent MCP SDK-a 2.x s aktualnim API-jima za Streamable HTTP, napredak i traženje unosa
- **`client/long_running_client.py`** - Neinteraktivni primjer obavijesti o napretku
- **`server/event_store.py`** - Implementacije pohrane događaja u memoriji i SQLiteu

## Proširenje na komunikaciju više agenata putem MCP-a

Gornju implementaciju moguće je proširiti na sustave s više agenata povećanjem inteligencije i opsega aplikacije hosta:

- **Inteligentna dekompozicija zadataka**: Host analizira složene korisničke zahtjeve i rastavlja ih na podzadatke za različite specijalizirane agente
- **Koordinacija više poslužitelja**: Host održava veze s više MCP poslužitelja, od kojih svaki izlaže različite mogućnosti agenata
- **Upravljanje stanjem zadataka**: Host prati napredak više istodobnih agentskih zadataka te upravlja ovisnostima i redoslijedom
- **Otpornost i ponovni pokušaji**: Host upravlja kvarovima, implementira logiku ponovnih pokušaja i preusmjerava zadatke kada agenti postanu nedostupni
- **Sinteza rezultata**: Host objedinjuje rezultate više agenata u smislene konačne rezultate

Host se od jednostavnog klijenta razvija u inteligentnog orkestratora koji koordinira distribuirane mogućnosti agenata uz zadržavanje iste osnovne MCP platforme.

## Zaključak

MCP alati mogu izlagati napredak i zatražiti unos korisnika, a da pritom ne preuzimaju odgovornosti hosta u vezi s pružateljem modela. Jasno definirajte stanje klijenta i/poslužitelja te koristite trajnu pohranu kada zadatak mora preživjeti ponovno pokretanje procesa.

## Početak rada

Spremni ste izraditi vlastiti sustav agent-agent? Slijedite ove korake:

### 1. Pokrenite demonstraciju

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Dostupne naredbe u interaktivnom načinu rada:**

- `travel_agent` - Rezervirajte putovanje uz potvrdu cijene putem traženja unosa
- `research_agent` - Simulirajte istraživački tijek rada (ne pretražuju se izvori niti poziva model)
- `list` - Prikažite sve dostupne alate
- `help` - Prikažite detaljnu pomoć za naredbe
- `quit` - Izađite iz klijenta

Pokrenite kratku demonstraciju napretka u drugom terminalu naredbom:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Pohrana događaja u memoriji gubi se kada se poslužitelj zaustavi. Ovaj primjer ne nastavlja rad klijenta nakon ponovnog pokretanja procesa.

### 2. Istražite i proširite

- **Istražite primjere**: Pogledajte ovaj projekt [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Pridružite se zajednici**: Sudjelujte u raspravama o MCP-u na GitHubu
- **Eksperimentirajte**: Započnite s jednostavnim alatom pa dodajte obavijesti o napretku, traženje unosa i koordinaciju više agenata

Ovo pokazuje kako MCP omogućuje inteligentno ponašanje agenata uz očuvanje jednostavnosti temeljene na alatima.

Općenito, specifikacija protokola MCP brzo se razvija; čitatelju se preporučuje da na službenoj web-stranici dokumentacije potraži najnovija ažuriranja - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->