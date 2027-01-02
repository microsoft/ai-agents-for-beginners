# Bygging av kommunikasjonssystemer mellom agenter med MCP

> Dette eksemplet bruker MCP Python SDK 2.3.0 for å demonstrere Streamable HTTP, fremdriftsoppdateringer, menneskelig innhenting av input og et hendelseslager i minnet. Det lagrer ikke klientøkter på tvers av omstarter av prosessen. Serverinitiert sampling brukes ikke; koble til en modelltilbyder direkte når serveren trenger modellgenerert innhold.

MCP tilbyr en standard måte for verter å koble til verktøy og data på. Dette eksemplet fokuserer på aktuelle SDK-mønstre for Streamable HTTP, fremdriftsvarsler og innhenting av input. Du finner gjeldende veiledning om integrasjon med Agent Framework i [migreringsveiledningen for MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Den frittstående klienten bruker `ClientSession` for å demonstrere tilbakekall for fremdrift og innhenting av input direkte på protokollnivå. Dette er noe annet enn å injisere en lavnivåøkt i et MCP-verktøy i Agent Framework; for MCP-verktøy som administreres av rammeverket, bruker du den overordnede `mcp.Client` livssyklusen som beskrives i migreringsveiledningen.

## Agent-/verktøy-misforståelsen

Etter hvert som flere utviklere utforsker verktøy med agentisk atferd (som kjører over lang tid, kan kreve ytterligere input under kjøringen osv.)er en vanlig misforståelse at MCP først og fremst er uegnet fordi tidlige eksempler på verktøyprimitivet fokuserte på enkle mønstre med forespørsel og svar.

MCP-verktøy kan støtte langvarig agentatferd når verten og serveren implementerer de relevante protokollfunksjonene:

- **Strømming og delvise resultater**: Fremdriftsoppdateringer i sanntid under kjøring
- **Hendelsesavspilling**: En server kan tilby et hendelseslager for støttede gjenopprettingsforløp etter frakobling; lageret i dette eksemplet er i minnet og er ikke varig.
- **Varighet**: Vedvarende ressurser kan holde på oppgavetilstanden gjennom omstarter av serveren når de støttes av varig lagring.
- **Flere samtalerunder**: Innhenting av input lar en server be om innspill fra mennesker. For modellgenerert innhold kan du kalle en tilbyder direkte i stedet for å starte nye integrasjoner for serverinitiert sampling.

Disse funksjonene kan kombineres for å muliggjøre komplekse agentiske applikasjoner og applikasjoner med flere agenter, alt distribuert via MCP-protokollen.

For enkelhets skyld omtaler vi en agent som et «verktøy» som er tilgjengelig på en MCP-server. Dette innebærer at det finnes en vertsapp med en MCP-klient som oppretter en økt med MCP-serveren og kan kalle agenten.

## Hva gjør et MCP-verktøy «agentisk»?

Før vi går inn på implementasjonen, skal vi fastslå hvilke infrastrukturegenskaper som trengs for å støtte agenter som kjører lenge.

> Vi definerer en agent som en enhet som kan operere autonomt over lengre tid og håndtere komplekse oppgaver som kan kreve flere samhandlinger eller justeringer basert på tilbakemeldinger i sanntid.

### 1. Strømming og delvise resultater

Tradisjonelle mønstre med forespørsel og svar fungerer ikke for langvarige oppgaver. Agenter må kunne gi:

- Fremdriftsoppdateringer i sanntid
- Mellomliggende resultater

**MCP-støtte**: Varsler om ressursoppdateringer gjør det mulig å strømme delvise resultater, men dette krever nøye utforming for å unngå konflikter med JSON-RPCs 1:1-modell for forespørsel/og svar.

| Funksjon                    | Bruksområde                                                                                                                                                                       | MCP-støtte                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Fremdriftsoppdateringer i sanntid | En bruker ber om en migreringsoppgave for en kodebase. Agenten strømmer fremdriften: «10 % – Analyserer avhengigheter... 25 % – Konverterer TypeScript-filer... 50 % – Oppdaterer importer...»          | ✅ Fremdriftsvarsler                                                                  |
| Delvise resultater            | Oppgaven «Generer en bok» strømmer delvise resultater, for eksempel: 1) Handlingsforløp, 2) Kapittelliste, 3) Hvert kapittel etter hvert som det blir ferdig. Verten kan inspisere, avbryte eller endre retning når som helst. | ✅ Varsler kan «utvides» til å inkludere delvise resultater; se forslagene i PR 383 og 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 1:</strong> Diagrammet viser hvordan en MCP-agent strømmer fremdriftsoppdateringer og delvise resultater i sanntid til vertsappen under en langvarig oppgave, slik at brukeren kan følge kjøringen i sanntid.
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

