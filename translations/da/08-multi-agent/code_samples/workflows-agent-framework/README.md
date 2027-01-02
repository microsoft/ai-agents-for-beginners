# Opbygning af applikationer med flere agenter ved hjælp af Microsoft Agent Framework Workflow

Denne vejledning hjælper dig med at forstå og opbygge applikationer med flere agenter ved hjælp af Microsoft Agent Framework. Vi gennemgår de grundlæggende begreber i multiagentsystemer, ser nærmere på arkitekturen i frameworkets Workflow-komponent og gennemgår praktiske eksempler i både Python og .NET for forskellige workflowmønstre.

### Forudsætninger for Microsoft Foundry til det betingede workflow

Det betingede workflow i lektion 8 kræver et Foundry-projekt med en deployment, der understøtter Responses API, struktureret output og eksemplets indbyggede værktøjer. Det kræver også en betalt **Grounding with Bing Search** ressource, der er forbundet med projektet. Den indloggede identitet skal have rollen **Foundry User** på projektet og tilladelse til at bruge Bing-forbindelsen. Bed en projektadministrator med rollen **Foundry Project Manager** om at oprette eller ændre forbindelsen. Følg [Kursusopsætning](../../../00-course-setup/README.md) for at logge på Azure og konfigurere forbindelsen.

## 1\. Forståelse af multiagentsystemer

En AI-agent er et system, der rækker ud over mulighederne i en almindelig stor sprogmodel (LLM). Den kan opfatte sine omgivelser, træffe beslutninger og handle for at nå bestemte mål. Et multiagentsystem består af flere sådanne agenter, der samarbejder om at løse et problem, som det ville være vanskeligt eller umuligt for en enkelt agent at håndtere alene.

### Typiske anvendelsesscenarier

  * **Løsning af komplekse problemer**: Opdeling af en stor opgave (f.eks. planlægning af et firmaarrangement) i mindre delopgaver, der håndteres af specialiserede agenter (f.eks. en budgetagent, en logistikagent og en marketingagent).
  * **Virtuelle assistenter**: En primær assistentagent uddelegerer opgaver som planlægning, research og booking til andre specialiserede agenter.
  * **Automatisk indholdsproduktion**: Et workflow, hvor én agent udarbejder indhold, en anden gennemgår det for nøjagtighed og tone, og en tredje publicerer det.

### Multiagentmønstre

Multiagentsystemer kan organiseres efter flere mønstre, som bestemmer, hvordan agenterne interagerer:

  * **Sekventielt**: Agenterne arbejder i en forudbestemt rækkefølge, som på et samlebånd. Outputtet fra én agent bliver input til den næste.
  * **Samtidigt**: Agenterne arbejder parallelt på forskellige dele af en opgave, og deres resultater samles til sidst.
  * **Betinget**: Workflowet følger forskellige forløb afhængigt af outputtet fra en agent, på samme måde som en if-then-else-sætning.

## 2\. Microsoft Agent Framework Workflow-arkitekturen

