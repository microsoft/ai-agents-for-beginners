# Construirea aplicațiilor cu mai mulți agenți folosind Microsoft Agent Framework Workflow

Acest tutorial vă va ghida în înțelegerea și construirea aplicațiilor cu mai mulți agenți folosind Microsoft Agent Framework. Vom explora conceptele de bază ale sistemelor cu mai mulți agenți, vom aprofunda arhitectura componentei Workflow a frameworkului și vom parcurge exemple practice atât în Python, cât și în .NET, pentru diferite modele de fluxuri de lucru.

### Cerințe preliminare Microsoft Foundry pentru fluxul de lucru condițional

Fluxul de lucru condițional din lecția 8 necesită un proiect Foundry cu o implementare care acceptă Responses API, ieșire structurată și instrumentele încorporate ale exemplului. De asemenea, necesită o resursă plătită **Grounding with Bing Search** conectată la proiect. Identitatea conectată are nevoie de rolul **Foundry User** în proiect și de permisiunea de a folosi conexiunea Bing. Cereți unui administrator de proiect cu rolul **Foundry Project Manager** să creeze sau să modifice conexiunea. Urmați [Configurarea cursului](../../../00-course-setup/README.md) pentru autentificarea Azure și configurarea conexiunii.

## 1\. Înțelegerea sistemelor cu mai mulți agenți

Un agent AI este un sistem care depășește capabilitățile unui model lingvistic mare (LLM) standard. Acesta poate percepe mediul, poate lua decizii și poate întreprinde acțiuni pentru a atinge obiective specifice. Un sistem cu mai mulți agenți implică mai mulți astfel de agenți care colaborează pentru a rezolva o problemă pe care un singur agent ar avea dificultăți să o gestioneze singur sau nu ar putea să o rezolve.

### Scenarii obișnuite de aplicare

  * **Rezolvarea problemelor complexe**: Descompunerea unei sarcini mari (de exemplu, planificarea unui eveniment la nivelul întregii companii) în sarcini secundare mai mici, gestionate de agenți specializați (de exemplu, un agent pentru buget, un agent pentru logistică și un agent pentru marketing).
  * **Asistenți virtuali**: Un agent-asistent principal deleagă altor agenți specializați sarcini precum programarea, cercetarea și rezervările.
  * **Crearea automată de conținut**: Un flux de lucru în care un agent redactează conținutul, altul îl verifică pentru acuratețe și ton, iar un al treilea îl publică.

### Modele cu mai mulți agenți

Sistemele cu mai mulți agenți pot fi organizate după mai multe modele, care determină modul în care aceștia interacționează:

  * **Secvențial**: Agenții lucrează într-o ordine predefinită, ca pe o linie de asamblare. Rezultatul unui agent devine intrarea următorului.
  * **Concurent**: Agenții lucrează în paralel la diferite părți ale unei sarcini, iar rezultatele lor sunt agregate la final.
  * **Condițional**: Fluxul de lucru urmează căi diferite în funcție de rezultatul unui agent, similar unei instrucțiuni if-then-else.

## 2\. Arhitectura Microsoft Agent Framework Workflow

Sistemul de fluxuri de lucru al Agent Framework este un motor avansat de orchestrare, conceput pentru a gestiona interacțiuni complexe între mai mulți agenți. Se bazează pe o arhitectură bazată pe grafuri, care folosește un [model de execuție de tip Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), în care procesarea are loc în pași sincronizați numiți „superpași”.

### Componente de bază

Arhitectura este alcătuită din trei părți principale:

1.  **Executori**: Acestea sunt unitățile fundamentale de procesare. În exemplele noastre, un `Agent` este un tip de executor. Fiecare executor poate avea mai mulți gestionari de mesaje, invocați automat în funcție de tipul mesajului primit.
2.  **Muchii**: Acestea definesc traseul mesajelor între executori. Muchiile pot avea condiții, permițând rutarea dinamică a informațiilor prin graful fluxului de lucru.
3.  **Flux de lucru**: Această componentă orchestrează întregul proces, gestionând executorii, muchiile și fluxul general al execuției. Se asigură că mesajele sunt procesate în ordinea corectă și transmite evenimente pentru observabilitate.

*O diagramă care ilustrează componentele de bază ale sistemului de fluxuri de lucru.*