### 2. Gjenopptakelse

Agenter må håndtere nettverksavbrudd på en smidig måte:

- Koble til på nytt etter at (klienten) kobles fra
- Fortsette der de slapp (ny levering av meldinger)

**MCP-støtte**: Streamable HTTP kan spille av lagrede hendelser på nytt når serveren tilbyr et hendelseslager. Lageret i dette repositoriet `SimpleEventStore` er i minnet, så innholdet går tapt når serveren stopper. Klienteksemplene for SDK 2.x her dekker aktive tilkoblinger; de lagrer ikke klientens økt-ID-er eller gjenopptar en klientprosess etter omstart.

| Funksjon      | Bruksområde                                                                                                                                                   | MCP-støtte                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Hendelsesavspilling | En klient kobler til på nytt mens serveren fortsatt kjører, og ber om hendelser etter en lagret hendelses-ID. | ✅ Streamable HTTP kan spille av hendelser på nytt når et hendelseslager er konfigurert; dette eksemplet bruker lagring i minnet. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 2:</strong> Diagrammet viser mønsteret for hendelsesavspilling på serversiden. Lageret i minnet i eksemplet overlever ikke en omstart av serveren, og klienten lagrer ikke øktstatus.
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

### 3. Varighet

Agenter som kjører lenge, trenger vedvarende tilstand:

- Resultater overlever omstarter av serveren
- Status kan hentes utenom det vanlige forløpet
- Fremdriftssporing på tvers av økter

**MCP-støtte**: MCP støtter nå returtypen Resource link for verktøykall. Et mulig mønster i dag er å utforme et verktøy som oppretter en ressurs og umiddelbart returnerer en ressurslenke. Verktøyet kan fortsette å håndtere oppgaven i bakgrunnen og oppdatere ressursen. Klienten kan på sin side velge å spørre etter ressursens tilstand for å hente delvise eller fullstendige resultater (basert på ressursoppdateringene serveren tilbyr) eller abonnere på ressursen for å få varsler om oppdateringer.

