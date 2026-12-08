# Gradnja komunikacijskih sistemov med agenti z MCP

> Ta primer uporablja MCP Python SDK 2.3.0 za prikaz Streamable HTTP, posodobitev napredka, pridobivanja človeškega vnosa in pomnilnika dogodkov. Sej odjemalcev ne ohranja med ponovnimi zagoni procesa. Vzorčenje, ki ga sproži strežnik, se ne uporablja; ko strežnik potrebuje vsebino, ustvarjeno z modelom, se neposredno povežite s ponudnikom modela.

MCP ponuja standardni način, kako lahko gostitelji vzpostavijo povezavo z orodji in podatki. Ta primer se osredotoča na aktualne vzorce SDK za Streamable HTTP, obvestila o napredku in pridobivanje človeškega vnosa. Za aktualna navodila za integracijo z Agent Framework glejte [vodnik za migracijo MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Samostojni odjemalec uporablja `ClientSession` za neposreden prikaz povratnih klicev za napredek na ravni protokola in pridobivanje človeškega vnosa. To se razlikuje od vbrizgavanja seje nizke ravni v orodje MCP ogrodja Agent Framework; za orodja MCP, ki jih upravlja ogrodje, uporabite življenjski cikel visoke ravni `mcp.Client`, opisan v vodniku za migracijo.

## Napačna predstava o agentu/orodju

Ker vse več razvijalcev raziskuje orodja z agentskim vedenjem (delujejo dlje časa, lahko med izvajanjem zahtevajo dodaten vnos itd.), je pogosta napačna predstava, da MCP ni primeren predvsem zato, ker so se zgodnji primeri njegovega primitiva za orodja osredotočali na preproste vzorce zahteve in odgovora.

Orodja MCP lahko podpirajo dolgotrajno agentsko vedenje, kadar gostitelj in strežnik implementirata ustrezne funkcije protokola:

- **Pretakanje in delni rezultati**: sprotne posodobitve napredka med izvajanjem
- **Ponovno predvajanje dogodkov**: strežnik lahko zagotovi shrambo dogodkov za podprte poteke ponovne povezave; shramba v tem primeru je v pomnilniku in ni trajna.
- **Trajnost**: trajni viri lahko hranijo stanje opravila med ponovnimi zagoni strežnika, če jih podpira trajna shramba.
- **Več obratov**: pridobivanje človeškega vnosa omogoča strežniku, da zahteva vnos človeka. Za vsebino, ustvarjeno z modelom, pokličite ponudnika neposredno, namesto da zaženete nove integracije vzorčenja, ki jih sproži strežnik.

Te funkcije je mogoče združiti za omogočanje kompleksnih agentskih in večagentskih aplikacij, ki so vse uvedene v protokolu MCP.

Za referenco bomo agenta imenovali »orodje«, ki je na voljo v strežniku MCP. To pomeni, da obstaja gostiteljska aplikacija, ki implementira odjemalca MCP, vzpostavi sejo s strežnikom MCP in lahko pokliče agenta.

## Kaj naredi orodje MCP »agentsko«?

Preden se lotimo implementacije, opredelimo, katere infrastrukturne zmogljivosti so potrebne za podporo dolgotrajnim agentom.

> Agenta bomo opredelili kot entiteto, ki lahko dlje časa deluje samostojno in obvladuje kompleksna opravila, pri katerih je lahko potrebnih več interakcij ali prilagoditev na podlagi povratnih informacij v realnem času.

### 1. Pretakanje in delni rezultati

Tradicionalni vzorci zahteve in odgovora niso primerni za dolgotrajna opravila. Agenti morajo zagotavljati:

- Posodobitve napredka v realnem času
- Vmesne rezultate

**Podpora MCP**: obvestila o posodobitvah virov omogočajo pretakanje delnih rezultatov, vendar je treba zasnovo skrbno načrtovati, da se izognemo sporom z modelom zahteve/odgovora 1 : 1 v JSON-RPC.

| Funkcija                    | Primer uporabe                                                                                                                                                                 | Podpora MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Posodobitve napredka v realnem času | Uporabnik zahteva opravilo za migracijo kodne zbirke. Agent pretaka napredek: »10 % – analiza odvisnosti ... 25 % – pretvorba datotek TypeScript ... 50 % – posodabljanje uvozov ...« | ✅ Obvestila o napredku                                                                  |
| Delni rezultati            | Opravilo »Ustvari knjigo« pretaka delne rezultate, npr. 1) zasnovo pripovednega loka, 2) seznam poglavij, 3) posamezno dokončano poglavje. Gostitelj lahko na kateri koli stopnji pregleda ali prekliče opravilo oziroma ga usmeri drugam. | ✅ Obvestila je mogoče »razširiti« tako, da vključujejo delne rezultate; glejte predloga v PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 1:</strong> Ta diagram prikazuje, kako agent MCP med dolgotrajnim opravilom gostiteljski aplikaciji pretaka posodobitve napredka in delne rezultate v realnem času, kar uporabniku omogoča sprotno spremljanje izvajanja.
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

