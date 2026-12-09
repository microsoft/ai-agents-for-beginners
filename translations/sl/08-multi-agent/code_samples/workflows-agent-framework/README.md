# Izdelava aplikacij z več agenti z Microsoft Agent Framework Workflow

V tej vadnici boste spoznali in izdelali aplikacije z več agenti z uporabo Microsoft Agent Framework. Raziskali bomo temeljne koncepte sistemov z več agenti, podrobneje spoznali arhitekturo komponente Workflow ter si ogledali praktične primere različnih vzorcev poteka dela v Pythonu in .NET.

### Predpogoji za Microsoft Foundry za pogojni potek dela

Pogojni potek dela iz lekcije 8 zahteva projekt Foundry z uvedbo, ki podpira Responses API, strukturirani izhod in vgrajena orodja v vzorcu. Zahteva tudi plačljiv **Grounding with Bing Search** vir, povezan s projektom. Prijavljena identiteta potrebuje vlogo **Foundry User** v projektu in dovoljenje za uporabo povezave Bing. Za ustvarjanje ali spreminjanje povezave prosite skrbnika projekta z vlogo **Foundry Project Manager** . Upoštevajte navodila v razdelku [Nastavitev tečaja](../../../00-course-setup/README.md) za prijavo v Azure in nastavitev povezave.

## 1\. Razumevanje sistemov z več agenti

Agent UI je sistem, ki presega zmožnosti običajnega velikega jezikovnega modela (LLM). Zaznava lahko svoje okolje, sprejema odločitve in izvaja dejanja za doseganje določenih ciljev. Sistem z več agenti vključuje več agentov, ki sodelujejo pri reševanju problema, ki bi ga en sam agent težko ali sploh ne bi mogel rešiti.

### Pogosti scenariji uporabe

  * **Reševanje zapletenih problemov**: Razčlenitev obsežnega opravila ((npr. načrtovanje dogodka za celotno podjetje)) na manjša podopravila, ki jih izvajajo specializirani agenti ((npr. agent za proračun, agent za logistiko, agent za trženje)).
  * **Navidezni pomočniki**: Glavni agent pomočnika, ki druga specializirana agenta pooblasti za opravila, kot so načrtovanje terminov, raziskovanje in rezervacije.
  * **Samodejno ustvarjanje vsebine**: Potek dela, v katerem en agent pripravi osnutek vsebine, drugi preveri njegovo točnost in ton, tretji pa ga objavi.

### Vzorci sistemov z več agenti

Sisteme z več agenti lahko organiziramo po več vzorcih, ki določajo, kako agenti medsebojno delujejo:

  * **Zaporedni**: Agenti delujejo v vnaprej določenem vrstnem redu, kot na tekočem traku. Izhod enega agenta postane vhod za naslednjega.
  * **Sočasni**: Agenti vzporedno obravnavajo različne dele opravila, njihovi rezultati pa se na koncu združijo.
  * **Pogojni**: Potek dela sledi različnim potem glede na izhod agenta, podobno kot pri stavku if-then-else.

## 2\. Arhitektura poteka dela v Microsoft Agent Framework

Sistem poteka dela v Agent Framework je napreden mehanizem za orkestracijo, namenjen upravljanju zapletenih interakcij med več agenti. Zasnovan je na arhitekturi na podlagi grafa, ki uporablja [izvedbeni model v slogu Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), pri katerem obdelava poteka v usklajenih korakih, imenovanih »superkoraki«.

### Osnovne komponente

Arhitekturo sestavljajo trije glavni deli:

1.  **Izvajalniki**: To so osnovne enote za obdelavo. V naših primerih je `Agent` vrsta izvajalnika. Vsak izvajalnik ima lahko več obravnavalnikov sporočil, ki se samodejno prikličejo glede na vrsto prejetega sporočila.
2.  **Povezave**: Določajo pot, po kateri sporočila potujejo med izvajalniki. Povezave imajo lahko pogoje, ki omogočajo dinamično usmerjanje informacij po grafu poteka dela.
3.  **Potek dela**: Ta komponenta orkestrira celoten postopek ter upravlja izvajalnike, povezave in celotni potek izvajanja. Zagotavlja pravilni vrstni red obdelave sporočil in pretaka dogodke za spremljanje delovanja.

*Diagram osnovnih komponent sistema poteka dela.*

