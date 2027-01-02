# Izrada viš agentskih aplikacija uz Microsoft Agent Framework Workflow

Ovaj će vas vodič provesti kroz razumijevanje i izradu višagentskih aplikacija pomoću okvira Microsoft Agent Framework. Istražit ćemo osnovne koncepte višagentskih sustava, proučiti arhitekturu komponente Workflow u okviru te proći kroz praktične primjere u Pythonu i .NET-u za različite obrasce tijeka rada.

### Preduvjeti za Microsoft Foundry za uvjetni tijek rada

Uvjetni tijek rada iz lekcije 8 zahtijeva projekt Foundry s implementacijom koja podržava Responses API, strukturirani izlaz i ugrađene alate iz primjera. Također je potreban plaćeni resurs **Utemeljenje pretraživanjem Bing** povezan s projektom. Prijavljeni identitet mora imati ulogu **Korisnik Foundry** u projektu i dopuštenje za korištenje veze Bing. Zatražite od administratora projekta s ulogom **Voditelj projekta Foundry** da stvori ili promijeni vezu. Slijedite upute u odjeljku [Postavljanje tečaja](../../../00-course-setup/README.md) za prijavu u Azure i postavljanje veze.

## 1\. Razumijevanje višagentskih sustava

Agent umjetne inteligencije sustav je koji nadilazi mogućnosti standardnog velikog jezičnog modela (LLM). Može opažati svoje okruženje, donositi odluke i poduzimati radnje radi postizanja određenih ciljeva. Višagentski sustav obuhvaća nekoliko takvih agenata koji surađuju u rješavanju problema koji bi jednom agentu bilo teško ili nemoguće samostalno riješiti.

### Uobičajeni scenariji primjene

  * **Rješavanje složenih problema**: Podjela velikog zadatka ((npr. planiranje događaja za cijelu tvrtku)) na manje podzadatke koje izvršavaju specijalizirani agenti ((npr. agent za proračun, agent za logistiku, agent za marketing)).
  * **Virtualni pomoćnici**: Glavni agent pomoćnik delegira zadatke poput zakazivanja, istraživanja i rezerviranja drugim specijaliziranim agentima.
  * **Automatizirano stvaranje sadržaja**: Tijek rada u kojem jedan agent sastavlja sadržaj, drugi provjerava njegovu točnost i ton, a treći ga objavljuje.

### Obrasci višagentskih sustava

Višagentski sustavi mogu se organizirati prema nekoliko obrazaca koji određuju način njihove interakcije:

  * **Sekvencijalni**: Agenti rade unaprijed određenim redoslijedom, poput pokretne trake. Izlaz jednog agenta postaje ulaz sljedećeg.
  * **Istodobni**: Agenti paralelno rade na različitim dijelovima zadatka, a njihovi se rezultati na kraju objedinjuju.
  * **Uvjetni**: Tijek rada slijedi različite putanje ovisno o izlazu agenta, slično naredbi if-then-else.

## 2\. Arhitektura tijeka rada Microsoft Agent Framework

