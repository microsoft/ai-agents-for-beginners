# Esplorare Microsoft Agent Framework

![Agent Framework](../../../translated_images/it/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduzione

In questa lezione parleremo di:

- Comprendere Microsoft Agent Framework: caratteristiche principali e vantaggi  
- Esplorare i concetti chiave di Microsoft Agent Framework
- Pattern avanzati di MAF: flussi di lavoro, middleware e memoria

## Obiettivi di apprendimento

Al termine di questa lezione saprai come:

- Creare agenti IA pronti per la produzione con Microsoft Agent Framework
- Applicare le funzionalità principali di Microsoft Agent Framework ai tuoi casi d'uso agentici
- Usare pattern avanzati, tra cui flussi di lavoro, middleware e osservabilità

## Esempi di codice 

Gli esempi di codice per [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) sono disponibili in questo repository nelle `xx-python-agent-framework` e `xx-dotnet-agent-framework` file.

## Comprendere Microsoft Agent Framework

![Introduzione ad Agent Framework](../../../translated_images/it/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) è il framework unificato di Microsoft per creare agenti IA. Offre la flessibilità necessaria per affrontare l'ampia varietà di casi d'uso agentici presenti sia negli ambienti di produzione sia in quelli di ricerca, tra cui:

- **Orchestrazione sequenziale degli agenti** nei casi in cui sono necessari flussi di lavoro passo dopo passo.
- **Orchestrazione concorrente** nei casi in cui gli agenti devono completare attività contemporaneamente.
- **Orchestrazione tramite chat di gruppo** nei casi in cui gli agenti possono collaborare a un'attività.
- **Orchestrazione con passaggio di consegne** nei casi in cui gli agenti si passano l'attività man mano che vengono completate le sottoattività.
- **Orchestrazione magnetica** nei casi in cui un agente responsabile crea e modifica un elenco di attività e coordina gli agenti secondari per portare a termine il lavoro.

Per portare gli agenti IA in produzione, MAF include anche funzionalità per:

- **Osservabilità** tramite OpenTelemetry, che permette di monitorare ogni azione dell'agente IA, incluse le invocazioni degli strumenti, le fasi di orchestrazione, i flussi di ragionamento e le prestazioni, tramite i dashboard di Microsoft Foundry.
- **Sicurezza** ospitando gli agenti in modo nativo su Microsoft Foundry, che include controlli di sicurezza come l'accesso basato sui ruoli, la gestione dei dati privati e la sicurezza dei contenuti integrata.
- **Resilienza** poiché i thread degli agenti e i flussi di lavoro possono essere sospesi, ripresi e ripristinati dopo gli errori, consentendo processi di lunga durata.
- **Controllo** poiché sono supportati flussi di lavoro con intervento umano, in cui le attività vengono contrassegnate come soggette ad approvazione umana.

Microsoft Agent Framework punta inoltre all'interoperabilità grazie a:

- **Indipendenza dal cloud** - Gli agenti possono essere eseguiti in container, in locale e su diversi cloud.
- **Indipendenza dal provider** - Gli agenti possono essere creati con l'SDK che preferisci, inclusi Azure OpenAI e OpenAI
- **Integrazione di standard aperti** - Gli agenti possono usare protocolli come Agent-to-Agent(A2A) e Model Context Protocol (MCP) per individuare e usare altri agenti e strumenti.
- **Plugin e connettori** - È possibile connettersi a servizi di dati e memoria come Microsoft Fabric, SharePoint, Pinecone e Qdrant.

Vediamo come queste funzionalità si applicano ad alcuni dei concetti fondamentali di Microsoft Agent Framework.

Esegui il codice di Microsoft Agent Framework in locale, distribuiscilo in Microsoft Foundry come agente ospitato oppure collegalo a un agente di prompt di Foundry. Con un agente di prompt, Foundry esegue l'orchestrazione dell'agente; distribuendo un agente ospitato, invece, il codice gestisce l'orchestrazione mentre Foundry si occupa dell'hosting. Consulta [Panoramica dei tipi di agenti Microsoft nella lezione 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) per distinguere la scelta del framework da quelle relative al runtime e all'hosting.

## Concetti chiave di Microsoft Agent Framework

### Agenti

![Agent Framework](../../../translated_images/it/agent-components.410a06daf87b4fef.webp)

**Creazione di agenti**

Per creare un agente, si definiscono il servizio di inferenza (provider LLM), un
insieme di istruzioni che l'agente IA deve seguire e un `name`.
Installa le dipendenze del corso e configura il tuo progetto Microsoft Foundry
usando la [guida alla configurazione del corso](../00-course-setup/README.md) prima di eseguire
questi esempi.

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

Per un endpoint Azure OpenAI autonomo, consulta l'esempio [Azure OpenAI della lezione 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework include anche due client OpenAI. La differenza tra loro riguarda l'
API che usano:

• **`OpenAIChatClient`**: Usa la Responses API, l'API più recente che questo corso usa per agenti e strumenti.

• **`OpenAIChatCompletionClient`**: Usa la Chat Completions API, la vecchia API del tipo «invia messaggi, ricevi un messaggio», ancora usata da molte applicazioni esistenti.

In questo corso, entrambi i client si connettono a una distribuzione di modelli in Microsoft Foundry. Passa loro
i valori `azure_endpoint` e `credential`e `AZURE_OPENAI_ENDPOINT` e
`AZURE_OPENAI_DEPLOYMENT` i valori [guida alla configurazione del corso](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Se non sai quale scegliere, scegli `OpenAIChatClient`. Il `model` valore è il
nome della tua distribuzione Foundry, quindi segue il
[calendario di ritiro dei modelli di Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
anziché quello di OpenAI.

Per un endpoint Chat Completions compatibile con OpenAI, specifica l'URL di base e il modello.
Questo [MiniMax](https://platform.minimaxi.com/) esempio richiede anche `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Per gli agenti remoti che usano il protocollo A2A, consulta l'esempio [A2A della lezione 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Esecuzione degli agenti**

Usa `agent.run()` per ottenere una risposta completa. Per ricevere gli aggiornamenti man mano che arrivano,
itera su `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Ogni esecuzione dell'agente può anche avere opzioni per personalizzare parametri come `max_tokens` utilizzato dall'agente, `tools` che l'agente è in grado di chiamare e persino il `model` stesso usato per l'agente.

È utile nei casi in cui servono modelli o strumenti specifici per completare un'attività dell'utente.

**Strumenti**

Gli strumenti possono essere definiti sia durante la creazione dell'agente:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

sia quando si esegue l'agente:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sessioni degli agenti**

Usa `agent.create_session()` e passa la stessa sessione a ogni esecuzione per mantenere
lo stato della conversazione tra un turno e l'altro. Un'esecuzione senza sessione non condivide il contesto
con un'esecuzione successiva.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Puoi quindi serializzare la sessione per conservarla e usarla in seguito:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware degli agenti**

Gli agenti interagiscono con strumenti e LLM per completare le attività degli utenti. In determinati scenari, potremmo voler eseguire o monitorare operazioni intermedie durante queste interazioni. Il middleware degli agenti ci permette di farlo tramite:

*Middleware delle funzioni*

Questo middleware consente di eseguire un'azione tra l'agente e una funzione/strumento che verrà chiamato. Per esempio, può essere usato per registrare le chiamate alle funzioni.

Nel codice seguente `next` determina se chiamare il middleware successivo o la funzione effettiva.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Middleware della chat*

Questo middleware consente di eseguire o registrare un'azione tra l'agente e le richieste inviate all'LLM.

Contiene informazioni importanti, come i `messages` che vengono inviati al servizio IA.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**Memoria degli agenti**

Nella [lezione sulla memoria degli agenti](../13-agent-memory/README.md)hai visto perché la memoria è importante:
consente a un agente di ricordare ciò che gli hai detto, così non devi ripeterti.
Microsoft Agent Framework offre tre elementi fondamentali per la memoria, ognuno dei quali
si basa sul precedente. Non è necessario usarli tutti e tre subito. Inizia con le sessioni e
aggiungi gli altri quando l'agente ne avrà bisogno.

*Memoria a breve termine con le sessioni*

Una **sessione** contiene la cronologia di una conversazione. Pensala come un blocco per gli appunti che l'agente
tiene con sé mentre parli. Hai già incontrato le sessioni nella sezione Sessioni degli agenti qui sopra:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Non serve configurare altro. Agent Framework conserva i messaggi nella sessione per
te, usando un **provider della cronologia** (un componente che carica e salva i messaggi)
chiamato `InMemoryHistoryProvider`. Questo blocco per gli appunti dura solo finché è in esecuzione il programma.

*Salvare una conversazione per usarla in seguito*

Per riprendere una conversazione dopo il riavvio dell'app, salva la sessione e ricaricala.
`to_dict()` converte la sessione, inclusa la cronologia, in dati semplici che puoi archiviare in formato JSON:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

L'agente può rispondere «Lisbona» perché la sessione ripristinata contiene ancora i messaggi
precedenti. In genere, un'app reale conserverebbe una sessione salvata per ogni utente in un database,
anziché in un file locale.

*Memoria a lungo termine con i provider di contesto*

A volte un agente dovrebbe ricordare un fatto tra *diverse* conversazioni, per esempio il
posto preferito di un viaggiatore. Un **provider di contesto** gestisce questa operazione. È una piccola classe con
due hook che Agent Framework richiama a ogni esecuzione:

• **`before_run`**: Viene eseguito prima della chiamata al modello. Usalo per aggiungere ciò che l'agente dovrebbe ricordare, ad esempio «Questo viaggiatore preferisce un posto vicino al finestrino».

• **`after_run`**: Viene eseguito dopo la risposta del modello. Usalo per individuare nuovi fatti che vale la pena conservare.

Ecco un semplice provider che ricorda un tipo di preferenza:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

Per usarlo, passa il provider a `as_agent()` con lo stesso `client` che hai creato all'
inizio di questa lezione:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

La seconda esecuzione avvia una nuova sessione, quindi non può vedere la prima conversazione. L'
agente suggerisce comunque un posto vicino al finestrino, perché `before_run` ha aggiunto la preferenza salvata
alle sue istruzioni. Anche le sessioni continuano a funzionare come prima: Agent Framework aggiunge automaticamente il proprio
provider della cronologia integrato, a meno che tu non ne fornisca uno personalizzato.

Questo esempio conserva le preferenze in memoria per tutti gli utenti, il che va bene per imparare.
In un'app reale, le salveresti in un database, separatamente per ogni utente. I servizi di memoria già pronti si integrano
allo stesso modo. Per esempio, il pacchetto facoltativo `agent-framework-mem0` pacchetto (in versione preliminare
al momento della stesura) fornisce `Mem0ContextProvider`, che archivia i ricordi in
[Mem0](../13-agent-memory/README.md#mem0).

**Osservabilità degli agenti**

L'osservabilità è importante per creare sistemi agentici affidabili e manutenibili. MAF si integra con OpenTelemetry per fornire tracce e metriche che migliorano l'osservabilità.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### Flussi di lavoro

MAF offre flussi di lavoro con passaggi predefiniti per completare un'attività e che includono agenti IA come componenti di tali passaggi.

I flussi di lavoro sono composti da diversi componenti che consentono di controllare meglio il flusso di esecuzione. Inoltre, permettono di usare **l'orchestrazione multi-agente** e il **checkpointing** per salvare lo stato dei flussi di lavoro.

I componenti fondamentali di un flusso di lavoro sono:

**Executor**

Gli executor ricevono messaggi in ingresso, svolgono le attività assegnate e producono un messaggio in uscita. In questo modo fanno avanzare il flusso di lavoro verso il completamento dell'attività complessiva. Possono essere agenti IA o logica personalizzata.

**Archi**

Gli archi definiscono il flusso dei messaggi in un flusso di lavoro. Possono essere:

*Archi diretti* - Semplici connessioni uno a uno tra executor:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Archi condizionali* - Si attivano quando viene soddisfatta una determinata condizione. Per esempio, se le camere dell'hotel non sono disponibili, un executor può suggerire altre opzioni.

*Archi switch-case* - Indirizzano i messaggi a executor diversi in base a condizioni definite. Per esempio, se un cliente che viaggia dispone di un accesso prioritario, le sue attività vengono gestite tramite un altro flusso di lavoro.

*Archi fan-out* - Inviano un messaggio a più destinazioni.

*Archi fan-in* - Raccolgono messaggi da diversi executor e li inviano a un'unica destinazione.

**Eventi**

Per migliorare l'osservabilità dei flussi di lavoro, MAF offre eventi integrati per l'esecuzione, tra cui:

- `WorkflowStartedEvent`  - Inizia l'esecuzione del flusso di lavoro
- `WorkflowOutputEvent` - Il flusso di lavoro produce un output
- `WorkflowErrorEvent` - Il flusso di lavoro riscontra un errore
- `ExecutorInvokeEvent`  - Un executor inizia l'elaborazione
- `ExecutorCompleteEvent`  - Un executor termina l'elaborazione
- `RequestInfoEvent` - Viene inviata una richiesta

## Pattern avanzati di MAF

Le sezioni precedenti trattano i concetti chiave di Microsoft Agent Framework. Quando crei agenti più complessi, valuta questi pattern avanzati:

- **Composizione del middleware**: Collega più gestori middleware (registrazione, autenticazione, limitazione della frequenza) usando il middleware delle funzioni e della chat per controllare con precisione il comportamento degli agenti.
- **Checkpointing dei flussi di lavoro**: Usa gli eventi e la serializzazione dei flussi di lavoro per salvare e riprendere processi agentici di lunga durata.
- **Selezione dinamica degli strumenti**: Combina RAG sulle descrizioni degli strumenti con la registrazione degli strumenti di MAF per presentare solo quelli pertinenti a ogni query.
- **Passaggio di consegne tra più agenti**: Usa gli archi dei flussi di lavoro e l'instradamento condizionale per orchestrare i passaggi di consegne tra agenti specializzati.

## Ospitare agenti LangChain / e LangGraph su Microsoft Foundry

Microsoft Agent Framework è **interoperabile tra framework** — non sei limitato agli agenti scritti con MAF. Se hai già un agente creato con **LangChain** o **LangGraph**, puoi eseguirlo come **agente ospitato in Microsoft Foundry** in modo che Foundry gestisca l'ambiente di esecuzione, le sessioni, la scalabilità, l'identità e gli endpoint di protocollo, mentre la logica dell'agente rimane in LangGraph.

Questo si ottiene con il `langchain_azure_ai.agents.hosting` pacchetto, che espone un grafo LangGraph compilato tramite gli stessi protocolli utilizzati dagli agenti ospitati in Foundry.

**1. Installa l'extra per l'hosting:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

L'extra `hosting` installa le librerie di protocollo di Foundry: `azure-ai-agentserver-responses` (compatibile con OpenAI `/responses` endpoint) e `azure-ai-agentserver-invocations` (generico `/invocations` endpoint).

**2. Scegli un protocollo di hosting:**

| Protocollo | Classe host | Endpoint | Usalo quando |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Vuoi chat compatibile con OpenAI, streaming, cronologia delle risposte e gestione dei thread di conversazione: è l'opzione predefinita consigliata per gli agenti conversazionali. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Hai bisogno di una struttura JSON personalizzata, di un endpoint in stile webhook o di elaborazione non conversazionale. |

Poiché l'API **Responses è l'API principale per lo sviluppo di agenti in Foundry**, inizia con `ResponsesHostServer` per la maggior parte degli agenti.

**3. Configura le variabili di ambiente** (`az login` prima, così `DefaultAzureCredential` può autenticarsi):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Quando in seguito l'agente viene eseguito come agente ospitato in Foundry, la piattaforma inserisce automaticamente `FOUNDRY_PROJECT_ENDPOINT` automaticamente.

**4. Esponi un agente LangGraph tramite il protocollo Responses:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

Eseguilo localmente con `python main.py`, quindi invia una richiesta Responses a `http://localhost:8088/responses`.

**Comportamenti chiave:**

- **Conversazioni**: I client proseguono una conversazione passando `previous_response_id` o un `conversation` ID. Se il grafo è compilato con un checkpointer di LangGraph, Foundry associa lo stato della conversazione al checkpoint (usa un checkpointer durevole in produzione; `MemorySaver` è sufficiente per i test locali).
- **Intervento umano nel ciclo**: Se il grafo usa `interrupt()`, `ResponsesHostServer` rende visibile l'interruzione in sospeso come elemento `function_call` / `mcp_approval_request` e i client riprendono con un elemento corrispondente `function_call_output` / `mcp_approval_response`.
- **Distribuisci in Foundry**: Questo `ResponsesHostServer` esempio locale non è, di per sé, un modello di distribuzione per Foundry. Per una distribuzione effettiva, segui l'attuale [guida introduttiva agli agenti ospitati](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), seleziona il percorso LangChain/LangGraph e usa l'esempio gestito di [agente ospitato in Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). La distribuzione richiede il ruolo **Foundry Project Manager** e ulteriori prerequisiti del progetto; esamina il modello prima di creare le risorse.

Una versione eseguibile in locale di questo esempio si trova in [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Per la guida completa all'hosting di LangGraph, che include il protocollo Invocations, gli schemi di richiesta personalizzati e la risoluzione dei problemi, consulta [Ospitare agenti LangGraph come agenti ospitati in Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Esempi di codice 

Gli esempi di codice per Microsoft Agent Framework sono disponibili in questo repository nella cartella `xx-python-agent-framework` e nei `xx-dotnet-agent-framework` file.

## Hai altre domande su Microsoft Agent Framework?

Unisciti al [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle sessioni di ricevimento e ricevere risposte alle tue domande sugli agenti di intelligenza artificiale.
## Lezione precedente

[Memoria per gli agenti di intelligenza artificiale](../13-agent-memory/README.md)

## Lezione successiva

[Creazione di agenti per l'uso del computer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->