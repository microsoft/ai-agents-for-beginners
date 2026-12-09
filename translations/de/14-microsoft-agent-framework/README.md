# Microsoft Agent Framework erkunden

![Agent Framework](../../../translated_images/de/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Einführung

In dieser Lektion behandeln wir:

- Microsoft Agent Framework verstehen: wichtige Funktionen und Mehrwert  
- Die Schlüsselkonzepte von Microsoft Agent Framework erkunden
- Erweiterte MAF-Muster: Workflows, Middleware und Speicher

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie:

- Produktionsreife KI-Agenten mit Microsoft Agent Framework erstellen
- Die Kernfunktionen von Microsoft Agent Framework auf Ihre agentischen Anwendungsfälle anwenden
- Erweiterte Muster wie Workflows, Middleware und Beobachtbarkeit verwenden

## Codebeispiele 

Codebeispiele für [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) finden Sie in diesem Repository in den Dateien `xx-python-agent-framework` und `xx-dotnet-agent-framework`.

## Microsoft Agent Framework verstehen

![Framework-Einführung](../../../translated_images/de/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ist Microsofts einheitliches Framework zum Erstellen von KI-Agenten. Es bietet die Flexibilität, eine Vielzahl agentischer Anwendungsfälle abzudecken, die sowohl in Produktions- als auch in Forschungsumgebungen auftreten, darunter:

- **Sequenzielle Agentenorchestrierung** in Szenarien, in denen schrittweise Workflows erforderlich sind.
- **Parallele Orchestrierung** in Szenarien, in denen Agenten Aufgaben gleichzeitig erledigen müssen.
- **Gruppenchat-Orchestrierung** in Szenarien, in denen Agenten gemeinsam an einer Aufgabe arbeiten können.
- **Übergabe-Orchestrierung** in Szenarien, in denen Agenten die Aufgabe aneinander übergeben, sobald die Teilaufgaben erledigt sind.
- **Magnetische Orchestrierung** in Szenarien, in denen ein Manager-Agent eine Aufgabenliste erstellt und ändert und die Koordination der Subagenten zur Erledigung der Aufgabe übernimmt.

Um KI-Agenten in der Produktion bereitzustellen, umfasst MAF außerdem Funktionen für:

- **Beobachtbarkeit** durch die Verwendung von OpenTelemetry, wobei jede Aktion des KI-Agenten erfasst wird, einschließlich Tool-Aufrufen, Orchestrierungsschritten und Reasoning-Abläufen, sowie Leistungsüberwachung über Microsoft Foundry-Dashboards.
- **Sicherheit** durch natives Hosting von Agenten auf Microsoft Foundry, einschließlich Sicherheitskontrollen wie rollenbasiertem Zugriff, dem Umgang mit privaten Daten und integrierter Inhaltssicherheit.
- **Robustheit**: Agententhreads und Workflows können angehalten, fortgesetzt und nach Fehlern wiederhergestellt werden, was länger laufende Prozesse ermöglicht.
- **Kontrolle**: Human-in-the-Loop-Workflows werden unterstützt, in denen Aufgaben als genehmigungspflichtig durch einen Menschen gekennzeichnet werden.

Microsoft Agent Framework legt außerdem Wert auf Interoperabilität durch:

- **Cloudunabhängigkeit** – Agenten können in Containern, lokal und über mehrere verschiedene Clouds hinweg ausgeführt werden.
- **Anbieterunabhängigkeit** – Agenten können mit Ihrem bevorzugten SDK erstellt werden, einschließlich Azure OpenAI und OpenAI
- **Integration offener Standards** – Agenten können Protokolle wie Agent-to-Agent(A2A) und Model Context Protocol (MCP) nutzen, um andere Agenten und Tools zu entdecken und zu verwenden.
- **Plugins und Konnektoren** – Verbindungen zu Daten- und Speicherdiensten wie Microsoft Fabric, SharePoint, Pinecone und Qdrant können hergestellt werden.

Sehen wir uns an, wie diese Funktionen auf einige der Kernkonzepte von Microsoft Agent Framework angewendet werden.

Führen Sie Ihren Microsoft-Agent-Framework-Code lokal aus, stellen Sie ihn als gehosteten Agenten in Microsoft Foundry bereit oder verbinden Sie ihn mit einem Foundry-Prompt-Agenten. Bei einem Prompt-Agenten führt Foundry die Orchestrierung dieses Agenten aus; bei der Bereitstellung als gehosteter Agent liegt die Orchestrierung in Ihrem Code, während Foundry das Hosting verwaltet. Lesen Sie [Microsoft-Agententypen auf einen Blick in Lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), um Ihre Wahl des Frameworks von Ihren Entscheidungen zu Laufzeit und Hosting abzugrenzen.

## Schlüsselkonzepte von Microsoft Agent Framework

### Agenten

![Agent Framework](../../../translated_images/de/agent-components.410a06daf87b4fef.webp)

**Agenten erstellen**

Ein Agent wird erstellt, indem der Inferenzdienst (LLM-Anbieter), eine
Reihe von Anweisungen für den KI-Agenten und ein zugewiesenes `name` festgelegt werden.
Installieren Sie die Kursabhängigkeiten und konfigurieren Sie Ihr Microsoft-Foundry-Projekt,
bevor Sie diese Beispiele ausführen. Verwenden Sie dazu den [Kursleitfaden zur Einrichtung](../00-course-setup/README.md).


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

Informationen zu einem eigenständigen Azure-OpenAI-Endpunkt finden Sie im [Azure-OpenAI-Beispiel aus Lektion 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Wenn Sie auch OpenAI verwenden, legen Sie `OPENAI_API_KEY` in Ihrer Umgebung fest. `OpenAIChatClient`
verwendet die Responses API und `OpenAIChatCompletionClient` die Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Geben Sie für einen OpenAI-kompatiblen Chat-Completions-Endpunkt dessen Basis-URL und Modell an.
Dieses [MiniMax](https://platform.minimaxi.com/)-Beispiel erfordert außerdem `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Informationen zu Remote-Agenten mit dem A2A-Protokoll finden Sie im [A2A-Beispiel aus Lektion 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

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

Für jeden Agentenlauf lassen sich Optionen festlegen, um Parameter wie `max_tokens`, das der Agent verwendet, `tools`, die der Agent aufrufen kann, und sogar das `model` selbst, das für den Agenten verwendet wird, anzupassen.

Dies ist nützlich, wenn bestimmte Modelle oder Tools zum Erledigen einer Benutzeraufgabe erforderlich sind.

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

**Agentensitzungen**

Verwenden Sie `agent.create_session()` und übergeben Sie dieselbe Sitzung an jeden Lauf, um
den Gesprächszustand über mehrere Durchläufe hinweg beizubehalten. Ein Lauf ohne Sitzung teilt keinen Kontext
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

**Agenten-Middleware**

Agenten interagieren mit Tools und LLMs, um Benutzeraufgaben zu erledigen. In bestimmten Szenarien möchten wir zwischen diesen Interaktionen Aktionen ausführen oder sie nachverfolgen. Agenten-Middleware ermöglicht uns dies durch:

*Funktions-Middleware*

Diese Middleware ermöglicht es uns, eine Aktion zwischen dem Agenten und einer Funktion/einem Tool auszuführen, das bzw. die er aufrufen wird. Ein Anwendungsfall wäre beispielsweise, den Funktionsaufruf zu protokollieren.

Im folgenden Code legt `next` fest, ob die nächste Middleware oder die eigentliche Funktion aufgerufen werden soll.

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

Diese Middleware ermöglicht es uns, eine Aktion zwischen dem Agenten und den Anfragen an das LLM auszuführen oder zu protokollieren.

Sie enthält wichtige Informationen wie die `messages`, die an den KI-Dienst gesendet werden.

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

Wie in der Lektion `Agentic Memory` behandelt, ist Speicher ein wichtiges Element, damit der Agent über verschiedene Kontexte hinweg arbeiten kann. MAF bietet verschiedene Speichertypen:

*Speicherung im Arbeitsspeicher*

Dies ist der Speicher, der während der Laufzeit der Anwendung in Sitzungen gespeichert wird.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Persistente Nachrichten*

Dieser Speicher wird verwendet, wenn der Gesprächsverlauf über verschiedene Sitzungen hinweg gespeichert wird. Er wird mit `chat_message_store_factory` definiert:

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

Dieser Speicher wird dem Kontext hinzugefügt, bevor Agenten ausgeführt werden. Diese Speicher können in externen Diensten wie mem0 abgelegt werden:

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

**Beobachtbarkeit von Agenten**

Beobachtbarkeit ist wichtig, um zuverlässige und wartbare agentische Systeme zu entwickeln. MAF lässt sich in OpenTelemetry integrieren und stellt Traces und Messwerte für eine bessere Beobachtbarkeit bereit.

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

MAF bietet Workflows mit vordefinierten Schritten zur Erledigung einer Aufgabe, in denen KI-Agenten als Komponenten eingebunden sind.

Workflows bestehen aus verschiedenen Komponenten, die eine bessere Steuerung des Kontrollflusses ermöglichen. Workflows unterstützen außerdem **Multi-Agenten-Orchestrierung** und **Checkpointing**, um Workflow-Zustände zu speichern.

Die Kernkomponenten eines Workflows sind:

**Executoren**

Executoren empfangen Eingabenachrichten, führen die ihnen zugewiesenen Aufgaben aus und erzeugen anschließend eine Ausgabenachricht. Dadurch wird der Workflow vorangebracht und der Abschluss der übergeordneten Aufgabe nähergebracht. Executoren können KI-Agenten oder benutzerdefinierte Logik sein.

**Kanten**

Kanten legen den Nachrichtenfluss in einem Workflow fest. Es gibt:

*Direkte Kanten* – Einfache Eins-zu-eins-Verbindungen zwischen Executoren:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Bedingte Kanten* – Werden aktiviert, sobald eine bestimmte Bedingung erfüllt ist. Wenn beispielsweise keine Hotelzimmer verfügbar sind, kann ein Executor andere Optionen vorschlagen.

*Switch-Case-Kanten* – Leiten Nachrichten anhand festgelegter Bedingungen an unterschiedliche Executoren weiter. Wenn ein Reisekunde beispielsweise bevorzugten Zugriff hat, werden seine Aufgaben über einen anderen Workflow bearbeitet.

*Fan-out-Kanten* – Senden eine Nachricht an mehrere Ziele.

*Fan-in-Kanten* – Sammeln mehrere Nachrichten von verschiedenen Executoren und senden sie an ein Ziel.

**Ereignisse**

Um die Beobachtbarkeit von Workflows zu verbessern, bietet MAF integrierte Ereignisse für die Ausführung, darunter:

- `WorkflowStartedEvent`  – Die Workflow-Ausführung beginnt
- `WorkflowOutputEvent` – Der Workflow erzeugt eine Ausgabe
- `WorkflowErrorEvent` – Beim Workflow tritt ein Fehler auf
- `ExecutorInvokeEvent`  – Der Executor beginnt mit der Verarbeitung
- `ExecutorCompleteEvent`  –  Der Executor beendet die Verarbeitung
- `RequestInfoEvent` – Eine Anfrage wird ausgegeben

## Erweiterte MAF-Muster

Die obigen Abschnitte behandeln die Schlüsselkonzepte von Microsoft Agent Framework. Wenn Sie komplexere Agenten erstellen, sollten Sie die folgenden erweiterten Muster in Betracht ziehen:

- **Zusammensetzung von Middleware**: Verketten Sie mehrere Middleware-Handler (Protokollierung, Authentifizierung, Ratenbegrenzung) mithilfe von Funktions- und Chat-Middleware, um das Verhalten von Agenten detailliert zu steuern.
- **Workflow-Checkpointing**: Verwenden Sie Workflow-Ereignisse und Serialisierung, um lang laufende Agentenprozesse zu speichern und fortzusetzen.
- **Dynamische Tool-Auswahl**: Kombinieren Sie RAG für Toolbeschreibungen mit der Toolregistrierung von MAF, um pro Abfrage nur relevante Tools bereitzustellen.
- **Übergabe zwischen mehreren Agenten**: Verwenden Sie Workflow-Kanten und bedingtes Routing, um Übergaben zwischen spezialisierten Agenten zu orchestrieren.

## LangChain- / LangGraph-Agenten auf Microsoft Foundry hosten

Microsoft Agent Framework ist **frameworkübergreifend interoperabel** – Sie sind nicht auf Agenten beschränkt, die mit MAF erstellt wurden. Wenn Sie bereits einen Agenten mit **LangChain** oder **LangGraph** erstellt haben, können Sie ihn als **gehosteten Agenten in Microsoft Foundry** ausführen. Foundry verwaltet dann für Sie Laufzeit, Sitzungen, Skalierung, Identität und Protokollendpunkte, während Ihre Agentenlogik in LangGraph verbleibt.

Dazu wird das Paket `langchain_azure_ai.agents.hosting` verwendet, das einen kompilierten LangGraph-Graphen über dieselben Protokolle bereitstellt, die von gehosteten Foundry-Agenten verwendet werden.

**1. Hosting-Extra installieren:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Das Extra `hosting` installiert die Foundry-Protokollbibliotheken: `azure-ai-agentserver-responses` (den OpenAI-kompatiblen `/responses`-Endpunkt) und `azure-ai-agentserver-invocations` (den generischen `/invocations`-Endpunkt).

**2. Hosting-Protokoll auswählen:**

| Protokoll | Hostklasse | Endpunkt | Verwendung |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Sie benötigen OpenAI-kompatiblen Chat, Streaming, Antwortverlauf und Konversations-Threads – die empfohlene Standardeinstellung für dialogorientierte Agenten. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Sie benötigen eine benutzerdefinierte JSON-Struktur, einen Endpunkt im Webhook-Stil oder eine nicht dialogorientierte Verarbeitung. |

Da die **Responses API die primäre API für die Entwicklung von Agenten in Foundry ist**, sollten Sie für die meisten Agenten mit `ResponsesHostServer` beginnen.

**3. Umgebungsvariablen konfigurieren** (`az login` zuerst, damit sich `DefaultAzureCredential` authentifizieren kann):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Wenn der Agent später als gehosteter Agent in Foundry ausgeführt wird, fügt die Plattform `FOUNDRY_PROJECT_ENDPOINT` automatisch ein.

**4. Einen LangGraph-Agenten über das Responses-Protokoll bereitstellen:**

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

Führen Sie ihn lokal mit `python main.py` aus und senden Sie dann eine Responses-Anfrage an `http://localhost:8088/responses`.

**Wichtige Verhaltensweisen:**

- **Konversationen**: Clients setzen eine Konversation fort, indem sie `previous_response_id` oder eine `conversation`-ID übergeben. Wenn Ihr Graph mit einem LangGraph-Checkpointer kompiliert wurde, ordnet Foundry den Konversationszustand dem Checkpoint zu (verwenden Sie in der Produktion einen dauerhaften Checkpointer; `MemorySaver` eignet sich für lokale Tests).
- **Human-in-the-Loop**: Wenn Ihr Graph LangGraph `interrupt()` verwendet, stellt `ResponsesHostServer` die ausstehende Unterbrechung als Responses-Element `function_call` / `mcp_approval_request` bereit, und Clients setzen die Ausführung mit einem passenden `function_call_output` / `mcp_approval_response` fort.
- **In Foundry bereitstellen**: Dieses lokale Beispiel für `ResponsesHostServer` ist für sich genommen keine Vorlage für eine Foundry-Bereitstellung. Befolgen Sie für eine tatsächliche Bereitstellung den aktuellen [Schnellstart für gehostete Agenten](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), wählen Sie den LangChain-/LangGraph-Pfad und verwenden Sie das gepflegte [Beispiel für gehostete Foundry-Agenten](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Für die Bereitstellung ist die Rolle **Foundry Project Manager** sowie die Erfüllung weiterer Projektvoraussetzungen erforderlich. Prüfen Sie die Vorlage, bevor Sie Ressourcen bereitstellen.

Eine lokal ausführbare Version dieses Beispiels befindet sich unter [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Eine vollständige Anleitung zum Hosting von LangGraph, einschließlich des Invocations-Protokolls, benutzerdefinierter Anfrageschemas und der Fehlerbehebung, finden Sie unter [LangGraph-Agents als gehostete Foundry-Agents bereitstellen](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Codebeispiele 

Codebeispiele für Microsoft Agent Framework finden Sie in diesem Repository unter den Dateien `xx-python-agent-framework` und `xx-dotnet-agent-framework`.

## Weitere Fragen zu Microsoft Agent Framework?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agents zu erhalten.
## Vorherige Lektion

[Speicher für KI-Agents](../13-agent-memory/README.md)

## Nächste Lektion

[Computer-Use-Agents (CUA) erstellen](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->