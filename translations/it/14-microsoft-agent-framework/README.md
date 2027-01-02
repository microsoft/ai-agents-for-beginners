# Esplorare Microsoft Agent Framework

![Agent Framework](../../../translated_images/it/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduzione

In questa lezione vedremo:

- Comprendere Microsoft Agent Framework: funzionalità principali e valore  
- Esplorare i concetti chiave di Microsoft Agent Framework
- Pattern avanzati di MAF: workflow, middleware e memoria

## Obiettivi di apprendimento

Al termine di questa lezione, saprai:

- Creare agenti IA pronti per la produzione usando Microsoft Agent Framework
- Applicare le funzionalità principali di Microsoft Agent Framework ai tuoi casi d'uso agentici
- Usare pattern avanzati, inclusi workflow, middleware e osservabilità

## Esempi di codice 

Gli esempi di codice per [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) si trovano in questo repository nei file `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Comprendere Microsoft Agent Framework

![Introduzione al framework](../../../translated_images/it/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) è il framework unificato di Microsoft per creare agenti IA. Offre la flessibilità necessaria per affrontare la grande varietà di casi d'uso agentici presenti sia negli ambienti di produzione sia in quelli di ricerca, tra cui:

- **Orchestrazione sequenziale degli agenti** negli scenari in cui sono necessari workflow passo dopo passo.
- **Orchestrazione concorrente** negli scenari in cui gli agenti devono completare attività contemporaneamente.
- **Orchestrazione in chat di gruppo** negli scenari in cui gli agenti possono collaborare a un'attività.
- **Orchestrazione con passaggio di consegne** negli scenari in cui gli agenti si passano l'attività a vicenda man mano che vengono completate le sottoattività.
- **Orchestrazione magnetica** negli scenari in cui un agente manager crea e modifica un elenco di attività e coordina gli agenti secondari per completarle.

Per portare gli agenti IA in produzione, MAF include anche funzionalità per:

- **Osservabilità** tramite OpenTelemetry, che consente di monitorare ogni azione dell'agente IA, comprese le chiamate agli strumenti, le fasi di orchestrazione, i flussi di ragionamento e le prestazioni attraverso i dashboard di Microsoft Foundry.
- **Sicurezza** grazie all'hosting nativo degli agenti in Microsoft Foundry, che include controlli di sicurezza come l'accesso basato sui ruoli, la gestione dei dati privati e la sicurezza dei contenuti integrata.
- **Durabilità**, poiché i thread e i workflow degli agenti possono essere sospesi, ripresi e ripristinati dopo gli errori, consentendo processi di lunga durata.
- **Controllo**, poiché sono supportati workflow con intervento umano, in cui le attività vengono contrassegnate come soggette ad approvazione umana.

Microsoft Agent Framework punta inoltre all'interoperabilità:

- **Indipendenza dal cloud**: gli agenti possono essere eseguiti in container, on-premises e in diversi cloud.
- **Indipendenza dal provider**: gli agenti possono essere creati usando l'SDK che preferisci, inclusi Azure OpenAI e OpenAI
- **Integrazione di standard aperti**: gli agenti possono usare protocolli come Agent-to-Agent(A2A) e Model Context Protocol (MCP) per individuare e usare altri agenti e strumenti.
- **Plugin e connettori**: è possibile connettersi a servizi di dati e memoria come Microsoft Fabric, SharePoint, Pinecone e Qdrant.

Vediamo come queste funzionalità si applicano ad alcuni dei concetti fondamentali di Microsoft Agent Framework.

Esegui localmente il codice di Microsoft Agent Framework, distribuiscilo in Microsoft Foundry come agente ospitato oppure collegalo a un agente prompt di Foundry. Usare un agente prompt significa che Foundry gestisce l'orchestrazione dell'agente; distribuire un agente ospitato significa che il tuo codice gestisce l'orchestrazione, mentre Foundry si occupa dell'hosting. Consulta [Tipi di agenti Microsoft a colpo d'occhio nella Lezione 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) per distinguere la scelta del framework da quelle relative all'ambiente di esecuzione e all'hosting.

## Concetti chiave di Microsoft Agent Framework

### Agenti

![Agent Framework](../../../translated_images/it/agent-components.410a06daf87b4fef.webp)

**Creazione degli agenti**

Per creare un agente, si definisce il servizio di inferenza (provider LLM), un
insieme di istruzioni da seguire per l'agente IA e un `name` assegnato.
Installa le dipendenze del corso e configura il tuo progetto Microsoft Foundry
seguendo la [guida alla configurazione del corso](../00-course-setup/README.md) prima di eseguire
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

Agent Framework include anche due client OpenAI. La differenza tra loro riguarda l'API
che chiamano:

• **`OpenAIChatClient`**: usa l'API Responses, l'API più recente usata in questo corso per agenti e strumenti.

• **`OpenAIChatCompletionClient`**: usa l'API Chat Completions, la vecchia API «invia messaggi, ricevi un messaggio», ancora utilizzata da molte app esistenti.

In questo corso, entrambi i client si connettono a una distribuzione di modelli in Microsoft Foundry. Si passano
loro `azure_endpoint` e `credential`, usando i valori `AZURE_OPENAI_ENDPOINT` e
`AZURE_OPENAI_DEPLOYMENT` della [guida alla configurazione del corso](../00-course-setup/README.md):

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

Se non sai quale scegliere, scegli `OpenAIChatClient`. Il valore `model` corrisponde al
nome della tua distribuzione Foundry, quindi segue il
[calendario di ritiro dei modelli di Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
e non quello di OpenAI.

Per un endpoint Chat Completions compatibile con OpenAI, specifica l'URL di base e il modello.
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

Usa `agent.run()` per una risposta completa. Per ricevere gli aggiornamenti man mano che arrivano,
scorri `agent.run(..., stream=True)`.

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

È utile nei casi in cui siano necessari modelli o strumenti specifici per completare un'attività dell'utente.

**Strumenti**

Gli strumenti possono essere definiti durante la definizione dell'agente:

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

oppure durante l'esecuzione dell'agente:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sessioni degli agenti**

Usa `agent.create_session()` e passa la stessa sessione a ogni esecuzione per mantenere
lo stato della conversazione tra i vari turni. Un'esecuzione senza sessione non condivide il contesto
con un'esecuzione successiva.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Puoi quindi serializzare la sessione per conservarla e riutilizzarla in seguito:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware degli agenti**

Gli agenti interagiscono con strumenti e LLM per completare le attività degli utenti. In alcuni scenari, vogliamo eseguire o monitorare azioni intermedie durante queste interazioni. Il middleware degli agenti ci permette di farlo tramite:

*Middleware delle funzioni*

Questo middleware ci consente di eseguire un'azione tra l'agente e una funzione/strumento che verrà chiamato. Per esempio, può essere usato quando si desidera registrare la chiamata alla funzione.

Nel codice seguente, `next` stabilisce se deve essere chiamato il middleware successivo o la funzione vera e propria.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Middleware delle chat*

Questo middleware ci consente di eseguire o registrare un'azione tra l'agente e le richieste inviate all'LLM.

Contiene informazioni importanti, come `messages` inviati al servizio IA.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**Memoria degli agenti**

Nella [lezione sulla memoria degli agenti](../13-agent-memory/README.md), hai visto perché la memoria è importante:
permette a un agente di ricordare ciò che gli hai detto, così non devi ripeterti.
Microsoft Agent Framework offre tre componenti di base per la memoria, ciascuno dei quali
si basa sul precedente. Non è necessario usarli tutti e tre subito. Inizia con le sessioni e
aggiungi gli altri quando l'agente ne avrà bisogno.

*Memoria a breve termine con le sessioni*

Una **sessione** conserva la cronologia di una conversazione. Immaginala come un blocco appunti che l'agente
usa mentre parlate. Hai già visto le sessioni nella sezione Sessioni degli agenti qui sopra:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Non occorre configurare altro. Agent Framework conserva i messaggi nella sessione
usando un **provider della cronologia** integrato (un componente che carica e salva i messaggi)
chiamato `InMemoryHistoryProvider`. Questo blocco appunti dura solo finché il programma è in esecuzione.

*Salvare una conversazione per usarla in seguito*

Per continuare una conversazione dopo il riavvio dell'app, salva la sessione e caricala di nuovo.
`to_dict()` trasforma la sessione, compresa la sua cronologia, in dati semplici che puoi salvare come JSON:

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

L'agente può rispondere «Lisbona» perché la sessione ripristinata conserva i messaggi
precedenti. In un'app reale, di solito si conserverebbe una sessione salvata per ogni utente in un database,
anziché in un file locale.

*Memoria a lungo termine con i provider di contesto*

A volte un agente dovrebbe ricordare un'informazione anche tra conversazioni *diverse*, come il
posto preferito di un viaggiatore. A questo serve un **provider di contesto**. È una piccola classe con
due hook che Agent Framework richiama a ogni esecuzione:

• **`before_run`**: viene eseguito prima della chiamata al modello. Usalo per aggiungere ciò che l'agente dovrebbe ricordare, ad esempio «Questo viaggiatore preferisce un posto vicino al finestrino».

• **`after_run`**: viene eseguito dopo la risposta del modello. Usalo per individuare nuove informazioni utili da conservare.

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

Per usarlo, passa il provider a `as_agent()` insieme allo stesso `client` che hai creato all'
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
agente continua a suggerire un posto vicino al finestrino perché `before_run` ha aggiunto la preferenza salvata
alle istruzioni. Anche le sessioni continuano a funzionare come prima: Agent Framework aggiunge automaticamente il
provider della cronologia integrato, a meno che tu non ne fornisca uno tuo.

In questo esempio le preferenze vengono conservate in memoria per tutti gli utenti, il che va bene per imparare.
In un'app reale, le salveresti per ciascun utente in un database. Anche i servizi di memoria già pronti si integrano
allo stesso modo. Per esempio, il pacchetto facoltativo `agent-framework-mem0` (in anteprima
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

### Workflow

MAF offre workflow composti da passaggi predefiniti per completare un'attività, che includono agenti IA come componenti di tali passaggi.

I workflow sono costituiti da vari componenti che consentono un maggiore controllo del flusso. Consentono inoltre l'**orchestrazione multi-agente** e la **creazione di checkpoint** per salvare gli stati del workflow.

I componenti principali di un workflow sono:

**Executor**

Gli executor ricevono messaggi in ingresso, svolgono le attività assegnate e producono un messaggio in uscita. In questo modo fanno avanzare il workflow verso il completamento dell'attività complessiva. Gli executor possono essere agenti IA o logica personalizzata.

**Archi**

Gli archi definiscono il flusso dei messaggi in un workflow. Possono essere:

*Archi diretti* - Connessioni semplici uno a uno tra executor:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Archi condizionali* - Si attivano quando viene soddisfatta una determinata condizione. Per esempio, se le camere dell'hotel non sono disponibili, un executor può suggerire altre opzioni.

*Archi switch-case* - Indirizzano i messaggi a executor diversi in base a condizioni definite. Per esempio, se un cliente in viaggio ha accesso prioritario, le sue attività verranno gestite tramite un altro workflow.

*Archi fan-out* - Inviano un messaggio a più destinazioni.

*Archi fan-in* - Raccolgono messaggi da più executor e li inviano a un'unica destinazione.

**Eventi**

Controlla `event.type` su ogni `WorkflowEvent` per vedere cosa è successo:

- `started` - L'esecuzione del workflow ha inizio
- `output` - Il workflow produce un output in `event.data`
- `failed` - Il workflow termina con un errore
- `executor_invoked` - Un executor inizia l'elaborazione
- `executor_completed` - Un executor termina l'elaborazione
- `request_info` - Un executor richiede un input. Usa `event.request_id` per inviare la risposta.

## Pattern avanzati di MAF

Le sezioni precedenti illustrano i concetti chiave di Microsoft Agent Framework. Man mano che crei agenti più complessi, ecco alcuni pattern avanzati da prendere in considerazione:

- **Composizione del middleware**: combina più gestori middleware (registrazione, autenticazione, limitazione della frequenza) usando il middleware delle funzioni e delle chat per controllare in modo preciso il comportamento degli agenti.
- **Checkpointing dei workflow**: usa gli eventi del workflow e la serializzazione per salvare e riprendere processi degli agenti di lunga durata.
- **Selezione dinamica degli strumenti**: combina la RAG sulle descrizioni degli strumenti con la registrazione degli strumenti di MAF per mostrare solo quelli pertinenti per ogni query.
- **Passaggio di consegne tra più agenti**: usa gli archi del workflow e l'instradamento condizionale per orchestrare il passaggio di consegne tra agenti specializzati.

## Hosting di agenti LangChain / LangGraph in Microsoft Foundry

Microsoft Agent Framework è **interoperabile con i framework**: non sei limitato agli agenti scritti con MAF. Se hai già un agente creato con **LangChain** o **LangGraph**, puoi eseguirlo come **agente ospitato in Microsoft Foundry**, così Foundry gestisce per te il runtime, le sessioni, la scalabilità, l'identità e gli endpoint del protocollo, mentre la logica dell'agente rimane in LangGraph.

Questo si ottiene con il pacchetto `langchain_azure_ai.agents.hosting`, che espone un grafo LangGraph compilato tramite gli stessi protocolli usati dagli agenti ospitati in Foundry.

**1. Installa l'extra per l'hosting:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

L'extra `hosting` installa le librerie di protocollo di Foundry: `azure-ai-agentserver-responses` (l'endpoint `/responses` compatibile con OpenAI) e `azure-ai-agentserver-invocations` (l'endpoint `/invocations` generico).

**2. Scegli un protocollo di hosting:**

| Protocollo | Classe host | Endpoint | Da usare quando |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Vuoi chat compatibile con OpenAI, streaming, cronologia delle risposte e gestione dei thread di conversazione: l'opzione predefinita consigliata per gli agenti conversazionali. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Hai bisogno di una struttura JSON personalizzata, di un endpoint in stile webhook o di elaborazione non conversazionale. |

Poiché **l'API Responses è l'API principale per lo sviluppo di agenti in Foundry**, per la maggior parte degli agenti inizia con `ResponsesHostServer`.

**3. Configura le variabili di ambiente** (`az login` per prima, in modo che `DefaultAzureCredential` possa autenticarsi):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Quando in seguito l'agente viene eseguito come agente ospitato in Foundry, la piattaforma inserisce automaticamente `FOUNDRY_PROJECT_ENDPOINT`.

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

- **Conversazioni**: i client proseguono una conversazione passando `previous_response_id` o un ID `conversation`. Se il grafo è compilato con un checkpointing LangGraph, Foundry associa lo stato della conversazione al checkpoint (in produzione usa un checkpointing durevole; `MemorySaver` va bene per i test locali).
- **Intervento umano**: se il grafo usa `interrupt()` di LangGraph, `ResponsesHostServer` espone l'interruzione in sospeso come elemento `function_call` / `mcp_approval_request` di Responses, e i client riprendono con un `function_call_output` / `mcp_approval_response` corrispondente.
- **Distribuzione in Foundry**: questo esempio locale `ResponsesHostServer` non è, da solo, un modello per la distribuzione in Foundry. Per una distribuzione effettiva, segui l'[avvio rapido aggiornato per gli agenti ospitati](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), seleziona il percorso LangChain/LangGraph e usa l'[esempio mantenuto per gli agenti ospitati in Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). La distribuzione richiede il ruolo **Foundry Project Manager** e ulteriori prerequisiti del progetto; esamina il modello prima di effettuare il provisioning delle risorse.

Una versione eseguibile localmente di questo esempio è disponibile in [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Per la guida completa all'hosting di LangGraph, che include il protocollo Invocations, gli schemi di richiesta personalizzati e la risoluzione dei problemi, consulta [Ospitare agenti LangGraph come agenti ospitati in Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Esempi di codice 

Gli esempi di codice per Microsoft Agent Framework sono disponibili in questo repository nei file `xx-python-agent-framework` e `xx-dotnet-agent-framework`.

## Altre domande su Microsoft Agent Framework?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle sessioni di ricevimento e ricevere risposte alle tue domande sugli agenti di intelligenza artificiale.
## Lezione precedente

[Memoria per gli agenti di intelligenza artificiale](../13-agent-memory/README.md)

## Lezione successiva

[Creazione di agenti per l'uso del computer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->