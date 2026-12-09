# Raziskovanje ogrodja Microsoft Agent Framework

![Ogrodje Agent Framework](../../../translated_images/sl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Uvod

V tej lekciji bomo obravnavali:

- Razumevanje ogrodja Microsoft Agent Framework: ključne funkcije in vrednost  
- Raziskovanje ključnih konceptov ogrodja Microsoft Agent Framework
- Napredni vzorci MAF: poteki dela, vmesna programska oprema in pomnilnik

## Cilji učenja

Po zaključku te lekcije boste znali:

- Graditi produkcijsko pripravljene agente umetne inteligence z ogrodjem Microsoft Agent Framework
- Uporabljati ključne funkcije ogrodja Microsoft Agent Framework za svoje primere uporabe agentov
- Uporabljati napredne vzorce, vključno s poteki dela, vmesno programsko opremo in opazljivostjo

## Vzorci kode 

Vzorci kode za [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) so v tem repozitoriju, v datotekah `xx-python-agent-framework` in `xx-dotnet-agent-framework`.

## Razumevanje ogrodja Microsoft Agent Framework

![Uvod v ogrodje](../../../translated_images/sl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) je Microsoftovo enotno ogrodje za gradnjo agentov umetne inteligence. Ponuja prilagodljivost za obravnavo najrazličnejših primerov uporabe agentov v produkcijskih in raziskovalnih okoljih, vključno z:

- **Orkestracijo zaporednih agentov** v primerih, ko so potrebni postopni poteki dela.
- **Sočasno orkestracijo** v primerih, ko morajo agenti hkrati dokončati naloge.
- **Orkestracijo skupinskega klepeta** v primerih, ko lahko agenti skupaj sodelujejo pri eni nalogi.
- **Orkestracijo predaje** v primerih, ko si agenti predajajo nalogo, ko so podnaloge dokončane.
- **Magnetno orkestracijo** v primerih, ko upravljalni agent ustvari in spreminja seznam nalog ter usklajuje podagente pri njihovem dokončanju.

Za zagotavljanje agentov umetne inteligence v produkciji MAF vključuje tudi funkcije za:

- **Opazljivost** z uporabo OpenTelemetry, pri čemer nadzorne plošče Microsoft Foundry omogočajo spremljanje vsakega dejanja agenta umetne inteligence, vključno s priklici orodij, koraki orkestracije, poteki sklepanja in spremljanjem učinkovitosti.
- **Varnost** z izvajanjem agentov neposredno v Microsoft Foundry, ki vključuje varnostne kontrolnike, kot so dostop na podlagi vlog, obravnava zasebnih podatkov in vgrajena varnost vsebine.
- **Zanesljivost**: niti agentov in poteki dela se lahko zaustavijo, nadaljujejo in obnovijo po napakah, kar omogoča dolgotrajnejše izvajanje procesov.
- **Nadzor**: podprti so poteki dela s človekom v zanki, pri katerih so naloge označene kot take, ki zahtevajo človeško odobritev.

Microsoft Agent Framework se osredotoča tudi na interoperabilnost:

- **Neodvisnost od oblaka** – agenti se lahko izvajajo v vsebnikih, lokalno in v različnih oblakih.
- **Neodvisnost od ponudnika** – agente je mogoče ustvariti z vašim izbranim SDK-jem, vključno z Azure OpenAI in OpenAI.
- **Vključevanje odprtih standardov** – agenti lahko uporabljajo protokole, kot sta Agent-to-Agent(A2A) in Model Context Protocol (MCP), za odkrivanje in uporabo drugih agentov in orodij.
- **Vtičniki in povezovalniki** – vzpostaviti je mogoče povezave do podatkovnih storitev in storitev pomnilnika, kot so Microsoft Fabric, SharePoint, Pinecone in Qdrant.

Oglejmo si, kako se te funkcije uporabljajo pri nekaterih ključnih konceptih ogrodja Microsoft Agent Framework.

Kodo ogrodja Microsoft Agent Framework lahko izvajate lokalno, jo uvedete v Microsoft Foundry kot gostovanega agenta ali jo povežete z agentom Foundry prompt. Uporaba agenta prompt pomeni, da Foundry izvaja orkestracijo tega agenta; uvedba gostovanega agenta pa pomeni, da orkestracijo upravlja vaša koda, Foundry pa poskrbi za gostovanje. Oglejte si [pregled vrst agentov Microsoft v lekciji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), da boste lahko ločili izbiro ogrodja od izbire izvajalnega okolja in gostovanja.

## Ključni koncepti ogrodja Microsoft Agent Framework

### Agenti

![Ogrodje Agent Framework](../../../translated_images/sl/agent-components.410a06daf87b4fef.webp)

**Ustvarjanje agentov**

Agent se ustvari tako, da določite storitev sklepanja (ponudnika LLM),
nabor navodil, ki naj jim agent umetne inteligence sledi, in dodeljeni `name`.
Pred zagonom teh primerov namestite odvisnosti za tečaj in konfigurirajte projekt Microsoft Foundry
po [navodilih za nastavitev tečaja](../00-course-setup/README.md).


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

Za samostojno končno točko Azure OpenAI si oglejte [primer Azure OpenAI iz lekcije 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Če uporabljate tudi OpenAI, v okolju nastavite `OPENAI_API_KEY`. `OpenAIChatClient`
uporablja API Responses, `OpenAIChatCompletionClient` pa API Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Za končno točko Chat Completions, združljivo z OpenAI, določite njen osnovni URL in model.
Ta primer z [MiniMax](https://platform.minimaxi.com/) zahteva tudi `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Za oddaljene agente, ki uporabljajo protokol A2A, si oglejte [primer A2A iz lekcije 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Izvajanje agentov**

Za celoten odgovor uporabite `agent.run()`. Če želite prejemati posodobitve sproti,
iterirajte po `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Za vsak zagon agenta lahko določite tudi možnosti za prilagajanje parametrov, kot so `max_tokens`, ki jih uporablja agent, `tools`, ki jih agent lahko pokliče, in celo sam `model`, ki se uporablja za agenta.

To je uporabno v primerih, ko so za dokončanje uporabnikove naloge potrebni določeni modeli ali orodja.

**Orodja**

Orodja je mogoče določiti tako pri definiranju agenta:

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

kot tudi pri izvajanju agenta:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Seje agentov**

Uporabite `agent.create_session()` in isti seji posredujte vsakemu zagonu, da ohranite
stanje pogovora med posameznimi obrati. Zagon brez seje ne deli konteksta
z naslednjim zagonom.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Sejo lahko nato serializirate in shranite za poznejšo uporabo:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Vmesna programska oprema za agente**

Agenti za dokončanje uporabnikovih nalog sodelujejo z orodji in LLM-ji. V nekaterih primerih želimo med temi interakcijami izvajati dejanja ali jim slediti. Vmesna programska oprema za agente nam to omogoča z:

*Vmesno programsko opremo za funkcije*

Ta vmesna programska oprema omogoča izvajanje dejanja med agentom in funkcijo/orodjem, ki ga bo poklical. Primer uporabe je beleženje klica funkcije.

V spodnji kodi `next` določa, ali naj se pokliče naslednja vmesna programska oprema ali dejanska funkcija.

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

*Vmesna programska oprema za klepet*

Ta vmesna programska oprema omogoča izvajanje dejanja ali beleženje med agentom in zahtevami, poslanimi LLM-ju.

Vsebuje pomembne informacije, kot so `messages`, ki se pošiljajo storitvi umetne inteligence.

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

**Pomnilnik agentov**

Kot je bilo obravnavano v lekciji `Agentic Memory`, je pomnilnik pomemben za delovanje agenta v različnih kontekstih. MAF ponuja več različnih vrst pomnilnika:

*Shramba v pomnilniku*

To je pomnilnik, shranjen v sejah med izvajanjem aplikacije.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Trajna sporočila*

Ta pomnilnik se uporablja za shranjevanje zgodovine pogovorov med različnimi sejami. Določi se z uporabo `chat_message_store_factory` :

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

*Dinamični pomnilnik*

Ta pomnilnik se doda v kontekst pred zagonom agentov. Shraniti ga je mogoče v zunanjih storitvah, kot je mem0:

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

**Opazljivost agentov**

Opazljivost je pomembna za gradnjo zanesljivih sistemov agentov, ki jih je mogoče vzdrževati. MAF se povezuje z OpenTelemetry in zagotavlja sledenje ter merilne podatke za boljšo opazljivost.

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

### Poteki dela

MAF ponuja vnaprej določene poteke dela, sestavljene iz korakov za dokončanje naloge, v katere so agenti umetne inteligence vključeni kot komponente.

Poteki dela so sestavljeni iz različnih komponent, ki omogočajo boljši nadzor poteka izvajanja. Omogočajo tudi **orkestracijo več agentov** in **ustvarjanje kontrolnih točk** za shranjevanje stanj poteka dela.

Osnovne komponente poteka dela so:

**Izvajalniki**

Izvajalniki prejmejo vhodna sporočila, opravijo dodeljene naloge in nato ustvarijo izhodno sporočilo. Tako potek dela napreduje proti dokončanju večje naloge. Izvajalniki so lahko agenti umetne inteligence ali prilagojena logika.

**Povezave**

Povezave določajo tok sporočil v poteku dela. Lahko so:

*Neposredne povezave* – preproste povezave ena-na-ena med izvajalniki:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Pogojne povezave* – aktivirajo se, ko je izpolnjen določen pogoj. Če na primer hotelske sobe niso na voljo, lahko izvajalnik predlaga druge možnosti.

*Povezave switch-case* – sporočila usmerjajo različnim izvajalnikom na podlagi določenih pogojev. Če ima na primer potnik prednostni dostop, bodo njegove naloge obravnavane v drugem poteku dela.

*Povezave fan-out* – pošljejo eno sporočilo več ciljem.

*Povezave fan-in* – zberejo več sporočil različnih izvajalnikov in jih pošljejo enemu cilju.

**Dogodki**

Za boljšo opazljivost potekov dela MAF ponuja vgrajene dogodke za izvajanje, vključno z:

- `WorkflowStartedEvent`  - Izvajanje poteka dela se začne
- `WorkflowOutputEvent` - Potek dela ustvari izhod
- `WorkflowErrorEvent` - V poteku dela pride do napake
- `ExecutorInvokeEvent`  - Izvajalnik začne obdelavo
- `ExecutorCompleteEvent`  - Izvajalnik konča obdelavo
- `RequestInfoEvent` - Izdana je zahteva

## Napredni vzorci MAF

Zgornji razdelki obravnavajo ključne koncepte ogrodja Microsoft Agent Framework. Pri gradnji kompleksnejših agentov upoštevajte naslednje napredne vzorce:

- **Sestavljanje vmesne programske opreme**: Povežite več upravljavcev vmesne programske opreme (beleženje, preverjanje pristnosti, omejevanje hitrosti) z vmesno programsko opremo za funkcije in klepet, da natančno nadzorujete vedenje agentov.
- **Kontrolne točke potekov dela**: Uporabite dogodke poteka dela in serializacijo za shranjevanje in nadaljevanje dolgotrajnih procesov agentov.
- **Dinamično izbiranje orodij**: Združite RAG nad opisi orodij z registracijo orodij MAF, da za vsako poizvedbo ponudite le ustrezna orodja.
- **Predaja med več agenti**: Uporabite povezave poteka dela in pogojno usmerjanje za orkestracijo predaj med specializiranimi agenti.

## Gostovanje agentov LangChain / LangGraph v okolju Microsoft Foundry

Microsoft Agent Framework je **združljiv z različnimi ogrodji** — niste omejeni na agente, napisane z MAF. Če že imate agenta, izdelanega z **LangChain** ali **LangGraph**, ga lahko zaženete kot **gostovanega agenta Microsoft Foundry**, tako da Foundry namesto vas upravlja izvajalno okolje, seje, prilagajanje obsega, identiteto in končne točke protokolov, logika agenta pa ostane v LangGraphu.

To omogoča paket `langchain_azure_ai.agents.hosting`, ki preveden graf LangGraph izpostavi prek istih protokolov, kot jih uporabljajo gostovani agenti Foundry.

**1. Namestite dodatno komponento za gostovanje:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Dodatna komponenta `hosting` namesti knjižnice protokolov Foundry: `azure-ai-agentserver-responses` (končno točko `/responses`, združljivo z OpenAI) in `azure-ai-agentserver-invocations` (generično končno točko `/invocations`).

**2. Izberite protokol gostovanja:**

| Protokol | Razred gostitelja | Končna točka | Uporabite, kadar |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Želite klepet, združljiv z OpenAI, pretakanje, zgodovino odgovorov in niti pogovorov — priporočena privzeta izbira za pogovorne agente. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potrebujete obliko JSON po meri, končno točko v slogu spletnega kavlja ali ne-pogovorno obdelavo. |

Ker je **API Responses primarni API za razvoj agentov v okolju Foundry**, za večino agentov začnite z `ResponsesHostServer`.

**3. Konfigurirajte spremenljivke okolja** (`az login` najprej, da se bo `DefaultAzureCredential` lahko avtenticiral):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Ko se agent pozneje izvaja kot gostovani agent v Foundry, platforma samodejno vstavi `FOUNDRY_PROJECT_ENDPOINT`.

**4. Izpostavite agenta LangGraph prek protokola Responses:**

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

Zaženite ga lokalno z `python main.py`, nato pa pošljite zahtevo Responses na `http://localhost:8088/responses`.

**Ključna vedenja:**

- **Pogovori**: Odjemalci nadaljujejo pogovor tako, da posredujejo `previous_response_id` ali ID `conversation`. Če je vaš graf preveden z LangGraphovo točko preverjanja, Foundry poveže stanje pogovora s kontrolno točko (v produkciji uporabite trajno točko preverjanja; `MemorySaver` je primeren za lokalno testiranje).
- **Človek v zanki**: Če vaš graf uporablja LangGraph `interrupt()`, `ResponsesHostServer` prikaže čakajočo prekinitev kot element Responses `function_call` / `mcp_approval_request`, odjemalci pa nadaljujejo z ustreznim `function_call_output` / `mcp_approval_response`.
- **Uvedba v Foundry**: Ta lokalni primer `ResponsesHostServer` sam po sebi ni predloga za uvedbo v Foundry. Za dejansko uvedbo upoštevajte aktualna [kratka navodila za gostovane agente](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), izberite pot LangChain/LangGraph in uporabite vzdrževani [vzorčni projekt za gostovane agente Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Za uvedbo sta potrebna vloga **Foundry Project Manager** in izpolnjevanje dodatnih predpogojev za projekt; pred zagotavljanjem virov preglejte predlogo.

Izvedljivo lokalno različico tega primera najdete v datoteki [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Celoten vodič za gostovanje LangGraph, vključno s protokolom Invocations, shemami zahtev po meri in odpravljanjem težav, najdete v članku [Gostovanje agentov LangGraph kot gostujočih agentov Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Vzorci kode 

Vzorci kode za Microsoft Agent Framework so v tem repozitoriju v datotekah `xx-python-agent-framework` in `xx-dotnet-agent-framework`.

## Imate še vprašanja o Microsoft Agent Framework?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kjer boste spoznali druge udeležence, se udeležili uradnih ur in dobili odgovore na vprašanja o svojih agentih umetne inteligence.
## Prejšnja lekcija

[Pomnilnik za agente umetne inteligence](../13-agent-memory/README.md)

## Naslednja lekcija

[Izdelava agentov za uporabo računalnika (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->