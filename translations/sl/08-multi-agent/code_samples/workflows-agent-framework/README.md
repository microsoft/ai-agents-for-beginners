# Ustvarjanje večagentnih aplikacij z Microsoft Agent Framework Workflow

Ta vadnica vas bo vodila skozi razumevanje in ustvarjanje večagentnih aplikacij z uporabo Microsoft Agent Framework. Raziskali bomo temeljne koncepte večagentnih sistemov, se poglobili v arhitekturo komponente Workflow ogrodja ter si ogledali praktične primere v Pythonu in .NET za različne vzorce potekov dela.

### Predpogoji za Microsoft Foundry za pogojni potek dela

Pogojni potek dela iz 8. lekcije zahteva projekt Foundry z uvedbo, ki podpira Responses API, strukturirani izhod in vgrajena orodja v vzorcu. Zahteva tudi plačljiv vir **Grounding with Bing Search** povezan s projektom. Prijavljena identiteta mora imeti v projektu vlogo **Foundry User** in dovoljenje za uporabo povezave Bing. Za ustvarjanje ali spreminjanje povezave prosite skrbnika projekta z vlogo **Foundry Project Manager** . Upoštevajte navodila v razdelku [Nastavitev tečaja](../../../00-course-setup/README.md) za prijavo v Azure in nastavitev povezave.

## 1\. Razumevanje večagentnih sistemov

Agent umetne inteligence je sistem, ki zmore več kot običajni veliki jezikovni model (LLM). Zaznava lahko svoje okolje, sprejema odločitve in izvaja dejanja za doseganje določenih ciljev. Večagentni sistem vključuje več takih agentov, ki sodelujejo pri reševanju problema, ki bi ga en sam agent težko ali sploh ne bi mogel rešiti.

### Pogosti scenariji uporabe

  * **Reševanje kompleksnih problemov**: Razdelitev obsežne naloge (npr. načrtovanja dogodka za celotno podjetje) na manjše podnaloge, ki jih izvajajo specializirani agenti (npr. agent za proračun, agent za logistiko, agent za trženje).
  * **Navidezni pomočniki**: Glavni agent pomočnika delegira naloge, kot so načrtovanje, raziskovanje in rezervacije, drugim specializiranim agentom.
  * **Samodejno ustvarjanje vsebin**: Potek dela, v katerem en agent pripravi osnutek vsebine, drugi preveri njeno točnost in ton, tretji pa jo objavi.

### Vzorci večagentnih sistemov

Večagentne sisteme je mogoče organizirati po več vzorcih, ki določajo način njihovega medsebojnega delovanja:

  * **Zaporedni**: Agenti delujejo v vnaprej določenem vrstnem redu, kot na tekočem traku. Izhod enega agenta postane vhod naslednjega.
  * **Sočasni**: Agenti vzporedno obdelujejo različne dele naloge, njihovi rezultati pa se združijo na koncu.
  * **Pogojni**: Potek dela ubere različne poti glede na izhod agenta, podobno kot pri stavku if-then-else.

## 2\. Arhitektura Workflow ogrodja Microsoft Agent Framework

