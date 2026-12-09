# Opbygning af multi-agent-applikationer med Microsoft Agent Framework Workflow

Denne vejledning guider dig gennem forståelsen af og opbygningen af multi-agent-applikationer med Microsoft Agent Framework. Vi udforsker de grundlæggende begreber i multi-agent-systemer, dykker ned i arkitekturen for frameworkets Workflow-komponent og gennemgår praktiske eksempler i både Python og .NET på forskellige workflowmønstre.

### Forudsætninger i Microsoft Foundry for det betingede workflow

Det betingede workflow i lektion 8 kræver et Foundry-projekt med en udrulning, der understøtter Responses API, struktureret output og de indbyggede værktøjer i eksemplet. Det kræver også en betalt **Grounding with Bing Search**-ressource, der er forbundet med projektet. Den identitet, der er logget på, skal have rollen **Foundry User** på projektet og tilladelse til at bruge Bing-forbindelsen. Bed en projektadministrator med rollen **Foundry Project Manager** om at oprette eller ændre forbindelsen. Følg [Kursusopsætning](../../../00-course-setup/README.md) for at logge på Azure og konfigurere forbindelsen.

## 1\. Forståelse af multi-agent-systemer

En AI-agent er et system, der kan mere end en standard Large Language Model (LLM). Den kan opfatte sine omgivelser, træffe beslutninger og udføre handlinger for at nå specifikke mål. Et multi-agent-system består af flere sådanne agenter, der samarbejder om at løse et problem, som ville være svært eller umuligt for en enkelt agent at håndtere alene.

### Almindelige anvendelsesscenarier

  * **Løsning af komplekse problemer**: Opdeling af en stor opgave (f.eks. planlægning af et arrangement for en hel virksomhed) i mindre delopgaver, der håndteres af specialiserede agenter (f.eks. en budgetagent, en logistikagent og en marketingagent).
  * **Virtuelle assistenter**: En primær assistentagent uddelegerer opgaver som planlægning, research og booking til andre specialiserede agenter.
  * **Automatiseret indholdsoprettelse**: Et workflow, hvor én agent udarbejder indhold, en anden gennemgår det for nøjagtighed og tone, og en tredje publicerer det.

### Multi-agent-mønstre

Multi-agent-systemer kan organiseres efter flere mønstre, som bestemmer, hvordan de interagerer:

  * **Sekventielt**: Agenter arbejder i en foruddefineret rækkefølge, som på et samlebånd. Outputtet fra én agent bliver inputtet til den næste.
  * **Samtidigt**: Agenter arbejder parallelt på forskellige dele af en opgave, og deres resultater samles til sidst.
  * **Betinget**: Workflowet følger forskellige veje baseret på outputtet fra en agent, på samme måde som en if-then-else-sætning.

## 2\. Arkitekturen for Microsoft Agent Framework Workflow

