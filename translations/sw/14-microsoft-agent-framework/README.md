# Kuchunguza Mfumo wa Mawakala wa Microsoft

![Agent Framework](../../../translated_images/sw/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Utangulizi

Somo hili litashughulikia:

- Kuelewa Mfumo wa Mawakala wa Microsoft: Sifa Muhimu na Thamani  
- Kuchunguza Misingi Muhimu ya Mfumo wa Mawakala wa Microsoft
- Mifumo ya MAF ya Juu: Mipangilio ya Kazi, Middleware, na Kumbukumbu

## Malengo ya Kujifunza

Baada ya kumaliza somo hili, utajua jinsi ya:

- Kujenga Mawakala wa AI Tayari kwa Uzalishaji kwa kutumia Mfumo wa Mawakala wa Microsoft
- Kutumia sifa kuu za Mfumo wa Mawakala wa Microsoft kwa Matumizi yako ya Mawakala
- Kutumia mifumo ya juu ikijumuisha mipangilio ya kazi, middleware, na ufuatiliaji

## Sampuli za Msimbo 

Sampuli za msimbo za [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) zinaweza kupatikana katika hifadhidata hii chini ya faili za `xx-python-agent-framework` na `xx-dotnet-agent-framework`.

## Kuelewa Mfumo wa Mawakala wa Microsoft

![Framework Intro](../../../translated_images/sw/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ni mfumo uliojumlishwa wa Microsoft kwa ajili ya kuunda mawakala wa AI. Unatoa uhuru wa kushughulikia aina mbalimbali za matumizi ya mawakala yanayoonekana katika mazingira ya uzalishaji na utafiti ikiwa ni pamoja na:

- **Uendeshaji wa mfululizo wa Mwakala** katika hali ambapo mipangilio ya kazi hatua kwa hatua inahitajika.
- **Uendeshaji wa wakati mmoja** katika hali ambapo mawakala wanahitaji kumaliza kazi kwa wakati mmoja.
- **Uendeshaji wa mazungumzo ya kikundi** katika hali ambapo mawakala wanaweza kushirikiana pamoja katika kazi moja.
- **Uendeshaji wa Kuhamisha** katika hali ambapo mawakala wanahamishia kazi kwa mmoja mwingine wakati kazi ndogo zinamalizika.
- **Uendeshaji wa Sumaku** katika hali ambapo meneja wa wakala huunda na kubadilisha orodha ya kazi na kushughulikia uratibu wa mawakala ndogo kumaliza kazi.

Ili kutoa Mawakala wa AI katika Uzalishaji, MAF pia ina sifa za:

- **Ufuatiliaji** kupitia matumizi ya OpenTelemetry ambapo kila hatua ya Mwakala wa AI ikijumuisha kuitwa kwa zana, hatua za uendeshaji, mtiririko wa mawazo na ufuatiliaji wa utendaji kupitia dashibodi za Microsoft Foundry.
- **Usalama** kwa kustawisha mawakala moja kwa moja kwenye Microsoft Foundry ambazo zinajumuisha vidhibiti vya usalama kama upatikanaji kwa misingi ya majukumu, usimamizi wa data binafsi na usalama wa yaliyomo uliojengewa ndani.
- **Uhimili** kama nyuzi za wakala na mipangilio ya kazi zinaweza kusitishwa, kuendelea na kupona kutoka kwa makosa ambayo huwezesha mchakato mrefu zaidi.
- **Udhibiti** kama mitiririko ya kazi ya binadamu katika mnyororo inasaidiwa ambapo kazi zinapitishwa kuwa zinahitaji idhini ya binadamu.

Mfumo wa Mawakala wa Microsoft pia umeelekezwa kuwa na uwezo wa kutumiana kwa:

- **Kuwa huru kwa Wingu** - Mawakala wanaweza kuendeshwa katika kontena, nyumbani na katika mawingu mbalimbali.
- **Kuwa huru kwa Mtoaji** - Mawakala yanaweza kuundwa kupitia SDK yako unayopendelea ikiwa ni pamoja na Azure OpenAI na OpenAI
- **Kuingiza Vigezo Huru** - Mawakala yanaweza kutumia itifaki kama Agent-to-Agent (A2A) na Model Context Protocol (MCP) kugundua na kutumia mawakala wengine na zana.
- **Viongezeo na Viunganishi** - Viunganishi vinaweza kufanywa kwa huduma za data na kumbukumbu kama Microsoft Fabric, SharePoint, Pinecone na Qdrant.

Tuchunguze jinsi sifa hizi zinavyotumika kwa baadhi ya misingi ya msingi ya Mfumo wa Mawakala wa Microsoft.

Endesha msimbo wako wa Mfumo wa Mawakala wa Microsoft mahali pako, ukaweke kwenye Microsoft Foundry kama wakala anayeendeshwa, au uunganishe na wakala wa onyo la Foundry. Kutumia wakala wa onyo kunamaanisha Foundry inaendesha uendeshaji wa wakala huyo; kuweka wakala anayeendeshwa kunamaanisha msimbo wako unamiliki uendeshaji wakati Foundry inasimamia kustawisha. Angalia [Aina za mawakala wa Microsoft kwa muhtasari katika Somo la 02](../02-explore-agentic-frameworks/README.md#aina-za-maajenti-za-microsoft-kwa-muhtasari) kutofautisha chaguo lako la mfumo na chaguo la wakati wa uendeshaji na kustawisha.

## Misingi Muhimu ya Mfumo wa Mawakala wa Microsoft

### Mawakala

![Agent Framework](../../../translated_images/sw/agent-components.410a06daf87b4fef.webp)

**Kuunda Mawakala**

Uundaji wa wakala hufanywa kwa kufafanua huduma ya uainishaji (Mtoa LLM), 
seti ya maagizo kwa Wakala wa AI kufuata, na `name` iliyoteuliwa.
Sakinisha utegemezi wa kozi na usanidi wa mradi wako wa Microsoft Foundry 
ukitumia [mwongozo wa usanidi wa kozi](../00-course-setup/README.md) kabla ya kuendesha 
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

Kwa kituo huru cha Azure OpenAI, angalia [Mfano wa Somo la 2 Azure OpenAI](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Ikiwa pia unatumia OpenAI, weka `OPENAI_API_KEY` katika mazingira yako. `OpenAIChatClient`
hutumia API ya Majibu na `OpenAIChatCompletionClient` hutumia API ya Malengo ya Mazungumzo.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Kwa kituo kinacholingana na OpenAI cha Malengo ya Mazungumzo, fafanua URL yake ya msingi na mfano.
Mfano huu wa [MiniMax](https://platform.minimaxi.com/) pia unahitaji `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Kwa mawakala wa mbali wanaotumia itifaki ya A2A, angalia [Mfano wa Somo la 11 A2A](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Kuendesha Mawakala**

Tumia `agent.run()` kwa jibu kamili. Kupokea masasisho yanapofika,
rudi kupitia `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Kila kuendesha wakala pia kunaweza kuwa na chaguzi za kubadilisha vigezo kama `max_tokens` vinavyotumiwa na wakala, `tools` ambayo wakala huyo anaweza kuitisha, na hata `model` yenyewe inayotumiwa kwa wakala.

Hii ni muhimu katika matukio ambapo mifano au zana maalum zinahitajika kumalizia kazi ya mtumiaji.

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

**Vikao vya Wakala**

Tumia `agent.create_session()` na pita kikao kimoja kwa kila kuendesha ili kudumisha
hali ya mazungumzo kati ya zamu. Kuendesha bila kikao hakushiriki muktadha
na kuendesha baadaye.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Kisha unaweza ku serialization kikao ili kuhifadhi kwa matumizi ya baadaye:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware ya Wakala**

Mawakala hushirikiana na zana na LLM kumalizia kazi za mtumiaji. Katika baadhi ya hali, tunataka kutekeleza au kufuatilia kati ya maingiliano haya. Middleware ya wakala inaturuhusu kufanya hivi kupitia:

*Middleware ya Kazi*

Middleware hii inaturuhusu kutekeleza kitendo kati ya wakala na kazi/zaana anayoitisha. Mfano wa matumizi ni pale unapotaka kufanya uandikaji wa kiotomatiki kuhusu wito wa kazi.

Katika msimbo hapa chini `next` huamua ikiwa middleware inayofuata au kazi halisi itaitwa.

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

Middleware hii inaturuhusu kutekeleza au kuandika kitendo kati ya wakala na maombi kati ya LLM.

Hii ina habari muhimu kama `messages` zinazotumwa kwa huduma ya AI.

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

Kama ilivyoelezwa kwenye somo la `Agentic Memory`, kumbukumbu ni kipengele muhimu kuruhusu wakala kufanya kazi katika muktadha tofauti. MAF hutoa aina kadhaa za kumbukumbu:

*Hifadhi ya Kumbukumbu Ndani ya Kikaa*

Hii ni kumbukumbu iliyohifadhiwa katika vikao wakati wa utekelezaji wa programu.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Ujumbe wa Kudumu*

Kumbukumbu hii hutumika kuhifadhi historia ya mazungumzo kati ya vikao tofauti. Imefafanuliwa kwa kutumia `chat_message_store_factory` :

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

*Kumbukumbu Ya Mabadiliko*

Kumbukumbu hii inaongezwa kwenye muktadha kabla ya mawakala kuendeshwa. Hizi kumbukumbu zinaweza kuhifadhiwa katika huduma za nje kama mem0:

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

**Uchunguzi wa Wakala**

Uchunguzi ni muhimu kwa kujenga mifumo ya wakala inayotegemeka na inayotunzwa. MAF inaunganisha na OpenTelemetry kutoa ufuatiliaji na vipimo kwa uchunguzi bora.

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

### Mchakato wa Kazi

MAF hutoa mchakato wa kazi ambao ni hatua zilizobainishwa tayari kukamilisha kazi na kujumuisha mawakala wa AI kama vipengele katika hatua hizo.

Mchakato wa kazi unajumuisha vipengele tofauti vinavyoruhusu mtiririko bora wa udhibiti. Mchakato wa kazi pia unawawezesha **usimamizi wa mawakala wengi** na **kuhifadhi alama za mchakato** kuhifadhi hali za mchakato wa kazi.

Vipengele msingi vya mchakato wa kazi ni:

**Watekelezaji**

Watekelezaji hupokea ujumbe wa ingizo, hufanya kazi zao zilizotengwa, kisha hutoa ujumbe wa pato. Hii husukuma mchakato wa kazi mbele kuelekea kukamilisha kazi kubwa. Watekelezaji wanaweza kuwa wakala wa AI au mantiki maalum.

**Milele**

Milele hutumika kufafanua mtiririko wa ujumbe katika mchakato wa kazi. Hizi zinaweza kuwa:

*Milele ya Moja kwa Moja* - Muunganisho rahisi wa moja kwa moja kati ya watekelezaji:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Milele ya Masharti* - Huanzishwa baada ya sharti fulani kutimizwa. Kwa mfano, wakati vyumba vya hoteli havipo, mtekelezaji anaweza kupendekeza chaguzi nyingine.

*Milele ya Hali-Switch* - Kupitia ujumbe kwa watekelezaji tofauti kulingana na masharti yaliyobainishwa. Kwa mfano, kama mteja wa usafiri ana upatikanaji wa kipaumbele na kazi zao zitatatuliwa kupitia mchakato mwingine wa kazi.

*Milele ya Kueneza* - Tuma ujumbe mmoja kwa malengo mengi.

*Milele ya Kukusanya* - Kusanya ujumbe kadhaa kutoka kwa watekelezaji tofauti na utume kwa lengo moja.

**Matukio**

Ili kutoa uchunguzi bora wa mchakato wa kazi, MAF hutoa matukio yaliyojengwa kwa ajili ya utekelezaji ikiwa ni pamoja na:

- `WorkflowStartedEvent`  - Utekelezaji wa mchakato wa kazi huanza
- `WorkflowOutputEvent` - Mchakato wa kazi hutoa pato
- `WorkflowErrorEvent` - Mchakato wa kazi hukutana na kosa
- `ExecutorInvokeEvent`  - Mtekelezaji anaanza ukusanyaji
- `ExecutorCompleteEvent`  -  Mtekelezaji anamaliza ukusanyaji
- `RequestInfoEvent` - Ombi limetolewa

## Mifumo ya Juu ya MAF

Sehemu zilizo juu zinaelezea dhana kuu za Microsoft Agent Framework. Unapojenga mawakala changamano zaidi, hapa kuna mifumo ya hali ya juu ya kuzingatia:

- **Muundo wa Middleware**: Unganisha wachakata middleware wengi (uandikishaji, uthibitishaji, ukomo wa kiwango) ukitumia middleware ya kazi na mazungumzo kwa udhibiti wa kina juu ya tabia ya wakala.
- **Kuhifadhi alama za mchakato**: Tumia matukio ya mchakato wa kazi na serialization kuhifadhi na kuendelea na michakato mirefu ya wakala.
- **Uchagua Zana Zaidi**: Changanya RAG juu ya maelezo ya zana na usajili wa zana wa MAF ili kuonyesha zana zinazofaa kwa kila swali.
- **Uhamishaji wa Mawakala Wengi**: Tumia milango ya mchakato wa kazi na urejeleaji wa masharti kupanga uhamishaji kati ya mawakala maalum.

## Kuhudumia Mawakala wa LangChain / LangGraph kwenye Microsoft Foundry

Microsoft Agent Framework ni **muingiliano wa mifumo** — huna kikomo kwa mawakala yaliyoandikwa na MAF pekee. Ikiwa tayari una wakala aliyejengwa na **LangChain** au **LangGraph**, unaweza kuendesha kama **wakala aliyehifadhiwa Microsoft Foundry** ili Foundry isimamia muda wa kuendesha, vikao, upanuzi, utambulisho, na vituo vya itifaki kwako, wakati mantiki ya wakala wako inaendelea katika LangGraph.

Hii inafanywa na kifurushi cha `langchain_azure_ai.agents.hosting`, ambacho kinaonyesha grafu iliyokusanywa ya LangGraph kupitia itifaki zile zile zinazotumika na mawakala waliowekwa Foundry.

**1. Sakinisha ziada ya kuhudumia:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Ziada ya `hosting` inasakinisha maktaba za itifaki za Foundry: `azure-ai-agentserver-responses` (kituo cha `/responses` kinacholingana na OpenAI) na `azure-ai-agentserver-invocations` (kituo cha `/invocations` cha jumla).

**2. Chagua itifaki ya kuhudumia:**

| Itifaki | Darasa la mwenyeji | Kituo | Tumia wakati |
|----------|-----------|----------|----------|
| **Majibu** | `ResponsesHostServer` | `/responses` | Unataka mazungumzo yanayolingana na OpenAI, mtiririko, historia ya majibu, na ufuatiliaji wa mazungumzo — chaguo bora kwa mawakala wa mazungumzo. |
| **Mitoaji** | `InvocationsHostServer` | `/invocations` | Unahitaji umbizo la JSON la kawaida, kituo cha aina webhook, au usindikaji usio wa mazungumzo. |

Kwa sababu **API ya Majibu ndiyo API kuu ya maendeleo ya wakala katika Foundry**, anza na `ResponsesHostServer` kwa mawakala wengi.

**3. Sanidi vigezo vya mazingira** (`az login` kwanza ili `DefaultAzureCredential` iweze kuthibitisha):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Wakati wakala anaendeshwa baadaye kama wakala aliyehifadhiwa katika Foundry, jukwaa linaingiza `FOUNDRY_PROJECT_ENDPOINT` moja kwa moja.

**4. Toa wakala wa LangGraph juu ya itifaki ya Majibu:**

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

Endesha kwa ndani kwa kutumia `python main.py`, kisha tuma ombi la Majibu kwa `http://localhost:8088/responses`.

**Tabia kuu:**

- **Mazungumzo**: Wateja wanaendelea na mazungumzo kwa kupitisha `previous_response_id` au Kitambulisho cha `conversation`. Ikiwa grafu yako imetengenezwa na angaliaji wa LangGraph, Foundry huweka muktadha wa mazungumzo kwenye alama (tumia angaliaji wa kudumu katika uzalishaji; `MemorySaver` ni nzuri kwa majaribio ya ndani).
- **Binadamu-wakati-wa-mzunguko**: Ikiwa grafu yako inatumia LangGraph `interrupt()`, `ResponsesHostServer` huonyesha kati ya kuingilia kama kipengele cha Majibu `function_call` / `mcp_approval_request`, na wateja huendelea kwa kushikiana na `function_call_output` / `mcp_approval_response`.
- **Weka kwenye Foundry**: Tumia Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (ndani, inahitaji Docker), kisha `azd provision` na `azd deploy`. Uwekaji wa wakala aliyehifadhiwa unahitaji nafasi ya **Msimamizi wa Mradi wa Foundry**.

Toleo linaloweza kuendeshwa la mfano huu lipo katika [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Kwa maelezo kamili (itifaki ya Mitoaji, miundo maalum ya maombi, na utatuzi wa matatizo), angalia [Hudumia mawakala wa LangGraph kama mawakala waliowekwa Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Mifano ya Msimbo 

Sampuli za msimbo kwa Microsoft Agent Framework zinaweza kupatikana katika hazina hii chini ya faili za `xx-python-agent-framework` na `xx-dotnet-agent-framework`.

## Je, Una Maswali Zaidi Kuhusu Microsoft Agent Framework?

Jiunge na [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kukutana na wanafunzi wengine, kuhudhuria saa za ofisi na kupata majibu ya maswali yako kuhusu Wakala wa AI.
## Somo lililopita

[Kumbukumbu kwa Wakala wa AI](../13-agent-memory/README.md)

## Somo lijalo

[Kujenga Wakala wa Matumizi ya Kompyuta (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->