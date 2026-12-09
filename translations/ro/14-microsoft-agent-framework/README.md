# Explorarea Microsoft Agent Framework

![Cadru pentru agenți](../../../translated_images/ro/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introducere

Această lecție va aborda:

- Înțelegerea Microsoft Agent Framework: caracteristici-cheie și valoare  
- Explorarea conceptelor-cheie din Microsoft Agent Framework
- Modele MAF avansate: fluxuri de lucru, middleware și memorie

## Obiective de învățare

După finalizarea acestei lecții, vei ști cum să:

- Construiești agenți AI pregătiți pentru producție folosind Microsoft Agent Framework
- Aplici caracteristicile de bază ale Microsoft Agent Framework cazurilor tale de utilizare agentică
- Folosești modele avansate, inclusiv fluxuri de lucru, middleware și observabilitate

## Exemple de cod 

Exemplele de cod pentru [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) se găsesc în acest depozit, în fișierele `xx-python-agent-framework` și `xx-dotnet-agent-framework`.

## Înțelegerea Microsoft Agent Framework

![Introducere în framework](../../../translated_images/ro/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) este cadrul unificat al Microsoft pentru construirea agenților AI. Oferă flexibilitatea necesară pentru a aborda marea varietate de cazuri de utilizare agentică întâlnite atât în mediile de producție, cât și în cele de cercetare, inclusiv:

- **Orchestrarea secvențială a agenților** în scenarii în care sunt necesare fluxuri de lucru pas cu pas.
- **Orchestrarea concurentă** în scenarii în care agenții trebuie să finalizeze sarcini în același timp.
- **Orchestrarea prin chat de grup** în scenarii în care agenții pot colabora la aceeași sarcină.
- **Orchestrarea prin transfer** în scenarii în care agenții își transferă sarcina unii altora pe măsură ce subt sarcinile sunt finalizate.
- **Orchestrarea magnetică** în scenarii în care un agent manager creează și modifică o listă de sarcini și coordonează subagenții pentru a finaliza sarcina.

Pentru a livra agenți AI în producție, MAF include și funcționalități pentru:

- **Observabilitate** prin utilizarea OpenTelemetry, unde fiecare acțiune a agentului AI, inclusiv invocarea instrumentelor, pașii de orchestrare, fluxurile de raționament și monitorizarea performanței, este urmărită prin tablourile de bord Microsoft Foundry.
- **Securitate** prin găzduirea nativă a agenților în Microsoft Foundry, care include controale de securitate precum accesul bazat pe roluri, gestionarea datelor private și siguranța conținutului încorporată.
- **Durabilitate**, deoarece firele de conversație și fluxurile de lucru ale agenților pot fi suspendate, reluate și recuperate în urma erorilor, ceea ce permite procese cu durată mai lungă.
- **Control**, deoarece sunt acceptate fluxuri de lucru cu intervenție umană, în care sarcinile sunt marcate ca necesitând aprobarea unei persoane.

Microsoft Agent Framework pune, de asemenea, accentul pe interoperabilitate prin:

- **Independență față de cloud** - Agenții pot rula în containere, local și pe mai multe platforme cloud diferite.
- **Independență față de furnizor** - Agenții pot fi creați prin SDK-ul preferat, inclusiv Azure OpenAI și OpenAI
- **Integrarea standardelor deschise** - Agenții pot utiliza protocoale precum Agent-to-Agent(A2A) și Model Context Protocol (MCP) pentru a descoperi și utiliza alți agenți și instrumente.
- **Pluginuri și conectori** - Se pot stabili conexiuni la servicii de date și memorie precum Microsoft Fabric, SharePoint, Pinecone și Qdrant.

Să vedem cum se aplică aceste caracteristici unora dintre conceptele de bază ale Microsoft Agent Framework.

Rulează local codul Microsoft Agent Framework, implementează-l în Microsoft Foundry ca agent găzduit sau conectează-l la un agent prompt Foundry. Folosirea unui agent prompt înseamnă că Foundry gestionează orchestrarea agentului respectiv; implementarea unui agent găzduit înseamnă că propriul cod gestionează orchestrarea, în timp ce Foundry se ocupă de găzduire. Consultă [Tipurile de agenți Microsoft, pe scurt, în Lecția 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) pentru a distinge alegerea frameworkului de opțiunile de runtime și găzduire.

## Conceptele-cheie din Microsoft Agent Framework

### Agenți

![Cadru pentru agenți](../../../translated_images/ro/agent-components.410a06daf87b4fef.webp)

**Crearea agenților**

Crearea agenților se face prin definirea serviciului de inferență (furnizorul LLM), a unui
set de instrucțiuni pe care agentul AI trebuie să le urmeze și a unui `name` atribuit.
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

Pentru un punct final Azure OpenAI autonom, consultă [exemplul Azure OpenAI din Lecția 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Dacă folosești și OpenAI, setează `OPENAI_API_KEY` în mediul tău. `OpenAIChatClient`
folosește Responses API, iar `OpenAIChatCompletionClient` folosește Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Pentru un punct final Chat Completions compatibil cu OpenAI, specifică URL-ul de bază și modelul.
Acest exemplu [MiniMax](https://platform.minimaxi.com/) necesită și `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Pentru agenți la distanță care folosesc protocolul A2A, consultă [exemplul A2A din Lecția 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Rularea agenților**

Folosește `agent.run()` pentru un răspuns complet. Pentru a primi actualizările pe măsură ce sosesc,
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

Fiecare rulare a agentului poate avea și opțiuni pentru personalizarea parametrilor, precum `max_tokens` folosit de agent, `tools` pe care agentul îl poate apela și chiar `model` folosit pentru agent.

Acest lucru este util în cazurile în care sunt necesare anumite modele sau instrumente pentru a îndeplini sarcina unui utilizator.

**Instrumente**

Instrumentele pot fi definite atât la definirea agentului:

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

**Sesiuni de agent**

Folosește `agent.create_session()` și transmite aceeași sesiune fiecărei rulări pentru a păstra
starea conversației între ture. O rulare fără sesiune nu partajează contextul
cu o rulare ulterioară.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Apoi poți serializa sesiunea pentru a o stoca în vederea utilizării ulterioare:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware pentru agenți**

Agenții interacționează cu instrumente și LLM-uri pentru a îndeplini sarcinile utilizatorilor. În anumite scenarii, dorim să executăm sau să urmărim acțiunile dintre aceste interacțiuni. Middleware-ul pentru agenți ne permite să facem acest lucru prin:

*Middleware pentru funcții*

Acest middleware ne permite să executăm o acțiune între agent și o funcție/instrument pe care acesta îl va apela. Un exemplu de utilizare ar fi atunci când dorești să înregistrezi apelul funcției.

În codul de mai jos, `next` definește dacă trebuie apelat următorul middleware sau funcția propriu-zisă.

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

Acest middleware ne permite să executăm sau să înregistrăm o acțiune între agent și solicitările trimise către LLM.

Acesta conține informații importante, precum `messages` care sunt trimise serviciului AI.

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

După cum s-a discutat în lecția `Agentic Memory`, memoria este un element important care îi permite agentului să opereze în contexte diferite. MAF oferă mai multe tipuri de memorie:

*Stocare în memorie*

Aceasta este memoria stocată în sesiuni pe durata execuției aplicației.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Mesaje persistente*

Această memorie este folosită pentru stocarea istoricului conversațiilor între sesiuni diferite. Se definește folosind `chat_message_store_factory` :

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

Această memorie este adăugată contextului înainte de rularea agenților. Aceste memorii pot fi stocate în servicii externe precum mem0:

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

Observabilitatea este importantă pentru construirea unor sisteme agentice fiabile și ușor de întreținut. MAF se integrează cu OpenTelemetry pentru a oferi trase și valori de măsurare în vederea unei observabilități îmbunătățite.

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

MAF oferă fluxuri de lucru alcătuite din pași predefiniți pentru finalizarea unei sarcini și care includ agenți AI ca și componente în acești pași.

Fluxurile de lucru sunt alcătuite din componente diferite care permit un control mai bun al fluxului. Fluxurile de lucru permit, de asemenea, **orchestrarea cu mai mulți agenți** și **salvarea punctelor de control** pentru a păstra stările fluxului de lucru.

Componentele de bază ale unui flux de lucru sunt:

**Executori**

Executorii primesc mesaje de intrare, își îndeplinesc sarcinile atribuite și apoi produc un mesaj de ieșire. Astfel, fluxul de lucru avansează spre finalizarea sarcinii mai ample. Executorii pot fi agenți AI sau logică personalizată.

**Muchii**

Muchiile sunt folosite pentru a defini fluxul mesajelor într-un flux de lucru. Acestea pot fi:

*Muchii directe* - Conexiuni simple, unu-la-unu, între executori:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Muchii condiționale* - Se activează după îndeplinirea unei anumite condiții. De exemplu, când camerele de hotel nu sunt disponibile, un executor poate sugera alte opțiuni.

*Muchii switch-case* - Direcționează mesajele către executori diferiți, pe baza condițiilor definite. De exemplu, dacă un client care călătorește are acces prioritar, sarcinile acestuia vor fi gestionate printr-un alt flux de lucru.

*Muchii de difuzare* - Trimit un mesaj către mai multe destinații.

*Muchii de colectare* - Colectează mai multe mesaje de la executori diferiți și le trimite către o singură destinație.

**Evenimente**

Pentru a oferi o observabilitate mai bună a fluxurilor de lucru, MAF include evenimente de execuție integrate, precum:

- `WorkflowStartedEvent`  - Începe execuția fluxului de lucru
- `WorkflowOutputEvent` - Fluxul de lucru produce o ieșire
- `WorkflowErrorEvent` - Fluxul de lucru întâmpină o eroare
- `ExecutorInvokeEvent`  - Executorul începe procesarea
- `ExecutorCompleteEvent`  -  Executorul termină procesarea
- `RequestInfoEvent` - Este emisă o solicitare

## Modele MAF avansate

Secțiunile de mai sus prezintă conceptele-cheie din Microsoft Agent Framework. Pe măsură ce construiești agenți mai complecși, ia în considerare următoarele modele avansate:

- **Compoziția middleware-ului**: Leagă mai mulți gestionari middleware (înregistrare în jurnal, autentificare, limitarea ratei) folosind middleware pentru funcții și chat, pentru un control granular asupra comportamentului agentului.
- **Salvarea punctelor de control ale fluxului de lucru**: Folosește evenimentele și serializarea fluxului de lucru pentru a salva și relua procesele agentului cu durată lungă.
- **Selectarea dinamică a instrumentelor**: Combină RAG pe baza descrierilor instrumentelor cu înregistrarea instrumentelor MAF, pentru a prezenta doar instrumentele relevante pentru fiecare interogare.
- **Transfer între mai mulți agenți**: Folosește muchiile fluxului de lucru și rutarea condițională pentru a orchestra transferurile între agenți specializați.

## Găzduirea agenților LangChain / LangGraph în Microsoft Foundry

Microsoft Agent Framework este **interoperabil cu alte frameworkuri** — nu ești limitat la agenții scriși cu MAF. Dacă ai deja un agent construit cu **LangChain** sau **LangGraph**, îl poți rula ca **agent găzduit în Microsoft Foundry**, astfel încât Foundry să gestioneze runtime-ul, sesiunile, scalarea, identitatea și punctele finale ale protocolului, în timp ce logica agentului rămâne în LangGraph.

Acest lucru se realizează cu pachetul `langchain_azure_ai.agents.hosting`, care expune un graf LangGraph compilat prin aceleași protocoale folosite de agenții găzduiți în Foundry.

**1. Instalează extra-ul pentru găzduire:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Extra-ul `hosting` instalează bibliotecile de protocol Foundry: `azure-ai-agentserver-responses` (punctul final `/responses` compatibil cu OpenAI) și `azure-ai-agentserver-invocations` (punctul final generic `/invocations`).

**2. Alege un protocol de găzduire:**

| Protocol | Clasa gazdă | Punct final | Folosește-l când |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Dorești chat compatibil cu OpenAI, redare în flux, istoric al răspunsurilor și fire de conversație — opțiunea implicită recomandată pentru agenții conversaționali. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Ai nevoie de o structură JSON personalizată, de un punct final de tip webhook sau de procesare non-conversațională. |

Deoarece **Responses API este API-ul principal pentru dezvoltarea agenților în Foundry**, începe cu `ResponsesHostServer` pentru majoritatea agenților.

**3. Configurează variabilele de mediu** (`az login` prima, astfel încât `DefaultAzureCredential` să se poată autentifica):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Când agentul va rula ulterior ca agent găzduit în Foundry, platforma va injecta automat `FOUNDRY_PROJECT_ENDPOINT`.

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

Rulează-l local cu `python main.py`, apoi trimite o solicitare Responses către `http://localhost:8088/responses`.

**Comportamente-cheie:**

- **Conversații**: Clienții continuă o conversație furnizând `previous_response_id` sau un ID `conversation`. Dacă graful tău este compilat cu un checkpointer LangGraph, Foundry asociază starea conversației cu punctul de control (folosește în producție un checkpointer durabil; `MemorySaver` este potrivit pentru testarea locală).
- **Intervenția umană**: Dacă graful tău folosește `interrupt()` din LangGraph, `ResponsesHostServer` expune întreruperea în așteptare ca element `function_call` / `mcp_approval_request` din Responses, iar clienții reiau cu un `function_call_output` / `mcp_approval_response` corespunzător.
- **Implementarea în Foundry**: Acest exemplu local `ResponsesHostServer` nu este, în sine, un șablon de implementare în Foundry. Pentru o implementare reală, urmează [ghidul rapid actual pentru agenți găzduiți](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), selectează calea LangChain/LangGraph și folosește [exemplul menținut pentru agenți găzduiți în Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Implementarea necesită rolul **Foundry Project Manager** și alte cerințe preliminare ale proiectului; consultă șablonul înainte de a crea resurse.

O versiune locală executabilă a acestui exemplu se află în [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pentru ghidul complet de găzduire LangGraph, inclusiv protocolul Invocations, schemele de solicitare personalizate și depanarea, consultați [Găzduirea agenților LangGraph ca agenți găzduiți Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemple de cod 

Exemplele de cod pentru Microsoft Agent Framework pot fi găsite în acest depozit, în fișierele `xx-python-agent-framework` și `xx-dotnet-agent-framework`.

## Aveți mai multe întrebări despre Microsoft Agent Framework?

Alăturați-vă [Discordului Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la ore de consultații și a primi răspunsuri la întrebările despre agenții AI.
## Lecția anterioară

[Memoria pentru agenții AI](../13-agent-memory/README.md)

## Lecția următoare

[Crearea agenților pentru utilizarea computerului (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->