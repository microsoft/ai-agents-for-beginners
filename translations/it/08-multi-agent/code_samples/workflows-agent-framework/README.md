# Creare applicazioni multi-agente con Microsoft Agent Framework Workflow

Questo tutorial ti guiderà nella comprensione e nella creazione di applicazioni multi-agente con Microsoft Agent Framework. Esploreremo i concetti fondamentali dei sistemi multi-agente, approfondiremo l’architettura del componente Workflow del framework e vedremo esempi pratici sia in Python sia in .NET per diversi modelli di workflow.

### Prerequisiti di Microsoft Foundry per il workflow condizionale

Il workflow condizionale della lezione 8 richiede un progetto Foundry con una distribuzione che supporti Responses API, l’output strutturato e gli strumenti integrati dell’esempio. È inoltre necessaria una risorsa **Grounding with Bing Search** a pagamento connessa al progetto. L’identità con cui è stato effettuato l’accesso deve avere il ruolo **Foundry User** nel progetto e l’autorizzazione a usare la connessione Bing. Chiedi a un amministratore del progetto con il ruolo **Foundry Project Manager** di creare o modificare la connessione. Segui [Configurazione del corso](../../../00-course-setup/README.md) per accedere ad Azure e configurare la connessione.

## 1\. Comprendere i sistemi multi-agente

Un agente IA è un sistema che va oltre le capacità di un normale modello linguistico di grandi dimensioni (LLM). Può percepire l’ambiente circostante, prendere decisioni e compiere azioni per raggiungere obiettivi specifici. Un sistema multi-agente comprende diversi agenti che collaborano per risolvere un problema che sarebbe difficile o impossibile da gestire per un singolo agente.

### Scenari applicativi comuni

  * **Risoluzione di problemi complessi**: suddividere un’attività impegnativa (ad es., pianificare un evento aziendale) in sottoattività più piccole, gestite da agenti specializzati (ad es., un agente per il budget, uno per la logistica e uno per il marketing).
  * **Assistenti virtuali**: un agente assistente principale delega ad altri agenti specializzati attività come la pianificazione degli appuntamenti, la ricerca e le prenotazioni.
  * **Creazione automatizzata di contenuti**: un workflow in cui un agente prepara una bozza, un altro ne verifica l’accuratezza e il tono e un terzo la pubblica.

### Modelli multi-agente

I sistemi multi-agente possono essere organizzati secondo diversi modelli, che determinano il modo in cui interagiscono:

  * **Sequenziale**: gli agenti lavorano in un ordine predefinito, come in una catena di montaggio. L’output di un agente diventa l’input del successivo.
  * **Concorrente**: gli agenti lavorano in parallelo su parti diverse di un’attività e i risultati vengono aggregati al termine.
  * **Condizionale**: il workflow segue percorsi diversi in base all’output di un agente, in modo simile a un’istruzione if-then-else.

## 2\. Architettura di Microsoft Agent Framework Workflow

Il sistema Workflow di Agent Framework è un motore di orchestrazione avanzato, progettato per gestire interazioni complesse tra più agenti. Si basa su un’architettura a grafo che utilizza un [modello di esecuzione in stile Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), in cui l’elaborazione avviene in passaggi sincronizzati chiamati «superstep».

### Componenti principali

L’architettura è composta da tre parti principali:

1.  **Executor**: sono le unità fondamentali di elaborazione. Nei nostri esempi, un `Agent` è un tipo di executor. Ogni executor può avere più gestori di messaggi, richiamati automaticamente in base al tipo di messaggio ricevuto.
2.  **Archi**: definiscono il percorso seguito dai messaggi tra gli executor. Gli archi possono avere condizioni, che consentono l’instradamento dinamico delle informazioni nel grafo del workflow.
3.  **Workflow**: questo componente orchestra l’intero processo, gestendo gli executor, gli archi e il flusso complessivo di esecuzione. Assicura che i messaggi vengano elaborati nell’ordine corretto e trasmette gli eventi per consentire l’osservabilità.

*Diagramma dei componenti principali del sistema Workflow.*

