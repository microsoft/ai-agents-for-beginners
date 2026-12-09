# Agent-naar-agentcommunicatiesystemen bouwen met MCP

> Dit voorbeeld gebruikt de MCP Python SDK 2.3.0 om Streamable HTTP, voortgangsupdates, menselijke navraag en een in-memory-gebeurtenisopslag te demonstreren. Het slaat geen clientsessies op tussen procesherstarts. Sampling geïnitieerd door de server wordt niet gebruikt; verbind rechtstreeks een modelprovider wanneer de server modelgegenereerde inhoud nodig heeft.

MCP biedt een gestandaardiseerde manier voor hosts om verbinding te maken met tools en gegevens. Dit voorbeeld richt zich op actuele SDK-patronen voor Streamable HTTP, voortgangsmeldingen en navraag. Zie voor actuele richtlijnen voor integratie met Agent Framework de [migratiehandleiding voor MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

De zelfstandige client gebruikt `ClientSession` om callbacks voor voortgang en navraag rechtstreeks op protocolniveau te demonstreren. Dit staat los van het injecteren van een low-level sessie in een MCP-tool van Agent Framework; gebruik voor door het framework beheerde MCP-tools de high-level levenscyclus van `mcp.Client` die in de migratiehandleiding wordt beschreven.

## De misvatting over agents en tools

Naarmate meer ontwikkelaars tools met agentisch gedrag verkennen (die lang draaien, mogelijk halverwege de uitvoering aanvullende invoer vereisen, enzovoort), ontstaat vaak de misvatting dat MCP niet geschikt is, vooral omdat vroege voorbeelden van de tools-primitieve eenvoudige aanvraag-antwoordpatronen benadrukten.

MCP-tools kunnen langlopende agentische processen ondersteunen wanneer de host en de server de relevante protocolfuncties implementeren:

- **Streaming en gedeeltelijke resultaten**: Realtime voortgangsupdates tijdens de uitvoering
- **Gebeurtenissen opnieuw afspelen**: Een server kan een gebeurtenisopslag bieden voor ondersteunde herverbindingen; de opslag in dit voorbeeld is in-memory en niet persistent.
- **Duurzaamheid**: Persistente resources kunnen taakstatus behouden na serverherstarts wanneer ze gebruikmaken van duurzame opslag.
- **Meerdere beurten**: Met navraag kan een server om menselijke invoer vragen. Roep voor modelgegenereerde inhoud rechtstreeks een provider aan in plaats van nieuwe integraties voor sampling geïnitieerd door de server te starten.

Deze functies kunnen worden gecombineerd om complexe agentische toepassingen en toepassingen met meerdere agents mogelijk te maken, allemaal geïmplementeerd op het MCP-protocol.

Ter referentie noemen we een agent een "tool" die beschikbaar is op een MCP-server. Dit impliceert het bestaan van een hosttoepassing die een MCP-client implementeert, een sessie met de MCP-server opzet en de agent kan aanroepen.

## Wat maakt een MCP-tool "agentisch"?

Voordat we de implementatie induiken, stellen we eerst vast welke infrastructuurmogelijkheden nodig zijn om langlopende agents te ondersteunen.

> We definiëren een agent als een entiteit die gedurende langere tijd autonoom kan werken en complexe taken kan uitvoeren waarvoor mogelijk meerdere interacties of aanpassingen op basis van realtimefeedback nodig zijn.

### 1. Streaming en gedeeltelijke resultaten

Traditionele aanvraag-antwoordpatronen werken niet voor langlopende taken. Agents moeten het volgende kunnen bieden:

- Realtime voortgangsupdates
- Tussentijdse resultaten

**MCP-ondersteuning**: Meldingen over resource-updates maken het streamen van gedeeltelijke resultaten mogelijk, al vereist dit zorgvuldig ontwerp om conflicten met het 1:1-aanvraag-antwoordmodel van JSON-RPC te voorkomen.

| Functie                    | Toepassing                                                                                                                                                                       | MCP-ondersteuning                                                                        |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Realtime voortgangsupdates | Gebruiker vraagt om een migratie van een codebase. De agent streamt de voortgang: "10% - Afhankelijkheden analyseren... 25% - TypeScript-bestanden converteren... 50% - Imports bijwerken..."          | ✅ Voortgangsmeldingen                                                                  |
| Gedeeltelijke resultaten            | Voor de taak "Een boek genereren" worden gedeeltelijke resultaten gestreamd, bijvoorbeeld 1) Verhaallijn, 2) Hoofdstukkenlijst, 3) Elk hoofdstuk zodra het is voltooid. De host kan elke fase inspecteren, annuleren of bijsturen. | ✅ Meldingen kunnen worden "uitgebreid" met gedeeltelijke resultaten; zie voorstellen in PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figuur 1:</strong> Dit diagram laat zien hoe een MCP-agent tijdens een langlopende taak realtime voortgangsupdates en gedeeltelijke resultaten naar de hosttoepassing streamt, zodat de gebruiker de uitvoering in realtime kan volgen.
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