Agent Frameworks workflowsystem er en avanceret orkestreringsmotor, der er designet til at håndtere komplekse interaktioner mellem flere agenter. Det bygger på en grafbaseret arkitektur, der anvender en [eksekveringsmodel i Pregel-stil](https://kowshik.github.io/JPregel/pregel_paper.pdf), hvor behandlingen foregår i synkroniserede trin kaldet "supersteps".

### Centrale komponenter

Arkitekturen består af tre hoveddele:

1.  **Eksekutorer**: Det er de grundlæggende behandlingsenheder. I vores eksempler er en `Agent` en type eksekutor. Hver eksekutor kan have flere meddelelseshandlere, der automatisk aktiveres afhængigt af typen af modtaget meddelelse.
2.  **Kanter**: Disse definerer den sti, meddelelser følger mellem eksekutorer. Kanter kan have betingelser, som muliggør dynamisk routing af oplysninger gennem workflowgrafen.
3.  **Workflow**: Denne komponent orkestrerer hele processen og håndterer eksekutorerne, kanterne og det overordnede eksekveringsforløb. Den sikrer, at meddelelser behandles i den rigtige rækkefølge, og streamer hændelser, så forløbet kan overvåges.

*Diagram, der illustrerer workflowsystemets centrale komponenter.*

Denne struktur gør det muligt at opbygge robuste og skalerbare applikationer ved hjælp af grundlæggende mønstre som sekventielle kæder, fan-out/fan-in til parallel behandling og switch-case-logik til betingede forløb.

## 3\. Praktiske eksempler og kodeanalyse

Lad os nu se på, hvordan man implementerer forskellige workflowmønstre ved hjælp af frameworket. Vi gennemgår både Python- og .NET-kode for hvert eksempel.

### Eksempel 1: Grundlæggende sekventielt workflow

Dette er det enkleste mønster, hvor outputtet fra én agent sendes direkte videre til en anden. I vores scenarie giver et hotel- `FrontDesk` agent en rejseanbefaling, som derefter gennemgås af en `Concierge` agent.

*Diagram over det grundlæggende FrontDesk-\> Concierge-workflow.*

#### Baggrund for scenariet

En rejsende beder om en anbefaling i Paris.

1.  Den `FrontDesk` agent, der er designet til at være kortfattet, foreslår et besøg på Louvre-museet.
2.  Den `Concierge` agent, som prioriterer autentiske oplevelser, modtager forslaget. Den gennemgår anbefalingen og giver feedback med forslag om et mere lokalt og mindre turistpræget alternativ.

#### Analyse af Python-implementeringen

I Python-eksemplet definerer og opretter vi først de to agenter, hver med sine egne instruktioner.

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

Dernæst bruges `WorkflowBuilder` til at konstruere grafen. `front_desk_agent` starter workflowet og sender sit svar videre til `reviewer_agent`. Reviewerens svar er workflowets output.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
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

#### .NET (C\#) Analyse af implementeringen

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

.NET-agenterne deler en modelbaseret Responses-klient fra Microsoft Foundry-projektet. `WorkflowBuilder` sender anbefalingen fra front desk-agenten videre til revieweren.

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

Dette mønster udvider den grundlæggende sekvens med flere agenter. Det er ideelt til processer, der kræver flere trin med forfinelse eller transformation.

#### Baggrund for scenariet

En bruger beder om et tilbud på møbler baseret på en beskrivelse eller et billede af en stue.

1.  **Sales-Agent**: Identificerer møblerne og opretter en liste.
2.  **Price-Agent**: Tager listen over møbler og udarbejder en detaljeret prisoversigt med budget-, mellemklasse- og premiumvalg.
3.  **Quote-Agent**: Modtager listen med priser og formaterer den som et formelt tilbudsdokument i Markdown.

*Diagram over Sales-\> Price-\> Quote-workflowet.*

#### Analyse af Python-implementeringen

Der defineres tre agenter, hver med en specialiseret rolle. Workflowet konstrueres ved hjælp af `add_edge` til at oprette en kæde: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Inputtet er en tekstbeskrivelse af rummet. Hver agent sender sit svar videre til den næste agent. Quote-agentens svar er workflowets output.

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

#### .NET (C\#) Analyse af implementeringen

.NET-eksemplet svarer til Python-versionen. Der oprettes tre agenter (`salesAgent`, `priceAgent`, `quoteAgent`) . `WorkflowBuilder` forbinder dem sekventielt.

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

Brugerens meddelelse konstrueres med både billeddataene (som bytes) og tekstprompten. Metoden `InProcessExecution.RunStreamingAsync` starter workflowet, og det endelige output hentes fra streamen.

### Eksempel 3: Samtidigt workflow

Dette mønster bruges, når opgaver kan udføres samtidig for at spare tid. Det indebærer en "fan-out" til flere agenter og en "fan-in", der samler resultaterne.

#### Baggrund for scenariet

En bruger beder om hjælp til at planlægge en rejse til Seattle.

1.  **Dispatcher (Fan-out)**: Brugerens anmodning sendes til to agenter på samme tid.
2.  **Researcher-Agent**: Undersøger attraktioner, vejr og vigtige overvejelser i forbindelse med en rejse til Seattle i december.
3.  **Plan-Agent**: Udarbejder uafhængigt en detaljeret rejseplan dag for dag.
4.  **Aggregator (Fan-in)**: Outputtene fra både researcher-agenten og planlægningsagenten indsamles og præsenteres samlet som det endelige resultat.

*Diagram over det samtidige workflow med Researcher og Planner.*

#### Analyse af Python-implementeringen

Notebooken bruger en `InputDispatcher` eksekutor til at sende den samme anmodning til begge agenter. `WorkflowBuilder` sender derefter meddelelsen videre til begge og angiver dem som outputeksekutorer:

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

Begge agenter modtager den oprindelige anmodning uafhængigt af hinanden. Planner-agenten udarbejder en rejseplan ud fra anmodningen; den kan ikke bruge svaret fra researcher-agenten i denne graf. Stream workflowets outputhændelser for at mærke hvert svar med dets `event.executor_id`; rækkefølgen for færdiggørelse kan variere, så tillæg ikke svarenes placering nogen betydning.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Hvis planner-agenten skal bruge researcher-agentens resultater, skal du bruge en sekventiel kant i stedet for fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Den sekventielle graf sender outputtet fra researcher-agenten videre til planner-agenten, før planner-agenten køres. Se [eksemplet på et sekventielt workflow](#case-2-multi-step-sequential-workflow) for at se mønsteret.

#### .NET (C\#) Analyse af implementeringen

I .NET kræver dette mønster en mere eksplicit definition. Der oprettes brugerdefinerede eksekutorer (`ConcurrentStartExecutor` og `ConcurrentAggregationExecutor`) til at håndtere fan-out- og fan-in-logikken.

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

bruger derefter `WorkflowBuilder` og `AddFanOutEdge` til `AddFanInBarrierEdge` at konstruere grafen med disse brugerdefinerede eksekutorer og agenterne.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Eksempel 4: Betinget workflow

Betingede workflows indfører forgreningslogik, så systemet kan følge forskellige forløb afhængigt af mellemliggende resultater.

#### Baggrund for scenariet

Dette workflow automatiserer oprettelsen og publiceringen af en teknisk vejledning.

1.  **Evangelist-Agent**: Skriver et første udkast til vejledningen ud fra en given disposition og URL'er.
2.  **ContentReviewer-Agent**: Gennemgår udkastet. Den kontrollerer, om antallet af ord overstiger 200.
3.  **Betinget forgrening**:
      * **Hvis godkendt (`Yes`)**: Workflowet fortsætter til `Publisher-Agent`.
      * **Hvis afvist (`No`)**: Workflowet stopper og viser årsagen til afvisningen.
4.  **Publisher-Agent**: Hvis udkastet godkendes, gemmer denne agent indholdet i en Markdown-fil.

#### Analyse af Python-implementeringen

Dette eksempel bruger en brugerdefineret funktion, `select_targets`, til at implementere den betingede logik. Denne funktion sendes til `add_multi_selection_edge_group` og styrer workflowet ud fra `review_result` feltet i reviewerens output.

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

Brugerdefinerede eksekutorer som `to_reviewer_result` bruges til at analysere JSON-outputtet fra agenterne og konvertere det til stærkt typede objekter, som udvælgelsesfunktionen kan undersøge.

#### .NET (C\#) Analyse af implementeringen

I .NET bruger den agent, der udarbejder udkastet, en Grounding with Bing Search-forbindelse i projektet. Reviewerens strukturerede svar bliver til en `ReviewResult`; typede kantbetingelser vælger enten Code Interpreter-udgiveren eller beskeden om revision.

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

Kun `Yes` når `publishExecutor`; `No` sender årsagen og udkastet tilbage til revision. Review-eksekutoren afviser alle andre værdier.

## Konklusion

Microsoft Agent Framework Workflow giver et robust og fleksibelt grundlag for orkestrering af komplekse multiagentsystemer. Ved at udnytte den grafbaserede arkitektur og de centrale komponenter kan udviklere designe og implementere avancerede workflows i både Python og .NET. Uanset om din applikation kræver enkel sekventiel behandling, parallel eksekvering eller dynamisk betinget logik, giver frameworket dig værktøjerne til at opbygge effektive, skalerbare og typesikre AI-løsninger.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->