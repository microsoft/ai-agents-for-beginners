# Bygga kommunikationssystem mellan agenter med MCP

> Det här exemplet använder MCP Python SDK 2.3.0 för att demonstrera Streamable HTTP, förloppsuppdateringar, mänsklig elicitering och ett händelselager i minnet. Klientsessioner sparas inte mellan omstarter av processen. Sampling initierad av servern används inte; anslut en modellprovider direkt när servern behöver modellgenererat innehåll.

MCP tillhandahåller ett standardiserat sätt för värdar att ansluta till verktyg och data. Det här exemplet fokuserar på aktuella SDK-mönster för Streamable HTTP, förloppsaviseringar och elicitering. Aktuell vägledning om integrering med Agent Framework finns i [migreringsguiden för MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Den fristående klienten använder `ClientSession` för att demonstrera återanrop för förlopp och elicitering direkt på protokollnivå. Detta skiljer sig från att injicera en lågnivåsession i ett Agent Framework MCP-verktyg; för ramverkshanterade MCP-verktyg använder du högnivålivscykeln `mcp.Client` som beskrivs i migreringsguiden.

## Missuppfattningen om agenter och verktyg

När fler utvecklare utforskar verktyg med agentbeteenden (körs under långa perioder, kan kräva ytterligare indata under körningen osv.) är en vanlig missuppfattning att MCP främst är olämpligt eftersom tidiga exempel på dess verktygsprimitiv fokuserade på enkla förfrågnings- och svarsmönster.

MCP-verktyg kan stödja agentbeteenden som körs länge när värden och servern implementerar relevanta protokollfunktioner:

- **Strömning och delresultat**: Förloppsuppdateringar i realtid under körning
- **Händelseuppspelning**: En server kan tillhandahålla ett händelselager för återanslutningsflöden som stöds; det här exemplets lager finns i minnet och är inte beständigt.
- **Beständighet**: Beständiga resurser kan behålla uppgiftstillstånd mellan omstarter av servern när de stöds av beständig lagring.
- **Flera turer**: Elicitering låter en server begära indata från en människa. För modellgenererat innehåll anropar du en provider direkt i stället för att starta nya integrationer för sampling initierad av servern.

Dessa funktioner kan kombineras för att möjliggöra komplexa agentbaserade tillämpningar och tillämpningar med flera agenter, alla distribuerade på MCP-protokollet.

Som referens kommer vi att kalla en agent för ett "verktyg" som är tillgängligt på en MCP-server. Detta innebär att det finns ett värdprogram som implementerar en MCP-klient som upprättar en session med MCP-servern och kan anropa agenten.

## Vad gör ett MCP-verktyg "agentbaserat"?

Innan vi går in på implementeringen ska vi fastställa vilka infrastrukturfunktioner som krävs för att stödja agenter som körs länge.

> Vi definierar en agent som en enhet som kan arbeta autonomt under längre perioder och hantera komplexa uppgifter som kan kräva flera interaktioner eller justeringar baserade på återkoppling i realtid.

### 1. Strömning och delresultat

Traditionella förfrågnings- och svarsmönster fungerar inte för uppgifter som körs länge. Agenter behöver tillhandahålla:

- Förloppsuppdateringar i realtid
- Mellanliggande resultat

**MCP-stöd**: Resursuppdateringsaviseringar möjliggör strömning av delresultat, men det kräver noggrann utformning för att undvika konflikter med JSON-RPC:s 1:1-modell för förfrågningar och svar.

| Funktion                   | Användningsfall                                                                                                                                                                    | MCP-stöd                                                                                  |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Förloppsuppdateringar i realtid | Användaren begär en migreringsuppgift för en kodbas. Agenten strömmar förloppet: "10 % – Analyserar beroenden... 25 % – Konverterar TypeScript-filer... 50 % – Uppdaterar importer..." | ✅ Förloppsaviseringar                                                                  |
| Delresultat            | Uppgiften "Generera en bok" strömmar delresultat, t.ex. 1) Berättelsebågens disposition, 2) Kapitellista, 3) Varje kapitel när det är klart. Värden kan granska, avbryta eller styra om i varje skede. | ✅ Aviseringar kan "utökas" till att inkludera delresultat, se förslag i PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 1:</strong> Det här diagrammet visar hur en MCP-agent strömmar förloppsuppdateringar och delresultat i realtid till värdprogrammet under en uppgift som körs länge, så att användaren kan övervaka körningen i realtid.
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

### 2. Återupptagbarhet

Agenter måste hantera nätverksavbrott på ett smidigt sätt:

- Återanslutning efter frånkoppling (av klienten)
- Fortsättning där de slutade (omleverans av meddelanden)

**MCP-stöd**: Streamable HTTP kan spela upp lagrade händelser när servern tillhandahåller ett händelselager. Det här arkivets `SimpleEventStore` finns i minnet, så innehållet går förlorat när servern stoppas. SDK 2.x-klientexemplen här omfattar aktiva anslutningar; de sparar inte klientens sessions-ID:n eller återupptar en klientprocess efter omstart.