En begrensning er at avspørring av ressurser eller abonnement på oppdateringer kan bruke ressurser, med konsekvenser når løsningen skaleres. Det finnes et åpent forslag fra fellesskapet (som blant annet #992) utforsker muligheten for å inkludere webhooks eller utløsere som serveren kan kalle for å varsle klienten/vertsappen om oppdateringer.

| Funksjon    | Bruksområde                                                                                                                                        | MCP-støtte                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Varighet | Serveren krasjer under en datamigreringsoppgave. Resultater og fremdrift overlever omstarten, og klienten kan sjekke status og fortsette fra en vedvarende ressurs. | ✅ Ressurslenker med vedvarende lagring og statusvarsler |

Et vanlig mønster i dag er å utforme et verktøy som oppretter en ressurs og umiddelbart returnerer en ressurslenke. Verktøyet kan håndtere oppgaven i bakgrunnen, sende ressursvarsler som fungerer som fremdriftsoppdateringer eller inneholder delvise resultater, og oppdatere innholdet i ressursen etter behov.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 3:</strong> Diagrammet viser hvordan MCP-agenter bruker vedvarende ressurser og statusvarsler for å sikre at langvarige oppgaver overlever omstarter av serveren. Dermed kan klienter kontrollere fremdriften og hente resultater også etter feil.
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

### 4. Samhandling over flere turer

Agenter trenger ofte mer input under kjøringen:

- Avklaring eller godkjenning fra et menneske
- KI-hjelp til komplekse avgjørelser
- Dynamisk justering av parametere

**MCP-støtte**: Innhenting av input støtter innspill fra mennesker. Migreringsveiledningen for Agent Framework fraråder nye integrasjoner for serverinitiert sampling; kall modelltilbyderen direkte fra serveren når det trengs KI-generert innhold.

| Funksjon                 | Bruksområde                                                                                                                                     | MCP-støtte                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Samhandling over flere turer | En reisebestillingsagent ber brukeren bekrefte prisen før bestillingstransaksjonen fullføres. | ✅ Innhenting av input fra mennesker |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 4:</strong> Diagrammet viser hvordan en MCP-server kan be om innspill fra mennesker under kjøring; modellkall forblir et ansvar for applikasjonens/tilbyder.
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

## Implementering av langvarige agenter på MCP – kodeoversikt

Dette eksemplet bruker MCP Python SDK 2.3.0 med Streamable HTTP. Det demonstrerer fremdriftsvarsler og innhenting av input; serveren inneholder også et hendelseslager i minnet for å illustrere hendelsesavspilling. Den interaktive klienten lagrer ikke økt-ID-er eller gjenopptar etter omstart av en prosess.

Vi implementerer konkret en server med to primære agentverktøy:

- **Reiseagent** – Simulerer en reisebestillingstjeneste med prisbekreftelse via innhenting av input
- **Forskningsagent** – Simulerer en arbeidsflyt for forskning og opplyser at den ikke henter data fra kilder eller en modell

Begge verktøyene demonstrerer fremdriftsoppdateringer. Reiseverktøyet ber også om menneskelig bekreftelse gjennom innhenting av input. Forskningsverktøyet unngår bevisst serverinitiert sampling; produksjonsservere bør kalle modelltilbyderen sin direkte.

### Viktige implementeringskonsepter

De følgende delene viser implementering av agenten på serversiden og håndtering på klientsiden i verten for hver funksjon:

#### Strømming og fremdriftsoppdateringer – oppgavestatus i sanntid

Strømming gjør det mulig for agenter å gi fremdriftsoppdateringer i sanntid under langvarige oppgaver, slik at brukerne holdes orientert om oppgavestatus og mellomliggende resultater.

**Serverimplementering (agenten sender fremdriftsvarsler):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Klientimplementering (verten mottar fremdriftsoppdateringer):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Innhenting av input – be om innspill fra brukeren

Innhenting av input gjør det mulig for agenter å be om innspill fra brukeren under kjøringen. Dette er viktig for bekreftelser, avklaringer eller godkjenninger under langvarige oppgaver.

**Serverimplementering (agenten ber om bekreftelse):**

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

**Klientimplementering (verten tilbyr en tilbakeringingsfunksjon for innhenting av input):**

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

#### Modellkall

Forskningsverktøyet i dette eksemplet er en protokolldemonstrasjon, ikke en KI-forsker: Det simulerer fremdrift og opplyser uttrykkelig at det ikke hentet data fra kilder eller en modell. Når en server trenger modellgenerert innhold, kaller den den konfigurerte tilbyderen sin direkte. Den gjeldende migreringsveiledningen for Agent Framework fraråder nye integrasjoner for serverinitiert MCP-sampling.

#### Hendelsesavspilling med et hendelseslager

Serveren sender et `EventStore` til `MCPServer.streamable_http_app` slik at transportlaget kan spille av lagrede hendelser på nytt. `SimpleEventStore` er i minnet og varer bare så lenge serverprosessen kjører. SDK 2.x-klientene i dette eksemplet lagrer ikke økt-ID-er eller gjenopptar etter omstart av en klientprosess.

**Implementering av hendelseslager (serveren holder på økttilstanden):**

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

Vertsappen kan koble til på nytt og be om avspilling hvis den beholder den nødvendige transporttilstanden. Dette eksemplet implementerer bevisst ikke lagring av tilstand på klientsiden; produksjonsapplikasjoner bør bruke den gjeldende SDK-livssyklusen og et varig oppgavelager i stedet for å kopiere et eldre mønster med tokenfiler.

### Kodeorganisering

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 5:</strong> Arkitektur for et agentbasert system med MCP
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

**Viktige filer:**

- **`server/server.py`** – MCP-server med reisebekreftelse, simulert forskning, fremdriftsoppdateringer og valgfri hendelseslagring
- **`client/client.py`** – Interaktiv MCP SDK 2.x-klient med gjeldende API-er for Streamable HTTP, fremdrift og innhenting av input
- **`client/long_running_client.py`** – Ikke-interaktiv demonstrasjon av fremdriftsvarsler
- **`server/event_store.py`** – Implementasjoner av hendelseslager i minnet og med SQLite

## Utvidelse til kommunikasjon mellom flere agenter med MCP

Implementasjonen ovenfor kan utvides til systemer med flere agenter ved å gjøre vertsappens intelligens og virkeområde større:

- **Intelligent oppdeling av oppgaver**: Verten analyserer komplekse brukerforespørsler og deler dem opp i deloppgaver for ulike spesialiserte agenter
- **Koordinering mellom flere servere**: Verten opprettholder tilkoblinger til flere MCP-servere, som hver tilbyr ulike agentfunksjoner
- **Håndtering av oppgavetilstand**: Verten sporer fremdrift på tvers av flere samtidige agentoppgaver og håndterer avhengigheter og rekkefølge
- **Robusthet og nye forsøk**: Verten håndterer feil, implementerer logikk for nye forsøk og omdirigerer oppgaver når agenter blir utilgjengelige
- **Sammenstilling av resultater**: Verten kombinerer resultatene fra flere agenter til helhetlige sluttresultater

Verten utvikler seg fra en enkel klient til en intelligent orkestrator som koordinerer distribuerte agentfunksjoner, samtidig som det samme MCP-protokollgrunnlaget beholdes.

## Konklusjon

MCP-verktøy kan vise fremdrift og be om innspill fra brukeren uten å overta vertens ansvar for modelltilbyderen. Sørg for at tilstanden på klienten/og serveren er tydelig definert, og bruk varig lagring når en oppgave må overleve omstarter av prosesser.

## Kom i gang

Klar til å bygge ditt eget agent-til-agent-system? Følg disse trinnene:

### 1. Kjør demonstrasjonen

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Tilgjengelige kommandoer i interaktiv modus:**

- `travel_agent` – Bestill reise med prisbekreftelse via innhenting av input
- `research_agent` – Simuler en arbeidsflyt for forskning (ingen kilder eller modeller forespørres)
- `list` – Vis alle tilgjengelige verktøy
- `help` – Vis detaljert kommandohjelp
- `quit` – Avslutt klienten

Kjør den korte fremdriftsdemonstrasjonen i en annen terminal med:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Hendelseslageret i minnet går tapt når serveren stopper. Eksemplet gjenopptar ikke klienten etter omstart av en prosess.

### 2. Utforsk og utvid

- **Utforsk eksemplene**: Ta en titt på [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Bli med i fellesskapet**: Delta i MCP-diskusjoner på GitHub
- **Eksperimenter**: Start med et enkelt verktøy, og legg til fremdriftsvarsler, innhenting av input og koordinering mellom flere agenter

Dette demonstrerer hvordan MCP muliggjør intelligent agentatferd samtidig som verktøybasert enkelhet opprettholdes.

Alt i alt utvikler MCP-protokollspesifikasjonen seg raskt; leseren oppfordres til å se gjennom det offisielle dokumentasjonsnettstedet for de nyeste oppdateringene - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->