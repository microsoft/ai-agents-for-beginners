# Istraživanje Microsoft Agent Frameworka

![Agent Framework](../../../translated_images/hr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Uvod

U ovoj ćemo lekciji obraditi:

- Razumijevanje Microsoft Agent Frameworka: ključne značajke i vrijednost  
- Istraživanje ključnih koncepata Microsoft Agent Frameworka
- Napredni obrasci MAF-a: tijekovi rada, međuprogramska oprema i memorija

## Ciljevi učenja

Nakon završetka ove lekcije znat ćete kako:

- izraditi AI agente spremne za produkciju pomoću Microsoft Agent Frameworka
- primijeniti ključne značajke Microsoft Agent Frameworka na svoje slučajeve upotrebe agenata
- koristiti napredne obrasce, uključujući tijekove rada, međuprogramsku opremu i observabilnost

## Primjeri koda 

Primjere koda za [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) možete pronaći u ovom repozitoriju, u datotekama `xx-python-agent-framework` i `xx-dotnet-agent-framework` .

## Razumijevanje Microsoft Agent Frameworka

![Uvod u framework](../../../translated_images/hr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) Microsoftov je objedinjeni framework za izradu AI agenata. Nudi fleksibilnost za rješavanje brojnih slučajeva upotrebe agenata u produkcijskim i istraživačkim okruženjima, uključujući:

- **Orkestracija sekvencijalnih agenata** u scenarijima koji zahtijevaju tijekove rada korak po korak.
- **Istodobna orkestracija** u scenarijima u kojima agenti trebaju istodobno obavljati zadatke.
- **Orkestracija grupnog razgovora** u scenarijima u kojima agenti mogu surađivati na jednom zadatku.
- **Orkestracija predaje** u scenarijima u kojima agenti predaju zadatak jedni drugima nakon dovršetka podzadataka.
- **Magnetska orkestracija** u scenarijima u kojima agent upravitelj izrađuje i mijenja popis zadataka te koordinira podagente kako bi dovršili zadatak.

Kako bi se omogućila produkcijska primjena AI agenata, MAF uključuje i značajke za:

- **Observabilnost** putem OpenTelemetryja, koji omogućuje praćenje svake radnje AI agenta, uključujući pozive alata, korake orkestracije, tijekove zaključivanja i praćenje performansi putem nadzornih ploča Microsoft Foundryja.
- **Sigurnost** hostiranjem agenata izravno na Microsoft Foundryju, koji obuhvaća sigurnosne kontrole kao što su pristup na temelju uloga, rukovanje privatnim podacima i ugrađena sigurnost sadržaja.
- **Otpornost** jer se niti agenata i tijekovi rada mogu pauzirati, nastaviti i oporaviti od pogrešaka, što omogućuje dulje procese.
- **Kontrola** jer su podržani tijekovi rada s čovjekom u petlji, u kojima su zadaci označeni kao oni za koje je potrebno ljudsko odobrenje.

Microsoft Agent Framework usmjeren je i na interoperabilnost, i to:

- **neovisnošću o oblaku** - Agenti se mogu pokretati u spremnicima, lokalno i u više različitih oblaka.
- **neovisnošću o pružatelju usluga** - Agenti se mogu izraditi pomoću željenog SDK-a, uključujući Azure OpenAI i OpenAI
- **integracijom otvorenih standarda** - Agenti mogu koristiti protokole kao što su Agent-to-Agent(A2A) i Model Context Protocol (MCP) za otkrivanje i korištenje drugih agenata i alata.
- **Dodaci i poveznici** - Moguće je uspostaviti veze s podatkovnim i memorijskim servisima kao što su Microsoft Fabric, SharePoint, Pinecone i Qdrant.

Pogledajmo kako se te značajke primjenjuju na neke od ključnih koncepata Microsoft Agent Frameworka.

Pokrenite kod za Microsoft Agent Framework lokalno, implementirajte ga u Microsoft Foundry kao hostiranog agenta ili ga povežite s prompt agentom u Foundryju. Korištenje prompt agenta znači da Foundry upravlja orkestracijom tog agenta; implementacija hostiranog agenta znači da vaš kod upravlja orkestracijom, dok Foundry upravlja hostingom. Pročitajte [Pregled vrsta agenata u Microsoftu u lekciji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) kako biste razlikovali odabir frameworka od izbora okruženja za izvođenje i hostinga.

## Ključni koncepti Microsoft Agent Frameworka

### Agenti

![Agent Framework](../../../translated_images/hr/agent-components.410a06daf87b4fef.webp)

**Stvaranje agenata**

Agent se stvara definiranjem servisa za zaključivanje (pružatelj LLM-a),
skupa uputa kojih se AI agent treba pridržavati i dodijeljenog `name`.
Instalirajte ovisnosti kolegija i konfigurirajte projekt Microsoft Foundry
pomoću [vodiča za postavljanje kolegija](../00-course-setup/README.md) prije pokretanja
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

Za samostalnu krajnju točku Azure OpenAI pogledajte [primjer Azure OpenAI iz lekcije 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Ako koristite i OpenAI, postavite `OPENAI_API_KEY` u svojem okruženju. `OpenAIChatClient`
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

Za krajnju točku Chat Completions kompatibilnu s OpenAI-jem navedite njezin osnovni URL i model.
Za ovaj [MiniMax](https://platform.minimaxi.com/) primjer potrebno je i `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Za udaljene agente koji koriste protokol A2A pogledajte [primjer A2A iz lekcije 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Pokretanje agenata**

Upotrijebite `agent.run()` za potpun odgovor. Da biste primali ažuriranja čim stignu,
iterirajte kroz `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Svako pokretanje agenta može imati i mogućnosti prilagodbe parametara, kao što su `max_tokens` koji agent koristi, `tools` koje alate taj agent može pozivati, pa čak i `model` koji se koristi za agenta.

To je korisno kada su za izvršavanje korisnikova zadatka potrebni određeni modeli ili alati.

**Alati**

Alati se mogu definirati prilikom definiranja agenta:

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

kao i prilikom pokretanja agenta:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sesije agenata**

Upotrijebite `agent.create_session()` i proslijedite istu sesiju svakom pokretanju kako biste sačuvali
stanje razgovora između poteza. Pokretanje bez sesije ne dijeli kontekst
sa sljedećim pokretanjem.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Sesiju zatim možete serijalizirati i pohraniti za kasniju upotrebu:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Međuprogramska oprema agenata**

Agenti stupaju u interakciju s alatima i LLM-ovima kako bi izvršili korisničke zadatke. U nekim scenarijima želimo izvršiti radnju ili je pratiti između tih interakcija. Međuprogramska oprema agenata omogućuje nam to putem:

*Međuprogramska oprema funkcija*

Ta nam međuprogramska oprema omogućuje izvršavanje radnje između agenta i funkcijskog/alata koji će pozivati. Primjer upotrebe bio bi bilježenje poziva funkcije.

U kodu u nastavku `next` određuje hoće li se pozvati sljedeća međuprogramska oprema ili sama funkcija.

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

*Međuprogramska oprema za razgovor*

Ta nam međuprogramska oprema omogućuje izvršavanje ili bilježenje radnje između agenta i zahtjeva upućenih LLM-u.

Ona sadrži važne informacije kao što su `messages` koji se šalju AI servisu.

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

**Memorija agenata**

Kao što je objašnjeno u `Agentic Memory` lekciji, memorija je važan element koji agentu omogućuje rad u različitim kontekstima. MAF nudi nekoliko različitih vrsta memorije:

*Pohrana u memoriji*

To je memorija pohranjena u sesijama tijekom izvođenja aplikacije.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Trajne poruke*

Ta se memorija koristi za pohranu povijesti razgovora u različitim sesijama. Definira se pomoću `chat_message_store_factory` :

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

*Dinamička memorija*

Ta se memorija dodaje kontekstu prije pokretanja agenata. Može se pohraniti u vanjskim servisima kao što je mem0:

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

**Observabilnost agenata**

Observabilnost je važna za izradu pouzdanih sustava agenata koje je lako održavati. MAF se integrira s OpenTelemetryjem radi pružanja praćenja i metrika za bolju observabilnost.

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

### Tijekovi rada

MAF nudi unaprijed definirane korake za dovršavanje zadatka u obliku tijekova rada, koji uključuju AI agente kao komponente tih koraka.

Tijekovi rada sastoje se od različitih komponenti koje omogućuju bolju kontrolu tijeka. Omogućuju i **orkestraciju više agenata** i **stvaranje kontrolnih točaka** za spremanje stanja tijekova rada.

Ključne komponente tijeka rada su:

**Izvršitelji**

Izvršitelji primaju ulazne poruke, obavljaju dodijeljene zadatke, a zatim stvaraju izlaznu poruku. Time se tijek rada pomiče prema dovršetku većeg zadatka. Izvršitelji mogu biti AI agenti ili prilagođena logika.

**Poveznice**

Poveznice definiraju tijek poruka u tijeku rada. Mogu biti:

*Izravne poveznice* - Jednostavne veze jedan-na-jedan između izvršitelja:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Uvjetne poveznice* - Aktiviraju se nakon ispunjenja određenog uvjeta. Primjerice, kada nema slobodnih hotelskih soba, izvršitelj može predložiti druge mogućnosti.

*Poveznice switch-case* - Usmjeravaju poruke različitim izvršiteljima na temelju definiranih uvjeta. Primjerice, ako putnik ima prioritetni pristup, njegovi će se zadaci obrađivati u drugom tijeku rada.

*Poveznice fan-out* - Šalju jednu poruku na više odredišta.

*Poveznice fan-in* - Prikupljaju više poruka od različitih izvršitelja i šalju ih jednom odredištu.

**Događaji**

Kako bi omogućio bolju observabilnost tijekova rada, MAF nudi ugrađene događaje za izvršavanje, uključujući:

- `WorkflowStartedEvent`  - Početak izvršavanja tijeka rada
- `WorkflowOutputEvent` - Tijek rada daje izlaz
- `WorkflowErrorEvent` - Tijek rada nailazi na pogrešku
- `ExecutorInvokeEvent`  - Izvršitelj započinje obradu
- `ExecutorCompleteEvent`  - Izvršitelj završava obradu
- `RequestInfoEvent` - Izdaje se zahtjev

## Napredni obrasci MAF-a

Gornji odjeljci obuhvaćaju ključne koncepte Microsoft Agent Frameworka. Dok izrađujete složenije agente, razmotrite sljedeće napredne obrasce:

- **Sastavljanje međuprogramske opreme**: Povežite više rukovatelja međuprogramske opreme u lanac (bilježenje, autentifikacija, ograničavanje učestalosti) pomoću međuprogramske opreme za funkcije i razgovor, radi precizne kontrole ponašanja agenta.
- **Stvaranje kontrolnih točaka tijeka rada**: Upotrijebite događaje tijeka rada i serijalizaciju za spremanje i nastavljanje dugotrajnih procesa agenata.
- **Dinamički odabir alata**: Kombinirajte RAG nad opisima alata i registraciju alata u MAF-u kako biste za svaki upit prikazali samo relevantne alate.
- **Predaja između više agenata**: Upotrijebite poveznice tijeka rada i uvjetno usmjeravanje za orkestraciju predaje između specijaliziranih agenata.

## Hostanje agenata LangChaina / i LangGrapha na Microsoft Foundryju

Microsoft Agent Framework **interoperabilan je s drugim frameworkovima** — niste ograničeni na agente izrađene pomoću MAF-a. Ako već imate agenta izrađenog pomoću **LangChaina** ili **LangGrapha**, možete ga pokrenuti kao **hostiranog agenta u Microsoft Foundryju** kako bi Foundry umjesto vas upravljao okruženjem za izvođenje, sesijama, skaliranjem, identitetom i krajnjim točkama protokola, dok vaša logika agenta ostaje u LangGraphu.

To se postiže pomoću paketa `langchain_azure_ai.agents.hosting` , koji izlaže kompilirani graf LangGraph preko istih protokola koje koriste hostirani agenti u Foundryju.

**1. Instalirajte dodatak za hosting:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Dodatak `hosting` instalira biblioteke protokola za Foundry: `azure-ai-agentserver-responses` (krajnju točku kompatibilnu s OpenAI-jem za `/responses` API) i `azure-ai-agentserver-invocations` (generičku krajnju točku za `/invocations` API.).

**2. Odaberite protokol za hosting:**

| Protokol | Klasa hosta | Krajnja točka | Koristite kada |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Želite razgovor kompatibilan s OpenAI-jem, strujanje, povijest odgovora i nizanje razgovora — preporučena zadana postavka za agente koji vode razgovore. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potreban vam je prilagođeni JSON oblik, krajnja točka nalik webhooku ili obrada koja nije razgovorna. |

Budući da je **Responses API primarni API za razvoj agenata u Foundryju**, za većinu agenata započnite s `ResponsesHostServer` .

**3. Konfigurirajte varijable okruženja** (`az login` najprije kako bi se `DefaultAzureCredential` mogao autentificirati):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kada se agent poslije pokrene kao hostirani agent u Foundryju, platforma automatski umeće `FOUNDRY_PROJECT_ENDPOINT` .

**4. Izložite agenta LangGraph preko protokola Responses:**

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

Pokrenite ga lokalno pomoću `python main.py`, a zatim pošaljite zahtjev Responses na `http://localhost:8088/responses`.

**Ključna ponašanja:**

- **Razgovori**: Klijenti nastavljaju razgovor prosljeđivanjem `previous_response_id` ili `conversation` ID-ja. Ako je vaš graf kompiliran s kontrolnom točkom LangGraph, Foundry povezuje stanje razgovora s kontrolnom točkom (u produkciji koristite trajnu kontrolnu točku; `MemorySaver` za lokalno testiranje dovoljna je).
- **Čovjek u petlji**: Ako vaš graf koristi LangGraph `interrupt()`, `ResponsesHostServer` prikazuje neriješeni prekid kao stavku Responses `function_call` / `mcp_approval_request` , a klijenti nastavljaju razgovor pomoću odgovarajuće stavke `function_call_output` / `mcp_approval_response`.
- **Implementacija u Foundryju**: Ovaj lokalni `ResponsesHostServer` primjer sam po sebi nije predložak za implementaciju u Foundryju. Za stvarnu implementaciju slijedite aktualne upute za brzi početak za [hostiranog agenta](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), odaberite put za LangChain/i LangGraph te upotrijebite održavani [primjer hostiranog agenta u Foundryju](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Za implementaciju su potrebni uloga **Foundry Project Manager** i dodatni preduvjeti projekta; pregledajte predložak prije dodjele resursa.

Lokalna verzija ovog primjera koju je moguće pokrenuti nalazi se u [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Za cjelovit vodič za hosting na LangGraphu, uključujući protokol Invocations, prilagođene sheme zahtjeva i rješavanje problema, pogledajte [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Primjeri koda 

Primjere koda za Microsoft Agent Framework možete pronaći u ovom repozitoriju u datotekama `xx-python-agent-framework` i `xx-dotnet-agent-framework`.

## Imate još pitanja o Microsoft Agent Frameworku?

Pridružite se poslužitelju [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u konzultacijama i dobili odgovore na pitanja o AI agentima.
## Prethodna lekcija

[Memorija za AI agente](../13-agent-memory/README.md)

## Sljedeća lekcija

[Izrada agenata za upravljanje računalom (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->