Ta struktura omogoča izdelavo zanesljivih in prilagodljivih aplikacij z uporabo temeljnih vzorcev, kot so zaporedne verige, razpošiljanje/in zbiranje za vzporedno obdelavo ter logika switch-case za pogojne poteke.

## 3\. Praktični primeri in analiza kode

Zdaj si oglejmo, kako s tem ogrodjem implementirati različne vzorce poteka dela. Za vsak primer bomo pregledali kodo v Pythonu in .NET.

### Primer 1: Osnovni zaporedni potek dela

To je najpreprostejši vzorec, pri katerem se izhod enega agenta neposredno posreduje drugemu. V našem scenariju hotelski `FrontDesk` agent poda priporočilo za potovanje, ki ga nato pregleda agent `Concierge` .

*Diagram osnovnega poteka dela med recepcijo in\> vratarjem.*

#### Ozadje scenarija

Popotnik prosi za priporočilo v Parizu.

1.  Agent `FrontDesk` predlaga obisk muzeja Louvre; zasnovan je tako, da odgovarja na kratko.
2.  Agent `Concierge` , ki daje prednost pristnim doživetjem, prejme predlog. Pregleda priporočilo in poda povratne informacije ter predlaga bolj lokalno, manj turistično možnost.

#### Analiza implementacije v Pythonu

V primeru v Pythonu najprej določimo in ustvarimo oba agenta, vsakega s posebnimi navodili.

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

