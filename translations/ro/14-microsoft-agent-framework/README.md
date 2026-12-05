# Explorarea Microsoft Agent Framework

![Agent Framework](../../../translated_images/ro/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introducere

Această lecție va acoperi:

- Înțelegerea Microsoft Agent Framework: Caracteristici principale și valoare  
- Explorarea conceptelor cheie ale Microsoft Agent Framework
- Modele avansate MAF: Fluxuri de lucru, middleware și memorii

## Obiective de învățare

După finalizarea acestei lecții, vei ști cum să:

- Construiești agenți AI pregătiți pentru producție folosind Microsoft Agent Framework
- Aplici caracteristicile de bază ale Microsoft Agent Framework la cazurile tale de utilizare agentice
- Utilizezi modele avansate inclusiv fluxuri de lucru, middleware și observabilitate

## Exemple de cod 

Exemplele de cod pentru [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) se găsesc în acest depozit sub fișierele `xx-python-agent-framework` și `xx-dotnet-agent-framework`.

## Înțelegerea Microsoft Agent Framework

![Framework Intro](../../../translated_images/ro/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) este cadrul unificat al Microsoft pentru construirea agenților AI. Oferă flexibilitate pentru a aborda o varietate largă de cazuri de utilizare agentice întâlnite atât în producție, cât și în medii de cercetare, incluzând:

- **Orchestrare secvențială a agenților** în scenarii unde sunt necesare fluxuri de lucru pas cu pas.
- **Orchestrare concurentă** în scenarii unde agenții trebuie să finalizeze sarcini simultan.
- **Orchestrare pentru chat-uri de grup** în scenarii unde agenții pot colabora împreună la o singură sarcină.
- **Orchestrare prin predare** în scenarii unde agenții transmit sarcina unul altuia pe măsură ce subtask-urile sunt finalizate.
- **Orchestrare magnetică** în scenarii unde un agent manager creează și modifică o listă de sarcini și gestionează coordonarea subagenților pentru a finaliza sarcina.

Pentru a livra agenți AI în producție, MAF oferă de asemenea caracteristici pentru:

- **Observabilitate** prin utilizarea OpenTelemetry, unde fiecare acțiune a Agentului AI, inclusiv invocarea uneltelor, pașii de orchestrare, fluxurile de raționament și monitorizarea performanței prin tablourile de bord Microsoft Foundry.
- **Securitate** prin găzduirea agenților nativ pe Microsoft Foundry, care include controale de securitate cum ar fi acces bazat pe roluri, gestionarea datelor private și siguranța conținutului integrată.
- **Durabilitate** deoarece firele agentului și fluxurile de lucru pot să întrerupă, să reia și să recupereze din erori, permițând procese pe termen lung.
- **Control** deoarece sunt suportate fluxurile de lucru cu intervenție umană, unde sarcinile sunt marcate ca necesitând aprobare umană.

Microsoft Agent Framework se concentrează de asemenea pe interoperabilitate prin:

- **Fără dependență de Cloud** - Agenții pot rula în containere, local (on-prem) și pe mai multe cloud-uri diferite.
- **Fără dependență de furnizor** - Agenții pot fi creați prin SDK-ul preferat incluzând Azure OpenAI și OpenAI
- **Integrarea standardelor deschise** - Agenții pot utiliza protocoale precum Agent-to-Agent (A2A) și Model Context Protocol (MCP) pentru a descoperi și folosi alți agenți și unelte.
- **Plugin-uri și conectori** - Conexiuni pot fi realizate către servicii de date și memorie precum Microsoft Fabric, SharePoint, Pinecone și Qdrant.

Să vedem cum aceste caracteristici sunt aplicate unor concepte de bază ale Microsoft Agent Framework.

Rulează codul Microsoft Agent Framework local, implementează-l pe Microsoft Foundry ca agent găzduit sau conectează-l la un agent de tip prompt Foundry. Folosirea unui agent de tip prompt înseamnă că Foundry gestionează orchestrarea acelui agent; implementarea unui agent găzduit înseamnă că codul tău deține orchestrarea în timp ce Foundry se ocupă de găzduire. Consultă [tipurile de agenți Microsoft pe scurt în Lecția 02](../02-explore-agentic-frameworks/README.md#tipuri-de-agenți-microsoft-pe-scurt) pentru a separa alegerea framework-ului de runtime și opțiunile de găzduire.

## Concepte cheie ale Microsoft Agent Framework

### Agenți

![Agent Framework](../../../translated_images/ro/agent-components.410a06daf87b4fef.webp)

**Crearea agenților**

Crearea agentului se face prin definirea serviciului de inferență (Furnizor LLM), un
set de instrucțiuni pentru Agentul AI de urmat, și o `name` atribuită.
Instalează dependențele cursului și configurează proiectul Microsoft Foundry
folosind [ghidul de configurare a cursului](../00-course-setup/README.md) înainte de a rula
aceste exemple.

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

Pentru un endpoint Azure OpenAI standalone, vezi [exemplul Azure OpenAI din Lecția 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Dacă folosești și OpenAI, setează `OPENAI_API_KEY` în mediul tău. `OpenAIChatClient`
folosește API-ul Responses și `OpenAIChatCompletionClient` folosește API-ul Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Pentru un endpoint compatibil Chat Completions OpenAI, specifică URL-ul de bază și modelul.
Acest exemplu [MiniMax](https://platform.minimaxi.com/) necesită și `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Pentru agenți la distanță care folosesc protocolul A2A, vezi [exemplul A2A din Lecția 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Rularea agenților**

Folosește `agent.run()` pentru un răspuns complet. Pentru a primi actualizări pe măsură ce apar,
iterează peste `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Fiecare rulare a agentului poate avea și opțiuni pentru personalizarea parametrilor cum ar fi `max_tokens` folosit de agent, `tools` pe care agentul îl poate apela și chiar `model` folosit pentru agent în sine.

Acest lucru este util în cazurile în care modelele sau uneltele specifice sunt necesare pentru a finaliza sarcina utilizatorului.

**Unelte**

Uneltele pot fi definite atât la definirea agentului:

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

cât și la rularea agentului:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sesiunile agentului**

Folosește `agent.create_session()` și pasează aceeași sesiune fiecărei rulări pentru a păstra
starea conversației pe parcursul schimbărilor. O rulare fără sesiune nu partajează context
cu o rulare ulterioară.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Poți apoi serializa sesiunea pentru a o stoca pentru utilizare ulterioară:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware agent**

Agenții interacționează cu uneltele și LLM-urile pentru a finaliza sarcinile utilizatorului. În anumite scenarii, dorim să executăm sau să urmărim între aceste interacțiuni. Middleware-ul agentului ne permite să facem acest lucru prin:

*Middleware pentru funcții*

Acest middleware ne permite să executăm o acțiune între agent și o funcție/un unealtă pe care o va apela. Un exemplu de utilizare este când dorești să înregistrezi apelul funcției.

În codul de mai jos `next` definește dacă următorul middleware sau funcția actuală trebuie apelată.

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

*Middleware pentru chat*

Acest middleware ne permite să executăm sau să înregistrăm o acțiune între agent și cererile către LLM.

Acesta conține informații importante cum ar fi `messages` care sunt trimise către serviciul AI.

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

**Memoria agentului**

După cum este acoperit în lecția `Agentic Memory`, memoria este un element important pentru a permite agentului să opereze peste contexte diferite. MAF oferă mai multe tipuri diferite de memorii:

*Stocare în memorie*

Aceasta este memoria stocată în sesiuni pe durata execuției aplicației.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Mesaje persistente*

Această memorie este folosită când se stochează istoricul conversațiilor între diferite sesiuni. Este definită folosind `chat_message_store_factory` :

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

*Memorie dinamică*

Această memorie este adăugată în context înainte ca agenții să fie rulați. Aceste memorii pot fi stocate în servicii externe precum mem0:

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

**Observabilitatea agentului**

Observabilitatea este importantă pentru construirea de sisteme agentice fiabile și ușor de întreținut. MAF se integrează cu OpenTelemetry pentru a oferi trasee și contoare pentru o observabilitate mai bună.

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

### Fluxuri de lucru

MAF oferă fluxuri de lucru care sunt pași predefiniți pentru finalizarea unei sarcini și care includ agenți AI ca componente în acești pași.

Fluxurile de lucru sunt alcătuite din diferite componente care permit un flux de control mai bun. Fluxurile de lucru permit și **orchestrarea multi-agent** și **checkpointing** pentru salvarea stărilor fluxului de lucru.

Componentele de bază ale unui flux de lucru sunt:

**Executanți**

Executanții primesc mesaje de intrare, își îndeplinesc sarcinile atribuite și apoi produc un mesaj de ieșire. Acest lucru mișcă fluxul de lucru înainte spre finalizarea sarcinii mai mari. Executanții pot fi fie agenți AI, fie logică personalizată.

**Muchii**

Muchiile sunt folosite pentru a defini fluxul mesajelor într-un flux de lucru. Acestea pot fi:

*Muchii directe* - Conexiuni simple unu-la-unu între executanți:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Muchii condiționale* - Se activează după ce o anumită condiție este îndeplinită. De exemplu, când camerele de hotel sunt indisponibile, un executant poate sugera alte opțiuni.

*Muchii switch-case* - Directionează mesajele către diferiți executanți în funcție de condiții definite. De exemplu, dacă clientul de călătorie are acces prioritar, sarcinile lui vor fi gestionate printr-un alt flux de lucru.

*Muchii fan-out* - Trimit un mesaj către mai multe destinații.

*Muchii fan-in* - Colectează mai multe mesaje de la diferiți executanți și le trimite către o singură destinație.

**Evenimente**

Pentru a oferi o observabilitate mai bună în fluxuri de lucru, MAF oferă evenimente încorporate pentru execuție, incluzând:

- `WorkflowStartedEvent`  - Începe execuția fluxului de lucru
- `WorkflowOutputEvent` - Fluxul de lucru produce un rezultat
- `WorkflowErrorEvent` - Fluxul de lucru întâmpină o eroare
- `ExecutorInvokeEvent`  - Executantul începe procesarea
- `ExecutorCompleteEvent`  - Executantul termină procesarea
- `RequestInfoEvent` - Se emite o cerere

## Modele avansate MAF

Secțiunile de mai sus acoperă conceptele cheie ale Microsoft Agent Framework. Pe măsură ce construiești agenți mai complecși, iată câteva modele avansate de luat în considerare:

- **Compoziția middleware**: Lanțuiește mai mulți handleri middleware (logare, autentificare, limitare rată) folosind middleware pentru funcții și chat pentru un control fin al comportamentului agentului.
- **Checkpointing pentru fluxuri de lucru**: Folosește evenimentele fluxului de lucru și serializarea pentru a salva și relua procesele agent complexe.
- **Selecția dinamică a uneltelor**: Combină RAG peste descrierile uneltelor cu înregistrarea uneltelor din MAF pentru a prezenta doar uneltele relevante per interogare.
- **Predare multi-agent**: Folosește muchiile fluxului de lucru și rutarea condiționată pentru a orchestra predările între agenți specializați.

## Găzduirea agenților LangChain / LangGraph pe Microsoft Foundry

Microsoft Agent Framework este **interoperabil cu alte framework-uri** — nu ești limitat la agenți scriși cu MAF. Dacă ai deja un agent construit cu **LangChain** sau **LangGraph**, îl poți rula ca **agent găzduit Microsoft Foundry** astfel încât Foundry să gestioneze runtime-ul, sesiunile, scalarea, identitatea și punctele finale de protocol pentru tine, în timp ce logica agentului rămâne în LangGraph.

Acest lucru se face cu pachetul `langchain_azure_ai.agents.hosting`, care expune un graf LangGraph compilat peste aceleași protocoale folosite de agenții găzduiți Foundry.

**1. Instalează extra pentru găzduire:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Extra `hosting` instalează bibliotecile de protocol Foundry: `azure-ai-agentserver-responses` (endpoint-ul compatibil OpenAI `/responses`) și `azure-ai-agentserver-invocations` (endpoint generic `/invocations`).

**2. Alege un protocol de găzduire:**

| Protocol | Clasă Host | Endpoint | Folosește când |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Vrei chat compatibil OpenAI, streaming, istoric răspunsuri și threading de conversație — valoarea recomandată pentru agenți conversaționali. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Ai nevoie de un format JSON personalizat, un endpoint de tip webhook sau procesare non-conversațională. |

Deoarece **Responses API este API-ul principal pentru dezvoltare de agenți în Foundry**, începe cu `ResponsesHostServer` pentru majoritatea agenților.

**3. Configurează variabilele de mediu** (`az login` mai întâi pentru ca `DefaultAzureCredential` să se poată autentifica):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Când agentul rulează apoi ca agent găzduit în Foundry, platforma injectează automat `FOUNDRY_PROJECT_ENDPOINT`.

**4. Expune un agent LangGraph prin protocolul Responses:**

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

Rulează-l local cu `python main.py`, apoi trimite o cerere Responses către `http://localhost:8088/responses`.

**Comportamente cheie:**

- **Conversații**: Clienții continuă o conversație transmitând `previous_response_id` sau un ID `conversation`. Dacă graful tău este compilat cu un LangGraph checkpointer, Foundry leagă starea conversației de checkpoint (folosește un checkpoint durabil în producție; `MemorySaver` este în regulă pentru testarea locală).
- **Om în buclă**: Dacă graful tău folosește LangGraph `interrupt()`, `ResponsesHostServer` afișează întreruperea în așteptare ca un element Responses `function_call` / `mcp_approval_request`, iar clienții reiau cu un `function_call_output` / `mcp_approval_response` corespunzător.
- **Deploy pe Foundry**: Folosește Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (local, necesită Docker), apoi `azd provision` și `azd deploy`. Implementarea ca agent găzduit necesită rolul **Foundry Project Manager**.

O versiune rulabilă a acestui exemplu se găsește în [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pentru un ghid complet (protocol Invocations, scheme de cereri personalizate și depanare), vezi [Găzduirea agenților LangGraph ca agenți găzduiți Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemple de cod 

Exemple de cod pentru Microsoft Agent Framework pot fi găsite în acest depozit în fișierele `xx-python-agent-framework` și `xx-dotnet-agent-framework`.

## Aveți mai multe întrebări despre Microsoft Agent Framework?

Alăturați-vă [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la ore de consultații și a vă primi răspunsuri la întrebările despre Agenții AI.
## Lecția Anterioară

[Memoria pentru Agenți AI](../13-agent-memory/README.md)

## Lecția Următoare

[Construirea Agenților pentru Utilizarea Calculatorului (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->