Questa struttura consente di creare applicazioni affidabili e scalabili, utilizzando modelli fondamentali come le catene sequenziali, il fan-out/fan-in per l’elaborazione parallela e la logica switch-case per i flussi condizionali.

## 3\. Esempi pratici e analisi del codice

Vediamo ora come implementare diversi modelli di workflow con il framework. Per ogni esempio esamineremo il codice sia in Python sia in .NET.

### Caso 1: workflow sequenziale di base

Questo è il modello più semplice, in cui l’output di un agente viene passato direttamente a un altro. Nel nostro scenario, un agente `FrontDesk` di un hotel formula una raccomandazione di viaggio, che viene poi esaminata da un agente `Concierge`.

*Diagramma del workflow di base FrontDesk -\> Concierge.*

#### Contesto dello scenario

Un viaggiatore chiede un consiglio su Parigi.

1.  L’agente `FrontDesk`, progettato per essere conciso, suggerisce di visitare il Museo del Louvre.
2.  L’agente `Concierge`, che privilegia le esperienze autentiche, riceve il suggerimento. Esamina la raccomandazione e fornisce un riscontro, proponendo un’alternativa più locale e meno turistica.

#### Analisi dell’implementazione in Python

Nell’esempio in Python, per prima cosa definiamo e creiamo i due agenti, ciascuno con istruzioni specifiche.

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

