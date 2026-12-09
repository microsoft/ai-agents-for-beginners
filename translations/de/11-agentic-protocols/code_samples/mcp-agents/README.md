# Kommunikationssysteme von Agent zu Agent mit MCP erstellen

> Dieses Beispiel verwendet das MCP-Python-SDK 2.3.0, um Streamable HTTP, Fortschrittsaktualisierungen, menschliche Rückfragen und einen In-Memory-Ereignisspeicher zu demonstrieren. Es speichert keine Client-Sitzungen über Prozessneustarts hinweg. Serverseitiges Sampling wird nicht verwendet; verbinden Sie direkt einen Modellanbieter, wenn der Server vom Modell generierte Inhalte benötigt.

MCP bietet Hosts eine standardisierte Möglichkeit, eine Verbindung zu Tools und Daten herzustellen. Dieses Beispiel konzentriert sich auf aktuelle SDK-Muster für Streamable HTTP, Fortschrittsbenachrichtigungen und Rückfragen. Aktuelle Hinweise zur Integration in das Agent Framework finden Sie in der [Migrationsanleitung für MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Der eigenständige Client verwendet `ClientSession`, um Protokollfortschritt und Rückfragen direkt über Callbacks zu demonstrieren. Dies ist etwas anderes als das Einfügen einer Sitzung niedriger Ebene in ein MCP-Tool des Agent Framework; für vom Framework verwaltete MCP-Tools verwenden Sie den in der Migrationsanleitung beschriebenen Lebenszyklus von `mcp.Client` auf hoher Ebene.

## Das Missverständnis rund um Agenten und Tools

Da immer mehr Entwickler Tools mit agentenähnlichem Verhalten untersuchen (lange Laufzeiten, möglicherweise erforderliche zusätzliche Eingaben während der Ausführung usw.), herrscht häufig das Missverständnis, MCP sei vor allem deshalb ungeeignet, weil sich frühe Beispiele für seine Tool-Primitive auf einfache Anfrage-Antwort-Muster konzentrierten.

MCP-Tools können lang laufendes Agentenverhalten unterstützen, wenn Host und Server die entsprechenden Protokollfunktionen implementieren:

- **Streaming und Teilergebnisse**: Echtzeit-Fortschrittsaktualisierungen während der Ausführung
- **Ereigniswiedergabe**: Ein Server kann einen Ereignisspeicher für unterstützte Wiederverbindungsabläufe bereitstellen; der Speicher dieses Beispiels befindet sich im Arbeitsspeicher und ist nicht dauerhaft.
- **Dauerhaftigkeit**: Persistente Ressourcen können den Aufgabenstatus über Serverneustarts hinweg speichern, wenn sie durch dauerhaften Speicher gesichert sind.
- **Mehrere Interaktionen**: Rückfragen ermöglichen es einem Server, menschliche Eingaben anzufordern. Für vom Modell generierte Inhalte rufen Sie direkt einen Anbieter auf, anstatt neue serverseitig initiierte Sampling-Integrationen zu starten.

Diese Funktionen lassen sich kombinieren, um komplexe agentenbasierte und Multi-Agent-Anwendungen zu ermöglichen, die alle über das MCP-Protokoll bereitgestellt werden.

Der Einfachheit halber bezeichnen wir einen Agenten als ein „Tool“, das auf einem MCP-Server verfügbar ist. Dies setzt eine Host-Anwendung voraus, die einen MCP-Client implementiert, eine Sitzung mit dem MCP-Server aufbaut und den Agenten aufrufen kann.

## Was macht ein MCP-Tool „agentenbasiert“?

Bevor wir uns mit der Implementierung befassen, legen wir fest, welche Infrastruktur erforderlich ist, um lang laufende Agenten zu unterstützen.

> Wir definieren einen Agenten als eine Entität, die über längere Zeiträume autonom arbeiten kann und in der Lage ist, komplexe Aufgaben zu bewältigen, die mehrere Interaktionen oder Anpassungen auf Grundlage von Echtzeit-Feedback erfordern können.

### 1. Streaming und Teilergebnisse

Herkömmliche Anfrage-Antwort-Muster eignen sich nicht für lang laufende Aufgaben. Agenten müssen Folgendes bereitstellen:

- Echtzeit-Fortschrittsaktualisierungen
- Zwischenergebnisse

**MCP-Unterstützung**: Ressourcenaktualisierungsbenachrichtigungen ermöglichen das Streaming von Teilergebnissen. Dafür ist jedoch eine sorgfältige Gestaltung erforderlich, um Konflikte mit dem 1:1-Anfrage-Antwort-Modell von JSON-RPC zu vermeiden.

| Funktion                   | Anwendungsfall                                                                                                                                                               | MCP-Unterstützung                                                                         |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Echtzeit-Fortschrittsaktualisierungen | Ein Benutzer fordert eine Codebase-Migration an. Der Agent streamt den Fortschritt: „10 % – Abhängigkeiten werden analysiert... 25 % – TypeScript-Dateien werden konvertiert... 50 % – Importe werden aktualisiert...“          | ✅ Fortschrittsbenachrichtigungen                                                                  |
| Teilergebnisse             | Bei der Aufgabe „Buch generieren“ werden Teilergebnisse gestreamt, z. B. 1) Handlungsbogen, 2) Kapitelübersicht, 3) jedes Kapitel nach Fertigstellung. Der Host kann jede Phase prüfen, abbrechen oder umleiten. | ✅ Benachrichtigungen können um Teilergebnisse „erweitert“ werden; siehe Vorschläge in PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Abbildung 1:</strong> Dieses Diagramm veranschaulicht, wie ein MCP-Agent der Host-Anwendung während einer lang laufenden Aufgabe Echtzeit-Fortschrittsaktualisierungen und Teilergebnisse streamt, sodass der Benutzer die Ausführung in Echtzeit überwachen kann.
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

