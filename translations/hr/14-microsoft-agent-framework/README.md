# Istraživanje Microsoft Agent Frameworka

![Agent Framework](../../../translated_images/hr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Uvod

U ovoj ćete lekciji naučiti:

- Razumijevanje Microsoft Agent Frameworka: ključne značajke i prednosti  
- Istraživanje ključnih koncepata Microsoft Agent Frameworka
- Napredni obrasci MAF-a: tijekovi rada, međuoprema i memorija

## Ciljevi učenja

Nakon završetka ove lekcije znat ćete kako:

- Izrađivati produkcijski spremne AI agente pomoću Microsoft Agent Frameworka
- Primijeniti osnovne značajke Microsoft Agent Frameworka na svoje slučajeve upotrebe agenata
- Koristiti napredne obrasce, uključujući tijekove rada, međuopremu i praćenje

## Primjeri koda 

Primjeri koda za [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) mogu se pronaći u ovom repozitoriju u datotekama `xx-python-agent-framework` i `xx-dotnet-agent-framework` .

## Razumijevanje Microsoft Agent Frameworka

![Uvod u Agent Framework](../../../translated_images/hr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) Microsoftov je objedinjeni okvir za izradu AI agenata. Nudi fleksibilnost za širok raspon slučajeva upotrebe agenata u produkcijskim i istraživačkim okruženjima, uključujući:

- **Sekvencijalna orkestracija agenata** u scenarijima u kojima su potrebni tijekovi rada korak po korak.
- **Istodobna orkestracija** u scenarijima u kojima agenti trebaju istodobno dovršavati zadatke.
- **Orkestracija grupnog razgovora** u scenarijima u kojima agenti mogu zajednički surađivati na jednom zadatku.
- **Orkestracija predaje zadataka** u scenarijima u kojima agenti predaju zadatak jedan drugome nakon dovršetka podzadataka.
- **Magnetska orkestracija** u scenarijima u kojima agentski upravitelj izrađuje i mijenja popis zadataka te koordinira podagente kako bi dovršili zadatak.

Za isporuku AI agenata u produkciju, MAF uključuje i značajke za:

- **Praćenje** putem OpenTelemetryja, koji omogućuje praćenje svake radnje AI agenta, uključujući pozivanje alata, korake orkestracije i tijekove zaključivanja, kao i praćenje performansi putem nadzornih ploča Microsoft Foundryja.
- **Sigurnost** izvornim udomljavanjem agenata na platformi Microsoft Foundry, koja uključuje sigurnosne kontrole kao što su pristup temeljen na ulogama, rukovanje privatnim podacima i ugrađena sigurnost sadržaja.
- **Otpornost** budući da se niti agenata i tijekovi rada mogu pauzirati, nastaviti i oporaviti od pogrešaka, što omogućuje dulje procese.
- **Kontrola** budući da su podržani tijekovi rada s uključenim čovjekom, u kojima su zadaci označeni kao oni za koje je potrebno ljudsko odobrenje.

Microsoft Agent Framework usmjeren je i na interoperabilnost tako što:

- **Ne ovisi o oblaku** - Agenti se mogu izvoditi u spremnicima, lokalno i u više različitih oblaka.
- **Ne ovisi o pružatelju usluge** - Agenti se mogu izrađivati pomoću željenog SDK-a, uključujući Azure OpenAI i OpenAI.
- **Integrira otvorene standarde** - Agenti mogu upotrebljavati protokole kao što je Agent-to-Agent(A2A) i Model Context Protocol (MCP) za otkrivanje i upotrebu drugih agenata i alata.
- **Dodaci i poveznici** - Moguće je uspostaviti veze s uslugama za podatke i memoriju kao što su Microsoft Fabric, SharePoint, Pinecone i Qdrant.

Pogledajmo kako se te značajke primjenjuju na neke od temeljnih koncepata Microsoft Agent Frameworka.

Pokrenite kod za Microsoft Agent Framework lokalno, implementirajte ga na Microsoft Foundry kao udomljenog agenta ili ga povežite s agentom za upite u Foundryju. Ako upotrebljavate agenta za upite, Foundry upravlja orkestracijom tog agenta; ako implementirate udomljenog agenta, vaš kod upravlja orkestracijom, a Foundry upravlja udomljavanjem. Pogledajte [Pregled vrsta agenata u Microsoftu u 2. lekciji](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) kako biste odvojili izbor okvira od izbora okruženja za izvođenje i udomljavanja.

## Ključni koncepti Microsoft Agent Frameworka

### Agenti

![Agent Framework](../../../translated_images/hr/agent-components.410a06daf87b4fef.webp)

**Izrada agenata**

Agenti se izrađuju definiranjem usluge zaključivanja (pružatelja LLM-a),
skupa uputa koje AI agent treba slijediti i dodijeljenog `name`.
Instalirajte ovisnosti za tečaj i konfigurirajte svoj projekt Microsoft Foundry
pomoću [vodiča za postavljanje tečaja](../00-course-setup/README.md) prije pokretanja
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

Agent Framework uključuje i dva OpenAI klijenta. Razlikuju se po tome koje
API-je pozivaju:

• **`OpenAIChatClient`**: Upotrebljava Responses API, noviji API koji ovaj tečaj koristi za agente i alate.

• **`OpenAIChatCompletionClient`**: Upotrebljava Chat Completions API, stariji API tipa „pošalji poruke, primi poruku” koji još uvijek upotrebljavaju mnoge postojeće aplikacije.

U ovom se tečaju oba klijenta povezuju s implementacijom modela u Microsoft Foundryju. Proslijedite
im `azure_endpoint` i `credential`, koristeći vrijednosti `AZURE_OPENAI_ENDPOINT` i
`AZURE_OPENAI_DEPLOYMENT` iz [vodiča za postavljanje tečaja](../00-course-setup/README.md):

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

Ako niste sigurni koji odabrati, odaberite `OpenAIChatClient`. Vrijednost `model` je
naziv vaše implementacije u Foundryju pa se na nju primjenjuje
[raspored povlačenja modela Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
umjesto OpenAI-jeva.

Za krajnju točku Chat Completions kompatibilnu s OpenAI-jem navedite njezin osnovni URL i model.
Ovaj [MiniMax](https://platform.minimaxi.com/) primjer zahtijeva i `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Za udaljene agente koji upotrebljavaju protokol A2A pogledajte [primjer za A2A u 11. lekciji](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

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

Svako pokretanje agenta može imati i mogućnosti prilagodbe parametara, kao što su `max_tokens` koji agent upotrebljava, `tools` koje alate taj agent može pozivati, pa čak i `model` koji se upotrebljava za agenta.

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

Upotrijebite `agent.create_session()` i proslijedite istu sesiju svakom pokretanju kako biste sačuvali
stanje razgovora između poteza. Pokretanje bez sesije ne dijeli kontekst
sa sljedećim pokretanjem.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Zatim sesiju možete serijalizirati i pohraniti za kasniju upotrebu:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Međuoprema agenata**

Agenti stupaju u interakciju s alatima i LLM-ovima kako bi dovršili korisničke zadatke. U nekim scenarijima želimo izvršavati radnje ili pratiti interakcije između njih. Međuoprema agenata to omogućuje na sljedeće načine:

*Međuoprema funkcija*

Ova međuoprema omogućuje izvršavanje radnje između agenta i funkcijskog/alata koji će pozvati. Primjerice, može se upotrijebiti za bilježenje poziva funkcije.

U kodu u nastavku `next` određuje hoće li se pozvati sljedeća međuoprema ili sama funkcija.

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

*Međuoprema razgovora*

Ova međuoprema omogućuje izvršavanje radnje ili bilježenje zahtjeva između agenta i LLM-a.

Sadrži važne informacije kao što su `messages` koje se šalju AI usluzi.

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

U [lekciji o memoriji agenata](../13-agent-memory/README.md)vidjeli ste zašto je memorija važna:
omogućuje agentu da zapamti što ste mu rekli pa se ne morate ponavljati.
Microsoft Agent Framework nudi tri osnovna gradivna bloka za memoriju, a svaki se
nadovezuje na prethodni. Ne morate ih upotrebljavati sve odjednom. Započnite sa sesijama, a
ostale dodajte kad ih vaš agent zatreba.

*Kratkoročna memorija sa sesijama*

Sesija **sadrži povijest jednog razgovora. Zamislite je kao bilježnicu koju agent** koristi dok razgovarate. Sesije su obrađene u prethodnom odjeljku o sesijama agenata:
Nije potrebno ništa dodatno postavljati. Agent Framework pohranjuje poruke u sesiju

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

umjesto vas, koristeći ugrađeni
davatelj povijesti **, komponentu koja učitava i sprema poruke** (nazvanu)
. Ova bilježnica traje samo dok se vaš program izvodi. `InMemoryHistoryProvider`Spremanje razgovora za kasniju upotrebu

*Da biste nastavili razgovor nakon ponovnog pokretanja aplikacije, spremite sesiju i ponovno je učitajte.*

pretvara sesiju, uključujući njezinu povijest, u obične podatke koje možete pohraniti kao JSON:
`to_dict()` Agent može odgovoriti „Lisabon” jer obnovljena sesija i dalje sadrži prethodne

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

poruke. Prava bi aplikacija obično čuvala zasebnu spremljenu sesiju za svakog korisnika u bazi podataka, a ne
u lokalnoj datoteci.
Dugoročna memorija s pružateljima konteksta

*Ponekad bi agent trebao zapamtiti činjenicu kroz*

različite *razgovore, primjerice* omiljeno sjedalo putnika. To obrađuje
pružatelj konteksta **. Riječ je o maloj klasi s** dvije povratne funkcije koje Agent Framework poziva pri svakom pokretanju:
Pokreće se prije poziva modela. Upotrijebite je za dodavanje onoga čega bi se agent trebao sjećati, primjerice: „Ovaj putnik preferira sjedalo do prozora”.

• **`before_run`**: Pokreće se nakon odgovora modela. Upotrijebite je za pronalaženje novih činjenica koje vrijedi zapamtiti.

• **`after_run`**: Evo jednostavnog pružatelja koji pamti jednu vrstu preferencija:

Da biste ga upotrijebili, proslijedite pružatelja u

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

s istim `as_agent()` koji ste izradili na `client` početku ove lekcije:
Drugo pokretanje započinje novu sesiju pa ne može vidjeti prvi razgovor. Agent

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

ipak predlaže sjedalo do prozora jer je
dodao spremljenu preferenciju `before_run` svojim uputama. Sesije i dalje rade kao prije: Agent Framework automatski dodaje svoj
ugrađeni pružatelj povijesti, osim ako ne navedete vlastiti.
Ovaj primjer pohranjuje preferencije svih korisnika u memoriji, što je u redu za učenje.

U stvarnoj biste ih aplikaciji spremali za svakog korisnika zasebno u bazu podataka. Gotove usluge memorije priključuju se
na isti način. Primjerice, neobavezni paket
paket `agent-framework-mem0` pretverzija (u trenutku pisanja
pruža) , koji pohranjuje memorije u `Mem0ContextProvider`Mem0
[.](../13-agent-memory/README.md#mem0).

**Praćenje agenata**

Praćenje je važno za izgradnju pouzdanih i održivih agentskih sustava. MAF se integrira s OpenTelemetryjem kako bi omogućio praćenja i mjerenja za bolje praćenje.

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

MAF nudi tijekove rada s unaprijed definiranim koracima za dovršetak zadatka, a AI agenti uključeni su kao komponente tih koraka.

Tijekovi rada sastoje se od različitih komponenti koje omogućuju bolju kontrolu tijeka izvođenja. Omogućuju i **orkestraciju više agenata** i **stvaranje kontrolnih točaka** za spremanje stanja tijekova rada.

Osnovne komponente tijeka rada su:

**Izvršitelji**

Izvršitelji primaju ulazne poruke, obavljaju dodijeljene zadatke, a zatim stvaraju izlaznu poruku. Time se tijek rada pomiče prema dovršetku većeg zadatka. Izvršitelji mogu biti AI agenti ili prilagođena logika.

**Veze**

Veze definiraju tijek poruka u tijeku rada. Mogu biti:

*Izravne veze* - Jednostavne veze jedan-na-jedan između izvršitelja:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Uvjetne veze* - Aktiviraju se nakon ispunjenja određenog uvjeta. Primjerice, ako hotelske sobe nisu dostupne, izvršitelj može predložiti druge mogućnosti.

*Veze tipa switch-case* - Usmjeravaju poruke različitim izvršiteljima na temelju zadanih uvjeta. Primjerice, ako putnik ima prioritetni pristup, njegovi će se zadaci obrađivati u drugom tijeku rada.

*Veze razgranavanja* - Šalju jednu poruku na više odredišta.

*Veze spajanja* - Prikupljaju više poruka od različitih izvršitelja i šalju ih jednom odredištu.

**Događaji**

Za bolje praćenje tijekova rada MAF nudi ugrađene događaje tijekom izvođenja, uključujući:

- `WorkflowStartedEvent`  - Započinje izvršavanje tijeka rada
- `WorkflowOutputEvent` - Tijek rada daje izlazni rezultat
- `WorkflowErrorEvent` - U tijeku rada dolazi do pogreške
- `ExecutorInvokeEvent`  - Izvršitelj započinje obradu
- `ExecutorCompleteEvent`  - Izvršitelj završava obradu
- `RequestInfoEvent` - Izdaje se zahtjev

## Napredni obrasci MAF-a

Prethodni odjeljci obrađuju ključne koncepte Microsoft Agent Frameworka. Dok izrađujete složenije agente, razmotrite sljedeće napredne obrasce:

- **Sastavljanje međuopreme**: Povežite više rukovatelja međuopreme u lanac (za bilježenje, provjeru autentičnosti i ograničavanje brzine) pomoću međuopreme funkcija i razgovora za preciznu kontrolu ponašanja agenta.
- **Stvaranje kontrolnih točaka tijeka rada**: Upotrijebite događaje tijeka rada i serijalizaciju za spremanje i nastavljanje dugotrajnih agentskih procesa.
- **Dinamičan odabir alata**: Kombinirajte RAG nad opisima alata s registracijom alata u MAF-u kako biste za svaki upit ponudili samo relevantne alate.
- **Predaja zadataka između agenata**: Upotrijebite veze tijeka rada i uvjetno usmjeravanje za orkestraciju predaje zadataka između specijaliziranih agenata.

## Udomljavanje agenata LangChain / i LangGraph na Microsoft Foundryju

Microsoft Agent Framework je **interoperabilan s drugim okvirima** — niste ograničeni na agente izrađene pomoću MAF-a. Ako već imate agenta izrađenog pomoću **LangChaina** ili **LangGrapha**, možete ga pokrenuti kao **agenta hostanog na platformi Microsoft Foundry** tako da Foundry upravlja okruženjem za izvođenje, sesijama, skaliranjem, identitetom i krajnjim točkama protokola, dok vaša logika agenta ostaje u LangGraphu.

To se postiže paketom `langchain_azure_ai.agents.hosting` , koji izloženi kompilirani graf LangGraph čini dostupnim putem istih protokola koje koriste agenti hostani na platformi Foundry.

**1. Instalirajte dodatak za hosting:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Dodatak `hosting` instalira biblioteke protokola Foundry: `azure-ai-agentserver-responses` (krajnju točku kompatibilnu s OpenAI-jem `/responses` i) te `azure-ai-agentserver-invocations` (generičku `/invocations` krajnju točku).

**2. Odaberite protokol za hosting:**

| Protokol | Klasa hosta | Krajnja točka | Upotrijebite kada |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Želite chat kompatibilan s OpenAI-jem, strujanje, povijest odgovora i povezivanje razgovora — preporučeni zadani odabir za razgovorne agente. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Trebate prilagođeni JSON oblik, krajnju točku u stilu webhooka ili obradu koja nije razgovorna. |

Budući da je **Responses API primarni API za razvoj agenata na platformi Foundry**, započnite s `ResponsesHostServer` za većinu agenata.

**3. Konfigurirajte varijable okruženja** (`az login` najprije kako bi se `DefaultAzureCredential` mogao autentificirati):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kada se agent poslije pokrene kao hostani agent na platformi Foundry, platforma automatski umeće `FOUNDRY_PROJECT_ENDPOINT` automatski.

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

- **Razgovori**: Klijenti nastavljaju razgovor prosljeđivanjem `previous_response_id` ili `conversation` ID-ja. Ako je vaš graf kompiliran s kontrolnom točkom LangGraph, Foundry povezuje stanje razgovora s kontrolnom točkom (u produkciji upotrijebite trajnu kontrolnu točku; `MemorySaver` dovoljna je za lokalno testiranje).
- **Čovjek u petlji**: Ako vaš graf upotrebljava LangGraph `interrupt()`, `ResponsesHostServer` izlaže čekajući prekid kao stavku Responses `function_call` / `mcp_approval_request` i klijenti nastavljaju s podudarnim `function_call_output` / `mcp_approval_response`.
- **Implementacija na platformi Foundry**: Ovaj lokalni `ResponsesHostServer` primjer sam po sebi nije predložak za implementaciju na platformi Foundry. Za stvarnu implementaciju slijedite aktualni [brzi početak za hostane agente](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), odaberite put za LangChain/LangGraph i upotrijebite održavani [primjer hostanog agenta Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Za implementaciju su potrebni **Foundry Project Manager** uloga i dodatni preduvjeti projekta; pregledajte predložak prije dodjele resursa.

Pokrenuta lokalna verzija ovog primjera nalazi se u [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Potpuni vodič za hosting LangGrapha, uključujući protokol Invocations, prilagođene sheme zahtjeva i otklanjanje poteškoća, potražite u odjeljku [Hostanje agenata LangGraph kao hostanih agenata Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Primjeri koda 

Primjere koda za Microsoft Agent Framework možete pronaći u ovom spremištu, u datotekama `xx-python-agent-framework` i `xx-dotnet-agent-framework` .

## Imate li još pitanja o Microsoft Agent Frameworku?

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