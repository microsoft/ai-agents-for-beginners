# Bygga applikationer med flera agenter med Microsoft Agent Framework Workflow

Den här handledningen guidar dig genom hur du förstår och bygger applikationer med flera agenter med hjälp av Microsoft Agent Framework. Vi går igenom de grundläggande begreppen för system med flera agenter, utforskar arkitekturen för ramverkets Workflow-komponent och följer praktiska exempel i både Python och .NET för olika arbetsflödesmönster.

### Förutsättningar för Microsoft Foundry för det villkorliga arbetsflödet

Det villkorliga arbetsflödet i lektion 8 kräver ett Foundry-projekt med en distribution som stöder Responses API, strukturerade utdata och exempelprogrammets inbyggda verktyg. Det kräver också en betald resurs för **Grounding with Bing Search** som är ansluten till projektet. Den inloggade identiteten behöver rollen **Foundry User** i projektet och behörighet att använda Bing-anslutningen. Be en projektadministratör med rollen **Foundry Project Manager** att skapa eller ändra anslutningen. Följ [Kurskonfiguration](../../../00-course-setup/README.md) för Azure-inloggning och anslutningskonfiguration.

## 1\. Förstå system med flera agenter

En AI-agent är ett system som går utöver funktionerna hos en vanlig stor språkmodell (LLM). Den kan uppfatta sin omgivning, fatta beslut och vidta åtgärder för att nå specifika mål. Ett system med flera agenter omfattar flera sådana agenter som samarbetar för att lösa ett problem som skulle vara svårt eller omöjligt för en enskild agent att hantera på egen hand.

### Vanliga användningsområden

  * **Komplex problemlösning**: Dela upp en stor uppgift (t.ex. planera ett företagsevenemang) i mindre deluppgifter som hanteras av specialiserade agenter (t.ex. en budgetagent, en logistikagent och en marknadsföringsagent).
  * **Virtuella assistenter**: En primär assistentagent som delegerar uppgifter som schemaläggning, efterforskning och bokning till andra specialiserade agenter.
  * **Automatiserat innehållsskapande**: Ett arbetsflöde där en agent skriver ett utkast, en annan granskar dess korrekthet och ton, och en tredje publicerar det.

### Mönster för flera agenter

System med flera agenter kan organiseras enligt flera mönster som avgör hur de samverkar:

  * **Sekventiellt**: Agenterna arbetar i en förutbestämd ordning, som på ett löpande band. En agents utdata blir nästa agents indata.
  * **Samtidigt**: Agenterna arbetar parallellt med olika delar av en uppgift och resultaten sammanställs till slut.
  * **Villkorligt**: Arbetsflödet följer olika vägar beroende på en agents utdata, ungefär som en if-then-else-sats.

## 2\. Arkitekturen för Microsoft Agent Framework Workflow