### 2. Fortsetzbarkeit

Agenten müssen Netzwerkunterbrechungen zuverlässig bewältigen:

- Wiederverbindung nach einer Trennung des Clients
- Fortfahren an der Stelle, an der sie aufgehört haben (erneute Nachrichtenzustellung)

**MCP-Unterstützung**: Streamable HTTP kann gespeicherte Ereignisse erneut abspielen, wenn der Server einen Ereignisspeicher bereitstellt. `SimpleEventStore` dieses Repositorys befindet sich im Arbeitsspeicher; seine Inhalte gehen verloren, wenn der Server beendet wird. Die Beispiele für SDK-2.x-Clients behandeln hier aktive Verbindungen; sie speichern keine Client-Sitzungs-IDs und setzen einen Clientprozess nach einem Neustart nicht fort.

| Funktion     | Anwendungsfall                                                                                                                                             | MCP-Unterstützung                                                               |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| Ereigniswiedergabe | Ein Client stellt die Verbindung wieder her, während der Server noch läuft, und fordert Ereignisse nach einer gespeicherten Ereignis-ID an. | ✅ Streamable HTTP kann Ereignisse wiedergeben, wenn ein Ereignisspeicher konfiguriert ist; dieses Beispiel verwendet einen Speicher im Arbeitsspeicher. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Abbildung 2:</strong> Dieses Diagramm zeigt das serverseitige Muster zur Ereigniswiedergabe. Der In-Memory-Speicher des Beispiels bleibt nach einem Serverneustart nicht erhalten, und der Client speichert den Sitzungsstatus nicht dauerhaft.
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

### 3. Dauerhaftigkeit

Lang laufende Agenten benötigen einen persistenten Status:

- Ergebnisse bleiben über Serverneustarts hinweg erhalten
- Der Status kann außerhalb des ursprünglichen Ablaufs abgerufen werden
- Fortschrittsverfolgung über Sitzungen hinweg

