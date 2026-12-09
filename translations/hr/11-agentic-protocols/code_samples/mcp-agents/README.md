# Izgradnja sustava komunikacije agent-agent pomoću MCP-a

> Ovaj primjer koristi MCP Python SDK 2.3.0 za demonstraciju Streamable HTTP-a, ažuriranja napretka, traženja ljudskog unosa i pohrane događaja u memoriji. Ne pohranjuje sesije klijenata nakon ponovnog pokretanja procesa. Uzorkovanje koje pokreće poslužitelj ne koristi se; izravno povežite pružatelja modela kada poslužitelju treba sadržaj generiran modelom.

MCP omogućuje standardni način povezivanja domaćina s alatima i podacima. Ovaj se primjer usredotočuje na aktualne obrasce SDK-a za Streamable HTTP, obavijesti o napretku i traženje ljudskog unosa. Aktualne smjernice za integraciju s Agent Frameworkom potražite u [vodiču za migraciju na MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Samostalni klijent koristi `ClientSession` za izravnu demonstraciju povratnih poziva za napredak i traženje ljudskog unosa na razini protokola. To je odvojeno od ubrizgavanja sesije niske razine u alat MCP-a Agent Frameworka; za alate MCP-a kojima upravlja okvir koristite životni ciklus visoke razine `mcp.Client` opisan u vodiču za migraciju.

## Zabluda o agentima i alatima

Kako sve više razvojnih inženjera istražuje alate s agentskim ponašanjem (rade dulje vrijeme, možda im je potreban dodatni unos tijekom izvođenja itd.), česta je zabluda da MCP nije prikladan prvenstveno zato što su se rani primjeri njegova primititiva alata usredotočili na jednostavne obrasce zahtjev-odgovor.

Alati MCP-a mogu podržavati dugotrajno agentsko ponašanje kada domaćin i poslužitelj implementiraju relevantne značajke protokola:

- **Strujanje i djelomični rezultati**: ažuriranja napretka u stvarnom vremenu tijekom izvođenja
- **Ponovna reprodukcija događaja**: poslužitelj može pružiti pohranu događaja za podržane tijekove ponovnog povezivanja; pohrana u ovom primjeru nalazi se u memoriji i nije trajna.
- **Trajnost**: trajni resursi mogu čuvati stanje zadatka tijekom ponovnih pokretanja poslužitelja ako se pohranjuju na trajnom mediju.
- **Višestruki krugovi**: traženje ljudskog unosa omogućuje poslužitelju da zatraži ljudski unos. Za sadržaj generiran modelom pozovite pružatelja izravno, umjesto da pokrećete nove integracije uzorkovanja koje pokreće poslužitelj.

Te se značajke mogu kombinirati kako bi se omogućile složene agentske aplikacije i aplikacije s više agenata, sve implementirane na protokolu MCP.

U svrhu ovog primjera, agentom ćemo nazivati „alat” dostupan na MCP poslužitelju. To podrazumijeva postojanje aplikacije domaćina koja implementira MCP klijent, uspostavlja sesiju s MCP poslužiteljem i može pozivati agenta.

## Što MCP alat čini „agentskim”?

Prije nego što prijeđemo na implementaciju, utvrdimo koje su mogućnosti infrastrukture potrebne za podršku dugotrajnih agenata.

> Agenta ćemo definirati kao entitet koji može autonomno djelovati tijekom duljih razdoblja i obavljati složene zadatke koji mogu zahtijevati više interakcija ili prilagodbi na temelju povratnih informacija u stvarnom vremenu.

### 1. Strujanje i djelomični rezultati

Tradicionalni obrasci zahtjev-odgovor nisu prikladni za dugotrajne zadatke. Agenti trebaju pružati:

- Ažuriranja napretka u stvarnom vremenu
- Privremene rezultate

**Podrška MCP-a**: Obavijesti o ažuriranju resursa omogućuju strujanje djelomičnih rezultata, no to zahtijeva pažljivo osmišljavanje kako bi se izbjegli sukobi s modelom zahtjeva i odgovora 1:1 u JSON-RPC-u.

| Značajka                    | Slučaj upotrebe                                                                                                                                                                       | Podrška MCP-a                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Ažuriranja napretka u stvarnom vremenu | Korisnik zatraži zadatak migracije baze koda. Agent šalje napredak: „10 % – Analiza ovisnosti... 25 % – Pretvorba datoteka TypeScripta... 50 % – Ažuriranje uvoza...”          | ✅ Obavijesti o napretku                                                                  |
| Djelomični rezultati            | Zadatak „Generiraj knjigu” šalje djelomične rezultate, npr. 1) pregled radnje, 2) popis poglavlja, 3) svako poglavlje nakon dovršetka. Domaćin može pregledati, otkazati ili preusmjeriti zadatak u bilo kojoj fazi. | ✅ Obavijesti se mogu „proširiti” tako da uključuju djelomične rezultate; pogledajte prijedloge u PR-ovima 383 i 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 1:</strong> Ovaj dijagram prikazuje kako MCP agent šalje ažuriranja napretka i djelomične rezultate aplikaciji domaćina u stvarnom vremenu tijekom dugotrajnog zadatka, omogućujući korisniku praćenje izvođenja u stvarnom vremenu.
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

