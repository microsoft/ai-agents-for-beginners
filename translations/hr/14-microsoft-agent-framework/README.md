# Istraživanje Microsoft Agent Frameworka

![Okvir za agente](../../../translated_images/hr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Uvod

U ovoj ćemo lekciji obraditi:

- Razumijevanje Microsoft Agent Frameworka: ključne značajke i vrijednost  
- Istraživanje ključnih koncepata Microsoft Agent Frameworka
- Napredni obrasci MAF-a: tijekovi rada, međuprogramska oprema i memorija

## Ciljevi učenja

Nakon završetka ove lekcije znat ćete kako:

- Izraditi AI agente spremne za produkciju pomoću Microsoft Agent Frameworka
- Primijeniti temeljne značajke Microsoft Agent Frameworka u svojim slučajevima upotrebe agenata
- Upotrebljavati napredne obrasce, uključujući tijekove rada, međuprogramsku opremu i mogućnost promatranja

## Primjeri koda 

Primjeri koda za [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) nalaze se u ovom repozitoriju u datotekama `xx-python-agent-framework` i `xx-dotnet-agent-framework`.

## Razumijevanje Microsoft Agent Frameworka

![Uvod u okvir](../../../translated_images/hr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) Microsoftov je objedinjeni okvir za izradu AI agenata. Nudi fleksibilnost potrebnu za rješavanje širokog raspona slučajeva upotrebe agenata u produkcijskim i istraživačkim okruženjima, uključujući:

- **Sekvencijsku orkestraciju agenata** u scenarijima koji zahtijevaju tijekove rada korak po korak.
- **Istodobnu orkestraciju** u scenarijima u kojima agenti moraju istodobno obavljati zadatke.
- **Orkestraciju grupnog razgovora** u scenarijima u kojima agenti mogu surađivati na jednom zadatku.
- **Orkestraciju predaje zadataka** u scenarijima u kojima agenti predaju zadatak jedan drugome nakon dovršetka podzadataka.
- **Magnetsku orkestraciju** u scenarijima u kojima agent upravitelj stvara i mijenja popis zadataka te koordinira podagente kako bi dovršili zadatak.

Kako bi omogućio upotrebu AI agenata u produkciji, MAF uključuje i značajke za:

- **Mogućnost promatranja** putem OpenTelemetryja, pri čemu se svaka radnja AI agenta, uključujući pozivanje alata, korake orkestracije i tijekove zaključivanja, prati, a performanse nadziru putem nadzornih ploča Microsoft Foundryja.
- **Sigurnost** zahvaljujući izvornom hostanju agenata na Microsoft Foundryju, koje obuhvaća sigurnosne kontrole kao što su pristup na temelju uloga, obrada privatnih podataka i ugrađena zaštita sadržaja.
- **Trajnost** jer se niti agenata i tijekovi rada mogu pauzirati, nastaviti i oporaviti od pogrešaka, što omogućuje dulje izvođenje procesa.
- **Kontrolu** jer su podržani tijekovi rada s čovjekom u petlji, u kojima su zadaci označeni kao oni koji zahtijevaju ljudsko odobrenje.

Microsoft Agent Framework usmjeren je i na interoperabilnost kroz:

- **Neovisnost o oblaku** - Agenti se mogu pokretati u spremnicima, lokalno i u različitim oblacima.
- **Neovisnost o pružatelju usluga** - Agente možete izraditi pomoću željenog SDK-a, uključujući Azure OpenAI i OpenAI
- **Integraciju otvorenih standarda** - Agenti mogu upotrebljavati protokole kao što su Agent-to-Agent(A2A) i Model Context Protocol (MCP) za otkrivanje i upotrebu drugih agenata i alata.
- **Dodatke i poveznike** - Moguće je uspostaviti veze s uslugama za podatke i memoriju kao što su Microsoft Fabric, SharePoint, Pinecone i Qdrant.

Pogledajmo kako se te značajke primjenjuju na neke od temeljnih koncepata Microsoft Agent Frameworka.

Kôd za Microsoft Agent Framework pokrenite lokalno, implementirajte ga u Microsoft Foundry kao hostanog agenta ili ga povežite s prompt-agentom u Foundryju. Upotreba prompt-agenta znači da Foundry pokreće orkestraciju tog agenta; implementacija hostanog agenta znači da vaš kôd upravlja orkestracijom, a Foundry upravlja hostanjem. Pregledajte [Vrste Microsoftovih agenata ukratko u 2. lekciji](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) kako biste odvojili odabir okvira od odabira okruženja za izvođenje i hostanja.

## Ključni koncepti Microsoft Agent Frameworka

### Agenti

![Okvir za agente](../../../translated_images/hr/agent-components.410a06daf87b4fef.webp)

**Izrada agenata**

Agent se izrađuje definiranjem usluge zaključivanja (pružatelja LLM-a), skupa
uputa kojih se AI agent treba pridržavati i dodijeljenog `name`.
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

Za samostalnu krajnju točku Azure OpenAI pogledajte [primjer za Azure OpenAI u 2. lekciji](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework obuhvaća i dva OpenAI klijenta. Razlikuju se po tome koji
API pozivaju:

• **`OpenAIChatClient`**: Upotrebljava Responses API, noviji API koji ovaj kolegij koristi za agente i alate.

• **`OpenAIChatCompletionClient`**: Upotrebljava Chat Completions API, stariji API za „slanje poruka i primanje odgovora” koji još uvijek upotrebljavaju mnoge postojeće aplikacije.

U ovom se kolegiju oba klijenta povezuju s implementacijom modela u Microsoft Foundryju. Prosljeđujete im
`azure_endpoint` i `credential`, koristeći vrijednosti `AZURE_OPENAI_ENDPOINT` i
`AZURE_OPENAI_DEPLOYMENT` iz [vodiča za postavljanje kolegija](../00-course-setup/README.md):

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

Ako niste sigurni koji odabrati, odaberite `OpenAIChatClient`. Vrijednost `model` jest
naziv vaše implementacije u Foundryju pa se primjenjuje
[raspored povlačenja modela iz Foundryja](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule),
a ne raspored OpenAI-ja.

Za krajnju točku kompatibilnu s OpenAI Chat Completions navedite osnovni URL i model.
Ovaj primjer za [MiniMax](https://platform.minimaxi.com/) zahtijeva i `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Za udaljene agente koji upotrebljavaju protokol A2A pogledajte [primjer za A2A u 11. lekciji](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Pokretanje agenata**

Upotrijebite `agent.run()` za cjelovit odgovor. Za primanje ažuriranja čim stignu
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

Svako pokretanje agenta može imati i mogućnosti prilagodbe parametara kao što su `max_tokens` koje agent upotrebljava, `tools` koje agent može pozivati pa čak i sam `model` koji agent upotrebljava.

To je korisno u slučajevima kada su za dovršetak korisnikova zadatka potrebni određeni modeli ili alati.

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

Upotrijebite `agent.create_session()` i proslijedite istu sesiju svakom pokretanju kako biste zadržali
stanje razgovora između poteza. Pokretanje bez sesije ne dijeli kontekst
s kasnijim pokretanjem.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Sesiju zatim možete serijalizirati da biste je spremili za kasniju upotrebu:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Međuprogramska oprema agenata**

Agenti komuniciraju s alatima i LLM-ovima kako bi dovršili korisnikove zadatke. U određenim scenarijima želimo izvršavati radnje između tih interakcija ili ih pratiti. Međuprogramska oprema agenata to omogućuje na sljedeće načine:

*Međuprogramska oprema funkcija*

Ta nam međuprogramska oprema omogućuje izvršavanje radnje između agenta i funkcije/alata koji će pozvati. Primjer njezine upotrebe jest bilježenje poziva funkcije.

U kodu u nastavku `next` određuje hoće li se pozvati sljedeći međuprogram ili sama funkcija.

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

*Međuprogramska oprema za chat*

Ta nam međuprogramska oprema omogućuje izvršavanje ili bilježenje radnje između agenta i zahtjeva upućenih LLM-u.

Sadrži važne informacije kao što je `messages` koje se šalju AI usluzi.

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

**Memorija agenata**

U [lekciji o memoriji agenata](../13-agent-memory/README.md) vidjeli ste zašto je memorija važna:
omogućuje agentu da zapamti što ste mu rekli pa ne morate ponavljati iste stvari.
Microsoft Agent Framework pruža tri osnovna gradivna elementa za memoriju, a svaki se
nadovezuje na prethodni. Ne morate odmah upotrijebiti sva tri. Započnite sa sesijama i
dodajte ostale kada ih vaš agent bude trebao.

*Kratkoročna memorija sa sesijama*

**Sesija** sadrži povijest jednog razgovora. Zamislite je kao bilježnicu u koju agent
zapisuje dok razgovarate. Sesije ste upoznali u gornjem odjeljku Sesije agenata:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Ne morate dodatno ništa postavljati. Agent Framework čuva poruke u sesiji
umjesto vas pomoću ugrađenog **pružatelja povijesti** (komponente koja učitava i sprema poruke)
naziva `InMemoryHistoryProvider`. Ta bilježnica traje samo dok se vaš program izvodi.

*Spremanje razgovora za kasniju upotrebu*

Da biste nastavili razgovor nakon ponovnog pokretanja aplikacije, spremite sesiju i ponovno je učitajte.
`to_dict()` pretvara sesiju, uključujući njezinu povijest, u obične podatke koje možete spremiti kao JSON:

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

Agent može odgovoriti „Lisabon” jer obnovljena sesija još uvijek sadrži ranije
poruke. Prava bi aplikacija obično čuvala po jednu spremljenu sesiju za svakog korisnika u bazi podataka,
a ne u lokalnoj datoteci.

*Dugoročna memorija s pružateljima konteksta*

Ponekad bi se agent trebao sjećati činjenice i kroz *različite* razgovore, primjerice
omiljenog sjedala putnika. Za to služi **pružatelj konteksta**. Riječ je o maloj klasi s
dvije funkcije koje Agent Framework poziva pri svakom pokretanju:

• **`before_run`**: Pokreće se prije poziva modela. Upotrijebite je za dodavanje informacija kojih bi se agent trebao sjećati, primjerice „Ovaj putnik preferira sjedalo do prozora”.

• **`after_run`**: Pokreće se nakon odgovora modela. Upotrijebite je za prepoznavanje novih činjenica koje vrijedi zapamtiti.

Evo jednostavnog pružatelja koji pamti jednu vrstu preferencije:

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

Da biste ga upotrijebili, proslijedite pružatelja u `as_agent()` zajedno s istim `client` koji ste stvorili na
početku ove lekcije:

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

Drugo pokretanje započinje novu sesiju pa ne može vidjeti prvi razgovor. Agent
ipak predlaže sjedalo do prozora jer je `before_run` dodao spremljenu preferenciju
u svoje upute. Sesije i dalje funkcioniraju kao prije: Agent Framework automatski dodaje svoj
ugrađeni pružatelj povijesti osim ako ne navedete vlastiti.

Ovaj primjer čuva preferencije svih korisnika u memoriji, što je u redu za učenje.
U pravoj biste ih aplikaciji spremali za svakog korisnika u bazu podataka. Gotove memorijske usluge mogu se
priključiti na isti način. Primjerice, neobavezni paket `agent-framework-mem0` (u pretpreglednoj
verziji u trenutku pisanja) pruža `Mem0ContextProvider`, koji pohranjuje memorije u
[Mem0](../13-agent-memory/README.md#mem0).

**Mogućnost promatranja agenata**

Mogućnost promatranja važna je za izgradnju pouzdanih sustava agenata koji se lako održavaju. MAF se integrira s OpenTelemetryjem kako bi omogućio praćenje i mjerenja za bolju mogućnost promatranja.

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

MAF nudi tijekove rada koji se sastoje od unaprijed definiranih koraka za dovršetak zadatka, a u tim se koracima AI agenti upotrebljavaju kao komponente.

Tijekovi rada sastoje se od različitih komponenti koje omogućuju bolju kontrolu tijeka izvođenja. Tijekovi rada omogućuju i **orkestraciju više agenata** te **postavljanje kontrolnih točaka** za spremanje stanja tijeka rada.

Temeljne komponente tijeka rada su:

**Izvršitelji**

Izvršitelji primaju ulazne poruke, obavljaju dodijeljene zadatke, a zatim stvaraju izlaznu poruku. Time se tijek rada pomiče prema dovršetku većeg zadatka. Izvršitelji mogu biti AI agenti ili prilagođena logika.

**Veze**

Veze služe za definiranje tijeka poruka u tijeku rada. Mogu biti:

*Izravne veze* - Jednostavne veze jedan-na-jedan između izvršitelja:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Uvjetne veze* - Aktiviraju se nakon ispunjenja određenog uvjeta. Primjerice, kada hotelske sobe nisu dostupne, izvršitelj može predložiti druge mogućnosti.

*Veze switch-case* - Usmjeravaju poruke različitim izvršiteljima na temelju definiranih uvjeta. Primjerice, ako putnik ima prioritetni pristup, njegovi će se zadaci obrađivati u drugom tijeku rada.

*Veze za grananje* - Šalju jednu poruku na više odredišta.

*Veze za objedinjavanje* - Prikupljaju više poruka od različitih izvršitelja i šalju ih jednom odredištu.

**Događaji**

Provjerite `event.type` na svakom `WorkflowEvent` da biste vidjeli što se dogodilo:

- `started` - Započinje izvođenje tijeka rada
- `output` - Tijek rada stvara izlaz u `event.data`
- `failed` - Tijek rada završava pogreškom
- `executor_invoked` - Izvršitelj započinje obradu
- `executor_completed` - Izvršitelj završava obradu
- `request_info` - Izvršitelj traži unos. Upotrijebite `event.request_id` za slanje odgovora.

## Napredni obrasci MAF-a

Gornji odjeljci obrađuju ključne koncepte Microsoft Agent Frameworka. Dok izrađujete složenije agente, razmotrite sljedeće napredne obrasce:

- **Sastavljanje međuprogramske opreme**: Povežite više rukovatelja međuprogramske opreme (bilježenje, provjera autentičnosti, ograničavanje brzine) pomoću međuprogramske opreme funkcija i chata radi precizne kontrole ponašanja agenta.
- **Postavljanje kontrolnih točaka u tijekovima rada**: Upotrijebite događaje tijeka rada i serijalizaciju za spremanje i nastavak dugotrajnih procesa agenata.
- **Dinamički odabir alata**: Kombinirajte RAG nad opisima alata s registracijom alata u MAF-u kako biste za svaki upit prikazali samo relevantne alate.
- **Predaja zadataka između više agenata**: Upotrijebite veze tijeka rada i uvjetno usmjeravanje za orkestraciju predaje zadataka između specijaliziranih agenata.

## Hostanje agenata LangChain / LangGraph na Microsoft Foundryju

Microsoft Agent Framework je **interoperabilan s drugim okvirima** — niste ograničeni na agente izrađene pomoću MAF-a. Ako već imate agenta izrađenog pomoću **LangChain** ili **LangGraph**, možete ga pokrenuti kao **agenta kojeg hostira Microsoft Foundry**, tako da Foundry umjesto vas upravlja okruženjem izvođenja, sesijama, skaliranjem, identitetom i krajnjim točkama protokola, dok logika vašeg agenta ostaje u LangGraphu.

To se postiže paketom `langchain_azure_ai.agents.hosting`, koji izlaže kompajlirani graf LangGraph putem istih protokola koje koriste agenti koje hostira Foundry.

**1. Instalirajte dodatak za hosting:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Dodatak `hosting` instalira biblioteke protokola Foundry: `azure-ai-agentserver-responses` (krajnju točku `/responses` kompatibilnu s OpenAI-jem) i `azure-ai-agentserver-invocations` (generičku krajnju točku `/invocations`).

**2. Odaberite protokol za hosting:**

| Protokol | Klasa hosta | Krajnja točka | Koristite kada |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Želite razgovor kompatibilan s OpenAI-jem, strujanje, povijest odgovora i nizanje razgovora — preporučena zadana opcija za razgovorne agente. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potreban vam je prilagođeni JSON oblik, krajnja točka nalik webhooku ili nekonverzacijska obrada. |

Budući da je **Responses API primarni API za razvoj agenata u Foundryju**, za većinu agenata započnite s `ResponsesHostServer`.

**3. Konfigurirajte varijable okruženja** (`az login` najprije kako bi se `DefaultAzureCredential` mogao autentificirati):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kada agent kasnije bude pokrenut kao agent kojeg hostira Foundry, platforma automatski umeće `FOUNDRY_PROJECT_ENDPOINT`.

**4. Izložite agenta LangGraph putem protokola Responses:**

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

- **Razgovori**: Klijenti nastavljaju razgovor prosljeđivanjem `previous_response_id` ili ID-a `conversation`. Ako je vaš graf kompajliran s kontrolnom točkom LangGraph, Foundry povezuje stanje razgovora s kontrolnom točkom (u produkciji koristite trajnu kontrolnu točku; `MemorySaver` je prikladan za lokalno testiranje).
- **Čovjek u petlji**: Ako vaš graf koristi LangGraph `interrupt()`, `ResponsesHostServer` izlaže neriješeni prekid kao stavku Responses `function_call` / `mcp_approval_request`, a klijenti nastavljaju s odgovarajućim `function_call_output` / `mcp_approval_response`.
- **Implementacija u Foundry**: Ovaj lokalni primjer `ResponsesHostServer` sam po sebi nije predložak za implementaciju u Foundry. Za stvarnu implementaciju slijedite aktualni [kratki vodič za agente koje hostira Foundry](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), odaberite put za LangChain/LangGraph i upotrijebite održavani [primjer agenta kojeg hostira Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Za implementaciju je potrebna uloga **Foundry Project Manager** i dodatni preduvjeti projekta; prije dodjele resursa pregledajte predložak.

Verzija ovog primjera koja se može pokrenuti lokalno nalazi se u datoteci [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Potpuni vodič za hosting LangGraph agenata, uključujući protokol Invocations, prilagođene sheme zahtjeva i otklanjanje poteškoća, potražite u članku [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Primjeri koda 

Primjere koda za Microsoft Agent Framework možete pronaći u ovom repozitoriju, u datotekama `xx-python-agent-framework` i `xx-dotnet-agent-framework`.

## Imate još pitanja o Microsoft Agent Frameworku?

Pridružite se poslužitelju [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima za konzultacije i dobili odgovore na pitanja o AI agentima.
## Prethodna lekcija

[Memorija za AI agente](../13-agent-memory/README.md)

## Sljedeća lekcija

[Izrada agenata za upravljanje računalom (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->