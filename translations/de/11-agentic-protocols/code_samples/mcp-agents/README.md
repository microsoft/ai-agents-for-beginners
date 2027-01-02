# Agent-zu-Agent-Kommunikationssysteme mit MCP erstellen

> Dieses Beispiel verwendet das MCP Python SDK 2.3.0, um Streamable HTTP, Fortschrittsmeldungen, menschliche Rückfragen und einen In-Memory-Ereignisspeicher zu demonstrieren. Es speichert Client-Sitzungen nicht über Prozessneustarts hinweg. Serverinitiierte Abfragen (Sampling) werden nicht verwendet; wenn der Server modellgenerierte Inhalte benötigt, verbinden Sie direkt einen Modellanbieter.

MCP bietet Hosts eine standardisierte Möglichkeit, Tools und Daten anzubinden. Dieses Beispiel konzentriert sich auf aktuelle SDK-Muster für Streamable HTTP, Fortschrittsbenachrichtigungen und Rückfragen. Aktuelle Hinweise zur Integration in das Agent Framework finden Sie im [Migrationsleitfaden für MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Der eigenständige Client verwendet `ClientSession` um Fortschritts- und Rückfrage-Callbacks direkt auf Protokollebene zu demonstrieren. Dies ist davon getrennt, eine Low-Level-Sitzung in ein MCP-Tool des Agent Framework einzuspeisen; für vom Framework verwaltete MCP-Tools verwenden Sie den übergeordneten `mcp.Client` Lebenszyklus, der im Migrationsleitfaden beschrieben wird.

## Der Agent/Irrtum über Tools

Während immer mehr Entwickler Tools mit agentischem Verhalten erkunden (lange laufen, während der Ausführung zusätzliche Eingaben benötigen usw.), hält sich häufig der Irrtum, MCP sei vor allem deshalb ungeeignet, weil sich frühe Beispiele für seine Tool-Primitiven auf einfache Anfrage-Antwort-Muster konzentrierten.

MCP-Tools können lang laufendes agentisches Verhalten unterstützen, wenn Host und Server die entsprechenden Protokollfunktionen implementieren:

- **Streaming und Teilergebnisse**: Fortschrittsmeldungen in Echtzeit während der Ausführung
- **Ereigniswiedergabe**: Ein Server kann für unterstützte Wiederverbindungsabläufe einen Ereignisspeicher bereitstellen; der Speicher dieses Beispiels ist im Arbeitsspeicher und nicht dauerhaft.
- **Dauerhaftigkeit**: Persistente Ressourcen können den Aufgabenstatus über Serverneustarts hinweg speichern, wenn sie auf dauerhaftem Speicher basieren.
- **Mehrstufige Interaktion**: Mit Rückfragen kann ein Server menschliche Eingaben anfordern. Für modellgenerierte Inhalte rufen Sie direkt einen Anbieter auf, statt neue serverinitiierte Sampling-Integrationen einzurichten.

Diese Funktionen lassen sich kombinieren, um komplexe agentische und Multi-Agent-Anwendungen zu ermöglichen, die alle auf dem MCP-Protokoll aufbauen.

Der Einfachheit halber bezeichnen wir einen Agenten als ein auf einem MCP-Server verfügbares „Tool“. Das setzt eine Hostanwendung voraus, die einen MCP-Client implementiert, eine Sitzung mit dem MCP-Server aufbaut und den Agenten aufrufen kann.

## Was macht ein MCP-Tool „agentisch“?

Bevor wir uns mit der Implementierung befassen, legen wir zunächst fest, welche Infrastruktur-Funktionen zur Unterstützung lang laufender Agenten erforderlich sind.

> Wir definieren einen Agenten als eine Entität, die über längere Zeiträume autonom arbeiten und komplexe Aufgaben bewältigen kann, für die möglicherweise mehrere Interaktionen oder Anpassungen auf Grundlage von Feedback in Echtzeit erforderlich sind.

### 1. Streaming und Teilergebnisse

Traditionelle Anfrage-Antwort-Muster eignen sich nicht für lang laufende Aufgaben. Agenten müssen Folgendes bereitstellen:

- Fortschrittsmeldungen in Echtzeit
- Zwischenergebnisse

**MCP-Unterstützung**: Ressourcenaktualisierungsbenachrichtigungen ermöglichen das Streamen von Teilergebnissen. Dafür ist jedoch eine sorgfältige Gestaltung erforderlich, um Konflikte mit dem 1:1-Anfrage-/Antwortmodell von JSON-RPC zu vermeiden.

| Funktion                    | Anwendungsfall                                                                                                                                                                       | MCP-Unterstützung                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Fortschrittsmeldungen in Echtzeit | Ein Benutzer fordert eine Migration der Codebasis an. Der Agent streamt Fortschrittsmeldungen: „10 % – Abhängigkeiten werden analysiert … 25 % – TypeScript-Dateien werden konvertiert … 50 % – Importe werden aktualisiert …“          | ✅ Fortschrittsbenachrichtigungen                                                                  |
| Teilergebnisse            | Die Aufgabe „Ein Buch generieren“ streamt Teilergebnisse, zum Beispiel 1) Handlungsbogen-Entwurf, 2) Kapitelliste, 3) Jedes Kapitel nach seiner Fertigstellung. Der Host kann jederzeit den Fortschritt prüfen, abbrechen oder die Aufgabe neu ausrichten. | ✅ Benachrichtigungen können um Teilergebnisse erweitert werden; siehe Vorschläge in PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Abbildung 1:</strong> Dieses Diagramm veranschaulicht, wie ein MCP-Agent der Hostanwendung während einer lang laufenden Aufgabe Fortschrittsmeldungen und Teilergebnisse in Echtzeit streamt, sodass Benutzer die Ausführung live verfolgen können.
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

