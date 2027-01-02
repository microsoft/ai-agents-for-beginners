# Multi-agenttoepassingen bouwen met Microsoft Agent Framework Workflow

Deze handleiding laat je kennismaken met het bouwen van multi-agenttoepassingen met Microsoft Agent Framework. We verkennen de basisconcepten van multi-agentsystemen, duiken in de architectuur van de Workflow-component van het framework en bekijken praktische voorbeelden in zowel Python als .NET voor verschillende workflowpatronen.

### Vereisten voor Microsoft Foundry voor de conditionele workflow

Voor de conditionele workflow in les 8 is een Foundry-project nodig met een implementatie die de Responses API, gestructureerde uitvoer en de ingebouwde tools van het voorbeeld ondersteunt. Ook is een betaalde **Grounding with Bing Search** resource vereist die met het project is verbonden. De aangemelde identiteit moet de rol **Foundry User** hebben in het project en toestemming hebben om de Bing-verbinding te gebruiken. Vraag een projectbeheerder met de rol **Foundry Project Manager** om de verbinding te maken of te wijzigen. Volg [Cursusinstellingen](../../../00-course-setup/README.md) voor aanmelding bij Azure en het instellen van de verbinding.

## 1\. Inzicht in multi-agentsystemen

Een AI-agent is een systeem dat meer kan dan een standaard groot taalmodel (LLM). Het kan zijn omgeving waarnemen, beslissingen nemen en acties uitvoeren om specifieke doelen te bereiken. Een multi-agentsysteem bestaat uit meerdere van zulke agents die samenwerken om een probleem op te lossen dat voor één agent alleen moeilijk of onmogelijk zou zijn.

### Veelvoorkomende toepassingsscenario's

  * **Complexe problemen oplossen**: Een grote taak opsplitsen (bijvoorbeeld het plannen van een bedrijfsevenement) in kleinere subtaken die door gespecialiseerde agents worden uitgevoerd (bijvoorbeeld een budgetagent, een logistieke agent en een marketingagent).
  * **Virtuele assistenten**: Een primaire assistent-agent delegeert taken als plannen, onderzoek en reserveringen aan andere gespecialiseerde agents.
  * **Geautomatiseerde contentcreatie**: Een workflow waarin één agent content opstelt, een andere deze controleert op nauwkeurigheid en toon, en een derde de content publiceert.

### Multi-agentpatronen

Multi-agentsystemen kunnen volgens verschillende patronen worden georganiseerd, die bepalen hoe ze met elkaar communiceren:

  * **Sequentieel**: Agents werken in een vooraf bepaalde volgorde, zoals aan een assemblagelijn. De uitvoer van de ene agent wordt de invoer voor de volgende.
  * **Gelijktijdig**: Agents werken parallel aan verschillende onderdelen van een taak en hun resultaten worden aan het einde samengevoegd.
  * **Conditioneel**: De workflow volgt verschillende paden op basis van de uitvoer van een agent, vergelijkbaar met een if-then-else-instructie.

## 2\. De workflowarchitectuur van Microsoft Agent Framework