### 2. Možnost nadaljevanja

Agenti morajo znati ustrezno obravnavati prekinitve omrežne povezave:

- Ponovna povezava po odklopu odjemalca
- Nadaljevanje tam, kjer so končali (ponovna dostava sporočil)

**Podpora MCP**: Streamable HTTP lahko ponovno predvaja shranjene dogodke, kadar strežnik zagotavlja shrambo dogodkov. `SimpleEventStore` v tem repozitoriju je v pomnilniku, zato se njegova vsebina izgubi, ko se strežnik ustavi. Primeri odjemalcev SDK 2.x tukaj pokrivajo aktivne povezave; ne shranjujejo ID-jev sej odjemalcev in ne nadaljujejo odjemalskega procesa po ponovnem zagonu.

| Funkcija      | Primer uporabe                                                                                                                                                   | Podpora MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Ponovno predvajanje dogodkov | Odjemalec se znova poveže, medtem ko strežnik še vedno deluje, in zahteva dogodke za shranjenim ID-jem dogodka. | ✅ Streamable HTTP lahko ponovno predvaja dogodke, ko je konfigurirana shramba dogodkov; ta primer uporablja shrambo v pomnilniku. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 2:</strong> Ta diagram prikazuje vzorec ponovnega predvajanja dogodkov na strani strežnika. Shramba v pomnilniku v tem primeru ne preživi ponovnega zagona strežnika, odjemalec pa ne ohranja stanja seje.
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

Dolgotrajni agenti potrebujejo trajno stanje:

- Rezultati se ohranijo po ponovnem zagonu strežnika
- Stanje je mogoče pridobiti zunaj pasu
- Sledenje napredku med sejami

**Podpora MCP**: MCP zdaj podpira vrsto vrnitve Resource link za klice orodij. Ena od možnih zasnov danes je, da orodje ustvari vir in takoj vrne povezavo do njega. Orodje lahko nato v ozadju nadaljuje obravnavo opravila in posodablja vir. Odjemalec se lahko odloči, da bo preverjal stanje tega vira in pridobival delne ali celotne rezultate (glede na posodobitve virov, ki jih zagotovi strežnik), ali pa se naroči na obvestila o posodobitvah vira.

