# Istraživanje Microsoft Agent Frameworka

![Agent Framework](../../../translated_images/hr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Uvod

Ova lekcija će obuhvatiti:

- Razumijevanje Microsoft Agent Frameworka: Ključne značajke i vrijednost  
- Istraživanje ključnih koncepata Microsoft Agent Frameworka
- Napredni MAF obrasci: Radni tokovi, posrednički softver i memorija

## Ciljevi učenja

Nakon završetka ove lekcije, znat ćete kako:

- Izgraditi AI agente spremne za proizvodnju koristeći Microsoft Agent Framework
- Primijeniti osnovne značajke Microsoft Agent Frameworka na vaše agentne slučajeve upotrebe
- Koristiti napredne obrasce uključujući radne tokove, posrednički softver i promatranje

## Primjeri koda 

Primjeri koda za [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) nalaze se u ovom spremištu pod datotekama `xx-python-agent-framework` i `xx-dotnet-agent-framework`.

## Razumijevanje Microsoft Agent Frameworka

![Framework Intro](../../../translated_images/hr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) je Microsoftov jedinstveni okvir za izgradnju AI agenata. Nudi fleksibilnost za rješavanje širokog spektra agenata u scenarijima proizvodnje i istraživanja, uključujući:

- **Sekvencijalnu orkestraciju agenata** u scenarijima gdje su potrebni radni koraci jedan po jedan.
- **Istovremenu orkestraciju** u scenarijima gdje agenti trebaju obaviti zadatke u isto vrijeme.
- **Orkestraciju grupnog chata** u scenarijima gdje agenti mogu surađivati na jednom zadatku.
- **Orkestraciju prebacivanja** u scenarijima gdje agenti prenose zadatak jedan drugome kako se dijelovi zadatka dovršavaju.
- **Magnetsku orkestraciju** u scenarijima gdje agent-menadžer kreira i mijenja popis zadataka i upravlja koordinacijom pod-agenta za izvršenje zadatka.

Za isporuku AI agenata u produkciji, MAF također uključuje značajke za:

- **Promatranje (Observability)** putem korištenja OpenTelemetry gdje se svaka akcija AI Agenta uključujući poziv alata, korake orkestracije, tokove rezoniranja i praćenje performansi vidi kroz Microsoft Foundry nadzorne ploče.
- **Sigurnost** hostanjem agenata nativno na Microsoft Foundry što uključuje sigurnosne kontrole kao što su pristup temeljen na ulogama, rukovanje privatnim podacima i ugrađenu sigurnost sadržaja.
- **Otpornost** jer se niti i radni tokovi agenata mogu pauzirati, nastaviti i oporaviti od pogrešaka što omogućuje dugotrajnije procese.
- **Kontrola** jer su podržani radni tokovi sa ljudima u petlji gdje su zadaci označeni kao oni koji zahtijevaju ljudsko odobrenje.

Microsoft Agent Framework je također fokusiran na interoperabilnost kroz:

- **Biti neovisan o oblaku** - Agentima je omogućeno da rade u kontejnerima, lokalno i preko više različitih oblaka.
- **Biti neovisan o pružatelju usluga** - Agenti se mogu kreirati kroz preferirani SDK uključujući Azure OpenAI i OpenAI
- **Integrirati otvorene standarde** - Agenti mogu koristiti protokole poput Agent-to-Agent (A2A) i Model Context Protocol (MCP) za otkrivanje i korištenje drugih agenata i alata.
- **Dodaci i konektori** - Mogu se povezati usluge podataka i memorije poput Microsoft Fabric, SharePoint, Pinecone i Qdrant.

Pogledajmo kako se ove značajke primjenjuju na neke od osnovnih koncepata Microsoft Agent Frameworka.

Pokrenite svoj Microsoft Agent Framework kod lokalno, implementirajte ga kao hostiranog agenta na Microsoft Foundry ili ga povežite s Foundry agentom koji koristi prompt. Korištenje prompt agenta znači da Foundry upravlja orkestracijom tog agenta; implementacija hostiranog agenta znači da vaš kod upravlja orkestracijom dok Foundry upravlja hostingom. Pogledajte [Microsoftove tipove agenata na prvi pogled u Lekciji 02](../02-explore-agentic-frameworks/README.md#microsoft-tipovi-agenata-na-prvi-pogled) da biste odvojili izbor okvira od izbora pokretanja i hostinga.

## Ključni koncepti Microsoft Agent Frameworka

### Agenti

![Agent Framework](../../../translated_images/hr/agent-components.410a06daf87b4fef.webp)

**Kreiranje agenata**

Kreiranje agenta se izvodi definiranjem usluge inferencije (LLM provider), 
skupa uputa koje AI Agent treba slijediti i dodijeljenog `name`.
Instalirajte ovisnosti tečaja i konfigurirajte svoj Microsoft Foundry projekt
koristeći [vodič za postavljanje tečaja](../00-course-setup/README.md) prije pokretanja
ovih primjera.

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

Za samostalnu Azure OpenAI krajnju točku, pogledajte [Azure OpenAI primjer u Lekciji 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Ako također koristite OpenAI, postavite `OPENAI_API_KEY` u svom okruženju. `OpenAIChatClient`
koristi Responses API, a `OpenAIChatCompletionClient` koristi Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Za krajnju točku kompatibilnu s OpenAI Chat Completions, navedite osnovnu URL adresu i model.
Ovaj primjer [MiniMax](https://platform.minimaxi.com/) također zahtijeva `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Za udaljene agente koji koriste A2A protokol, pogledajte [Lesson 11 A2A primjer](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Pokretanje agenata**

Koristite `agent.run()` za cjeloviti odgovor. Za dobivanje ažuriranja čim stignu,
iterirajte preko `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Svako pokretanje agenta može također imati opcije za prilagođavanje parametara kao što su `max_tokens` koje agent koristi, `tools` koje agent može pozivati, pa čak i sam `model` koji agent koristi.

Ovo je korisno u slučajevima kada su potrebni specifični modeli ili alati za dovršetak korisnikovog zadatka.

**Alati**

Alati se mogu definirati kako prilikom definiranja agenta:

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

tako i prilikom pokretanja agenta:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sesije agenata**

Koristite `agent.create_session()` i predajte istu sesiju za svako pokretanje kako biste zadržali
stanje razgovora tijekom izmjena. Pokretanje bez sesije ne dijeli kontekst
s kasnijim pokretanjem.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Zatim možete serijalizirati sesiju za kasnije korištenje:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Posrednički softver za agente**

Agenti se povezuju s alatima i LLM-ovima kako bi dovršili korisnikove zadatke. U određenim scenarijima želimo izvršiti ili pratiti interakcije između ovih. Posrednički softver omogućuje to kroz:

*Posrednički softver funkcija*

Ovaj posrednički softver omogućuje izvršavanje akcije između agenta i funkcije/alata kojeg će pozivati. Primjer korištenja je izvršavanje logiranja na poziv funkcije.

U sljedećem kodu `next` definira treba li se pozvati sljedeći posrednički softver ili stvarna funkcija.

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

*Posrednički softver za chat*

Ovaj posrednički softver omogućuje izvršavanje ili logiranje akcije između agenta i zahtjeva prema LLM.

Sadrži važne podatke kao što su `messages` koji se šalju AI servisu.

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

**Memorija agenta**

Kao što je objašnjeno u lekciji `Agentic Memory`, memorija je važan element koji omogućuje agentu rad u različitim kontekstima. MAF nudi nekoliko različitih vrsta memorije:

*Memorija u radnom prostoru (In-Memory Storage)*

To je memorija pohranjena u sesijama tijekom rada aplikacije.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Trajne poruke (Persistent Messages)*

Ovu memoriju koristimo kod pohrane povijesti razgovora između različitih sesija. Definira se korištenjem `chat_message_store_factory` :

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

*Dinamička memorija (Dynamic Memory)*

Ovu memoriju dodajemo u kontekst prije pokretanja agenata. Ova memorija može biti pohranjena u vanjskim servisima kao što je mem0:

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

**Promatranje agenta (Agent Observability)**

Promatranje je važno za izgradnju pouzdanih i održivih agenata. MAF se integrira s OpenTelemetry za pružanje traga i mjera za bolju promatljivost.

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

### Radni tokovi

MAF može definirati radne tokove koji su unaprijed definirani koraci za dovršetak zadatka i uključuju AI agente kao komponente u tim koracima.

Radni tokovi se sastoje od različitih komponenti koje omogućuju bolju kontrolu toka. Radni tokovi također omogućuju **orkestraciju više agenata** i **checkpointing** za spremanje stanja radnog toka.

Osnovne komponente radnog toka su:

**Izvršitelji (Executors)**

Izvršitelji primaju ulazne poruke, izvršavaju zadatke i proizvode izlaznu poruku. To pomiče radni tok prema završetku većeg zadatka. Izvršitelji mogu biti AI agenti ili prilagođena logika.

**Čvorovi veze (Edges)**

Čvorovi se koriste za definiranje toka poruka u radnom toku. Oni mogu biti:

*Izravni čvorovi (Direct Edges)* - Jednostavne veze jedan-na-jedan između izvršitelja:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Uvjetni čvorovi (Conditional Edges)* - Aktiviraju se nakon što je ispunjen određeni uvjet. Na primjer, kad hotelske sobe nisu dostupne, izvršitelj može predložiti druge opcije.

*Preklopni čvorovi (Switch-case Edges)* - Usmjeravaju poruke različitim izvršiteljima na temelju definiranih uvjeta. Na primjer, ako putnik ima prioritetni pristup, njegovi će zadaci biti obrađeni kroz drugi radni tok.

*Čvorovi raširivanja (Fan-out Edges)* - Šalju jednu poruku na više odredišta.

*Čvorovi sabiranja (Fan-in Edges)* - Prikupljaju više poruka od različitih izvršitelja i šalju ih na jedno odredište.

**Događaji (Events)**

Za bolju promatljivost radnih tokova, MAF nudi ugrađene događaje za izvršavanje uključujući:

- `WorkflowStartedEvent`  - Početak izvršavanja radnog toka
- `WorkflowOutputEvent` - Radni tok proizvodi izlaz
- `WorkflowErrorEvent` - Radni tok susreće pogrešku
- `ExecutorInvokeEvent`  - Izvršitelj započinje procesiranje
- `ExecutorCompleteEvent`  - Izvršitelj završava procesiranje
- `RequestInfoEvent` - Izdan je zahtjev

## Napredni MAF Obrasci

Gornji odjeljci pokrivaju ključne koncepte Microsoft Agent Frameworka. Kako gradite složenije agente, ovdje su neki napredni obrasci za razmatranje:

- **Sastav posredničkog softvera (Middleware Composition)**: Povežite više rukovatelja posredničkog softvera (logiranje, autentikacija, ograničenje brzine) koristeći middleware za funkcije i chat za preciznu kontrolu ponašanja agenta.
- **Checkpointing radnih tokova**: Koristite događaje radnog toka i serijalizaciju za spremanje i nastavak dugotrajnih procesa agenata.
- **Dinamički odabir alata**: Kombinirajte RAG preko opisa alata s registracijom alata u MAF-u kako biste prikazali samo relevantne alate po upitu.
- **Prijenos zadataka među više agenata**: Koristite veze radnog toka i uvjetno usmjeravanje za orkestraciju prijenosa između specijaliziranih agenata.

## Hostanje LangChain / LangGraph agenata na Microsoft Foundry

Microsoft Agent Framework je **interoperabilan na razini frameworka** — niste ograničeni na agente napisane samo u MAF-u. Ako već imate agenta izgrađenog pomoću **LangChain** ili **LangGraph**, možete ga pokrenuti kao **hostiranog agenta u Microsoft Foundry** tako da Foundry upravlja okruženjem za pokretanje, sesijama, skaliranjem, identitetom i krajnjim točkama protokola, dok vaša logika ostaje u LangGraph.

Ovo se radi paketom `langchain_azure_ai.agents.hosting`, koji izlaže prevedeni LangGraph graf preko istih protokola koje koriste Foundry hostirani agenti.

**1. Instalirajte dodatak za hostanje:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Dodatak `hosting` instalira Foundry knjižnice protokola: `azure-ai-agentserver-responses` (OpenAI-kompatibilna `/responses` krajnja točka) i `azure-ai-agentserver-invocations` (generička `/invocations` krajnja točka).

**2. Odaberite protokol hostanja:**

| Protokol | Klasa domaćina | Krajnja točka | Koristi kada |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Želite OpenAI-kompatibilan chat, streaming, povijest odgovora i kontekst razgovora — preporučeni zadani izbor za konverzacijske agente. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Trebate prilagođeni JSON oblik, webhook stil krajnju točku ili nekonverzacijski proces. |

Budući da je **Responses API primarni API za razvoj agenata u Foundry** , počnite s `ResponsesHostServer` za većinu agenata.

**3. Konfigurirajte varijable okoline** (`az login` prvo kako bi `DefaultAzureCredential` mogao autentificirati):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kad agent kasnije radi kao hostirani agent u Foundry-ju, platforma automatski ubrizga `FOUNDRY_PROJECT_ENDPOINT`.

**4. Izložite LangGraph agenta preko Responses protokola:**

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

Pokrenite lokalno s `python main.py`, zatim pošaljite Requests preko `http://localhost:8088/responses`.

**Ključna ponašanja:**

- **Razgovori**: Klijenti nastavljaju razgovor predajući `previous_response_id` ili identifikator `conversation`. Ako je vaš graf kompajliran s LangGraph checkpointerom, Foundry povezuje stanje razgovora s kontrolnom točkom (u produkciji koristite trajnijeg checkpointera; `MemorySaver` je prikladan za lokalno testiranje).
- **Čovjek u petlji**: Ako vaš graf koristi LangGraph `interrupt()`, `ResponsesHostServer` prikazuje čekajuću interupciju kao stavku u Responses `function_call` / `mcp_approval_request`, a klijenti nastavljaju s podudarnim `function_call_output` / `mcp_approval_response`.
- **Implementacija u Foundry**: Koristite Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (lokalno, zahtijeva Docker), zatim `azd provision` i `azd deploy`. Implementacija hostiranog agenta zahtijeva ulogu **Foundry Project Manager**.

Izvršna verzija ovog primjera nalazi se u [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Za potpuni vodič (Invocations protokol, prilagođene sheme zahtjeva i rješavanje problema), pogledajte [Hostanje LangGraph agenata kao Foundry hostiranih agenata](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Primjeri koda 

Primjere koda za Microsoft Agent Framework možete pronaći u ovom spremištu u datotekama `xx-python-agent-framework` i `xx-dotnet-agent-framework`.

## Imate li još pitanja o Microsoft Agent Frameworku?

Pridružite se [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) da se povežete s drugim učenicima, prisustvujete radnom vremenu i dobijete odgovore na pitanja o vašim AI agentima.
## Prethodna lekcija

[Memorija za AI Agente](../13-agent-memory/README.md)

## Sljedeća lekcija

[Izrada agenata za korištenje računala (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->