Het workflowsysteem van Agent Framework is een geavanceerde orkestratie-engine die complexe interacties tussen meerdere agents beheert. Het is gebaseerd op een grafiekarchitectuur die gebruikmaakt van een [uitvoeringsmodel in Pregel-stijl](https://kowshik.github.io/JPregel/pregel_paper.pdf), waarbij de verwerking plaatsvindt in gesynchroniseerde stappen die 'supersteps' worden genoemd.

### Kerncomponenten

De architectuur bestaat uit drie hoofdonderdelen:

1.  **Executors**: Dit zijn de fundamentele verwerkingseenheden. In onze voorbeelden is een `Agent` een type executor. Elke executor kan meerdere berichtafhandelaars hebben die automatisch worden aangeroepen op basis van het type bericht dat wordt ontvangen.
2.  **Edges**: Deze bepalen het pad dat berichten tussen executors afleggen. Edges kunnen voorwaarden hebben, zodat informatie dynamisch door de workflowgrafiek kan worden gerouteerd.
3.  **Workflow**: Deze component orkestreert het hele proces en beheert de executors, edges en de algehele uitvoeringsstroom. De component zorgt ervoor dat berichten in de juiste volgorde worden verwerkt en streamt gebeurtenissen voor observatie.

*Een diagram met de kerncomponenten van het workflowsysteem.*

Met deze structuur kun je robuuste en schaalbare toepassingen bouwen met basispatronen zoals sequentiële ketens, fan-out/en fan-in voor parallelle verwerking, en switch-case-logica voor conditionele stromen.

## 3\. Praktische voorbeelden en codeanalyse

Laten we nu bekijken hoe je met het framework verschillende workflowpatronen implementeert. Voor elk voorbeeld bekijken we zowel Python- als .NET-code.

### Casus 1: eenvoudige sequentiële workflow

Dit is het eenvoudigste patroon: de uitvoer van de ene agent wordt rechtstreeks doorgegeven aan een andere. In ons scenario geeft een hotel `FrontDesk` agent een reisaanbeveling, die vervolgens wordt beoordeeld door een `Concierge` agent.

*Diagram van de eenvoudige FrontDesk-\> Concierge-workflow.*

#### Achtergrond van het scenario

Een reiziger vraagt om een aanbeveling in Parijs.

1.  De `FrontDesk` agent, die is ontworpen om beknopt te zijn, stelt een bezoek aan het Louvre voor.
2.  De `Concierge` agent, die authentieke ervaringen belangrijk vindt, ontvangt deze suggestie. De agent beoordeelt de aanbeveling en geeft feedback, met het voorstel voor een lokaler alternatief dat minder op toeristen is gericht.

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

Vervolgens wordt de `WorkflowBuilder` gebruikt om de grafiek samen te stellen. De `front_desk_agent` start de workflow en geeft het antwoord door aan de `reviewer_agent`. Het antwoord van de beoordelaar is de uitvoer van de workflow.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Ten slotte wordt de workflow uitgevoerd met de oorspronkelijke gebruikersprompt.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) analyse van de implementatie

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

De .NET-agents delen een Responses-client die gebruikmaakt van een model uit het Microsoft Foundry-project. `WorkflowBuilder` stuurt de aanbeveling van de frontdesk door naar de beoordelaar.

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

Vervolgens wordt de workflow uitgevoerd met het bericht van de gebruiker en worden de resultaten teruggestreamd.

### Casus 2: sequentiële workflow met meerdere stappen

Dit patroon breidt de eenvoudige sequentie uit met meer agents. Het is ideaal voor processen die meerdere fasen van verfijning of transformatie vereisen.

#### Achtergrond van het scenario

Een gebruiker vraagt om een offerte voor meubels op basis van een beschrijving of afbeelding van een woonkamer.

1.  **Sales-Agent**: Identificeert de meubelstukken en stelt een lijst samen.
2.  **Price-Agent**: Neemt de lijst met artikelen en geeft een gedetailleerde prijsopgave, met budget-, middenklasse- en premiumopties.
3.  **Quote-Agent**: Ontvangt de lijst met prijzen en maakt er een formeel offertedocument in Markdown van.

*Diagram van de Sales-\> Price-\> Quote-workflow.*

#### Analyse van de Python-implementatie

Er worden drie agents gedefinieerd, elk met een gespecialiseerde rol. De workflow wordt samengesteld met `add_edge` om een keten te maken: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

De invoer is een tekstuele beschrijving van de kamer. Elke agent geeft zijn antwoord door aan de volgende agent. Het antwoord van de offerte-agent is de uitvoer van de workflow.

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

#### .NET (C\#) analyse van de implementatie

Het .NET-voorbeeld weerspiegelt de Python-versie. Er worden drie agents (`salesAgent`, `priceAgent`, `quoteAgent`) gemaakt. De `WorkflowBuilder` verbindt ze in een sequentiële keten.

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

Het bericht van de gebruiker wordt samengesteld met zowel de afbeeldingsgegevens (als bytes) als de tekstprompt. De `InProcessExecution.RunStreamingAsync` methode start de workflow en de uiteindelijke uitvoer wordt uit de stream opgehaald.

### Casus 3: gelijktijdige workflow

Dit patroon wordt gebruikt wanneer taken gelijktijdig kunnen worden uitgevoerd om tijd te besparen. Het bestaat uit een 'fan-out' naar meerdere agents en een 'fan-in' om de resultaten samen te voegen.