Ena od omejitev je, da lahko preverjanje virov ali naročanje na posodobitve porablja vire, kar lahko pri večjem obsegu povzroča težave. Obstaja odprt predlog skupnosti (vključno z #992), ki raziskuje možnost uporabe spletnih kavljev ali sprožilcev, s katerimi lahko strežnik obvesti odjemalca/gostiteljsko aplikacijo o posodobitvah.

| Funkcija    | Primer uporabe                                                                                                                                        | Podpora MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Trajnost | Strežnik se zruši med opravilom selitve podatkov. Rezultati in napredek se ohranijo po ponovnem zagonu, odjemalec pa lahko preveri stanje in nadaljuje z uporabo trajnega vira. | ✅ Povezave do virov s trajno shrambo in obvestili o stanju |

Danes je pogost vzorec zasnova orodja, ki ustvari vir in takoj vrne povezavo do njega. Orodje lahko nato v ozadju obravnava opravilo, pošilja obvestila o virih, ki služijo kot posodobitve napredka ali vključujejo delne rezultate, ter po potrebi posodablja vsebino vira.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 3:</strong> Ta diagram prikazuje, kako agenti MCP uporabljajo trajne vire in obvestila o stanju, da zagotovijo preživetje dolgotrajnih opravil po ponovnih zagonih strežnika, kar odjemalcem omogoča preverjanje napredka in pridobivanje rezultatov tudi po napakah.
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

### 4. Interakcije v več obratih

Agenti pogosto potrebujejo dodatne vnose med izvajanjem:

- Pojasnilo ali odobritev človeka
- Pomoč UI pri kompleksnih odločitvah
- Dinamično prilagajanje parametrov

**Podpora MCP**: pridobivanje človeškega vnosa omogoča vnos človeka. Vodnik za migracijo Agent Framework odsvetuje nove integracije vzorčenja MCP, ki jih sproži strežnik; ko je potrebna vsebina, ustvarjena z UI, strežnik neposredno pokliče ponudnika modela.

| Funkcija                 | Primer uporabe                                                                                                                                     | Podpora MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interakcije v več obratih | Agent za rezervacije potovanj pred dokončanjem rezervacije od uporabnika zahteva potrditev cene. | ✅ Pridobivanje človeškega vnosa |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 4:</strong> Ta diagram prikazuje, kako lahko strežnik MCP med izvajanjem zahteva vnos človeka; klici modela ostajajo odgovornost aplikacije/ponudnika.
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

## Implementacija dolgotrajnih agentov v MCP – pregled kode

Ta primer uporablja MCP Python SDK 2.3.0 s Streamable HTTP. Prikazuje obvestila o napredku in pridobivanje človeškega vnosa; strežnik vključuje tudi shrambo dogodkov v pomnilniku za prikaz ponovnega predvajanja dogodkov. Interaktivni odjemalec ne shranjuje ID-jev sej in po ponovnem zagonu procesa ne nadaljuje delovanja.

Natančneje, implementiramo strežnik z dvema glavnima agentskima orodjema:

- **Potovalni agent** – simulira storitev za rezervacije potovanj s potrditvijo cene prek pridobivanja človeškega vnosa
- **Raziskovalni agent** – simulira raziskovalni potek dela in sporoči, da ne poizveduje po virih ali modelu

Obe orodji prikazujeta posodobitve napredka. Potovalno orodje prek pridobivanja človeškega vnosa zahteva tudi potrditev človeka. Raziskovalno orodje se namerno izogiba vzorčenju, ki ga sproži strežnik; produkcijski strežniki naj neposredno pokličejo svojega ponudnika modela.

### Ključni koncepti implementacije

Naslednji razdelki prikazujejo implementacijo agenta na strani strežnika in obravnavo na strani gostitelja za vsako zmožnost:

#### Pretakanje in posodobitve napredka – stanje opravila v realnem času

Pretakanje agentom omogoča, da med dolgotrajnimi opravili zagotavljajo posodobitve napredka v realnem času ter uporabnike obveščajo o stanju opravila in vmesnih rezultatih.

**Implementacija strežnika (agent pošilja obvestila o napredku):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementacija odjemalca (gostitelj prejema posodobitve napredka):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Pridobivanje človeškega vnosa – zahtevanje uporabniškega vnosa

Pridobivanje človeškega vnosa agentom omogoča, da med izvajanjem zahtevajo uporabniški vnos. To je bistveno za potrditve, pojasnila ali odobritve med dolgotrajnimi opravili.

**Implementacija strežnika (agent zahteva potrditev):**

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

**Implementacija odjemalca (gostitelj zagotovi povratni klic za pridobivanje človeškega vnosa):**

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

#### Klici modela

Raziskovalno orodje v tem primeru je prikaz protokola, ne pa raziskovalec z UI: simulira napredek in izrecno sporoči, da ni poizvedovalo po virih ali modelu. Ko strežnik potrebuje vsebino, ustvarjeno z modelom, neposredno pokliče konfiguriranega ponudnika. Aktualni vodnik za migracijo Agent Framework odsvetuje nove integracije vzorčenja MCP, ki jih sproži strežnik.

#### Ponovno predvajanje dogodkov s shrambo dogodkov

Strežnik posreduje `EventStore` v `MCPServer.streamable_http_app`, da lahko transport ponovno predvaja shranjene dogodke. `SimpleEventStore` je v pomnilniku in obstaja samo, dokler deluje proces strežnika. Odjemalci SDK 2.x v tem primeru ne shranjujejo ID-jev sej in po ponovnem zagonu odjemalskega procesa ne nadaljujejo delovanja.

**Implementacija shrambe dogodkov (strežnik hrani stanje seje):**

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

Gostiteljska aplikacija se lahko znova poveže in zahteva ponovno predvajanje, če ohrani zahtevano stanje transporta. Ta primer namerno ne implementira shranjevanja stanja na strani odjemalca; produkcijske aplikacije naj namesto kopiranja starega vzorca z datotekami žetonov uporabljajo aktualni življenjski cikel SDK in trajno shrambo opravil.

### Organizacija kode

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 5:</strong> Arhitektura sistema agentov, ki temelji na MCP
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

- **`server/server.py`** – strežnik MCP s potrditvijo potovanja, simuliranim raziskovanjem, posodobitvami napredka in izbirno shrambo dogodkov
- **`client/client.py`** – interaktivni odjemalec MCP SDK 2.x z aktualnimi API-ji za Streamable HTTP, napredek in pridobivanje človeškega vnosa
- **`client/long_running_client.py`** – predstavitev obvestil o napredku brez interakcije
- **`server/event_store.py`** – implementaciji shrambe dogodkov v pomnilniku in SQLite

## Razširitev na komunikacijo med več agenti v MCP

Zgornjo implementacijo je mogoče razširiti v večagentske sisteme z izboljšanjem inteligence in obsega gostiteljske aplikacije:

- **Inteligentna razčlenitev opravil**: gostitelj analizira kompleksne uporabniške zahteve in jih razdeli na podopravila za različne specializirane agente
- **Usklajevanje več strežnikov**: gostitelj vzdržuje povezave z več strežniki MCP, od katerih vsak ponuja različne zmogljivosti agentov
- **Upravljanje stanja opravil**: gostitelj spremlja napredek več sočasnih opravil agentov ter upravlja odvisnosti in zaporedje
- **Odpornost in ponovni poskusi**: gostitelj upravlja napake, implementira logiko ponovnih poskusov in preusmerja opravila, ko agenti niso na voljo
- **Sinteza rezultatov**: gostitelj združuje rezultate več agentov v skladne končne rezultate

Gostitelj se iz preprostega odjemalca razvije v inteligentnega orkestratorja, ki usklajuje porazdeljene zmogljivosti agentov, obenem pa ohranja isto osnovo protokola MCP.

## Sklep

Orodja MCP lahko prikazujejo napredek in zahtevajo uporabniški vnos, ne da bi prevzela odgovornost gostitelja za ponudnika modela. Stanje odjemalca/strežnika naj bo jasno določeno, za opravila, ki morajo preživeti ponovni zagon procesa, pa uporabite trajno shrambo.

## Začetek

Ste pripravljeni zgraditi svoj sistem agent2agent? Sledite tem korakom:

### 1. Zaženite predstavitev

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Razpoložljivi ukazi v interaktivnem načinu:**

- `travel_agent` – rezervirajte potovanje s potrditvijo cene prek pridobivanja človeškega vnosa
- `research_agent` – simulirajte raziskovalni potek dela (viri in model se ne poizvedujejo)
- `list` – prikažite vsa razpoložljiva orodja
- `help` – prikažite podrobno pomoč za ukaze
- `quit` – zaprite odjemalca

Kratko predstavitev napredka zaženite v drugem terminalu z ukazom:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Shramba dogodkov v pomnilniku se izgubi, ko se strežnik ustavi. Ta primer ne nadaljuje delovanja odjemalca po ponovnem zagonu procesa.

### 2. Raziščite in razširite

- **Raziščite primere**: oglejte si ta [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Pridružite se skupnosti**: sodelujte v razpravah o MCP na GitHubu
- **Eksperimentirajte**: začnite s preprostim orodjem ter dodajte obvestila o napredku, pridobivanje človeškega vnosa in usklajevanje več agentov

To prikazuje, kako MCP omogoča inteligentno vedenje agentov, hkrati pa ohranja preprostost, ki temelji na orodjih.

Na splošno se specifikacija protokola MCP hitro razvija; bralcem priporočamo, da za najnovejše posodobitve obiščejo uradno spletno mesto z dokumentacijo - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->