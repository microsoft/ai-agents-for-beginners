# Gradnja komunikacijskih sistemov med agenti z MCP

> Ta primer uporablja MCP Python SDK 2.3.0 za prikaz Streamable HTTP, posodobitev napredka, pridobivanja uporabniškega vnosa in pomnilnika dogodkov v pomnilniku. Sej odjemalca ne ohrani po ponovnem zagonu procesa. Vzorčenje, ki ga sproži strežnik, se ne uporablja; kadar strežnik potrebuje vsebino, ustvarjeno z modelom, se neposredno povežite s ponudnikom modela.

MCP zagotavlja standarden način, kako se gostitelji povezujejo z orodji in podatki. Ta primer se osredotoča na aktualne vzorce SDK za Streamable HTTP, obvestila o napredku in pridobivanje uporabniškega vnosa. Za aktualna navodila za integracijo z Agent Framework glejte [vodnik za migracijo MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Samostojni odjemalec uporablja `ClientSession` za neposreden prikaz povratnih klicev za napredek in pridobivanje uporabniškega vnosa na ravni protokola. To je ločeno od posredovanja nizkonivojske seje orodju MCP v Agent Framework; za orodja MCP, ki jih upravlja ogrodje, uporabite visok nivo `mcp.Client` življenjskega cikla, opisanega v vodniku za migracijo.

## Napačno razumevanje agenta/in orodja

Ko vse več razvijalcev raziskuje orodja z agentskim vedenjem ((dolgotrajno delovanje, možnost, da je med izvajanjem potreben dodaten vnos itd.)), je pogosto napačno prepričanje, da MCP zanje ni primeren predvsem zato, ker so se zgodnji primeri primitiva orodij osredotočali na preproste vzorce zahteva–odgovor.

Orodja MCP lahko podpirajo dolgotrajno agentsko vedenje, kadar gostitelj in strežnik implementirata ustrezne funkcije protokola:

- **Pretakanje in delni rezultati**: Posodobitve napredka v realnem času med izvajanjem
- **Ponovno predvajanje dogodkov**: Strežnik lahko za podprte načine ponovne povezave zagotovi shrambo dogodkov; shramba v tem primeru je v pomnilniku in ni trajna.
- **Trajnost**: Trajni viri lahko ohranijo stanje opravila med ponovnimi zagoni strežnika, če jih podpira trajna shramba.
- **Večizmenjavno delovanje**: Pridobivanje uporabniškega vnosa strežniku omogoča, da zaprosi za človeški vnos. Za vsebino, ustvarjeno z modelom, pokličite ponudnika neposredno, namesto da bi uvajali nove integracije vzorčenja, ki ga sproži strežnik.

Te funkcije je mogoče združiti in tako omogočiti kompleksne agentske in večagentske aplikacije, vse uvedene prek protokola MCP.

Za lažje razumevanje bomo agenta opredelili kot »orodje«, ki je na voljo v strežniku MCP. To predpostavlja gostiteljsko aplikacijo, ki implementira odjemalca MCP, vzpostavi sejo s strežnikom MCP in lahko pokliče agenta.

## Kaj naredi orodje MCP »agentsko«?

Preden se lotimo implementacije, opredelimo infrastrukturne zmožnosti, potrebne za podporo dolgotrajnim agentom.

> Agenta bomo opredelili kot entiteto, ki lahko dlje časa deluje samostojno in obravnava kompleksna opravila, ki lahko zahtevajo več interakcij ali prilagoditve na podlagi povratnih informacij v realnem času.

### 1. Pretakanje in delni rezultati

Tradicionalni vzorci zahteva–odgovor niso primerni za dolgotrajna opravila. Agenti morajo zagotavljati:

- Posodobitve napredka v realnem času
- Vmesne rezultate

**Podpora MCP**: Obvestila o posodobitvah virov omogočajo pretakanje delnih rezultatov, vendar je potrebna skrbna zasnova, da se preprečijo konflikti z modelom zahteva/–odgovor 1:1 v JSON-RPC.

| Funkcija                    | Primer uporabe                                                                                                                                                                       | Podpora MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Posodobitve napredka v realnem času | Uporabnik zahteva migracijo kodne zbirke. Agent pretaka napredek: »10 % – analiza odvisnosti ... 25 % – pretvorba datotek TypeScript ... 50 % – posodabljanje uvozov ...«          | ✅ Obvestila o napredku                                                                  |
| Delni rezultati            | Opravilo »Ustvari knjigo« pretaka delne rezultate, npr. 1) oris zgodbe, 2) seznam poglavij, 3) vsako poglavje, ko je dokončano. Gostitelj lahko na kateri koli stopnji pregleda, prekliče ali preusmeri opravilo. | ✅ Obvestila je mogoče »razširiti« tako, da vključujejo delne rezultate; glejte predloge v PR 383 in 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 1:</strong> Diagram prikazuje, kako agent MCP med dolgotrajnim opravilom gostiteljski aplikaciji pretaka posodobitve napredka in delne rezultate v realnem času ter uporabniku omogoča sprotno spremljanje izvajanja.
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