Agenti moraju dobro podnositi prekide mrežne veze:

- Ponovno povezivanje nakon prekida veze (klijenta)
- Nastavak od mjesta na kojem su stali (ponovna dostava poruka)

**Podrška MCP-a**: Streamable HTTP može ponovno reproducirati pohranjene događaje kada poslužitelj pruža pohranu događaja. `SimpleEventStore` u ovom repozitoriju nalazi se u memoriji pa se njezin sadržaj gubi kada se poslužitelj zaustavi. Primjeri klijenta za SDK 2.x ovdje obuhvaćaju aktivne veze; ne pohranjuju ID-jeve sesija klijenata niti nastavljaju rad klijentskog procesa nakon ponovnog pokretanja.

| Značajka      | Slučaj upotrebe                                                                                                                                                   | Podrška MCP-a                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Ponovna reprodukcija događaja | Klijent se ponovno povezuje dok poslužitelj još radi i traži događaje nakon pohranjenog ID-a događaja. | ✅ Streamable HTTP može ponovno reproducirati događaje kada je konfigurirana pohrana događaja; ovaj primjer koristi pohranu u memoriji. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 2:</strong> Ovaj dijagram prikazuje obrazac ponovne reprodukcije događaja na strani poslužitelja. Pohrana u memoriji u ovom primjeru ne preživljava ponovno pokretanje poslužitelja, a klijent ne pohranjuje stanje sesije.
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

- Rezultati se zadržavaju nakon ponovnog pokretanja poslužitelja
- Status se može dohvatiti izvan tijeka rada
- Praćenje napretka kroz sesije

**Podrška MCP-a**: MCP sada podržava vrstu povratne vrijednosti Resource link za pozive alata. Jedan mogući obrazac danas jest osmisliti alat koji stvara resurs i odmah vraća poveznicu na resurs. Alat može nastaviti obrađivati zadatak u pozadini i ažurirati resurs. Klijent zatim može odabrati ispitivanje stanja tog resursa radi dohvaćanja djelomičnih ili potpunih rezultata (ovisno o tome koja ažuriranja resursa pruža poslužitelj) ili se pretplatiti na resurs radi primanja obavijesti o ažuriranjima.