Această structură permite construirea unor aplicații robuste și scalabile, folosind modele fundamentale precum lanțuri secvențiale, fan-out/fan-in pentru procesarea paralelă și logica switch-case pentru fluxuri condiționale.

## 3\. Exemple practice și analiza codului

Acum, să explorăm modul de implementare a diferitelor modele de fluxuri de lucru cu ajutorul frameworkului. Vom analiza cod Python și .NET pentru fiecare exemplu.

### Cazul 1: Flux de lucru secvențial de bază

Acesta este cel mai simplu model, în care rezultatul unui agent este transmis direct altuia. Scenariul nostru implică un agent hotelier `FrontDesk` care face o recomandare de călătorie, apoi verificată de un agent `Concierge`.

*Diagramă a fluxului de lucru de bază FrontDesk -\> Concierge.*

#### Contextul scenariului

Un călător cere o recomandare în Paris.

1.  Agentul `FrontDesk`, conceput pentru a fi concis, sugerează o vizită la Muzeul Luvru.
2.  Agentul `Concierge`, care acordă prioritate experiențelor autentice, primește această sugestie. Acesta analizează recomandarea și oferă feedback, sugerând o alternativă mai locală și mai puțin turistică.

#### Analiza implementării Python

În exemplul Python, mai întâi definim și creăm cei doi agenți, fiecare cu instrucțiuni specifice.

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