Nato se `WorkflowBuilder` uporabi za izdelavo grafa. Kot začetna točka je določen `front_desk_agent` , nato pa je ustvarjena povezava, ki poveže njegov izhod z `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Na koncu se potek dela izvede z začetnim pozivom uporabnika.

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

Agenti .NET uporabljajo isti odjemalec Responses, podprt z modelom iz projekta Microsoft Foundry. `WorkflowBuilder` usmeri priporočilo recepcije k pregledovalcu.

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

Potek dela se nato zažene s sporočilom uporabnika, rezultati pa se pretakajo nazaj.

### Primer 2: Večstopenjski zaporedni potek dela

Ta vzorec razširi osnovno zaporedje z dodatnimi agenti. Primeren je za postopke, ki zahtevajo več stopenj izboljšave ali preoblikovanja.

#### Ozadje scenarija

Uporabnik priloži sliko dnevne sobe in prosi za ponudbo pohištva.

1.  **Prodajni agent**: Prepozna kose pohištva na sliki in pripravi njihov seznam.
2.  **Cenovni agent**: Na podlagi seznama pripravi podrobno razčlenitev cen, ki vključuje cenovno ugodne, srednje drage in vrhunske možnosti.
3.  **Agent za ponudbe**: Prejme seznam s cenami in ga oblikuje v uradni dokument ponudbe v Markdownu.

*Diagram poteka dela Prodaja –\> Cena –\> Ponudba.*

#### Analiza implementacije v Pythonu

Določeni so trije agenti, vsak s svojo specializirano vlogo. Potek dela je sestavljen z uporabo `add_edge` za izdelavo verige: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Vhod je `ChatMessage` ki vsebuje besedilo in URI slike. Ogrodje posreduje izhod vsakega agenta naslednjemu v zaporedju, dokler ni ustvarjena končna ponudba.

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

#### .NET (C\#) — analiza implementacije

Primer v .NET posnema različico v Pythonu. Ustvarjeni so trije agenti (`salesAgent`, `priceAgent`, `quoteAgent`) . Zaporedno jih poveže `WorkflowBuilder` .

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

Sporočilo uporabnika je sestavljeno iz podatkov slike (v obliki bajtov) in besedilnega poziva. Metoda `InProcessExecution.RunStreamingAsync` zažene potek dela, končni izhod pa se zajame iz toka.

### Primer 3: Sočasni potek dela

Ta vzorec uporabimo, kadar lahko opravila potekajo hkrati in tako prihranimo čas. Vključuje »razpošiljanje« več agentom in »zbiranje« rezultatov.

#### Ozadje scenarija

Uporabnik prosi za načrtovanje potovanja v Seattle.

1.  **Razpošiljevalnik (Razpošiljanje)**: Zahteva uporabnika se hkrati pošlje dvema agentoma.
2.  **Raziskovalni agent**: Razišče znamenitosti, vreme in ključne vidike potovanja v Seattle decembra.
3.  **Agent za načrtovanje**: Samostojno pripravi podroben načrt potovanja po dnevih.
4.  **Združevalnik (Zbiranje)**: Izhoda raziskovalca in načrtovalca se zbereta in skupaj predstavita kot končni rezultat.

*Diagram sočasnega poteka dela z raziskovalcem in načrtovalcem.*

#### Analiza implementacije v Pythonu

Beležnica uporablja `InputDispatcher` izvajalnik za pošiljanje iste zahteve obema agentoma. `WorkflowBuilder` Nato to sporočilo razpošlje in oba agenta določi kot izhodna izvajalnika:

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

Oba agenta neodvisno prejmeta izvirno zahtevo. Načrtovalec na njeni podlagi pripravi načrt potovanja; v tem grafu ne more uporabiti odgovora raziskovalca. Izhodne dogodke poteka dela pretakajte tako, da vsak odgovor označite z njegovim `event.executor_id`; vrstni red dokončanja se lahko razlikuje, zato odgovorov ne označujte glede na njihov položaj.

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

Zaporedni graf posreduje izhod raziskovalca načrtovalcu, preden se ta zažene. Vzorec si oglejte v [primeru zaporednega poteka dela](#case-2-multi-step-sequential-workflow) .

#### .NET (C\#) — analiza implementacije

V .NET ta vzorec zahteva izrecnejšo definicijo. Ustvarita se izvajalnika po meri (`ConcurrentStartExecutor` in `ConcurrentAggregationExecutor`) za obravnavo logike razpošiljanja in zbiranja.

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

Nato `WorkflowBuilder` uporabi `AddFanOutEdge` in `AddFanInBarrierEdge` za izdelavo grafa s tema izvajalnikoma po meri in agentoma.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Primer 4: Pogojni potek dela

Pogojni poteki dela uvedejo razvejano logiko, ki sistemu omogoča izbiranje različnih poti na podlagi vmesnih rezultatov.

#### Ozadje scenarija

Ta potek dela avtomatizira ustvarjanje in objavo tehnične vadnice.

1.  **Agent za tehnično evangelizacijo**: Na podlagi podane zasnove in URL-jev napiše osnutek vadnice.
2.  **Agent za pregled vsebine**: Pregleda osnutek in preveri, ali vsebuje več kot 200 besed.
3.  **Pogojna veja**:
      * **Če je odobreno (`Yes`)**: Potek dela nadaljuje do `Publisher-Agent`.
      * **Če je zavrnjeno (`No`)**: Potek dela se ustavi in poda razlog za zavrnitev.
4.  **Agent za objavo**: Če je osnutek odobren, ta agent shrani vsebino v datoteko Markdown.

#### Analiza implementacije v Pythonu

Ta primer uporablja funkcijo po meri, `select_targets`za implementacijo pogojne logike. Ta funkcija se posreduje `add_multi_selection_edge_group` in usmerja potek dela glede na polje `review_result` iz izhoda pregledovalca.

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

Za razčlenitev izhoda JSON agentov in pretvorbo v strogo tipizirane objekte, ki jih izbirna funkcija lahko preveri, se uporabljajo izvajalniki po meri, kot je `to_reviewer_result` .

#### .NET (C\#) — analiza implementacije

V .NET osnutek pripravi agent, ki uporablja povezavo Grounding with Bing Search v projektu. Strukturirani odgovor pregledovalca postane `ReviewResult`; tipizirani pogoji povezav izberejo založnika Code Interpreter ali obvestilo o popravku.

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

Samo `Yes` doseže `publishExecutor`; `No` pošlje razlog in osnutek nazaj v popravek. Pregledovalni izvajalnik zavrne vse druge vrednosti.

## Sklep

Microsoft Agent Framework Workflow zagotavlja zanesljivo in prilagodljivo osnovo za orkestracijo zapletenih sistemov z več agenti. Z uporabo njegove arhitekture na podlagi grafov in osnovnih komponent lahko razvijalci načrtujejo in implementirajo napredne poteke dela v Pythonu in .NET. Ne glede na to, ali vaša aplikacija potrebuje preprosto zaporedno obdelavo, vzporedno izvajanje ali dinamično pogojno logiko, ogrodje ponuja orodja za izdelavo zmogljivih, prilagodljivih in tipsko varnih rešitev, ki jih poganja umetna inteligenca.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->