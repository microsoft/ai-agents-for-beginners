# Multi-agenttoepassingen bouwen met Microsoft Agent Framework Workflow

Deze zelfstudie begeleidt je bij het begrijpen en bouwen van multi-agenttoepassingen met Microsoft Agent Framework. We verkennen de kernconcepten van multi-agentsystemen, bekijken de architectuur van de Workflow-component van het framework en lopen praktische voorbeelden door in zowel Python als .NET voor verschillende workflowpatronen.

### Vereisten voor Microsoft Foundry voor de conditionele workflow

De conditionele workflow van les 8 vereist een Foundry-project met een implementatie die de Responses API, gestructureerde uitvoer en de ingebouwde hulpprogramma's van het voorbeeld ondersteunt. Ook is een betaalde resource **Grounding with Bing Search** vereist die met het project is verbonden. De aangemelde identiteit heeft **Foundry User**-machtigingen voor het project nodig en moet de Bing-verbinding mogen gebruiken. Vraag een projectbeheerder met de rol **Foundry Project Manager** om de verbinding te maken of te wijzigen. Volg [Course Setup](../../../00-course-setup/README.md) voor het aanmelden bij Azure en het instellen van de verbinding.

## 1\. Inzicht in multi-agentsystemen

Een AI-agent is een systeem dat meer kan dan een standaard Large Language Model (LLM). Het kan zijn omgeving waarnemen, beslissingen nemen en acties uitvoeren om specifieke doelen te bereiken. Een multi-agentsysteem bestaat uit meerdere van zulke agents die samenwerken om een probleem op te lossen dat voor één agent alleen moeilijk of onmogelijk zou zijn.

### Veelvoorkomende toepassingsscenario's

  * **Complexe probleemoplossing**: Een grote taak (bijvoorbeeld het plannen van een bedrijfsevenement) opsplitsen in kleinere deeltaken die worden uitgevoerd door gespecialiseerde agents (bijvoorbeeld een budgetagent, een logistieke agent en een marketingagent).
  * **Virtuele assistenten**: Een primaire assistent-agent delegeert taken zoals plannen, onderzoek en reserveringen aan andere gespecialiseerde agents.
  * **Geautomatiseerde contentcreatie**: Een workflow waarin één agent content opstelt, een andere de nauwkeurigheid en toon ervan controleert en een derde deze publiceert.

### Multi-agentpatronen

Multi-agentsystemen kunnen volgens verschillende patronen worden georganiseerd, die bepalen hoe de agents met elkaar samenwerken:

  * **Sequentieel**: Agents werken in een vooraf bepaalde volgorde, zoals aan een lopende band. De uitvoer van de ene agent wordt de invoer voor de volgende.
  * **Gelijktijdig**: Agents werken parallel aan verschillende onderdelen van een taak en hun resultaten worden aan het einde samengevoegd.
  * **Conditioneel**: De workflow volgt verschillende paden op basis van de uitvoer van een agent, vergelijkbaar met een if-then-else-instructie.

## 2\. De Workflow-architectuur van Microsoft Agent Framework

