# Izrada višeagentskih aplikacija pomoću tijeka rada Microsoft Agent Frameworka

Ovaj će vas vodič provesti kroz razumijevanje i izradu višeagentskih aplikacija pomoću Microsoft Agent Frameworka. Istražit ćemo temeljne koncepte višeagentskih sustava, proučiti arhitekturu komponente Workflow u okviru te proći kroz praktične primjere različitih obrazaca tijeka rada u Pythonu i .NETu.

### Preduvjeti za Microsoft Foundry za uvjetni tijek rada

Uvjetni tijek rada iz lekcije 8 zahtijeva projekt Foundry s implementacijom koja podržava Responses API, strukturirani izlaz i ugrađene alate iz primjera. Također je potreban plaćeni resurs **Grounding with Bing Search** povezan s projektom. Prijavljeni identitet mora imati ulogu **Foundry User** u projektu i dopuštenje za korištenje Bing veze. Zamolite administratora projekta s ulogom **Foundry Project Manager** da stvori ili promijeni vezu. Slijedite upute u odjeljku [Postavljanje tečaja](../../../00-course-setup/README.md) za prijavu u Azure i postavljanje veze.

## 1\. Razumijevanje višeagentskih sustava

AI agent je sustav koji nadilazi mogućnosti standardnog velikog jezičnog modela (LLM). Može opažati svoje okruženje, donositi odluke i poduzimati radnje radi postizanja određenih ciljeva. Višeagentski sustav uključuje nekoliko takvih agenata koji surađuju na rješavanju problema s kojim bi se jedan agent sam teško ili nikako mogao nositi.

### Uobičajeni scenariji primjene

  * **Rješavanje složenih problema**: Raščlanjivanje velikog zadatka (npr. planiranja događaja za cijelu tvrtku) na manje podzadatke koje obrađuju specijalizirani agenti (npr. agent za proračun, agent za logistiku, agent za marketing).
  * **Virtualni pomoćnici**: Glavni agent pomoćnika delegira zadatke poput planiranja rasporeda, istraživanja i rezervacija drugim specijaliziranim agentima.
  * **Automatizirano stvaranje sadržaja**: Tijek rada u kojem jedan agent sastavlja sadržaj, drugi provjerava njegovu točnost i ton, a treći ga objavljuje.

### Višeagentski obrasci

Višeagentske sustave moguće je organizirati prema nekoliko obrazaca koji određuju način na koji agenti međusobno djeluju:

  * **Sekvencijalni**: Agenti rade unaprijed određenim redoslijedom, poput proizvodne trake. Izlaz jednog agenta postaje ulaz sljedećeg.
  * **Paralelni**: Agenti istodobno rade na različitim dijelovima zadatka, a njihovi se rezultati na kraju objedinjuju.
  * **Uvjetni**: Tijek rada prati različite putove ovisno o izlazu agenta, slično naredbi if-then-else.

## 2\. Arhitektura tijeka rada Microsoft Agent Frameworka

