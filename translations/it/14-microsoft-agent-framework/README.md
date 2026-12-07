# Esplorando Microsoft Agent Framework

![Agent Framework](../../../translated_images/it/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduzione

Questa lezione coprirà:

- Comprendere Microsoft Agent Framework: caratteristiche chiave e valore  
- Esplorare i concetti chiave di Microsoft Agent Framework
- Pattern avanzati di MAF: flussi di lavoro, middleware e memoria

## Obiettivi di apprendimento

Dopo aver completato questa lezione, saprai come:

- Costruire agenti AI pronti per la produzione utilizzando Microsoft Agent Framework
- Applicare le funzionalità principali di Microsoft Agent Framework ai tuoi casi d'uso agentici
- Usare pattern avanzati tra cui flussi di lavoro, middleware e osservabilità

## Esempi di codice 

Gli esempi di codice per [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) si trovano in questo repository nei file `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Comprendere Microsoft Agent Framework

![Introduzione al Framework](../../../translated_images/it/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) è il framework unificato di Microsoft per costruire agenti AI. Offre la flessibilità per affrontare la vasta gamma di casi d'uso agentici osservati sia in ambienti di produzione che di ricerca, inclusi:

- **Orchestrazione sequenziale** in scenari dove sono necessari flussi di lavoro passo dopo passo.
- **Orchestrazione concorrente** in scenari in cui gli agenti devono completare compiti simultaneamente.
- **Orchestrazione di chat di gruppo** in scenari dove gli agenti possono collaborare insieme su un unico compito.
- **Orchestrazione di consegna** in scenari dove gli agenti passano il compito l’uno all’altro man mano che i sottocompiti vengono completati.
- **Orchestrazione magnetica** in scenari dove un agente manager crea e modifica una lista di compiti e gestisce il coordinamento dei sub-agenti per completare il compito.

Per fornire Agenti AI in produzione, MAF include anche funzionalità per:

- **Osservabilità** tramite l’uso di OpenTelemetry dove ogni azione dell'Agente AI, inclusa l'invocazione degli strumenti, i passaggi di orchestrazione, i flussi di ragionamento e il monitoraggio delle prestazioni attraverso le dashboard di Microsoft Foundry.
- **Sicurezza** ospitando gli agenti in modo nativo su Microsoft Foundry che include controlli di sicurezza come accesso basato sui ruoli, gestione dei dati privati e sicurezza integrata dei contenuti.
- **Durabilità** poiché i thread degli agenti e i flussi di lavoro possono mettere in pausa, riprendere e recuperare da errori, abilitando processi di esecuzione più lunghi.
- **Controllo** poiché sono supportati flussi di lavoro con intervento umano dove i compiti sono contrassegnati come richiedenti approvazione umana.

Microsoft Agent Framework è inoltre focalizzato sull’interoperabilità tramite:

- **Essere cloud-agnostico** - Gli agenti possono girare in container, on-premises e su più cloud differenti.
- **Essere provider-agnostico** - Gli agenti possono essere creati attraverso il tuo SDK preferito includendo Azure OpenAI e OpenAI
- **Integrare standard aperti** - Gli agenti possono utilizzare protocolli come Agent-to-Agent (A2A) e Model Context Protocol (MCP) per scoprire e utilizzare altri agenti e strumenti.
- **Plugin e connettori** - Si possono effettuare connessioni a servizi di dati e memoria come Microsoft Fabric, SharePoint, Pinecone e Qdrant.

Vediamo come queste funzionalità sono applicate ad alcuni dei concetti di base di Microsoft Agent Framework.

Esegui il tuo codice Microsoft Agent Framework localmente, distribuiscilo su Microsoft Foundry come agente ospitato oppure collegalo a un agente prompt di Foundry. Usare un agente prompt significa che Foundry esegue l’orchestrazione di quell’agente; distribuire un agente ospitato significa che il tuo codice possiede l’orchestrazione mentre Foundry gestisce l’hosting. Rivedi [tipi di agenti Microsoft a colpo d’occhio nella Lezione 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) per distinguere la scelta del framework dalle scelte di runtime e hosting.

## Concetti chiave di Microsoft Agent Framework

### Agenti

![Agent Framework](../../../translated_images/it/agent-components.410a06daf87b4fef.webp)

**Creazione di agenti**

La creazione di un agente si esegue definendo il servizio di inferenza (Provider LLM), un
insieme di istruzioni che l'Agente AI deve seguire, e un `name` assegnato.
Installa le dipendenze del corso e configura il tuo progetto Microsoft Foundry
utilizzando la [guida all'installazione del corso](../00-course-setup/README.md) prima di eseguire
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

Per un endpoint Azure OpenAI standalone, vedi l'[esempio della Lezione 2 Azure OpenAI](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Se usi anche OpenAI, configura `OPENAI_API_KEY` nel tuo ambiente. `OpenAIChatClient`
usa l’API Responses e `OpenAIChatCompletionClient` usa l’API Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Per un endpoint Chat Completions compatibile con OpenAI, specifica la sua URL base e il modello.
Questo esempio [MiniMax](https://platform.minimaxi.com/) richiede anche `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Per agenti remoti che usano il protocollo A2A, vedi l'[esempio della Lezione 11 A2A](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Esecuzione degli agenti**

Usa `agent.run()` per una risposta completa. Per ricevere aggiornamenti in tempo reale,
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

Ogni esecuzione dell'agente può inoltre includere opzioni per personalizzare parametri come `max_tokens` usati dall’agente, `tools` che quell’agente può chiamare, e persino `model` stesso usato per l’agente.

Questo è utile in casi in cui modelli o strumenti specifici sono necessari per completare il compito dell’utente.

**Strumenti**

Gli strumenti possono essere definiti sia definendo l'agente:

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

sia durante l’esecuzione dell’agente:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sessioni agente**

Usa `agent.create_session()` e passa la stessa sessione a ogni esecuzione per mantenere
lo stato della conversazione attraverso i turni. Un'esecuzione senza sessione non condivide il contesto
con un'esecuzione successiva.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Puoi quindi serializzare la sessione per conservarla per usi futuri:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware agente**

Gli agenti interagiscono con strumenti e LLM per completare i compiti degli utenti. In certi scenari, vogliamo eseguire o tracciare azioni tra queste interazioni. Il middleware agente ci permette di farlo attraverso:

*Middleware Funzione*

Questo middleware ci consente di eseguire un’azione tra l’agente e una funzione/strumento che chiamerà. Un esempio è quando si vuole registrare un log sulla chiamata della funzione.

Nel codice qui sotto `next` definisce se chiamare il middleware successivo o la funzione vera e propria.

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

*Middleware Chat*

Questo middleware ci permette di eseguire o registrare un’azione tra l’agente e le richieste tra l’LLM.

Contiene informazioni importanti come le `messages` che vengono inviate al servizio AI.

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

**Memoria Agente**

Come trattato nella lezione `Agentic Memory`, la memoria è un elemento importante per permettere all’agente di operare su contesti diversi. MAF offre diversi tipi di memorie:

*Memoria in memoria*

Questa è la memoria memorizzata nelle sessioni durante l’esecuzione dell’applicazione.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Messaggi persistenti*

Questa memoria è usata per conservare la cronologia della conversazione attraverso diverse sessioni. È definita usando il `chat_message_store_factory`:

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

Questa memoria viene aggiunta al contesto prima che gli agenti vengano eseguiti. Queste memorie possono essere archiviate in servizi esterni come mem0:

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

**Osservabilità Agente**

L'osservabilità è importante per costruire sistemi agentici affidabili e manutenibili. MAF si integra con OpenTelemetry per fornire tracciamenti e misure per una migliore osservabilità.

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

MAF offre flussi di lavoro composti da passaggi predefiniti per completare un compito e includono agenti AI come componenti di tali passaggi.

I flussi di lavoro sono costituiti da componenti diversi che permettono un migliore controllo del flusso. I flussi di lavoro abilitano anche **orchestrazione multi-agente** e **checkpointing** per salvare stati di flusso di lavoro.

I componenti principali di un flusso di lavoro sono:

**Esecutori**

Gli esecutori ricevono messaggi di input, eseguono i compiti assegnati, e poi producono un messaggio di output. Questo fa avanzare il flusso di lavoro verso il completamento del compito più ampio. Gli esecutori possono essere un agente AI o una logica personalizzata.

**Connessioni (Edges)**

Le connessioni definiscono il flusso dei messaggi in un flusso di lavoro. Possono essere:

*Connessioni dirette* - Connessioni semplici uno-a-uno tra esecutori:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Connessioni condizionali* - Attivate dopo che una certa condizione è soddisfatta. Per esempio, quando le camere d’albergo non sono disponibili, un esecutore può suggerire altre opzioni.

*Connessioni switch-case* - Inoltra i messaggi a diversi esecutori basati su condizioni definite. Per esempio, se un cliente di viaggi ha accesso prioritario e i suoi compiti saranno gestiti tramite un altro flusso di lavoro.

*Connessioni fan-out* - Invia un messaggio a più destinatari.

*Connessioni fan-in* - Raccoglie più messaggi da diversi esecutori e li invia a un unico destinatario.

**Eventi**

Per fornire una migliore osservabilità nei flussi di lavoro, MAF offre eventi integrati per l'esecuzione, inclusi:

- `WorkflowStartedEvent`  - Inizio esecuzione del flusso di lavoro
- `WorkflowOutputEvent` - Il flusso di lavoro produce un output
- `WorkflowErrorEvent` - Il flusso di lavoro incontra un errore
- `ExecutorInvokeEvent`  - L'esecutore inizia l'elaborazione
- `ExecutorCompleteEvent`  -  L'esecutore termina l'elaborazione
- `RequestInfoEvent` - Una richiesta viene emessa

## Pattern Avanzati di MAF

Le sezioni precedenti coprono i concetti chiave di Microsoft Agent Framework. Mano a mano che costruisci agenti più complessi, considera questi pattern avanzati:

- **Composizione di middleware**: collega più gestori di middleware (logging, autenticazione, rate-limiting) usando middleware di funzione e chat per un controllo granulare sul comportamento dell’agente.
- **Checkpointing del flusso di lavoro**: usa eventi di flusso di lavoro e serializzazione per salvare e riprendere processi agenti a lunga esecuzione.
- **Selezione dinamica degli strumenti**: combina RAG sopra descrizioni degli strumenti con la registrazione strumenti di MAF per presentare solo gli strumenti rilevanti per ciascuna query.
- **Consegna multi-agente**: usa connessioni di flusso di lavoro e instradamento condizionale per orchestrare passaggi tra agenti specializzati.

## Hosting di agenti LangChain / LangGraph su Microsoft Foundry

Microsoft Agent Framework è **framework-interoperabile** — non sei limitato agli agenti scritti con MAF. Se hai un agente già costruito con **LangChain** o **LangGraph**, puoi eseguirlo come **agente ospitato Microsoft Foundry** così che Foundry gestisca runtime, sessioni, scalabilità, identità e endpoint di protocollo per te, mentre la logica del tuo agente rimane in LangGraph.

Questo si realizza con il pacchetto `langchain_azure_ai.agents.hosting`, che espone un grafo LangGraph compilato tramite gli stessi protocolli usati dagli agenti ospitati Foundry.

**1. Installa l’extra per l’hosting:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

L’extra `hosting` installa le librerie di protocollo Foundry: `azure-ai-agentserver-responses` (endpoint `/responses` compatibile con OpenAI) e `azure-ai-agentserver-invocations` (endpoint generico `/invocations`).

**2. Scegli un protocollo di hosting:**

| Protocollo | Classe host | Endpoint | Quando usarlo |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Vuoi chat compatibile con OpenAI, streaming, cronologia risposte e threading di conversazioni — il default raccomandato per agenti conversationali. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Hai bisogno di uno shape JSON personalizzato, un endpoint stile webhook o elaborazione non conversazionale. |

Poiché **Responses API è l’API primaria per sviluppo agent-style in Foundry**, inizia con `ResponsesHostServer` per la maggior parte degli agenti.

**3. Configura le variabili d'ambiente** (`az login` prima così `DefaultAzureCredential` può autenticarsi):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Quando l'agente verrà eseguito come agente ospitato in Foundry, la piattaforma inietterà `FOUNDRY_PROJECT_ENDPOINT` automaticamente.

**4. Esporre un agente LangGraph tramite il protocollo Responses:**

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

Eseguilo localmente con `python main.py`, poi invia una richiesta Responses a `http://localhost:8088/responses`.

**Comportamenti chiave:**

- **Conversazioni**: I client continuano una conversazione passando `previous_response_id` o un ID `conversation`. Se il tuo grafo è compilato con un checkpointer LangGraph, Foundry lega lo stato della conversazione al checkpoint (usa un checkpointer duraturo in produzione; `MemorySaver` va bene per test locali).
- **Intervento umano**: Se il tuo grafo usa LangGraph `interrupt()`, `ResponsesHostServer` mostra l’interruzione in sospeso come un elemento `function_call` / `mcp_approval_request` di Responses, e i client riprendono con un `function_call_output` / `mcp_approval_response` corrispondente.
- **Deploy su Foundry**: Usa Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (locale, richiede Docker), poi `azd provision` e `azd deploy`. Il deployment come agente ospitato richiede il ruolo **Foundry Project Manager**.

Una versione eseguibile di questo esempio si trova in [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Per la guida completa (protocollo Invocations, schemi di richiesta personalizzati e risoluzione problemi), vedi [Ospitare agenti LangGraph come agenti ospitati Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Esempi di codice 

Gli esempi di codice per Microsoft Agent Framework si trovano in questo repository nei file `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Hai altre domande su Microsoft Agent Framework?

Unisciti al [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle ore di ufficio e ottenere risposte alle tue domande sugli AI Agents.
## Lezione precedente

[Memoria per AI Agents](../13-agent-memory/README.md)

## Lezione successiva

[Creare Agent per l’uso del computer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->