Agenten müssen Netzwerkunterbrechungen problemlos bewältigen:

- Nach einer (Client-) Trennung erneut verbinden
- Dort weitermachen, wo sie aufgehört haben (erneute Zustellung von Nachrichten)

**MCP-Unterstützung**: Streamable HTTP kann gespeicherte Ereignisse erneut abspielen, wenn der Server einen Ereignisspeicher bereitstellt. Der `SimpleEventStore` dieses Repositorys befindet sich im Arbeitsspeicher; sein Inhalt geht verloren, wenn der Server beendet wird. Die SDK-2.x-Clientbeispiele hier decken aktive Verbindungen ab; sie speichern weder Client-Sitzungs-IDs dauerhaft noch setzen sie einen Clientprozess nach einem Neustart fort.

| Funktion      | Anwendungsfall                                                                                                                                                   | MCP-Unterstützung                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Ereigniswiedergabe | Ein Client verbindet sich erneut, während der Server noch läuft, und fordert Ereignisse nach einer gespeicherten Ereignis-ID an. | ✅ Streamable HTTP kann Ereignisse erneut abspielen, wenn ein Ereignisspeicher konfiguriert ist; dieses Beispiel verwendet einen In-Memory-Speicher. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Abbildung 2:</strong> Dieses Diagramm zeigt das serverseitige Muster zur Ereigniswiedergabe. Der In-Memory-Speicher des Beispiels übersteht keinen Serverneustart, und der Client speichert den Sitzungsstatus nicht dauerhaft.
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

Lang laufende Agenten benötigen einen persistenten Zustand:

- Ergebnisse überstehen Serverneustarts
- Der Status kann unabhängig abgerufen werden
- Fortschrittsverfolgung über Sitzungen hinweg

**MCP-Unterstützung**: MCP unterstützt inzwischen den Rückgabetyp „Resource link“ für Tool-Aufrufe. Ein mögliches Muster besteht darin, ein Tool so zu gestalten, dass es eine Ressource erstellt und sofort einen Ressourcenlink zurückgibt. Das Tool kann die Aufgabe im Hintergrund weiterbearbeiten und die Ressource aktualisieren. Der Client kann dann den Status dieser Ressource abfragen, um Teilergebnisse oder vollständige Ergebnisse zu erhalten (je nachdem, welche Ressourcenaktualisierungen der Server bereitstellt) oder die Ressource abonnieren, um Aktualisierungsbenachrichtigungen zu erhalten.

