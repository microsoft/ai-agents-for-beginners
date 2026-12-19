# Crearea de aplicații multi-agent cu Microsoft Agent Framework Workflow

Acest tutorial vă va ghida prin înțelegerea și crearea aplicațiilor multi-agent folosind Microsoft Agent Framework. Vom explora conceptele de bază ale sistemelor multi-agent, vom analiza arhitectura componentei Workflow din framework și vom parcurge exemple practice atât în Python, cât și în .NET pentru diferite tipare de flux de lucru.

### Cerințe preliminare Microsoft Foundry pentru fluxul de lucru condițional

Fluxul de lucru condițional din Lecția 8 necesită un proiect Foundry cu o implementare care acceptă Responses API, ieșire structurată și instrumentele încorporate ale exemplului. De asemenea, necesită o resursă plătită **Grounding with Bing Search** conectată la proiect. Identitatea autentificată trebuie să aibă rolul **Foundry User** în proiect și permisiunea de a folosi conexiunea Bing. Solicitați unui administrator al proiectului cu rolul **Foundry Project Manager** să creeze sau să modifice conexiunea. Urmați instrucțiunile din [Configurarea cursului](../../../00-course-setup/README.md) pentru autentificarea în Azure și configurarea conexiunii.

## 1\. Înțelegerea sistemelor multi-agent

Un agent AI este un sistem care depășește capacitățile unui model lingvistic de mari dimensiuni standard (LLM). Acesta își poate percepe mediul, poate lua decizii și poate întreprinde acțiuni pentru a atinge obiective specifice. Un sistem multi-agent implică mai mulți astfel de agenți care colaborează pentru a rezolva o problemă dificilă sau imposibil de gestionat de un singur agent.

### Scenarii obișnuite de utilizare

  * **Rezolvarea problemelor complexe**: Descompunerea unei sarcini ample (de exemplu, planificarea unui eveniment la nivelul întregii companii) în sarcini mai mici, gestionate de agenți specializați (de exemplu, un agent pentru buget, unul pentru logistică și unul pentru marketing).
  * **Asistenți virtuali**: Un agent asistent principal deleagă sarcini precum programarea, cercetarea și rezervările altor agenți specializați.
  * **Crearea automată de conținut**: Un flux de lucru în care un agent redactează conținutul, altul îi verifică acuratețea și tonul, iar un al treilea îl publică.

### Tipare multi-agent

Sistemele multi-agent pot fi organizate după mai multe tipare, care determină modul în care interacționează:

  * **Secvențial**: Agenții lucrează într-o ordine prestabilită, ca pe o linie de asamblare. Rezultatul unui agent devine intrarea următorului.
  * **Concurent**: Agenții lucrează în paralel la diferite părți ale unei sarcini, iar rezultatele lor sunt agregate la final.
  * **Condițional**: Fluxul de lucru urmează căi diferite în funcție de rezultatul unui agent, asemănător unei instrucțiuni if-then-else.

## 2\. Arhitectura Workflow din Microsoft Agent Framework

Sistemul de fluxuri de lucru din Agent Framework este un motor avansat de orchestrare, conceput pentru a gestiona interacțiuni complexe între mai mulți agenți. Este construit pe o arhitectură bazată pe grafuri, care folosește un [model de execuție în stil Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), în care procesarea are loc în pași sincronizați numiți „superpași”.

### Componente de bază

Arhitectura este alcătuită din trei componente principale:

1.  **Executori**: Acestea sunt unitățile fundamentale de procesare. În exemplele noastre, un `Agent` este un tip de executor. Fiecare executor poate avea mai mulți gestionari de mesaje, invocați automat în funcție de tipul mesajului primit.
2.  **Muchii**: Acestea definesc traseul pe care îl urmează mesajele între executori. Muchiile pot avea condiții, permițând rutarea dinamică a informațiilor prin graful fluxului de lucru.
3.  **Flux de lucru**: Această componentă orchestrează întregul proces, gestionând executorii, muchiile și fluxul general de execuție. Se asigură că mesajele sunt procesate în ordinea corectă și transmite evenimente pentru observabilitate.

*Diagramă care ilustrează componentele de bază ale sistemului de fluxuri de lucru.*