Successivamente, si usa `WorkflowBuilder` per costruire il grafo. Si imposta `front_desk_agent` come punto di partenza e si crea un arco per collegarne l’output a `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Infine, il workflow viene eseguito con la richiesta iniziale dell’utente.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Analisi dell’implementazione in .NET (C\#)

L’implementazione in .NET segue una logica molto simile. Per prima cosa, si definiscono le costanti per i nomi e le istruzioni degli agenti.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Gli agenti .NET condividono un client Responses basato sul modello del progetto Microsoft Foundry. `WorkflowBuilder` instrada la raccomandazione della reception al revisore.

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

Il workflow viene quindi eseguito con il messaggio dell’utente e i risultati vengono trasmessi in streaming.

### Caso 2: workflow sequenziale a più passaggi

Questo modello amplia la sequenza di base aggiungendo altri agenti. È ideale per i processi che richiedono più fasi di perfezionamento o trasformazione.

#### Contesto dello scenario

Un utente fornisce un’immagine di un soggiorno e chiede un preventivo per i mobili.

1.  **Sales-Agent**: identifica i mobili nell’immagine e crea un elenco.
2.  **Price-Agent**: prende l’elenco degli articoli e fornisce un dettaglio dei prezzi, includendo opzioni economiche, di fascia media e premium.
3.  **Quote-Agent**: riceve l’elenco con i prezzi e lo trasforma in un documento formale di preventivo in Markdown.

*Diagramma del workflow Sales -\> Price -\> Quote.*

#### Analisi dell’implementazione in Python

Vengono definiti tre agenti, ciascuno con un ruolo specializzato. Il workflow viene costruito usando `add_edge` per creare una catena: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

L’input è un `ChatMessage` che include sia il testo sia l’URI dell’immagine. Il framework gestisce il passaggio dell’output di ciascun agente a quello successivo nella sequenza, fino alla generazione del preventivo finale.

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

#### Analisi dell’implementazione in .NET (C\#)

L’esempio in .NET rispecchia la versione Python. Vengono creati tre agenti (`salesAgent`, `priceAgent`, `quoteAgent`). `WorkflowBuilder` li collega in sequenza.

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

Il messaggio dell’utente viene creato includendo sia i dati dell’immagine (in formato byte) sia il prompt testuale. Il metodo `InProcessExecution.RunStreamingAsync` avvia il workflow e l’output finale viene acquisito dallo stream.

### Caso 3: workflow concorrente

Questo modello si usa quando le attività possono essere svolte contemporaneamente per risparmiare tempo. Prevede un «fan-out» verso più agenti e un «fan-in» per aggregare i risultati.

#### Contesto dello scenario

Un utente chiede di pianificare un viaggio a Seattle.

1.  **Dispatcher (fan-out)**: la richiesta dell’utente viene inviata contemporaneamente a due agenti.
2.  **Researcher-Agent**: ricerca attrazioni, condizioni meteorologiche e aspetti importanti da considerare per un viaggio a Seattle a dicembre.
3.  **Plan-Agent**: crea in autonomia un itinerario dettagliato, giorno per giorno.
4.  **Aggregator (fan-in)**: gli output del ricercatore e del pianificatore vengono raccolti e presentati insieme come risultato finale.

*Diagramma del workflow concorrente Researcher e Planner.*

#### Analisi dell’implementazione in Python

Il notebook usa un executor `InputDispatcher` per inviare la stessa richiesta a entrambi gli agenti. `WorkflowBuilder` distribuisce quindi il messaggio e designa entrambi gli agenti come executor di output:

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

Entrambi gli agenti ricevono la richiesta originale in modo indipendente. Il pianificatore crea un itinerario a partire da quella richiesta; in questo grafo non può usare la risposta del ricercatore. Trasmetti gli eventi di output del workflow per associare ogni risposta al relativo `event.executor_id`; l’ordine di completamento può variare, quindi non attribuire significato alla posizione della risposta.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Se il pianificatore deve usare i risultati del ricercatore, usa un arco sequenziale invece del fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Il grafo sequenziale passa l’output del ricercatore al pianificatore prima che quest’ultimo venga eseguito. Per questo modello, vedi l’[esempio di workflow sequenziale](#case-2-multi-step-sequential-workflow).

#### Analisi dell’implementazione in .NET (C\#)

In .NET, questo modello richiede una definizione più esplicita. Vengono creati executor personalizzati (`ConcurrentStartExecutor` e `ConcurrentAggregationExecutor`) per gestire la logica di fan-out e fan-in.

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

`WorkflowBuilder` usa quindi `AddFanOutEdge` e `AddFanInBarrierEdge` per costruire il grafo con questi executor personalizzati e gli agenti.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Caso 4: workflow condizionale

I workflow condizionali introducono una logica di diramazione, che consente al sistema di seguire percorsi diversi in base ai risultati intermedi.

#### Contesto dello scenario

Questo workflow automatizza la creazione e la pubblicazione di un tutorial tecnico.

1.  **Evangelist-Agent**: scrive una bozza del tutorial partendo da una scaletta e da URL forniti.
2.  **ContentReviewer-Agent**: esamina la bozza e controlla se supera le 200 parole.
3.  **Diramazione condizionale**:
      * **Se approvato (`Yes`)**: il workflow prosegue verso `Publisher-Agent`.
      * **Se respinto (`No`)**: il workflow si interrompe e restituisce il motivo del rifiuto.
4.  **Publisher-Agent**: se la bozza viene approvata, questo agente salva il contenuto in un file Markdown.

#### Analisi dell’implementazione in Python

Questo esempio usa una funzione personalizzata, `select_targets`, per implementare la logica condizionale. La funzione viene passata a `add_multi_selection_edge_group` e indirizza il workflow in base al campo `review_result` nell’output del revisore.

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

Executor personalizzati come `to_reviewer_result` vengono usati per analizzare l’output JSON degli agenti e convertirlo in oggetti fortemente tipizzati che la funzione di selezione può esaminare.

#### Analisi dell’implementazione in .NET (C\#)

In .NET, chi scrive la bozza usa una connessione Grounding with Bing Search del progetto. La risposta strutturata del revisore diventa un `ReviewResult`; le condizioni tipizzate degli archi selezionano il Publisher con Code Interpreter oppure la notifica di revisione.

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

Solo `Yes` raggiunge `publishExecutor`; `No` invia il motivo e la bozza affinché venga revisionata. L’executor di revisione rifiuta qualsiasi altro valore.

## Conclusione

Microsoft Agent Framework Workflow offre una base affidabile e flessibile per orchestrare sistemi multi-agente complessi. Sfruttando la sua architettura a grafo e i suoi componenti principali, gli sviluppatori possono progettare e implementare workflow sofisticati sia in Python sia in .NET. Che l’applicazione richieda una semplice elaborazione sequenziale, un’esecuzione parallela o una logica condizionale dinamica, il framework mette a disposizione gli strumenti necessari per creare soluzioni potenti, scalabili e di IA con sicurezza dei tipi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->