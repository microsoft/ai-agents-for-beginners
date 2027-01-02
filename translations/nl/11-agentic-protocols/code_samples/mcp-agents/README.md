# Communicatiesystemen tussen agents bouwen met MCP

> Dit voorbeeld gebruikt de MCP Python SDK 2.3.0 om Streamable HTTP, voortgangsupdates, menselijke elicitation en een in-memory-eventstore te demonstreren. Het bewaart geen clientsessies na een procesherstart. Sampling die door de server wordt gestart, wordt niet gebruikt; verbind rechtstreeks met een modelprovider wanneer de server door een model gegenereerde inhoud nodig heeft.

MCP biedt hosts een standaardmanier om verbinding te maken met tools en gegevens. Dit voorbeeld richt zich op actuele SDK-patronen voor Streamable HTTP, voortgangsnotificaties en elicitation. Zie voor actuele richtlijnen voor integratie met Agent Framework de [migratiehandleiding voor MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

De zelfstandige client gebruikt `ClientSession` om callbacks op protocolniveau voor voortgang en elicitation rechtstreeks te demonstreren. Dit staat los van het injecteren van een low-level sessie in een MCP-tool van Agent Framework; gebruik voor door het framework beheerde MCP-tools de high-level `mcp.Client` levenscyclus die in de migratiehandleiding wordt beschreven.

## De agent-/toolmisvatting

Nu meer ontwikkelaars tools met agentisch gedrag verkennen (die langdurig draaien, tijdens de uitvoering aanvullende invoer nodig kunnen hebben, enz.), bestaat de veelvoorkomende misvatting dat MCP vooral ongeschikt is omdat vroege voorbeelden van de tools-primitief gericht waren op eenvoudige verzoek-antwoordpatronen.

MCP-tools kunnen langdurig agentisch gedrag ondersteunen wanneer de host en server de relevante protocolfuncties implementeren:

- **Streaming en gedeeltelijke resultaten**: Realtime voortgangsupdates tijdens de uitvoering
- **Gebeurtenissen opnieuw afspelen**: Een server kan een eventstore aanbieden voor ondersteunde herverbindingsstromen; de store van dit voorbeeld bevindt zich in het geheugen en is niet persistent.
- **Persistentie**: Persistente resources kunnen de taakstatus na serverherstarts behouden wanneer ze door persistente opslag worden ondersteund.
- **Meerdere beurten**: Met elicitation kan een server om menselijke invoer vragen. Roep voor door een model gegenereerde inhoud rechtstreeks een provider aan in plaats van nieuwe integraties voor sampling die door de server wordt gestart op te zetten.

Deze functies kunnen worden gecombineerd om complexe agentische en multi-agenttoepassingen mogelijk te maken, allemaal geïmplementeerd op het MCP-protocol.

Ter referentie noemen we een agent een 'tool' die beschikbaar is op een MCP-server. Dit veronderstelt het bestaan van een hosttoepassing met een MCP-client die een sessie met de MCP-server opzet en de agent kan aanroepen.

## Wat maakt een MCP-tool 'agentisch'?

Voordat we op de implementatie ingaan, bekijken we welke infrastructuurmogelijkheden nodig zijn om langdurig draaiende agents te ondersteunen.

> We definiëren een agent als een entiteit die gedurende langere tijd autonoom kan werken en complexe taken kan afhandelen waarvoor mogelijk meerdere interacties of aanpassingen op basis van realtime feedback nodig zijn.

### 1. Streaming en gedeeltelijke resultaten

Traditionele verzoek-antwoordpatronen zijn niet geschikt voor langdurige taken. Agents moeten het volgende kunnen bieden:

- Realtime voortgangsupdates
- Tussentijdse resultaten

**MCP-ondersteuning**: Notificaties over resource-updates maken het mogelijk gedeeltelijke resultaten te streamen, maar dit vereist zorgvuldig ontwerp om conflicten met het 1:1-verzoek-/antwoordmodel van JSON-RPC te voorkomen.

| Functie                    | Gebruiksscenario                                                                                                                                                                       | MCP-ondersteuning                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Realtime voortgangsupdates | Een gebruiker vraagt om een migratietaak voor een codebase. De agent streamt voortgang: "10% - Afhankelijkheden analyseren... 25% - TypeScript-bestanden converteren... 50% - Imports bijwerken..."          | ✅ Voortgangsnotificaties                                                                  |
| Gedeeltelijke resultaten            | Een taak als "Een boek genereren" streamt gedeeltelijke resultaten, bijvoorbeeld: 1) Verhaallijn, 2) Hoofdstukkenlijst, 3) Elk hoofdstuk zodra het klaar is. De host kan op elk moment de voortgang bekijken, annuleren of bijsturen. | ✅ Notificaties kunnen worden 'uitgebreid' met gedeeltelijke resultaten; zie voorstellen in PR 383 en 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Afbeelding 1:</strong> Dit diagram laat zien hoe een MCP-agent tijdens een langdurige taak realtime voortgangsupdates en gedeeltelijke resultaten naar de hosttoepassing streamt, zodat de gebruiker de uitvoering in realtime kan volgen.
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