Această structură permite crearea de aplicații robuste și scalabile folosind tipare fundamentale precum lanțurile secvențiale, distribuirea către mai mulți executori/și reunirea rezultatelor pentru procesarea în paralel, precum și logica de tip switch-case pentru fluxurile condiționale.

## 3\. Exemple practice și analiza codului

Acum, să explorăm cum se implementează diferite tipare de flux de lucru folosind frameworkul. Vom examina codul Python și .NET pentru fiecare exemplu.

### Cazul 1: Flux de lucru secvențial de bază

Acesta este cel mai simplu tipar, în care rezultatul unui agent este transmis direct altuia. Scenariul nostru implică un agent de hotel `FrontDesk` care oferă o recomandare de călătorie, apoi aceasta este analizată de un agent `Concierge` .

*Diagramă a fluxului de lucru de bază Recepționer -\> Concierge.*

#### Contextul scenariului

Un călător solicită o recomandare pentru Paris.

1.  Agentul `FrontDesk` conceput pentru concizie, sugerează o vizită la Muzeul Luvru.
2.  Agentul `Concierge` care prioritizează experiențele autentice primește această sugestie. El analizează recomandarea și oferă feedback, sugerând o alternativă mai locală și mai puțin turistică.

#### Analiza implementării în Python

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

Apoi, `WorkflowBuilder` este folosit pentru a construi graful. Componenta `front_desk_agent` pornește fluxul de lucru și transmite răspunsul său către `reviewer_agent`. Răspunsul evaluatorului este rezultatul fluxului de lucru.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

În cele din urmă, fluxul de lucru este executat cu solicitarea inițială a utilizatorului.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Analiza implementării

Implementarea .NET urmează o logică foarte asemănătoare. Mai întâi, sunt definite constante pentru numele și instrucțiunile agenților.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Agenții .NET partajează un client Responses bazat pe model, din proiectul Microsoft Foundry. `WorkflowBuilder` direcționează recomandarea recepționerului către evaluator.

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

Fluxul de lucru este apoi rulat cu mesajul utilizatorului, iar rezultatele sunt transmise în flux.

### Cazul 2: Flux de lucru secvențial în mai mulți pași

Acest tipar extinde secvența de bază pentru a include mai mulți agenți. Este ideal pentru procese care necesită mai multe etape de rafinare sau transformare.

#### Contextul scenariului

Un utilizator solicită o ofertă pentru mobilier pe baza unei descrieri sau a unei imagini cu sufrageria.

1.  **Agent de vânzări**: Identifică piesele de mobilier și creează o listă.
2.  **Agent de prețuri**: Preia lista de articole și oferă o detaliere a prețurilor, incluzând opțiuni economice, medii și premium.
3.  **Agent de ofertare**: Primește lista cu prețurile și o formatează ca document de ofertă oficial în Markdown.

*Diagramă a fluxului de lucru Vânzări -\> Prețuri -\> Ofertare.*

#### Analiza implementării în Python

Sunt definiți trei agenți, fiecare cu un rol specializat. Fluxul de lucru este construit folosind `add_edge` pentru a crea un lanț: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Intrarea este o descriere textuală a camerei. Fiecare agent transmite răspunsul său următorului agent. Răspunsul agentului de ofertare este rezultatul fluxului de lucru.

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

#### .NET (C\#) Analiza implementării

Exemplul .NET reflectă versiunea Python. Sunt creați trei agenți (`salesAgent`, `priceAgent`, `quoteAgent`) . Componenta `WorkflowBuilder` îi conectează în ordine secvențială.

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

Mesajul utilizatorului este construit atât cu datele imaginii (sub formă de octeți) cât și cu solicitarea textuală. Metoda `InProcessExecution.RunStreamingAsync` inițiază fluxul de lucru, iar rezultatul final este preluat din flux.

### Cazul 3: Flux de lucru concurent

Acest tipar este folosit când sarcinile pot fi executate simultan pentru a economisi timp. El implică distribuirea către mai mulți agenți și reunirea rezultatelor pentru a le agrega.

#### Contextul scenariului

Un utilizator solicită planificarea unei călătorii la Seattle.

