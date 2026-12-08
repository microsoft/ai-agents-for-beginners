# „Microsoft Agent Framework“ apžvalga

![Agent Framework](../../../translated_images/lt/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Įvadas

Šioje pamokoje aptarsime:

- „Microsoft Agent Framework“ supratimas: pagrindinės funkcijos ir vertė  
- Pagrindinių „Microsoft Agent Framework“ sąvokų apžvalga
- Pažangūs MAF šablonai: darbo eigos, tarpinė programinė įranga ir atmintis

## Mokymosi tikslai

Baigę šią pamoką, žinosite, kaip:

- Kurti gamybai paruoštus DI agentus naudojant „Microsoft Agent Framework“
- Taikyti pagrindines „Microsoft Agent Framework“ funkcijas savo agentinio DI naudojimo atvejams
- Naudoti pažangius šablonus, įskaitant darbo eigas, tarpinę programinę įrangą ir stebimumą

## Kodo pavyzdžiai 

Kodo pavyzdžius, skirtus [„Microsoft Agent Framework“ (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python), rasite šios saugyklos failuose `xx-python-agent-framework` ir `xx-dotnet-agent-framework`.

## „Microsoft Agent Framework“ supratimas

![Framework Intro](../../../translated_images/lt/framework-intro.077af16617cf130c.webp)

[„Microsoft Agent Framework“ (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) yra vieninga „Microsoft“ sistema DI agentams kurti. Ji suteikia lankstumo sprendžiant įvairius agentinio DI naudojimo atvejus, pasitaikančius tiek gamybinėje, tiek mokslinių tyrimų aplinkoje, įskaitant:

- **Nuosekli agentų orkestracija** scenarijuose, kuriems reikalingos nuoseklios darbo eigos.
- **Lygiagreti orkestracija** scenarijuose, kai agentai turi atlikti užduotis vienu metu.
- **Grupinio pokalbio orkestracija** scenarijuose, kai agentai gali bendradarbiauti atlikdami vieną užduotį.
- **Perdavimo orkestracija** scenarijuose, kai agentai perduoda užduotį vieni kitiems, kai atliekamos dalinės užduotys.
- **Magnetinė orkestracija** scenarijuose, kai valdymo agentas kuria ir keičia užduočių sąrašą bei koordinuoja poagentus, kad šie atliktų užduotį.

Siekiant užtikrinti DI agentų veikimą gamybinėje aplinkoje, MAF taip pat teikia šias funkcijas:

- **Stebimumas** naudojant „OpenTelemetry“: galima stebėti kiekvieną DI agento veiksmą, įskaitant įrankių iškvietimą, orkestracijos veiksmus, samprotavimo eigą ir našumą „Microsoft Foundry“ valdymo skydeliuose.
- **Sauga**: agentai tiesiogiai talpinami „Microsoft Foundry“, kuriame įdiegtos saugos kontrolės priemonės, tokios kaip prieiga pagal vaidmenis, privačių duomenų tvarkymas ir integruota turinio sauga.
- **Patikimumas**: agentų gijos ir darbo eigos gali būti pristabdytos, tęsiamos ir atkurtos po klaidų, todėl galima vykdyti ilgiau trunkančius procesus.
- **Kontrolė**: palaikomos darbo eigos su žmogaus įsitraukimu, kuriose užduotys pažymimos kaip reikalaujančios žmogaus patvirtinimo.

„Microsoft Agent Framework“ taip pat kuriama siekiant užtikrinti sąveikumą:

- **Nepriklausomumas nuo debesijos** – agentai gali veikti konteineriuose, vietinėje infrastruktūroje ir skirtingose debesijose.
- **Nepriklausomumas nuo teikėjo** – agentus galima kurti naudojant pageidaujamą SDK, įskaitant „Azure OpenAI“ ir „OpenAI“
- **Atvirųjų standartų integravimas** – agentai gali naudoti tokius protokolus kaip „Agent-to-Agent“ (A2A) ir „Model Context Protocol“ (MCP), kad aptiktų ir naudotų kitus agentus bei įrankius.
- **Papildiniai ir jungtys** – galima prisijungti prie duomenų ir atminties paslaugų, tokių kaip „Microsoft Fabric“, „SharePoint“, „Pinecone“ ir „Qdrant“.

Pažiūrėkime, kaip šios funkcijos taikomos kai kurioms pagrindinėms „Microsoft Agent Framework“ sąvokoms.

„Microsoft Agent Framework“ kodą galite paleisti vietoje, įdiegti „Microsoft Foundry“ kaip talpinamą agentą arba prijungti prie „Foundry“ raginimo agento. Naudojant raginimo agentą, „Foundry“ vykdo to agento orkestraciją; įdiegus talpinamą agentą, orkestraciją valdo jūsų kodas, o „Foundry“ rūpinasi talpinimu. Peržiūrėkite [„Microsoft“ agentų tipų apžvalgą 02 pamokoje](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), kad atskirtumėte sistemos pasirinkimą nuo vykdymo aplinkos ir talpinimo pasirinkimų.

## Pagrindinės „Microsoft Agent Framework“ sąvokos

### Agentai

![Agent Framework](../../../translated_images/lt/agent-components.410a06daf87b4fef.webp)

**Agentų kūrimas**

Agentas kuriamas apibrėžiant išvadų generavimo paslaugą (LLM teikėją),
DI agento vykdytinų instrukcijų rinkinį ir priskirtą `name`.
Prieš vykdydami šiuos pavyzdžius, įdiekite kurso priklausomybes ir sukonfigūruokite „Microsoft Foundry“ projektą
pagal [kurso parengimo vadovą](../00-course-setup/README.md).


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

Jei naudojate atskirą „Azure OpenAI“ galinį punktą, žr. [2 pamokos „Azure OpenAI“ pavyzdį](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Jei taip pat naudojate „OpenAI“, savo aplinkoje nustatykite `OPENAI_API_KEY`. `OpenAIChatClient`
naudoja „Responses“ API, o `OpenAIChatCompletionClient` – „Chat Completions“ API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Jei naudojate su „OpenAI“ suderinamą „Chat Completions“ galinį punktą, nurodykite jo bazinį URL ir modelį.
Šiam [„MiniMax“](https://platform.minimaxi.com/) pavyzdžiui taip pat reikia `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Apie nuotolinius agentus, naudojančius A2A protokolą, žr. [11 pamokos A2A pavyzdį](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agentų vykdymas**

Norėdami gauti visą atsakymą, naudokite `agent.run()`. Jei norite gauti naujinius jiems pasirodant,
pereikite per `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Kiekvieno agento vykdymo parinktys taip pat gali būti naudojamos tokiems parametrams tinkinti kaip agento naudojamas `max_tokens`, agento iškviečiamas `tools` ir net pats agentui naudojamas `model`.

Tai naudinga tais atvejais, kai naudotojo užduočiai atlikti reikia konkrečių modelių arba įrankių.

**Įrankiai**

Įrankius galima apibrėžti kuriant agentą:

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

taip pat ir vykdant agentą:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentų seansai**

Naudokite `agent.create_session()` ir perduokite tą patį seansą kiekvienam vykdymui, kad
pokalbio būsena būtų išsaugoma per skirtingus ėjimus. Vykdymas be seanso nesidalija kontekstu
su vėlesniu vykdymu.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Tada galite serializuoti seansą ir išsaugoti jį vėlesniam naudojimui:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agentų tarpinė programinė įranga**

Agentai sąveikauja su įrankiais ir LLM, kad atliktų naudotojų užduotis. Tam tikrais atvejais norime vykdyti veiksmus tarp šių sąveikų arba jas stebėti. Agentų tarpinė programinė įranga tai leidžia:

*Funkcijų tarpinė programinė įranga*

Ši tarpinė programinė įranga leidžia atlikti veiksmą tarp agento ir funkcijos / įrankio, kurį jis iškvies. Pavyzdžiui, ją galima naudoti, kai norite registruoti funkcijos iškvietimą.

Toliau pateiktame kode `next` nurodo, ar reikia iškviesti kitą tarpinės programinės įrangos komponentą, ar pačią funkciją.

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

*Pokalbių tarpinė programinė įranga*

Ši tarpinė programinė įranga leidžia atlikti veiksmą arba jį registruoti tarp agento ir užklausų LLM.

Joje pateikiama svarbi informacija, pavyzdžiui, DI paslaugai siunčiamas `messages`.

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

**Agentų atmintis**

Kaip aptarta `Agentic Memory` pamokoje, atmintis yra svarbus elementas, leidžiantis agentui veikti skirtinguose kontekstuose. MAF siūlo kelis skirtingus atminties tipus:

*Atminties saugykla*

Tai atmintis, saugoma seansuose programos vykdymo metu.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Nuolatiniai pranešimai*

Ši atmintis naudojama pokalbių istorijai išsaugoti skirtinguose seansuose. Ji apibrėžiama naudojant `chat_message_store_factory`:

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

*Dinaminė atmintis*

Ši atmintis įtraukiama į kontekstą prieš paleidžiant agentus. Atmintį galima saugoti išorinėse paslaugose, pavyzdžiui, „mem0“:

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

**Agentų stebimumas**

Stebimumas svarbus kuriant patikimas ir lengvai prižiūrimas agentines sistemas. MAF integruojama su „OpenTelemetry“, kad būtų galima rinkti sekimo duomenis ir metrikas bei geriau stebėti sistemą.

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

### Darbo eigos

MAF siūlo iš anksto apibrėžtus veiksmus užduočiai atlikti apimančias darbo eigas, kuriose DI agentai naudojami kaip tų veiksmų komponentai.

Darbo eigos sudaromos iš skirtingų komponentų, leidžiančių geriau valdyti srauto eigą. Darbo eigos taip pat leidžia **orkestruoti kelis agentus** ir naudoti **kontrolinius taškus** darbo eigos būsenoms išsaugoti.

Pagrindiniai darbo eigos komponentai:

**Vykdytojai**

Vykdytojai gauna įvesties pranešimus, atlieka jiems priskirtas užduotis ir pateikia išvesties pranešimą. Taip darbo eiga tęsiama ir artėjama prie visos užduoties atlikimo. Vykdytojai gali būti DI agentai arba pasirinktinė logika.

**Briaunos**

Briaunomis apibrėžiamas pranešimų srautas darbo eigoje. Jos gali būti:

*Tiesioginės briaunos* – paprasti vienas su vienu ryšiai tarp vykdytojų:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Sąlyginės briaunos* – aktyvuojamos, kai įvykdoma tam tikra sąlyga. Pavyzdžiui, jei viešbučio kambarių nėra, vykdytojas gali pasiūlyti kitų variantų.

*Switch-case briaunos* – nukreipia pranešimus skirtingiems vykdytojams pagal apibrėžtas sąlygas. Pavyzdžiui, jei kelionės klientas turi prioritetinę prieigą, jo užduotys bus vykdomos naudojant kitą darbo eigą.

*Išsišakojančios briaunos* – siunčia vieną pranešimą keliems gavėjams.

*Susijungiančios briaunos* – surenka kelis pranešimus iš skirtingų vykdytojų ir siunčia juos vienam gavėjui.

**Įvykiai**

Siekiant geriau stebėti darbo eigas, MAF turi integruotų vykdymo įvykių, įskaitant:

- `WorkflowStartedEvent`  – darbo eiga pradedama vykdyti
- `WorkflowOutputEvent` – darbo eiga pateikia išvestį
- `WorkflowErrorEvent` – darbo eiga susiduria su klaida
- `ExecutorInvokeEvent`  – vykdytojas pradeda apdorojimą
- `ExecutorCompleteEvent`  –  vykdytojas baigia apdorojimą
- `RequestInfoEvent` – pateikiama užklausa

## Pažangūs MAF šablonai

Ankstesniuose skyriuose aptartos pagrindinės „Microsoft Agent Framework“ sąvokos. Kurdami sudėtingesnius agentus, apsvarstykite šiuos pažangius šablonus:

- **Tarpinės programinės įrangos komponavimas**: susiekite kelias tarpinės programinės įrangos apdorojimo programas (registravimo, autentifikavimo, dažnio ribojimo) naudodami funkcijų ir pokalbių tarpinę programinę įrangą, kad galėtumėte tiksliai valdyti agento veikimą.
- **Darbo eigos kontroliniai taškai**: naudokite darbo eigos įvykius ir serializavimą, kad išsaugotumėte ir tęstumėte ilgai vykdomus agentų procesus.
- **Dinaminis įrankių parinkimas**: derinkite RAG paiešką pagal įrankių aprašus su MAF įrankių registravimu, kad kiekvienai užklausai pateiktumėte tik tinkamus įrankius.
- **Perdavimas tarp kelių agentų**: naudokite darbo eigos briaunas ir sąlyginį nukreipimą, kad koordinuotumėte užduočių perdavimą specializuotiems agentams.

## „LangChain“ / „LangGraph“ agentų talpinimas „Microsoft Foundry“

„Microsoft Agent Framework“ yra **sąveiki su kitomis sistemomis** – neprivalote naudoti agentų, sukurtų su MAF. Jei jau turite agentą, sukurtą naudojant **„LangChain“** arba **„LangGraph“**, galite jį paleisti kaip **„Microsoft Foundry“ talpinamą agentą**, kad „Foundry“ už jus valdytų vykdymo aplinką, seansus, mastelio keitimą, tapatybę ir protokolo galinius punktus, o agento logika liktų „LangGraph“.

Tai atliekama naudojant paketą `langchain_azure_ai.agents.hosting`, kuris pateikia sukompiliuotą „LangGraph“ grafą per tuos pačius protokolus, kuriuos naudoja „Foundry“ talpinami agentai.

**1. Įdiekite talpinimo papildomą komponentą:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Papildomas komponentas `hosting` įdiegia „Foundry“ protokolų bibliotekas: `azure-ai-agentserver-responses` („OpenAI“ suderinamą `/responses` galinį punktą) ir `azure-ai-agentserver-invocations` (bendrosios paskirties `/invocations` galinį punktą).

**2. Pasirinkite talpinimo protokolą:**

| Protokolas | Pagrindinė talpinimo klasė | Galinis punktas | Kada naudoti |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Kai reikia su „OpenAI“ suderinamų pokalbių, srautinių duomenų, atsakymų istorijos ir pokalbių gijų – rekomenduojamas numatytasis pasirinkimas pokalbių agentams. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Kai reikia tinkintos JSON struktūros, žiniatinklio kablio tipo galinio punkto arba ne pokalbio apdorojimo. |

Kadangi **„Responses“ API yra pagrindinė agentų kūrimo API „Foundry“ platformoje**, daugumai agentų pradėkite nuo `ResponsesHostServer`.

**3. Konfigūruokite aplinkos kintamuosius** (pirmiausia `az login`, kad `DefaultAzureCredential` galėtų autentifikuotis):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kai agentas vėliau veikia kaip „Foundry“ talpinamas agentas, platforma automatiškai įterpia `FOUNDRY_PROJECT_ENDPOINT`.

**4. Pateikite „LangGraph“ agentą per „Responses“ protokolą:**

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

Paleiskite jį vietoje naudodami `python main.py`, tada nusiųskite „Responses“ užklausą į `http://localhost:8088/responses`.

**Pagrindinės savybės:**

- **Pokalbiai**: klientai tęsia pokalbį perduodami `previous_response_id` arba `conversation` ID. Jei jūsų grafas sukompiliuotas naudojant „LangGraph“ kontrolinių taškų tvarkyklę, „Foundry“ susieja pokalbio būseną su kontroliniu tašku (gamybinėje aplinkoje naudokite patikimą kontrolinių taškų tvarkyklę; vietiniam testavimui tinka `MemorySaver`).
- **Žmogaus įsitraukimas**: jei jūsų grafe naudojama „LangGraph“ `interrupt()`, `ResponsesHostServer` pateikia laukiantį pertraukimą kaip „Responses“ `function_call` / `mcp_approval_request` elementą, o klientai tęsia naudodami atitinkamą `function_call_output` / `mcp_approval_response`.
- **Diegimas į „Foundry“**: šis vietinis `ResponsesHostServer` pavyzdys pats savaime nėra „Foundry“ diegimo šablonas. Norėdami iš tikrųjų įdiegti, vadovaukitės dabartiniu [talpinamo agento greitojo darbo pradžios vadovu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), pasirinkite „LangChain“ / „LangGraph“ kelią ir naudokite prižiūrimą [„Foundry“ talpinamo agento pavyzdį](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Diegimui reikalingas **„Foundry Project Manager“** vaidmuo ir papildomos projekto sąlygos; prieš parūpindami išteklius, peržiūrėkite šabloną.

Veikianti vietinė šio pavyzdžio versija pateikta faile [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Išsamią „LangGraph“ prieglobos instrukciją, įskaitant „Invocations“ protokolą, pasirinktines užklausų schemas ir trikčių šalinimą, rasite puslapyje [„LangGraph“ agentų priegloba kaip „Foundry“ priglobtų agentų](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kodo pavyzdžiai 

„Microsoft Agent Framework“ kodo pavyzdžių šiame saugykloje rasite failuose `xx-python-agent-framework` ir `xx-dotnet-agent-framework`.

## Turite daugiau klausimų apie „Microsoft Agent Framework“?

Prisijunkite prie [„Microsoft Foundry“ „Discord“](https://discord.com/invite/ATgtXmAS5D) ir susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijų valandomis bei gaukite atsakymus į klausimus apie DI agentus.
## Ankstesnė pamoka

[DI agentų atmintis](../13-agent-memory/README.md)

## Kita pamoka

[Kompiuterio valdymo agentų kūrimas (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->