Agents moeten netwerkonderbrekingen soepel kunnen opvangen:

- Opnieuw verbinden na (een client-) verbinding die is verbroken
- Verdergaan waar ze gebleven waren (herlevering van berichten)

**MCP-ondersteuning**: Streamable HTTP kan opgeslagen gebeurtenissen opnieuw afspelen wanneer de server een eventstore beschikbaar stelt. De `SimpleEventStore` van deze repository is in-memory, dus de inhoud gaat verloren wanneer de server stopt. De SDK 2.x-clientvoorbeelden hier behandelen actieve verbindingen; ze bewaren geen client-sessie-ID's en hervatten een clientproces niet na een herstart.

| Functie      | Gebruiksscenario                                                                                                                                                   | MCP-ondersteuning                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Gebeurtenissen opnieuw afspelen | Een client maakt opnieuw verbinding terwijl de server nog actief is en vraagt om gebeurtenissen na een opgeslagen gebeurtenis-ID. | ✅ Streamable HTTP kan gebeurtenissen opnieuw afspelen wanneer een eventstore is geconfigureerd; dit voorbeeld gebruikt opslag in het geheugen. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Afbeelding 2:</strong> Dit diagram toont het patroon waarbij gebeurtenissen opnieuw worden afgespeeld aan de serverzijde. De in-memory-store van het voorbeeld blijft niet behouden na een serverherstart en de client bewaart de sessiestatus niet.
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

### 3. Persistentie

Langdurig draaiende agents hebben een persistente status nodig:

- Resultaten blijven behouden na serverherstarts
- De status kan buiten de sessie om worden opgevraagd
- Voortgang bijhouden over meerdere sessies

**MCP-ondersteuning**: MCP ondersteunt nu een Resource-link-retourtype voor toolaanroepen. Een mogelijk patroon is momenteel een tool te ontwerpen die een resource aanmaakt en onmiddellijk een resourcelink retourneert. De tool kan de taak op de achtergrond blijven uitvoeren en de resource bijwerken. De client kan vervolgens ervoor kiezen de status van deze resource op te vragen om gedeeltelijke of volledige resultaten te verkrijgen (op basis van de resource-updates die de server aanbiedt) of zich abonneren op de resource voor notificaties over updates.