Het workflowsysteem van Agent Framework is een geavanceerde orkestratie-engine die is ontworpen om complexe interacties tussen meerdere agents te beheren. Het is gebouwd op een grafiekgebaseerde architectuur die gebruikmaakt van een [uitvoeringsmodel in Pregel-stijl](https://kowshik.github.io/JPregel/pregel_paper.pdf), waarin de verwerking plaatsvindt in gesynchroniseerde stappen die 'supersteps' worden genoemd.

### Kerncomponenten

De architectuur bestaat uit drie hoofdonderdelen:

1.  **Executors**: Dit zijn de fundamentele verwerkingseenheden. In onze voorbeelden is een `Agent` een type executor. Elke executor kan meerdere berichtafhandelaars hebben die automatisch worden aangeroepen op basis van het type bericht dat is ontvangen.
2.  **Edges**: Deze bepalen het pad dat berichten tussen executors volgen. Edges kunnen voorwaarden hebben, waardoor informatie dynamisch door de workflowgrafiek kan worden gerouteerd.
3.  **Workflow**: Deze component orkestreert het volledige proces en beheert de executors, edges en de algehele uitvoeringsstroom. De component zorgt ervoor dat berichten in de juiste volgorde worden verwerkt en streamt gebeurtenissen voor observatie.

*Een diagram met de kerncomponenten van het workflowsysteem.*

Deze structuur maakt het mogelijk robuuste en schaalbare toepassingen te bouwen met fundamentele patronen zoals sequentiële ketens, fan-out/fan-in voor parallelle verwerking en switch-case-logica voor conditionele stromen.

## 3\. Praktische voorbeelden en codeanalyse

Laten we nu bekijken hoe je met het framework verschillende workflowpatronen implementeert. Voor elk voorbeeld bekijken we zowel Python- als .NET-code.

### Geval 1: Eenvoudige sequentiële workflow

Dit is het eenvoudigste patroon, waarbij de uitvoer van de ene agent rechtstreeks wordt doorgegeven aan een andere. Ons scenario betreft een hotel-`FrontDesk`-agent die een reisaanbeveling doet, die vervolgens wordt beoordeeld door een `Concierge`-agent.

*Diagram van de eenvoudige FrontDesk -\> Concierge-workflow.*

#### Achtergrond van het scenario

Een reiziger vraagt om een aanbeveling in Parijs.

1.  De `FrontDesk`-agent, die is ontworpen om beknopt te zijn, stelt voor het Louvre te bezoeken.
2.  De `Concierge`-agent, die authentieke ervaringen vooropstelt, ontvangt deze suggestie. De agent beoordeelt de aanbeveling en geeft feedback, met als suggestie een lokaler, minder toeristisch alternatief.

#### Analyse van de Python-implementatie

In het Python-voorbeeld definiëren en maken we eerst de twee agents, elk met specifieke instructies.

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

Vervolgens wordt de `WorkflowBuilder` gebruikt om de grafiek samen te stellen. De `front_desk_agent` wordt ingesteld als beginpunt en er wordt een edge gemaakt om de uitvoer ervan met de `reviewer_agent` te verbinden.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Tot slot wordt de workflow uitgevoerd met de eerste gebruikersprompt.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Analyse van de .NET-implementatie (C\#)

De .NET-implementatie volgt een vergelijkbare logica. Eerst worden constanten gedefinieerd voor de namen en instructies van de agents.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

De .NET-agents delen een modelgestuurde Responses-client van het Microsoft Foundry-project. `WorkflowBuilder` routeert de aanbeveling van de receptie naar de beoordelaar.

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

Vervolgens wordt de workflow uitgevoerd met het bericht van de gebruiker en worden de resultaten gestreamd.

### Geval 2: Sequentiële workflow met meerdere stappen

Dit patroon breidt de eenvoudige reeks uit met meer agents. Het is ideaal voor processen waarvoor meerdere verfijnings- of transformatiestappen nodig zijn.

#### Achtergrond van het scenario

Een gebruiker geeft een afbeelding van een woonkamer en vraagt om een offerte voor meubels.

1.  **Sales-Agent**: Identificeert de meubelstukken op de afbeelding en maakt een lijst.
2.  **Price-Agent**: Neemt de lijst met artikelen en geeft een gedetailleerd prijsoverzicht, met opties voor een beperkt, gemiddeld en hoog budget.
3.  **Quote-Agent**: Ontvangt de geprijsde lijst en zet deze om in een formeel offertedocument in Markdown.

*Diagram van de Sales -\> Price -\> Quote-workflow.*

#### Analyse van de Python-implementatie

Er worden drie agents gedefinieerd, elk met een gespecialiseerde rol. De workflow wordt opgebouwd met `add_edge` om een keten te maken: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

De invoer is een `ChatMessage` met zowel tekst als de URI van de afbeelding. Het framework geeft de uitvoer van elke agent door aan de volgende in de reeks, totdat de uiteindelijke offerte is gegenereerd.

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

#### Analyse van de .NET-implementatie (C\#)

Het .NET-voorbeeld komt overeen met de Python-versie. Er worden drie agents (`salesAgent`, `priceAgent`, `quoteAgent`) gemaakt. De `WorkflowBuilder` verbindt ze in een sequentiële reeks.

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

Het bericht van de gebruiker wordt samengesteld met zowel de afbeeldingsgegevens (als bytes) als de tekstprompt. De methode `InProcessExecution.RunStreamingAsync` start de workflow en de uiteindelijke uitvoer wordt uit de stream vastgelegd.

### Geval 3: Gelijktijdige workflow

Dit patroon wordt gebruikt wanneer taken gelijktijdig kunnen worden uitgevoerd om tijd te besparen. Het omvat een 'fan-out' naar meerdere agents en een 'fan-in' om de resultaten samen te voegen.

#### Achtergrond van het scenario

Een gebruiker vraagt om een reis naar Seattle te plannen.

1.  **Dispatcher (fan-out)**: Het verzoek van de gebruiker wordt gelijktijdig naar twee agents gestuurd.
2.  **Researcher-Agent**: Onderzoekt bezienswaardigheden, het weer en belangrijke aandachtspunten voor een reis naar Seattle in december.
3.  **Plan-Agent**: Maakt zelfstandig een gedetailleerd reisschema per dag.
4.  **Aggregator (fan-in)**: De uitvoer van zowel de onderzoeker als de planner wordt verzameld en samen als eindresultaat gepresenteerd.

*Diagram van de gelijktijdige workflow van Researcher en Planner.*

#### Analyse van de Python-implementatie

Het notebook gebruikt een `InputDispatcher`-executor om hetzelfde verzoek naar beide agents te sturen. `WorkflowBuilder` stuurt dat bericht vervolgens uit naar beide agents en wijst ze aan als uitvoer-executors:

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

Beide agents ontvangen het oorspronkelijke verzoek onafhankelijk van elkaar. De planner maakt op basis van dat verzoek een reisschema; in deze grafiek kan de planner het antwoord van de onderzoeker niet gebruiken. Stream de uitvoergebeurtenissen van de workflow om elk antwoord met zijn `event.executor_id` te labelen; de volgorde waarin ze worden voltooid kan variëren, dus ken geen betekenis toe op basis van de positie van het antwoord.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Als de planner de bevindingen van de onderzoeker moet gebruiken, gebruik dan een sequentiële edge in plaats van fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

De sequentiële grafiek geeft de uitvoer van de onderzoeker door aan de planner voordat de planner wordt uitgevoerd. Zie het [voorbeeld van een sequentiële workflow](#case-2-multi-step-sequential-workflow) voor dit patroon.

#### Analyse van de .NET-implementatie (C\#)

In .NET vereist dit patroon een explicietere definitie. Er worden aangepaste executors (`ConcurrentStartExecutor` en `ConcurrentAggregationExecutor`) gemaakt om de fan-out- en fan-in-logica af te handelen.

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

De `WorkflowBuilder` gebruikt vervolgens `AddFanOutEdge` en `AddFanInBarrierEdge` om de grafiek samen te stellen met deze aangepaste executors en de agents.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Geval 4: Conditionele workflow

Conditionele workflows introduceren vertakkingslogica, waardoor het systeem verschillende paden kan volgen op basis van tussenresultaten.

#### Achtergrond van het scenario

Deze workflow automatiseert het maken en publiceren van een technische zelfstudie.

1.  **Evangelist-Agent**: Schrijft een concept van de zelfstudie op basis van een gegeven overzicht en URL's.
2.  **ContentReviewer-Agent**: Beoordeelt het concept en controleert of het meer dan 200 woorden bevat.
3.  **Conditionele vertakking**:
      * **Bij goedkeuring (`Yes`)**: De workflow gaat verder naar de `Publisher-Agent`.
      * **Bij afwijzing (`No`)**: De workflow stopt en geeft de reden voor de afwijzing als uitvoer.
4.  **Publisher-Agent**: Als het concept wordt goedgekeurd, slaat deze agent de content op in een Markdown-bestand.

#### Analyse van de Python-implementatie

Dit voorbeeld gebruikt een aangepaste functie, `select_targets`, om de conditionele logica te implementeren. Deze functie wordt doorgegeven aan `add_multi_selection_edge_group` en stuurt de workflow op basis van het veld `review_result` uit de uitvoer van de beoordelaar.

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

Aangepaste executors zoals `to_reviewer_result` worden gebruikt om de JSON-uitvoer van de agents te parseren en om te zetten in sterk getypeerde objecten die de selectiefunctie kan controleren.

#### Analyse van de .NET-implementatie (C\#)

In .NET gebruikt de opsteller een Grounding with Bing Search-verbinding van het project. Het gestructureerde antwoord van de beoordelaar wordt een `ReviewResult`; getypeerde edgevoorwaarden selecteren de Code Interpreter-publicist of het revisiebericht.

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

Alleen `Yes` bereikt `publishExecutor`; `No` stuurt de reden en het concept terug voor revisie. De beoordelaar-executor wijst elke andere waarde af.

## Conclusie

Microsoft Agent Framework Workflow biedt een robuuste en flexibele basis voor het orkestreren van complexe multi-agentsystemen. Door gebruik te maken van de grafiekgebaseerde architectuur en kerncomponenten kunnen ontwikkelaars geavanceerde workflows ontwerpen en implementeren in zowel Python als .NET. Of je toepassing nu eenvoudige sequentiële verwerking, parallelle uitvoering of dynamische conditionele logica vereist, het framework biedt de hulpmiddelen om krachtige, schaalbare en typeveilige AI-oplossingen te bouwen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->