# Opbygning af agent-til-agent-kommunikationssystemer med MCP

> Dette eksempel bruger MCP Python SDK 2.3.0 til at demonstrere Streamable HTTP, statusopdateringer, brugerinput og et hændelseslager i hukommelsen. Det gemmer ikke klientsessioner på tværs af procesgenstarter. Serverinitieret sampling bruges ikke; tilslut en modeludbyder direkte, når serveren har brug for modelgenereret indhold.

MCP tilbyder en standardiseret måde, hvorpå værter kan oprette forbindelse til værktøjer og data. Dette eksempel fokuserer på aktuelle SDK-mønstre for Streamable HTTP, statusmeddelelser og brugerinput. Se [migrationsvejledningen til MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x) for aktuel vejledning om integration med Agent Framework.

Den selvstændige klient bruger `ClientSession` til direkte at demonstrere fremskridt på protokolniveau og callbacks for brugerinput. Dette er separat fra at indsætte en session på lavt niveau i et Agent Framework MCP-værktøj; brug den overordnede `mcp.Client`-livscyklus, der er beskrevet i migrationsvejledningen, til MCP-værktøjer, der administreres af frameworket.

## Misforståelsen om agenter/værktøjer

Efterhånden som flere udviklere udforsker værktøjer med agentiske egenskaber (kører i lange perioder, kan kræve yderligere input under kørslen osv.), er en almindelig misforståelse, at MCP primært er uegnet, fordi tidlige eksempler på dets værktøjsprimitiv fokuserede på enkle mønstre med anmodning og svar.

MCP-værktøjer kan understøtte langvarig agentadfærd, når værten og serveren implementerer de relevante protokolfunktioner:

- **Streaming og delvise resultater**: Statusopdateringer i realtid under kørslen
- **Afspilning af hændelser**: En server kan stille et hændelseslager til rådighed for understøttede genforbindelsesforløb; dette eksempels lager er i hukommelsen og er ikke permanent.
- **Holdbarhed**: Vedvarende ressourcer kan bevare opgavetilstanden på tværs af servergenstarter, når de understøttes af holdbar lagring.
- **Flere runder**: Brugerinput giver en server mulighed for at anmode om input fra et menneske. For modelgenereret indhold skal du kalde en udbyder direkte i stedet for at starte nye serverinitierede samplingintegrationer.

Disse funktioner kan kombineres for at muliggøre komplekse agentiske applikationer og applikationer med flere agenter, der alle er udrullet på MCP-protokollen.

Til reference bruger vi betegnelsen "værktøj" om en agent, der er tilgængelig på en MCP-server. Dette forudsætter, at der findes et værtsprogram, som implementerer en MCP-klient, der opretter en session med MCP-serveren og kan kalde agenten.

## Hvad gør et MCP-værktøj "agentisk"?

Før vi går i gang med implementeringen, skal vi fastslå, hvilke infrastrukturfunktioner der er nødvendige for at understøtte langvarige agenter.

> Vi definerer en agent som en enhed, der kan operere autonomt over længere perioder og håndtere komplekse opgaver, som kan kræve flere interaktioner eller justeringer baseret på feedback i realtid.

### 1. Streaming og delvise resultater

Traditionelle mønstre med anmodning og svar fungerer ikke for langvarige opgaver. Agenter skal kunne levere:

- Statusopdateringer i realtid
- Mellemliggende resultater

**MCP-understøttelse**: Meddelelser om ressourceopdateringer muliggør streaming af delvise resultater, men det kræver omhyggeligt design for at undgå konflikter med JSON-RPC's 1:1-model for anmodning/svar.

| Funktion                   | Anvendelse                                                                                                                                                                       | MCP-understøttelse                                                                        |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Statusopdateringer i realtid | Brugeren anmoder om en migreringsopgave for en kodebase. Agenten streamer status: "10 % - Analyserer afhængigheder... 25 % - Konverterer TypeScript-filer... 50 % - Opdaterer importer..." | ✅ Statusmeddelelser                                                                        |
| Delvise resultater            | Opgaven "Generér en bog" streamer delvise resultater, f.eks. 1) Handlingsforløb, 2) Kapitelliste, 3) Hvert kapitel, efterhånden som det færdiggøres. Værten kan inspicere, annullere eller omdirigere på ethvert tidspunkt. | ✅ Meddelelser kan "udvides" til at omfatte delvise resultater, se forslag i PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 1:</strong> Dette diagram viser, hvordan en MCP-agent streamer statusopdateringer og delvise resultater i realtid til værtsprogrammet under en langvarig opgave, så brugeren kan følge kørslen i realtid.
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

### 2. Genoptagelse

Agenter skal håndtere netværksafbrydelser problemfrit:

- Genopret forbindelse efter afbrydelse af klienten
- Fortsæt fra det sted, hvor de slap (genlevering af meddelelser)

**MCP-understøttelse**: Streamable HTTP kan afspille gemte hændelser igen, når serveren stiller et hændelseslager til rådighed. Dette lagers `SimpleEventStore` er i hukommelsen, så indholdet går tabt, når serveren stopper. SDK 2.x-klienteksemplerne her dækker aktive forbindelser; de gemmer ikke klientens sessions-id'er og genoptager ikke en klientproces efter genstart.

