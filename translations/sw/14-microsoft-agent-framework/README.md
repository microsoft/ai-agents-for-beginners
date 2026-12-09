# Kuchunguza Microsoft Agent Framework

![Agent Framework](../../../translated_images/sw/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Utangulizi

Somo hili litahusu:

- Kuelewa Microsoft Agent Framework: Vipengele na Manufaa Muhimu  
- Kuchunguza Dhana Muhimu za Microsoft Agent Framework
- Mifumo ya Kina ya MAF: Mitiririko ya Kazi, Middleware na Kumbukumbu

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utajua jinsi ya:

- Kuunda Ajenti za AI Zilizo Tayari kwa Matumizi ya Uzalishaji kwa kutumia Microsoft Agent Framework
- Kutumia vipengele vya msingi vya Microsoft Agent Framework katika hali zako za matumizi ya ajenti
- Kutumia mifumo ya kina ikijumuisha mitiririko ya kazi, middleware na uonekanaji

## Sampuli za Msimbo 

Sampuli za msimbo za [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) zinapatikana katika hifadhi hii chini ya `xx-python-agent-framework` na `xx-dotnet-agent-framework` faili.

## Kuelewa Microsoft Agent Framework

![Utangulizi wa Framework](../../../translated_images/sw/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ni framework ya Microsoft iliyounganishwa kwa ajili ya kuunda ajenti za AI. Inatoa unyumbufu wa kushughulikia hali mbalimbali za matumizi ya ajenti katika mazingira ya uzalishaji na utafiti, ikijumuisha:

- **Uratibu wa Ajenti kwa Mfuatano** katika hali zinazohitaji mitiririko ya kazi ya hatua kwa hatua.
- **Uratibu wa Sambamba** katika hali ambapo ajenti zinahitaji kukamilisha kazi kwa wakati mmoja.
- **Uratibu wa Mazungumzo ya Kikundi** katika hali ambapo ajenti zinaweza kushirikiana kwenye kazi moja.
- **Uratibu wa Kukabidhiana** katika hali ambapo ajenti hukabidhiana kazi kadiri kazi ndogo zinavyokamilika.
- **Uratibu wa Magnetic** katika hali ambapo ajenti msimamizi huunda na kurekebisha orodha ya kazi na kuratibu ajenti wasaidizi ili kukamilisha kazi.

Ili kuwasilisha ajenti za AI katika mazingira ya uzalishaji, MAF pia ina vipengele vya:

- **Uonekanaji** kwa kutumia OpenTelemetry kufuatilia kila kitendo cha ajenti ya AI, ikijumuisha kuita zana, hatua za uratibu, mitiririko ya hoja na utendaji kupitia dashibodi za Microsoft Foundry.
- **Usalama** kwa kuendesha ajenti moja kwa moja kwenye Microsoft Foundry, ambayo ina vidhibiti vya usalama kama ufikiaji unaotegemea majukumu, ushughulikiaji wa data ya faragha na usalama wa maudhui uliojengewa ndani.
- **Ustahimilivu** kwa kuwa nyuzi za ajenti na mitiririko ya kazi zinaweza kusitishwa, kuendelezwa na kurejea baada ya hitilafu, hivyo kuwezesha michakato ya muda mrefu.
- **Udhibiti** kwa kuwa inasaidia mitiririko ya kazi inayomshirikisha binadamu, ambapo kazi huwekwa alama kuwa zinahitaji idhini ya binadamu.

Microsoft Agent Framework pia inalenga kushirikiana na mifumo mingine kwa:

- **Kutotegemea wingu maalum** - Ajenti zinaweza kuendeshwa kwenye kontena, kwenye miundombinu ya ndani na katika mawingu mbalimbali.
- **Kutotegemea mtoa huduma maalum** - Ajenti zinaweza kuundwa kwa kutumia SDK unayopendelea, ikijumuisha Azure OpenAI na OpenAI
- **Kuunganisha Viwango Huria** - Ajenti zinaweza kutumia itifaki kama Agent-to-Agent(A2A) na Model Context Protocol (MCP) ili kugundua na kutumia ajenti na zana nyingine.
- **Programu-jalizi na Viunganishi** - Miunganisho inaweza kufanywa kwa huduma za data na kumbukumbu kama Microsoft Fabric, SharePoint, Pinecone na Qdrant.

Hebu tuone jinsi vipengele hivi vinavyotumika katika baadhi ya dhana za msingi za Microsoft Agent Framework.

Endesha msimbo wako wa Microsoft Agent Framework kwenye kifaa chako, upeleke kwenye Microsoft Foundry kama ajenti inayohifadhiwa, au uuunganishe na ajenti ya prompt ya Foundry. Kutumia ajenti ya prompt kunamaanisha Foundry inaendesha uratibu wa ajenti hiyo; kupeleka ajenti inayohifadhiwa kunamaanisha msimbo wako unasimamia uratibu huku Foundry ikisimamia uhifadhi wake. Soma [muhtasari wa aina za ajenti za Microsoft katika Somo la 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ili kutenganisha chaguo lako la framework na chaguo zako za mazingira ya uendeshaji na uhifadhi.

## Dhana Muhimu za Microsoft Agent Framework

### Ajenti

![Agent Framework](../../../translated_images/sw/agent-components.410a06daf87b4fef.webp)

**Kuunda Ajenti**

Kuunda ajenti hufanywa kwa kufafanua huduma ya uelekezaji (Mtoa Huduma wa LLM),
seti ya maagizo ambayo ajenti ya AI itafuata, na kitu kilichokabidhiwa `name`.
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
Ikiwa pia unatumia OpenAI, weka `OPENAI_API_KEY` katika mazingira yako. `OpenAIChatClient`
hutumia Responses API na `OpenAIChatCompletionClient` hutumia Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Kwa endpoint ya Chat Completions inayooana na OpenAI, bainisha URL yake ya msingi na modeli.
Mfano huu wa [MiniMax](https://platform.minimaxi.com/) pia unahitaji `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Kwa ajenti za mbali zinazotumia itifaki ya A2A, tazama [sampuli ya A2A ya Somo la 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Kuendesha Ajenti**

Tumia `agent.run()` kupata jibu kamili. Ili kupokea masasisho yanapofika,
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

Kila uendeshaji wa ajenti pia unaweza kuwa na chaguo za kubinafsisha vigezo kama `max_tokens` inayotumiwa na ajenti, `tools` ambazo ajenti inaweza kuita, na hata `model` yenyewe inayotumiwa kwa ajenti.

Hii ni muhimu katika hali ambapo modeli au zana maalum zinahitajika kukamilisha kazi ya mtumiaji.

**Zana**

Zana zinaweza kufafanuliwa wakati wa kufafanua ajenti:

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

na pia wakati wa kuendesha ajenti:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Vipindi vya Ajenti**

Tumia `agent.create_session()` na upitishe kipindi hicho hicho kwa kila uendeshaji ili kuhifadhi
hali ya mazungumzo katika mabadilishano yote. Uendeshaji usio na kipindi haushiriki muktadha
na uendeshaji unaofuata.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Kisha unaweza kusanifisha kipindi ili kukihifadhi kwa matumizi ya baadaye:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware ya Ajenti**

Ajenti huingiliana na zana na LLM ili kukamilisha kazi za mtumiaji. Katika hali fulani, tunataka kutekeleza au kufuatilia vitendo kati ya mwingiliano huu. Middleware ya ajenti hutuwezesha kufanya hivyo kupitia:

*Middleware ya Function*

Middleware hii hutuwezesha kutekeleza kitendo kati ya ajenti na function/zana itakayoitwa na ajenti. Mfano wa matumizi yake ni pale unapotaka kurekodi taarifa kuhusu mwito wa function.

Katika msimbo ulio hapa chini `next` hufafanua ikiwa middleware inayofuata au function yenyewe inapaswa kuitwa.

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

*Middleware ya Chat*

Middleware hii hutuwezesha kutekeleza au kurekodi kitendo kati ya ajenti na maombi yanayotumwa kwa LLM.

Hii ina taarifa muhimu kama `messages` zinazotumwa kwa huduma ya AI.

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

**Kumbukumbu ya Ajenti**

Kama ilivyoelezwa katika somo la `Agentic Memory` , kumbukumbu ni kipengele muhimu kinachowezesha ajenti kufanya kazi katika miktadha mbalimbali. MAF inatoa aina kadhaa tofauti za kumbukumbu:

*Hifadhi ya Ndani ya Kumbukumbu*

Hii ni kumbukumbu inayohifadhiwa katika vipindi wakati programu inaendeshwa.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Ujumbe Unaohifadhiwa kwa Kudumu*

Kumbukumbu hii hutumiwa kuhifadhi historia ya mazungumzo katika vipindi tofauti. Hufafanuliwa kwa kutumia `chat_message_store_factory` :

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

*Kumbukumbu Inayobadilika*

Kumbukumbu hii huongezwa kwenye muktadha kabla ya ajenti kuendeshwa. Kumbukumbu hizi zinaweza kuhifadhiwa katika huduma za nje kama mem0:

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

**Uonekanaji wa Ajenti**

Uonekanaji ni muhimu katika kuunda mifumo ya ajenti inayotegemeka na inayoweza kudumishwa. MAF inaunganishwa na OpenTelemetry ili kutoa ufuatiliaji na vipimo kwa uonekanaji bora.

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

### Mitririko ya Kazi

MAF inatoa mitiririko ya kazi yenye hatua zilizofafanuliwa mapema za kukamilisha kazi, na inayojumuisha ajenti za AI kama vipengele katika hatua hizo.

Mitririko ya kazi inaundwa na vipengele mbalimbali vinavyowezesha udhibiti bora wa mtiririko. Pia inawezesha **uratibu wa ajenti wengi** na **kuweka vituo vya kurejea** ili kuhifadhi hali za mtiririko wa kazi.

Vipengele vya msingi vya mtiririko wa kazi ni:

**Vitekelezaji**

Vitekelezaji hupokea ujumbe wa ingizo, hufanya kazi walizokabidhiwa, kisha hutoa ujumbe wa matokeo. Hii husogeza mtiririko wa kazi mbele kuelekea kukamilisha kazi kubwa zaidi. Vitekelezaji vinaweza kuwa ajenti za AI au mantiki maalum.

**Viungo**

Viungo hutumiwa kufafanua mtiririko wa ujumbe katika mtiririko wa kazi. Vinaweza kuwa:

*Viungo vya Moja kwa Moja* - Miunganisho rahisi ya moja kwa moja kati ya vitekelezaji:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Viungo vya Masharti* - Huanzishwa baada ya sharti fulani kutimizwa. Kwa mfano, vyumba vya hoteli visipopatikana, kitekelezaji kinaweza kupendekeza chaguo nyingine.

*Viungo vya Switch-case* - Huelekeza ujumbe kwa vitekelezaji tofauti kulingana na masharti yaliyofafanuliwa. Kwa mfano, mteja wa usafiri anaweza kuwa na ufikiaji wa kipaumbele na kazi zake kushughulikiwa kupitia mtiririko mwingine wa kazi.

*Viungo vya Fan-out* - Hutuma ujumbe mmoja kwa malengo mengi.

*Viungo vya Fan-in* - Hukusanya ujumbe mwingi kutoka kwa vitekelezaji tofauti na kuutuma kwa lengo moja.

**Matukio**

Ili kutoa uonekanaji bora wa mitiririko ya kazi, MAF inatoa matukio ya utekelezaji yaliyojengewa ndani, ikijumuisha:

- `WorkflowStartedEvent`  - Utekelezaji wa mtiririko wa kazi unaanza
- `WorkflowOutputEvent` - Mtiririko wa kazi unatoa matokeo
- `WorkflowErrorEvent` - Mtiririko wa kazi unakumbana na hitilafu
- `ExecutorInvokeEvent`  - Kitekelezaji kinaanza kuchakata
- `ExecutorCompleteEvent`  - Kitekelezaji kinamaliza kuchakata
- `RequestInfoEvent` - Ombi linatolewa

## Mifumo ya Kina ya MAF

Sehemu zilizo hapo juu zinaelezea dhana muhimu za Microsoft Agent Framework. Unapounda ajenti changamano zaidi, hapa kuna mifumo ya kina ya kuzingatia:

- **Muunganiko wa Middleware**: Unganisha vishughulikiaji vingi vya middleware (kurekodi taarifa, uthibitishaji, kupunguza kiwango cha maombi) kwa kutumia middleware ya function na chat ili kudhibiti tabia ya ajenti kwa undani.
- **Vituo vya Kurejea vya Mtiririko wa Kazi**: Tumia matukio ya mtiririko wa kazi na usanifishaji ili kuhifadhi na kuendeleza michakato ya ajenti inayochukua muda mrefu.
- **Uchaguzi wa Zana Unaobadilika**: Unganisha RAG inayotumia maelezo ya zana na usajili wa zana wa MAF ili kuwasilisha zana zinazohusika tu kwa kila swali.
- **Makabidhiano kati ya Ajenti Wengi**: Tumia viungo vya mtiririko wa kazi na uelekezaji wa masharti kuratibu makabidhiano kati ya ajenti maalumu.

## Kuhifadhi Ajenti za LangChain / LangGraph kwenye Microsoft Foundry

Microsoft Agent Framework **inaweza kushirikiana na framework nyingine** — hauzuiliwi kutumia ajenti zilizoandikwa kwa MAF. Ikiwa tayari una ajenti iliyoundwa kwa **LangChain** au **LangGraph**, unaweza kuiendesha kama **ajenti inayohifadhiwa kwenye Microsoft Foundry** ili Foundry ikudhibitie mazingira ya uendeshaji, vipindi, upanuzi, utambulisho na endpoint za itifaki, huku mantiki ya ajenti yako ikisalia katika LangGraph.

Hii hufanywa kwa kutumia kifurushi cha `langchain_azure_ai.agents.hosting` ambacho hufanya grafu ya LangGraph iliyokusanywa ipatikane kupitia itifaki zilezile zinazotumiwa na ajenti zinazohifadhiwa kwenye Foundry.

**1. Sakinisha nyongeza ya uhifadhi:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Nyongeza ya `hosting` husakinisha maktaba za itifaki za Foundry: `azure-ai-agentserver-responses` (endpoint ya `/responses` inayooana na OpenAI) na `azure-ai-agentserver-invocations` (endpoint ya jumla ya `/invocations` ya itifaki).

**2. Chagua itifaki ya uhifadhi:**

| Itifaki | Class ya mwenyeji | Endpoint | Tumia wakati |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Unataka mazungumzo yanayooana na OpenAI, utiririshaji, historia ya majibu na nyuzi za mazungumzo — hili ndilo chaguo-msingi linalopendekezwa kwa ajenti za mazungumzo. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Unahitaji muundo maalum wa JSON, endpoint ya mtindo wa webhook, au uchakataji usio wa mazungumzo. |

Kwa kuwa **Responses API ndiyo API kuu ya ukuzaji wa aina ya ajenti katika Foundry**, anza na `ResponsesHostServer` kwa ajenti nyingi.

**3. Sanidi vigezo vya mazingira** (`az login` kwanza ili `DefaultAzureCredential` iweze kuthibitisha utambulisho):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Ajenti inapoendeshwa baadaye kama ajenti inayohifadhiwa kwenye Foundry, mfumo huingiza `FOUNDRY_PROJECT_ENDPOINT` kiotomatiki.

**4. Fanya ajenti ya LangGraph ipatikane kupitia itifaki ya Responses:**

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

Iendeshe kwenye kifaa chako kwa kutumia `python main.py`, kisha tuma ombi la Responses kwa `http://localhost:8088/responses`.

**Tabia muhimu:**

- **Mazungumzo**: Wateja huendeleza mazungumzo kwa kupitisha `previous_response_id` au kitambulisho cha `conversation` . Ikiwa grafu yako imekusanywa kwa kutumia checkpointer ya LangGraph, Foundry huunganisha hali ya mazungumzo na kituo cha kurejea (tumia checkpointer ya kudumu katika mazingira ya uzalishaji; `MemorySaver` inafaa kwa majaribio ya ndani).
- **Ushirikishaji wa binadamu**: Ikiwa grafu yako inatumia `interrupt()`, `ResponsesHostServer` ya LangGraph, husababisha usitishaji unaosubiri kuonekana kama kipengee cha Responses `function_call` / `mcp_approval_request` , na wateja huendeleza kwa kutumia kipengee kinacholingana cha `function_call_output` / `mcp_approval_response`.
- **Peleka kwenye Foundry**: Mfano huu wa ndani wa `ResponsesHostServer` peke yake si kiolezo cha kupeleka kwenye Foundry. Kwa upelekwaji halisi, fuata [mwongozo wa sasa wa kuanza haraka wa ajenti inayohifadhiwa](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), chagua njia yake ya LangChain/LangGraph, na utumie [sampuli ya ajenti inayohifadhiwa kwenye Foundry inayodumishwa](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Upelekwaji unahitaji jukumu la **Foundry Project Manager** na mahitaji ya ziada ya mradi; kagua kiolezo kabla ya kuandaa rasilimali.

Toleo la ndani linaloweza kuendeshwa la mfano huu linapatikana katika [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Kwa mwongozo kamili wa upangishaji wa LangGraph, ikijumuisha itifaki ya Invocations, miundo maalum ya maombi na utatuzi wa matatizo, angalia [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Sampuli za Msimbo 

Sampuli za msimbo za Microsoft Agent Framework zinapatikana katika hazina hii chini ya faili za `xx-python-agent-framework` na `xx-dotnet-agent-framework`.

## Una Maswali Zaidi Kuhusu Microsoft Agent Framework?

Jiunge na [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ili kukutana na wanafunzi wengine, kuhudhuria saa za ushauri na kupata majibu ya maswali yako kuhusu Mawakala wa AI.
## Somo Lililotangulia

[Kumbukumbu kwa Mawakala wa AI](../13-agent-memory/README.md)

## Somo Linalofuata

[Kuunda Mawakala wa Kutumia Kompyuta (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->