Sistem potekov dela ogrodja Agent Framework je napreden mehanizem za orkestracijo, zasnovan za upravljanje kompleksnih interakcij med več agenti. Temelji na arhitekturi grafov, ki uporablja [izvedbeni model v slogu Pregla](https://kowshik.github.io/JPregel/pregel_paper.pdf), pri katerem obdelava poteka v sinhroniziranih korakih, imenovanih »superkoraki«.

### Osnovne komponente

Arhitekturo sestavljajo trije glavni deli:

1.  **Izvajalniki**: To so temeljne enote za obdelavo. V naših primerih je `Agent` vrsta izvajalnika. Vsak izvajalnik lahko ima več obravnavalnikov sporočil, ki se samodejno prikličejo glede na vrsto prejetega sporočila.
2.  **Povezave**: Določajo pot, po kateri sporočila potujejo med izvajalniki. Povezave imajo lahko pogoje, ki omogočajo dinamično usmerjanje informacij po grafu poteka dela.
3.  **Potek dela**: Ta komponenta orkestrira celoten proces ter upravlja izvajalnike, povezave in celoten tok izvajanja. Zagotavlja, da se sporočila obdelajo v pravilnem vrstnem redu, in oddaja dogodke za opazljivost.

*Diagram osnovnih komponent sistema poteka dela.*

Ta struktura omogoča ustvarjanje zanesljivih in razširljivih aplikacij z uporabo temeljnih vzorcev, kot so zaporedne verige, razpošiljanje/in združevanje za vzporedno obdelavo ter logika switch-case za pogojne tokove.

## 3\. Praktični primeri in analiza kode

Zdaj si oglejmo, kako z ogrodjem implementirati različne vzorce potekov dela. Za vsak primer bomo pregledali kodo v Pythonu in .NET.

### Primer 1: Osnovni zaporedni potek dela

To je najpreprostejši vzorec, pri katerem se izhod enega agenta neposredno posreduje drugemu. V našem scenariju hotelski `FrontDesk` agent pripravi priporočilo za potovanje, ki ga nato pregleda agent `Concierge` .

*Diagram osnovnega poteka dela FrontDesk -\> Concierge.*

#### Ozadje scenarija

Popotnik prosi za priporočilo v Parizu.

1.  Agent `FrontDesk` , zasnovan za jedrnatost, predlaga obisk muzeja Louvre.
2.  Agent `Concierge` , ki daje prednost pristnim doživetjem, prejme ta predlog. Pregleda priporočilo in poda povratne informacije ter predlaga bolj lokalno in manj turistično alternativo.

#### Analiza implementacije v Pythonu

V primeru za Python najprej določimo in ustvarimo oba agenta, vsakega s posebnimi navodili.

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

Nato za izdelavo grafa uporabimo `WorkflowBuilder` . `front_desk_agent` zažene potek dela in posreduje svoj odgovor agentu `reviewer_agent`. Odgovor pregledovalca je izhod poteka dela.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Na koncu se potek dela izvede z začetnim uporabniškim pozivom.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) — analiza implementacije

Implementacija v .NET sledi zelo podobni logiki. Najprej določimo konstante za imena agentov in njihova navodila.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Agenti .NET si delijo odjemalca Responses, ki uporablja model iz projekta Microsoft Foundry. `WorkflowBuilder` usmeri priporočilo agenta FrontDesk k pregledovalcu.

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

Potek dela se nato zažene z uporabnikovim sporočilom, rezultati pa se pretakajo nazaj.

### Primer 2: Večstopenjski zaporedni potek dela

Ta vzorec razširi osnovno zaporedje in vanj vključi več agentov. Idealen je za procese, ki zahtevajo več stopenj izboljševanja ali pretvorbe.

#### Ozadje scenarija

Uporabnik na podlagi opisa ali slike dnevne sobe prosi za ponudbo pohištva.

1.  **Sales-Agent**: Prepozna kose pohištva in pripravi seznam.
2.  **Price-Agent**: Na podlagi seznama kosov pripravi podrobno razčlenitev cen, vključno z ugodnimi, srednjimi in premijskimi možnostmi.
3.  **Quote-Agent**: Prejme cenovni seznam in ga oblikuje kot uradno ponudbo v Markdownu.

*Diagram poteka dela Sales -\> Price -\> Quote.*

#### Analiza implementacije v Pythonu

Določeni so trije agenti, vsak s specializirano vlogo. Potek dela je sestavljen z uporabo `add_edge` za ustvarjanje verige: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Vhod je besedilni opis prostora. Vsak agent posreduje svoj odgovor naslednjemu agentu. Odgovor agenta Quote je izhod poteka dela.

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

#### .NET (C\#) — analiza implementacije

Primer za .NET posnema različico za Python. Ustvarjeni so trije agenti (`salesAgent`, `priceAgent`, `quoteAgent`) . `WorkflowBuilder` jih poveže zaporedno.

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

Uporabnikovo sporočilo je sestavljeno iz podatkov slike (v obliki bajtov) in besedilnega poziva. Metoda `InProcessExecution.RunStreamingAsync` zažene potek dela, končni izhod pa se zajame iz toka.

### Primer 3: Sočasni potek dela

Ta vzorec se uporablja, kadar je mogoče naloge izvajati hkrati in tako prihraniti čas. Vključuje »razpošiljanje« več agentom in »združevanje« njihovih rezultatov.

#### Ozadje scenarija

Uporabnik prosi za načrtovanje potovanja v Seattle.

1.  **Dispečer (Razpošiljanje)**: Uporabnikova zahteva se hkrati pošlje dvema agentoma.
2.  **Researcher-Agent**: Raziskuje znamenitosti, vreme in pomembne dejavnike za decembrsko potovanje v Seattle.
3.  **Plan-Agent**: Samostojno pripravi podroben načrt potovanja po dnevih.
4.  **Združevalnik (Združevanje)**: Izhoda raziskovalca in načrtovalca se zbereta ter skupaj predstavita kot končni rezultat.