| Funktion       | Anvendelse                                                                                                                                                   | MCP-understøttelse                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Afspilning af hændelser | En klient genopretter forbindelsen, mens serveren stadig kører, og anmoder om hændelser efter et gemt hændelses-id. | ✅ Streamable HTTP kan afspille hændelser igen, når et hændelseslager er konfigureret; dette eksempel bruger lagring i hukommelsen. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 2:</strong> Dette diagram viser mønsteret for afspilning af hændelser på serversiden. Eksemplets lager i hukommelsen overlever ikke en servergenstart, og klienten gemmer ikke sessionstilstanden.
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

### 3. Holdbarhed

Langvarige agenter har brug for vedvarende tilstand:

- Resultater overlever servergenstarter
- Status kan hentes uden for den aktuelle forbindelse
- Statussporing på tværs af sessioner

**MCP-understøttelse**: MCP understøtter nu en Resource link-returtype for værktøjskald. En mulig fremgangsmåde i dag er at udforme et værktøj, der opretter en ressource og straks returnerer et ressource-link. Værktøjet kan fortsætte med at håndtere opgaven i baggrunden og opdatere ressourcen. Klienten kan så vælge at afspørge ressourcens tilstand for at hente delvise eller fuldstændige resultater (afhængigt af hvilke ressourceopdateringer serveren leverer) eller abonnere på ressourcen for at modtage meddelelser om opdateringer.

