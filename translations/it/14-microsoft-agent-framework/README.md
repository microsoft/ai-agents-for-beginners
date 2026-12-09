# Esplorare Microsoft Agent Framework

![Agent Framework](../../../translated_images/it/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduzione

In questa lezione vedremo:

- Comprendere Microsoft Agent Framework: funzionalità principali e valore  
- Esplorare i concetti chiave di Microsoft Agent Framework
- Pattern MAF avanzati: workflow, middleware e memoria

## Obiettivi di apprendimento

Al termine di questa lezione saprai:

- Creare agenti IA pronti per la produzione usando Microsoft Agent Framework
- Applicare le funzionalità principali di Microsoft Agent Framework ai tuoi casi d'uso agentici
- Usare pattern avanzati, inclusi workflow, middleware e osservabilità

## Esempi di codice 

Gli esempi di codice per [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) si trovano in questo repository nei file `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Comprendere Microsoft Agent Framework

![Framework Intro](../../../translated_images/it/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) è il framework unificato di Microsoft per la creazione di agenti IA. Offre la flessibilità necessaria per affrontare l'ampia varietà di casi d'uso agentici presenti sia negli ambienti di produzione sia in quelli di ricerca, tra cui:

- **Orchestrazione sequenziale degli agenti** negli scenari in cui sono necessari workflow passo dopo passo.
- **Orchestrazione concorrente** negli scenari in cui gli agenti devono completare attività contemporaneamente.
- **Orchestrazione tramite chat di gruppo** negli scenari in cui gli agenti possono collaborare a un'unica attività.
- **Orchestrazione con passaggio di consegne** negli scenari in cui gli agenti si passano l'attività man mano che vengono completate le sottoattività.
- **Orchestrazione magnetica** negli scenari in cui un agente manager crea e modifica un elenco di attività e coordina gli agenti secondari per completare l'attività.

Per portare gli agenti IA in produzione, MAF include anche funzionalità per:

- **Osservabilità** tramite OpenTelemetry, che consente di monitorare ogni azione dell'agente IA, incluse le invocazioni degli strumenti, i passaggi di orchestrazione, i flussi di ragionamento e le prestazioni, attraverso i dashboard di Microsoft Foundry.
- **Sicurezza** ospitando gli agenti in modo nativo su Microsoft Foundry, che include controlli di sicurezza come l'accesso basato sui ruoli, la gestione dei dati privati e la sicurezza dei contenuti integrata.
- **Durabilità**, poiché i thread degli agenti e i workflow possono essere messi in pausa, ripresi e ripristinati dagli errori, consentendo l'esecuzione di processi più lunghi.
- **Controllo**, poiché sono supportati workflow con intervento umano, in cui le attività vengono contrassegnate come soggette ad approvazione umana.

Microsoft Agent Framework è inoltre progettato per garantire l'interoperabilità:

- **Indipendenza dal cloud**: gli agenti possono essere eseguiti in container, on-premises e su più cloud diversi.
- **Indipendenza dal provider**: gli agenti possono essere creati usando l'SDK che preferisci, inclusi Azure OpenAI e OpenAI
- **Integrazione di standard aperti**: gli agenti possono usare protocolli come Agent-to-Agent(A2A) e Model Context Protocol (MCP) per individuare e usare altri agenti e strumenti.
- **Plugin e connettori**: è possibile connettersi a servizi di dati e memoria come Microsoft Fabric, SharePoint, Pinecone e Qdrant.

Vediamo come queste funzionalità vengono applicate ad alcuni dei concetti fondamentali di Microsoft Agent Framework.

Esegui il codice di Microsoft Agent Framework localmente, distribuiscilo in Microsoft Foundry come agente ospitato oppure connettilo a un agente prompt di Foundry. Usare un agente prompt significa che Foundry gestisce l'orchestrazione dell'agente; distribuire un agente ospitato significa che il tuo codice gestisce l'orchestrazione, mentre Foundry ne gestisce l'hosting. Consulta [I tipi di agenti Microsoft in breve nella Lezione 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) per distinguere la scelta del framework dalle scelte relative al runtime e all'hosting.

## Concetti chiave di Microsoft Agent Framework

### Agenti

![Agent Framework](../../../translated_images/it/agent-components.410a06daf87b4fef.webp)

**Creazione di agenti**

La creazione di un agente consiste nel definire il servizio di inferenza (provider LLM), un
insieme di istruzioni che l'agente IA deve seguire e un `name` assegnato.
Installa le dipendenze del corso e configura il progetto Microsoft Foundry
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

Per un endpoint Azure OpenAI autonomo, consulta l'[esempio Azure OpenAI della Lezione 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Se usi anche OpenAI, imposta `OPENAI_API_KEY` nel tuo ambiente. `OpenAIChatClient`
usa l'API Responses e `OpenAIChatCompletionClient` usa l'API Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Per un endpoint Chat Completions compatibile con OpenAI, specificane l'URL di base e il modello.
Questo esempio [MiniMax](https://platform.minimaxi.com/) richiede anche `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Per gli agenti remoti che usano il protocollo A2A, consulta l'[esempio A2A della Lezione 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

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

Ogni esecuzione dell'agente può anche avere opzioni per personalizzare parametri come `max_tokens` usato dall'agente, `tools` che l'agente può chiamare e persino lo stesso `model` usato per l'agente.

Ciò è utile nei casi in cui sono necessari modelli o strumenti specifici per completare l'attività di un utente.

**Strumenti**

Gli strumenti possono essere definiti sia durante la definizione dell'agente:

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

sia durante l'esecuzione dell'agente:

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

Gli agenti interagiscono con strumenti e LLM per completare le attività degli utenti. In alcuni scenari, vogliamo eseguire o monitorare operazioni intermedie durante queste interazioni. Il middleware degli agenti ci permette di farlo tramite:

*Middleware delle funzioni*

Questo middleware ci permette di eseguire un'azione tra l'agente e una funzione o uno strumento che sta per chiamare. Ad esempio, può essere usato quando si desidera registrare la chiamata alla funzione.

Nel codice qui sotto, `next` definisce se chiamare il middleware successivo o la funzione vera e propria.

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

*Middleware delle chat*

Questo middleware ci permette di eseguire o registrare un'azione tra l'agente e le richieste inviate all'LLM.

Contiene informazioni importanti, come `messages` inviate al servizio IA.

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

Come trattato nella lezione `Agentic Memory`, la memoria è un elemento importante per consentire all'agente di operare in contesti diversi. MAF offre diversi tipi di memoria:

*Archiviazione in memoria*

È la memoria archiviata nelle sessioni durante l'esecuzione dell'applicazione.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Messaggi persistenti*

Questa memoria viene usata per archiviare la cronologia delle conversazioni tra sessioni diverse. Si definisce usando `chat_message_store_factory` :

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*Memoria dinamica*

Questa memoria viene aggiunta al contesto prima dell'esecuzione degli agenti. Può essere archiviata in servizi esterni come mem0:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**Osservabilità degli agenti**

L'osservabilità è importante per creare sistemi agentici affidabili e manutenibili. MAF si integra con OpenTelemetry per fornire tracce e metriche e migliorare l'osservabilità.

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

### Workflow

MAF offre workflow composti da passaggi predefiniti per completare un'attività, che includono agenti IA come componenti di tali passaggi.

I workflow sono composti da diversi componenti che consentono un migliore controllo del flusso. Consentono inoltre l'**orchestrazione multi-agente** e la **creazione di checkpoint** per salvare gli stati del workflow.

I componenti fondamentali di un workflow sono:

**Executor**

Gli executor ricevono messaggi di input, svolgono le attività assegnate e producono un messaggio di output. In questo modo fanno avanzare il workflow verso il completamento dell'attività più ampia. Gli executor possono essere agenti IA oppure logica personalizzata.

**Archi**

Gli archi definiscono il flusso dei messaggi in un workflow. Possono essere:

*Archi diretti* - Connessioni semplici uno a uno tra executor:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Archi condizionali* - Si attivano al verificarsi di una determinata condizione. Ad esempio, quando le camere d'albergo non sono disponibili, un executor può suggerire altre opzioni.

*Archi switch-case* - Indirizzano i messaggi a executor diversi in base a condizioni definite. Ad esempio, se un cliente in viaggio ha accesso prioritario, le sue attività verranno gestite tramite un altro workflow.

*Archi fan-out* - Inviano un messaggio a più destinazioni.

*Archi fan-in* - Raccolgono più messaggi da executor diversi e li inviano a un'unica destinazione.

**Eventi**

Per migliorare l'osservabilità dei workflow, MAF offre eventi integrati per l'esecuzione, tra cui:

- `WorkflowStartedEvent`  - Inizia l'esecuzione del workflow
- `WorkflowOutputEvent` - Il workflow produce un output
- `WorkflowErrorEvent` - Il workflow rileva un errore
- `ExecutorInvokeEvent`  - L'executor inizia l'elaborazione
- `ExecutorCompleteEvent`  -  L'executor termina l'elaborazione
- `RequestInfoEvent` - Viene inviata una richiesta

## Pattern MAF avanzati

Le sezioni precedenti illustrano i concetti chiave di Microsoft Agent Framework. Man mano che crei agenti più complessi, considera questi pattern avanzati:

- **Composizione del middleware**: concatena più gestori middleware (registrazione, autenticazione, limitazione della frequenza) usando il middleware delle funzioni e delle chat per un controllo granulare sul comportamento degli agenti.
- **Checkpointing dei workflow**: usa gli eventi del workflow e la serializzazione per salvare e riprendere processi agentici di lunga durata.
- **Selezione dinamica degli strumenti**: combina RAG sulle descrizioni degli strumenti con la registrazione degli strumenti di MAF per presentare solo quelli pertinenti a ogni query.
- **Passaggio di consegne tra più agenti**: usa gli archi del workflow e l'instradamento condizionale per orchestrare i passaggi di consegne tra agenti specializzati.

## Hosting di agenti LangChain / LangGraph su Microsoft Foundry

Microsoft Agent Framework è **interoperabile con altri framework**: non sei limitato agli agenti scritti con MAF. Se hai già creato un agente con **LangChain** o **LangGraph**, puoi eseguirlo come **agente ospitato in Microsoft Foundry**, in modo che Foundry gestisca per te runtime, sessioni, scalabilità, identità ed endpoint di protocollo, mentre la logica dell'agente rimane in LangGraph.

Questo si ottiene con il pacchetto `langchain_azure_ai.agents.hosting`, che espone un grafo LangGraph compilato attraverso gli stessi protocolli usati dagli agenti ospitati in Foundry.

**1. Installa l'estensione per l'hosting:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

L'estensione `hosting` installa le librerie di protocollo di Foundry: `azure-ai-agentserver-responses` (l'endpoint `/responses` compatibile con OpenAI) e `azure-ai-agentserver-invocations` (l'endpoint `/invocations` generico).

**2. Scegli un protocollo di hosting:**

| Protocollo | Classe host | Endpoint | Da usare quando |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Vuoi chat compatibile con OpenAI, streaming, cronologia delle risposte e thread di conversazione: l'impostazione predefinita consigliata per gli agenti conversazionali. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Ti serve una struttura JSON personalizzata, un endpoint in stile webhook o un'elaborazione non conversazionale. |

Poiché **l'API Responses è l'API principale per lo sviluppo di agenti in Foundry**, inizia con `ResponsesHostServer` per la maggior parte degli agenti.

**3. Configura le variabili di ambiente** (`az login` per prima, in modo che `DefaultAzureCredential` possa autenticarsi):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Quando l'agente verrà eseguito in seguito come agente ospitato in Foundry, la piattaforma inserirà automaticamente `FOUNDRY_PROJECT_ENDPOINT`.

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

**Comportamenti principali:**

- **Conversazioni**: i client continuano una conversazione passando `previous_response_id` o un ID `conversation`. Se il grafo è compilato con un checkpointer LangGraph, Foundry associa lo stato della conversazione al checkpoint (in produzione usa un checkpointer durevole; `MemorySaver` è adatto ai test locali).
- **Intervento umano**: se il grafo usa LangGraph `interrupt()`, `ResponsesHostServer` espone l'interruzione in sospeso come elemento Responses `function_call` / `mcp_approval_request` e i client riprendono con un `function_call_output` / `mcp_approval_response` corrispondente.
- **Distribuzione in Foundry**: questo esempio locale `ResponsesHostServer` non è, da solo, un modello per la distribuzione in Foundry. Per una distribuzione effettiva, segui la [guida introduttiva agli agenti ospitati](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) attuale, seleziona il percorso LangChain/LangGraph e usa l'[esempio gestito di agente ospitato in Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). La distribuzione richiede il ruolo **Foundry Project Manager** e ulteriori prerequisiti del progetto; consulta il modello prima di effettuare il provisioning delle risorse.

Una versione locale eseguibile di questo esempio è disponibile in [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Per la guida completa all'hosting di LangGraph, compresi il protocollo Invocations, gli schemi di richiesta personalizzati e la risoluzione dei problemi, consulta [Ospitare agenti LangGraph come agenti ospitati di Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Esempi di codice 

Gli esempi di codice per Microsoft Agent Framework si trovano in questo repository nei file `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Hai altre domande su Microsoft Agent Framework?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare agli orari di ricevimento e ricevere risposte alle tue domande sugli agenti IA.
## Lezione precedente

[Memoria per gli agenti IA](../13-agent-memory/README.md)

## Lezione successiva

[Creazione di agenti per l'uso del computer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->