### 2. Nadaljevanje izvajanja

Agenti se morajo znati ustrezno odzvati na prekinitve omrežne povezave:

- Ponovna povezava po (prekinitvi povezave odjemalca) odjemalca
- Nadaljevanje tam, kjer so končali (ponovni dostavi sporočila)

**Podpora MCP**: Streamable HTTP lahko ponovno predvaja shranjene dogodke, če strežnik zagotavlja shrambo dogodkov. Shramba v tem repozitoriju `SimpleEventStore` je v pomnilniku, zato se njena vsebina izgubi, ko se strežnik ustavi. Primeri odjemalca SDK 2.x v tem repozitoriju pokrivajo aktivne povezave; ne ohranijo ID-jev sej odjemalca in ne nadaljujejo delovanja odjemalca po ponovnem zagonu procesa.

| Funkcija      | Primer uporabe                                                                                                                                                   | Podpora MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Ponovno predvajanje dogodkov | Odjemalec se znova poveže, medtem ko strežnik še deluje, in zahteva dogodke za shranjenim ID-jem dogodka. | ✅ Streamable HTTP lahko ponovno predvaja dogodke, če je konfigurirana shramba dogodkov; ta primer uporablja shrambo v pomnilniku. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 2:</strong> Diagram prikazuje vzorec ponovnega predvajanja dogodkov na strani strežnika. Shramba v pomnilniku iz tega primera ne preživi ponovnega zagona strežnika, odjemalec pa ne ohrani stanja seje.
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
- Spremljanje napredka v več sejah

**Podpora MCP**: MCP zdaj podpira vrsto vrnitve »povezava do vira« za klice orodij. Trenutno je ena od možnosti zasnova orodja, ki ustvari vir in takoj vrne povezavo do njega. Orodje lahko nato še naprej obravnava opravilo v ozadju in posodablja vir. Odjemalec se lahko odloči, da bo stanje vira preverjal s poizvedbami ter tako pridobival delne ali celotne rezultate (glede na posodobitve vira, ki jih zagotovi strežnik,) ali pa se naroči na vir in prejema obvestila o posodobitvah.

