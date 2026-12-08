# Bygga applikationer med flera agenter med Microsoft Agent Framework Workflow

Den här handledningen vägleder dig genom hur du förstår och bygger applikationer med flera agenter med Microsoft Agent Framework. Vi utforskar kärnkoncepten för system med flera agenter, går igenom arkitekturen för ramverkets Workflow-komponent och visar praktiska exempel i både Python och .NET för olika arbetsflödesmönster.

### Förutsättningar för Microsoft Foundry för det villkorliga arbetsflödet

Det villkorliga arbetsflödet i lektion 8 kräver ett Foundry-projekt med en distribution som stöder Responses API, strukturerade utdata och exempelprogrammets inbyggda verktyg. Det kräver också en betald resurs för **Grounding with Bing Search** som är ansluten till projektet. Den inloggade identiteten behöver rollen **Foundry User** i projektet och behörighet att använda Bing-anslutningen. Be en projektadministratör med rollen **Foundry Project Manager** att skapa eller ändra anslutningen. Följ [Kurskonfigurationen](../../../00-course-setup/README.md) för Azure-inloggning och anslutningskonfiguration.

## 1\. Förstå system med flera agenter

En AI-agent är ett system som går utöver funktionerna hos en vanlig stor språkmodell (LLM). Den kan uppfatta sin omgivning, fatta beslut och vidta åtgärder för att uppnå specifika mål. Ett system med flera agenter omfattar flera sådana agenter som samarbetar för att lösa ett problem som vore svårt eller omöjligt för en enda agent att hantera på egen hand.

### Vanliga användningsscenarier

  * **Lösa komplexa problem**: Dela upp en stor uppgift (t.ex. planera ett företagsevenemang) i mindre deluppgifter som hanteras av specialiserade agenter (t.ex. en budgetagent, en logistikagent och en marknadsföringsagent).
  * **Virtuella assistenter**: En primär assistentagent delegerar uppgifter som schemaläggning, research och bokning till andra specialiserade agenter.
  * **Automatiserat innehållsskapande**: Ett arbetsflöde där en agent utformar innehåll, en annan granskar det med avseende på korrekthet och ton, och en tredje publicerar det.

### Mönster för flera agenter

System med flera agenter kan organiseras enligt flera mönster som avgör hur agenterna interagerar:

  * **Sekventiellt**: Agenter arbetar i en fördefinierad ordning, som på ett löpande band. Resultatet från en agent blir indata till nästa.
  * **Samtidigt**: Agenter arbetar parallellt med olika delar av en uppgift, och resultaten sammanställs i slutet.
  * **Villkorligt**: Arbetsflödet följer olika vägar baserat på resultatet från en agent, ungefär som en if-then-else-sats.

## 2\. Arkitekturen för Microsoft Agent Framework Workflow