Agent Frameworks workflowsystem er en avanceret orkestreringsmotor, der er udviklet til at håndtere komplekse interaktioner mellem flere agenter. Det er bygget på en grafbaseret arkitektur, der bruger en [Pregel-lignende eksekveringsmodel](https://kowshik.github.io/JPregel/pregel_paper.pdf), hvor behandlingen foregår i synkroniserede trin kaldet "supersteps".

### Centrale komponenter

Arkitekturen består af tre hoveddele:

1.  **Executors**: Dette er de grundlæggende behandlingsenheder. I vores eksempler er en `Agent` en type executor. Hver executor kan have flere meddelelseshåndterere, som automatisk aktiveres baseret på typen af den modtagne meddelelse.
2.  **Edges**: Disse definerer den vej, meddelelser følger mellem executors. Edges kan have betingelser, der giver mulighed for dynamisk routing af information gennem workflowgrafen.
3.  **Workflow**: Denne komponent orkestrerer hele processen og administrerer executors, edges og det overordnede eksekveringsforløb. Den sikrer, at meddelelser behandles i den rigtige rækkefølge, og streamer hændelser, så forløbet kan observeres.

*Et diagram, der illustrerer workflowsystemets centrale komponenter.*

Denne struktur gør det muligt at opbygge robuste og skalerbare applikationer ved hjælp af grundlæggende mønstre som sekventielle kæder, fan-out/fan-in til parallel behandling og switch-case-logik til betingede forløb.

## 3\. Praktiske eksempler og kodeanalyse

Lad os nu se på, hvordan man implementerer forskellige workflowmønstre med frameworket. Vi gennemgår Python- og .NET-kode for hvert eksempel.

### Eksempel 1: Grundlæggende sekventielt workflow

Dette er det enkleste mønster, hvor outputtet fra én agent sendes direkte videre til en anden. Vores scenarie handler om en hotelagent af typen `FrontDesk`, der giver en rejseanbefaling, som derefter gennemgås af en agent af typen `Concierge`.

*Diagram over det grundlæggende FrontDesk -\> Concierge-workflow.*

#### Scenariebaggrund

En rejsende beder om en anbefaling i Paris.

1.  Agenten `FrontDesk`, der er designet til at svare kortfattet, foreslår et besøg på Louvre-museet.
2.  Agenten `Concierge`, som prioriterer autentiske oplevelser, modtager dette forslag. Den gennemgår anbefalingen og giver feedback med et forslag til et mere lokalt og mindre turistpræget alternativ.

#### Analyse af Python-implementeringen

I Python-eksemplet definerer og opretter vi først de to agenter, hver med specifikke instruktioner.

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

Derefter bruges `WorkflowBuilder` til at konstruere grafen. `front_desk_agent` angives som startpunkt, og der oprettes en edge, som forbinder dens output med `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Til sidst køres workflowet med den indledende brugerprompt.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Analyse af .NET-implementeringen (C\#)

.NET-implementeringen følger en meget lignende logik. Først defineres konstanter for agenternes navne og instruktioner.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET-agenterne deler en modelbaseret Responses-klient fra Microsoft Foundry-projektet. `WorkflowBuilder` sender receptionens anbefaling videre til den agent, der gennemgår den.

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

Workflowet køres derefter med brugerens meddelelse, og resultaterne streames tilbage.

### Eksempel 2: Sekventielt workflow med flere trin

Dette mønster udvider den grundlæggende sekvens med flere agenter. Det er ideelt til processer, der kræver flere trin med forbedring eller transformation.

#### Scenariebaggrund

En bruger sender et billede af en stue og beder om et møbeltilbud.

1.  **Sales-Agent**: Identificerer møblerne på billedet og opretter en liste.
2.  **Price-Agent**: Modtager listen over møbler og angiver en detaljeret prisoversigt med budget-, mellemklasse- og premiumvalg.
3.  **Quote-Agent**: Modtager listen med priser og formaterer den som et formelt tilbudsdokument i Markdown.

*Diagram over Sales -\> Price -\> Quote-workflowet.*

#### Analyse af Python-implementeringen

Der defineres tre agenter, hver med en specialiseret rolle. Workflowet konstrueres ved hjælp af `add_edge` til at oprette en kæde: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Inputtet er en `ChatMessage`, der indeholder både tekst og billedets URI. Frameworket sørger for at sende outputtet fra hver agent videre til den næste i sekvensen, indtil det endelige tilbud er genereret.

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

#### Analyse af .NET-implementeringen (C\#)

.NET-eksemplet afspejler Python-versionen. Der oprettes tre agenter (`salesAgent`, `priceAgent`, `quoteAgent`). `WorkflowBuilder` forbinder dem sekventielt.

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

Brugerens meddelelse konstrueres med både billeddataene (som bytes) og tekstprompten. Metoden `InProcessExecution.RunStreamingAsync` starter workflowet, og det endelige output indsamles fra streamen.

### Eksempel 3: Samtidigt workflow

Dette mønster bruges, når opgaver kan udføres samtidigt for at spare tid. Det involverer en "fan-out" til flere agenter og en "fan-in", der samler resultaterne.

#### Scenariebaggrund

En bruger beder om at få planlagt en rejse til Seattle.

1.  **Dispatcher (Fan-Out)**: Brugerens anmodning sendes til to agenter på samme tid.
2.  **Researcher-Agent**: Undersøger seværdigheder, vejr og vigtige hensyn i forbindelse med en rejse til Seattle i december.
3.  **Plan-Agent**: Udarbejder uafhængigt en detaljeret rejseplan dag for dag.
4.  **Aggregator (Fan-In)**: Outputtene fra både researcheren og rejseplanlæggeren samles og præsenteres sammen som det endelige resultat.

*Diagram over det samtidige workflow med Researcher og Planner.*

#### Analyse af Python-implementeringen

Notebooken bruger en `InputDispatcher`-executor til at sende den samme anmodning til begge agenter. `WorkflowBuilder` sender derefter meddelelsen videre til begge og angiver begge agenter som output-executors:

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

Begge agenter modtager den oprindelige anmodning uafhængigt af hinanden. Rejseplanlæggeren udarbejder en rejseplan ud fra anmodningen; den kan ikke bruge researcherens svar i denne graf. Stream workflowets outputhændelser for at mærke hvert svar med dets `event.executor_id`; rækkefølgen, svarene fuldføres i, kan variere, så tillæg ikke svarenes placering nogen betydning.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Hvis rejseplanlæggeren skal bruge researcherens resultater, skal du bruge en sekventiel edge i stedet for fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Den sekventielle graf sender researcherens output videre til rejseplanlæggeren, før denne kører. Se [eksemplet på et sekventielt workflow](#case-2-multi-step-sequential-workflow) for dette mønster.

#### Analyse af .NET-implementeringen (C\#)

I .NET kræver dette mønster en mere eksplicit definition. Der oprettes brugerdefinerede executors (`ConcurrentStartExecutor` og `ConcurrentAggregationExecutor`) til at håndtere fan-out- og fan-in-logikken.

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

`WorkflowBuilder` bruger derefter `AddFanOutEdge` og `AddFanInBarrierEdge` til at konstruere grafen med disse brugerdefinerede executors og agenterne.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Eksempel 4: Betinget workflow

Betingede workflows introducerer forgreningslogik, så systemet kan følge forskellige veje baseret på mellemliggende resultater.

#### Scenariebaggrund

Dette workflow automatiserer oprettelsen og publiceringen af en teknisk vejledning.

1.  **Evangelist-Agent**: Skriver et udkast til vejledningen baseret på en given disposition og URL'er.
2.  **ContentReviewer-Agent**: Gennemgår udkastet. Den kontrollerer, om ordtallet er over 200 ord.
3.  **Betinget forgrening**:
      * **Hvis godkendt (`Yes`)**: Workflowet fortsætter til `Publisher-Agent`.
      * **Hvis afvist (`No`)**: Workflowet stopper og angiver årsagen til afvisningen.
4.  **Publisher-Agent**: Hvis udkastet godkendes, gemmer denne agent indholdet i en Markdown-fil.

#### Analyse af Python-implementeringen

Dette eksempel bruger en brugerdefineret funktion, `select_targets`, til at implementere den betingede logik. Denne funktion sendes til `add_multi_selection_edge_group` og styrer workflowet baseret på feltet `review_result` i reviewerens output.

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

Brugerdefinerede executors som `to_reviewer_result` bruges til at fortolke JSON-outputtet fra agenterne og konvertere det til stærkt typede objekter, som udvælgelsesfunktionen kan undersøge.

#### Analyse af .NET-implementeringen (C\#)

I .NET bruger forfatteren en Grounding with Bing Search-forbindelse fra projektet. Reviewerens strukturerede svar bliver til en `ReviewResult`; typede edge-betingelser vælger enten Code Interpreter-udgiveren eller beskeden om revision.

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

Kun `Yes` når frem til `publishExecutor`; `No` sender årsagen og udkastet tilbage til revision. Review-executoren afviser alle andre værdier.

## Konklusion

Microsoft Agent Framework Workflow udgør et robust og fleksibelt fundament for orkestrering af komplekse multi-agent-systemer. Ved at udnytte den grafbaserede arkitektur og de centrale komponenter kan udviklere designe og implementere avancerede workflows i både Python og .NET. Uanset om din applikation kræver enkel sekventiel behandling, parallel eksekvering eller dynamisk betinget logik, giver frameworket dig værktøjerne til at opbygge effektive, skalerbare og typesikre AI-løsninger.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->