Apoi, `WorkflowBuilder` este folosit pentru a construi graful. `front_desk_agent` este setat ca punct de pornire și se creează o muchie pentru a-i conecta rezultatul la `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

În final, fluxul de lucru este executat cu solicitarea inițială a utilizatorului.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Analiza implementării .NET (C\#)

Implementarea .NET urmează o logică foarte asemănătoare. Mai întâi, sunt definite constantele pentru numele și instrucțiunile agenților.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Agenții .NET partajează un client Responses susținut de un model din proiectul Microsoft Foundry. `WorkflowBuilder` direcționează recomandarea de la recepție către agentul de verificare.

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

Apoi, fluxul de lucru este rulat cu mesajul utilizatorului, iar rezultatele sunt transmise în flux.

### Cazul 2: Flux de lucru secvențial în mai mulți pași

Acest model extinde secvența de bază pentru a include mai mulți agenți. Este ideal pentru procese care necesită mai multe etape de rafinare sau transformare.

#### Contextul scenariului

Un utilizator oferă o imagine a unei camere de zi și cere o ofertă pentru mobilier.

1.  **Sales-Agent**: Identifică obiectele de mobilier din imagine și creează o listă.
2.  **Price-Agent**: Preia lista obiectelor și oferă o defalcare detaliată a prețurilor, incluzând opțiuni economice, medii și premium.
3.  **Quote-Agent**: Primește lista cu prețuri și o formatează într-un document de ofertă oficial în Markdown.

*Diagramă a fluxului de lucru Sales -\> Price -\> Quote.*

#### Analiza implementării Python

Sunt definiți trei agenți, fiecare cu un rol specializat. Fluxul de lucru este construit folosind `add_edge` pentru a crea un lanț: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Intrarea este un `ChatMessage` care include atât textul, cât și URI-ul imaginii. Frameworkul gestionează transmiterea rezultatului fiecărui agent către următorul din secvență, până la generarea ofertei finale.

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

#### Analiza implementării .NET (C\#)

Exemplul .NET reflectă versiunea Python. Sunt creați trei agenți (`salesAgent`, `priceAgent`, `quoteAgent`). `WorkflowBuilder` îi conectează secvențial.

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

Mesajul utilizatorului este construit cu datele imaginii (sub formă de octeți) și solicitarea text. Metoda `InProcessExecution.RunStreamingAsync` inițiază fluxul de lucru, iar rezultatul final este capturat din flux.

### Cazul 3: Flux de lucru concurent

Acest model este folosit atunci când sarcinile pot fi efectuate simultan pentru a economisi timp. Implică o etapă de „fan-out” către mai mulți agenți și o etapă de „fan-in” pentru agregarea rezultatelor.

#### Contextul scenariului

Un utilizator cere planificarea unei călătorii la Seattle.

1.  **Dispatcher (Fan-Out)**: Solicitarea utilizatorului este trimisă simultan către doi agenți.
2.  **Researcher-Agent**: Cercetează atracțiile, vremea și aspectele importante pentru o călătorie la Seattle în decembrie.
3.  **Plan-Agent**: Creează în mod independent un itinerar de călătorie detaliat, zi cu zi.
4.  **Aggregator (Fan-In)**: Rezultatele cercetătorului și ale planificatorului sunt colectate și prezentate împreună ca rezultat final.

*Diagramă a fluxului de lucru concurent Researcher și Planner.*

#### Analiza implementării Python

Notebookul folosește un executor `InputDispatcher` pentru a trimite aceeași solicitare ambilor agenți. `WorkflowBuilder` distribuie apoi mesajul către aceștia și îi desemnează pe amândoi drept executori de ieșire:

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

Ambii agenți primesc independent solicitarea originală. Planificatorul creează un itinerar pe baza acelei solicitări; în acest graf, acesta nu poate folosi răspunsul cercetătorului. Transmite în flux evenimentele de ieșire ale fluxului de lucru pentru a eticheta fiecare răspuns cu `event.executor_id`; ordinea completării poate varia, așadar nu atribuiți semnificație în funcție de poziția răspunsului.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Dacă planificatorul trebuie să folosească rezultatele cercetătorului, utilizați o muchie secvențială în locul fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Graful secvențial transmite rezultatul cercetătorului planificatorului înainte ca acesta să ruleze. Consultați [exemplul de flux de lucru secvențial](#case-2-multi-step-sequential-workflow) pentru acest model.

#### Analiza implementării .NET (C\#)

În .NET, acest model necesită o definiție mai explicită. Sunt creați executori personalizați (`ConcurrentStartExecutor` și `ConcurrentAggregationExecutor`) pentru a gestiona logica fan-out și fan-in.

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

Apoi, `WorkflowBuilder` folosește `AddFanOutEdge` și `AddFanInBarrierEdge` pentru a construi graful cu acești executori personalizați și agenții.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Cazul 4: Flux de lucru condițional

Fluxurile de lucru condiționale introduc o logică de ramificare, permițând sistemului să urmeze căi diferite în funcție de rezultatele intermediare.

#### Contextul scenariului

Acest flux de lucru automatizează crearea și publicarea unui tutorial tehnic.

1.  **Evangelist-Agent**: Scrie o ciornă a tutorialului pe baza unei schițe și a unor URL-uri.
2.  **ContentReviewer-Agent**: Verifică ciorna. Controlează dacă numărul de cuvinte depășește 200.
3.  **Ramificare condițională**:
      * **Dacă este aprobat (`Yes`)**: Fluxul de lucru continuă la `Publisher-Agent`.
      * **Dacă este respins (`No`)**: Fluxul de lucru se oprește și afișează motivul respingerii.
4.  **Publisher-Agent**: Dacă ciorna este aprobată, acest agent salvează conținutul într-un fișier Markdown.

#### Analiza implementării Python

Acest exemplu folosește o funcție personalizată, `select_targets`, pentru a implementa logica condițională. Această funcție este transmisă către `add_multi_selection_edge_group` și direcționează fluxul de lucru în funcție de câmpul `review_result` din rezultatul evaluatorului.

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

Executorii personalizați precum `to_reviewer_result` sunt utilizați pentru a analiza rezultatul JSON al agenților și a-l converti în obiecte cu tipuri stricte, pe care funcția de selecție le poate inspecta.

#### Analiza implementării .NET (C\#)

În .NET, redactorul folosește o conexiune Grounding with Bing Search a proiectului. Răspunsul structurat al evaluatorului devine un `ReviewResult`; condițiile tipizate de pe muchii selectează editorul Code Interpreter sau notificarea de revizuire.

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

Numai `Yes` ajunge la `publishExecutor`; `No` trimite motivul și ciorna înapoi pentru revizuire. Executorul de verificare respinge orice altă valoare.

## Concluzie

Microsoft Agent Framework Workflow oferă o fundație robustă și flexibilă pentru orchestrarea sistemelor complexe cu mai mulți agenți. Folosind arhitectura bazată pe grafuri și componentele de bază, dezvoltatorii pot proiecta și implementa fluxuri de lucru sofisticate atât în Python, cât și în .NET. Indiferent dacă aplicația necesită procesare secvențială simplă, execuție paralelă sau logică condițională dinamică, frameworkul oferă instrumentele necesare pentru a construi soluții puternice, scalabile și sigure din punctul de vedere al tipurilor, bazate pe inteligență artificială.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->