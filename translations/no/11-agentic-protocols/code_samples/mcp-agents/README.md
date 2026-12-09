# Bygging av agent-til-agent-kommunikasjonssystemer med MCP

> Dette eksemplet bruker MCP Python SDK 2.3.0 for å demonstrere Streamable HTTP, framdriftsoppdateringer, innhenting av menneskelig input og et hendelseslager i minnet. Det lagrer ikke klientøkter på tvers av omstarter av prosessen. Sampling initiert av serveren brukes ikke; koble til en modelltilbyder direkte når serveren trenger modellgenerert innhold.

MCP tilbyr en standardisert måte for verter å koble seg til verktøy og data på. Dette eksemplet fokuserer på gjeldende SDK-mønstre for Streamable HTTP, framdriftsvarsler og innhenting av input. Se [migreringsveiledningen for MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x) for gjeldende veiledning om integrering med Agent Framework.

Den frittstående klienten bruker `ClientSession` for å demonstrere tilbakeringinger for framdrift og innhenting av input direkte på protokollnivå. Dette er separat fra å injisere en lavnivåøkt i et MCP-verktøy i Agent Framework; for MCP-verktøy som administreres av rammeverket, bruker du livssyklusen på høyt nivå i `mcp.Client` som beskrives i migreringsveiledningen.

## Misforståelsen om agenter og verktøy

Etter hvert som flere utviklere utforsker verktøy med agentisk atferd (kjører over lengre tid, kan trenge mer input under kjøringen osv.), er en vanlig misforståelse at MCP primært er uegnet fordi tidlige eksempler på verktøyprimitivet fokuserte på enkle forespørsel-svar-mønstre.

MCP-verktøy kan støtte langvarig agentatferd når verten og serveren implementerer de relevante protokollfunksjonene:

- **Strømming og delvise resultater**: Framdriftsoppdateringer i sanntid under kjøring
- **Avspilling av hendelser**: En server kan tilby et hendelseslager for støttede gjenopptakingsforløp; lageret i dette eksemplet er i minnet og er ikke varig.
- **Varighet**: Vedvarende ressurser kan oppbevare oppgavetilstand på tvers av omstarter av serveren når de støttes av varig lagring.
- **Flere turer**: Innhenting av input lar en server be om menneskelig input. For modellgenerert innhold ringer du en tilbyder direkte i stedet for å starte nye integrasjoner for sampling initiert av serveren.

Disse funksjonene kan settes sammen for å muliggjøre komplekse agentiske applikasjoner og applikasjoner med flere agenter, alle distribuert på MCP-protokollen.

Som referanse vil vi omtale en agent som et «verktøy» som er tilgjengelig på en MCP-server. Dette innebærer at det finnes en vertsapplikasjon som implementerer en MCP-klient, oppretter en økt med MCP-serveren og kan kalle agenten.

## Hva gjør et MCP-verktøy «agentisk»?

Før vi går inn på implementeringen, skal vi fastslå hvilke infrastrukturfunktioner som trengs for å støtte langvarige agenter.

> Vi definerer en agent som en enhet som kan operere autonomt over lengre perioder, og som er i stand til å håndtere komplekse oppgaver som kan kreve flere samhandlinger eller justeringer basert på tilbakemeldinger i sanntid.

### 1. Strømming og delvise resultater

Tradisjonelle forespørsel-svar-mønstre fungerer ikke for langvarige oppgaver. Agenter må kunne gi:

- Framdriftsoppdateringer i sanntid
- Mellomliggende resultater

**MCP-støtte**: Varsler om ressursoppdateringer muliggjør strømming av delvise resultater, men dette krever nøye utforming for å unngå konflikter med JSON-RPCs 1:1-modell for forespørsel/svar.