Een beperking hierbij is dat het opvragen van resources of het abonneren op updates resources kan verbruiken, met gevolgen op schaal. Er is een open voorstel vanuit de community (waaronder #992) de mogelijkheid wordt onderzocht om webhooks of triggers op te nemen die de server kan aanroepen om de client te informeren/over updates in de hosttoepassing.

| Functie    | Gebruiksscenario                                                                                                                                        | MCP-ondersteuning                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Persistentie | De server crasht tijdens een datamigratietaak. Resultaten en voortgang blijven na een herstart behouden; de client kan de status controleren en doorgaan vanaf de persistente resource. | ✅ Resourcelinks met persistente opslag en statusnotificaties |

Een gangbaar patroon is momenteel een tool te ontwerpen die een resource aanmaakt en onmiddellijk een resourcelink retourneert. De tool kan de taak op de achtergrond uitvoeren, resource-notificaties versturen die als voortgangsupdates dienen of gedeeltelijke resultaten bevatten, en de inhoud van de resource indien nodig bijwerken.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Afbeelding 3:</strong> Dit diagram laat zien hoe MCP-agents persistente resources en statusnotificaties gebruiken om ervoor te zorgen dat langdurige taken serverherstarts overleven, zodat clients de voortgang kunnen controleren en resultaten kunnen ophalen, zelfs na storingen.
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

**MCP-ondersteuning**: Elicitation ondersteunt invoer van mensen. De migratiehandleiding van Agent Framework raadt nieuwe integraties voor sampling die door de server wordt gestart af; roep de modelprovider rechtstreeks aan vanuit de server wanneer door AI gegenereerde inhoud nodig is.

| Functie                 | Gebruiksscenario                                                                                                                                     | MCP-ondersteuning                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interacties met meerdere beurten | Een reisboekingsagent vraagt de gebruiker om bevestiging van de prijs voordat de boekingstransactie wordt afgerond. | ✅ Elicitation voor invoer van mensen |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Afbeelding 4:</strong> Dit diagram laat zien hoe een MCP-server tijdens de uitvoering om menselijke invoer kan vragen; modelaanroepen blijven de verantwoordelijkheid van de applicatie-/provider.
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

## Langdurig draaiende agents implementeren op MCP - codeoverzicht

Dit voorbeeld gebruikt de MCP Python SDK 2.3.0 met Streamable HTTP. Het demonstreert voortgangsnotificaties en elicitation; de server bevat ook een in-memory-eventstore om het opnieuw afspelen van gebeurtenissen te illustreren. De interactieve client bewaart geen sessie-ID's en hervat niet na een procesherstart.

Concreet implementeren we een server met twee primaire agenttools:

- **Reisagent** - Simuleert een reisboekingsdienst met prijsbevestiging via elicitation
- **Onderzoeksagent** - Simuleert een onderzoeksworkflow en meldt dat er geen bronnen of model worden geraadpleegd

Beide tools demonstreren voortgangsupdates. De reistool vraagt ook om menselijke bevestiging via elicitation. De onderzoekstool vermijdt bewust sampling die door de server wordt gestart; productieservers moeten hun modelprovider rechtstreeks aanroepen.

### Belangrijke implementatieconcepten

In de volgende secties wordt de implementatie van agents aan de serverzijde en de afhandeling door de host aan de clientzijde voor elke mogelijkheid getoond:

#### Streaming en voortgangsupdates - realtime taakstatus

Met streaming kunnen agents tijdens langdurige taken realtime voortgangsupdates geven, zodat gebruikers op de hoogte blijven van de taakstatus en tussentijdse resultaten.

**Serverimplementatie (agent verzendt voortgangsnotificaties):**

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

#### Elicitation - gebruikersinvoer opvragen

Met elicitation kunnen agents tijdens de uitvoering om gebruikersinvoer vragen. Dit is essentieel voor bevestigingen, verduidelijkingen of goedkeuringen tijdens langdurige taken.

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

**Clientimplementatie (host biedt een elicitation-callback):**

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

De onderzoekstool in dit voorbeeld is een protocoldemo, geen AI-onderzoeker: hij simuleert voortgang en meldt expliciet dat er geen bronnen of model zijn geraadpleegd. Roep de geconfigureerde provider rechtstreeks aan wanneer een server door een model gegenereerde inhoud nodig heeft. De huidige migratiehandleiding van Agent Framework raadt nieuwe MCP-integraties voor sampling die door de server wordt gestart af.

#### Gebeurtenissen opnieuw afspelen met een eventstore

De server geeft een `EventStore` door aan `MCPServer.streamable_http_app` zodat het transport opgeslagen gebeurtenissen opnieuw kan afspelen. `SimpleEventStore` is in-memory en blijft alleen bestaan zolang het serverproces actief is. De SDK 2.x-clients in dit voorbeeld bewaren geen sessie-ID's en hervatten niet na een herstart van het clientproces.

**Implementatie van de eventstore (server bewaart sessiestatus):**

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

De hosttoepassing kan opnieuw verbinding maken en verzoeken om gebeurtenissen opnieuw af te spelen wanneer de vereiste transportstatus behouden is gebleven. Dit voorbeeld implementeert bewust geen persistentie van de clientstatus; productieapplicaties moeten de actuele SDK-levenscyclus en een persistente taakopslag gebruiken in plaats van een verouderd patroon met tokenbestanden over te nemen.

### Codeorganisatie

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Afbeelding 5:</strong> Architectuur van een op MCP gebaseerd agentsysteem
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
- **`client/client.py`** - Interactieve MCP SDK 2.x-client met actuele API's voor Streamable HTTP, voortgang en elicitation
- **`client/long_running_client.py`** - Niet-interactieve demo van voortgangsnotificaties
- **`server/event_store.py`** - In-memory- en SQLite-implementaties van de eventstore

## Uitbreiden naar communicatie tussen meerdere agents op MCP

De bovenstaande implementatie kan worden uitgebreid naar multi-agentsystemen door de intelligentie en reikwijdte van de hosttoepassing te vergroten:

- **Intelligente taakdecompositie**: De host analyseert complexe gebruikersverzoeken en splitst ze op in subtaken voor verschillende gespecialiseerde agents
- **Coördinatie tussen meerdere servers**: De host onderhoudt verbindingen met meerdere MCP-servers, die elk verschillende agentmogelijkheden aanbieden
- **Taakstatusbeheer**: De host volgt de voortgang van meerdere gelijktijdige agenttaken en beheert afhankelijkheden en volgorde
- **Veerkracht en nieuwe pogingen**: De host beheert storingen, implementeert logica voor nieuwe pogingen en leidt taken om wanneer agents niet beschikbaar zijn
- **Resultaatsynthese**: De host combineert uitvoer van meerdere agents tot samenhangende eindresultaten

De host ontwikkelt zich van een eenvoudige client tot een intelligente orkestrator die gedistribueerde agentmogelijkheden coördineert en tegelijkertijd dezelfde MCP-protocolbasis behoudt.

## Conclusie

MCP-tools kunnen voortgang tonen en om gebruikersinvoer vragen zonder de verantwoordelijkheden van de host voor modelproviders over te nemen. Maak de status van client en/server expliciet en gebruik persistente opslag wanneer een taak procesherstarts moet overleven.

## Aan de slag

Klaar om je eigen agent2agent-systeem te bouwen? Volg deze stappen:

### 1. De demo uitvoeren

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Beschikbare opdrachten in de interactieve modus:**

- `travel_agent` - Een reis boeken met prijsbevestiging via elicitation
- `research_agent` - Een onderzoeksworkflow simuleren (er worden geen bronnen of modellen geraadpleegd)
- `list` - Alle beschikbare tools tonen
- `help` - Gedetailleerde hulp bij opdrachten tonen
- `quit` - De client afsluiten

Voer de korte voortgangsdemo in een andere terminal uit met:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

De in-memory-eventstore gaat verloren wanneer de server stopt. Het voorbeeld hervat een client niet na een procesherstart.

### 2. Verkennen en uitbreiden

- **Verken de voorbeelden**: Bekijk deze [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Doe mee met de community**: Neem deel aan discussies over MCP op GitHub
- **Experimenteer**: Begin met een eenvoudige tool en voeg voortgangsnotificaties, elicitation en coördinatie tussen meerdere agents toe

Dit laat zien hoe MCP intelligent agentgedrag mogelijk maakt en tegelijkertijd de eenvoud van op tools gebaseerde oplossingen behoudt.

Al met al ontwikkelt de MCP-protocolspecificatie zich snel; de lezer wordt aangemoedigd de officiële documentatiewebsite te raadplegen voor de meest recente updates - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->