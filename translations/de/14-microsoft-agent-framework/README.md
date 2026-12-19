# Microsoft Agent Framework erkunden

![Agent Framework](../../../translated_images/de/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Einführung

In dieser Lektion behandeln wir:

- Microsoft Agent Framework verstehen: wichtige Funktionen und Vorteile  
- Die grundlegenden Konzepte von Microsoft Agent Framework kennenlernen
- Fortgeschrittene MAF-Muster: Workflows, Middleware und Arbeitsspeicher

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie:

- Produktionsreife KI-Agenten mit Microsoft Agent Framework erstellen
- Die Kernfunktionen von Microsoft Agent Framework für Ihre agentischen Anwendungsfälle nutzen
- Fortgeschrittene Muster wie Workflows, Middleware und Beobachtbarkeit einsetzen

## Codebeispiele 

Codebeispiele für [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) finden Sie in diesem Repository unter den `xx-python-agent-framework` und `xx-dotnet-agent-framework` Dateien.

## Microsoft Agent Framework verstehen

![Framework-Einführung](../../../translated_images/de/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ist Microsofts einheitliches Framework zum Erstellen von KI-Agenten. Es bietet die Flexibilität, die vielfältigen agentischen Anwendungsfälle abzudecken, die sowohl in Produktions- als auch in Forschungsumgebungen vorkommen, darunter:

- **Sequentielle Agentenorchestrierung** in Szenarien, in denen schrittweise Workflows benötigt werden.
- **Parallele Orchestrierung** in Szenarien, in denen Agenten Aufgaben gleichzeitig erledigen müssen.
- **Gruppenchat-Orchestrierung** in Szenarien, in denen Agenten gemeinsam an einer Aufgabe arbeiten können.
- **Orchestrierung mit Übergabe** in Szenarien, in denen Agenten die Aufgabe aneinander übergeben, sobald die Teilaufgaben erledigt sind.
- **Magnetische Orchestrierung** in Szenarien, in denen ein Manager-Agent eine Aufgabenliste erstellt und ändert und die Koordination der Unteragenten zur Erledigung der Aufgabe übernimmt.

Für den Einsatz von KI-Agenten in der Produktion umfasst MAF außerdem Funktionen für:

- **Beobachtbarkeit** durch die Verwendung von OpenTelemetry, mit dem sich jede Aktion des KI-Agenten erfassen lässt, einschließlich Tool-Aufrufen, Orchestrierungsschritten und Schlussfolgerungsabläufen, sowie die Leistungsüberwachung über Microsoft Foundry-Dashboards.
- **Sicherheit** durch das native Hosten von Agenten auf Microsoft Foundry, das Sicherheitskontrollen wie rollenbasierten Zugriff, den Umgang mit privaten Daten und integrierte Inhaltssicherheit umfasst.
- **Ausfallsicherheit** da Agententhreads und Workflows angehalten, fortgesetzt und nach Fehlern wiederhergestellt werden können, was länger laufende Prozesse ermöglicht.
- **Steuerung** da Workflows mit menschlicher Beteiligung unterstützt werden, bei denen Aufgaben als genehmigungspflichtig gekennzeichnet sind.

Microsoft Agent Framework legt außerdem Wert auf Interoperabilität durch:

- **Cloud-Unabhängigkeit** – Agenten können in Containern, lokal und in verschiedenen Clouds ausgeführt werden.
- **Anbieterunabhängigkeit** – Agenten können mit Ihrem bevorzugten SDK erstellt werden, darunter Azure OpenAI und OpenAI
- **Integration offener Standards** – Agenten können Protokolle wie Agent-to-Agent(A2A) und Model Context Protocol (MCP) verwenden, um andere Agenten und Tools zu finden und zu nutzen.
- **Plug-ins und Konnektoren** – Verbindungen zu Daten- und Speicherdiensten wie Microsoft Fabric, SharePoint, Pinecone und Qdrant sind möglich.

Sehen wir uns an, wie diese Funktionen bei einigen der grundlegenden Konzepte von Microsoft Agent Framework zum Einsatz kommen.

Führen Sie Ihren Microsoft-Agent-Framework-Code lokal aus, stellen Sie ihn als gehosteten Agenten in Microsoft Foundry bereit oder verbinden Sie ihn mit einem Foundry-Prompt-Agenten. Bei einem Prompt-Agenten übernimmt Foundry die Orchestrierung des Agenten; bei der Bereitstellung als gehosteter Agent liegt die Orchestrierung in Ihrem Code, während Foundry das Hosting verwaltet. Lesen Sie die Übersicht über [Microsoft-Agententypen in Lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) um Ihre Framework-Auswahl von der Wahl der Laufzeitumgebung und des Hostings zu trennen.

## Grundlegende Konzepte von Microsoft Agent Framework

### Agenten

![Agent Framework](../../../translated_images/de/agent-components.410a06daf87b4fef.webp)

**Agenten erstellen**

Zum Erstellen eines Agenten definieren Sie den Inferenzdienst (LLM-Anbieter), eine
Reihe von Anweisungen, die der KI-Agent befolgen soll, sowie eine zugewiesene `name`.
Installieren Sie die Kursabhängigkeiten und konfigurieren Sie Ihr Microsoft-Foundry-Projekt
mithilfe der [Kurseinrichtungsanleitung](../00-course-setup/README.md) bevor Sie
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

Informationen zu einem eigenständigen Azure-OpenAI-Endpunkt finden Sie im [Azure-OpenAI-Beispiel aus Lektion 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework umfasst außerdem zwei OpenAI-Clients. Sie unterscheiden sich darin, welche
API sie aufrufen:

• **`OpenAIChatClient`**: Verwendet die Responses API, die neuere API, die dieser Kurs für Agenten und Tools nutzt.

• **`OpenAIChatCompletionClient`**: Verwendet die Chat Completions API, die ältere API nach dem Muster „Nachrichten senden, Nachricht zurückerhalten“, die noch von vielen bestehenden Apps genutzt wird.

In diesem Kurs stellen beide Clients eine Verbindung zu einer Model-Bereitstellung in Microsoft Foundry her. Sie übergeben
ihnen `azure_endpoint` und `credential`, und verwenden dabei die Werte für `AZURE_OPENAI_ENDPOINT` und
`AZURE_OPENAI_DEPLOYMENT` aus der [Kurseinrichtungsanleitung](../00-course-setup/README.md):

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

Wenn Sie nicht sicher sind, welche Sie wählen sollen, entscheiden Sie sich für `OpenAIChatClient`. Der Wert `model` ist der
Name Ihrer Foundry-Bereitstellung und richtet sich daher nach dem
[Zeitplan für die Einstellung von Foundry-Modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
und nicht nach dem von OpenAI.

Geben Sie für einen Chat-Completions-Endpunkt, der mit OpenAI kompatibel ist, seine Basis-URL und das Modell an.
Für dieses [MiniMax](https://platform.minimaxi.com/) Beispiel ist außerdem erforderlich: `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Ein Beispiel für Remote-Agenten mit dem A2A-Protokoll finden Sie im [A2A-Beispiel aus Lektion 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agenten ausführen**

Verwenden Sie `agent.run()` für eine vollständige Antwort. Um Aktualisierungen direkt nach ihrem Eintreffen zu erhalten,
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

Für jeden Agentenlauf lassen sich außerdem Optionen festlegen, um Parameter anzupassen, etwa `max_tokens` das der Agent verwendet, `tools` das der Agent aufrufen darf, und sogar `model` selbst, das für den Agenten verwendet wird.

Das ist hilfreich, wenn zum Erledigen einer Benutzeraufgabe bestimmte Modelle oder Tools erforderlich sind.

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

Verwenden Sie `agent.create_session()` und übergeben Sie dieselbe Sitzung an jeden Lauf, um den
Gesprächsverlauf über mehrere Gesprächsrunden hinweg beizubehalten. Bei einem Lauf ohne Sitzung wird kein Kontext
mit einem späteren Lauf geteilt.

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

Agenten interagieren mit Tools und LLMs, um Benutzeraufgaben zu erledigen. In bestimmten Szenarien möchten wir diese Interaktionen zwischendurch ausführen oder nachverfolgen. Mit Agenten-Middleware ist das möglich durch:

*Funktions-Middleware*

Mit dieser Middleware können wir eine Aktion zwischen dem Agenten und einem Funktions-/Tool ausführen, das der Agent aufrufen wird. Ein Anwendungsfall wäre etwa, den Funktionsaufruf zu protokollieren.

Im folgenden Code `next` wird festgelegt, ob die nächste Middleware oder die eigentliche Funktion aufgerufen werden soll.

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

Mit dieser Middleware können wir Aktionen zwischen dem Agenten und den Anfragen an das LLM ausführen oder protokollieren.

Sie enthält wichtige Informationen, etwa die `messages` Daten, die an den KI-Dienst gesendet werden.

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

In der Lektion [Agentenspeicher](../13-agent-memory/README.md)haben Sie erfahren, warum der Speicher wichtig ist:
Er ermöglicht einem Agenten, sich daran zu erinnern, was Sie ihm gesagt haben, sodass Sie sich nicht wiederholen müssen.
Microsoft Agent Framework stellt drei Bausteine für den Speicher bereit, von denen jeder
auf dem vorherigen aufbaut. Sie brauchen nicht alle drei auf einmal. Beginnen Sie mit Sitzungen und
ergänzen Sie die anderen, wenn Ihr Agent sie benötigt.

*Kurzzeitspeicher mit Sitzungen*

Eine **Sitzung** enthält den Verlauf eines Gesprächs. Sie können sie sich als Notizblock vorstellen, den der Agent
während Ihrer Unterhaltung führt. Sitzungen haben Sie oben im Abschnitt „Agentensitzungen“ kennengelernt:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Es ist keine zusätzliche Einrichtung erforderlich. Agent Framework speichert die Nachrichten für Sie in der Sitzung,
mithilfe eines integrierten **Verlaufsanbieters** (einer Komponente, die Nachrichten lädt und speichert,)
namens `InMemoryHistoryProvider`. Dieser Notizblock ist nur so lange verfügbar, wie Ihr Programm läuft.

*Ein Gespräch für später speichern*

Um ein Gespräch nach einem Neustart Ihrer App fortzusetzen, speichern Sie die Sitzung und laden Sie sie erneut.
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

Der Agent kann mit „Lissabon“ antworten, weil die wiederhergestellte Sitzung noch die vorherigen
Nachrichten enthält. Eine echte App würde normalerweise eine gespeicherte Sitzung pro Benutzer in einer Datenbank statt
in einer lokalen Datei aufbewahren.

*Langzeitspeicher mit Kontextanbietern*

Manchmal sollte sich ein Agent eine Tatsache über *verschiedene* Gespräche hinweg merken, etwa den
Lieblingsplatz eines Reisenden. Das übernimmt ein **Kontextanbieter** . Es handelt sich um eine kleine Klasse mit
zwei Hooks, die Agent Framework bei jedem Lauf aufruft:

• **`before_run`**: Wird ausgeführt, bevor das Modell aufgerufen wird. Verwenden Sie ihn, um hinzuzufügen, woran sich der Agent erinnern soll, etwa „Dieser Reisende bevorzugt einen Fensterplatz“.

• **`after_run`**: Wird ausgeführt, nachdem das Modell geantwortet hat. Verwenden Sie ihn, um neue Fakten zu erkennen, die es wert sind, gespeichert zu werden.

Hier ist ein kleiner Anbieter, der sich eine bestimmte Art von Vorliebe merkt:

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

Um ihn zu verwenden, übergeben Sie den Anbieter an `as_agent()` mit derselben `client` Instanz, die Sie zu Beginn dieser Lektion
erstellt haben:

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
Agent schlägt trotzdem einen Fensterplatz vor, weil `before_run` die gespeicherte Vorliebe zu seinen Anweisungen hinzugefügt hat
. Sitzungen funktionieren weiterhin wie zuvor: Agent Framework fügt seinen integrierten Verlaufsanbieter
automatisch hinzu, sofern Sie keinen eigenen bereitstellen.

In diesem Beispiel werden die Vorlieben für alle Benutzer im Arbeitsspeicher gespeichert, was zum Lernen ausreicht.
In einer echten App würden Sie sie benutzerspezifisch in einer Datenbank speichern. Vorgefertigte Speicherdienste lassen sich
auf dieselbe Weise integrieren. Zum Beispiel bietet das optionale Paket `agent-framework-mem0` Paket (eine Vorabversion,
zum Zeitpunkt der Erstellung dieses Textes,) die `Mem0ContextProvider`bereitstellt und Erinnerungen in
[Mem0](../13-agent-memory/README.md#mem0).

**speichert.**

Beobachtbarkeit ist wichtig, um zuverlässige und wartbare agentische Systeme zu entwickeln. MAF ist in OpenTelemetry integriert und stellt Traces und Messwerte bereit, um die Beobachtbarkeit zu verbessern.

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

MAF bietet Workflows mit vordefinierten Schritten zur Erledigung einer Aufgabe, in die KI-Agenten als Komponenten eingebunden werden können.

Workflows bestehen aus verschiedenen Komponenten, die eine bessere Ablaufsteuerung ermöglichen. Workflows unterstützen außerdem **die Orchestrierung mehrerer Agenten** und **Prüfpunkte,** mit denen Workflowzustände gespeichert werden können.

Zu den Kernkomponenten eines Workflows gehören:

**Executors**

Executors empfangen Eingabenachrichten, führen die ihnen zugewiesenen Aufgaben aus und erzeugen anschließend eine Ausgabenachricht. Dadurch wird der Workflow fortgesetzt und der übergeordneten Aufgabe nähergebracht. Executors können KI-Agenten oder benutzerdefinierte Logik sein.

**Kanten**

Kanten definieren den Nachrichtenfluss in einem Workflow. Folgende Arten sind möglich:

*Direkte Kanten* – Einfache Eins-zu-eins-Verbindungen zwischen Executors:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Bedingte Kanten* – Werden aktiviert, sobald eine bestimmte Bedingung erfüllt ist. Sind beispielsweise keine Hotelzimmer verfügbar, kann ein Executor andere Optionen vorschlagen.

*Switch-Case-Kanten* – Leiten Nachrichten anhand festgelegter Bedingungen an verschiedene Executors weiter. Wenn ein Reisekunde beispielsweise bevorzugten Zugang hat, können seine Aufgaben über einen anderen Workflow bearbeitet werden.

*Fan-out-Kanten* – Senden eine Nachricht an mehrere Ziele.

*Fan-in-Kanten* – Sammeln mehrere Nachrichten von verschiedenen Executors und senden sie an ein Ziel.

**Ereignisse**

Um die Beobachtbarkeit von Workflows zu verbessern, bietet MAF integrierte Ereignisse für die Ausführung, darunter:

- `WorkflowStartedEvent`  – Die Workflowausführung beginnt
- `WorkflowOutputEvent` – Der Workflow erzeugt eine Ausgabe
- `WorkflowErrorEvent` – Beim Workflow tritt ein Fehler auf
- `ExecutorInvokeEvent`  – Ein Executor beginnt mit der Verarbeitung
- `ExecutorCompleteEvent`  – Ein Executor schließt die Verarbeitung ab
- `RequestInfoEvent` – Eine Anforderung wird ausgegeben

## Fortgeschrittene MAF-Muster

In den obigen Abschnitten wurden die grundlegenden Konzepte von Microsoft Agent Framework behandelt. Beim Erstellen komplexerer Agenten sollten Sie auch die folgenden fortgeschrittenen Muster in Betracht ziehen:

- **Zusammenstellung von Middleware**: Mehrere Middleware-Handler verketten (Protokollierung, Authentifizierung, Ratenbegrenzung) mithilfe von Funktions- und Chat-Middleware, um das Verhalten des Agenten genau zu steuern.
- **Workflow-Prüfpunkte**: Workflowereignisse und Serialisierung verwenden, um lang laufende Agentenprozesse zu speichern und fortzusetzen.
- **Dynamische Toolauswahl**: RAG für Toolbeschreibungen mit der Toolregistrierung von MAF kombinieren, um pro Abfrage nur relevante Tools bereitzustellen.
- **Übergabe zwischen mehreren Agenten**: Workflowkanten und bedingtes Routing verwenden, um Übergaben zwischen spezialisierten Agenten zu orchestrieren.

## LangChain-Agenten hosten / LangGraph-Agenten auf Microsoft Foundry

Das Microsoft Agent Framework ist **frameworkübergreifend** — Sie sind nicht auf Agents beschränkt, die mit MAF geschrieben wurden. Wenn Sie bereits einen Agenten erstellt haben mit **LangChain** oder **LangGraph**, können Sie ihn als **von Microsoft Foundry gehosteten Agenten** ausführen, sodass Foundry die Laufzeit, Sitzungen, Skalierung, Identität und Protokollendpunkte für Sie verwaltet, während Ihre Agentenlogik in LangGraph bleibt.

Dies geschieht mit dem `langchain_azure_ai.agents.hosting` Paket, das einen kompilierten LangGraph-Graphen über dieselben Protokolle bereitstellt, die von gehosteten Foundry-Agenten verwendet werden.

**1. Hosting-Extra installieren:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Das `hosting` Extra installiert die Foundry-Protokollbibliotheken: `azure-ai-agentserver-responses` (den OpenAI-kompatiblen `/responses` Endpunkt) und `azure-ai-agentserver-invocations` (den generischen `/invocations` Endpunkt).

**2. Hosting-Protokoll auswählen:**

| Protokoll | Host-Klasse | Endpunkt | Verwendung |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Sie möchten OpenAI-kompatiblen Chat, Streaming, Antwortverlauf und Konversations-Threading – die empfohlene Standardeinstellung für dialogorientierte Agents. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Sie benötigen ein benutzerdefiniertes JSON-Format, einen Webhook-ähnlichen Endpunkt oder eine nicht dialogorientierte Verarbeitung. |

Da die **Responses API die primäre API für die agentenbasierte Entwicklung in Foundry ist**, beginnen Sie für die meisten Agents mit `ResponsesHostServer` .

**3. Umgebungsvariablen konfigurieren** (`az login` zuerst, damit `DefaultAzureCredential` sich authentifizieren kann):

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

Führen Sie ihn lokal aus mit `python main.py`, und senden Sie dann eine Responses-Anfrage an `http://localhost:8088/responses`.

**Wichtige Verhaltensweisen:**

- **Konversationen**: Clients setzen eine Konversation fort, indem sie `previous_response_id` oder eine `conversation` ID übergeben. Wenn Ihr Graph mit einem LangGraph-Checkpointer kompiliert wurde, ordnet Foundry den Konversationszustand dem Checkpoint zu (Verwenden Sie in der Produktion einen dauerhaften Checkpointer; `MemorySaver` ist für lokale Tests geeignet).
- **Human-in-the-Loop**: Wenn Ihr Graph LangGraph verwendet `interrupt()`, `ResponsesHostServer` wird die ausstehende Unterbrechung als Responses `function_call` / `mcp_approval_request` Element bereitgestellt, und Clients setzen die Ausführung mit einem passenden `function_call_output` / `mcp_approval_response`.
- **In Foundry bereitstellen**: Dieses lokale `ResponsesHostServer` Beispiel ist für sich genommen keine Vorlage für eine Foundry-Bereitstellung. Folgen Sie für eine tatsächliche Bereitstellung dem aktuellen [Schnellstart für gehostete Agents](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)wählen Sie den LangGraph-Pfad und verwenden Sie das gepflegte/und verwenden Sie das gepflegte [Beispiel für gehostete Foundry-Agents](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Für die Bereitstellung ist die Rolle **Foundry Project Manager** sowie weitere Projektvoraussetzungen erforderlich; prüfen Sie die Vorlage, bevor Sie Ressourcen bereitstellen.

Eine lokal ausführbare Version dieses Beispiels finden Sie unter [Codebeispiele/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Eine vollständige Anleitung zum Hosting von LangGraph, einschließlich des Invocations-Protokolls, benutzerdefinierter Anfrageschemas und der Fehlerbehebung, finden Sie unter [LangGraph-Agents als gehostete Foundry-Agents hosten](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Codebeispiele 

Codebeispiele für das Microsoft Agent Framework finden Sie in diesem Repository unter `xx-python-agent-framework` und `xx-dotnet-agent-framework` Dateien.

## Noch Fragen zum Microsoft Agent Framework?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agents zu erhalten.
## Vorherige Lektion

[Speicher für KI-Agents](../13-agent-memory/README.md)

## Nächste Lektion

[Computer-Use-Agents erstellen (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->