# Microsoft Agent Framework erkunden

![Agent Framework](../../../translated_images/de/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Einführung

Diese Lektion behandelt:

- Microsoft Agent Framework verstehen: wichtige Funktionen und Mehrwert  
- Die zentralen Konzepte von Microsoft Agent Framework erkunden
- Erweiterte MAF-Muster: Workflows, Middleware und Speicher

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie:

- Produktionsreife KI-Agenten mit Microsoft Agent Framework erstellen
- Die Kernfunktionen von Microsoft Agent Framework auf Ihre agentischen Anwendungsfälle anwenden
- Erweiterte Muster wie Workflows, Middleware und Observability einsetzen

## Codebeispiele 

Codebeispiele für [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) finden Sie in diesem Repository in den Dateien `xx-python-agent-framework` und `xx-dotnet-agent-framework`.

## Microsoft Agent Framework verstehen

![Framework Intro](../../../translated_images/de/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ist Microsofts einheitliches Framework zum Erstellen von KI-Agenten. Es bietet die Flexibilität, die vielfältigen agentischen Anwendungsfälle abzudecken, die sowohl in Produktions- als auch in Forschungsumgebungen auftreten, darunter:

- **Sequentielle Agentenorchestrierung** in Szenarien, in denen Schritt-für-Schritt-Workflows erforderlich sind.
- **Parallele Orchestrierung** in Szenarien, in denen Agenten Aufgaben gleichzeitig erledigen müssen.
- **Gruppenchat-Orchestrierung** in Szenarien, in denen Agenten gemeinsam an einer Aufgabe arbeiten können.
- **Übergabeorchestrierung** in Szenarien, in denen Agenten die Aufgabe aneinander übergeben, sobald die Teilaufgaben erledigt sind.
- **Magnetische Orchestrierung** in Szenarien, in denen ein Manager-Agent eine Aufgabenliste erstellt und ändert und die Koordination der Subagenten übernimmt, um die Aufgabe abzuschließen.

Um KI-Agenten für den Produktiveinsatz bereitzustellen, enthält MAF außerdem Funktionen für:

- **Observability** mithilfe von OpenTelemetry, wobei jede Aktion des KI-Agenten erfasst wird, einschließlich Toolaufrufen, Orchestrierungsschritten und Schlussfolgerungsabläufen, sowie Leistungsüberwachung über Microsoft Foundry-Dashboards.
- **Sicherheit** durch das native Hosten von Agenten in Microsoft Foundry. Dazu gehören Sicherheitskontrollen wie rollenbasierter Zugriff, der Umgang mit privaten Daten und integrierte Inhaltssicherheit.
- **Ausfallsicherheit**, da Agententhreads und Workflows angehalten, fortgesetzt und nach Fehlern wiederhergestellt werden können, wodurch länger laufende Prozesse ermöglicht werden.
- **Kontrolle**, da Workflows mit menschlicher Beteiligung unterstützt werden, in denen Aufgaben als genehmigungspflichtig gekennzeichnet sind.

Microsoft Agent Framework legt außerdem großen Wert auf Interoperabilität, indem es:

- **Cloudunabhängig ist** – Agenten können in Containern, lokal vor Ort und in verschiedenen Clouds ausgeführt werden.
- **Anbieterunabhängig ist** – Agenten können über Ihr bevorzugtes SDK erstellt werden, einschließlich Azure OpenAI und OpenAI
- **Offene Standards integriert** – Agenten können Protokolle wie Agent-to-Agent(A2A) und Model Context Protocol (MCP) nutzen, um andere Agenten und Tools zu entdecken und zu verwenden.
- **Plugins und Konnektoren** bietet – Verbindungen zu Daten- und Speicherdiensten wie Microsoft Fabric, SharePoint, Pinecone und Qdrant können hergestellt werden.

Sehen wir uns an, wie diese Funktionen auf einige der Kernkonzepte von Microsoft Agent Framework angewendet werden.

Führen Sie Ihren Microsoft-Agent-Framework-Code lokal aus, stellen Sie ihn als gehosteten Agenten in Microsoft Foundry bereit oder verbinden Sie ihn mit einem Foundry-Prompt-Agenten. Bei einem Prompt-Agenten übernimmt Foundry die Orchestrierung des Agenten; bei der Bereitstellung eines gehosteten Agenten übernimmt Ihr Code die Orchestrierung, während Foundry das Hosting verwaltet. Lesen Sie [Microsoft-Agententypen auf einen Blick in Lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), um Ihre Wahl des Frameworks von Ihrer Wahl der Laufzeitumgebung und des Hostings zu unterscheiden.

## Zentrale Konzepte von Microsoft Agent Framework

### Agenten

![Agent Framework](../../../translated_images/de/agent-components.410a06daf87b4fef.webp)

**Agenten erstellen**

Ein Agent wird erstellt, indem der Inferenzdienst (LLM-Anbieter) definiert wird, eine
Reihe von Anweisungen, denen der KI-Agent folgen soll, sowie ein zugewiesenes `name`.
Installieren Sie die Kursabhängigkeiten und konfigurieren Sie Ihr Microsoft-Foundry-Projekt
mithilfe des [Kurseinrichtungsleitfadens](../00-course-setup/README.md), bevor Sie
diese Beispiele ausführen.

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

Für einen eigenständigen Azure-OpenAI-Endpunkt finden Sie ein Beispiel unter [Azure-OpenAI-Beispiel aus Lektion 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework umfasst auch zwei OpenAI-Clients. Der Unterschied zwischen ihnen liegt darin, welche
API sie aufrufen:

• **`OpenAIChatClient`**: Verwendet die Responses API, die neuere API, die dieser Kurs für Agenten und Tools verwendet.

• **`OpenAIChatCompletionClient`**: Verwendet die Chat Completions API, die ältere API nach dem Prinzip „Nachrichten senden, eine Nachricht zurückerhalten“, die viele bestehende Apps weiterhin nutzen.

In diesem Kurs verbinden sich beide Clients mit einer Model-Bereitstellung in Microsoft Foundry. Sie übergeben
ihnen `azure_endpoint` und `credential` und verwenden dabei die Werte `AZURE_OPENAI_ENDPOINT` und
`AZURE_OPENAI_DEPLOYMENT` aus dem [Kurseinrichtungsleitfaden](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Wenn Sie nicht sicher sind, welche Option Sie wählen sollen, verwenden Sie `OpenAIChatClient`. Der Wert `model` ist der
Name Ihrer Foundry-Bereitstellung. Daher gilt für sie der
[Zeitplan für die Einstellung von Foundry-Modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
und nicht der von OpenAI.

Geben Sie für einen OpenAI-kompatiblen Chat-Completions-Endpunkt dessen Basis-URL und Modell an.
Für dieses [MiniMax](https://platform.minimaxi.com/)-Beispiel ist außerdem `MINIMAX_API_KEY` erforderlich.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Beispiele für Remote-Agenten, die das A2A-Protokoll verwenden, finden Sie unter [A2A-Beispiel aus Lektion 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agenten ausführen**

Verwenden Sie `agent.run()` für eine vollständige Antwort. Um Aktualisierungen zu erhalten, sobald sie eintreffen,
durchlaufen Sie `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Für jeden Agentenlauf können außerdem Optionen zum Anpassen von Parametern festgelegt werden, z. B. `max_tokens`, das der Agent verwendet, `tools`, das der Agent aufrufen kann, und sogar `model` selbst, das für den Agenten verwendet wird.

Das ist nützlich, wenn bestimmte Modelle oder Tools erforderlich sind, um die Aufgabe eines Benutzers abzuschließen.

**Tools**

Tools können sowohl beim Definieren des Agenten festgelegt werden:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

als auch beim Ausführen des Agenten:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentsitzungen**

Verwenden Sie `agent.create_session()` und übergeben Sie dieselbe Sitzung an jeden Lauf, um
den Gesprächsstatus über mehrere Gesprächsrunden hinweg beizubehalten. Ein Lauf ohne Sitzung teilt keinen Kontext
mit einem späteren Lauf.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Anschließend können Sie die Sitzung serialisieren, um sie für eine spätere Verwendung zu speichern:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent-Middleware**

Agenten interagieren mit Tools und LLMs, um Aufgaben von Benutzern zu erledigen. In bestimmten Szenarien möchten wir zwischen diesen Interaktionen Aktionen ausführen oder sie nachverfolgen. Agent-Middleware ermöglicht dies durch:

*Funktions-Middleware*

Mit dieser Middleware können wir eine Aktion zwischen dem Agenten und einer Funktion/einem Tool ausführen, das bzw. die er aufrufen wird. Sie kann beispielsweise verwendet werden, wenn Sie den Funktionsaufruf protokollieren möchten.

Im folgenden Code legt `next` fest, ob die nächste Middleware oder die eigentliche Funktion aufgerufen werden soll.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Chat-Middleware*

Mit dieser Middleware können wir eine Aktion zwischen dem Agenten und den Anfragen an das LLM ausführen oder protokollieren.

Sie enthält wichtige Informationen wie `messages`, die an den KI-Dienst gesendet werden.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**Agentenspeicher**

In der [Lektion zum Agentenspeicher](../13-agent-memory/README.md) haben Sie erfahren, warum Speicher wichtig ist:
er ermöglicht es einem Agenten, sich daran zu erinnern, was Sie ihm gesagt haben, sodass Sie sich nicht wiederholen müssen.
Microsoft Agent Framework bietet Ihnen drei Bausteine für Speicher, wobei jeder
auf dem vorherigen aufbaut. Sie müssen nicht alle drei gleichzeitig verwenden. Beginnen Sie mit Sitzungen und
fügen Sie die anderen hinzu, wenn Ihr Agent sie benötigt.

*Kurzzeitspeicher mit Sitzungen*

Eine **Sitzung** enthält den Verlauf eines Gesprächs. Stellen Sie sich das als Notizblock vor, den der Agent
während des Gesprächs führt. Sitzungen haben Sie oben im Abschnitt „Agentsitzungen“ kennengelernt:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Sie müssen nichts weiter einrichten. Agent Framework speichert die Nachrichten für Sie in der Sitzung,
mithilfe eines integrierten **Verlaufsanbieters** (einer Komponente, die Nachrichten lädt und speichert)
namens `InMemoryHistoryProvider`. Dieser Notizblock bleibt nur so lange erhalten, wie Ihr Programm läuft.

*Ein Gespräch für später speichern*

Um ein Gespräch nach dem Neustart Ihrer App fortzusetzen, speichern Sie die Sitzung und laden Sie sie erneut.
`to_dict()` wandelt die Sitzung einschließlich ihres Verlaufs in einfache Daten um, die Sie als JSON speichern können:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

Der Agent kann mit „Lissabon“ antworten, weil die wiederhergestellte Sitzung die früheren
Nachrichten noch enthält. In einer echten App würde man normalerweise eine gespeicherte Sitzung pro Benutzer in einer Datenbank
statt in einer lokalen Datei speichern.

*Langzeitspeicher mit Kontextanbietern*

Manchmal sollte sich ein Agent eine Information auch über *verschiedene* Gespräche hinweg merken, etwa den
bevorzugten Sitzplatz eines Reisenden. Dafür ist ein **Kontextanbieter** zuständig. Es handelt sich um eine kleine Klasse mit
zwei Hooks, die Agent Framework bei jedem Lauf aufruft:

• **`before_run`**: Wird ausgeführt, bevor das Modell aufgerufen wird. Verwenden Sie ihn, um hinzuzufügen, woran sich der Agent erinnern soll, zum Beispiel „Dieser Reisende bevorzugt einen Fensterplatz“.

• **`after_run`**: Wird ausgeführt, nachdem das Modell geantwortet hat. Verwenden Sie ihn, um neue Informationen zu erkennen, die es wert sind, gespeichert zu werden.

Hier sehen Sie einen kleinen Anbieter, der sich eine Art von Präferenz merkt:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

Um ihn zu verwenden, übergeben Sie den Anbieter an `as_agent()` zusammen mit demselben `client`, das Sie zu
Beginn dieser Lektion erstellt haben:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

Der zweite Lauf beginnt mit einer neuen Sitzung und kann daher das erste Gespräch nicht sehen. Der
Agent schlägt trotzdem einen Fensterplatz vor, weil `before_run` die gespeicherte Präferenz
zu seinen Anweisungen hinzugefügt hat. Sitzungen funktionieren weiterhin wie zuvor: Agent Framework fügt automatisch seinen
integrierten Verlaufsanbieter hinzu, sofern Sie keinen eigenen bereitstellen.

In diesem Beispiel werden die Präferenzen aller Benutzer im Arbeitsspeicher gehalten, was zum Lernen in Ordnung ist.
In einer echten App würden Sie sie pro Benutzer in einer Datenbank speichern. Fertige Speicherdienste lassen sich auf
dieselbe Weise integrieren. Das optionale Paket `agent-framework-mem0` (zum Zeitpunkt der Erstellung
eine Vorabversion) stellt beispielsweise `Mem0ContextProvider` bereit, das Erinnerungen in
[Mem0](../13-agent-memory/README.md#mem0) speichert.

**Agent-Observability**

Observability ist wichtig, um zuverlässige und wartbare agentische Systeme zu entwickeln. MAF integriert OpenTelemetry, um Traces und Metriken für eine bessere Observability bereitzustellen.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### Workflows

MAF bietet Workflows mit vordefinierten Schritten zum Erledigen einer Aufgabe, in die KI-Agenten als Komponenten eingebunden werden.

Workflows bestehen aus verschiedenen Komponenten, die eine bessere Ablaufsteuerung ermöglichen. Workflows unterstützen außerdem **Multi-Agenten-Orchestrierung** und **Checkpointing**, um Workflowzustände zu speichern.

Die Kernkomponenten eines Workflows sind:

**Executors**

Executors empfangen Eingabenachrichten, erledigen die ihnen zugewiesenen Aufgaben und erzeugen anschließend eine Ausgabenachricht. Dadurch wird der Workflow fortgesetzt und die übergeordnete Aufgabe ihrer Erledigung nähergebracht. Executors können KI-Agenten oder benutzerdefinierte Logik sein.

**Kanten**

Kanten definieren den Nachrichtenfluss in einem Workflow. Folgende Arten sind möglich:

*Direkte Kanten* – Einfache Eins-zu-eins-Verbindungen zwischen Executors:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Bedingte Kanten* – Werden aktiviert, sobald eine bestimmte Bedingung erfüllt ist. Wenn beispielsweise keine Hotelzimmer verfügbar sind, kann ein Executor andere Optionen vorschlagen.

*Switch-case-Kanten* – Leiten Nachrichten anhand definierter Bedingungen an verschiedene Executors weiter. Wenn ein Reisekunde beispielsweise bevorzugten Zugang hat, werden seine Aufgaben über einen anderen Workflow bearbeitet.

*Fan-out-Kanten* – Senden eine Nachricht an mehrere Ziele.

*Fan-in-Kanten* – Sammeln mehrere Nachrichten von verschiedenen Executors und senden sie an ein Ziel.

**Ereignisse**

Prüfen Sie `event.type` für jedes `WorkflowEvent`, um zu sehen, was passiert ist:

- `started` - Die Workflowausführung beginnt
- `output` - Der Workflow erzeugt eine Ausgabe in `event.data`
- `failed` - Der Workflow wird mit einem Fehler beendet
- `executor_invoked` - Ein Executor beginnt mit der Verarbeitung
- `executor_completed` - Ein Executor beendet die Verarbeitung
- `request_info` - Ein Executor fordert eine Eingabe an. Verwenden Sie `event.request_id`, um die Antwort zu senden.

## Erweiterte MAF-Muster

Die obigen Abschnitte behandeln die zentralen Konzepte von Microsoft Agent Framework. Wenn Sie komplexere Agenten entwickeln, sollten Sie folgende erweiterte Muster in Betracht ziehen:

- **Zusammenstellung von Middleware**: Verketten Sie mehrere Middleware-Handler (Protokollierung, Authentifizierung, Ratenbegrenzung) mithilfe von Funktions- und Chat-Middleware, um das Verhalten von Agenten präzise zu steuern.
- **Workflow-Checkpointing**: Verwenden Sie Workflowereignisse und Serialisierung, um lang laufende Agentenprozesse zu speichern und fortzusetzen.
- **Dynamische Toolauswahl**: Kombinieren Sie RAG über Toolbeschreibungen mit der Toolregistrierung von MAF, um für jede Abfrage nur relevante Tools anzubieten.
- **Übergabe zwischen mehreren Agenten**: Verwenden Sie Workflowkanten und bedingte Weiterleitung, um Übergaben zwischen spezialisierten Agenten zu orchestrieren.

## LangChain-/LangGraph-Agenten in Microsoft Foundry hosten

Microsoft Agent Framework ist **frameworkübergreifend kompatibel** — du bist nicht auf Agents beschränkt, die mit MAF geschrieben wurden. Wenn du bereits einen mit **LangChain** oder **LangGraph** erstellten Agent hast, kannst du ihn als **von Microsoft Foundry gehosteten Agent** ausführen, sodass Foundry die Laufzeitumgebung, Sitzungen, Skalierung, Identität und Protokollendpunkte für dich verwaltet, während deine Agent-Logik in LangGraph bleibt.

Dies ist mit dem Paket `langchain_azure_ai.agents.hosting` möglich, das einen kompilierten LangGraph-Graphen über dieselben Protokolle bereitstellt, die von Foundry-gehosteten Agents verwendet werden.

**1. Hosting-Extra installieren:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Das Extra `hosting` installiert die Foundry-Protokollbibliotheken: `azure-ai-agentserver-responses` (den OpenAI-kompatiblen Endpunkt `/responses`) und `azure-ai-agentserver-invocations` (den generischen Endpunkt `/invocations`).

**2. Hosting-Protokoll auswählen:**

| Protokoll | Host-Klasse | Endpunkt | Verwendung |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Wenn du OpenAI-kompatiblen Chat, Streaming, Antwortverlauf und Konversationsverknüpfung möchtest — die empfohlene Standardeinstellung für dialogorientierte Agents. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Wenn du eine benutzerdefinierte JSON-Struktur, einen Webhook-ähnlichen Endpunkt oder nicht dialogorientierte Verarbeitung benötigst. |

Da die **Responses API die primäre API für die agentenorientierte Entwicklung in Foundry ist**, solltest du für die meisten Agents mit `ResponsesHostServer` beginnen.

**3. Umgebungsvariablen konfigurieren** (`az login` zuerst, damit sich `DefaultAzureCredential` authentifizieren kann):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Wenn der Agent später als gehosteter Agent in Foundry ausgeführt wird, fügt die Plattform `FOUNDRY_PROJECT_ENDPOINT` automatisch ein.

**4. Einen LangGraph-Agent über das Responses-Protokoll bereitstellen:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

Führe ihn lokal mit `python main.py` aus und sende dann eine Responses-Anfrage an `http://localhost:8088/responses`.

**Wichtiges Verhalten:**

- **Konversationen**: Clients setzen eine Konversation fort, indem sie `previous_response_id` oder eine `conversation`-ID übergeben. Wenn dein Graph mit einem LangGraph-Checkpointing-System kompiliert wurde, ordnet Foundry den Konversationszustand dem Checkpoint zu (verwende in der Produktion ein dauerhaftes Checkpointing-System; `MemorySaver` eignet sich für lokale Tests).
- **Human-in-the-Loop**: Wenn dein Graph LangGraph `interrupt()` verwendet, stellt `ResponsesHostServer` den ausstehenden Interrupt als Responses-Element `function_call` / `mcp_approval_request` bereit, und Clients setzen die Ausführung mit einem passenden `function_call_output` / `mcp_approval_response` fort.
- **In Foundry bereitstellen**: Dieses lokale Beispiel für `ResponsesHostServer` ist für sich genommen keine Foundry-Bereitstellungsvorlage. Für eine tatsächliche Bereitstellung folge der aktuellen [Schnellstartanleitung für gehostete Agents](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), wähle den LangChain-/LangGraph-Pfad und verwende das gepflegte [Beispiel für Foundry-gehostete Agents](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Für die Bereitstellung sind die Rolle **Foundry Project Manager** und weitere Projektvoraussetzungen erforderlich; prüfe die Vorlage, bevor du Ressourcen bereitstellst.

Eine lokal ausführbare Version dieses Beispiels findest du unter [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Die vollständige Anleitung zum Hosting von LangGraph, einschließlich des Invocations-Protokolls, benutzerdefinierter Anfrageschemas und der Problembehandlung, findest du unter [LangGraph-Agents als Foundry-gehostete Agents hosten](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Codebeispiele 

Codebeispiele für Microsoft Agent Framework findest du in diesem Repository in den Dateien `xx-python-agent-framework` und `xx-dotnet-agent-framework`.

## Hast du weitere Fragen zu Microsoft Agent Framework?

Tritt dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf deine Fragen zu KI-Agents zu erhalten.
## Vorherige Lektion

[Speicher für KI-Agents](../13-agent-memory/README.md)

## Nächste Lektion

[Computer-Use-Agents (CUA) erstellen](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->