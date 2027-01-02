# Erstellen von Multi-Agent-Anwendungen mit Microsoft Agent Framework Workflow

Dieses Tutorial führt Sie durch das Verständnis und die Entwicklung von Multi-Agent-Anwendungen mit Microsoft Agent Framework. Wir erkunden die Kernkonzepte von Multi-Agent-Systemen, befassen uns eingehend mit der Architektur der Workflow-Komponente des Frameworks und gehen praktische Beispiele für verschiedene Workflow-Muster in Python und .NET durch.

### Voraussetzungen für Microsoft Foundry für den bedingten Workflow

Für den bedingten Workflow aus Lektion 8 ist ein Foundry-Projekt mit einer Bereitstellung erforderlich, die die Responses API, strukturierte Ausgabe und die integrierten Tools des Beispiels unterstützt. Außerdem ist eine kostenpflichtige **Grounding with Bing Search** Ressource erforderlich, die mit dem Projekt verbunden ist. Die angemeldete Identität benötigt die Rolle **Foundry User** für das Projekt sowie die Berechtigung, die Bing-Verbindung zu verwenden. Bitten Sie einen Projektadministrator mit der Rolle **Foundry Project Manager** die Verbindung zu erstellen oder zu ändern. Folgen Sie den Anweisungen unter [Kurseinrichtung](../../../00-course-setup/README.md) zur Azure-Anmeldung und zum Einrichten der Verbindung.

## 1\. Multi-Agent-Systeme verstehen

Ein KI-Agent ist ein System, das über die Fähigkeiten eines herkömmlichen Large Language Model hinausgeht (LLM). Er kann seine Umgebung wahrnehmen, Entscheidungen treffen und Maßnahmen ergreifen, um bestimmte Ziele zu erreichen. Ein Multi-Agent-System umfasst mehrere solcher Agenten, die zusammenarbeiten, um ein Problem zu lösen, das für einen einzelnen Agenten allein schwierig oder unmöglich wäre.

### Häufige Anwendungsszenarien

  * **Komplexe Problemlösung**: Aufteilen einer großen Aufgabe ((z. B. die Planung einer unternehmensweiten Veranstaltung)) in kleinere Teilaufgaben, die von spezialisierten Agenten bearbeitet werden ((z. B. einem Budget-Agenten, einem Logistik-Agenten und einem Marketing-Agenten)).
  * **Virtuelle Assistenten**: Ein primärer Assistent-Agent delegiert Aufgaben wie Terminplanung, Recherche und Buchungen an andere spezialisierte Agenten.
  * **Automatisierte Inhaltserstellung**: Ein Workflow, in dem ein Agent Inhalte entwirft, ein anderer sie auf Richtigkeit und Tonalität prüft und ein dritter sie veröffentlicht.

### Multi-Agent-Muster

Multi-Agent-Systeme lassen sich in mehreren Mustern organisieren, die festlegen, wie sie miteinander interagieren:

  * **Sequenziell**: Die Agenten arbeiten in einer festgelegten Reihenfolge, wie am Fließband. Die Ausgabe eines Agenten wird zur Eingabe des nächsten.
  * **Nebenläufig**: Die Agenten bearbeiten verschiedene Teile einer Aufgabe parallel, und ihre Ergebnisse werden am Ende zusammengeführt.
  * **Bedingt**: Der Workflow folgt je nach Ausgabe eines Agenten unterschiedlichen Pfaden, ähnlich einer Wenn-dann-sonst-Anweisung.

## 2\. Die Workflow-Architektur von Microsoft Agent Framework