Agent Frameworks arbetsflödessystem är en avancerad orkestreringsmotor som är utformad för att hantera komplexa interaktioner mellan flera agenter. Den bygger på en grafbaserad arkitektur som använder en [körningsmodell i Pregel-stil](https://kowshik.github.io/JPregel/pregel_paper.pdf), där bearbetningen sker i synkroniserade steg som kallas ”supersteg”.

### Kärnkomponenter

Arkitekturen består av tre huvuddelar:

1.  **Exekverare**: Det här är de grundläggande bearbetningsenheterna. I våra exempel är en `Agent` en typ av exekverare. Varje exekverare kan ha flera meddelandehanterare som anropas automatiskt baserat på typen av mottaget meddelande.
2.  **Kanter**: De definierar den väg som meddelanden tar mellan exekverare. Kanter kan ha villkor som möjliggör dynamisk dirigering av information genom arbetsflödesgrafen.
3.  **Arbetsflöde**: Den här komponenten orkestrerar hela processen och hanterar exekverarna, kanterna och det övergripande körningsflödet. Den ser till att meddelanden bearbetas i rätt ordning och strömmar händelser för observerbarhet.

*Ett diagram som visar arbetsflödessystemets kärnkomponenter.*

Den här strukturen gör det möjligt att bygga robusta och skalbara applikationer med grundläggande mönster som sekventiella kedjor, fan-out/fan-in för parallell bearbetning och switch-case-logik för villkorliga flöden.

## 3\. Praktiska exempel och kodanalys

Nu ska vi utforska hur man implementerar olika arbetsflödesmönster med hjälp av ramverket. Vi går igenom Python- och .NET-kod för varje exempel.

### Fall 1: Grundläggande sekventiellt arbetsflöde

Det här är det enklaste mönstret, där utdata från en agent skickas direkt vidare till en annan. Vårt scenario handlar om en hotellagent `FrontDesk` som ger en rese rekommendation, vilken sedan granskas av en `Concierge`-agent.

*Diagram över det grundläggande arbetsflödet FrontDesk -\> Concierge.*

#### Bakgrund till scenariot

En resenär ber om en rekommendation i Paris.

1.  Agenten `FrontDesk` är utformad för att vara kortfattad och föreslår ett besök på Louvren.
2.  Agenten `Concierge`, som prioriterar autentiska upplevelser, tar emot förslaget. Den granskar rekommendationen och ger återkoppling med ett förslag på ett mer lokalt och mindre turistigt alternativ.

#### Analys av Python-implementeringen

I Python-exemplet definierar och skapar vi först de två agenterna, var och en med specifika instruktioner.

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

Därefter används `WorkflowBuilder` för att skapa grafen. `front_desk_agent` anges som startpunkt, och en kant skapas för att ansluta dess utdata till `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Slutligen körs arbetsflödet med den ursprungliga användarfrågan.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Analys av .NET-implementeringen (C\#)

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

.NET-agenterna delar en modellbaserad Responses-klient från Microsoft Foundry-projektet. `WorkflowBuilder` dirigerar rekommendationen från receptionen till granskaren.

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

Arbetsflödet körs sedan med användarens meddelande, och resultaten strömmas tillbaka.

### Fall 2: Sekventiellt arbetsflöde med flera steg

Det här mönstret utökar den grundläggande sekvensen med fler agenter. Det passar utmärkt för processer som kräver flera förfinings- eller omvandlingssteg.

#### Bakgrund till scenariot

En användare tillhandahåller en bild av ett vardagsrum och ber om en offert på möbler.

1.  **Sales-Agent**: Identifierar möblerna i bilden och skapar en lista.
2.  **Price-Agent**: Tar listan med möbler och ger en detaljerad prisuppdelning med budget-, mellanpris- och premiumalternativ.
3.  **Quote-Agent**: Tar emot den prissatta listan och formaterar den som ett formellt offertdokument i Markdown.

*Diagram över arbetsflödet Sales -\> Price -\> Quote.*

#### Analys av Python-implementeringen

Tre agenter definieras, var och en med en specialiserad roll. Arbetsflödet konstrueras med `add_edge` för att skapa en kedja: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Indata är en `ChatMessage` som innehåller både text och bildens URI. Ramverket hanterar överföringen av resultatet från varje agent till nästa i sekvensen tills den slutliga offerten har skapats.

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

#### Analys av .NET-implementeringen (C\#)

.NET-exemplet speglar Python-versionen. Tre agenter (`salesAgent`, `priceAgent`, `quoteAgent`) skapas. `WorkflowBuilder` länkar samman dem sekventiellt.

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

Användarens meddelande skapas med både bilddata (som byte) och textprompten. Metoden `InProcessExecution.RunStreamingAsync` startar arbetsflödet, och det slutliga resultatet hämtas från strömmen.

### Fall 3: Samtidigt arbetsflöde

Det här mönstret används när uppgifter kan utföras samtidigt för att spara tid. Det innebär en ”fan-out” till flera agenter och en ”fan-in” för att sammanställa resultaten.

#### Bakgrund till scenariot

En användare ber om hjälp med att planera en resa till Seattle.

1.  **Dispatcher (Fan-Out)**: Användarens begäran skickas till två agenter samtidigt.
2.  **Researcher-Agent**: Undersöker sevärdheter, väder och viktiga saker att tänka på inför en resa till Seattle i december.
3.  **Plan-Agent**: Skapar självständigt en detaljerad resplan dag för dag.
4.  **Aggregator (Fan-In)**: Resultaten från både researchern och planeraren samlas in och presenteras tillsammans som det slutliga resultatet.

*Diagram över det samtidiga arbetsflödet med Researcher och Planner.*

#### Analys av Python-implementeringen

Anteckningsboken använder en exekverare av typen `InputDispatcher` för att skicka samma begäran till båda agenterna. `WorkflowBuilder` skickar sedan ut meddelandet till båda och anger båda agenterna som utdataexekverare:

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

Båda agenterna får den ursprungliga begäran oberoende av varandra. Planeraren skapar en resplan utifrån begäran; den kan inte använda researcherns svar i den här grafen. Strömma arbetsflödets utdatameddelanden för att märka varje svar med dess `event.executor_id`; ordningen på slutförandet kan variera, så dra inga slutsatser utifrån svarens position.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Om planeraren måste använda researcherns resultat använder du en sekventiell kant i stället för fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Den sekventiella grafen skickar researcherns resultat till planeraren innan planeraren körs. Se [exemplet på ett sekventiellt arbetsflöde](#case-2-multi-step-sequential-workflow) för mönstret.

#### Analys av .NET-implementeringen (C\#)

I .NET kräver det här mönstret en mer explicit definition. Anpassade exekverare (`ConcurrentStartExecutor` och `ConcurrentAggregationExecutor`) skapas för att hantera logiken för fan-out och fan-in.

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

`WorkflowBuilder` använder sedan `AddFanOutEdge` och `AddFanInBarrierEdge` för att konstruera grafen med dessa anpassade exekverare och agenterna.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Fall 4: Villkorligt arbetsflöde

Villkorliga arbetsflöden introducerar förgreningslogik som gör att systemet kan ta olika vägar baserat på mellanliggande resultat.

#### Bakgrund till scenariot

Det här arbetsflödet automatiserar skapandet och publiceringen av en teknisk handledning.

1.  **Evangelist-Agent**: Skriver ett utkast till handledningen utifrån en disposition och webbadresser.
2.  **ContentReviewer-Agent**: Granskar utkastet. Kontrollerar om ordantalet överstiger 200 ord.
3.  **Villkorsstyrd förgrening**:
      * **Om godkänt (`Yes`)**: Arbetsflödet fortsätter till `Publisher-Agent`.
      * **Om avvisat (`No`)**: Arbetsflödet stoppas och orsaken till avvisningen skickas ut.
4.  **Publisher-Agent**: Om utkastet godkänns sparar den här agenten innehållet i en Markdown-fil.

#### Analys av Python-implementeringen

Det här exemplet använder en anpassad funktion, `select_targets`, för att implementera den villkorliga logiken. Funktionen skickas till `add_multi_selection_edge_group` och styr arbetsflödet utifrån fältet `review_result` i granskarens resultat.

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

Anpassade exekverare som `to_reviewer_result` används för att tolka agenternas JSON-utdata och omvandla dem till starkt typade objekt som urvalsfunktionen kan granska.

#### Analys av .NET-implementeringen (C\#)

I .NET använder skribenten en Grounding with Bing Search-anslutning för projektet. Granskarens strukturerade svar blir ett `ReviewResult`; typade kantvillkor väljer Code Interpreter-publiceraren eller meddelandet om revidering.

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

Endast `Yes` når `publishExecutor`; `No` skickar tillbaka orsaken och utkastet för revidering. Granskningsexekveraren avvisar alla andra värden.

## Slutsats

Microsoft Agent Framework Workflow tillhandahåller en robust och flexibel grund för orkestrering av komplexa system med flera agenter. Genom att utnyttja dess grafbaserade arkitektur och kärnkomponenter kan utvecklare utforma och implementera avancerade arbetsflöden i både Python och .NET. Oavsett om applikationen kräver enkel sekventiell bearbetning, parallell körning eller dynamisk villkorslogik erbjuder ramverket verktygen för att bygga kraftfulla, skalbara och typsäkra AI-drivna lösningar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->