# Kuchunguza Microsoft Agent Framework

![Agent Framework](../../../translated_images/sw/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Utangulizi

Somo hili litashughulikia:

- Kuelewa Microsoft Agent Framework: Vipengele Muhimu na Thamani Yake  
- Kuchunguza Dhana Muhimu za Microsoft Agent Framework
- Miundo ya Kina ya MAF: Mitiririko ya Kazi, Middleware na Kumbukumbu

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza:

- Kuunda mawakala wa AI walio tayari kutumika katika uzalishaji kwa kutumia Microsoft Agent Framework
- Kutumia vipengele vya msingi vya Microsoft Agent Framework katika hali zako za matumizi ya mawakala
- Kutumia miundo ya kina ikijumuisha mitiririko ya kazi, middleware na uangalizi

## Sampuli za Msimbo 

Sampuli za msimbo za [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) zinaweza kupatikana katika hazina hii chini ya faili za `xx-python-agent-framework` na `xx-dotnet-agent-framework` .

## Kuelewa Microsoft Agent Framework

![Utangulizi wa Framework](../../../translated_images/sw/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ni framework ya pamoja ya Microsoft ya kuunda mawakala wa AI. Inatoa unyumbufu wa kushughulikia aina mbalimbali za hali za matumizi ya mawakala zinazopatikana katika mazingira ya uzalishaji na utafiti, zikiwemo:

- **Uratibu wa mawakala kwa mfuatano** katika hali zinazohitaji mitiririko ya kazi ya hatua kwa hatua.
- **Uratibu wa wakati mmoja** katika hali ambazo mawakala wanahitaji kukamilisha kazi kwa wakati mmoja.
- **Uratibu wa mazungumzo ya kikundi** katika hali ambazo mawakala wanaweza kushirikiana kwenye kazi moja.
- **Uratibu wa kukabidhiana** katika hali ambazo mawakala hukabidhiana kazi baada ya kukamilika kwa kazi ndogo ndogo.
- **Uratibu wa sumaku** katika hali ambazo wakala msimamizi huunda na kurekebisha orodha ya kazi na kuratibu mawakala wasaidizi ili kukamilisha kazi.

Ili kuwezesha matumizi ya mawakala wa AI katika uzalishaji, MAF pia inajumuisha vipengele vya:

- **Uangalizi** kupitia matumizi ya OpenTelemetry, ambapo kila kitendo cha wakala wa AI hufuatiliwa, ikijumuisha kuitisha zana, hatua za uratibu, mtiririko wa hoja na ufuatiliaji wa utendaji kupitia dashibodi za Microsoft Foundry.
- **Usalama** kwa kupangisha mawakala moja kwa moja kwenye Microsoft Foundry, inayojumuisha vidhibiti vya usalama kama vile ufikiaji unaotegemea majukumu, ushughulikiaji wa data ya faragha na usalama wa maudhui uliojengewa ndani.
- **Uendelevu** kwa kuwa nyuzi za mawakala na mitiririko ya kazi zinaweza kusitishwa, kuendelezwa tena na kurejeshwa baada ya hitilafu, hivyo kuwezesha michakato ya muda mrefu.
- **Udhibiti** kwa kuwa mitiririko ya kazi yenye mtu katika mchakato inaungwa mkono, ambapo kazi huwekwa alama kuwa zinahitaji idhini ya mtu.

Microsoft Agent Framework pia inalenga kutangamana kwa:

- **Kutotegemea huduma maalum ya wingu** - Mawakala wanaweza kuendeshwa kwenye kontena, kwenye seva za ndani na katika huduma mbalimbali za wingu.
- **Kutotegemea mtoa huduma maalum** - Mawakala wanaweza kuundwa kwa kutumia SDK unayopendelea, ikijumuisha Azure OpenAI na OpenAI
- **Kuunganisha viwango vya wazi** - Mawakala wanaweza kutumia itifaki kama vile Agent-to-Agent(A2A) na Model Context Protocol (MCP) ili kugundua na kutumia mawakala na zana nyingine.
- **Programu-jalizi na viunganishi** - Miunganisho inaweza kufanywa kwa huduma za data na kumbukumbu kama vile Microsoft Fabric, SharePoint, Pinecone na Qdrant.

Hebu tuangalie jinsi vipengele hivi vinavyotumika katika baadhi ya dhana za msingi za Microsoft Agent Framework.

Endesha msimbo wako wa Microsoft Agent Framework ndani ya kompyuta yako, upeleke kwenye Microsoft Foundry kama wakala anayepangishwa, au uunganishe na wakala wa vidokezo wa Foundry. Kutumia wakala wa vidokezo kunamaanisha Foundry inaendesha uratibu wa wakala huyo; kupeleka wakala anayepangishwa kunamaanisha msimbo wako unamiliki uratibu huku Foundry ikisimamia upangishaji. Tazama [Aina za mawakala wa Microsoft kwa muhtasari katika Somo la 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ili kutofautisha chaguo lako la framework na chaguo zako za mazingira ya utekelezaji na upangishaji.

## Dhana Muhimu za Microsoft Agent Framework

### Mawakala

![Agent Framework](../../../translated_images/sw/agent-components.410a06daf87b4fef.webp)

**Kuunda Mawakala**

Uundaji wa wakala hufanywa kwa kufafanua huduma ya uelekezaji wa hitimisho (Mtoa huduma wa LLM), seti ya maagizo ya kufuatwa na wakala wa AI, pamoja na
seti ya maagizo ya kufuatwa na wakala wa AI, na `name`.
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

Kwa endpoint ya Azure OpenAI inayojitegemea, tazama [sampuli ya Azure OpenAI ya Somo la 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework pia inajumuisha wateja wawili wa OpenAI. Tofauti yao ni API
wanayoita:

• **`OpenAIChatClient`**: Hutumia Responses API, API mpya zaidi inayotumiwa na kozi hii kwa mawakala na zana.

• **`OpenAIChatCompletionClient`**: Hutumia Chat Completions API, API ya zamani ya “tuma ujumbe, pata ujumbe,” ambayo programu nyingi zilizopo bado hutumia.

Katika kozi hii, wateja wote wawili huunganishwa na uwekaji wa modeli katika Microsoft Foundry. Unawapa
hizo `azure_endpoint` na `credential`, kwa kutumia `AZURE_OPENAI_ENDPOINT` na
`AZURE_OPENAI_DEPLOYMENT` thamani kutoka kwenye [mwongozo wa usanidi wa kozi](../00-course-setup/README.md):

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
jina la uwekaji wako wa Foundry, kwa hiyo hufuata
[ratiba ya kustaafishwa kwa modeli za Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
badala ya ile ya OpenAI.

Kwa endpoint ya Chat Completions inayooana na OpenAI, bainisha URL yake ya msingi na modeli.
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

Tumia `agent.run()` kwa jibu kamili. Ili kupokea masasisho yanapowasili,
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

Kila uendeshaji wa wakala unaweza pia kuwa na chaguo za kubinafsisha vigezo kama vile `max_tokens` inayotumiwa na wakala, `tools` ambayo wakala anaweza kuita, na hata `model` yenyewe inayotumiwa na wakala.

Hii ni muhimu katika hali zinazohitaji modeli au zana mahususi ili kukamilisha kazi ya mtumiaji.

**Zana**

Zana zinaweza kufafanuliwa wakati wa kufafanua wakala:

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

na pia wakati wa kuendesha wakala:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Vipindi vya Wakala**

Tumia `agent.create_session()` na upitishe kipindi hicho hicho kwa kila uendeshaji ili kuhifadhi
hali ya mazungumzo katika zamu mbalimbali. Uendeshaji usio na kipindi haushiriki muktadha
na uendeshaji wa baadaye.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Kisha unaweza kusimba kipindi mfululizo ili kukihifadhi kwa matumizi ya baadaye:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware ya Wakala**

Mawakala hutangamana na zana na LLM ili kukamilisha kazi za watumiaji. Katika hali fulani, tunataka kutekeleza kitendo au kufuatilia mwingiliano huu. Middleware ya wakala hutuwezesha kufanya hivyo kupitia:

*Middleware ya Kazi*

Middleware hii hutuwezesha kutekeleza kitendo kati ya wakala na zana ya/kazi atakayoita. Mfano wa matumizi yake ni pale unapoweza kutaka kuweka kumbukumbu ya mwito wa kazi.

Katika msimbo ulio hapa chini `next` hufafanua ikiwa middleware inayofuata au kazi yenyewe itaitwa.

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

*Middleware ya Mazungumzo*

Middleware hii hutuwezesha kutekeleza au kuweka kumbukumbu ya kitendo kati ya wakala na maombi yanayotumwa kwa LLM.

Hii ina taarifa muhimu kama vile `messages` zinazotumwa kwa huduma ya AI.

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

**Kumbukumbu ya Wakala**

Katika somo la [Kumbukumbu ya Wakala](../13-agent-memory/README.md), uliona kwa nini kumbukumbu ni muhimu:
humwezesha wakala kukumbuka ulichomwambia, kwa hiyo huhitaji kujirudia.
Microsoft Agent Framework hukupa vipengele vitatu vya msingi vya kumbukumbu, na kila kimoja
hujengwa juu ya kilichotangulia. Huhitaji vyote vitatu kwa wakati mmoja. Anza na vipindi na
uongeze vingine wakala wako anapovihitaji.

*Kumbukumbu ya muda mfupi kwa kutumia vipindi*

Kipindi **cha mazungumzo** huhifadhi historia ya mazungumzo moja. Kifikirie kama daftari ambalo wakala
hutumia mnapozungumza. Ulijifunza kuhusu vipindi katika sehemu ya Vipindi vya Wakala hapo juu:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Hakuna kitu kingine cha kusanidi. Agent Framework huhifadhi ujumbe katika kipindi kwa
ni, kwa kutumia **mtoa huduma wa historia** (kipengele kinachopakia na kuhifadhi ujumbe)
kinachoitwa `InMemoryHistoryProvider`. Daftari hili hudumu tu wakati programu yako inaendeshwa.

*Kuhifadhi mazungumzo kwa matumizi ya baadaye*

Ili kuendeleza mazungumzo baada ya programu yako kuwashwa upya, hifadhi kipindi kisha ukipakie tena.
`to_dict()` hubadilisha kipindi, pamoja na historia yake, kuwa data ya kawaida unayoweza kuhifadhi kama JSON:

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

Wakala anaweza kujibu “Lisbon” kwa sababu kipindi kilichorejeshwa bado kina ujumbe wa awali.
Programu halisi kwa kawaida ingehifadhi kipindi kimoja kwa kila mtumiaji kwenye hifadhidata badala ya
kukihifadhi katika faili ya ndani.

*Kumbukumbu ya muda mrefu kwa kutumia watoa huduma wa muktadha*

Wakati mwingine wakala anapaswa kukumbuka jambo katika *mazungumzo* tofauti, kama vile
kiti anachopendelea msafiri. Mtoa huduma wa **muktadha** hushughulikia hili. Ni darasa dogo lenye
mbinu mbili ambazo Agent Framework huita katika kila uendeshaji:

• **`before_run`**: Huendeshwa kabla ya modeli kuitwa. Itumie kuongeza mambo ambayo wakala anapaswa kukumbuka, kama vile “Msafiri huyu anapendelea kiti cha dirishani.”

• **`after_run`**: Huendeshwa baada ya modeli kujibu. Itumie kutambua mambo mapya yanayofaa kuhifadhiwa.

Huu hapa ni mtoa huduma mdogo anayokumbuka aina moja ya mapendeleo:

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

Ili kuitumia, mpitishe mtoa huduma kwenye `as_agent()` ukiwa na `client` ile ile uliyounda mwanzoni mwa
somo hili:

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
wakala bado anapendekeza kiti cha dirishani, kwa sababu `before_run` iliongeza upendeleo uliohifadhiwa
kwenye maagizo yake. Vipindi bado hufanya kazi kama awali: Agent Framework huongeza mtoa huduma wake wa historia
ulio ndani kiotomatiki isipokuwa utoe wako mwenyewe.

Mfano huu huhifadhi mapendeleo kwenye kumbukumbu kwa watumiaji wote, jambo linalofaa kwa kujifunza.
Katika programu halisi, ungeyahifadhi kwa kila mtumiaji kwenye hifadhidata. Huduma za kumbukumbu zilizo tayari kutumia huunganishwa
vivyo hivyo. Kwa mfano, kifurushi cha hiari cha `agent-framework-mem0` programu (kilichokuwa katika toleo la awali
wakati wa kuandika) hutoa `Mem0ContextProvider`, ambacho huhifadhi kumbukumbu katika
[Mem0](../13-agent-memory/README.md#mem0).

**Uangalizi wa Mawakala**

Uangalizi ni muhimu kwa kujenga mifumo ya mawakala inayotegemeka na rahisi kudumisha. MAF huunganishwa na OpenTelemetry ili kutoa ufuatiliaji na vipimo vinavyoboresha uangalizi.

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

MAF hutoa mitiririko ya kazi yenye hatua zilizofafanuliwa mapema za kukamilisha kazi, na inayojumuisha mawakala wa AI kama vipengele vya hatua hizo.

Mitiririko ya kazi huundwa na vipengele mbalimbali vinavyowezesha udhibiti bora wa mtiririko. Mitiririko ya kazi pia huwezesha **uratibu wa mawakala wengi** na **kuweka vituo vya ukaguzi** ili kuhifadhi hali za mitiririko ya kazi.

Vipengele vya msingi vya mtiririko wa kazi ni:

**Vitekelezaji**

Vitekelezaji hupokea ujumbe wa ingizo, hufanya kazi walizokabidhiwa, kisha hutoa ujumbe wa matokeo. Hii husogeza mtiririko wa kazi mbele kuelekea kukamilisha kazi kubwa. Vitekelezaji vinaweza kuwa mawakala wa AI au mantiki maalum.

**Miunganiko**

Miunganiko hutumika kufafanua mtiririko wa ujumbe katika mtiririko wa kazi. Inaweza kuwa:

*Miunganiko ya moja kwa moja* - Miunganiko rahisi ya moja kwa moja kati ya vitekelezaji:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Miunganiko ya masharti* - Huwashwa baada ya sharti fulani kutimizwa. Kwa mfano, vyumba vya hoteli vinapokuwa havipatikani, kitekelezaji kinaweza kupendekeza chaguo nyingine.

*Miunganiko ya kubadili-kesi* - Huelekeza ujumbe kwa vitekelezaji tofauti kulingana na masharti yaliyobainishwa. Kwa mfano, ikiwa mteja wa usafiri ana ufikiaji wa kipaumbele, kazi zake zitashughulikiwa kupitia mtiririko mwingine wa kazi.

*Miunganiko ya kusambaza* - Hutuma ujumbe mmoja kwa walengwa wengi.

*Miunganiko ya kukusanya* - Hukusanya ujumbe mwingi kutoka kwa vitekelezaji tofauti na kuutuma kwa mlengwa mmoja.

**Matukio**

Ili kutoa uangalizi bora wa mitiririko ya kazi, MAF hutoa matukio yaliyojengewa ndani ya utekelezaji, yakiwemo:

- `WorkflowStartedEvent`  - Utekelezaji wa mtiririko wa kazi unaanza
- `WorkflowOutputEvent` - Mtiririko wa kazi hutoa matokeo
- `WorkflowErrorEvent` - Mtiririko wa kazi hukumbana na hitilafu
- `ExecutorInvokeEvent`  - Kitekelezaji kinaanza kuchakata
- `ExecutorCompleteEvent`  - Kitekelezaji kinakamilisha uchakataji
- `RequestInfoEvent` - Ombi linatumwa

## Miundo ya Kina ya MAF

Sehemu zilizotangulia zinaeleza dhana muhimu za Microsoft Agent Framework. Unapojenga mawakala changamano zaidi, hii hapa ni baadhi ya miundo ya kina ya kuzingatia:

- **Muunganiko wa Middleware**: Unganisha vidhibiti vingi vya middleware kwa mfuatano (kumbukumbu, uthibitishaji, udhibiti wa kiwango cha maombi) kwa kutumia middleware ya kazi na mazungumzo ili kudhibiti tabia ya wakala kwa usahihi zaidi.
- **Kuweka Vituo vya Ukaguzi vya Mtiririko wa Kazi**: Tumia matukio ya mtiririko wa kazi na usimbaji mfululizo ili kuhifadhi na kuendeleza tena michakato ya mawakala inayochukua muda mrefu.
- **Uteuzi wa Zana Unaobadilika**: Changanya RAG inayotumia maelezo ya zana na usajili wa zana wa MAF ili kuonyesha zana zinazohusika tu kwa kila swali.
- **Kukabidhiana Kati ya Mawakala Wengi**: Tumia miunganiko ya mtiririko wa kazi na uelekezaji wa masharti kuratibu makabidhiano kati ya mawakala waliobobea.

## Kupangisha Mawakala wa LangChain / na LangGraph kwenye Microsoft Foundry

Microsoft Agent Framework ni **inayoweza kushirikiana na mifumo mingine** — hujazuiliwi kutumia mawakala walioandikwa kwa kutumia MAF. Ikiwa tayari una wakala aliyejengwa kwa kutumia **LangChain** au **LangGraph**, unaweza kuiendesha kama **wakala wa Microsoft Foundry mwenyeji** ili Foundry isimamie mazingira ya utekelezaji, vipindi, upanuzi, utambulisho na ncha za itifaki kwa niaba yako, huku mantiki ya wakala wako ikiendelea kubaki kwenye LangGraph.

Hili hufanywa kwa kutumia `langchain_azure_ai.agents.hosting` kifurushi, ambacho huweka wazi grafu ya LangGraph iliyokusanywa kupitia itifaki zilezile zinazotumiwa na mawakala wenyeji wa Foundry.

**1. Sakinisha nyongeza ya upangishaji:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Nyongeza ya `hosting` husakinisha maktaba za itifaki za Foundry: `azure-ai-agentserver-responses` (inayooana na OpenAI ya `/responses` endpoint) na `azure-ai-agentserver-invocations` (ya jumla ya `/invocations` endpoint).

**2. Chagua itifaki ya upangishaji:**

| Itifaki | Darasa la host | Endpoint | Tumia wakati |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Unataka gumzo linalooana na OpenAI, utiririshaji, historia ya majibu na kuunganisha mazungumzo — chaguo-msingi linalopendekezwa kwa mawakala wa mazungumzo. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Unahitaji muundo maalum wa JSON, endpoint ya mtindo wa webhook, au uchakataji usio wa mazungumzo. |

Kwa kuwa **Responses API ndiyo API kuu ya uundaji wa mawakala katika Foundry**, anza kwa kutumia `ResponsesHostServer` kwa mawakala wengi.

**3. Sanidi vigezo vya mazingira** (`az login` kwanza ili `DefaultAzureCredential` iweze kuthibitisha utambulisho):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Wakala anapoendeshwa baadaye kama wakala mwenyeji katika Foundry, jukwaa huingiza `FOUNDRY_PROJECT_ENDPOINT` kiotomatiki.

**4. Weka wakala wa LangGraph wazi kupitia itifaki ya Responses:**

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

Iendeshe ndani ya kompyuta yako kwa kutumia `python main.py`, kisha tuma ombi la Responses kwa `http://localhost:8088/responses`.

**Tabia muhimu:**

- **Mazungumzo**: Wateja huendeleza mazungumzo kwa kupitisha `previous_response_id` au `conversation` ID. Ikiwa grafu yako imekusanywa pamoja na kikagua cha LangGraph, Foundry huhusisha hali ya mazungumzo na kituo cha ukaguzi (tumia kikagua cha kudumu katika mazingira ya uzalishaji; `MemorySaver` kinafaa kwa majaribio ya ndani).
- **Mtu katikati ya mchakato**: Ikiwa grafu yako inatumia LangGraph `interrupt()`, `ResponsesHostServer` huonyesha usumbufu unaosubiri kama kipengee cha Responses `function_call` / `mcp_approval_request` na wateja huendeleza mchakato kwa kutumia inayolingana `function_call_output` / `mcp_approval_response`.
- **Sambaza kwenye Foundry**: Mfano huu wa ndani `ResponsesHostServer` peke yake si kiolezo cha kusambaza kwenye Foundry. Kwa usambazaji halisi, fuata mwongozo wa sasa wa kuanza haraka wa [wakala mwenyeji](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)chagua njia ya LangGraph, na utumie sampuli inayodumishwa ya/ya LangGraph, na utumie [sampuli ya wakala mwenyeji wa Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Usambazaji unahitaji jukumu la **Msimamizi wa Mradi wa Foundry** pamoja na masharti mengine ya mradi; kagua kiolezo kabla ya kuandaa rasilimali.

Toleo la mfano huu linaloweza kuendeshwa ndani ya kompyuta yako linapatikana katika [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Kwa mwongozo kamili wa upangishaji wa LangGraph, ikijumuisha itifaki ya Invocations, miundo maalum ya maombi na utatuzi wa matatizo, angalia [Kupangisha mawakala wa LangGraph kama mawakala wenyeji wa Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Sampuli za Msimbo 

Sampuli za msimbo za Microsoft Agent Framework zinapatikana katika hazina hii chini ya `xx-python-agent-framework` na `xx-dotnet-agent-framework` faili.

## Una Maswali Zaidi Kuhusu Microsoft Agent Framework?

Jiunge na [Discord ya Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) ili kukutana na wanafunzi wengine, kuhudhuria saa za ushauri na kupata majibu ya maswali yako kuhusu Mawakala wa AI.
## Somo Lililotangulia

[Kumbukumbu kwa Mawakala wa AI](../13-agent-memory/README.md)

## Somo Linalofuata

[Kuunda Mawakala wa Matumizi ya Kompyuta (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->