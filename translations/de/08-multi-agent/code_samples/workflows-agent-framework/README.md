# Erstellen von Multi-Agent-Anwendungen mit dem Workflow des Microsoft Agent Framework

Dieses Tutorial führt Sie durch das Verständnis und die Entwicklung von Multi-Agent-Anwendungen mit dem Microsoft Agent Framework. Wir erkunden die Kernkonzepte von Multi-Agent-Systemen, befassen uns mit der Architektur der Workflow-Komponente des Frameworks und gehen praktische Beispiele für verschiedene Workflow-Muster sowohl in Python als auch in .NET durch.

### Voraussetzungen für Microsoft Foundry für den bedingten Workflow

Für den bedingten Workflow in Lektion 8 ist ein Foundry-Projekt mit einer Bereitstellung erforderlich, die die Responses API, strukturierte Ausgabe und die integrierten Tools des Beispiels unterstützt. Außerdem wird eine kostenpflichtige Ressource **Grounding with Bing Search** benötigt, die mit dem Projekt verbunden ist. Die angemeldete Identität benötigt im Projekt die Rolle **Foundry User** sowie die Berechtigung, die Bing-Verbindung zu verwenden. Bitten Sie einen Projektadministrator mit der Rolle **Foundry Project Manager**, die Verbindung zu erstellen oder zu ändern. Folgen Sie [Kurseinrichtung](../../../00-course-setup/README.md) für die Azure-Anmeldung und die Einrichtung der Verbindung.

## 1\. Multi-Agent-Systeme verstehen

Ein KI-Agent ist ein System, das über die Fähigkeiten eines standardmäßigen Large Language Models (LLM) hinausgeht. Er kann seine Umgebung wahrnehmen, Entscheidungen treffen und Maßnahmen ergreifen, um bestimmte Ziele zu erreichen. Ein Multi-Agent-System umfasst mehrere solcher Agenten, die zusammenarbeiten, um ein Problem zu lösen, das ein einzelner Agent allein nur schwer oder gar nicht bewältigen könnte.

### Häufige Anwendungsszenarien

  * **Komplexe Problemlösung**: Aufteilung einer großen Aufgabe (z. B. die Planung einer unternehmensweiten Veranstaltung) in kleinere Teilaufgaben, die von spezialisierten Agenten übernommen werden (z. B. einem Budget-Agenten, einem Logistik-Agenten und einem Marketing-Agenten).
  * **Virtuelle Assistenten**: Ein primärer Assistent delegiert Aufgaben wie Terminplanung, Recherche und Buchungen an andere spezialisierte Agenten.
  * **Automatisierte Inhaltserstellung**: Ein Workflow, in dem ein Agent Inhalte entwirft, ein weiterer sie auf Genauigkeit und Tonfall prüft und ein dritter sie veröffentlicht.

### Multi-Agent-Muster

Multi-Agent-Systeme können in mehreren Mustern organisiert werden, die festlegen, wie sie miteinander interagieren:

  * **Sequenziell**: Agenten arbeiten in einer festgelegten Reihenfolge, wie an einem Fließband. Die Ausgabe eines Agenten wird zur Eingabe des nächsten.
  * **Nebenläufig**: Agenten bearbeiten verschiedene Teile einer Aufgabe parallel, und ihre Ergebnisse werden am Ende zusammengeführt.
  * **Bedingt**: Der Workflow folgt je nach Ausgabe eines Agenten unterschiedlichen Pfaden, ähnlich einer Wenn-Dann-Sonst-Anweisung.

## 2\. Die Workflow-Architektur des Microsoft Agent Framework

