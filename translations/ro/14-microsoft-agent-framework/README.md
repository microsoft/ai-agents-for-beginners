# Explorarea Microsoft Agent Framework

![Agent Framework](../../../translated_images/ro/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introducere

Această lecție va aborda:

- Înțelegerea Microsoft Agent Framework: caracteristici cheie și valoare  
- Explorarea conceptelor cheie din Microsoft Agent Framework
- Modele MAF avansate: fluxuri de lucru, middleware și memorie

## Obiective de învățare

După finalizarea acestei lecții, veți ști cum să:

- Creați agenți AI pregătiți pentru producție folosind Microsoft Agent Framework
- Aplicați funcționalitățile de bază ale Microsoft Agent Framework cazurilor dvs. de utilizare agentică
- Folosiți modele avansate, inclusiv fluxuri de lucru, middleware și observabilitate

## Exemple de cod 

Exemplele de cod pentru [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) se găsesc în acest depozit, în fișierele `xx-python-agent-framework` și `xx-dotnet-agent-framework`.

## Înțelegerea Microsoft Agent Framework

![Introducere în framework](../../../translated_images/ro/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) este frameworkul unificat al Microsoft pentru crearea agenților AI. Oferă flexibilitatea necesară pentru a aborda gama largă de cazuri de utilizare agentică întâlnite atât în mediile de producție, cât și în cele de cercetare, inclusiv:

- **Orchestrarea secvențială a agenților** în scenarii în care sunt necesare fluxuri de lucru pas cu pas.
- **Orchestrarea concurentă** în scenarii în care agenții trebuie să finalizeze sarcini în același timp.
- **Orchestrarea prin chat de grup** în scenarii în care agenții pot colabora la o singură sarcină.
- **Orchestrarea prin predare** în scenarii în care agenții își predau sarcina unul altuia pe măsură ce sunt finalizate subsarcinile.
- **Orchestrarea magnetică** în scenarii în care un agent manager creează și modifică o listă de sarcini și coordonează subagenții pentru a finaliza sarcina.

Pentru a livra agenți AI în producție, MAF include și funcționalități pentru:

- **Observabilitate** prin utilizarea OpenTelemetry, care permite monitorizarea fiecărei acțiuni a agentului AI, inclusiv invocarea instrumentelor, pașii de orchestrare, fluxurile de raționament și performanța, prin tablourile de bord Microsoft Foundry.
- **Securitate** prin găzduirea nativă a agenților în Microsoft Foundry, care include controale de securitate precum accesul bazat pe roluri, gestionarea datelor private și siguranța conținutului încorporată.
- **Durabilitate**, deoarece firele de execuție și fluxurile de lucru ale agenților pot fi întrerupte, reluate și recuperate după erori, permițând procese cu durată mai lungă.
- **Control**, deoarece sunt acceptate fluxuri de lucru cu participarea unui om, în care sarcinile sunt marcate ca necesitând aprobarea unei persoane.

Microsoft Agent Framework pune accent și pe interoperabilitate prin:

- **Independența față de cloud** - Agenții pot rula în containere, local și pe mai multe clouduri diferite.
- **Independența față de furnizor** - Agenții pot fi creați prin SDK-ul preferat, inclusiv Azure OpenAI și OpenAI
- **Integrarea standardelor deschise** - Agenții pot utiliza protocoale precum Agent-to-Agent(A2A) și Model Context Protocol (MCP) pentru a descoperi și folosi alți agenți și instrumente.
- **Pluginuri și conectori** - Se pot stabili conexiuni la servicii de date și memorie, precum Microsoft Fabric, SharePoint, Pinecone și Qdrant.

Să vedem cum se aplică aceste funcționalități unora dintre conceptele de bază ale Microsoft Agent Framework.

Rulați local codul Microsoft Agent Framework, implementați-l în Microsoft Foundry ca agent găzduit sau conectați-l la un agent de prompt Foundry. Folosirea unui agent de prompt înseamnă că Foundry gestionează orchestrarea agentului respectiv; implementarea unui agent găzduit înseamnă că propriul cod gestionează orchestrarea, în timp ce Foundry se ocupă de găzduire. Consultați [Tipurile de agenți Microsoft pe scurt în Lecția 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) pentru a distinge alegerea frameworkului de opțiunile de runtime și găzduire.

## Concepte cheie din Microsoft Agent Framework

### Agenți

![Agent Framework](../../../translated_images/ro/agent-components.410a06daf87b4fef.webp)

**Crearea agenților**

Crearea agenților se face prin definirea serviciului de inferență (furnizorul LLM), a
unui set de instrucțiuni pe care agentul AI trebuie să le urmeze și a unui `name` atribuit.
Instalați dependențele cursului și configurați proiectul Microsoft Foundry
folosind [ghidul de configurare al cursului](../00-course-setup/README.md) înainte de a rula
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

Pentru un punct final Azure OpenAI independent, consultați [exemplul Azure OpenAI din Lecția 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework include și doi clienți OpenAI. Diferența dintre ei este API-ul pe care
îl apelează:

• **`OpenAIChatClient`**: Folosește Responses API, API-ul mai nou pe care acest curs îl utilizează pentru agenți și instrumente.

• **`OpenAIChatCompletionClient`**: Folosește Chat Completions API, API-ul mai vechi de tipul „trimite mesaje, primește un mesaj ca răspuns”, pe care multe aplicații existente îl folosesc încă.

În acest curs, ambii clienți se conectează la o implementare de model în Microsoft Foundry. Le transmiteți
`azure_endpoint` și `credential`, folosind valorile `AZURE_OPENAI_ENDPOINT` și
`AZURE_OPENAI_DEPLOYMENT` din [ghidul de configurare al cursului](../00-course-setup/README.md):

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

Dacă nu știți pe care să o alegeți, alegeți `OpenAIChatClient`. Valoarea `model` este
numele implementării dvs. Foundry, deci respectă
[calendarul de retragere a modelelor Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
și nu pe cel al OpenAI.

Pentru un punct final Chat Completions compatibil cu OpenAI, specificați adresa URL de bază și modelul.
Acest exemplu [MiniMax](https://platform.minimaxi.com/) necesită și `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Pentru agenți la distanță care folosesc protocolul A2A, consultați [exemplul A2A din Lecția 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Rularea agenților**

Folosiți `agent.run()` pentru un răspuns complet. Pentru a primi actualizările pe măsură ce sosesc,
iterați peste `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Fiecare rulare a agentului poate avea și opțiuni pentru personalizarea unor parametri precum `max_tokens` utilizat de agent, `tools` pe care agentul îl poate apela și chiar `model` folosit pentru agent.

Acest lucru este util în cazurile în care sunt necesare anumite modele sau instrumente pentru a finaliza sarcina unui utilizator.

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

**Sesiunile agenților**

Folosiți `agent.create_session()` și transmiteți aceeași sesiune fiecărei rulări pentru a păstra
starea conversației între ture. O rulare fără sesiune nu partajează contextul
cu o rulare ulterioară.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Apoi puteți serializa sesiunea pentru a o stoca și a o folosi ulterior:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware pentru agenți**

Agenții interacționează cu instrumente și LLM-uri pentru a finaliza sarcinile utilizatorilor. În anumite scenarii, vrem să executăm sau să urmărim acțiuni între aceste interacțiuni. Middleware-ul pentru agenți ne permite să facem acest lucru prin:

*Middleware pentru funcții*

Acest middleware ne permite să executăm o acțiune între agent și o funcție/un instrument pe care acesta îl va apela. De exemplu, l-am putea folosi când dorim să înregistrăm apelul funcției.

În codul de mai jos, `next` definește dacă trebuie apelat următorul middleware sau funcția propriu-zisă.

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

*Middleware pentru chat*

Acest middleware ne permite să executăm sau să înregistrăm o acțiune între agent și solicitările trimise LLM-ului.

Acesta conține informații importante, precum `messages` trimise serviciului AI.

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

**Memoria agenților**

În [lecția despre memoria agenților](../13-agent-memory/README.md), ați văzut de ce contează memoria:
aceasta îi permite unui agent să-și amintească ce i-ați spus, astfel încât să nu trebuiască să repetați.
Microsoft Agent Framework vă oferă trei elemente de bază pentru memorie, fiecare
bazându-se pe cel anterior. Nu aveți nevoie de toate trei deodată. Începeți cu sesiunile și
adăugați celelalte atunci când agentul are nevoie de ele.

*Memorie pe termen scurt cu sesiuni*

O **sesiune** păstrează istoricul unei conversații. Gândiți-vă la ea ca la un carnețel în care agentul
notează lucruri în timp ce vorbiți. Ați întâlnit sesiunile în secțiunea Sesiunile agenților de mai sus:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Nu este nevoie de nicio configurare suplimentară. Agent Framework păstrează mesajele în sesiune
pentru dvs., folosind un **furnizor de istoric** încorporat (o componentă care încarcă și salvează mesaje)
numit `InMemoryHistoryProvider`. Acest carnețel există doar cât timp rulează programul dvs.

*Salvarea unei conversații pentru mai târziu*

Pentru a continua o conversație după repornirea aplicației, salvați sesiunea și încărcați-o din nou.
`to_dict()` transformă sesiunea, inclusiv istoricul acesteia, în date simple pe care le puteți stoca în format JSON:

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

Agentul poate răspunde „Lisabona”, deoarece sesiunea restaurată păstrează mesajele
anterioare. Într-o aplicație reală, de obicei s-ar păstra câte o sesiune salvată pentru fiecare utilizator într-o bază de date,
nu într-un fișier local.

*Memorie pe termen lung cu furnizori de context*

Uneori, un agent ar trebui să-și amintească un fapt din conversații *diferite*, precum
locul preferat al unui călător în avion. Un **furnizor de context** se ocupă de acest lucru. Este o clasă mică, cu
două metode de tip hook pe care Agent Framework le apelează la fiecare rulare:

• **`before_run`**: Rulează înainte de apelarea modelului. Folosiți-o pentru a adăuga lucruri pe care agentul ar trebui să și le amintească, de exemplu „Acest călător preferă un loc la fereastră”.

• **`after_run`**: Rulează după ce modelul răspunde. Folosiți-o pentru a identifica fapte noi care merită păstrate.

Iată un furnizor simplu care reține un anumit tip de preferință:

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

Pentru a-l folosi, transmiteți furnizorul către `as_agent()` împreună cu același `client` pe care l-ați creat la
începutul acestei lecții:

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

A doua rulare începe o sesiune nouă, deci nu poate vedea prima conversație. Agentul
continuă să sugereze un loc la fereastră, deoarece `before_run` a adăugat preferința salvată
la instrucțiunile sale. Sesiunile funcționează în continuare ca înainte: Agent Framework adaugă automat
furnizorul de istoric încorporat, cu excepția cazului în care îl furnizați pe al dvs.

Acest exemplu păstrează preferințele în memorie pentru toți utilizatorii, ceea ce este în regulă pentru învățare.
Într-o aplicație reală, le-ați salva pentru fiecare utilizator într-o bază de date. Serviciile de memorie gata de utilizare se conectează
în același mod. De exemplu, pachetul opțional `agent-framework-mem0` (o versiune preliminară
la momentul redactării) oferă `Mem0ContextProvider`, care stochează amintirile în
[Mem0](../13-agent-memory/README.md#mem0).

**Observabilitatea agenților**

Observabilitatea este importantă pentru construirea unor sisteme agentice fiabile și ușor de întreținut. MAF se integrează cu OpenTelemetry pentru a furniza trasări și metrici, îmbunătățind observabilitatea.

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

MAF oferă fluxuri de lucru alcătuite din pași predefiniți pentru finalizarea unei sarcini, care includ agenți AI drept componente ale acestor pași.

Fluxurile de lucru sunt alcătuite din componente diferite care permit un control mai bun al fluxului. De asemenea, fluxurile de lucru permit **orchestrarea multi-agent** și **salvarea punctelor de control** pentru a păstra starea fluxurilor de lucru.

Componentele de bază ale unui flux de lucru sunt:

**Executori**

Executorii primesc mesaje de intrare, îndeplinesc sarcinile care le-au fost atribuite și apoi produc un mesaj de ieșire. Astfel, fluxul de lucru avansează către finalizarea sarcinii mai ample. Executorii pot fi agenți AI sau logică personalizată.

**Muchii**

Muchiile sunt folosite pentru a defini fluxul mesajelor într-un flux de lucru. Acestea pot fi:

*Muchii directe* - Conexiuni simple, unu-la-unu, între executori:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Muchii condiționale* - Se activează după îndeplinirea unei anumite condiții. De exemplu, când camerele de hotel nu sunt disponibile, un executor poate sugera alte opțiuni.

*Muchii de tip switch-case* - Direcționează mesajele către executori diferiți pe baza unor condiții definite. De exemplu, dacă un client care călătorește are acces prioritar, sarcinile sale vor fi gestionate printr-un alt flux de lucru.

*Muchii de difuzare* - Trimit un mesaj către mai multe destinații.

*Muchii de colectare* - Colectează mai multe mesaje de la executori diferiți și le trimite către o singură destinație.

**Evenimente**

Verificați `event.type` din fiecare `WorkflowEvent` pentru a vedea ce s-a întâmplat:

- `started` - Începe execuția fluxului de lucru
- `output` - Fluxul de lucru produce o ieșire în `event.data`
- `failed` - Fluxul de lucru se încheie cu o eroare
- `executor_invoked` - Un executor începe procesarea
- `executor_completed` - Un executor termină procesarea
- `request_info` - Un executor solicită o intrare. Folosiți `event.request_id` pentru a trimite răspunsul.

## Modele MAF avansate

Secțiunile de mai sus prezintă conceptele cheie din Microsoft Agent Framework. Pe măsură ce creați agenți mai complecși, iată câteva modele avansate de luat în considerare:

- **Compoziția middleware-ului**: Înlănțuiți mai mulți gestionari middleware (înregistrare, autentificare, limitarea frecvenței) folosind middleware pentru funcții și chat, pentru a controla cu precizie comportamentul agentului.
- **Salvarea punctelor de control ale fluxului de lucru**: Folosiți evenimentele fluxului de lucru și serializarea pentru a salva și relua procesele agenților cu durată lungă.
- **Selectarea dinamică a instrumentelor**: Combinați RAG aplicat descrierilor instrumentelor cu înregistrarea instrumentelor din MAF, pentru a prezenta numai instrumentele relevante pentru fiecare interogare.
- **Predarea între mai mulți agenți**: Folosiți muchiile fluxului de lucru și rutarea condițională pentru a orchestra predarea sarcinilor între agenți specializați.

## Găzduirea agenților LangChain / LangGraph în Microsoft Foundry

Microsoft Agent Framework este **interoperabil cu alte frameworkuri** — nu ești limitat la agenți creați cu MAF. Dacă ai deja un agent creat cu **LangChain** sau **LangGraph**, îl poți rula ca **agent găzduit Microsoft Foundry**, astfel încât Foundry să gestioneze mediul de execuție, sesiunile, scalarea, identitatea și endpointurile de protocol în locul tău, în timp ce logica agentului rămâne în LangGraph.

Acest lucru se realizează cu pachetul `langchain_azure_ai.agents.hosting`, care expune un graf LangGraph compilat prin aceleași protocoale folosite de agenții găzduiți Foundry.

**1. Instalează extra-ul de găzduire:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Extra-ul `hosting` instalează bibliotecile de protocol Foundry: `azure-ai-agentserver-responses` (endpointul `/responses` compatibil cu OpenAI) și `azure-ai-agentserver-invocations` (endpointul `/invocations` generic).

**2. Alege un protocol de găzduire:**

| Protocol | Clasă de găzduire | Endpoint | Folosește-l când |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Ai nevoie de chat compatibil cu OpenAI, streaming, istoric al răspunsurilor și asocierea mesajelor la conversații — opțiunea implicită recomandată pentru agenții conversaționali. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Ai nevoie de o structură JSON personalizată, de un endpoint de tip webhook sau de procesare nonconversațională. |

Deoarece **Responses API este API-ul principal pentru dezvoltarea agenților în Foundry**, începe cu `ResponsesHostServer` pentru majoritatea agenților.

**3. Configurează variabilele de mediu** (`az login` mai întâi, pentru ca `DefaultAzureCredential` să se poată autentifica):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Când agentul rulează ulterior ca agent găzduit în Foundry, platforma injectează automat `FOUNDRY_PROJECT_ENDPOINT`.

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

- **Conversații**: Clienții continuă o conversație furnizând `previous_response_id` sau un ID `conversation`. Dacă graful tău este compilat cu un punct de control LangGraph, Foundry asociază starea conversației cu punctul de control (folosește un punct de control persistent în producție; `MemorySaver` este suficient pentru testarea locală).
- **Interacțiunea cu un operator uman**: Dacă graful tău folosește `interrupt()` din LangGraph, `ResponsesHostServer` expune întreruperea în așteptare ca element Responses `function_call` / `mcp_approval_request`, iar clienții reiau cu un `function_call_output` / `mcp_approval_response` corespunzător.
- **Implementarea în Foundry**: Acest exemplu local `ResponsesHostServer` nu este, de unul singur, un șablon de implementare Foundry. Pentru o implementare propriu-zisă, urmează [ghidul rapid actual pentru agenți găzduiți](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), selectează calea LangChain/LangGraph și folosește [exemplul întreținut pentru agenți găzduiți Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Implementarea necesită rolul **Foundry Project Manager** și condiții preliminare suplimentare pentru proiect; consultă șablonul înainte de a furniza resurse.

O versiune locală executabilă a acestui exemplu se află în [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pentru ghidul complet de găzduire LangGraph, inclusiv protocolul Invocations, schemele de cereri personalizate și depanarea, consultă [Găzduirea agenților LangGraph ca agenți găzduiți Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemple de cod 

Exemplele de cod pentru Microsoft Agent Framework se găsesc în acest depozit, în fișierele `xx-python-agent-framework` și `xx-dotnet-agent-framework`.

## Mai ai întrebări despre Microsoft Agent Framework?

Alătură-te [serverului Microsoft Foundry de pe Discord](https://discord.com/invite/ATgtXmAS5D) pentru a cunoaște alți cursanți, a participa la sesiuni de întrebări și răspunsuri și a primi răspunsuri la întrebările tale despre agenții AI.
## Lecția anterioară

[Memoria agenților AI](../13-agent-memory/README.md)

## Lecția următoare

[Crearea agenților pentru utilizarea computerului (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->