*Diagram sočasnega poteka dela Researcher in Planner.*

#### Analiza implementacije v Pythonu

Beležnica uporablja `InputDispatcher` za pošiljanje iste zahteve obema agentoma. `WorkflowBuilder` nato to sporočilo razpošlje in oba agenta določi kot izvajalca izhodov:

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

Oba agenta neodvisno prejmeta izvirno zahtevo. Načrtovalec na njeni podlagi pripravi načrt potovanja; v tem grafu ne more uporabiti odgovora raziskovalca. Izhodne dogodke poteka dela pretakajte tako, da vsak odgovor označite z njegovim `event.executor_id`; vrstni red dokončanja se lahko razlikuje, zato pomena ne določajte glede na položaj odgovora.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Če mora načrtovalec uporabiti ugotovitve raziskovalca, namesto razpošiljanja uporabite zaporedno povezavo:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Zaporedni graf posreduje izhod raziskovalca načrtovalcu, preden se ta zažene. Oglejte si [primer zaporednega poteka dela](#case-2-multi-step-sequential-workflow) za prikaz tega vzorca.

#### .NET (C\#) — analiza implementacije

V .NET ta vzorec zahteva izrecnejšo definicijo. Ustvarijo se izvajalniki po meri (`ConcurrentStartExecutor` in `ConcurrentAggregationExecutor`) za obravnavo logike razpošiljanja in združevanja.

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

Nato `WorkflowBuilder` uporabi `AddFanOutEdge` in `AddFanInBarrierEdge` za sestavo grafa s temi izvajalniki po meri in agenti.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Primer 4: Pogojni potek dela

Pogojni poteki dela uvedejo logiko razvejanja, ki sistemu omogoča izbiro različnih poti glede na vmesne rezultate.

#### Ozadje scenarija

Ta potek dela avtomatizira ustvarjanje in objavo tehnične vadnice.

1.  **Evangelist-Agent**: Na podlagi podane strukture in URL-jev napiše osnutek vadnice.
2.  **ContentReviewer-Agent**: Pregleda osnutek. Preveri, ali ima več kot 200 besed.
3.  **Pogojna veja**:
      * **Če je odobreno (`Yes`)**: Potek dela nadaljuje do agenta `Publisher-Agent`.
      * **Če je zavrnjeno (`No`)**: Potek dela se ustavi in izpiše razlog zavrnitve.
4.  **Publisher-Agent**: Če je osnutek odobren, ta agent shrani vsebino v datoteko Markdown.

#### Analiza implementacije v Pythonu

Ta primer uporablja funkcijo po meri, `select_targets`, za implementacijo pogojne logike. Ta funkcija se posreduje `add_multi_selection_edge_group` in usmerja potek dela glede na polje `review_result` v izhodu pregledovalca.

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

Za razčlenitev izhoda JSON agentov in njegovo pretvorbo v strogo tipizirane objekte, ki jih lahko pregleda izbirna funkcija, se uporabljajo izvajalniki po meri, kot je `to_reviewer_result` .

#### .NET (C\#) — analiza implementacije

V .NET osnutek pripravi agent, ki uporablja povezavo Grounding with Bing Search v projektu. Strukturirani odgovor pregledovalca postane `ReviewResult`; pogoji tipiziranih povezav izberejo izdajatelja Code Interpreter ali obvestilo o popravkih.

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

Samo `Yes` doseže `publishExecutor`; `No` pa pošlje razlog in osnutek nazaj v popravo. Izvajalnik za pregled zavrne vse druge vrednosti.

## Zaključek

Microsoft Agent Framework Workflow zagotavlja zanesljivo in prilagodljivo osnovo za orkestracijo kompleksnih večagentnih sistemov. Z uporabo njegove arhitekture grafov in osnovnih komponent lahko razvijalci zasnujejo in implementirajo napredne poteke dela v Pythonu in .NET. Ne glede na to, ali vaša aplikacija zahteva preprosto zaporedno obdelavo, vzporedno izvajanje ali dinamično pogojno logiko, ogrodje ponuja orodja za izdelavo zmogljivih, razširljivih in tipsko varnih rešitev, ki jih poganja umetna inteligenca.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->