Agent Frameworks arbetsflödessystem är en avancerad orkestreringsmotor som är utformad för att hantera komplexa interaktioner mellan flera agenter. Det bygger på en grafbaserad arkitektur som använder en [körningsmodell av Pregel-typ](https://kowshik.github.io/JPregel/pregel_paper.pdf), där bearbetningen sker i synkroniserade steg som kallas ”supersteg”.

### Kärnkomponenter

Arkitekturen består av tre huvuddelar:

1.  **Exekverare**: Det här är de grundläggande bearbetningsenheterna. I våra exempel är en `Agent` en typ av exekverare. Varje exekverare kan ha flera meddelandehanterare som anropas automatiskt beroende på vilken typ av meddelande som tas emot.
2.  **Kanter**: De definierar vägen som meddelanden tar mellan exekverare. Kanter kan ha villkor, vilket möjliggör dynamisk dirigering av information genom arbetsflödesgrafen.
3.  **Arbetsflöde**: Den här komponenten orkestrerar hela processen och hanterar exekverarna, kanterna och det övergripande körningsflödet. Den ser till att meddelanden bearbetas i rätt ordning och strömmar händelser för observerbarhet.

*Ett diagram som illustrerar arbetsflödessystemets kärnkomponenter.*

Den här strukturen gör det möjligt att bygga robusta och skalbara applikationer med grundläggande mönster som sekventiella kedjor, fan-out/och fan-in för parallell bearbetning samt switch-case-logik för villkorliga flöden.

## 3\. Praktiska exempel och kodanalys

Nu ska vi utforska hur olika arbetsflödesmönster implementeras med ramverket. Vi tittar på Python- och .NET-kod för varje exempel.

### Fall 1: Grundläggande sekventiellt arbetsflöde

Det här är det enklaste mönstret, där en agents utdata skickas direkt vidare till en annan. I vårt scenario finns en hotell- `FrontDesk` agent som ger en rese rekommendation, som sedan granskas av en `Concierge` agent.

*Diagram över det grundläggande arbetsflödet Reception -\> Concierge.*

#### Bakgrund till scenariot

En resenär ber om ett tips i Paris.

1.  Den `FrontDesk` agenten, som är utformad för att vara kortfattad, föreslår ett besök på Louvren.
2.  Den `Concierge` agenten, som prioriterar autentiska upplevelser, får förslaget. Den granskar rekommendationen och ger återkoppling med ett mer lokalt och mindre turistigt alternativ.

#### Analys av Python-implementeringen

I Python-exemplet definierar och skapar vi först de två agenterna, var och en med särskilda instruktioner.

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

Därefter används `WorkflowBuilder` för att skapa grafen. Den `front_desk_agent` startar arbetsflödet och skickar sitt svar vidare till `reviewer_agent`. Granskarens svar blir arbetsflödets utdata.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Slutligen körs arbetsflödet med användarens ursprungliga fråga.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Analys av implementeringen

.NET-implementeringen följer en mycket liknande logik. Först definieras konstanter för agenternas namn och instruktioner.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET-agenterna delar en modellbaserad Responses-klient från Microsoft Foundry-projektet. `WorkflowBuilder` dirigerar receptionens rekommendation till granskaren.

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

Därefter körs arbetsflödet med användarens meddelande och resultaten strömmas tillbaka.

### Fall 2: Sekventiellt arbetsflöde i flera steg

Det här mönstret bygger vidare på den grundläggande sekvensen genom att lägga till fler agenter. Det passar bra för processer som kräver flera steg av förfining eller omvandling.

#### Bakgrund till scenariot

En användare ber om en offert på möbler utifrån en beskrivning eller bild av ett vardagsrum.

1.  **Säljagent**: Identifierar möblerna och skapar en lista.
2.  **Prisagent**: Tar listan med möbler och ger en detaljerad prisuppdelning med budget-, mellanpris- och premiumalternativ.
3.  **Offertagent**: Tar emot den prissatta listan och formaterar den som ett formellt offertdokument i Markdown.

*Diagram över arbetsflödet Sälj -\> Pris -\> Offert.*

#### Analys av Python-implementeringen

Tre agenter definieras, var och en med en specialiserad roll. Arbetsflödet skapas med `add_edge` för att skapa en kedja: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Indata är en textbeskrivning av rummet. Varje agent skickar sitt svar vidare till nästa agent. Offertagentens svar blir arbetsflödets utdata.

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

#### .NET (C\#) Analys av implementeringen

.NET-exemplet motsvarar Python-versionen. Tre agenter (`salesAgent`, `priceAgent`, `quoteAgent`) skapas. Den `WorkflowBuilder` länkar samman dem sekventiellt.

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

Användarens meddelande skapas med både bilddata (som byte) och textfrågan. Metoden `InProcessExecution.RunStreamingAsync` startar arbetsflödet, och det slutliga resultatet hämtas från strömmen.

### Fall 3: Samtidigt arbetsflöde

Det här mönstret används när uppgifter kan utföras samtidigt för att spara tid. Det omfattar en ”fan-out” till flera agenter och en ”fan-in” för att sammanställa resultaten.

#### Bakgrund till scenariot

En användare ber om hjälp med att planera en resa till Seattle.

1.  **Distributör (Fan-out)**: Användarens fråga skickas till två agenter samtidigt.
2.  **Efterforskningsagent**: Tar reda på sevärdheter, väder och viktiga saker att tänka på inför en resa till Seattle i december.
3.  **Planeringsagent**: Skapar självständigt en detaljerad resplan dag för dag.
4.  **Sammanställare (Fan-in)**: Utdata från både efterforskningsagenten och planeraren samlas in och presenteras tillsammans som det slutliga resultatet.

*Diagram över det samtidiga arbetsflödet med efterforskare och planerare.*

#### Analys av Python-implementeringen

Anteckningsboken använder en `InputDispatcher` exekverare för att skicka samma fråga till båda agenterna. `WorkflowBuilder` skickar sedan ut meddelandet till båda och anger båda agenterna som utdatakörningar:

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

Båda agenterna får den ursprungliga frågan oberoende av varandra. Planeraren skapar en resplan utifrån frågan; den kan inte använda efterforskarens svar i den här grafen. Strömma arbetsflödets utdatahändelser för att märka varje svar med dess `event.executor_id`; ordningen för slutförande kan variera, så dra inga slutsatser utifrån svarens position.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Om planeraren måste använda efterforskarens resultat ska du använda en sekventiell kant i stället för fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Den sekventiella grafen skickar efterforskarens utdata till planeraren innan planeraren körs. Se [exemplet på sekventiellt arbetsflöde](#case-2-multi-step-sequential-workflow) för mönstret.

#### .NET (C\#) Analys av implementeringen

I .NET kräver det här mönstret en tydligare definition. Anpassade exekverare (`ConcurrentStartExecutor` och `ConcurrentAggregationExecutor`) skapas för att hantera fan-out- och fan-in-logiken.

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

Sedan använder `WorkflowBuilder` både `AddFanOutEdge` och `AddFanInBarrierEdge` för att skapa grafen med dessa anpassade exekverare och agenterna.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Fall 4: Villkorligt arbetsflöde

Villkorliga arbetsflöden introducerar förgreningslogik, så att systemet kan följa olika vägar beroende på mellanresultat.

#### Bakgrund till scenariot

Det här arbetsflödet automatiserar skapandet och publiceringen av en teknisk handledning.

1.  **Evangelistagent**: Skriver ett utkast till handledningen utifrån en disposition och URL:er.
2.  **Innehållsgranskaragent**: Granskar utkastet. Den kontrollerar om ordantalet överstiger 200 ord.
3.  **Villkorlig förgrening**:
      * **Om godkänd (`Yes`)**: Arbetsflödet fortsätter till `Publisher-Agent`.
      * **Om underkänd (`No`)**: Arbetsflödet stoppas och orsaken till avvisningen skickas ut.
4.  **Publiceringsagent**: Om utkastet godkänns sparar den här agenten innehållet i en Markdown-fil.

#### Analys av Python-implementeringen

I det här exemplet används en anpassad funktion, `select_targets`, för att implementera den villkorliga logiken. Funktionen skickas till `add_multi_selection_edge_group` och styr arbetsflödet utifrån `review_result` fältet i granskarens utdata.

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

Anpassade exekverare som `to_reviewer_result` används för att tolka JSON-utdata från agenterna och omvandla dem till starkt typade objekt som urvalsfunktionen kan granska.

#### .NET (C\#) Analys av implementeringen

I .NET använder den som skriver utkastet en Grounding with Bing Search-anslutning i projektet. Granskarens strukturerade svar blir ett `ReviewResult`; typade kantvillkor väljer publiceraren med Code Interpreter eller revisionsmeddelandet.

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

Endast `Yes` når `publishExecutor`; `No` skickar orsaken och utkastet tillbaka för revidering. Granskningskörningen avvisar alla andra värden.

## Slutsats

Microsoft Agent Framework Workflow utgör en robust och flexibel grund för att orkestrera komplexa system med flera agenter. Genom att utnyttja den grafbaserade arkitekturen och kärnkomponenterna kan utvecklare utforma och implementera avancerade arbetsflöden i både Python och .NET. Oavsett om din applikation kräver enkel sekventiell bearbetning, parallell körning eller dynamisk villkorslogik erbjuder ramverket verktygen för att bygga kraftfulla, skalbara och typsäkra AI-lösningar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->