Sustav tijeka rada u Agent Frameworku napredan je mehanizam za orkestraciju osmišljen za upravljanje složenim interakcijama između više agenata. Temelji se na arhitekturi zasnovanoj na grafu koja upotrebljava [model izvođenja u stilu Pregela](https://kowshik.github.io/JPregel/pregel_paper.pdf), u kojem se obrada odvija u sinkroniziranim koracima zvanima „superkoraci”.

### Osnovne komponente

Arhitektura se sastoji od tri glavna dijela:

1.  **Izvršitelji**: To su osnovne jedinice za obradu. U našim je primjerima `Agent` vrsta izvršitelja. Svaki izvršitelj može imati više obrađivača poruka koji se automatski pozivaju ovisno o vrsti primljene poruke.
2.  **Bridovi**: Oni određuju put kojim poruke putuju između izvršitelja. Bridovi mogu imati uvjete koji omogućuju dinamičko usmjeravanje informacija kroz graf tijeka rada.
3.  **Tijek rada**: Ova komponenta orkestrira cijeli proces te upravlja izvršiteljima, bridovima i ukupnim tijekom izvođenja. Osigurava da se poruke obrađuju ispravnim redoslijedom i emitira događaje radi nadzora.

*Dijagram koji prikazuje osnovne komponente sustava tijeka rada.*

Ova struktura omogućuje izradu robusnih i skalabilnih aplikacija pomoću temeljnih obrazaca kao što su sekvencijalni lanci, širenje i objedinjavanje za paralelnu obradu te logika switch-case za uvjetne tijekove.

## 3\. Praktični primjeri i analiza koda

Pogledajmo sada kako implementirati različite obrasce tijeka rada pomoću okvira. Za svaki ćemo primjer razmotriti kod u Pythonu i .NETu.

### Primjer 1: Osnovni sekvencijalni tijek rada

Ovo je najjednostavniji obrazac, u kojem se izlaz jednog agenta izravno prosljeđuje drugom. Naš scenarij uključuje hotelskog agenta `FrontDesk` koji daje preporuku za putovanje, a zatim je pregledava agent `Concierge`.

*Dijagram osnovnog tijeka rada FrontDesk -\> Concierge.*

#### Pozadina scenarija

Putnik traži preporuku za Pariz.

1.  Agent `FrontDesk`, osmišljen da bude sažet, predlaže posjet muzeju Louvre.
2.  Agent `Concierge`, kojemu su važna autentična iskustva, prima ovaj prijedlog. Pregledava preporuku i daje povratne informacije predlažući lokalniju, manje turističku alternativu.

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

Zatim se pomoću `WorkflowBuilder` konstruira graf. Kao početna točka postavlja se `front_desk_agent`, a zatim se stvara brid koji povezuje njegov izlaz s `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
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

#### Analiza implementacije u .NETu (C\#)

Implementacija za .NET slijedi vrlo sličnu logiku. Najprije se definiraju konstante za nazive agenata i njihove upute.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET agenti dijele Responses klijent povezan s modelom iz projekta Microsoft Foundry. `WorkflowBuilder` usmjerava preporuku recepcije recenzentu.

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

Zatim se tijek rada pokreće s korisnikovom porukom, a rezultati se emitiraju natrag.

### Primjer 2: Višekoračni sekvencijalni tijek rada

Ovaj obrazac proširuje osnovni slijed dodavanjem novih agenata. Idealan je za procese koji zahtijevaju više faza dorade ili transformacije.

#### Pozadina scenarija

Korisnik prilaže sliku dnevne sobe i traži ponudu za namještaj.

1.  **Sales-Agent**: Prepoznaje komade namještaja na slici i sastavlja popis.
2.  **Price-Agent**: Prima popis artikala i daje detaljnu razradu cijena, uključujući povoljne, srednje i premium opcije.
3.  **Quote-Agent**: Prima popis s cijenama i oblikuje ga u službenu ponudu u Markdownu.

*Dijagram tijeka rada Sales -\> Price -\> Quote.*

#### Analiza implementacije u Pythonu

Definirana su tri agenta, svaki sa specijaliziranom ulogom. Tijek rada konstruira se pomoću `add_edge` za stvaranje lanca: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Ulaz je `ChatMessage` koji obuhvaća i tekst i URI slike. Okvir upravlja prosljeđivanjem izlaza svakog agenta sljedećem u nizu, sve dok se ne izradi konačna ponuda.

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

#### Analiza implementacije u .NETu (C\#)

Primjer za .NET odražava verziju za Python. Stvaraju se tri agenta (`salesAgent`, `priceAgent`, `quoteAgent`). `WorkflowBuilder` povezuje ih sekvencijalno.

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

Korisnikova se poruka sastavlja tako da uključuje i podatke slike (u obliku bajtova) i tekstni upit. Metoda `InProcessExecution.RunStreamingAsync` pokreće tijek rada, a konačni se izlaz dohvaća iz toka.

### Primjer 3: Paralelni tijek rada

Ovaj se obrazac koristi kada se zadaci mogu obavljati istodobno radi uštede vremena. Uključuje „širenje” na više agenata i „objedinjavanje” radi prikupljanja rezultata.

#### Pozadina scenarija

Korisnik traži da mu se isplanira putovanje u Seattle.

1.  **Dispečer (širenje)**: Korisnikov se zahtjev istodobno šalje dvama agentima.
2.  **Researcher-Agent**: Istražuje atrakcije, vremenske prilike i ključna pitanja za putovanje u Seattle u prosincu.
3.  **Plan-Agent**: Neovisno izrađuje detaljan plan putovanja po danima.
4.  **Objedinitelj (objedinjavanje)**: Izlazi istraživača i planera prikupljaju se i prikazuju zajedno kao konačni rezultat.

*Dijagram paralelnog tijeka rada Researcher i Planner.*

#### Analiza implementacije u Pythonu

Bilježnica upotrebljava izvršitelj `InputDispatcher` za slanje istog zahtjeva obama agentima. `WorkflowBuilder` zatim širi tu poruku i određuje oba agenta kao izvršitelje izlaza:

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

Oba agenta neovisno primaju izvorni zahtjev. Planer na temelju tog zahtjeva izrađuje plan puta; u ovom grafu ne može upotrijebiti odgovor istraživača. Emitirajte izlazne događaje tijeka rada da biste svaku poruku označili njezinim `event.executor_id`; redoslijed dovršetka može se razlikovati, jotenälä päättele vastausten sijainnista niiden merkitystä.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Ako planer tarvitsee tutkijan havaintoja, käytä fan-outin sijaan sekventiaalista reunaa:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Sekventiaalinen graafi välittää tutkijan tuloksen suunnittelijalle ennen kuin suunnittelija suoritetaan. Katso toimintamalli [sekventiaalisesta työnkulkuesimerkistä](#case-2-multi-step-sequential-workflow).

#### .NET (C\#) -toteutuksen analyysi

.NETissä tämä kuvio vaatii täsmällisemmän määrittelyn. Mukautetut suorittimet (`ConcurrentStartExecutor` ja `ConcurrentAggregationExecutor`) luodaan käsittelemään fan-out- ja fan-in-logiikkaa.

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

`WorkflowBuilder` käyttää sitten `AddFanOutEdge` ja `AddFanInBarrierEdge` muodostaakseen graafin näistä mukautetuista suorittimista ja agenteista.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Tapaus 4: Ehdollinen työnkulku

Ehdolliset työnkulut tuovat mukanaan haarautumislogiikan, jonka ansiosta järjestelmä voi kulkea eri reittejä välitulosten perusteella.

#### Skenaarion tausta

Tämä työnkulku automatisoi teknisen opetusohjelman luomisen ja julkaisemisen.

1.  **Evangelist-Agent**: Kirjoittaa opetusohjelman luonnoksen annetun rungon ja URL-osoitteiden perusteella.
2.  **ContentReviewer-Agent**: Tarkistaa luonnoksen. Se tarkistaa, ylittääkö sanamäärä 200 sanaa.
3.  **Ehdollinen haara**:
      * **Jos hyväksytään (`Yes`)**: Työnkulku jatkuu vaiheeseen `Publisher-Agent`.
      * **Jos hylätään (`No`)**: Työnkulku pysähtyy ja tulostaa hylkäyksen syyn.
4.  **Publisher-Agent**: Jos luonnos hyväksytään, tämä agentti tallentaa sisällön Markdown-tiedostoon.

#### Python-toteutuksen analyysi

Tässä esimerkissä ehdollinen logiikka toteutetaan mukautetulla funktiolla `select_targets`. Funktio välitetään kohteelle `add_multi_selection_edge_group`, ja se ohjaa työnkulkua tarkistajan tulosteen kentän `review_result` perusteella.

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

Mukautettuja suorittimia, kuten `to_reviewer_result`, käytetään jäsentämään agenttien JSON-tuloste ja muuntamaan se vahvasti tyypitetyiksi objekteiksi, joita valintafunktio voi tarkastella.

#### .NET-toteutuksen (C\#) analyysi

.NETissä luonnoksen kirjoittaja käyttää projektin Grounding with Bing Search -yhteyttä. Tarkistajan jäsennelystä vastauksesta tulee `ReviewResult`; tyypitetyt reunojen ehdot valitsevat joko Code Interpreter -julkaisijan tai ilmoituksen tarkistustarpeesta.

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

Vain `Yes` saavuttaa kohteen `publishExecutor`; `No` lähettää syyn ja luonnoksen takaisin tarkistettavaksi. Tarkistussuorittaja hylkää kaikki muut arvot.

## Yhteenveto

Microsoft Agent Framework Workflow tarjoaa vankan ja joustavan perustan monimutkaisten, useista agenteista koostuvien järjestelmien orkestrointiin. Graafipohjaisen arkkitehtuurinsa ja peruskomponenttiensa avulla kehittäjät voivat suunnitella ja toteuttaa kehittyneitä työnkulkuja sekä Pythonissa että .NETissä. Tarvitseepa sovelluksesi yksinkertaista sekventiaalista käsittelyä, rinnakkaista suorittamista tai dynaamista ehdollista logiikkaa, tämä kehys tarjoaa työkalut tehokkaiden, skaalautuvien ja tyyppiturvallisten, tekoälyyn perustuvien ratkaisujen rakentamiseen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->