### 2. Hervatbaarheid

Agents moeten netwerkonderbrekingen op een soepele manier kunnen afhandelen:

- Opnieuw verbinden na een verbreking van de verbinding (door de client)
- Verdergaan waar ze waren gebleven (berichten opnieuw afleveren)

**MCP-ondersteuning**: Streamable HTTP kan opgeslagen gebeurtenissen opnieuw afspelen wanneer de server een gebeurtenisopslag levert. De `SimpleEventStore` van deze repository is in-memory, dus de inhoud gaat verloren wanneer de server stopt. De SDK 2.x-clientvoorbeelden hier behandelen actieve verbindingen; ze slaan geen clientsessie-ID's op en hervatten geen clientproces na een herstart.

| Functie      | Toepassing                                                                                                                                                   | MCP-ondersteuning                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Gebeurtenissen opnieuw afspelen | Een client maakt opnieuw verbinding terwijl de server nog actief is en vraagt gebeurtenissen op na een opgeslagen gebeurtenis-ID. | ✅ Streamable HTTP kan gebeurtenissen opnieuw afspelen wanneer een gebeurtenisopslag is geconfigureerd; dit voorbeeld gebruikt in-memory-opslag. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figuur 2:</strong> Dit diagram toont het patroon voor het opnieuw afspelen van gebeurtenissen aan de serverzijde. De in-memory-opslag van het voorbeeld blijft niet behouden na een serverherstart en de client slaat geen sessiestatus op.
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

### 3. Duurzaamheid

Langlopende agents hebben persistente status nodig:

- Resultaten blijven behouden na serverherstarts
- De status kan buiten de bandbreedte om worden opgehaald
- Voortgang bijhouden tussen sessies

**MCP-ondersteuning**: MCP ondersteunt nu een type retourwaarde met een resourcelink voor toolaanroepen. Momenteel is het mogelijk om een tool zo te ontwerpen dat deze een resource aanmaakt en onmiddellijk een resourcelink retourneert. De tool kan de taak op de achtergrond blijven uitvoeren en de resource bijwerken. De client kan er vervolgens voor kiezen de status van deze resource op te vragen om gedeeltelijke of volledige resultaten te verkrijgen (afhankelijk van welke resource-updates de server aanbiedt), of zich abonneren op de resource om updatemeldingen te ontvangen.