Sustav tijeka rada okvira Agent Framework napredan je mehanizam orkestracije osmišljen za upravljanje složenim interakcijama između više agenata. Temelji se na arhitekturi zasnovanoj na grafu koja koristi model izvršavanja u stilu [Pregela](https://kowshik.github.io/JPregel/pregel_paper.pdf), u kojem se obrada odvija u sinkroniziranim koracima zvanima „superkoraci”.

### Osnovne komponente

Arhitektura se sastoji od tri glavna dijela:

1.  **Izvršitelji**: To su osnovne jedinice obrade. U našim je primjerima `Agent` vrsta izvršitelja. Svaki izvršitelj može imati više rukovatelja porukama koji se automatski pozivaju ovisno o vrsti primljene poruke.
2.  **Bridovi**: Oni definiraju put kojim poruke prolaze između izvršitelja. Bridovi mogu imati uvjete, što omogućuje dinamičko usmjeravanje informacija kroz graf tijeka rada.
3.  **Tijek rada**: Ova komponenta orkestrira cijeli postupak i upravlja izvršiteljima, bridovima i ukupnim tijekom izvršavanja. Osigurava obradu poruka pravilnim redoslijedom i šalje događaje radi praćenja.

*Dijagram osnovnih komponenti sustava tijeka rada.*

Ta struktura omogućuje izradu robusnih i skalabilnih aplikacija primjenom osnovnih obrazaca kao što su sekvencijalni nizovi, grananje/i objedinjavanje za paralelnu obradu te logika switch-case za uvjetne tokove.

## 3\. Praktični primjeri i analiza koda

Pogledajmo sada kako implementirati različite obrasce tijeka rada pomoću okvira. Za svaki ćemo primjer pregledati kod za Python i .NET.

### Primjer 1: Osnovni sekvencijalni tijek rada

Ovo je najjednostavniji obrazac, u kojem se izlaz jednog agenta izravno prosljeđuje drugom. Naš scenarij uključuje hotelskog `FrontDesk` agenta koji daje preporuku za putovanje, a zatim je pregledava `Concierge` agent.

*Dijagram osnovnog tijeka rada recepcionar –\> concierge.*

#### Pozadina scenarija

Putnik traži preporuku za Pariz.

1.  Agent `FrontDesk` koji je osmišljen da bude kratak, predlaže posjet muzeju Louvre.
2.  Agent `Concierge` koji daje prednost autentičnim doživljajima, prima taj prijedlog. Pregledava preporuku i daje povratne informacije predlažući lokalniju alternativu s manje turista.

#### Analiza implementacije u Pythonu

U primjeru za Python najprije definiramo i stvaramo dva agenta, svakog s posebnim uputama.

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

Zatim se `WorkflowBuilder` upotrebljava za izradu grafa. `front_desk_agent` pokreće tijek rada i prosljeđuje svoj odgovor `reviewer_agent`. Odgovor agenta recenzenta izlaz je tijeka rada.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Naposljetku se tijek rada izvršava s početnim korisničkim upitom.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Analiza implementacije

Implementacija za .NET slijedi vrlo sličnu logiku. Najprije se definiraju konstante za nazive i upute agenata.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Agenti u .NET-u dijele klijent Responses koji se temelji na modelu iz projekta Microsoft Foundry. `WorkflowBuilder` usmjerava preporuku recepcionara recenzentu.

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

Tijek rada zatim se pokreće korisničkom porukom, a rezultati se šalju kao tok.

### Primjer 2: Višekoračni sekvencijalni tijek rada

Ovaj obrazac proširuje osnovni niz dodavanjem više agenata. Idealan je za postupke koji zahtijevaju više faza dorade ili preoblikovanja.

#### Pozadina scenarija

Korisnik traži ponudu namještaja na temelju opisa ili slike dnevnog boravka.

1.  **Prodajni agent**: Prepoznaje namještaj i sastavlja popis.
2.  **Agent za cijene**: Uzima popis namještaja i daje detaljan pregled cijena, uključujući povoljne, srednje i premium opcije.
3.  **Agent za ponude**: Prima popis s cijenama i oblikuje ga kao službeni dokument ponude u Markdownu.

*Dijagram tijeka rada prodajni agent –\> agent za cijene –\> agent za ponude.*

#### Analiza implementacije u Pythonu

Definirana su tri agenta, svaki sa specijaliziranom ulogom. Tijek rada izrađuje se pomoću `add_edge` za stvaranje lanca: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Ulaz je tekstualni opis prostorije. Svaki agent prosljeđuje svoj odgovor sljedećem agentu. Odgovor agenta za ponude izlaz je tijeka rada.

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

#### .NET (C\#) Analiza implementacije

Primjer za .NET zrcali verziju za Python. Stvaraju se tri agenta (`salesAgent`, `priceAgent`, `quoteAgent`) . Metoda `WorkflowBuilder` povezuje ih sekvencijalno.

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

Korisnička poruka sastavlja se i s podacima slike (u obliku bajtova) i s tekstualnim upitom. Metoda `InProcessExecution.RunStreamingAsync` pokreće tijek rada, a konačni izlaz dohvaća se iz toka.

### Primjer 3: Istodobni tijek rada

Ovaj se obrazac upotrebljava kada se zadaci mogu izvršavati istodobno radi uštede vremena. Obuhvaća „grananje” prema više agenata i „objedinjavanje” radi prikupljanja rezultata.

#### Pozadina scenarija

Korisnik traži plan putovanja u Seattle.

1.  **Dispečer (Grananje)**: Korisnički se zahtjev istodobno šalje dvama agentima.
2.  **Agent istraživač**: Istražuje atrakcije, vremenske prilike i važne čimbenike za putovanje u Seattle u prosincu.
3.  **Agent za planiranje**: Samostalno izrađuje detaljan plan putovanja po danima.
4.  **Objedinitelj (Objedinjavanje)**: Rezultati istraživača i planera prikupljaju se i prikazuju zajedno kao konačni rezultat.

*Dijagram istodobnog tijeka rada s istraživačem i planerom.*

#### Analiza implementacije u Pythonu

Bilježnica upotrebljava `InputDispatcher` izvršitelja za slanje istog zahtjeva obama agentima. `WorkflowBuilder` zatim usmjerava tu poruku prema objema granama i određuje oba agenta kao izlazne izvršitelje:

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

Oba agenta neovisno primaju izvorni zahtjev. Planer izrađuje plan putovanja na temelju tog zahtjeva; u ovom grafu ne može upotrijebiti odgovor istraživača. Emitirajte izlazne događaje tijeka rada kako biste svakom odgovoru pridružili njegovu `event.executor_id`; redoslijed dovršetka može se razlikovati, stoga nemojte zaključivati o značenju na temelju položaja odgovora.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Ako planer mora upotrijebiti rezultate istraživača, umjesto grananja upotrijebite sekvencijalni brid:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Sekvencijalni graf prosljeđuje izlaz istraživača planeru prije pokretanja planera. Pogledajte [primjer sekvencijalnog tijeka rada](#case-2-multi-step-sequential-workflow) za taj obrazac.

#### .NET (C\#) Analiza implementacije

U .NET-u ovaj obrazac zahtijeva izričitiju definiciju. Prilagođeni izvršitelji (`ConcurrentStartExecutor` i `ConcurrentAggregationExecutor`) stvaraju se za upravljanje logikom grananja i objedinjavanja.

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

Zatim `WorkflowBuilder` upotrebljava `AddFanOutEdge` i `AddFanInBarrierEdge` za izradu grafa s tim prilagođenim izvršiteljima i agentima.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Primjer 4: Uvjetni tijek rada

Uvjetni tijekovi rada uvode grananje logike, što sustavu omogućuje odabir različitih putanja na temelju međurezultata.

#### Pozadina scenarija

Ovaj tijek rada automatizira izradu i objavu tehničkog vodiča.

1.  **Agent za popularizaciju tehnologije**: Piše nacrt vodiča na temelju zadanog plana i URL-ova.
2.  **Agent za pregled sadržaja**: Pregledava nacrt. Provjerava je li broj riječi veći od 200.
3.  **Uvjetno grananje**:
      * **Ako je odobreno (`Yes`)**: Tijek rada nastavlja se do `Publisher-Agent`.
      * **Ako je odbijeno (`No`)**: Tijek rada zaustavlja se i ispisuje razlog odbijanja.
4.  **Agent za objavu**: Ako je nacrt odobren, ovaj agent sprema sadržaj u Markdown datoteku.

#### Analiza implementacije u Pythonu

Ovaj primjer upotrebljava prilagođenu funkciju `select_targets`za implementaciju uvjetne logike. Ta se funkcija prosljeđuje funkciji `add_multi_selection_edge_group` i usmjerava tijek rada na temelju polja `review_result` iz izlaza recenzenta.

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

Prilagođeni izvršitelji kao što je `to_reviewer_result` upotrebljavaju se za raščlambu JSON izlaza agenata i pretvorbu u strogo tipizirane objekte koje funkcija odabira može pregledati.

#### .NET (C\#) Analiza implementacije

U .NET-u sastavljač nacrta upotrebljava vezu projekta Grounding with Bing Search. Strukturirani odgovor recenzenta postaje `ReviewResult`; uvjeti tipiziranih bridova odabiru izdavača Code Interpreter ili obavijest o doradi.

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

Samo `Yes` dolazi do `publishExecutor`; `No` šalje razlog i nacrt natrag na doradu. Izvršitelj za pregled odbija svaku drugu vrijednost.

## Zaključak

Microsoft Agent Framework Workflow pruža robusnu i fleksibilnu osnovu za orkestraciju složenih višagentskih sustava. Iskorištavanjem arhitekture zasnovane na grafu i osnovnih komponenti razvojni inženjeri mogu osmisliti i implementirati sofisticirane tijekove rada u Pythonu i .NET-u. Bez obzira na to zahtijeva li vaša aplikacija jednostavnu sekvencijalnu obradu, paralelno izvršavanje ili dinamičku uvjetnu logiku, okvir nudi alate za izradu moćnih, skalabilnih i tipno sigurnih rješenja temeljenih na umjetnoj inteligenciji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->