# Kuchunguza Microsoft Agent Framework

![Agent Framework](../../../translated_images/sw/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Utangulizi

Somo hili litashughulikia:

- Kuelewa Microsoft Agent Framework: Vipengele Muhimu na Thamani  
- Kuchunguza Dhana Muhimu za Microsoft Agent Framework
- Miundo ya Juu ya MAF: Mitiririko ya Kazi, Middleware, na Kumbukumbu

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utajua jinsi ya:

- Kuunda Mawakala wa AI walio Tayari kwa Uzalishaji kwa kutumia Microsoft Agent Framework
- Kutumia vipengele muhimu vya Microsoft Agent Framework katika Matumizi yako ya Wakala wa AI
- Kutumia miundo ya hali ya juu inayojumuisha mitiririko ya kazi, middleware, na uangalizi

## Sampuli za Msimbo 

Sampuli za msimbo za [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) zinapatikana kwenye hazina hii chini ya faili za `xx-python-agent-framework` na `xx-dotnet-agent-framework`.

## Kuelewa Microsoft Agent Framework

![Framework Intro](../../../translated_images/sw/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ni mfumo jumuishi wa Microsoft wa kuunda mawakala wa AI. Unatoa unyumbufu wa kushughulikia aina mbalimbali za matumizi ya mawakala katika mazingira ya uzalishaji na utafiti, ikijumuisha:

- **Upangaji wa mawakala kwa mfuatano** katika hali zinazohitaji mitiririko ya kazi ya hatua kwa hatua.
- **Upangaji wa wakati mmoja** katika hali ambazo mawakala wanahitaji kukamilisha kazi kwa wakati mmoja.
- **Upangaji wa mazungumzo ya kikundi** katika hali ambazo mawakala wanaweza kushirikiana kutekeleza kazi moja.
- **Upangaji wa kukabidhiana** katika hali ambazo mawakala hukabidhiana kazi kadiri kazi ndogo zinavyokamilika.
- **Upangaji wa sumaku** katika hali ambapo wakala msimamizi huunda na kurekebisha orodha ya kazi na kuratibu mawakala wadogo ili kukamilisha kazi.

Ili kutoa Mawakala wa AI katika mazingira ya uzalishaji, MAF pia inajumuisha vipengele vya:

- **Uangalizi** kupitia matumizi ya OpenTelemetry ambapo kila kitendo cha Wakala wa AI, ikijumuisha uanzishaji wa zana, hatua za upangaji, mtiririko wa hoja na ufuatiliaji wa utendaji, huangaliwa kupitia dashibodi za Microsoft Foundry.
- **Usalama** kwa kupangisha mawakala moja kwa moja kwenye Microsoft Foundry, inayojumuisha vidhibiti vya usalama kama vile ufikiaji unaotegemea majukumu, ushughulikiaji wa data ya faragha na usalama wa maudhui uliojengewa ndani.
- **Ustahimilivu** kwa kuwa nyuzi na mitiririko ya kazi ya mawakala inaweza kusitishwa, kuendelea tena na kurejeshwa baada ya hitilafu, na hivyo kuwezesha michakato inayochukua muda mrefu.
- **Udhibiti** kwa kuwa mitiririko ya kazi inayomshirikisha binadamu inaungwa mkono, ambapo kazi huwekewa alama ya kuhitaji idhini ya binadamu.

Microsoft Agent Framework pia inalenga kufanya kazi kwa pamoja na mifumo mingine kwa:

- **Kutotegemea wingu maalum** - Mawakala wanaweza kuendeshwa kwenye kontena, kwenye mifumo ya ndani na katika mawingu mbalimbali.
- **Kutotegemea mtoa huduma maalum** - Mawakala wanaweza kuundwa kupitia SDK unayopendelea, ikijumuisha Azure OpenAI na OpenAI
- **Kuunganisha viwango huria** - Mawakala wanaweza kutumia itifaki kama vile Agent-to-Agent(A2A) na Model Context Protocol (MCP) kugundua na kutumia mawakala na zana nyingine.
- **Programu-jalizi na viunganishi** - Miunganisho inaweza kufanywa kwa huduma za data na kumbukumbu kama vile Microsoft Fabric, SharePoint, Pinecone na Qdrant.

Hebu tuangalie jinsi vipengele hivi vinavyotumika katika baadhi ya dhana muhimu za Microsoft Agent Framework.

Endesha msimbo wako wa Microsoft Agent Framework ndani ya kompyuta yako, upeleke kwenye Microsoft Foundry kama wakala mwenyeji, au uuunganishe na wakala wa maelekezo wa Foundry. Kutumia wakala wa maelekezo kunamaanisha Foundry huendesha upangaji wa wakala huyo; kupeleka wakala mwenyeji kunamaanisha msimbo wako unasimamia upangaji huku Foundry ikisimamia upangishaji. Kagua [aina za mawakala wa Microsoft kwa muhtasari katika Somo la 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ili kutofautisha chaguo la mfumo wako na chaguo za mazingira ya uendeshaji na upangishaji.

## Dhana Muhimu za Microsoft Agent Framework

### Mawakala

![Agent Framework](../../../translated_images/sw/agent-components.410a06daf87b4fef.webp)

**Kuunda Mawakala**

Uundaji wa mawakala hufanywa kwa kufafanua huduma ya uelekezaji (Mtoa Huduma wa LLM), seti
ya maagizo ambayo Wakala wa AI atafuata, na `name` iliyokabidhiwa.
Sakinisha vitegemezi vya kozi na usanidi mradi wako wa Microsoft Foundry
kwa kutumia [mwongozo wa usanidi wa kozi](../00-course-setup/README.md) kabla ya kuendesha
mifano hii.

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

Kwa kituo huru cha Azure OpenAI, tazama [sampuli ya Azure OpenAI ya Somo la 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework pia inajumuisha wateja wawili wa OpenAI. Tofauti yao ni API wanayoiita:


• **`OpenAIChatClient`**: Hutumia Responses API, API mpya zaidi ambayo kozi hii hutumia kwa mawakala na zana.

• **`OpenAIChatCompletionClient`**: Hutumia Chat Completions API, API ya zamani ya "tuma ujumbe, pata jibu" ambayo programu nyingi zilizopo bado hutumia.

Katika kozi hii, wateja wote wawili huunganishwa na utumiaji wa modeli katika Microsoft Foundry. Unawapitishia
`azure_endpoint` na `credential`, ukitumia thamani za `AZURE_OPENAI_ENDPOINT` na
`AZURE_OPENAI_DEPLOYMENT` kutoka kwenye [mwongozo wa usanidi wa kozi](../00-course-setup/README.md):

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

Ikiwa huna uhakika ni ipi ya kuchagua, chagua `OpenAIChatClient`. Thamani ya `model` ni
jina la utumiaji wako wa Foundry, kwa hiyo hufuata
[ratiba ya kustaafu kwa modeli za Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
badala ya ratiba ya OpenAI.

Kwa kituo cha Chat Completions kinachooana na OpenAI, bainisha URL yake ya msingi na modeli.
Mfano huu wa [MiniMax](https://platform.minimaxi.com/) pia unahitaji `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Kwa mawakala wa mbali wanaotumia itifaki ya A2A, tazama [sampuli ya A2A ya Somo la 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Kuendesha Mawakala**

Tumia `agent.run()` kupata jibu kamili. Ili kupokea masasisho yanapowasili,
pitia `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Kila uendeshaji wa wakala unaweza pia kuwa na chaguo za kubinafsisha vigezo kama vile `max_tokens` inayotumiwa na wakala, `tools` ambayo wakala huyo anaweza kuita, na hata `model` yenyewe inayotumiwa na wakala.

Hii ni muhimu katika hali ambapo modeli au zana mahususi zinahitajika ili kukamilisha kazi ya mtumiaji.

**Zana**

Zana zinaweza kufafanuliwa unapofafanua wakala:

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

na pia unapomwendesha wakala:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Vipindi vya Mawakala**

Tumia `agent.create_session()` na upitishe kipindi hicho hicho kwa kila uendeshaji ili kuhifadhi
hali ya mazungumzo katika zamu mbalimbali. Uendeshaji usio na kipindi haushiriki muktadha
na uendeshaji wa baadaye.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Kisha unaweza kusarifisha kipindi ili kukihifadhi kwa matumizi ya baadaye:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware ya Mawakala**

Mawakala huingiliana na zana na LLM ili kukamilisha kazi za mtumiaji. Katika hali fulani, tunataka kutekeleza au kufuatilia mambo kati ya mwingiliano huu. Middleware ya mawakala hutuwezesha kufanya hivi kupitia:

*Middleware ya Kazi*

Middleware hii hutuwezesha kutekeleza kitendo kati ya wakala na kazi/zana atakayoita. Mfano wa matumizi yake ni pale unapotaka kurekodi baadhi ya taarifa kuhusu mwito wa kazi.

Katika msimbo ulio hapa chini, `next` hufafanua ikiwa middleware inayofuata au kazi yenyewe inapaswa kuitwa.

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

*Middleware ya Mazungumzo*

Middleware hii hutuwezesha kutekeleza au kurekodi kitendo kati ya wakala na maombi yanayobadilishana na LLM.

Hii ina taarifa muhimu kama vile `messages` zinazotumwa kwa huduma ya AI.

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

**Kumbukumbu ya Wakala**

Katika [somo la Kumbukumbu ya Wakala](../13-agent-memory/README.md), uliona kwa nini kumbukumbu ni muhimu:
humwezesha wakala kukumbuka ulichomwambia, ili usihitaji kujirudia.
Microsoft Agent Framework inakupa vipengele vitatu vya msingi vya kumbukumbu, na kila kimoja
hujengwa juu ya kilichotangulia. Huhitaji vyote vitatu kwa wakati mmoja. Anza na vipindi na
uongeze vingine wakala wako anapovihitaji.

*Kumbukumbu ya muda mfupi kwa kutumia vipindi*

**Kipindi** huhifadhi historia ya mazungumzo moja. Kifikirie kama daftari ambalo wakala
huweka wakati mnapozungumza. Ulijifunza kuhusu vipindi katika sehemu ya Vipindi vya Mawakala hapo juu:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Hakuna chochote cha ziada cha kusanidi. Agent Framework huhifadhi ujumbe kwenye kipindi kwa
niaba yako, kwa kutumia **mtoa huduma wa historia** aliyejengewa ndani (kipengele kinachopakia na kuhifadhi ujumbe)
anayeitwa `InMemoryHistoryProvider`. Daftari hili hudumu tu programu yako inapokuwa inaendeshwa.

*Kuhifadhi mazungumzo kwa matumizi ya baadaye*

Ili kuendelea na mazungumzo baada ya programu yako kuwashwa upya, hifadhi kipindi kisha ukipakie tena.
`to_dict()` hugeuza kipindi, pamoja na historia yake, kuwa data ya kawaida unayoweza kuhifadhi kama JSON:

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

Wakala anaweza kujibu "Lisbon" kwa sababu kipindi kilichorejeshwa bado kina ujumbe
wa awali. Programu halisi kwa kawaida huhifadhi kipindi kimoja kwa kila mtumiaji kwenye hifadhidata badala
ya faili ya ndani.

*Kumbukumbu ya muda mrefu kwa kutumia watoa huduma wa muktadha*

Wakati mwingine wakala anapaswa kukumbuka jambo katika mazungumzo *tofauti*, kama vile kiti
anachopenda msafiri. **Mtoa huduma wa muktadha** hushughulikia hili. Ni darasa dogo lenye
vihook viwili ambavyo Agent Framework huita katika kila uendeshaji:

• **`before_run`**: Huendeshwa kabla modeli haijaitwa. Itumie kuongeza mambo ambayo wakala anapaswa kukumbuka, kama vile "Msafiri huyu anapendelea kiti cha dirishani".

• **`after_run`**: Huendeshwa baada ya modeli kujibu. Itumie kutambua mambo mapya yanayofaa kuhifadhiwa.

Hapa kuna mtoa huduma mdogo anayekumbuka aina moja ya mapendeleo:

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

Ili kuitumia, pitisha mtoa huduma kwa `as_agent()` pamoja na `client` ileile uliyounda mwanzoni
mwa somo hili:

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

Uendeshaji wa pili huanza kipindi kipya, kwa hiyo hauwezi kuona mazungumzo ya kwanza. Hata hivyo,
wakala bado anapendekeza kiti cha dirishani, kwa sababu `before_run` iliongeza mapendeleo yaliyohifadhiwa
kwenye maagizo yake. Vipindi pia huendelea kufanya kazi kama awali: Agent Framework huongeza
mtoa huduma wa historia aliyejengewa ndani kiotomatiki isipokuwa utoe wako mwenyewe.

Mfano huu huhifadhi mapendeleo kwenye kumbukumbu kwa kila mtumiaji, jambo linalofaa kwa kujifunza.
Katika programu halisi, ungeyahifadhi kwa kila mtumiaji kwenye hifadhidata. Huduma za kumbukumbu zilizotayarishwa huunganishwa
kwa njia hiyo hiyo. Kwa mfano, kifurushi cha hiari cha `agent-framework-mem0` (kilichokuwa toleo la awali
wakati wa kuandika) hutoa `Mem0ContextProvider`, ambacho huhifadhi kumbukumbu kwenye
[Mem0](../13-agent-memory/README.md#mem0).

**Uangalizi wa Mawakala**

Uangalizi ni muhimu katika kujenga mifumo ya mawakala inayoaminika na inayoweza kudumishwa. MAF huunganishwa na OpenTelemetry ili kutoa ufuatiliaji na vipimo kwa ajili ya uangalizi bora.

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

### Mitiririko ya Kazi

MAF hutoa mitiririko ya kazi yenye hatua zilizofafanuliwa awali za kukamilisha kazi, na inayojumuisha mawakala wa AI kama vipengele katika hatua hizo.

Mitiririko ya kazi huundwa na vipengele mbalimbali vinavyowezesha udhibiti bora wa mtiririko. Pia huwezesha **upangaji wa mawakala wengi** na **kuweka vituo vya ukaguzi** ili kuhifadhi hali za mtiririko wa kazi.

Vipengele muhimu vya mtiririko wa kazi ni:

**Vitekelezaji**

Vitekelezaji hupokea ujumbe wa ingizo, hutekeleza kazi walizokabidhiwa, kisha kutoa ujumbe wa matokeo. Hii husogeza mtiririko wa kazi mbele kuelekea kukamilisha kazi kubwa zaidi. Vitekelezaji vinaweza kuwa mawakala wa AI au mantiki maalum.

**Viunganishi**

Viunganishi hutumika kufafanua mtiririko wa ujumbe kwenye mtiririko wa kazi. Hivi vinaweza kuwa:

*Viunganishi vya Moja kwa Moja* - Miunganisho rahisi ya moja kwa moja kati ya vitekelezaji:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Viunganishi vya Masharti* - Huamilishwa baada ya sharti fulani kutimizwa. Kwa mfano, vyumba vya hoteli visipopatikana, kitekelezaji kinaweza kupendekeza chaguo nyingine.

*Viunganishi vya Switch-case* - Huelekeza ujumbe kwa vitekelezaji tofauti kulingana na masharti yaliyofafanuliwa. Kwa mfano, ikiwa mteja wa usafiri ana ufikiaji wa kipaumbele, kazi zake zitashughulikiwa kupitia mtiririko mwingine wa kazi.

*Viunganishi vya Fan-out* - Hutuma ujumbe mmoja kwa walengwa wengi.

*Viunganishi vya Fan-in* - Hukusanya ujumbe mwingi kutoka kwa vitekelezaji tofauti na kuutuma kwa mlengwa mmoja.

**Matukio**

Angalia `event.type` kwenye kila `WorkflowEvent` ili kuona kilichotokea:

- `started` - Utekelezaji wa mtiririko wa kazi huanza
- `output` - Mtiririko wa kazi hutoa matokeo katika `event.data`
- `failed` - Mtiririko wa kazi hukoma kwa hitilafu
- `executor_invoked` - Kitekelezaji huanza kuchakata
- `executor_completed` - Kitekelezaji hukamilisha uchakataji
- `request_info` - Kitekelezaji huomba ingizo. Tumia `event.request_id` kutuma jibu.

## Miundo ya Juu ya MAF

Sehemu zilizo hapo juu zinashughulikia dhana muhimu za Microsoft Agent Framework. Unapounda mawakala changamano zaidi, hii hapa ni baadhi ya miundo ya hali ya juu ya kuzingatia:

- **Muunganiko wa Middleware**: Unganisha vidhibiti vingi vya middleware (kurekodi, uthibitishaji, kuweka kikomo cha kasi) kwa kutumia middleware ya kazi na mazungumzo ili kudhibiti tabia ya wakala kwa usahihi.
- **Kuweka Vituo vya Ukaguzi vya Mtiririko wa Kazi**: Tumia matukio ya mtiririko wa kazi na usarifishaji kuhifadhi na kuendeleza tena michakato ya mawakala inayochukua muda mrefu.
- **Uteuzi Mahiri wa Zana**: Unganisha RAG kwenye maelezo ya zana na usajili wa zana wa MAF ili kuonyesha zana husika pekee kwa kila swali.
- **Kukabidhiana Kati ya Mawakala Wengi**: Tumia viunganishi vya mtiririko wa kazi na uelekezaji wa masharti kuratibu makabidhiano kati ya mawakala waliobobea.

## Kupangisha Mawakala wa LangChain / LangGraph kwenye Microsoft Foundry

Microsoft Agent Framework **inaweza kushirikiana na mifumo mingine** — huna kikomo cha kutumia mawakala walioandikwa kwa MAF. Ikiwa tayari una wakala aliyejengwa kwa **LangChain** au **LangGraph**, unaweza kumendesha kama **wakala mwenyeji wa Microsoft Foundry** ili Foundry ikusimamie mazingira ya uendeshaji, vipindi, upanuzi, utambulisho na vituo vya mwisho vya itifaki, huku mantiki ya wakala wako ikiendelea kuwa katika LangGraph.

Hili hufanyika kupitia kifurushi cha `langchain_azure_ai.agents.hosting`, kinachofichua grafu ya LangGraph iliyokusanywa kupitia itifaki zilezile zinazotumiwa na mawakala wenyeji wa Foundry.

**1. Sakinisha nyongeza ya upangishaji:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Nyongeza ya `hosting` husakinisha maktaba za itifaki za Foundry: `azure-ai-agentserver-responses` (kituo cha mwisho cha `/responses` kinachooana na OpenAI) na `azure-ai-agentserver-invocations` (kituo cha mwisho cha jumla cha `/invocations`).

**2. Chagua itifaki ya upangishaji:**

| Itifaki | Darasa la mwenyeji | Kituo cha mwisho | Tumia wakati |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Unapotaka gumzo linalooana na OpenAI, utiririshaji, historia ya majibu na uzi wa mazungumzo — chaguo-msingi linalopendekezwa kwa mawakala wa mazungumzo. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Unapohitaji muundo maalum wa JSON, kituo cha mwisho cha aina ya webhook, au uchakataji usio wa mazungumzo. |

Kwa kuwa **Responses API ndiyo API kuu ya uundaji wa mawakala katika Foundry**, anza na `ResponsesHostServer` kwa mawakala wengi.

**3. Sanidi vigeu vya mazingira** (`az login` kwanza ili `DefaultAzureCredential` iweze kuthibitisha utambulisho):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Baadaye wakala atakapoendeshwa kama wakala mwenyeji katika Foundry, mfumo huingiza `FOUNDRY_PROJECT_ENDPOINT` kiotomatiki.

**4. Fichua wakala wa LangGraph kupitia itifaki ya Responses:**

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

Iendeshe kwenye kompyuta yako kwa kutumia `python main.py`, kisha utume ombi la Responses kwa `http://localhost:8088/responses`.

**Tabia muhimu:**

- **Mazungumzo**: Wateja huendeleza mazungumzo kwa kupitisha `previous_response_id` au kitambulisho cha `conversation`. Ikiwa grafu yako imekusanywa kwa kutumia LangGraph checkpointer, Foundry huhusisha hali ya mazungumzo na checkpoint (tumia checkpointer inayohifadhi data kwa kudumu katika mazingira ya uzalishaji; `MemorySaver` inafaa kwa majaribio ya ndani).
- **Mwanadamu katikati ya mchakato**: Ikiwa grafu yako inatumia LangGraph `interrupt()`, `ResponsesHostServer` huonyesha usumbufu unaosubiri kama kipengee cha Responses `function_call` / `mcp_approval_request`, na wateja huendeleza mchakato kwa kutumia `function_call_output` / `mcp_approval_response` inayolingana.
- **Sambaza kwenye Foundry**: Mfano huu wa ndani wa `ResponsesHostServer` peke yake si kiolezo cha usambazaji cha Foundry. Kwa usambazaji halisi, fuata [mwongozo wa kuanza haraka wa wakala mwenyeji](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) wa sasa, chagua njia ya LangChain/LangGraph, na utumie [sampuli inayodumishwa ya wakala mwenyeji wa Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Usambazaji unahitaji jukumu la **Foundry Project Manager** na masharti mengine ya awali ya mradi; kagua kiolezo kabla ya kuandaa rasilimali.

Toleo linaloweza kuendeshwa la ndani la mfano huu linapatikana katika [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Kwa maelezo kamili ya upangishaji wa LangGraph, yakiwemo maelezo ya itifaki ya Invocations, miundo maalum ya maombi na utatuzi wa matatizo, tazama [Pangisha mawakala wa LangGraph kama mawakala wenyeji wa Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Sampuli za Msimbo 

Sampuli za msimbo za Microsoft Agent Framework zinapatikana katika hazina hii, chini ya faili za `xx-python-agent-framework` na `xx-dotnet-agent-framework`.

## Una Maswali Zaidi Kuhusu Microsoft Agent Framework?

Jiunge na [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ili kukutana na wanafunzi wengine, kuhudhuria saa za ushauri na kupata majibu ya maswali yako kuhusu Mawakala wa AI.
## Somo Lililotangulia

[Kumbukumbu kwa Mawakala wa AI](../13-agent-memory/README.md)

## Somo Linalofuata

[Kuunda Mawakala wa Kutumia Kompyuta (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->