| Funktion      | Användningsfall                                                                                                                                                   | MCP-stöd                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Händelseuppspelning | En klient återansluter medan servern fortfarande körs och begär händelser efter ett lagrat händelse-ID. | ✅ Streamable HTTP kan spela upp händelser när ett händelselager har konfigurerats; det här exemplet använder lagring i minnet. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 2:</strong> Det här diagrammet visar mönstret för händelseuppspelning på serversidan. Exemplet lagrar data i minnet, så de finns inte kvar efter en omstart av servern, och klienten sparar inte sessionstillstånd.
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

### 3. Beständighet

Agenter som körs länge behöver beständigt tillstånd:

- Resultat överlever omstarter av servern
- Status kan hämtas separat
- Förloppsspårning mellan sessioner

**MCP-stöd**: MCP stöder nu returtypen resurslänk för verktygsanrop. En möjlig metod är i dag att utforma ett verktyg som skapar en resurs och omedelbart returnerar en resurslänk. Verktyget kan fortsätta att hantera uppgiften i bakgrunden och uppdatera resursen. Klienten kan i sin tur välja att avfråga resursens tillstånd för att få delresultat eller fullständiga resultat (baserat på vilka resursuppdateringar servern tillhandahåller), eller prenumerera på resursen för att få uppdateringsaviseringar.