Ena od omejitev je, da lahko preverjanje virov s poizvedbami ali naročanje na posodobitve porablja sredstva, kar ima lahko posledice pri večjem obsegu. Obstaja odprt predlog skupnosti (vključno s predlogom #992) za raziskovanje možnosti uporabe spletnih kavljev ali sprožilcev, ki jih strežnik lahko pokliče, da odjemalca obvesti o posodobitvah/gostiteljske aplikacije.

| Funkcija    | Primer uporabe                                                                                                                                        | Podpora MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Trajnost | Strežnik se zruši med opravilom migracije podatkov. Rezultati in napredek se ohranijo po ponovnem zagonu, odjemalec pa lahko preveri stanje in nadaljuje z uporabo trajnega vira. | ✅ Povezave do virov s trajno shrambo in obvestili o stanju |

Trenutno je pogost vzorec zasnova orodja, ki ustvari vir in takoj vrne povezavo do njega. Orodje lahko v ozadju obravnava opravilo, pošilja obvestila o viru, ki služijo kot posodobitve napredka ali vključujejo delne rezultate, ter po potrebi posodablja vsebino vira.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 3:</strong> Diagram prikazuje, kako agenti MCP uporabljajo trajne vire in obvestila o stanju, da dolgotrajna opravila preživijo ponovne zagone strežnika, odjemalci pa lahko tudi po napakah preverijo napredek in pridobijo rezultate.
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

### 4. Večizmenjavne interakcije

Agenti pogosto potrebujejo dodaten vnos med izvajanjem:

- Človeško pojasnilo ali odobritev
- Pomoč umetne inteligence pri kompleksnih odločitvah
- Dinamična prilagoditev parametrov

**Podpora MCP**: Pridobivanje uporabniškega vnosa omogoča človeški vnos. Vodnik za migracijo Agent Framework odsvetuje nove integracije vzorčenja MCP, ki ga sproži strežnik; kadar je potrebna vsebina, ustvarjena z umetno inteligenco, naj strežnik neposredno pokliče ponudnika modela.

| Funkcija                 | Primer uporabe                                                                                                                                     | Podpora MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Večizmenjavne interakcije | Agent za rezervacijo potovanj pred zaključkom transakcije rezervacije od uporabnika zahteva potrditev cene. | ✅ Pridobivanje človeškega vnosa |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 4:</strong> Diagram prikazuje, kako lahko strežnik MCP med izvajanjem zahteva človeški vnos; klici modela ostajajo odgovornost/ponudnika aplikacije.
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

Ta primer uporablja MCP Python SDK 2.3.0 s Streamable HTTP. Prikazuje obvestila o napredku in pridobivanje uporabniškega vnosa; strežnik vključuje tudi shrambo dogodkov v pomnilniku za prikaz ponovnega predvajanja dogodkov. Interaktivni odjemalec ne ohrani ID-jev sej in po ponovnem zagonu procesa ne nadaljuje delovanja.

Natančneje, implementiramo strežnik z dvema glavnima orodjema agenta:

- **Agent za potovanja** - Simulira storitev rezervacije potovanj s potrditvijo cene prek pridobivanja uporabniškega vnosa
- **Raziskovalni agent** - Simulira raziskovalni potek dela in sporoči, da ne poizveduje po virih ali modelu

Obe orodji prikazujeta posodobitve napredka. Orodje za potovanja zahteva tudi človeško potrditev prek pridobivanja uporabniškega vnosa. Raziskovalno orodje se namenoma izogiba vzorčenju, ki ga sproži strežnik; produkcijski strežniki naj neposredno pokličejo svojega ponudnika modela.

### Ključni koncepti implementacije

V naslednjih razdelkih so prikazani implementacija agenta na strani strežnika in obravnava na strani gostitelja za posamezne zmožnosti:

#### Pretakanje in posodobitve napredka – stanje opravila v realnem času

Pretakanje agentom omogoča, da med dolgotrajnimi opravili zagotavljajo posodobitve napredka v realnem času, uporabnike pa obveščajo o stanju opravila in vmesnih rezultatih.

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

#### Pridobivanje uporabniškega vnosa – zahteva za vnos uporabnika

Pridobivanje uporabniškega vnosa agentom omogoča, da med izvajanjem zahtevajo uporabniški vnos. To je bistveno za potrditve, pojasnila ali odobritve med dolgotrajnimi opravili.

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

**Implementacija odjemalca (gostitelj zagotovi povratni klic za pridobivanje uporabniškega vnosa):**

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

Raziskovalno orodje v tem primeru je prikaz protokola, ne raziskovalec z umetno inteligenco: simulira napredek in izrecno sporoči, da ni poizvedovalo po virih ali modelu. Kadar strežnik potrebuje vsebino, ustvarjeno z modelom, naj neposredno pokliče konfiguriranega ponudnika. Trenutni vodnik za migracijo Agent Framework odsvetuje nove integracije vzorčenja MCP, ki ga sproži strežnik.

#### Ponovno predvajanje dogodkov s shrambo dogodkov

Strežnik posreduje `EventStore` transportu `MCPServer.streamable_http_app` tako da lahko prenos ponovno predvaja shranjene dogodke. `SimpleEventStore` Shramba je v pomnilniku in obstaja samo toliko časa kot strežniški proces. Odjemalci SDK 2.x v tem primeru ne ohranijo ID-jev sej in po ponovnem zagonu procesa odjemalca ne nadaljujejo delovanja.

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

Gostiteljska aplikacija se lahko znova poveže in zahteva ponovno predvajanje, če ohrani zahtevano stanje prenosa. Ta primer namenoma ne implementira trajne hrambe stanja na strani odjemalca; produkcijske aplikacije naj uporabljajo aktualni življenjski cikel SDK in trajno shrambo opravil, namesto da posnemajo zastareli vzorec datoteke z žetonom.

### Organizacija kode

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Slika 5:</strong> Arhitektura agentskega sistema na osnovi MCP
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

- **`server/server.py`** - Strežnik MCP s potrjevanjem rezervacij potovanj, simuliranim raziskovanjem, posodobitvami napredka in izbirno shrambo dogodkov
- **`client/client.py`** - Interaktivni odjemalec MCP SDK 2.x z aktualnimi API-ji za Streamable HTTP, napredek in pridobivanje uporabniškega vnosa
- **`client/long_running_client.py`** - Neinteraktivni prikaz obvestil o napredku
- **`server/event_store.py`** - Implementaciji shrambe dogodkov v pomnilniku in SQLite

## Razširitev na večagentsko komunikacijo v MCP

Zgornjo implementacijo je mogoče razširiti v večagentske sisteme, tako da se povečata inteligentnost in obseg delovanja gostiteljske aplikacije:

- **Inteligentna razčlenitev opravil**: Gostitelj analizira kompleksne zahteve uporabnika in jih razdeli na podopravila za različne specializirane agente
- **Usklajevanje več strežnikov**: Gostitelj vzdržuje povezave z več strežniki MCP, od katerih vsak ponuja različne zmogljivosti agentov
- **Upravljanje stanja opravil**: Gostitelj spremlja napredek več sočasnih opravil agentov ter obravnava odvisnosti in zaporedje izvajanja
- **Odpornost in ponovni poskusi**: Gostitelj upravlja napake, izvaja logiko ponovnih poskusov in preusmerja opravila, ko agenti niso na voljo
- **Sinteza rezultatov**: Gostitelj združuje rezultate več agentov v skladne končne rezultate

Gostitelj se iz preprostega odjemalca razvije v inteligentnega orkestratorja, ki usklajuje porazdeljene zmogljivosti agentov in hkrati ohranja isto osnovo protokola MCP.

## Sklep

Orodja MCP lahko prikazujejo napredek in zahtevajo uporabniški vnos, ne da bi prevzela odgovornost gostitelja za ponudnika modela. Stanje odjemalca/in strežnika naj bo jasno opredeljeno, za opravila, ki morajo preživeti ponovni zagon procesa, pa uporabite trajno shrambo.

## Začetek

Ste pripravljeni zgraditi svoj sistem agent2agent? Sledite tem korakom:

### 1. Zaženite predstavitev

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Ukazi, ki so na voljo v interaktivnem načinu:**

- `travel_agent` - Rezervirajte potovanje s potrditvijo cene prek pridobivanja uporabniškega vnosa
- `research_agent` - Simulirajte raziskovalni potek dela (viri ali modeli niso poizvedovani)
- `list` - Prikažite vsa razpoložljiva orodja
- `help` - Prikažite podrobno pomoč za ukaze
- `quit` - Zaprite odjemalca

Kratko predstavitev napredka zaženite v drugem terminalu z ukazom:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Shramba dogodkov v pomnilniku se izgubi, ko se strežnik ustavi. Primer po ponovnem zagonu procesa ne nadaljuje delovanja odjemalca.

### 2. Raziščite in razširite

- **Raziščite primere**: Oglejte si ta [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Pridružite se skupnosti**: Sodelujte v razpravah o MCP na GitHubu
- **Eksperimentirajte**: Začnite s preprostim orodjem ter dodajte obvestila o napredku, pridobivanje uporabniškega vnosa in usklajevanje več agentov

To prikazuje, kako MCP omogoča inteligentno vedenje agentov, hkrati pa ohranja preprostost, ki temelji na uporabi orodij.

Na splošno se specifikacija protokola MCP hitro razvija; bralcu priporočamo, da za najnovejše posodobitve obišče uradno spletno mesto z dokumentacijo - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->