Das Workflow-System des Agent Framework ist eine fortschrittliche Orchestrierungs-Engine, die für die Verwaltung komplexer Interaktionen zwischen mehreren Agenten entwickelt wurde. Es basiert auf einer graphbasierten Architektur mit einem [Ausführungsmodell im Pregel-Stil](https://kowshik.github.io/JPregel/pregel_paper.pdf), bei dem die Verarbeitung in synchronisierten Schritten, sogenannten „Supersteps“, erfolgt.

### Kernkomponenten

Die Architektur besteht aus drei Hauptteilen:

1.  **Executors**: Dies sind die grundlegenden Verarbeitungseinheiten. In unseren Beispielen ist ein `Agent` ein Typ von Executor. Jeder Executor kann mehrere Nachrichtenhandler haben, die automatisch auf Grundlage des Typs der empfangenen Nachricht aufgerufen werden.
2.  **Kanten**: Sie definieren den Pfad, den Nachrichten zwischen Executors nehmen. Kanten können Bedingungen haben, die ein dynamisches Routing von Informationen durch den Workflow-Graphen ermöglichen.
3.  **Workflow**: Diese Komponente orchestriert den gesamten Prozess und verwaltet die Executors, Kanten und den gesamten Ausführungsablauf. Sie stellt sicher, dass Nachrichten in der richtigen Reihenfolge verarbeitet werden, und streamt Ereignisse zur Beobachtbarkeit.

*Ein Diagramm, das die Kernkomponenten des Workflow-Systems veranschaulicht.*

Diese Struktur ermöglicht die Entwicklung robuster und skalierbarer Anwendungen mithilfe grundlegender Muster wie sequenzieller Ketten, Fan-out/Fan-in für parallele Verarbeitung und Switch-Case-Logik für bedingte Abläufe.

## 3\. Praktische Beispiele und Codeanalyse

Sehen wir uns nun an, wie sich mit dem Framework verschiedene Workflow-Muster implementieren lassen. Für jedes Beispiel betrachten wir sowohl Python- als auch .NET-Code.

### Fall 1: Einfacher sequenzieller Workflow

Dies ist das einfachste Muster: Die Ausgabe eines Agenten wird direkt an einen anderen weitergegeben. In unserem Szenario gibt ein Hotel-`FrontDesk` eine Reiseempfehlung ab, die anschließend von einem `Concierge` geprüft wird.

*Diagramm des einfachen FrontDesk -\> Concierge-Workflows.*

#### Hintergrund des Szenarios

Ein Reisender bittet um eine Empfehlung für Paris.

1.  Der `FrontDesk`-Agent, der auf kurze Antworten ausgelegt ist, schlägt einen Besuch des Louvre vor.
2.  Der `Concierge`-Agent, dem authentische Erlebnisse wichtiger sind, erhält diesen Vorschlag. Er prüft die Empfehlung und gibt Feedback, indem er eine lokalere, weniger touristische Alternative vorschlägt.

#### Analyse der Python-Implementierung

Im Python-Beispiel definieren und erstellen wir zunächst die beiden Agenten, jeweils mit spezifischen Anweisungen.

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

Anschließend wird `WorkflowBuilder` verwendet, um den Graphen zu erstellen. `front_desk_agent` wird als Startpunkt festgelegt, und eine Kante verbindet dessen Ausgabe mit `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Schließlich wird der Workflow mit der anfänglichen Benutzeranfrage ausgeführt.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Analyse der .NET-Implementierung (C\#)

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

Die .NET-Agenten verwenden gemeinsam einen modellgestützten Responses-Client aus dem Microsoft Foundry-Projekt. `WorkflowBuilder` leitet die Empfehlung des Front Desk an den Prüfer weiter.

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

Dieses Muster erweitert die einfache Sequenz um weitere Agenten. Es eignet sich ideal für Prozesse, die mehrere Phasen der Verfeinerung oder Umwandlung erfordern.

#### Hintergrund des Szenarios

Ein Benutzer stellt ein Bild eines Wohnzimmers bereit und bittet um ein Angebot für Möbel.

1.  **Sales-Agent**: Identifiziert die Möbelstücke im Bild und erstellt eine Liste.
2.  **Price-Agent**: Nimmt die Artikelliste entgegen und erstellt eine detaillierte Preisaufschlüsselung mit Optionen im günstigen, mittleren und gehobenen Preissegment.
3.  **Quote-Agent**: Erhält die Liste mit Preisen und formatiert sie als formelles Angebotsdokument in Markdown.

*Diagramm des Sales -\> Price -\> Quote-Workflows.*

#### Analyse der Python-Implementierung

Es werden drei Agenten mit jeweils einer spezialisierten Rolle definiert. Der Workflow wird mit `add_edge` erstellt, um eine Kette zu bilden: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Die Eingabe ist ein `ChatMessage`, das sowohl Text als auch den Bild-URI enthält. Das Framework gibt die Ausgabe jedes Agenten der Reihe nach an den nächsten weiter, bis das endgültige Angebot erstellt ist.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### Analyse der .NET-Implementierung (C\#)

Das .NET-Beispiel entspricht der Python-Version. Es werden drei Agenten (`salesAgent`, `priceAgent`, `quoteAgent`) erstellt. `WorkflowBuilder` verknüpft sie der Reihe nach.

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

Die Nachricht des Benutzers wird sowohl mit den Bilddaten (als Bytes) als auch mit der Textaufforderung erstellt. Die Methode `InProcessExecution.RunStreamingAsync` startet den Workflow, und die endgültige Ausgabe wird aus dem Stream erfasst.

### Fall 3: Nebenläufiger Workflow

Dieses Muster wird verwendet, wenn Aufgaben gleichzeitig ausgeführt werden können, um Zeit zu sparen. Dabei wird eine „Fan-out“-Verteilung an mehrere Agenten und anschließend ein „Fan-in“ zum Zusammenführen der Ergebnisse eingesetzt.

#### Hintergrund des Szenarios

Ein Benutzer bittet um die Planung einer Reise nach Seattle.

1.  **Dispatcher (Fan-out)**: Die Anfrage des Benutzers wird gleichzeitig an zwei Agenten gesendet.
2.  **Researcher-Agent**: Recherchiert Sehenswürdigkeiten, Wetter und wichtige Aspekte einer Reise nach Seattle im Dezember.
3.  **Plan-Agent**: Erstellt unabhängig einen detaillierten Reiseplan für jeden Tag.
4.  **Aggregator (Fan-in)**: Die Ausgaben des Recherche- und des Planungsagenten werden gesammelt und als endgültiges Ergebnis gemeinsam präsentiert.

*Diagramm des nebenläufigen Researcher- und Planner-Workflows.*

#### Analyse der Python-Implementierung

Das Notebook verwendet einen `InputDispatcher`-Executor, um dieselbe Anfrage an beide Agenten zu senden. `WorkflowBuilder` verteilt diese Nachricht anschließend an beide Agenten und legt sie als Ausgabe-Executors fest:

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

Beide Agenten erhalten die ursprüngliche Anfrage unabhängig voneinander. Der Planungsagent erstellt auf Grundlage dieser Anfrage einen Reiseplan; in diesem Graphen kann er die Antwort des Rechercheagenten nicht verwenden. Streamen Sie die Ausgabeereignisse des Workflows, um jede Antwort mit ihrem `event.executor_id` zu kennzeichnen. Die Reihenfolge des Abschlusses kann variieren. Leiten Sie daher keine Bedeutung aus der Position der Antwort ab.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Wenn der Planungsagent die Erkenntnisse des Rechercheagenten verwenden muss, verwenden Sie eine sequenzielle Kante statt Fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Der sequenzielle Graph übergibt die Ausgabe des Rechercheagenten an den Planungsagenten, bevor dieser ausgeführt wird. Das Muster finden Sie im [Beispiel für einen sequenziellen Workflow](#case-2-multi-step-sequential-workflow).

#### Analyse der .NET-Implementierung (C\#)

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

`WorkflowBuilder` verwendet anschließend `AddFanOutEdge` und `AddFanInBarrierEdge`, um den Graphen mit diesen benutzerdefinierten Executors und den Agenten zu erstellen.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Fall 4: Bedingter Workflow

Bedingte Workflows führen Verzweigungslogik ein, durch die das System je nach Zwischenergebnissen unterschiedliche Pfade einschlagen kann.

#### Hintergrund des Szenarios

Dieser Workflow automatisiert die Erstellung und Veröffentlichung eines technischen Tutorials.

1.  **Evangelist-Agent**: Verfasst anhand einer vorgegebenen Gliederung und URLs einen Entwurf des Tutorials.
2.  **ContentReviewer-Agent**: Prüft den Entwurf. Dabei wird kontrolliert, ob die Wortanzahl über 200 liegt.
3.  **Bedingte Verzweigung**:
      * **Bei Genehmigung (`Yes`)**: Der Workflow wird mit `Publisher-Agent` fortgesetzt.
      * **Bei Ablehnung (`No`)**: Der Workflow wird angehalten und gibt den Ablehnungsgrund aus.
4.  **Publisher-Agent**: Wenn der Entwurf genehmigt wird, speichert dieser Agent den Inhalt in einer Markdown-Datei.

#### Analyse der Python-Implementierung

Dieses Beispiel verwendet eine benutzerdefinierte Funktion, `select_targets`, um die bedingte Logik umzusetzen. Diese Funktion wird an `add_multi_selection_edge_group` übergeben und steuert den Workflow anhand des Felds `review_result` aus der Ausgabe des Prüfers.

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
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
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

#### Analyse der .NET-Implementierung (C\#)

In .NET verwendet der Verfasser eine Grounding with Bing Search-Verbindung des Projekts. Die strukturierte Antwort des Prüfers wird zu einem `ReviewResult`; typisierte Kantenbedingungen wählen den Publisher mit Code Interpreter oder den Überarbeitungshinweis aus.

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

Der Workflow des Microsoft Agent Framework bietet eine robuste und flexible Grundlage für die Orchestrierung komplexer Multi-Agent-Systeme. Mithilfe seiner graphbasierten Architektur und Kernkomponenten können Entwickler anspruchsvolle Workflows sowohl in Python als auch in .NET entwerfen und implementieren. Ob Ihre Anwendung eine einfache sequenzielle Verarbeitung, parallele Ausführung oder dynamische bedingte Logik erfordert – das Framework bietet die Werkzeuge, um leistungsstarke, skalierbare und typsichere KI-gestützte Lösungen zu entwickeln.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->