**MCP-Unterstützung**: MCP unterstützt jetzt einen Resource-Link-Rückgabetyp für Tool-Aufrufe. Derzeit besteht ein mögliches Muster darin, ein Tool so zu gestalten, dass es eine Ressource erstellt und sofort einen Resource-Link zurückgibt. Das Tool kann die Aufgabe im Hintergrund weiterbearbeiten und die Ressource aktualisieren. Der Client kann dann den Status dieser Ressource abfragen, um Teilergebnisse oder vollständige Ergebnisse zu erhalten (je nachdem, welche Ressourcenaktualisierungen der Server bereitstellt), oder die Ressource abonnieren, um Aktualisierungsbenachrichtigungen zu erhalten.

Eine Einschränkung besteht darin, dass das Abfragen von Ressourcen oder das Abonnieren von Aktualisierungen Ressourcen beanspruchen kann, was sich bei großem Umfang auswirkt. Ein offener Community-Vorschlag (einschließlich #992) untersucht die Möglichkeit, Webhooks oder Trigger einzubeziehen, mit denen der Server die Client-/Host-Anwendung über Aktualisierungen benachrichtigen kann.

| Funktion     | Anwendungsfall                                                                                                                                  | MCP-Unterstützung                                                   |
| ----------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| Dauerhaftigkeit | Der Server stürzt während einer Datenmigration ab. Ergebnisse und Fortschritt bleiben nach dem Neustart erhalten; der Client kann den Status prüfen und die Arbeit anhand der persistenten Ressource fortsetzen. | ✅ Resource-Links mit persistentem Speicher und Statusbenachrichtigungen |

Heute ist es üblich, ein Tool so zu gestalten, dass es eine Ressource erstellt und sofort einen Resource-Link zurückgibt. Das Tool kann die Aufgabe im Hintergrund bearbeiten, Ressourcenbenachrichtigungen als Fortschrittsaktualisierungen oder mit Teilergebnissen ausgeben und den Inhalt der Ressource bei Bedarf aktualisieren.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Abbildung 3:</strong> Dieses Diagramm zeigt, wie MCP-Agenten persistente Ressourcen und Statusbenachrichtigungen verwenden, damit lang laufende Aufgaben Serverneustarts überstehen und Clients auch nach Ausfällen den Fortschritt prüfen und Ergebnisse abrufen können.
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

### 4. Interaktionen mit mehreren Gesprächsrunden

Agenten benötigen während der Ausführung häufig zusätzliche Eingaben:

- Klärung oder Genehmigung durch einen Menschen
- KI-Unterstützung bei komplexen Entscheidungen
- Dynamische Anpassung von Parametern

**MCP-Unterstützung**: Rückfragen unterstützen menschliche Eingaben. Die Migrationsanleitung für das Agent Framework rät von neuen serverseitig initiierten Sampling-Integrationen ab; rufen Sie den Modellanbieter direkt vom Server aus auf, wenn KI-generierte Inhalte benötigt werden.

| Funktion                   | Anwendungsfall                                                                                                                                | MCP-Unterstützung                                    |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interaktionen mit mehreren Gesprächsrunden | Ein Reisebuchungsagent bittet den Benutzer um eine Preisbestätigung, bevor er die Buchung abschließt. | ✅ Rückfragen für menschliche Eingaben |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Abbildung 4:</strong> Dieses Diagramm zeigt, wie ein MCP-Server während der Ausführung menschliche Eingaben anfordern kann; Modellaufrufe bleiben in der Verantwortung der Anwendung bzw. des Anbieters.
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

## Implementierung lang laufender Agenten mit MCP – Codeübersicht

Dieses Beispiel verwendet das MCP-Python-SDK 2.3.0 mit Streamable HTTP. Es demonstriert Fortschrittsbenachrichtigungen und Rückfragen; der Server enthält außerdem einen In-Memory-Ereignisspeicher, um die Ereigniswiedergabe zu veranschaulichen. Der interaktive Client speichert keine Sitzungs-IDs und wird nach einem Prozessneustart nicht fortgesetzt.

Konkret implementieren wir einen Server mit zwei zentralen Agenten-Tools:

- **Reiseagent** – Simuliert einen Reisbuchungsdienst mit Preisbestätigung per Rückfrage
- **Rechercheagent** – Simuliert einen Rechercheablauf und meldet, dass keine Quellen oder kein Modell abgefragt werden

Beide Tools demonstrieren Fortschrittsaktualisierungen. Das Reisetool fordert außerdem über eine Rückfrage eine menschliche Bestätigung an. Das Recherchetool verzichtet bewusst auf serverseitig initiiertes Sampling; Produktionsserver sollten ihren Modellanbieter direkt aufrufen.

### Zentrale Implementierungskonzepte

In den folgenden Abschnitten werden die serverseitige Agentenimplementierung und die clientseitige Host-Verarbeitung für die einzelnen Funktionen gezeigt:

#### Streaming und Fortschrittsaktualisierungen – Echtzeit-Aufgabenstatus

Streaming ermöglicht es Agenten, während lang laufender Aufgaben Echtzeit-Fortschrittsaktualisierungen bereitzustellen, damit Benutzer über den Aufgabenstatus und Zwischenergebnisse informiert bleiben.

**Serverimplementierung (Agent sendet Fortschrittsbenachrichtigungen):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Clientimplementierung (Host empfängt Fortschrittsaktualisierungen):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Rückfragen – Benutzereingaben anfordern

Rückfragen ermöglichen es Agenten, während der Ausführung Benutzereingaben anzufordern. Dies ist bei Bestätigungen, Klärungen oder Genehmigungen während lang laufender Aufgaben unerlässlich.

**Serverimplementierung (Agent fordert eine Bestätigung an):**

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

**Clientimplementierung (Host stellt einen Rückfrage-Callback bereit):**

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

#### Modellaufrufe

Das Recherchetool in diesem Beispiel ist eine Protokolldemo und kein KI-Rechercheagent: Es simuliert Fortschritt und meldet ausdrücklich, dass keine Quellen oder kein Modell abgefragt wurden. Wenn ein Server vom Modell generierte Inhalte benötigt, sollte er den konfigurierten Anbieter direkt aufrufen. Die aktuelle Migrationsanleitung für das Agent Framework rät von neuen serverseitig initiierten MCP-Sampling-Integrationen ab.

#### Ereigniswiedergabe mit einem Ereignisspeicher

Der Server übergibt ein `EventStore` an `MCPServer.streamable_http_app`, damit der Transport gespeicherte Ereignisse wiedergeben kann. `SimpleEventStore` befindet sich im Arbeitsspeicher und ist nur für die Dauer des Serverprozesses verfügbar. Die SDK-2.x-Clients in diesem Beispiel speichern keine Sitzungs-IDs und werden nach einem Neustart des Clientprozesses nicht fortgesetzt.

**Implementierung des Ereignisspeichers (Server hält den Sitzungsstatus vor):**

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

Die Host-Anwendung kann die Verbindung wiederherstellen und eine Wiedergabe anfordern, wenn sie den erforderlichen Transportstatus beibehält. Dieses Beispiel implementiert bewusst keine clientseitige Zustandspersistenz; Produktionsanwendungen sollten den aktuellen SDK-Lebenszyklus und einen dauerhaften Aufgabenspeicher verwenden, anstatt ein veraltetes Muster mit Token-Dateien zu übernehmen.

### Codeorganisation

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Abbildung 5:</strong> Architektur eines MCP-basierten Agentensystems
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

**Wichtige Dateien:**

- **`server/server.py`** – MCP-Server mit Reisebestätigung, simulierter Recherche, Fortschrittsaktualisierungen und optionaler Ereignisspeicherung
- **`client/client.py`** – Interaktiver MCP-SDK-2.x-Client mit aktuellen APIs für Streamable HTTP, Fortschritt und Rückfragen
- **`client/long_running_client.py`** – Nicht interaktive Demo für Fortschrittsbenachrichtigungen
- **`server/event_store.py`** – In-Memory- und SQLite-Implementierungen des Ereignisspeichers

## Erweiterung auf Multi-Agent-Kommunikation mit MCP

Die oben gezeigte Implementierung lässt sich durch eine Erweiterung der Intelligenz und des Zuständigkeitsbereichs der Host-Anwendung auf Multi-Agent-Systeme ausweiten:

- **Intelligente Aufgabenzerlegung**: Der Host analysiert komplexe Benutzeranfragen und zerlegt sie in Teilaufgaben für verschiedene spezialisierte Agenten
- **Koordination mehrerer Server**: Der Host hält Verbindungen zu mehreren MCP-Servern aufrecht, von denen jeder unterschiedliche Agentenfunktionen bereitstellt
- **Aufgabenstatusverwaltung**: Der Host verfolgt den Fortschritt mehrerer gleichzeitig laufender Agentenaufgaben und verwaltet Abhängigkeiten und Reihenfolgen
- **Ausfallsicherheit und Wiederholungsversuche**: Der Host verwaltet Fehler, implementiert Wiederholungslogik und leitet Aufgaben um, wenn Agenten nicht verfügbar sind
- **Ergebnissynthese**: Der Host fügt die Ausgaben mehrerer Agenten zu konsistenten Endergebnissen zusammen

Der Host entwickelt sich von einem einfachen Client zu einem intelligenten Orchestrator, der verteilte Agentenfunktionen koordiniert und dabei dieselbe MCP-Protokollgrundlage beibehält.

## Fazit

MCP-Tools können Fortschritt anzeigen und Benutzereingaben anfordern, ohne die Zuständigkeit des Hosts für Modellanbieter zu übernehmen. Halten Sie den Status von Client und Server explizit fest und verwenden Sie dauerhaften Speicher, wenn eine Aufgabe Prozessneustarts überstehen muss.

## Erste Schritte

Möchten Sie Ihr eigenes Agent-zu-Agent-System entwickeln? Folgen Sie diesen Schritten:

### 1. Demo ausführen

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Verfügbare Befehle im interaktiven Modus:**

- `travel_agent` – Reise mit Preisbestätigung per Rückfrage buchen
- `research_agent` – Einen Rechercheablauf simulieren (es werden keine Quellen oder kein Modell abgefragt)
- `list` – Alle verfügbaren Tools anzeigen
- `help` – Detaillierte Hilfe zu Befehlen anzeigen
- `quit` – Client beenden

Führen Sie die kurze Fortschrittsdemo in einem anderen Terminal mit folgendem Befehl aus:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Der In-Memory-Ereignisspeicher geht verloren, wenn der Server beendet wird. Das Beispiel setzt einen Client nach einem Prozessneustart nicht fort.

### 2. Erkunden und erweitern

- **Beispiele erkunden**: Sehen Sie sich dieses [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents) an
- **Der Community beitreten**: Beteiligen Sie sich an MCP-Diskussionen auf GitHub
- **Experimentieren**: Beginnen Sie mit einem einfachen Tool und ergänzen Sie Fortschrittsbenachrichtigungen, Rückfragen und Multi-Agent-Koordination

Dies veranschaulicht, wie MCP intelligente Agentenverhaltensweisen ermöglicht und zugleich die Einfachheit werkzeugbasierter Ansätze bewahrt.

Insgesamt entwickelt sich die MCP-Protokollspezifikation rasant weiter; dem Leser wird empfohlen, die offizielle Dokumentationswebsite zu besuchen, um sich über die neuesten Aktualisierungen zu informieren - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->