Eine Einschränkung besteht darin, dass das Abfragen von Ressourcen oder das Abonnieren von Aktualisierungen Ressourcen verbrauchen kann, was sich bei hoher Skalierung bemerkbar macht. Es gibt einen offenen Community-Vorschlag, (darunter #992) die Möglichkeit zu untersuchen, Webhooks oder Trigger einzubinden, mit denen der Server den Client benachrichtigen kann/Hostanwendung über Aktualisierungen.

| Funktion    | Anwendungsfall                                                                                                                                        | MCP-Unterstützung                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Dauerhaftigkeit | Ein Server stürzt während einer Datenmigration ab. Ergebnisse und Fortschritt bleiben nach dem Neustart erhalten; der Client kann den Status prüfen und die Aufgabe anhand der persistenten Ressource fortsetzen. | ✅ Ressourcenlinks mit persistentem Speicher und Statusbenachrichtigungen |

Ein gängiges Muster besteht darin, ein Tool so zu gestalten, dass es eine Ressource erstellt und sofort einen Ressourcenlink zurückgibt. Das Tool kann die Aufgabe im Hintergrund bearbeiten, Ressourcenbenachrichtigungen als Fortschrittsmeldungen ausgeben oder Teilergebnisse übermitteln und den Ressourceninhalt bei Bedarf aktualisieren.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Abbildung 3:</strong> Dieses Diagramm zeigt, wie MCP-Agenten persistente Ressourcen und Statusbenachrichtigungen nutzen, damit lang laufende Aufgaben Serverneustarts überstehen. So können Clients auch nach Ausfällen den Fortschritt prüfen und Ergebnisse abrufen.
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

### 4. Mehrstufige Interaktionen

Agenten benötigen während der Ausführung häufig zusätzliche Eingaben:

- Menschliche Klärung oder Genehmigung
- KI-Unterstützung bei komplexen Entscheidungen
- Dynamische Anpassung von Parametern

**MCP-Unterstützung**: Rückfragen ermöglichen menschliche Eingaben. Der Migrationsleitfaden für das Agent Framework rät von neuen serverinitiierten Sampling-Integrationen ab; rufen Sie den Modellanbieter direkt vom Server aus auf, wenn KI-generierte Inhalte benötigt werden.

| Funktion                 | Anwendungsfall                                                                                                                                     | MCP-Unterstützung                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Mehrstufige Interaktionen | Ein Reisebuchungsagent bittet den Benutzer vor Abschluss der Buchung um Bestätigung des Preises. | ✅ Rückfragen für menschliche Eingaben |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Abbildung 4:</strong> Dieses Diagramm zeigt, wie ein MCP-Server während der Ausführung menschliche Eingaben anfordern kann; Aufrufe des Modells bleiben eine Verantwortung des/Anbieters der Anwendung.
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

Dieses Beispiel verwendet das MCP Python SDK 2.3.0 mit Streamable HTTP. Es demonstriert Fortschrittsbenachrichtigungen und Rückfragen; außerdem enthält der Server einen In-Memory-Ereignisspeicher zur Veranschaulichung der Ereigniswiedergabe. Der interaktive Client speichert Sitzungs-IDs nicht dauerhaft und setzt die Sitzung nach einem Prozessneustart nicht fort.

Konkret implementieren wir einen Server mit zwei primären Agenten-Tools:

- **Reiseagent** - Simuliert einen Reisedienst mit Preisbestätigung per Rückfrage
- **Rechercheagent** - Simuliert einen Rechercheablauf und meldet, dass weder Quellen noch ein Modell abgefragt werden

Beide Tools demonstrieren Fortschrittsmeldungen. Das Reisetool fordert außerdem über eine Rückfrage eine menschliche Bestätigung an. Das Recherchetool verzichtet bewusst auf serverinitiiertes Sampling; Produktionsserver sollten ihren Modellanbieter direkt aufrufen.

### Zentrale Implementierungskonzepte

Die folgenden Abschnitte zeigen die serverseitige Agentenimplementierung und die clientseitige Verarbeitung durch den Host für die einzelnen Funktionen:

#### Streaming und Fortschrittsmeldungen – Aufgabenstatus in Echtzeit

Streaming ermöglicht es Agenten, während lang laufender Aufgaben Fortschrittsmeldungen in Echtzeit bereitzustellen, sodass Benutzer über den Aufgabenstatus und Zwischenergebnisse informiert bleiben.

**Serverimplementierung (Agent sendet Fortschrittsbenachrichtigungen):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Clientimplementierung (Host empfängt Fortschrittsmeldungen):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Rückfragen – Benutzereingaben anfordern

Mit Rückfragen können Agenten während der Ausführung Benutzereingaben anfordern. Dies ist für Bestätigungen, Klärungen oder Genehmigungen bei lang laufenden Aufgaben unerlässlich.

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

Das Recherchetool in diesem Beispiel ist eine Protokolldemonstration, kein KI-Rechercheagent: Es simuliert Fortschrittsmeldungen und gibt ausdrücklich an, dass weder Quellen noch ein Modell abgefragt wurden. Wenn ein Server modellgenerierte Inhalte benötigt, sollte er den konfigurierten Anbieter direkt aufrufen. Der aktuelle Migrationsleitfaden für das Agent Framework rät von neuen serverinitiierten MCP-Sampling-Integrationen ab.

#### Ereigniswiedergabe mit einem Ereignisspeicher

Der Server übergibt ein `EventStore` an `MCPServer.streamable_http_app` damit der Transport gespeicherte Ereignisse erneut abspielen kann. `SimpleEventStore` ist im Arbeitsspeicher und besteht nur während der Laufzeit des Serverprozesses. Die SDK-2.x-Clients in diesem Beispiel speichern Sitzungs-IDs nicht dauerhaft und setzen die Sitzung nach einem Neustart des Clientprozesses nicht fort.

**Implementierung des Ereignisspeichers (Server hält den Sitzungsstatus):**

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

Die Hostanwendung kann sich erneut verbinden und eine Wiedergabe anfordern, wenn sie den erforderlichen Transportstatus beibehält. Dieses Beispiel implementiert bewusst keine clientseitige Zustandsspeicherung; Produktionsanwendungen sollten den aktuellen SDK-Lebenszyklus und einen dauerhaften Aufgabenspeicher verwenden, statt ein veraltetes Muster mit Token-Dateien zu kopieren.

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

- **`server/server.py`** - MCP-Server mit Reisebestätigung, simulierter Recherche, Fortschrittsmeldungen und optionaler Ereignisspeicherung
- **`client/client.py`** - Interaktiver MCP-SDK-2.x-Client mit aktuellen APIs für Streamable HTTP, Fortschrittsmeldungen und Rückfragen
- **`client/long_running_client.py`** - Nicht interaktive Demo für Fortschrittsbenachrichtigungen
- **`server/event_store.py`** - In-Memory- und SQLite-Implementierungen des Ereignisspeichers

## MCP für die Multi-Agent-Kommunikation erweitern

Die obige Implementierung lässt sich auf Multi-Agent-Systeme erweitern, indem die Intelligenz und der Zuständigkeitsbereich der Hostanwendung ausgebaut werden:

- **Intelligente Aufgabenzerlegung**: Der Host analysiert komplexe Benutzeranfragen und zerlegt sie in Teilaufgaben für verschiedene spezialisierte Agenten
- **Koordination mehrerer Server**: Der Host hält Verbindungen zu mehreren MCP-Servern aufrecht, die jeweils unterschiedliche Agentenfunktionen bereitstellen
- **Verwaltung des Aufgabenstatus**: Der Host verfolgt den Fortschritt mehrerer gleichzeitig laufender Agentenaufgaben und verwaltet Abhängigkeiten sowie deren Reihenfolge
- **Ausfallsicherheit und Wiederholungen**: Der Host verwaltet Fehler, implementiert Wiederholungslogik und leitet Aufgaben um, wenn Agenten nicht verfügbar sind
- **Ergebnissynthese**: Der Host führt die Ausgaben mehrerer Agenten zu stimmigen Endergebnissen zusammen

Der Host entwickelt sich von einem einfachen Client zu einem intelligenten Orchestrator, der verteilte Agentenfunktionen koordiniert und dabei auf derselben MCP-Protokollgrundlage aufbaut.

## Fazit

MCP-Tools können Fortschritt melden und Benutzereingaben anfordern, ohne die Verantwortung des Hosts für den Modellanbieter zu übernehmen. Halten Sie den Zustand von Client/und Server klar getrennt und verwenden Sie dauerhaften Speicher, wenn eine Aufgabe Prozessneustarts überstehen muss.

## Erste Schritte

Möchten Sie Ihr eigenes Agent-zu-Agent-System erstellen? Gehen Sie dazu wie folgt vor:

### 1. Demo ausführen

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Verfügbare Befehle im interaktiven Modus:**

- `travel_agent` - Reise mit Preisbestätigung per Rückfrage buchen
- `research_agent` - Rechercheablauf simulieren (Es werden weder Quellen noch ein Modell abgefragt)
- `list` - Alle verfügbaren Tools anzeigen
- `help` - Detaillierte Hilfe zu den Befehlen anzeigen
- `quit` - Client beenden

Führen Sie die kurze Fortschrittsdemo in einem anderen Terminal mit diesem Befehl aus:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Der In-Memory-Ereignisspeicher geht verloren, wenn der Server beendet wird. Das Beispiel setzt einen Client nach einem Prozessneustart nicht fort.

### 2. Erkunden und erweitern

- **Die Beispiele erkunden**: Sehen Sie sich dieses Projekt an: [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Der Community beitreten**: An MCP-Diskussionen auf GitHub teilnehmen
- **Experimentieren**: Beginnen Sie mit einem einfachen Tool und ergänzen Sie Fortschrittsbenachrichtigungen, Rückfragen und Multi-Agent-Koordination

Dies veranschaulicht, wie MCP intelligente Agentenverhaltensweisen ermöglicht und dabei die Einfachheit werkzeugbasierter Ansätze beibehält.

Insgesamt entwickelt sich die MCP-Protokollspezifikation rasch weiter; Leserinnen und Leser werden dazu angehalten, die offizielle Dokumentationswebsite auf die neuesten Aktualisierungen zu prüfen - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->