En begrænsning er, at afspørgning af ressourcer eller abonnement på opdateringer kan forbruge ressourcer med konsekvenser ved stor skala. Der er et åbent community-forslag (herunder #992), der undersøger muligheden for at inkludere webhooks eller udløsere, som serveren kan kalde for at underrette klient-/værtsprogrammet om opdateringer.

| Funktion    | Anvendelse                                                                                                                                        | MCP-understøttelse                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Holdbarhed | Serveren går ned under en datamigreringsopgave. Resultater og status overlever genstart, og klienten kan kontrollere status og fortsætte fra den vedvarende ressource. | ✅ Ressource-links med vedvarende lagring og statusmeddelelser |

I dag er et almindeligt mønster at udforme et værktøj, der opretter en ressource og straks returnerer et ressource-link. Værktøjet kan håndtere opgaven i baggrunden, udsende ressourcemeddelelser, der fungerer som statusopdateringer eller indeholder delvise resultater, og opdatere indholdet i ressourcen efter behov.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 3:</strong> Dette diagram viser, hvordan MCP-agenter bruger vedvarende ressourcer og statusmeddelelser til at sikre, at langvarige opgaver overlever servergenstarter, så klienter kan kontrollere status og hente resultater, selv efter fejl.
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

### 4. Interaktioner med flere runder

Agenter har ofte brug for yderligere input under kørslen:

- Afklaring eller godkendelse fra et menneske
- AI-hjælp til komplekse beslutninger
- Dynamisk justering af parametre

**MCP-understøttelse**: Brugerinput understøtter input fra mennesker. Agent Frameworks migrationsvejledning fraråder nye serverinitierede samplingintegrationer; kald modeludbyderen direkte fra serveren, når der er brug for AI-genereret indhold.

| Funktion                 | Anvendelse                                                                                                                                     | MCP-understøttelse                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interaktioner med flere runder | En rejsebookingagent anmoder brugeren om at bekræfte prisen, før bookingtransaktionen gennemføres. | ✅ Brugerinput fra mennesker |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 4:</strong> Dette diagram viser, hvordan en MCP-server kan anmode om input fra et menneske under kørslen; modelkald er fortsat applikationens/udbyderens ansvar.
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

## Implementering af langvarige agenter på MCP – kodeoversigt

Dette eksempel bruger MCP Python SDK 2.3.0 med Streamable HTTP. Det demonstrerer statusmeddelelser og brugerinput; serveren indeholder også et hændelseslager i hukommelsen for at illustrere afspilning af hændelser. Den interaktive klient gemmer ikke sessions-id'er og genoptager ikke efter en procesgenstart.

Vi implementerer specifikt en server med to primære agentværktøjer:

- **Rejseagent** - Simulerer en rejsebookingtjeneste med prisbekræftelse via brugerinput
- **Researchagent** - Simulerer et researchforløb og oplyser, at den ikke forespørger kilder eller en model

Begge værktøjer demonstrerer statusopdateringer. Rejseværktøjet anmoder også om bekræftelse fra et menneske via brugerinput. Researchværktøjet undgår bevidst serverinitieret sampling; produktionsservere bør kalde deres modeludbyder direkte.

### Centrale implementeringsbegreber

De følgende afsnit viser implementering af agenter på serversiden og håndtering på klientsiden for hver funktion:

#### Streaming og statusopdateringer – opgavestatus i realtid

Streaming gør det muligt for agenter at levere statusopdateringer i realtid under langvarige opgaver og holde brugerne orienteret om opgavens status og mellemliggende resultater.

**Serverimplementering (agenten sender statusmeddelelser):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Klientimplementering (værten modtager statusopdateringer):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Brugerinput – anmodning om input fra brugeren

Brugerinput gør det muligt for agenter at anmode om input fra brugeren under kørslen. Det er afgørende for bekræftelser, afklaringer eller godkendelser under langvarige opgaver.

**Serverimplementering (agenten anmoder om bekræftelse):**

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

**Klientimplementering (værten leverer et callback til brugerinput):**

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

#### Modelkald

Researchværktøjet i dette eksempel er en protokoldemo, ikke en AI-forsker: det simulerer status og oplyser udtrykkeligt, at det ikke forespurgte kilder eller en model. Når en server har brug for modelgenereret indhold, skal den kalde sin konfigurerede udbyder direkte. Den aktuelle migrationsvejledning for Agent Framework fraråder nye serverinitierede MCP-samplingintegrationer.

#### Afspilning af hændelser med et hændelseslager

Serveren videregiver en `EventStore` til `MCPServer.streamable_http_app`, så transportlaget kan afspille gemte hændelser igen. `SimpleEventStore` er i hukommelsen og eksisterer kun, så længe serverprocessen kører. SDK 2.x-klienterne i dette eksempel gemmer ikke sessions-id'er og genoptager ikke efter en genstart af klientprocessen.

**Implementering af hændelseslager (serveren opbevarer sessionstilstand):**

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

Værtsprogrammet kan genoprette forbindelsen og anmode om genafspilning, hvis det bevarer den nødvendige transporttilstand. Dette eksempel implementerer bevidst ikke persistens af tilstand på klientsiden; produktionsapplikationer bør bruge den aktuelle SDK-livscyklus og et holdbart opgavelager i stedet for at kopiere et forældet mønster med en tokenfil.

### Kodeorganisering

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 5:</strong> Arkitektur for MCP-baseret agentsystem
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

**Vigtige filer:**

- **`server/server.py`** - MCP-server med rejsebekræftelse, simuleret research, statusopdateringer og valgfri hændelseslagring
- **`client/client.py`** - Interaktiv MCP SDK 2.x-klient med aktuelle API'er til Streamable HTTP, status og brugerinput
- **`client/long_running_client.py`** - Ikke-interaktiv demo af statusmeddelelser
- **`server/event_store.py`** - Implementeringer af hændelseslagre i hukommelsen og med SQLite

## Udvidelse til kommunikation mellem flere agenter på MCP

Implementeringen ovenfor kan udvides til systemer med flere agenter ved at forbedre værtsprogrammets intelligens og rækkevidde:

- **Intelligent opdeling af opgaver**: Værten analyserer komplekse brugeranmodninger og opdeler dem i delopgaver for forskellige specialiserede agenter
- **Koordinering af flere servere**: Værten opretholder forbindelser til flere MCP-servere, der hver især stiller forskellige agentfunktioner til rådighed
- **Håndtering af opgavetilstand**: Værten følger status for flere samtidige agentopgaver og håndterer afhængigheder og rækkefølge
- **Robusthed og gentagelser**: Værten håndterer fejl, implementerer gentagelseslogik og omdirigerer opgaver, når agenter bliver utilgængelige
- **Sammenfatning af resultater**: Værten kombinerer output fra flere agenter til sammenhængende slutresultater

Værten udvikler sig fra en enkel klient til en intelligent orkestrator, der koordinerer distribuerede agentfunktioner og samtidig bevarer det samme MCP-protokolgrundlag.

## Konklusion

MCP-værktøjer kan vise status og anmode om brugerinput uden at overtage værtens ansvar for modeludbydere. Gør klient-/servertilstanden eksplicit, og brug holdbar lagring, når en opgave skal overleve procesgenstarter.

## Kom godt i gang

Klar til at bygge dit eget agent2agent-system? Følg disse trin:

### 1. Kør demoen

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Tilgængelige kommandoer i interaktiv tilstand:**

- `travel_agent` - Book en rejse med prisbekræftelse via brugerinput
- `research_agent` - Simulér et researchforløb (der forespørges ikke kilder eller en model)
- `list` - Vis alle tilgængelige værktøjer
- `help` - Vis detaljeret kommandohjælp
- `quit` - Afslut klienten

Kør den korte statusdemo i en anden terminal med:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Hændelseslageret i hukommelsen går tabt, når serveren stopper. Eksemplet genoptager ikke en klient efter en procesgenstart.

### 2. Udforsk og udvid

- **Udforsk eksemplerne**: Se dette [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Bliv en del af fællesskabet**: Deltag i MCP-diskussioner på GitHub
- **Eksperimentér**: Start med et simpelt værktøj, og tilføj statusmeddelelser, brugerinput og koordinering af flere agenter

Dette demonstrerer, hvordan MCP muliggør intelligent agentadfærd og samtidig bevarer værktøjsbaseret enkelhed.

Overordnet set udvikler MCP-protokolspecifikationen sig hurtigt; læseren opfordres til at gennemgå det officielle dokumentationswebsted for de seneste opdateringer - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->