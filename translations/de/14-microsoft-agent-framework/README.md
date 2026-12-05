# Erkundung des Microsoft Agent Framework

![Agent Framework](../../../translated_images/de/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Einführung

Diese Lektion behandelt:

- Das Verständnis des Microsoft Agent Framework: Hauptmerkmale und Nutzen  
- Erkundung der Schlüsselkonzepte des Microsoft Agent Framework
- Erfahrene MAF-Muster: Workflows, Middleware und Speicher

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie man:

- Produktionsreife KI-Agenten mit dem Microsoft Agent Framework erstellt
- Die Kernfunktionen des Microsoft Agent Framework auf Ihre agentischen Anwendungsfälle anwendet
- Fortgeschrittene Muster wie Workflows, Middleware und Beobachtbarkeit nutzt

## Codebeispiele 

Codebeispiele für [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) finden Sie in diesem Repository in den Dateien `xx-python-agent-framework` und `xx-dotnet-agent-framework`.

## Verständnis des Microsoft Agent Framework

![Framework Intro](../../../translated_images/de/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ist Microsofts einheitliches Framework zur Erstellung von KI-Agenten. Es bietet die Flexibilität, eine Vielzahl von agentischen Anwendungsfällen abzudecken, die sowohl in Produktions- als auch in Forschungsumgebungen zu finden sind, einschließlich:

- **Sequenzielle Agenten-Orchestrierung** in Szenarien, in denen Schritt-für-Schritt-Workflows benötigt werden.
- **Parallele Orchestrierung** in Szenarien, in denen Agenten Aufgaben gleichzeitig ausführen müssen.
- **Gruppenchat-Orchestrierung** in Szenarien, in denen Agenten gemeinsam an einer Aufgabe arbeiten können.
- **Handoff-Orchestrierung** in Szenarien, in denen Agenten die Aufgabe aneinander übergeben, sobald die Teilaufgaben abgeschlossen sind.
- **Magnetische Orchestrierung** in Szenarien, in denen ein Manager-Agent eine Aufgabenliste erstellt und modifiziert und die Koordination der Unteragenten zur Erfüllung der Aufgabe übernimmt.

Um KI-Agenten in der Produktion bereitzustellen, bietet MAF außerdem Funktionen für:

- **Beobachtbarkeit** durch den Einsatz von OpenTelemetry, wo jede Aktion des KI-Agenten, einschließlich Werkzeugaufrufen, Orchestrierungsschritten, Entscheidungsabläufen und Leistungsüberwachung über Microsoft Foundry-Dashboards, nachvollzogen wird.
- **Sicherheit** durch das native Hosting der Agenten auf Microsoft Foundry, das Sicherheitskontrollen wie rollenbasierte Zugriffssteuerung, privaten Datenumgang und integrierte Inhalts-Sicherheit umfasst.
- **Verlässlichkeit** da Agenten-Threads und Workflows pausieren, fortgesetzt und Fehler beheben können, was längere Prozesse ermöglicht.
- **Kontrolle** da Workflows mit Mensch im Loop unterstützt werden, bei denen Aufgaben als zur menschlichen Genehmigung markiert sind.

Microsoft Agent Framework legt außerdem Wert auf Interoperabilität durch:

- **Cloud-Unabhängigkeit** – Agenten können in Containern, lokal vor Ort und in mehreren verschiedenen Clouds betrieben werden.
- **Anbieter-Unabhängigkeit** – Agenten können mit Ihrem bevorzugten SDK erstellt werden, einschließlich Azure OpenAI und OpenAI.
- **Integration offener Standards** – Agenten können Protokolle wie Agent-to-Agent (A2A) und Model Context Protocol (MCP) nutzen, um andere Agenten und Werkzeuge zu entdecken und zu verwenden.
- **Plugins und Konnektoren** – Verbindungen können zu Daten- und Speicherdiensten wie Microsoft Fabric, SharePoint, Pinecone und Qdrant hergestellt werden.

Schauen wir uns an, wie diese Funktionen auf einige der Kernkonzepte des Microsoft Agent Framework angewendet werden.

Führen Sie Ihren Microsoft Agent Framework-Code lokal aus, stellen Sie ihn als gehosteten Agent auf Microsoft Foundry bereit oder verbinden Sie ihn mit einem Foundry-Promptagenten. Die Verwendung eines Promptagenten bedeutet, dass Foundry die Orchestrierung dieses Agenten übernimmt; das Bereitstellen eines gehosteten Agenten bedeutet, dass Ihr Code die Orchestrierung selbst übernimmt, während Foundry das Hosting verwaltet. Überprüfen Sie die [Microsoft-Agententypen im Überblick in Lektion 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), um Ihre Framework-Wahl von Ihren Laufzeit- und Hosting-Optionen zu trennen.

## Schlüsselkonzepte des Microsoft Agent Framework

### Agenten

![Agent Framework](../../../translated_images/de/agent-components.410a06daf87b4fef.webp)

**Erstellen von Agenten**

Die Erstellung eines Agenten erfolgt durch Definition des Inferenzdienstes (LLM-Anbieter), einer
Reihe von Anweisungen, denen der KI-Agent folgen soll, und eines zugewiesenen `name`.
Installieren Sie die Kursabhängigkeiten und konfigurieren Sie Ihr Microsoft Foundry-Projekt
mit dem [Kurseinrichtungsleitfaden](../00-course-setup/README.md), bevor Sie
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

Für einen eigenständigen Azure OpenAI-Endpunkt sehen Sie sich das [Beispiel Lektion 2 Azure OpenAI](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) an.
Wenn Sie auch OpenAI verwenden, setzen Sie `OPENAI_API_KEY` in Ihrer Umgebung. `OpenAIChatClient`
verwendet die Responses API, und `OpenAIChatCompletionClient` verwendet die Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Für einen OpenAI-kompatiblen Chat Completions-Endpunkt geben Sie dessen Basis-URL und Modell an.
Dieses [MiniMax](https://platform.minimaxi.com/) Beispiel benötigt ebenfalls `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Für entfernte Agenten, die das A2A-Protokoll verwenden, siehe das [Beispiel Lektion 11 A2A](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Ausführen von Agenten**

Verwenden Sie `agent.run()` für eine vollständige Antwort. Um Updates zu erhalten, sobald sie eintreffen,
iterieren Sie über `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Jeder Agentenlauf kann auch Optionen haben, um Parameter wie `max_tokens`, die der Agent verwendet, `tools`, die dieser Agent aufrufen kann, und sogar die selbst verwendete `model` anzupassen.

Dies ist nützlich in Fällen, in denen bestimmte Modelle oder Werkzeuge zur Erfüllung einer Benutzeraufgabe erforderlich sind.

**Werkzeuge**

Werkzeuge können sowohl bei der Definition des Agenten festgelegt werden:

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

**Agenten-Sitzungen**

Verwenden Sie `agent.create_session()` und übergeben Sie dieselbe Sitzung bei jedem Lauf, um
den Gesprächszustand über die einzelnen Runden hinweg beizubehalten. Ein Lauf ohne Sitzung teilt
keinen Kontext mit einem späteren Lauf.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Sie können die Sitzung dann serialisieren, um sie später zu speichern:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent Middleware**

Agenten interagieren mit Werkzeugen und LLMs, um Aufgaben des Benutzers zu erfüllen. In bestimmten Szenarien möchten wir zwischen diesen Interaktionen Aktionen ausführen oder verfolgen. Die Agent-Middleware ermöglicht uns dies durch:

*Funktion-Middleware*

Diese Middleware erlaubt es uns, eine Aktion zwischen dem Agenten und einer Funktion/einem Werkzeug auszuführen, die er aufruft. Ein Beispiel dafür wäre, wenn Sie Protokollierungen des Funktionsaufrufs durchführen möchten.

Im folgenden Code definiert `next`, ob die nächste Middleware oder die eigentliche Funktion aufgerufen werden soll.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Chat-Middleware*

Diese Middleware ermöglicht es uns, eine Aktion zwischen dem Agenten und den Anfragen zwischen dem LLM auszuführen oder zu protokollieren.

Diese enthält wichtige Informationen wie die `messages`, die an den AI-Dienst gesendet werden.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**Agentenspeicher**

Wie in der `Agentic Memory` Lektion behandelt, ist Speicher ein wichtiges Element, damit der Agent über verschiedene Kontexte hinweg operieren kann. MAF bietet verschiedene Arten von Speichern an:

*In-Memory-Speicher*

Dies ist der Speicher, der während der Laufzeit in Sitzungen gespeichert wird.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Persistente Nachrichten*

Dieser Speicher wird verwendet, um den Gesprächsverlauf über verschiedene Sitzungen hinweg zu speichern. Er wird mithilfe von `chat_message_store_factory` definiert:

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*Dynamischer Speicher*

Dieser Speicher wird vor der Ausführung der Agenten zum Kontext hinzugefügt. Diese Speicher können in externen Diensten wie mem0 abgelegt werden:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**Agentenbeobachtbarkeit**

Beobachtbarkeit ist wichtig, um zuverlässige und wartbare agentische Systeme zu bauen. MAF integriert OpenTelemetry, um Tracing und Metriken für bessere Beobachtbarkeit bereitzustellen.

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

MAF bietet Workflows, das sind vordefinierte Schritte zur Erledigung einer Aufgabe, und schließt KI-Agenten als Komponenten in diese Schritte ein.

Workflows bestehen aus verschiedenen Komponenten, die einen besseren Kontrollfluss ermöglichen. Sie erlauben auch **Multi-Agent-Orchestrierung** und **Checkpointing**, um Workflow-Zustände zu speichern.

Die Kernkomponenten eines Workflows sind:

**Executors (Ausführer)**

Executors erhalten Eingabenachrichten, führen ihre zugewiesenen Aufgaben aus und erzeugen anschließend eine Ausgabenachricht. Dadurch wird der Workflow vorangetrieben und die größere Aufgabe abgeschlossen. Executors können entweder KI-Agenten oder benutzerdefinierte Logik sein.

**Kanten**

Kanten werden verwendet, um den Nachrichtenfluss in einem Workflow zu definieren. Diese können sein:

*Direkte Kanten* - Einfache Eins-zu-eins-Verbindungen zwischen Executors:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Bedingte Kanten* - Werden aktiviert, wenn eine bestimmte Bedingung erfüllt ist. Zum Beispiel, wenn Hotelzimmer nicht verfügbar sind, kann ein Executor andere Optionen vorschlagen.

*Switch-Case-Kanten* - Leiten Nachrichten je nach festgelegten Bedingungen an verschiedene Executors weiter. Zum Beispiel, wenn ein Reisekunde Prioritätszugang hat und seine Aufgaben über einen anderen Workflow bearbeitet werden.

*Fan-Out-Kanten* - Senden eine Nachricht an mehrere Ziele.

*Fan-In-Kanten* - Sammeln mehrere Nachrichten von verschiedenen Executors und senden sie an ein Ziel.

**Ereignisse**

Um die Beobachtbarkeit von Workflows zu verbessern, bietet MAF eingebaute Ereignisse für die Ausführung, darunter:

- `WorkflowStartedEvent`  - Workflow-Ausführung beginnt
- `WorkflowOutputEvent` - Workflow erzeugt eine Ausgabe
- `WorkflowErrorEvent` - Workflow stößt auf einen Fehler
- `ExecutorInvokeEvent`  - Executor beginnt mit der Verarbeitung
- `ExecutorCompleteEvent`  - Executor beendet die Verarbeitung
- `RequestInfoEvent` - Eine Anfrage wird ausgegeben

## Erweiterte MAF-Muster

Die obigen Abschnitte behandeln die Schlüsselkonzepte des Microsoft Agent Frameworks. Beim Erstellen komplexerer Agenten sollten Sie folgende erweiterte Muster in Betracht ziehen:

- **Middleware-Komposition**: Verketten Sie mehrere Middleware-Handler (Protokollierung, Authentifizierung, Ratenbegrenzung) mithilfe von Funktions- und Chat-Middleware für eine feingranulare Steuerung des Agentenverhaltens.
- **Workflow-Checkpointing**: Verwenden Sie Workflow-Ereignisse und Serialisierung, um lang laufende Agentenprozesse zu speichern und fortzusetzen.
- **Dynamische Werkzeugauswahl**: Kombinieren Sie RAG über Werkzeugbeschreibungen mit der Werkzeugregistrierung von MAF, um nur relevante Werkzeuge pro Anfrage anzubieten.
- **Multi-Agenten-Übergabe**: Verwenden Sie Workflow-Kanten und bedingtes Routing, um die Übergabe zwischen spezialisierten Agenten zu orchestrieren.

## Hosting von LangChain / LangGraph-Agenten auf Microsoft Foundry

Microsoft Agent Framework ist **framework-kompatibel** — Sie sind nicht auf Agenten beschränkt, die mit MAF geschrieben wurden. Wenn Sie bereits einen Agenten mit **LangChain** oder **LangGraph** gebaut haben, können Sie ihn als **Microsoft Foundry gehosteten Agenten** ausführen, sodass Foundry die Laufzeit, Sitzungen, Skalierung, Identität und Protokoll-Endpunkte verwaltet, während Ihre Agentenlogik in LangGraph verbleibt.

Dies erfolgt mit dem `langchain_azure_ai.agents.hosting` Paket, das einen kompilierten LangGraph-Graph über dieselben Protokolle bereitstellt, die Foundry-gehostete Agenten verwenden.

**1. Installieren Sie das Hosting-Extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Das `hosting` Extra installiert die Foundry-Protokollbibliotheken: `azure-ai-agentserver-responses` (den OpenAI-kompatiblen `/responses` Endpunkt) und `azure-ai-agentserver-invocations` (den generischen `/invocations` Endpunkt).

**2. Wählen Sie ein Hosting-Protokoll:**

| Protokoll | Host-Klasse | Endpunkt | Anwendungsfall |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Sie möchten OpenAI-kompatiblen Chat, Streaming, Antwortverlauf und Gesprächsverkettung — die empfohlene Standardwahl für konversationelle Agenten. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Sie benötigen eine benutzerdefinierte JSON-Struktur, einen Webhook-ähnlichen Endpunkt oder nicht-konversationelle Verarbeitung. |

Da die **Responses API die primäre API für agentenbasierte Entwicklung in Foundry ist**, starten Sie für die meisten Agenten mit `ResponsesHostServer`.

**3. Konfigurieren Sie Umgebungsvariablen** (`az login` zuerst, damit sich `DefaultAzureCredential` authentifizieren kann):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Wenn der Agent später als gehosteter Agent in Foundry ausgeführt wird, injiziert die Plattform `FOUNDRY_PROJECT_ENDPOINT` automatisch.

**4. Stellen Sie einen LangGraph-Agenten über das Responses-Protokoll bereit:**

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

Führen Sie ihn lokal mit `python main.py` aus, und senden Sie dann eine Responses-Anfrage an `http://localhost:8088/responses`.

**Wichtige Verhaltensweisen:**

- **Gespräche**: Clients setzen ein Gespräch fort, indem sie `previous_response_id` oder eine `conversation` ID übergeben. Wenn Ihr Graph mit einem LangGraph-Checkpoint kompiliert ist, verknüpft Foundry den Gesprächszustand mit dem Checkpoint (verwenden Sie in der Produktion einen dauerhaften Checkpoint; `MemorySaver` ist für lokale Tests geeignet).
- **Mensch in der Schleife**: Wenn Ihr Graph LangGraph `interrupt()` verwendet, zeigt `ResponsesHostServer` die ausstehende Unterbrechung als Responses `function_call` / `mcp_approval_request` Element an, und Clients setzen mit einem passenden `function_call_output` / `mcp_approval_response` fort.
- **Bereitstellung in Foundry**: Verwenden Sie die Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (lokal, erfordert Docker), dann `azd provision` und `azd deploy`. Die Bereitstellung als gehosteter Agent erfordert die Rolle **Foundry Project Manager**.

Eine lauffähige Version dieses Beispiels finden Sie in [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Für die vollständige Anleitung (Invocations-Protokoll, benutzerdefinierte Anfrageschemata und Fehlerbehebung) siehe [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Code-Beispiele 

Codebeispiele für das Microsoft Agent Framework finden Sie in diesem Repository unter den Dateien `xx-python-agent-framework` und `xx-dotnet-agent-framework`.

## Haben Sie weitere Fragen zum Microsoft Agent Framework?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende zu treffen, an Sprechstunden teilzunehmen und Ihre Fragen zu KI-Agenten beantwortet zu bekommen.
## Vorherige Lektion

[Speicher für KI-Agenten](../13-agent-memory/README.md)

## Nächste Lektion

[Erstellung von Computer Use Agents (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->