Das Workflow-System von Agent Framework ist eine fortschrittliche Orchestrierungs-Engine, die komplexe Interaktionen zwischen mehreren Agenten verwaltet. Es basiert auf einer graphbasierten Architektur, die ein [Ausführungsmodell im Pregel-Stil](https://kowshik.github.io/JPregel/pregel_paper.pdf)verwendet, bei dem die Verarbeitung in synchronisierten Schritten, sogenannten „Supersteps“, erfolgt.

### Kernkomponenten

Die Architektur besteht aus drei Hauptbestandteilen:

1.  **Executors**: Dies sind die grundlegenden Verarbeitungseinheiten. In unseren Beispielen ist ein `Agent` ein Typ von Executor. Jeder Executor kann mehrere Nachrichtenhandler enthalten, die je nach Typ der empfangenen Nachricht automatisch aufgerufen werden.
2.  **Kanten**: Sie legen den Pfad fest, den Nachrichten zwischen den Executoren nehmen. Kanten können Bedingungen enthalten, die eine dynamische Weiterleitung von Informationen durch den Workflow-Graphen ermöglichen.
3.  **Workflow**: Diese Komponente orchestriert den gesamten Prozess und verwaltet die Executors, Kanten und den gesamten Ausführungsablauf. Sie stellt sicher, dass Nachrichten in der richtigen Reihenfolge verarbeitet werden, und streamt Ereignisse zur Beobachtbarkeit.

*Ein Diagramm mit den Kernkomponenten des Workflow-Systems.*

Diese Struktur ermöglicht die Entwicklung robuster und skalierbarer Anwendungen mithilfe grundlegender Muster wie sequenziellen Ketten, Fan-out/Fan-in für die parallele Verarbeitung und Switch-Case-Logik für bedingte Abläufe.

## 3\. Praktische Beispiele und Codeanalyse

Sehen wir uns nun an, wie sich mit dem Framework verschiedene Workflow-Muster implementieren lassen. Für jedes Beispiel betrachten wir den Code in Python und .NET.

### Fall 1: Einfacher sequenzieller Workflow

Dies ist das einfachste Muster, bei dem die Ausgabe eines Agenten direkt an einen anderen weitergegeben wird. In unserem Szenario gibt ein Hotel- `FrontDesk` Agent eine Reiseempfehlung ab, die anschließend von einem `Concierge` Agenten überprüft wird.

*Diagramm des einfachen FrontDesk-\> Concierge-Workflows.*

#### Hintergrund des Szenarios

Ein Reisender bittet um eine Empfehlung für Paris.

1.  Der `FrontDesk` Agent schlägt der Einfachheit halber einen Besuch des Louvre vor.
2.  Der `Concierge` Agent, dem authentische Erlebnisse wichtiger sind, erhält diesen Vorschlag. Er prüft die Empfehlung und gibt Feedback, indem er eine lokalere, weniger touristische Alternative vorschlägt.

#### Analyse der Python-Implementierung

Im Python-Beispiel definieren und erstellen wir zuerst die beiden Agenten, jeweils mit spezifischen Anweisungen.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

Anschließend wird der `WorkflowBuilder` verwendet, um den Graphen zu erstellen. Der `front_desk_agent` startet den Workflow und leitet seine Antwort an den `reviewer_agent`weiter. Die Antwort des Prüfers ist die Workflow-Ausgabe.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Schließlich wird der Workflow mit der anfänglichen Benutzeraufforderung ausgeführt.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Analyse der Implementierung

Die .NET-Implementierung folgt einer sehr ähnlichen Logik. Zunächst werden Konstanten für die Namen und Anweisungen der Agenten definiert.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Die .NET-Agenten verwenden denselben modellgestützten Responses-Client aus dem Microsoft Foundry-Projekt. `WorkflowBuilder` leitet die Empfehlung des Front-Desk-Agenten an den Prüfer weiter.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

Anschließend wird der Workflow mit der Nachricht des Benutzers ausgeführt und die Ergebnisse werden zurückgestreamt.

### Fall 2: Mehrstufiger sequenzieller Workflow

Dieses Muster erweitert die einfache Abfolge um weitere Agenten. Es eignet sich ideal für Prozesse, die mehrere Phasen der Verfeinerung oder Umwandlung erfordern.

#### Hintergrund des Szenarios

Ein Benutzer bittet anhand einer Beschreibung oder eines Bildes eines Wohnzimmers um einen Kostenvoranschlag für Möbel.

1.  **Vertriebs-Agent**: Identifiziert die Möbelstücke und erstellt eine Liste.
2.  **Preis-Agent**: Nimmt die Artikelliste und erstellt eine detaillierte Preisaufstellung mit Optionen im günstigen, mittleren und gehobenen Preissegment.
3.  **Angebots-Agent**: Erhält die Liste mit Preisen und formatiert sie als formelles Angebotsdokument in Markdown.

*Diagramm des Vertriebs-\> Preis-\> Angebots-Workflows.*

#### Analyse der Python-Implementierung

Es werden drei Agenten mit jeweils einer spezialisierten Rolle definiert. Der Workflow wird mithilfe von `add_edge` erstellt, um eine Kette aufzubauen: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

Die Eingabe ist eine Textbeschreibung des Raums. Jeder Agent gibt seine Antwort an den nächsten Agenten weiter. Die Antwort des Angebots-Agenten ist die Workflow-Ausgabe.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) Analyse der Implementierung

Das .NET-Beispiel entspricht der Python-Version. Es werden drei Agenten (`salesAgent`, `priceAgent`, `quoteAgent`) erstellt. Der `WorkflowBuilder` verknüpft sie der Reihe nach.

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

Die Nachricht des Benutzers wird sowohl mit den Bilddaten (als Bytefolge) als auch mit der Texteingabe erstellt. Die `InProcessExecution.RunStreamingAsync` Methode startet den Workflow, und die endgültige Ausgabe wird aus dem Stream erfasst.

### Fall 3: Nebenläufiger Workflow

Dieses Muster wird verwendet, wenn Aufgaben gleichzeitig ausgeführt werden können, um Zeit zu sparen. Es umfasst ein „Fan-out“ zu mehreren Agenten und ein „Fan-in“ zum Zusammenführen der Ergebnisse.

#### Hintergrund des Szenarios

Ein Benutzer bittet darum, eine Reise nach Seattle zu planen.