#### Achtergrond van het scenario

Een gebruiker vraagt om een reis naar Seattle te plannen.

1.  **Dispatcher (Fan-out)**: Het verzoek van de gebruiker wordt tegelijkertijd naar twee agents gestuurd.
2.  **Researcher-Agent**: Onderzoekt bezienswaardigheden, het weer en belangrijke aandachtspunten voor een reis naar Seattle in december.
3.  **Plan-Agent**: Stelt zelfstandig een gedetailleerd reisschema per dag op.
4.  **Aggregator (Fan-in)**: De uitvoer van zowel de onderzoeker als de planner wordt verzameld en samen als eindresultaat gepresenteerd.

*Diagram van de gelijktijdige workflow van de Researcher en de Planner.*

#### Analyse van de Python-implementatie

Het notebook gebruikt een `InputDispatcher` executor om hetzelfde verzoek naar beide agents te sturen. `WorkflowBuilder` die dat bericht vervolgens naar beide agents verspreidt en ze allebei als uitvoer-executors aanwijst:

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

Beide agents ontvangen onafhankelijk van elkaar het oorspronkelijke verzoek. De planner maakt op basis van dat verzoek een reisschema; in deze grafiek kan de planner het antwoord van de onderzoeker niet gebruiken. Stream de uitvoergebeurtenissen van de workflow om elk antwoord te voorzien van het label `event.executor_id`; de volgorde van voltooiing kan variëren, dus ken geen betekenis toe op basis van de positie van het antwoord.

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

#### .NET (C\#) analyse van de implementatie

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

### Casus 4: conditionele workflow

Conditionele workflows introduceren vertakkingslogica, zodat het systeem verschillende paden kan volgen op basis van tussentijdse resultaten.

#### Achtergrond van het scenario

Deze workflow automatiseert het maken en publiceren van een technische handleiding.

1.  **Evangelist-Agent**: Schrijft een conceptversie van de handleiding op basis van een gegeven outline en URL's.
2.  **ContentReviewer-Agent**: Beoordeelt het concept. De agent controleert of het aantal woorden hoger is dan 200.
3.  **Conditionele vertakking**:
      * **Bij goedkeuring (`Yes`)**: gaat de workflow verder naar de `Publisher-Agent`.
      * **Bij afkeuring (`No`)**: stopt de workflow en wordt de reden voor afkeuring weergegeven.
4.  **Publisher-Agent**: Als het concept wordt goedgekeurd, slaat deze agent de content op in een Markdown-bestand.

#### Analyse van de Python-implementatie

In dit voorbeeld wordt een aangepaste functie gebruikt, `select_targets`, om de conditionele logica te implementeren. Deze functie wordt doorgegeven aan `add_multi_selection_edge_group` en stuurt de workflow aan op basis van het `review_result` veld in de uitvoer van de beoordelaar.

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

Aangepaste executors zoals `to_reviewer_result` worden gebruikt om de JSON-uitvoer van de agents te parseren en om te zetten in sterk getypeerde objecten die de selectiefunctie kan inspecteren.

#### .NET (C\#) analyse van de implementatie

In .NET gebruikt de opsteller een Grounding with Bing Search-verbinding van het project. De gestructureerde respons van de beoordelaar wordt een `ReviewResult`; getypeerde edge-voorwaarden kiezen de Code Interpreter-publisher of de melding met het verzoek om revisie.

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

Alleen `Yes` bereikt `publishExecutor`; `No` stuurt de reden en het concept terug voor revisie. De review-executor wijst elke andere waarde af.

## Conclusie

Microsoft Agent Framework Workflow biedt een robuuste en flexibele basis voor het orkestreren van complexe multi-agentsystemen. Met de grafiekarchitectuur en kerncomponenten kunnen ontwikkelaars geavanceerde workflows ontwerpen en implementeren in zowel Python als .NET. Of je toepassing nu eenvoudige sequentiële verwerking, parallelle uitvoering of dynamische conditionele logica vereist, het framework biedt de hulpmiddelen om krachtige, schaalbare en typeveilige AI-oplossingen te bouwen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->