En begränsning här är att avfrågning av resurser eller prenumeration på uppdateringar kan förbruka resurser, vilket kan få konsekvenser i stor skala. Det finns ett öppet förslag från communityn (bland annat #992) som undersöker möjligheten att inkludera webhooks eller utlösare som servern kan anropa för att meddela klienten/värdprogrammet om uppdateringar.

| Funktion    | Användningsfall                                                                                                                                        | MCP-stöd                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Beständighet | Servern kraschar under en datamigreringsuppgift. Resultat och förlopp finns kvar efter omstarten, och klienten kan kontrollera status och fortsätta från den beständiga resursen. | ✅ Resurslänkar med beständig lagring och statusaviseringar |

I dag är ett vanligt mönster att utforma ett verktyg som skapar en resurs och omedelbart returnerar en resurslänk. Verktyget kan hantera uppgiften i bakgrunden, utfärda resursaviseringar som fungerar som förloppsuppdateringar eller innehåller delresultat samt uppdatera innehållet i resursen efter behov.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 3:</strong> Det här diagrammet visar hur MCP-agenter använder beständiga resurser och statusaviseringar för att säkerställa att uppgifter som körs länge överlever omstarter av servern, så att klienter kan kontrollera förloppet och hämta resultat även efter fel.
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

### 4. Interaktioner med flera turer

Agenter behöver ofta ytterligare indata under körningen:

- Förtydliganden eller godkännanden från människor
- AI-hjälp vid komplexa beslut
- Dynamiska parameterjusteringar

**MCP-stöd**: Elicitering stöder mänsklig indata. Migreringsguiden för Agent Framework avråder från nya integrationer för sampling initierad av servern; anropa modellprovidern direkt från servern när AI-genererat innehåll behövs.

| Funktion                 | Användningsfall                                                                                                                                     | MCP-stöd                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interaktioner med flera turer | En resebokningsagent ber användaren bekräfta priset innan bokningstransaktionen slutförs. | ✅ Elicitering för mänsklig indata |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 4:</strong> Det här diagrammet visar hur en MCP-server kan begära indata från en människa under körningen; modellanrop förblir applikationens/providers ansvar.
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

## Implementera agenter som körs länge på MCP – kodöversikt

Det här exemplet använder MCP Python SDK 2.3.0 med Streamable HTTP. Det demonstrerar förloppsaviseringar och elicitering; servern innehåller också ett händelselager i minnet för att illustrera händelseuppspelning. Den interaktiva klienten sparar inte sessions-ID:n eller återupptar efter en omstart av processen.

Vi implementerar specifikt en server med två primära agentverktyg:

- **Reseagent** - Simulerar en resebokningstjänst med prisbekräftelse via elicitering
- **Forskningsagent** - Simulerar ett forskningsflöde och rapporterar att den inte söker i källor eller använder en modell

Båda verktygen demonstrerar förloppsuppdateringar. Reseverktyget begär också en mänsklig bekräftelse via elicitering. Forskningsverktyget undviker avsiktligt sampling initierad av servern; produktionsservrar bör anropa sin modellprovider direkt.

### Viktiga implementeringskoncept

Följande avsnitt visar implementering av agenter på serversidan och hantering av värden på klientsidan för varje funktion:

#### Strömning och förloppsuppdateringar – uppgiftsstatus i realtid

Strömning gör det möjligt för agenter att tillhandahålla förloppsuppdateringar i realtid under uppgifter som körs länge, så att användarna hålls informerade om uppgiftens status och mellanliggande resultat.

**Serverimplementering (agenten skickar förloppsaviseringar):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Klientimplementering (värden tar emot förloppsuppdateringar):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Elicitering – begära indata från användaren

Elicitering gör det möjligt för agenter att begära indata från användaren under körningen. Detta är viktigt för bekräftelser, förtydliganden eller godkännanden under uppgifter som körs länge.

**Serverimplementering (agenten begär bekräftelse):**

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

**Klientimplementering (värden tillhandahåller ett eliciteringsåteranrop):**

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

#### Modellanrop

Forskningsverktyget i det här exemplet är en protokolldemonstration, inte en AI-forskare: det simulerar förlopp och rapporterar uttryckligen att det inte sökte i källor eller använde en modell. När en server behöver modellgenererat innehåll anropar du dess konfigurerade provider direkt. Den aktuella migreringsguiden för Agent Framework avråder från nya MCP-integrationer för sampling initierad av servern.

#### Händelseuppspelning med ett händelselager

Servern skickar ett `EventStore` till `MCPServer.streamable_http_app` så att transporten kan spela upp lagrade händelser. `SimpleEventStore` finns i minnet och varar endast så länge serverprocessen körs. SDK 2.x-klienterna i det här exemplet sparar inte sessions-ID:n eller återupptar efter att en klientprocess startats om.

**Implementering av händelselager (servern behåller sessionstillstånd):**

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

Värdprogrammet kan återansluta och begära uppspelning när det behåller det nödvändiga transporttillståndet. Det här exemplet implementerar avsiktligt inte beständig tillståndslagring på klientsidan; produktionsapplikationer bör använda den aktuella SDK-livscykeln och ett beständigt uppgiftslager i stället för att kopiera ett äldre mönster med tokenfiler.

### Kodorganisation

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 5:</strong> Systemarkitektur för en agent baserad på MCP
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

**Viktiga filer:**

- **`server/server.py`** - MCP-server med resebekräftelse, simulerad forskning, förloppsuppdateringar och valfri händelselagring
- **`client/client.py`** - Interaktiv MCP SDK 2.x-klient med aktuella API:er för Streamable HTTP, förlopp och elicitering
- **`client/long_running_client.py`** - Icke-interaktiv demonstration av förloppsaviseringar
- **`server/event_store.py`** - Händelselager i minnet och med SQLite

## Utöka till kommunikation mellan flera agenter på MCP

Implementeringen ovan kan utökas till system med flera agenter genom att förbättra värdprogrammets intelligens och omfattning:

- **Intelligent uppgiftsuppdelning**: Värden analyserar komplexa användarförfrågningar och delar upp dem i deluppgifter för olika specialiserade agenter
- **Samordning mellan flera servrar**: Värden upprätthåller anslutningar till flera MCP-servrar, som var och en exponerar olika agentfunktioner
- **Hantering av uppgiftstillstånd**: Värden följer förloppet för flera samtidiga agentuppgifter och hanterar beroenden och sekvensering
- **Feltålighet och återförsök**: Värden hanterar fel, implementerar återförsökslogik och omdirigerar uppgifter när agenter blir otillgängliga
- **Resultatsyntes**: Värden kombinerar resultat från flera agenter till sammanhängande slutresultat

Värden utvecklas från en enkel klient till en intelligent orkestrerare som samordnar distribuerade agentfunktioner samtidigt som samma MCP-protokollgrund behålls.

## Slutsats

MCP-verktyg kan exponera förlopp och begära indata från användaren utan att ta över värdens ansvar för modellprovidern. Håll klient- och servertillstånd tydliga och använd beständig lagring när en uppgift måste överleva omstarter av processen.

## Kom igång

Redo att bygga ditt eget system för agent-till-agent-kommunikation? Följ de här stegen:

### 1. Kör demon

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Tillgängliga kommandon i interaktivt läge:**

- `travel_agent` - Boka en resa med prisbekräftelse via elicitering
- `research_agent` - Simulera ett forskningsflöde (inga källor eller modeller används)
- `list` - Visa alla tillgängliga verktyg
- `help` - Visa detaljerad hjälp om kommandon
- `quit` - Avsluta klienten

Kör den korta förloppsdemon i en annan terminal med:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Händelselagret i minnet går förlorat när servern stoppas. Exemplet återupptar inte en klient efter en omstart av processen.

### 2. Utforska och utöka

- **Utforska exemplen**: Ta en titt på det här [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Gå med i communityn**: Delta i MCP-diskussioner på GitHub
- **Experimentera**: Börja med ett enkelt verktyg och lägg till förloppsaviseringar, elicitering och samordning mellan flera agenter

Detta visar hur MCP möjliggör intelligent agentbeteende samtidigt som verktygsbaserad enkelhet bibehålls.

Sammantaget utvecklas MCP-protokollspecifikationen snabbt; läsaren uppmanas att besöka den officiella dokumentationswebbplatsen för de senaste uppdateringarna - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->