Jedno je ograničenje to što ispitivanje resursa ili pretplata na ažuriranja mogu trošiti resurse, što ima posljedice pri velikom opsegu. Postoji otvoreni prijedlog zajednice (uključujući #992) koji istražuje mogućnost uključivanja web-dojavnika ili okidača koje poslužitelj može pozvati kako bi obavijestio klijentsku aplikaciju/domaćina o ažuriranjima.

| Značajka    | Slučaj upotrebe                                                                                                                                        | Podrška MCP-a                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Trajnost | Poslužitelj se sruši tijekom zadatka migracije podataka. Rezultati i napredak zadržavaju se nakon ponovnog pokretanja; klijent može provjeriti status i nastaviti rad iz trajnog resursa. | ✅ Poveznice na resurse s trajnom pohranom i obavijestima o statusu |

Danas je uobičajen obrazac osmisliti alat koji stvara resurs i odmah vraća poveznicu na resurs. Alat može obrađivati zadatak u pozadini, slati obavijesti o resursu koje služe kao ažuriranja napretka ili uključuju djelomične rezultate te prema potrebi ažurirati sadržaj resursa.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 3:</strong> Ovaj dijagram prikazuje kako MCP agenti koriste trajne resurse i obavijesti o statusu kako bi osigurali da dugotrajni zadaci prežive ponovna pokretanja poslužitelja, omogućujući klijentima da provjere napredak i dohvaćaju rezultate čak i nakon kvarova.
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

### 4. Interakcije u više krugova

Agentima je često potreban dodatni unos tijekom izvođenja:

- Ljudsko pojašnjenje ili odobrenje
- Pomoć umjetne inteligencije pri složenim odlukama
- Dinamička prilagodba parametara

**Podrška MCP-a**: Traženje ljudskog unosa omogućuje unos od čovjeka. Vodič za migraciju na Agent Framework obustavlja uvođenje novih integracija uzorkovanja MCP-a koje pokreće poslužitelj; izravno pozovite pružatelja modela s poslužitelja kada je potreban sadržaj generiran umjetnom inteligencijom.

| Značajka                 | Slučaj upotrebe                                                                                                                                     | Podrška MCP-a                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interakcije u više krugova | Agent za rezervaciju putovanja traži od korisnika potvrdu cijene prije dovršetka transakcije rezervacije. | ✅ Traženje ljudskog unosa |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 4:</strong> Ovaj dijagram prikazuje kako MCP poslužitelj može zatražiti ljudski unos tijekom izvođenja; pozivi modela ostaju odgovornost aplikacije/pružatelja.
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

Ovaj primjer koristi MCP Python SDK 2.3.0 sa Streamable HTTP-om. Prikazuje obavijesti o napretku i traženje ljudskog unosa; poslužitelj uključuje i pohranu događaja u memoriji radi ilustracije ponovne reprodukcije događaja. Interaktivni klijent ne pohranjuje ID-jeve sesija niti nastavlja rad nakon ponovnog pokretanja procesa.

Konkretno, implementiramo poslužitelj s dva primarna agentska alata:

- **Agent za putovanja** – simulira uslugu rezervacije putovanja s potvrdom cijene putem traženja ljudskog unosa
- **Agent za istraživanje** – simulira tijek istraživanja i navodi da ne pretražuje izvore niti poziva model

Oba alata prikazuju ažuriranja napretka. Alat za putovanja također traži ljudsku potvrdu putem traženja ljudskog unosa. Alat za istraživanje namjerno izbjegava uzorkovanje koje pokreće poslužitelj; produkcijski poslužitelji trebaju izravno pozivati svojeg pružatelja modela.

### Ključni koncepti implementacije

Sljedeći odjeljci prikazuju implementaciju agenta na strani poslužitelja i rukovanje na strani klijenta/domaćina za svaku mogućnost:

#### Strujanje i ažuriranja napretka – status zadatka u stvarnom vremenu

Strujanje agentima omogućuje pružanje ažuriranja napretka u stvarnom vremenu tijekom dugotrajnih zadataka, čime se korisnici obavještavaju o statusu zadatka i privremenim rezultatima.

**Implementacija poslužitelja (agent šalje obavijesti o napretku):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementacija klijenta (domaćin prima ažuriranja napretka):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Traženje ljudskog unosa – traženje unosa od korisnika

Traženje ljudskog unosa agentima omogućuje da zatraže unos od korisnika tijekom izvođenja. To je ključno za potvrde, pojašnjenja ili odobrenja tijekom dugotrajnih zadataka.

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

**Implementacija klijenta (domaćin pruža povratni poziv za traženje ljudskog unosa):**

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

Alat za istraživanje u ovom primjeru demonstracija je protokola, a ne istraživač s umjetnom inteligencijom: simulira napredak i izričito navodi da nije pretraživao izvore niti pozivao model. Kada poslužitelju treba sadržaj generiran modelom, izravno pozovite konfiguriranog pružatelja. Aktualni vodič za migraciju na Agent Framework obustavlja uvođenje novih integracija uzorkovanja MCP-a koje pokreće poslužitelj.

#### Ponovna reprodukcija događaja s pohranom događaja

Poslužitelj prosljeđuje `EventStore` funkciji `MCPServer.streamable_http_app` kako bi transport mogao ponovno reproducirati pohranjene događaje. `SimpleEventStore` nalazi se u memoriji i postoji samo dok traje proces poslužitelja. Klijenti SDK-a 2.x u ovom primjeru ne pohranjuju ID-jeve sesija niti nastavljaju rad nakon ponovnog pokretanja klijentskog procesa.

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

Aplikacija domaćina može se ponovno povezati i zatražiti ponovnu reprodukciju ako zadrži potrebno stanje transporta. Ovaj primjer namjerno ne implementira trajnu pohranu stanja na strani klijenta; produkcijske aplikacije trebaju upotrebljavati aktualni životni ciklus SDK-a i trajnu pohranu zadataka, a ne kopirati naslijeđeni obrazac s datotekom tokena.

### Organizacija koda

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 5:</strong> Arhitektura sustava agenata temeljenog na MCP-u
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

- **`server/server.py`** – MCP poslužitelj s potvrdom putovanja, simuliranim istraživanjem, ažuriranjima napretka i neobaveznom pohranom događaja
- **`client/client.py`** – Interaktivni MCP SDK 2.x klijent s aktualnim sučeljima Streamable HTTP, napretka i traženja ljudskog unosa
- **`client/long_running_client.py`** – Demonstracija obavijesti o napretku bez interakcije
- **`server/event_store.py`** – Implementacije pohrane događaja u memoriji i SQLiteu

## Proširenje na komunikaciju više agenata putem MCP-a

Gornju je implementaciju moguće proširiti na sustave s više agenata tako da se poboljšaju inteligencija i opseg aplikacije domaćina:

- **Inteligentna dekompozicija zadataka**: domaćin analizira složene korisničke zahtjeve i dijeli ih na podzadatke za različite specijalizirane agente
- **Koordinacija više poslužitelja**: domaćin održava veze s više MCP poslužitelja, od kojih svaki izlaže različite mogućnosti agenata
- **Upravljanje stanjem zadataka**: domaćin prati napredak više istodobnih zadataka agenata, upravlja ovisnostima i redoslijedom
- **Otpornost i ponovni pokušaji**: domaćin upravlja kvarovima, implementira logiku ponovnih pokušaja i preusmjerava zadatke kada agenti postanu nedostupni
- **Sinteza rezultata**: domaćin objedinjuje izlaze više agenata u smislene konačne rezultate

Domaćin se razvija od jednostavnog klijenta do inteligentnog orkestratora koji koordinira distribuirane mogućnosti agenata, a pritom zadržava iste temelje protokola MCP.

## Zaključak

Alati MCP-a mogu izlagati napredak i tražiti unos od korisnika, a da pritom ne preuzimaju odgovornost domaćina za pružatelja modela. Stanje klijenta i poslužitelja držite jasno definiranim, a kada zadatak mora preživjeti ponovna pokretanja procesa, upotrebljavajte trajnu pohranu.

## Početak rada

Spremni ste izgraditi vlastiti sustav agent-agent? Slijedite ove korake:

### 1. Pokrenite demonstraciju

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Dostupne naredbe u interaktivnom načinu rada:**

- `travel_agent` – Rezervirajte putovanje uz potvrdu cijene putem traženja ljudskog unosa
- `research_agent` – Simulirajte tijek istraživanja (ne pretražuju se izvori niti poziva model)
- `list` – Prikažite sve dostupne alate
- `help` – Prikažite detaljnu pomoć za naredbe
- `quit` – Izađite iz klijenta

Pokrenite kratku demonstraciju napretka u drugom terminalu pomoću naredbe:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Pohrana događaja u memoriji gubi se kada se poslužitelj zaustavi. Ovaj primjer ne nastavlja rad klijenta nakon ponovnog pokretanja procesa.

### 2. Istražite i proširite

- **Istražite primjere**: pogledajte ovaj [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Pridružite se zajednici**: sudjelujte u raspravama o MCP-u na GitHubu
- **Eksperimentirajte**: počnite s jednostavnim alatom i dodajte obavijesti o napretku, traženje ljudskog unosa i koordinaciju više agenata

Ovo pokazuje kako MCP omogućuje inteligentno ponašanje agenata uz očuvanje jednostavnosti temeljene na alatima.

Sveukupno, specifikacija protokola MCP brzo se razvija; čitatelja se potiče da provjeri službenu web-stranicu dokumentacije za najnovija ažuriranja - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->