| Funksjon                    | Bruksområde                                                                                                                                                                       | MCP-støtte                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Framdriftsoppdateringer i sanntid | Brukeren ber om en migreringsoppgave for en kodebase. Agenten strømmer framdriften: «10 % – Analyserer avhengigheter... 25 % – Konverterer TypeScript-filer... 50 % – Oppdaterer importer...» | ✅ Framdriftsvarsler                                                                  |
| Delvise resultater            | En oppgave som «Generer en bok», strømmer delvise resultater, f.eks. 1) Handlingsskisse, 2) Kapittelliste, 3) Hvert kapittel etter hvert som det fullføres. Verten kan undersøke, avbryte eller omdirigere på ethvert trinn. | ✅ Varsler kan «utvides» til å inkludere delvise resultater; se forslagene i PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 1:</strong> Dette diagrammet viser hvordan en MCP-agent strømmer framdriftsoppdateringer i sanntid og delvise resultater til vertsapplikasjonen under en langvarig oppgave, slik at brukeren kan følge kjøringen i sanntid.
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

### 2. Gjenopptakbarhet

Agenter må håndtere nettverksavbrudd på en god måte:

- Koble til på nytt etter at klienten har blitt frakoblet
- Fortsette der de slapp (meldingslevering på nytt)

**MCP-støtte**: Streamable HTTP kan spille av lagrede hendelser når serveren har et hendelseslager. `SimpleEventStore` i dette repositoriet er i minnet, så innholdet går tapt når serveren stopper. Klienteksemplene med SDK 2.x her dekker aktive tilkoblinger; de lagrer ikke klientøkt-ID-er eller gjenopptar en klientprosess etter en omstart.

| Funksjon      | Bruksområde                                                                                                                                                   | MCP-støtte                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Avspilling av hendelser | En klient kobler til på nytt mens serveren fortsatt kjører, og ber om hendelser etter en lagret hendelses-ID. | ✅ Streamable HTTP kan spille av hendelser når et hendelseslager er konfigurert; dette eksemplet bruker lagring i minnet. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 2:</strong> Dette diagrammet viser mønsteret for avspilling av hendelser på serversiden. Eksemplets lager i minnet overlever ikke en omstart av serveren, og klienten lagrer ikke økttilstand.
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

Langvarige agenter trenger vedvarende tilstand:

- Resultater overlever omstarter av serveren
- Status kan hentes utenfor det opprinnelige forløpet
- Framdrift kan spores på tvers av økter

**MCP-støtte**: MCP støtter nå en returtype med ressurslenke for verktøykall. En mulig tilnærming i dag er å utforme et verktøy som oppretter en ressurs og umiddelbart returnerer en ressurslenke. Verktøyet kan fortsette å arbeide med oppgaven i bakgrunnen og oppdatere ressursen. Klienten kan på sin side velge å hente tilstanden til denne ressursen gjentatte ganger for å få delvise eller fullstendige resultater (basert på ressursoppdateringene serveren tilbyr), eller abonnere på ressursen for å få varsler om oppdateringer.