Een beperking hiervan is dat het opvragen van resources of het abonneren op updates veel resources kan verbruiken, vooral op grote schaal. Er is een open voorstel vanuit de community (waaronder #992) dat de mogelijkheid onderzoekt om webhooks of triggers toe te voegen waarmee de server de client/hosttoepassing kan informeren over updates.

| Functie    | Toepassing                                                                                                                                        | MCP-ondersteuning                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Duurzaamheid | Server crasht tijdens een datamigratietaak. Resultaten en voortgang blijven behouden na een herstart; de client kan de status controleren en verdergaan met behulp van een persistente resource. | ✅ Resourcelinks met persistente opslag en statusmeldingen |

Een gebruikelijk patroon is tegenwoordig om een tool zo te ontwerpen dat deze een resource aanmaakt en onmiddellijk een resourcelink retourneert. De tool kan de taak op de achtergrond uitvoeren, resourcemeldingen versturen als voortgangsupdates of gedeeltelijke resultaten bevatten, en de inhoud van de resource indien nodig bijwerken.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figuur 3:</strong> Dit diagram laat zien hoe MCP-agents persistente resources en statusmeldingen gebruiken om ervoor te zorgen dat langlopende taken serverherstarts overleven, zodat clients zelfs na storingen de voortgang kunnen controleren en resultaten kunnen ophalen.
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

### 4. Interacties met meerdere beurten

Agents hebben tijdens de uitvoering vaak aanvullende invoer nodig:

- Verduidelijking of goedkeuring door een mens
- AI-ondersteuning bij complexe beslissingen
- Dynamische aanpassing van parameters

**MCP-ondersteuning**: Met navraag kan menselijke invoer worden opgevraagd. De migratiehandleiding van Agent Framework raadt nieuwe integraties voor sampling geïnitieerd door de server af; roep de modelprovider rechtstreeks aan vanuit de server wanneer AI-gegenereerde inhoud nodig is.

| Functie                 | Toepassing                                                                                                                                     | MCP-ondersteuning                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interacties met meerdere beurten | Een reisboekingsagent vraagt de gebruiker om prijsbevestiging voordat de boekingstransactie wordt voltooid. | ✅ Navraag voor menselijke invoer |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figuur 4:</strong> Dit diagram laat zien hoe een MCP-server tijdens de uitvoering om menselijke invoer kan vragen; modelaanroepen blijven de verantwoordelijkheid van de toepassing/provider.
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

## Langlopende agents op MCP implementeren - codeoverzicht

Dit voorbeeld gebruikt de MCP Python SDK 2.3.0 met Streamable HTTP. Het demonstreert voortgangsmeldingen en navraag; de server bevat ook een in-memory-gebeurtenisopslag om het opnieuw afspelen van gebeurtenissen te illustreren. De interactieve client slaat geen sessie-ID's op en wordt niet hervat na een procesherstart.

We implementeren met name een server met twee primaire agenttools:

- **Reisagent** - Simuleert een reisboekingsservice met prijsbevestiging via navraag
- **Onderzoeksagent** - Simuleert een onderzoeksworkflow en meldt dat er geen bronnen of model worden geraadpleegd

Beide tools demonstreren voortgangsupdates. De reistool vraagt ook om bevestiging van een mens via navraag. De onderzoekstool vermijdt bewust sampling geïnitieerd door de server; productieservers moeten hun modelprovider rechtstreeks aanroepen.

### Belangrijke implementatieconcepten

In de volgende secties worden de agentimplementatie aan de serverzijde en de afhandeling door de host aan de clientzijde voor elke mogelijkheid getoond:

#### Streaming en voortgangsupdates - realtime taakstatus

Met streaming kunnen agents realtime voortgangsupdates geven tijdens langlopende taken, zodat gebruikers op de hoogte blijven van de taakstatus en tussentijdse resultaten.

**Serverimplementatie (agent verstuurt voortgangsmeldingen):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Clientimplementatie (host ontvangt voortgangsupdates):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Navraag - gebruikersinvoer opvragen

Met navraag kunnen agents tijdens de uitvoering om gebruikersinvoer vragen. Dit is essentieel voor bevestigingen, verduidelijkingen of goedkeuringen tijdens langlopende taken.

**Serverimplementatie (agent vraagt om bevestiging):**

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

**Clientimplementatie (host levert een callback voor navraag):**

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

#### Modelaanroepen

De onderzoekstool in dit voorbeeld is een protocoldemo, geen AI-onderzoeker: de tool simuleert de voortgang en meldt uitdrukkelijk dat er geen bronnen of model zijn geraadpleegd. Roep de geconfigureerde provider rechtstreeks aan wanneer een server modelgegenereerde inhoud nodig heeft. De actuele migratiehandleiding van Agent Framework raadt nieuwe MCP-integraties voor sampling geïnitieerd door de server af.

#### Gebeurtenissen opnieuw afspelen met een gebeurtenisopslag

De server geeft een `EventStore` door aan `MCPServer.streamable_http_app` zodat het transport opgeslagen gebeurtenissen opnieuw kan afspelen. `SimpleEventStore` is in-memory en blijft alleen bestaan zolang het serverproces actief is. De SDK 2.x-clients in dit voorbeeld slaan geen sessie-ID's op en worden niet hervat na een herstart van het clientproces.

**Implementatie van gebeurtenisopslag (server bewaart sessiestatus):**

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

De hosttoepassing kan opnieuw verbinding maken en om opnieuw afspelen vragen wanneer ze de vereiste transportstatus behoudt. Dit voorbeeld implementeert bewust geen opslag van clientstatus; productietoepassingen moeten de actuele SDK-levenscyclus en een duurzame taakopslag gebruiken in plaats van een verouderd patroon met tokenbestanden over te nemen.

### Codeorganisatie

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figuur 5:</strong> Architectuur van een op MCP gebaseerd agentsysteem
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

**Belangrijke bestanden:**

- **`server/server.py`** - MCP-server met reisbevestiging, gesimuleerd onderzoek, voortgangsupdates en optionele gebeurtenisopslag
- **`client/client.py`** - Interactieve MCP SDK 2.x-client met actuele API's voor Streamable HTTP, voortgang en navraag
- **`client/long_running_client.py`** - Niet-interactieve demo van voortgangsmeldingen
- **`server/event_store.py`** - In-memory- en SQLite-implementaties van gebeurtenisopslag

## Uitbreiding naar communicatie tussen meerdere agents op MCP

De bovenstaande implementatie kan worden uitgebreid naar systemen met meerdere agents door de intelligentie en reikwijdte van de hosttoepassing te vergroten:

- **Intelligente taakdecompositie**: De host analyseert complexe gebruikersverzoeken en verdeelt ze in subtaken voor verschillende gespecialiseerde agents
- **Coördinatie van meerdere servers**: De host onderhoudt verbindingen met meerdere MCP-servers, die elk verschillende agentmogelijkheden beschikbaar stellen
- **Taakstatusbeheer**: De host houdt de voortgang van meerdere gelijktijdige agenttaken bij en verwerkt afhankelijkheden en volgordebepaling
- **Veerkracht en nieuwe pogingen**: De host beheert storingen, implementeert logica voor nieuwe pogingen en routeert taken opnieuw wanneer agents niet beschikbaar zijn
- **Resultaatsynthese**: De host combineert uitvoer van meerdere agents tot samenhangende eindresultaten

De host ontwikkelt zich van een eenvoudige client tot een intelligente orkestrator die gedistribueerde agentmogelijkheden coördineert en tegelijkertijd dezelfde MCP-protocolbasis behoudt.

## Conclusie

MCP-tools kunnen voortgang zichtbaar maken en om gebruikersinvoer vragen zonder de verantwoordelijkheden van de host voor modelproviders over te nemen. Houd de client-/serverstatus expliciet en gebruik duurzame opslag wanneer een taak procesherstarts moet overleven.

## Aan de slag

Klaar om je eigen agent2agent-systeem te bouwen? Volg deze stappen:

### 1. Voer de demo uit

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Beschikbare opdrachten in de interactieve modus:**

- `travel_agent` - Boek een reis met prijsbevestiging via navraag
- `research_agent` - Simuleer een onderzoeksworkflow (er worden geen bronnen of modellen geraadpleegd)
- `list` - Toon alle beschikbare tools
- `help` - Toon gedetailleerde hulp bij opdrachten
- `quit` - Sluit de client af

Voer de korte voortgangsdemo uit in een andere terminal met:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

De in-memory-gebeurtenisopslag gaat verloren wanneer de server stopt. Het voorbeeld hervat geen client na een procesherstart.

### 2. Verken en breid uit

- **Verken de voorbeelden**: Bekijk deze [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Word lid van de community**: Neem deel aan MCP-discussies op GitHub
- **Experimenteer**: Begin met een eenvoudige tool en voeg voortgangsmeldingen, navraag en coördinatie van meerdere agents toe

Dit laat zien hoe MCP intelligent agentgedrag mogelijk maakt, terwijl de eenvoud van tools behouden blijft.

Over het algemeen evolueert de MCP-protocolspecificatie snel; de lezer wordt aangemoedigd de officiële documentatiewebsite te raadplegen voor de meest recente updates - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->