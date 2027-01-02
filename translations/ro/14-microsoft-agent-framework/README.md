# Explorarea Microsoft Agent Framework

![Agent Framework](../../../translated_images/ro/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introducere

În această lecție vom aborda:

- Înțelegerea Microsoft Agent Framework: caracteristici cheie și valoare  
- Explorarea conceptelor-cheie din Microsoft Agent Framework
- Modele MAF avansate: fluxuri de lucru, middleware și memorie

## Obiective de învățare

După finalizarea acestei lecții, veți ști cum să:

- Construiți agenți AI pregătiți pentru producție folosind Microsoft Agent Framework
- Aplicați caracteristicile de bază ale Microsoft Agent Framework cazurilor de utilizare agentică
- Utilizați modele avansate, inclusiv fluxuri de lucru, middleware și observabilitate

## Exemple de cod 

Exemplele de cod pentru [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) se găsesc în acest depozit, în fișierele `xx-python-agent-framework` și `xx-dotnet-agent-framework` .

## Înțelegerea Microsoft Agent Framework

![Introducere în Agent Framework](../../../translated_images/ro/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) este cadrul unificat Microsoft pentru construirea agenților AI. Oferă flexibilitatea necesară pentru a aborda o gamă largă de cazuri de utilizare agentică întâlnite atât în mediile de producție, cât și în cele de cercetare, inclusiv:

- **Orchestrarea secvențială a agenților** în scenarii care necesită fluxuri de lucru pas cu pas.
- **Orchestrarea concurentă** în scenarii în care agenții trebuie să finalizeze sarcini simultan.
- **Orchestrarea prin chat de grup** în scenarii în care agenții pot colabora la o sarcină.
- **Orchestrarea prin transfer** în scenarii în care agenții își transferă sarcina unul altuia pe măsură ce subt sarcinile sunt finalizate.
- **Orchestrarea magnetică** în scenarii în care un agent manager creează și modifică o listă de sarcini și coordonează subagenții pentru finalizarea acestora.

Pentru a livra agenți AI în producție, MAF include și funcționalități pentru:

- **Observabilitate** prin utilizarea OpenTelemetry, care permite monitorizarea fiecărei acțiuni a agentului AI, inclusiv invocarea instrumentelor, pașii de orchestrare, fluxurile de raționament și performanța prin tablourile de bord Microsoft Foundry.
- **Securitate** prin găzduirea nativă a agenților în Microsoft Foundry, care include controale de securitate precum accesul bazat pe roluri, gestionarea datelor private și siguranța conținutului încorporată.
- **Durabilitate** deoarece firele de conversație și fluxurile de lucru ale agenților pot fi întrerupte, reluate și recuperate după erori, ceea ce permite procese de durată mai lungă.
- **Control** deoarece sunt acceptate fluxuri de lucru cu intervenție umană, în care sarcinile sunt marcate ca necesitând aprobarea unei persoane.

Microsoft Agent Framework pune accent și pe interoperabilitate prin:

- **Independență față de cloud** - Agenții pot rula în containere, local și în mai multe medii cloud.
- **Independență față de furnizor** - Agenții pot fi creați folosind SDK-ul preferat, inclusiv Azure OpenAI și OpenAI
- **Integrarea standardelor deschise** - Agenții pot utiliza protocoale precum Agent-to-Agent(A2A) și Model Context Protocol (MCP) pentru a descoperi și utiliza alți agenți și instrumente.
- **Pluginuri și conectori** - Se pot stabili conexiuni la servicii de date și memorie precum Microsoft Fabric, SharePoint, Pinecone și Qdrant.

Să vedem cum se aplică aceste caracteristici unora dintre conceptele de bază din Microsoft Agent Framework.

Rulați codul Microsoft Agent Framework local, implementați-l în Microsoft Foundry ca agent găzduit sau conectați-l la un agent de solicitări Foundry. Folosirea unui agent de solicitări înseamnă că Foundry gestionează orchestrarea agentului respectiv; implementarea unui agent găzduit înseamnă că propriul cod controlează orchestrarea, în timp ce Foundry se ocupă de găzduire. Consultați [Tipurile de agenți Microsoft pe scurt în Lecția 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) pentru a separa alegerea cadrului de alegerile privind mediul de execuție și găzduirea.

## Concepte-cheie din Microsoft Agent Framework

### Agenți

![Agent Framework](../../../translated_images/ro/agent-components.410a06daf87b4fef.webp)

**Crearea agenților**

Crearea agenților se realizează prin definirea serviciului de inferență (Furnizor LLM), a
set de instrucțiuni pe care agentul AI trebuie să le urmeze și a unui `name`.
Instalați dependențele cursului și configurați proiectul Microsoft Foundry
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

Pentru un punct final Azure OpenAI independent, consultați [exemplul Azure OpenAI din Lecția 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework include și doi clienți OpenAI. Diferența dintre ei ține de
API-ul pe care îl apelează:

• **`OpenAIChatClient`**: Folosește Responses API, API-ul mai nou utilizat în acest curs pentru agenți și instrumente.

• **`OpenAIChatCompletionClient`**: Folosește Chat Completions API, API-ul mai vechi de tipul „trimite mesaje, primește un răspuns”, folosit încă de multe aplicații existente.

În acest curs, ambii clienți se conectează la o implementare de model din Microsoft Foundry. Le transmiteți
valorile `azure_endpoint` și `credential`folosind `AZURE_OPENAI_ENDPOINT` și
`AZURE_OPENAI_DEPLOYMENT` valorile din [ghidul de configurare a cursului](../00-course-setup/README.md):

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

Dacă nu sunteți sigur pe care să-l alegeți, alegeți `OpenAIChatClient`. Valoarea `model` este
numele implementării dvs. Foundry, așa că respectă
[programul de retragere a modelelor Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
și nu pe cel al OpenAI.

Pentru un punct final Chat Completions compatibil cu OpenAI, specificați adresa URL de bază și modelul.
Acest [MiniMax](https://platform.minimaxi.com/) exemplu necesită și `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Pentru agenți la distanță care folosesc protocolul A2A, consultați [exemplul A2A din Lecția 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Rularea agenților**

Utilizați `agent.run()` pentru un răspuns complet. Pentru a primi actualizări pe măsură ce sosesc,
iterați prin `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Fiecare rulare a agentului poate avea și opțiuni pentru personalizarea unor parametri, precum `max_tokens` utilizat de agent, `tools` pe care agentul îl poate apela și chiar `model` propriu-zis utilizat de agent.

Acest lucru este util în situațiile în care sunt necesare anumite modele sau instrumente pentru a finaliza sarcina unui utilizator.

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

**Sesiunile agentului**

Utilizați `agent.create_session()` și transmiteți aceeași sesiune fiecărei rulări pentru a păstra
starea conversației între ture. O rulare fără sesiune nu partajează contextul
cu o rulare ulterioară.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Apoi puteți serializa sesiunea pentru a o stoca și reutiliza ulterior:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware pentru agenți**

Agenții interacționează cu instrumente și LLM-uri pentru a finaliza sarcinile utilizatorilor. În anumite scenarii, dorim să executăm acțiuni sau să urmărim aceste interacțiuni. Middleware-ul pentru agenți ne permite să facem acest lucru prin:

*Middleware pentru funcții*

Acest middleware ne permite să executăm o acțiune între agent și funcția/instrument pe care îl va apela. De exemplu, îl puteți folosi pentru a înregistra apelurile funcției.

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

Acest middleware ne permite să executăm sau să înregistrăm o acțiune între agent și solicitările adresate LLM-ului.

Acestea conțin informații importante, precum `messages` care sunt trimise serviciului AI.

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

În lecția despre [Memoria agentului](../13-agent-memory/README.md), ați văzut de ce este importantă memoria:
îi permite agentului să-și amintească ce i-ați spus, astfel încât să nu trebuiască să repetați informațiile.
Microsoft Agent Framework vă oferă trei componente de bază pentru memorie, fiecare construindu-se
pe cea anterioară. Nu aveți nevoie de toate trei deodată. Începeți cu sesiunile și
adăugați celelalte atunci când agentul are nevoie de ele.

*Memorie pe termen scurt cu sesiuni*

O **sesiune** păstrează istoricul unei conversații. Gândiți-vă la ea ca la un carnețel pe care agentul
îl păstrează în timp ce vorbiți. Ați întâlnit sesiunile în secțiunea Sesiunile agentului de mai sus:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Nu este necesară nicio configurare suplimentară. Agent Framework păstrează mesajele în sesiune
pentru dvs., folosind un furnizor de istoric **încorporat** (o componentă care încarcă și salvează mesajele)
numit `InMemoryHistoryProvider`. Acest carnețel există doar cât timp rulează programul.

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

Agentul poate răspunde „Lisabona” deoarece sesiunea restaurată păstrează mesajele
anterioare. Într-o aplicație reală, de obicei s-ar păstra câte o sesiune salvată pentru fiecare utilizator într-o bază de date,
nu într-un fișier local.

*Memorie pe termen lung cu furnizori de context*

Uneori, un agent ar trebui să-și amintească un fapt dintr-o *altă* conversație, cum ar fi
locul preferat al unui călător. Un **furnizor de context** se ocupă de acest lucru. Este o clasă mică, cu
două metode de tip hook pe care Agent Framework le apelează la fiecare rulare:

• **`before_run`**: Rulează înainte de apelarea modelului. Folosiți-l pentru a adăuga informațiile de care agentul ar trebui să-și amintească, precum „Acest călător preferă un loc la fereastră”.

• **`after_run`**: Rulează după ce modelul răspunde. Folosiți-l pentru a identifica informațiile noi care merită păstrate.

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

Pentru a-l utiliza, transmiteți furnizorul către `as_agent()` cu același `client` pe care l-ați creat la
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

A doua rulare începe o sesiune nouă, deci nu poate vedea prima conversație. Cu toate acestea,
agentul recomandă în continuare un loc la fereastră, deoarece `before_run` preferința salvată a fost adăugată
la instrucțiunile sale. Sesiunile funcționează în continuare ca înainte: Agent Framework adaugă automat furnizorul său
de istoric încorporat, dacă nu furnizați unul propriu.

Acest exemplu păstrează preferințele în memorie pentru toți utilizatorii, ceea ce este în regulă pentru învățare.
Într-o aplicație reală, le-ați salva într-o bază de date, separat pentru fiecare utilizator. Serviciile de memorie gata de utilizare se integrează
în același mod. De exemplu, pachetul opțional `agent-framework-mem0` oferă (o versiune preliminară
la momentul redactării) și furnizează `Mem0ContextProvider`, care stochează amintirile în
[Mem0](../13-agent-memory/README.md#mem0).

**Observabilitatea agenților**

Observabilitatea este importantă pentru construirea unor sisteme agentice fiabile și ușor de întreținut. MAF se integrează cu OpenTelemetry pentru a oferi urmăriri și indicatori, îmbunătățind observabilitatea.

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

MAF oferă fluxuri de lucru cu pași predefiniți pentru finalizarea unei sarcini, care includ agenți AI drept componente ale acestor pași.

Fluxurile de lucru sunt alcătuite din componente diferite, care permit un control mai bun al fluxului. Fluxurile de lucru permit și **orchestrarea mai multor agenți** și **salvarea punctelor de control** pentru a păstra starea fluxului de lucru.

Componentele de bază ale unui flux de lucru sunt:

**Executori**

Executorii primesc mesaje de intrare, îndeplinesc sarcinile atribuite și apoi produc un mesaj de ieșire. Astfel, fluxul de lucru avansează către finalizarea sarcinii generale. Executorii pot fi agenți AI sau logică personalizată.

**Muchii**

Muchiile definesc fluxul mesajelor într-un flux de lucru. Acestea pot fi:

*Muchii directe* - Conexiuni simple, unu-la-unu, între executori:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Muchii condiționale* - Se activează atunci când este îndeplinită o anumită condiție. De exemplu, când camerele de hotel nu sunt disponibile, un executor poate sugera alte opțiuni.

*Muchii de tip switch-case* - Direcționează mesajele către executori diferiți, în funcție de condițiile definite. De exemplu, dacă un client care călătorește are acces prioritar, sarcinile sale pot fi gestionate printr-un alt flux de lucru.

*Muchii de tip fan-out* - Trimit un mesaj către mai multe destinații.

*Muchii de tip fan-in* - Colectează mai multe mesaje de la executori diferiți și le trimite către o singură destinație.

**Evenimente**

Pentru a oferi o observabilitate mai bună a fluxurilor de lucru, MAF include evenimente încorporate pentru execuție, inclusiv:

- `WorkflowStartedEvent`  - Începe execuția fluxului de lucru
- `WorkflowOutputEvent` - Fluxul de lucru produce un rezultat
- `WorkflowErrorEvent` - Fluxul de lucru întâmpină o eroare
- `ExecutorInvokeEvent`  - Executorul începe procesarea
- `ExecutorCompleteEvent`  - Executorul termină procesarea
- `RequestInfoEvent` - Este emisă o solicitare

## Modele MAF avansate

Secțiunile de mai sus prezintă conceptele-cheie din Microsoft Agent Framework. Pe măsură ce construiți agenți mai complecși, iată câteva modele avansate de luat în considerare:

- **Compunerea middleware-ului**: Înlănțuiți mai mulți gestionari middleware (pentru înregistrare, autentificare și limitarea ratei) folosind middleware pentru funcții și chat, pentru un control detaliat asupra comportamentului agentului.
- **Salvarea punctelor de control ale fluxului de lucru**: Utilizați evenimentele fluxului de lucru și serializarea pentru a salva și relua procesele agentului care rulează mult timp.
- **Selectarea dinamică a instrumentelor**: Combinați RAG peste descrierile instrumentelor cu înregistrarea instrumentelor din MAF, pentru a prezenta numai instrumentele relevante pentru fiecare interogare.
- **Transfer între mai mulți agenți**: Utilizați muchiile fluxului de lucru și rutarea condițională pentru a orchestra transferurile între agenți specializați.

## Găzduirea agenților LangChain / și LangGraph în Microsoft Foundry

Microsoft Agent Framework este **interoperabil între frameworkuri** — nu ești limitat la agenți scriși cu MAF. Dacă ai deja un agent construit cu **LangChain** sau **LangGraph**, îl poți rula ca **agent găzduit în Microsoft Foundry** astfel încât Foundry să gestioneze mediul de execuție, sesiunile, scalarea, identitatea și endpointurile de protocol, în timp ce logica agentului tău rămâne în LangGraph.

Acest lucru se realizează cu pachetul `langchain_azure_ai.agents.hosting` , care expune un graf LangGraph compilat prin aceleași protocoale folosite de agenții găzduiți în Foundry.

**1. Instalează extra-ul pentru găzduire:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Extra-ul `hosting` instalează bibliotecile de protocol Foundry: `azure-ai-agentserver-responses` (endpointul compatibil cu OpenAI `/responses` și endpointul) generic `azure-ai-agentserver-invocations` (și `/invocations` generic).

**2. Alege un protocol de găzduire:**

| Protocol | Clasă gazdă | Endpoint | Utilizare |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Ai nevoie de chat compatibil cu OpenAI, streaming, istoricul răspunsurilor și organizarea conversațiilor în fire — opțiunea recomandată implicit pentru agenții conversaționali. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Ai nevoie de o structură JSON personalizată, de un endpoint de tip webhook sau de procesare non-conversațională. |

Deoarece **API-ul Responses este API-ul principal pentru dezvoltarea agenților în Foundry**, începe cu `ResponsesHostServer` pentru majoritatea agenților.

**3. Configurează variabilele de mediu** (`az login` mai întâi, astfel încât `DefaultAzureCredential` să se poată autentifica):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Când agentul rulează ulterior ca agent găzduit în Foundry, platforma injectează `FOUNDRY_PROJECT_ENDPOINT` automat.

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

**Comportamente cheie:**

- **Conversații**: Clienții continuă o conversație trimițând `previous_response_id` sau un `conversation` ID. Dacă graful tău este compilat cu un mecanism de verificare LangGraph, Foundry asociază starea conversației cu punctul de verificare (folosește în producție un mecanism de verificare durabil; `MemorySaver` este suficient pentru testarea locală).
- **Intervenție umană**: Dacă graful tău folosește LangGraph `interrupt()`, `ResponsesHostServer` expune întreruperea în așteptare ca element Responses `function_call` / `mcp_approval_request` , iar clienții reiau execuția cu un element corespunzător `function_call_output` / `mcp_approval_response`.
- **Implementează în Foundry**: Acest exemplu local `ResponsesHostServer` nu este, de unul singur, un șablon de implementare Foundry. Pentru o implementare efectivă, urmează ghidul actual [de pornire rapidă pentru agenți găzduiți](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), selectează opțiunea LangChain/pentru LangGraph și folosește exemplul întreținut pentru [agenții găzduiți în Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Implementarea necesită rolul **Foundry Project Manager** și îndeplinirea unor cerințe suplimentare pentru proiect; consultă șablonul înainte de a crea resurse.

O versiune locală executabilă a acestui exemplu se află în [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pentru tutorialul complet despre găzduirea LangGraph, inclusiv protocolul Invocations, schemele personalizate de solicitare și depanarea, consultă [Găzduiește agenți LangGraph ca agenți găzduiți în Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemple de cod 

Exemple de cod pentru Microsoft Agent Framework se găsesc în acest depozit, în `xx-python-agent-framework` și `xx-dotnet-agent-framework` fișiere.

## Mai ai întrebări despre Microsoft Agent Framework?

Alătură-te [Discordului Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni de consultanță și a primi răspunsuri la întrebările tale despre agenții AI.
## Lecția anterioară

[Memoria agenților AI](../13-agent-memory/README.md)

## Lecția următoare

[Crearea agenților pentru utilizarea computerului (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->