1.  **Dispatcher (Fan-out)**: Die Anfrage des Benutzers wird gleichzeitig an zwei Agenten gesendet.
2.  **Recherche-Agent**: Recherchiert Sehenswürdigkeiten, Wetter und wichtige Aspekte für eine Reise nach Seattle im Dezember.
3.  **Planungs-Agent**: Erstellt unabhängig davon einen detaillierten Reiseplan für jeden Tag.
4.  **Aggregator (Fan-in)**: Die Ausgaben des Recherche- und des Planungs-Agenten werden gesammelt und gemeinsam als Endergebnis präsentiert.

*Diagramm des nebenläufigen Recherche- und Planungs-Workflows.*

#### Analyse der Python-Implementierung

Das Notebook verwendet einen `InputDispatcher` Executor, um dieselbe Anfrage an beide Agenten zu senden. `WorkflowBuilder` Anschließend verteilt es die Nachricht per Fan-out und legt beide Agenten als Ausgabe-Executors fest:

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

Beide Agenten erhalten unabhängig voneinander die ursprüngliche Anfrage. Der Planungs-Agent erstellt daraus einen Reiseplan; in diesem Graphen kann er die Antwort des Recherche-Agenten nicht verwenden. Streamen Sie die Ausgabeereignisse des Workflows, um jede Antwort mit ihrem `event.executor_id`zu kennzeichnen; die Reihenfolge des Abschlusses kann variieren, weisen Sie den Antworten also nicht aufgrund ihrer Position eine Bedeutung zu.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Wenn der Planungs-Agent die Ergebnisse des Recherche-Agenten verwenden muss, verwenden Sie statt Fan-out eine sequenzielle Kante:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Der sequenzielle Graph leitet die Ausgabe des Recherche-Agenten an den Planungs-Agenten weiter, bevor dieser ausgeführt wird. Das Muster finden Sie im [Beispiel für einen sequenziellen Workflow](#case-2-multi-step-sequential-workflow) .

#### .NET (C\#) Analyse der Implementierung

In .NET erfordert dieses Muster eine explizitere Definition. Es werden benutzerdefinierte Executors (`ConcurrentStartExecutor` und `ConcurrentAggregationExecutor`) erstellt, um die Fan-out- und Fan-in-Logik zu verarbeiten.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

Anschließend verwendet der `WorkflowBuilder` sowie `AddFanOutEdge` und `AddFanInBarrierEdge` zum Erstellen des Graphen mit diesen benutzerdefinierten Executors und den Agenten.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Fall 4: Bedingter Workflow

Bedingte Workflows führen Verzweigungslogik ein, sodass das System anhand von Zwischenergebnissen unterschiedliche Pfade einschlagen kann.

#### Hintergrund des Szenarios

Dieser Workflow automatisiert die Erstellung und Veröffentlichung eines technischen Tutorials.

1.  **Evangelist-Agent**: Verfasst anhand einer vorgegebenen Gliederung und URLs einen Entwurf des Tutorials.
2.  **Inhaltsprüfer-Agent**: Prüft den Entwurf und kontrolliert, ob er mehr als 200 Wörter umfasst.
3.  **Bedingte Verzweigung**:
      * **Bei Freigabe (`Yes`)**: Der Workflow fährt mit dem `Publisher-Agent`.
      * **Bei Ablehnung (`No`)**: Der Workflow wird angehalten und gibt den Ablehnungsgrund aus.
4.  **Veröffentlichungs-Agent**: Wenn der Entwurf freigegeben wird, speichert dieser Agent den Inhalt in einer Markdown-Datei.

#### Analyse der Python-Implementierung

In diesem Beispiel wird eine benutzerdefinierte Funktion `select_targets`verwendet, um die bedingte Logik zu implementieren. Diese Funktion wird an `add_multi_selection_edge_group` übergeben und lenkt den Workflow anhand des `review_result` Felds aus der Ausgabe des Prüfers.

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

Benutzerdefinierte Executors wie `to_reviewer_result` werden verwendet, um die JSON-Ausgabe der Agenten zu analysieren und in stark typisierte Objekte umzuwandeln, die von der Auswahlfunktion geprüft werden können.

#### .NET (C\#) Analyse der Implementierung

In .NET verwendet der Verfasser eine Grounding with Bing Search-Verbindung des Projekts. Die strukturierte Antwort des Prüfers wird zu einem `ReviewResult`; typisierte Kantenbedingungen wählen den Code-Interpreter-Veröffentlichungsagenten oder den Hinweis zur Überarbeitung aus.

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

Nur `Yes` erreicht `publishExecutor`; `No` sendet den Grund und den Entwurf zur Überarbeitung zurück. Der Prüf-Executor lehnt jeden anderen Wert ab.

## Fazit

Microsoft Agent Framework Workflow bietet eine robuste und flexible Grundlage für die Orchestrierung komplexer Multi-Agent-Systeme. Mit seiner graphbasierten Architektur und den Kernkomponenten können Entwickler anspruchsvolle Workflows sowohl in Python als auch in .NET entwerfen und implementieren. Ob Ihre Anwendung eine einfache sequenzielle Verarbeitung, parallele Ausführung oder dynamische bedingte Logik erfordert – das Framework bietet die Werkzeuge, um leistungsstarke, skalierbare und typsichere KI-Lösungen zu entwickeln.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->