1.  **Dispecer (Distribuire)**: Solicitarea utilizatorului este trimisă simultan către doi agenți.
2.  **Agent de cercetare**: Cercetează atracțiile, vremea și aspectele importante pentru o călătorie la Seattle în decembrie.
3.  **Agent de planificare**: Creează în mod independent un itinerar de călătorie detaliat, zi cu zi.
4.  **Agregator (Reunire)**: Rezultatele agentului de cercetare și ale celui de planificare sunt colectate și prezentate împreună ca rezultat final.

*Diagramă a fluxului de lucru concurent dintre agentul de cercetare și cel de planificare.*

#### Analiza implementării în Python

Notebookul folosește un `InputDispatcher` executor pentru a trimite aceeași solicitare ambilor agenți. `WorkflowBuilder` apoi distribuie mesajul către ambii agenți și îi desemnează ca executori de ieșire:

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

Ambii agenți primesc independent solicitarea inițială. Agentul de planificare creează un itinerar pe baza acestei solicitări; în acest graf, el nu poate folosi răspunsul agentului de cercetare. Transmite în flux evenimentele de ieșire ale fluxului de lucru pentru a eticheta fiecare răspuns cu `event.executor_id`; ordinea finalizării poate varia, așadar nu atribuiți semnificații în funcție de poziția răspunsului.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Dacă agentul de planificare trebuie să folosească rezultatele cercetării, folosiți o muchie secvențială în locul distribuirii către mai mulți agenți:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Graful secvențial transmite rezultatul agentului de cercetare agentului de planificare înainte ca acesta să ruleze. Consultați [exemplul de flux de lucru secvențial](#case-2-multi-step-sequential-workflow) pentru acest tipar.

#### .NET (C\#) Analiza implementării

În .NET, acest tipar necesită o definiție mai explicită. Executorii personalizați (`ConcurrentStartExecutor` și `ConcurrentAggregationExecutor`) sunt creați pentru a gestiona logica de distribuire și reunire.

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

Componenta `WorkflowBuilder` folosește apoi `AddFanOutEdge` și `AddFanInBarrierEdge` pentru a construi graful cu acești executori personalizați și agenții.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Cazul 4: Flux de lucru condițional

Fluxurile de lucru condiționale introduc logică de ramificare, permițând sistemului să urmeze căi diferite în funcție de rezultatele intermediare.

#### Contextul scenariului

Acest flux de lucru automatizează crearea și publicarea unui tutorial tehnic.

1.  **Agent de comunicare**: Redactează o versiune preliminară a tutorialului pe baza unei schițe și a unor URL-uri.
2.  **Agent de evaluare a conținutului**: Evaluează versiunea preliminară. Verifică dacă aceasta depășește 200 de cuvinte.
3.  **Ramificare condițională**:
      * **Dacă este aprobat (`Yes`)**: Fluxul de lucru continuă către `Publisher-Agent`.
      * **Dacă este respins (`No`)**: Fluxul de lucru se oprește și returnează motivul respingerii.
4.  **Agent de publicare**: Dacă versiunea preliminară este aprobată, acest agent salvează conținutul într-un fișier Markdown.

#### Analiza implementării în Python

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

Executorii personalizați, precum `to_reviewer_result` sunt folosiți pentru a analiza ieșirea JSON a agenților și a o converti în obiecte cu tipuri stricte, pe care funcția de selecție le poate inspecta.

#### .NET (C\#) Analiza implementării

În .NET, agentul redactor folosește o conexiune Grounding with Bing Search a proiectului. Răspunsul structurat al evaluatorului devine un `ReviewResult`; condițiile de muchie tipizate selectează editorul Code Interpreter sau notificarea de revizuire.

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

Numai `Yes` ajunge la `publishExecutor`; `No` trimite motivul și versiunea preliminară înapoi pentru revizuire. Executorul de evaluare respinge orice altă valoare.

## Concluzie

Microsoft Agent Framework Workflow oferă o fundație robustă și flexibilă pentru orchestrarea sistemelor multi-agent complexe. Folosind arhitectura sa bazată pe grafuri și componentele de bază, dezvoltatorii pot proiecta și implementa fluxuri de lucru sofisticate atât în Python, cât și în .NET. Indiferent dacă aplicația necesită procesare secvențială simplă, execuție paralelă sau logică condițională dinamică, frameworkul pune la dispoziție instrumentele necesare pentru a crea soluții puternice, scalabile și sigure din punctul de vedere al tipurilor, bazate pe inteligență artificială.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->