En begrensning her er at gjentatt henting av ressurser eller abonnement på oppdateringer kan forbruke ressurser, med konsekvenser ved stor skala. Det finnes et åpent forslag fra fellesskapet (inkludert #992) som undersøker muligheten for å inkludere webhooks eller utløsere som serveren kan bruke til å varsle klienten/vertsapplikasjonen om oppdateringer.

| Funksjon    | Bruksområde                                                                                                                                        | MCP-støtte                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Varighet | Serveren krasjer under en datamigreringsoppgave. Resultater og framdrift overlever omstarten, og klienten kan sjekke status og fortsette fra en vedvarende ressurs. | ✅ Ressurslenker med vedvarende lagring og statusvarsler |

I dag er et vanlig mønster å utforme et verktøy som oppretter en ressurs og umiddelbart returnerer en ressurslenke. Verktøyet kan arbeide med oppgaven i bakgrunnen, sende ressursvarsler som fungerer som framdriftsoppdateringer eller inneholder delvise resultater, og oppdatere innholdet i ressursen etter behov.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 3:</strong> Dette diagrammet viser hvordan MCP-agenter bruker vedvarende ressurser og statusvarsler for å sikre at langvarige oppgaver overlever omstarter av serveren, slik at klienter kan sjekke framdriften og hente resultater også etter feil.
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

- Avklaringer eller godkjenning fra mennesker
- AI-assistanse ved komplekse beslutninger
- Dynamisk justering av parametere

**MCP-støtte**: Innhenting av input støtter menneskelig input. Migreringsveiledningen for Agent Framework fraråder nye integrasjoner for sampling initiert av serveren; kall modelltilbyderen direkte fra serveren når AI-generert innhold er nødvendig.

| Funksjon                 | Bruksområde                                                                                                                                     | MCP-støtte                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Samhandling over flere turer | En reisebestillingsagent ber brukeren bekrefte prisen før bestillingstransaksjonen fullføres. | ✅ Innhenting av input fra mennesker |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 4:</strong> Dette diagrammet viser hvordan en MCP-server kan be om input fra et menneske under kjøringen; modellkall er fortsatt applikasjonens/tilbyderens ansvar.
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

Dette eksemplet bruker MCP Python SDK 2.3.0 med Streamable HTTP. Det demonstrerer framdriftsvarsler og innhenting av input; serveren har også et hendelseslager i minnet for å illustrere avspilling av hendelser. Den interaktive klienten lagrer ikke økt-ID-er eller gjenopptar etter omstart av en prosess.

Konkret implementerer vi en server med to primære agentverktøy:

- **Reiseagent** - Simulerer en reisebestillingstjeneste med prisbekreftelse via innhenting av input
- **Forskningsagent** - Simulerer en arbeidsflyt for forskning og opplyser at den ikke slår opp i kilder eller bruker en modell

Begge verktøyene demonstrerer framdriftsoppdateringer. Reiseverktøyet ber også om bekreftelse fra et menneske gjennom innhenting av input. Forskningsverktøyet unngår med hensikt sampling initiert av serveren; produksjonsservere bør kalle modelltilbyderen sin direkte.

### Sentrale implementeringskonsepter

De følgende avsnittene viser agentimplementering på serversiden og håndtering på vertssiden for hver funksjon:

#### Strømming og framdriftsoppdateringer – oppgavestatus i sanntid

Strømming gjør det mulig for agenter å gi framdriftsoppdateringer i sanntid under langvarige oppgaver, slik at brukerne holdes orientert om oppgavestatus og mellomliggende resultater.

**Serverimplementering (agenten sender framdriftsvarsler):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Klientimplementering (verten mottar framdriftsoppdateringer):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Innhenting av input – be om input fra brukeren

Innhenting av input gjør det mulig for agenter å be om input fra brukeren under kjøringen. Dette er avgjørende for bekreftelser, avklaringer eller godkjenninger under langvarige oppgaver.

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

**Klientimplementering (verten oppgir en tilbakeringing for innhenting av input):**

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

Forskningsverktøyet i dette eksemplet er en protokolldemonstrasjon, ikke en AI-forsker: det simulerer framdrift og opplyser uttrykkelig at det ikke slo opp i kilder eller brukte en modell. Når en server trenger modellgenerert innhold, kaller den den konfigurerte tilbyderen sin direkte. Den gjeldende migreringsveiledningen for Agent Framework fraråder nye integrasjoner for MCP-sampling initiert av serveren.

#### Avspilling av hendelser med et hendelseslager

Serveren sender et `EventStore` til `MCPServer.streamable_http_app` slik at transporten kan spille av lagrede hendelser. `SimpleEventStore` er i minnet og varer bare så lenge serverprosessen kjører. SDK 2.x-klientene i dette eksemplet lagrer ikke økt-ID-er eller gjenopptar etter omstart av en klientprosess.

**Implementering av hendelseslager (serveren oppbevarer økttilstand):**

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

Vertsapplikasjonen kan koble til på nytt og be om avspilling når den beholder den nødvendige transporttilstanden. Dette eksemplet implementerer med hensikt ikke vedvarende tilstand på klientsiden; produksjonsapplikasjoner bør bruke den gjeldende SDK-livssyklusen og et varig oppgavelager i stedet for å kopiere et eldre mønster med tokenfiler.

### Kodeorganisering

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figur 5:</strong> Agent-systemarkitektur basert på MCP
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

- **`server/server.py`** - MCP-server med reisekontroll, simulert forskning, framdriftsoppdateringer og valgfri hendelseslagring
- **`client/client.py`** - Interaktiv MCP SDK 2.x-klient med gjeldende API-er for Streamable HTTP, framdrift og innhenting av input
- **`client/long_running_client.py`** - Demonstrasjon av framdriftsvarsler uten interaksjon
- **`server/event_store.py`** - Implementeringer av hendelseslager i minnet og SQLite

## Utvidelse til kommunikasjon mellom flere agenter på MCP

Implementeringen ovenfor kan utvides til systemer med flere agenter ved å forbedre vertsapplikasjonens intelligens og omfang:

- **Intelligent oppgavenedbryting**: Verten analyserer komplekse brukerforespørsler og deler dem opp i deloppgaver for ulike spesialiserte agenter
- **Koordinering på tvers av servere**: Verten opprettholder tilkoblinger til flere MCP-servere, som hver tilbyr ulike agentfunksjoner
- **Håndtering av oppgavetilstand**: Verten sporer framdrift på tvers av flere samtidige agentoppgaver og håndterer avhengigheter og rekkefølge
- **Robusthet og nye forsøk**: Verten håndterer feil, implementerer logikk for nye forsøk og omdirigerer oppgaver når agenter blir utilgjengelige
- **Sammenstilling av resultater**: Verten kombinerer resultater fra flere agenter til sammenhengende sluttresultater

Verten utvikler seg fra en enkel klient til en intelligent orkestrator som koordinerer distribuerte agentfunksjoner, samtidig som det samme MCP-protokollgrunnlaget beholdes.

## Konklusjon

MCP-verktøy kan vise framdrift og be om input fra brukeren uten å overta vertens ansvar for modelltilbyderen. Gjør klient-/servertilstanden eksplisitt, og bruk varig lagring når en oppgave må overleve omstarter av prosesser.

## Kom i gang

Klar til å bygge ditt eget agent2agent-system? Følg disse trinnene:

### 1. Kjør demonstrasjonen

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Tilgjengelige kommandoer i interaktiv modus:**

- `travel_agent` - Bestill reise med prisbekreftelse via innhenting av input
- `research_agent` - Simuler en arbeidsflyt for forskning (ingen kilder eller modeller blir brukt)
- `list` - Vis alle tilgjengelige verktøy
- `help` - Vis detaljert kommandohjelp
- `quit` - Avslutt klienten

Kjør den korte framdriftsdemonstrasjonen i en annen terminal med:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Hendelseslageret i minnet går tapt når serveren stopper. Eksemplet gjenopptar ikke en klient etter omstart av en prosess.

### 2. Utforsk og utvid

- **Utforsk eksemplene**: Ta en titt på denne [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Bli med i fellesskapet**: Delta i diskusjoner om MCP på GitHub
- **Eksperimenter**: Start med et enkelt verktøy og legg til framdriftsvarsler, innhenting av input og koordinering mellom flere agenter

Dette demonstrerer hvordan MCP muliggjør intelligent agentatferd samtidig som enkelheten ved verktøybasert bruk opprettholdes.

Samlet sett utvikler MCP-protokollspesifikasjonen seg raskt; leseren oppfordres til å se gjennom det offisielle dokumentasjonsnettstedet for de nyeste oppdateringene - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->