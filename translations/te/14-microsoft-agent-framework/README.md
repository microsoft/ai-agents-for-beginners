# Microsoft Agent Framework‌ను అన్వేషించడం

![Agent Framework](../../../translated_images/te/lesson-14-thumbnail.90df0065b9d234ee.webp)

### పరిచయం

ఈ పాఠంలో చర్చించేవి:

- Microsoft Agent Framework‌ను అర్థం చేసుకోవడం: ముఖ్య లక్షణాలు మరియు ప్రయోజనాలు  
- Microsoft Agent Framework యొక్క ముఖ్య భావనలను అన్వేషించడం
- అధునాతన MAF నమూనాలు: వర్క్‌ఫ్లోలు, మిడిల్‌వేర్ మరియు మెమరీ

## అభ్యాస లక్ష్యాలు

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీరు వీటిని చేయగలరు:

- Microsoft Agent Framework‌ను ఉపయోగించి ఉత్పత్తి వినియోగానికి సిద్ధమైన AI ఏజెంట్‌లను రూపొందించడం
- మీ ఏజెంటిక్ వినియోగ సందర్భాలకు Microsoft Agent Framework యొక్క ప్రధాన లక్షణాలను వర్తింపజేయడం
- వర్క్‌ఫ్లోలు, మిడిల్‌వేర్ మరియు పరిశీలనీయతతో సహా అధునాతన నమూనాలను ఉపయోగించడం

## కోడ్ ఉదాహరణలు 

కోడ్ ఉదాహరణలను [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) కోసం ఈ రిపాజిటరీలోని `xx-python-agent-framework` మరియు `xx-dotnet-agent-framework` ఫైళ్లలో చూడవచ్చు.

## Microsoft Agent Framework‌ను అర్థం చేసుకోవడం

![Framework పరిచయం](../../../translated_images/te/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI ఏజెంట్‌లను రూపొందించడానికి Microsoft అందించే ఏకీకృత ఫ్రేమ్‌వర్క్. ఉత్పత్తి మరియు పరిశోధనా పరిసరాల్లో కనిపించే అనేక రకాల ఏజెంటిక్ వినియోగ సందర్భాలను పరిష్కరించడానికి ఇది సౌలభ్యాన్ని అందిస్తుంది. వాటిలో ఇవి ఉన్నాయి:

- **క్రమానుగత ఏజెంట్ ఆర్కెస్ట్రేషన్** దశలవారీ వర్క్‌ఫ్లోలు అవసరమైన సందర్భాల్లో.
- **సమకాలీన ఆర్కెస్ట్రేషన్** ఏజెంట్‌లు ఒకే సమయంలో పనులను పూర్తి చేయాల్సిన సందర్భాల్లో.
- **గ్రూప్ చాట్ ఆర్కెస్ట్రేషన్** ఏజెంట్‌లు ఒక పనిపై కలిసి పనిచేయగల సందర్భాల్లో.
- **హ్యాండ్ఆఫ్ ఆర్కెస్ట్రేషన్** ఉపపనులు పూర్తవుతున్న కొద్దీ ఏజెంట్‌లు పనిని ఒకరి నుంచి మరొకరికి అప్పగించే సందర్భాల్లో.
- **మాగ్నెటిక్ ఆర్కెస్ట్రేషన్** మేనేజర్ ఏజెంట్ పనుల జాబితాను రూపొందించి, సవరించి, పనిని పూర్తి చేయడానికి సబ్‌ఏజెంట్‌ల సమన్వయాన్ని నిర్వహించే సందర్భాల్లో.

AI ఏజెంట్‌లను ఉత్పత్తి వినియోగానికి అందించడానికి, MAF ఈ లక్షణాలను కూడా కలిగి ఉంది:

- **పరిశీలనీయత** OpenTelemetry ద్వారా, AI ఏజెంట్ చేసే ప్రతి చర్యను పర్యవేక్షించవచ్చు. ఇందులో టూల్ వినియోగం, ఆర్కెస్ట్రేషన్ దశలు, రీజనింగ్ ప్రవాహాలు, Microsoft Foundry డ్యాష్‌బోర్డ్‌ల ద్వారా పనితీరు పర్యవేక్షణ ఉంటాయి.
- **భద్రత** ఏజెంట్‌లను Microsoft Foundryలో నేరుగా హోస్ట్ చేయడం ద్వారా; ఇందులో పాత్ర-ఆధారిత యాక్సెస్, ప్రైవేట్ డేటా నిర్వహణ, అంతర్నిర్మిత కంటెంట్ భద్రత వంటి భద్రతా నియంత్రణలు ఉంటాయి.
- **మన్నిక** ఏజెంట్ థ్రెడ్‌లు మరియు వర్క్‌ఫ్లోలు ఆగి, తిరిగి ప్రారంభమై, లోపాల నుంచి కోలుకోగలవు; ఇది ఎక్కువసేపు నడిచే ప్రక్రియలకు వీలు కల్పిస్తుంది.
- **నియంత్రణ** మానవ ఆమోదం అవసరమని పనులను గుర్తించే హ్యూమన్-ఇన్-ది-లూప్ వర్క్‌ఫ్లోలకు మద్దతు ఉంది.

Microsoft Agent Framework పరస్పర అనుకూలతపై కూడా దృష్టి పెడుతుంది:

- **క్లౌడ్-నిరపేక్షంగా ఉండటం** - ఏజెంట్‌లు కంటైనర్‌లలో, ఆన్-ప్రెమైసెస్‌లో, అలాగే పలు విభిన్న క్లౌడ్‌లలో నడుస్తాయి.
- **ప్రొవైడర్-నిరపేక్షంగా ఉండటం** - Azure OpenAI, OpenAI సహా మీకు నచ్చిన SDK ద్వారా ఏజెంట్‌లను రూపొందించవచ్చు
- **ఓపెన్ ప్రమాణాలను సమగ్రపరచడం** - ఏజెంట్‌లు Agent-to-Agent వంటి ప్రోటోకాల్‌లను(A2A) మరియు Model Context Protocol (MCP) ఉపయోగించి ఇతర ఏజెంట్‌లు, టూల్‌లను కనుగొని ఉపయోగించగలవు.
- **ప్లగిన్‌లు మరియు కనెక్టర్‌లు** - Microsoft Fabric, SharePoint, Pinecone, Qdrant వంటి డేటా మరియు మెమరీ సేవలకు కనెక్షన్‌లను ఏర్పాటు చేయవచ్చు.

Microsoft Agent Framework యొక్క కొన్ని ప్రధాన భావనలకు ఈ లక్షణాలు ఎలా వర్తిస్తాయో చూద్దాం.

మీ Microsoft Agent Framework కోడ్‌ను స్థానికంగా నడపండి, హోస్ట్ చేసిన ఏజెంట్‌గా Microsoft Foundryకు డిప్లాయ్ చేయండి లేదా Foundry prompt agent‌కు కనెక్ట్ చేయండి. Prompt agent‌ను ఉపయోగిస్తే దాని ఆర్కెస్ట్రేషన్‌ను Foundry నిర్వహిస్తుంది; హోస్ట్ చేసిన ఏజెంట్‌ను డిప్లాయ్ చేస్తే, హోస్టింగ్‌ను Foundry నిర్వహిస్తుండగా ఆర్కెస్ట్రేషన్‌ను మీ కోడ్ నియంత్రిస్తుంది. మీ ఫ్రేమ్‌వర్క్ ఎంపికను రన్‌టైమ్ మరియు హోస్టింగ్ ఎంపికల నుంచి వేరుగా గుర్తించడానికి [పాఠం 02లోని Microsoft ఏజెంట్ రకాల సంక్షిప్త పరిచయం](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) చూడండి.

## Microsoft Agent Framework యొక్క ముఖ్య భావనలు

### ఏజెంట్‌లు

![Agent Framework](../../../translated_images/te/agent-components.410a06daf87b4fef.webp)

**ఏజెంట్‌లను సృష్టించడం**

ఇన్‌ఫరెన్స్ సేవను నిర్వచించడం ద్వారా ఏజెంట్‌ను సృష్టిస్తారు (LLM ప్రొవైడర్),
AI ఏజెంట్ అనుసరించాల్సిన సూచనల సమితి మరియు కేటాయించిన `name`.
కోర్సు ఆధారాలను ఇన్‌స్టాల్ చేసి, మీ Microsoft Foundry ప్రాజెక్ట్‌ను కాన్ఫిగర్ చేయండి
ఉపయోగించి [కోర్సు సెటప్ మార్గదర్శిని](../00-course-setup/README.md) నడిపే ముందు
ఈ ఉదాహరణలను.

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

స్వతంత్ర Azure OpenAI ఎండ్‌పాయింట్ కోసం, చూడండి [పాఠం 2 Azure OpenAI ఉదాహరణ](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
మీరు OpenAIని కూడా ఉపయోగిస్తే, మీ ఎన్విరాన్‌మెంట్‌లో `OPENAI_API_KEY` ని సెట్ చేయండి. `OpenAIChatClient`
Responses APIని ఉపయోగిస్తుంది; `OpenAIChatCompletionClient` Chat Completions APIని ఉపయోగిస్తుంది.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI-అనుకూల Chat Completions ఎండ్‌పాయింట్ కోసం, దాని బేస్ URL మరియు మోడల్‌ను పేర్కొనండి.
ఈ [MiniMax](https://platform.minimaxi.com/) ఉదాహరణకు కూడా ఇది అవసరం `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A ప్రోటోకాల్‌ను ఉపయోగించే రిమోట్ ఏజెంట్‌ల కోసం, చూడండి [పాఠం 11 A2A ఉదాహరణ](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**ఏజెంట్‌లను నడపడం**

పూర్తి ప్రతిస్పందన కోసం `agent.run()` ఉపయోగించండి. అప్‌డేట్‌లు వచ్చిన వెంటనే స్వీకరించడానికి,
పై పునరావృతం చేయండి `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ప్రతి ఏజెంట్ రన్‌లో, ఇలాంటి పరామితులను అనుకూలీకరించే ఎంపికలు కూడా ఉండవచ్చు: `max_tokens` ఏజెంట్ ఉపయోగించే `tools` ఆ ఏజెంట్ పిలవగల `model` ఏజెంట్ కోసం ఉపయోగించే

వినియోగదారు పనిని పూర్తి చేయడానికి నిర్దిష్ట మోడల్‌లు లేదా టూల్‌లు అవసరమైనప్పుడు ఇది ఉపయోగపడుతుంది.

**టూల్‌లు**

ఏజెంట్‌ను నిర్వచించేటప్పుడు టూల్‌లను నిర్వచించవచ్చు:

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

అలాగే ఏజెంట్‌ను నడిపేటప్పుడు కూడా:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**ఏజెంట్ సెషన్‌లు**

ని ఉపయోగించి `agent.create_session()` ప్రతి రన్‌కు అదే సెషన్‌ను పంపండి; తద్వారా
వివిధ టర్న్‌లలో సంభాషణ స్థితి కొనసాగుతుంది. సెషన్ లేకుండా జరిగే రన్,
తర్వాతి రన్‌తో సందర్భాన్ని పంచుకోదు.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

తర్వాత ఉపయోగించడానికి సెషన్‌ను సీరియలైజ్ చేసి నిల్వ చేయవచ్చు:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**ఏజెంట్ మిడిల్‌వేర్**

వినియోగదారుల పనులను పూర్తి చేయడానికి ఏజెంట్‌లు టూల్‌లు, LLMలతో పరస్పరం పనిచేస్తాయి. కొన్ని సందర్భాల్లో, ఈ పరస్పర చర్యల మధ్యలో ఏదైనా అమలు చేయాలని లేదా ట్రాక్ చేయాలని మనం కోరుకుంటాం. ఏజెంట్ మిడిల్‌వేర్ ద్వారా ఇలా చేయవచ్చు:

*ఫంక్షన్ మిడిల్‌వేర్*

ఏజెంట్ మరియు అది పిలిచే ఫంక్షన్/టూల్ మధ్య చర్యను అమలు చేయడానికి ఈ మిడిల్‌వేర్ అనుమతిస్తుంది. ఫంక్షన్ కాల్‌ను లాగ్ చేయాలనుకున్నప్పుడు దీన్ని ఉపయోగించవచ్చు.

కింది కోడ్‌లో, `next` తదుపరి మిడిల్‌వేర్‌ను పిలవాలో లేదా అసలు ఫంక్షన్‌ను పిలవాలో నిర్వచిస్తుంది.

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

*చాట్ మిడిల్‌వేర్*

ఏజెంట్ మరియు LLMకు పంపే అభ్యర్థనల మధ్య చర్యను అమలు చేయడానికి లేదా లాగ్ చేయడానికి ఈ మిడిల్‌వేర్ అనుమతిస్తుంది.

ఇందులో, AI సేవకు పంపబడుతున్న `messages` వంటి ముఖ్యమైన సమాచారం ఉంటుంది.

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

**ఏజెంట్ మెమరీ**

లో చర్చించినట్లుగా, `Agentic Memory` వివిధ సందర్భాల్లో ఏజెంట్ పనిచేయడానికి మెమరీ ఒక ముఖ్యమైన అంశం. MAF అనేక రకాల మెమరీలను అందిస్తుంది:

*ఇన్-మెమరీ నిల్వ*

అప్లికేషన్ రన్‌టైమ్ సమయంలో సెషన్‌లలో నిల్వ చేసే మెమరీ ఇది.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*స్థిర సందేశాలు*

వివిధ సెషన్‌ల మధ్య సంభాషణ చరిత్రను నిల్వ చేయడానికి ఈ మెమరీ ఉపయోగపడుతుంది. దీన్ని ఈ విధంగా నిర్వచిస్తారు `chat_message_store_factory` :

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

*డైనమిక్ మెమరీ*

ఏజెంట్‌లను నడిపే ముందు ఈ మెమరీని సందర్భానికి జోడిస్తారు. ఈ మెమరీలను mem0 వంటి బాహ్య సేవల్లో నిల్వ చేయవచ్చు:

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

**ఏజెంట్ పరిశీలనీయత**

నమ్మదగిన, నిర్వహణకు సులభమైన ఏజెంటిక్ సిస్టమ్‌లను రూపొందించడానికి పరిశీలనీయత ముఖ్యం. మెరుగైన పరిశీలనీయత కోసం ట్రేసింగ్, మీటర్‌లను అందించేందుకు MAF OpenTelemetryతో అనుసంధానమవుతుంది.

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

### వర్క్‌ఫ్లోలు

MAF ఒక పనిని పూర్తి చేయడానికి ముందే నిర్వచించిన దశలతో కూడిన వర్క్‌ఫ్లోలను అందిస్తుంది; ఆ దశల్లో AI ఏజెంట్‌లు భాగాలుగా ఉంటాయి.

మెరుగైన నియంత్రణ ప్రవాహాన్ని అందించే వివిధ భాగాలతో వర్క్‌ఫ్లోలు రూపొందుతాయి. వర్క్‌ఫ్లోలు వీటినీ సాధ్యం చేస్తాయి: **బహుళ-ఏజెంట్ ఆర్కెస్ట్రేషన్** మరియు **చెక్‌పాయింటింగ్** ద్వారా వర్క్‌ఫ్లో స్థితులను సేవ్ చేయడం.

వర్క్‌ఫ్లోలోని ప్రధాన భాగాలు:

**ఎగ్జిక్యూటర్‌లు**

ఎగ్జిక్యూటర్‌లు ఇన్‌పుట్ సందేశాలను స్వీకరించి, తమకు కేటాయించిన పనులను చేసి, ఆపై అవుట్‌పుట్ సందేశాన్ని ఉత్పత్తి చేస్తాయి. ఇది పెద్ద పనిని పూర్తి చేసే దిశగా వర్క్‌ఫ్లోను ముందుకు నడిపిస్తుంది. ఎగ్జిక్యూటర్‌లు AI ఏజెంట్ కావచ్చు లేదా కస్టమ్ లాజిక్ కావచ్చు.

**ఎడ్జ్‌లు**

వర్క్‌ఫ్లోలో సందేశాల ప్రవాహాన్ని నిర్వచించడానికి ఎడ్జ్‌లను ఉపయోగిస్తారు. అవి ఇలా ఉండవచ్చు:

*నేరుగా కలిపే ఎడ్జ్‌లు* - ఎగ్జిక్యూటర్‌ల మధ్య సరళమైన, ఒకటి నుంచి ఒకటికి ఉండే కనెక్షన్‌లు:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*షరతులతో కూడిన ఎడ్జ్‌లు* - నిర్దిష్ట షరతు నెరవేరిన తర్వాత సక్రియమవుతాయి. ఉదాహరణకు, హోటల్ గదులు అందుబాటులో లేనప్పుడు, ఒక ఎగ్జిక్యూటర్ ఇతర ఎంపికలను సూచించవచ్చు.

*Switch-case ఎడ్జ్‌లు* - నిర్వచించిన షరతుల ఆధారంగా సందేశాలను వేర్వేరు ఎగ్జిక్యూటర్‌లకు పంపుతాయి. ఉదాహరణకు, ప్రయాణ కస్టమర్‌కు ప్రాధాన్య యాక్సెస్ ఉంటే, వారి పనులు మరో వర్క్‌ఫ్లో ద్వారా నిర్వహించబడతాయి.

*ఫ్యాన్-అవుట్ ఎడ్జ్‌లు* - ఒక సందేశాన్ని అనేక లక్ష్యాలకు పంపుతాయి.

*ఫ్యాన్-ఇన్ ఎడ్జ్‌లు* - వేర్వేరు ఎగ్జిక్యూటర్‌ల నుంచి పలు సందేశాలను సేకరించి, ఒక లక్ష్యానికి పంపుతాయి.

**ఈవెంట్‌లు**

వర్క్‌ఫ్లోల అమలుపై మెరుగైన పరిశీలనీయత కోసం, MAF అమలుకు సంబంధించిన అంతర్నిర్మిత ఈవెంట్‌లను అందిస్తుంది. వాటిలో ఇవి ఉన్నాయి:

- `WorkflowStartedEvent`  - వర్క్‌ఫ్లో అమలు ప్రారంభమవుతుంది
- `WorkflowOutputEvent` - వర్క్‌ఫ్లో అవుట్‌పుట్‌ను ఉత్పత్తి చేస్తుంది
- `WorkflowErrorEvent` - వర్క్‌ఫ్లోలో లోపం ఏర్పడుతుంది
- `ExecutorInvokeEvent`  - ఎగ్జిక్యూటర్ ప్రాసెసింగ్ ప్రారంభిస్తుంది
- `ExecutorCompleteEvent`  - ఎగ్జిక్యూటర్ ప్రాసెసింగ్ పూర్తి చేస్తుంది
- `RequestInfoEvent` - ఒక అభ్యర్థన పంపబడుతుంది

## అధునాతన MAF నమూనాలు

పైనున్న విభాగాలు Microsoft Agent Framework యొక్క ముఖ్య భావనలను వివరిస్తాయి. మరింత సంక్లిష్టమైన ఏజెంట్‌లను రూపొందించేటప్పుడు, పరిగణించదగిన కొన్ని అధునాతన నమూనాలు ఇవి:

- **మిడిల్‌వేర్ కూర్పు**: అనేక మిడిల్‌వేర్ హ్యాండ్లర్‌లను గొలుసులా అనుసంధానించండి (లాగింగ్, ఆథెంటికేషన్, రేట్-లిమిటింగ్) ఏజెంట్ ప్రవర్తనపై సూక్ష్మ నియంత్రణ కోసం ఫంక్షన్, చాట్ మిడిల్‌వేర్‌లను ఉపయోగించి.
- **వర్క్‌ఫ్లో చెక్‌పాయింటింగ్**: ఎక్కువసేపు నడిచే ఏజెంట్ ప్రక్రియలను సేవ్ చేసి తిరిగి ప్రారంభించడానికి వర్క్‌ఫ్లో ఈవెంట్‌లు, సీరియలైజేషన్‌ను ఉపయోగించండి.
- **డైనమిక్ టూల్ ఎంపిక**: ప్రతి ప్రశ్నకు సంబంధిత టూల్‌లను మాత్రమే చూపించడానికి, టూల్ వివరణలపై RAGను MAF టూల్ రిజిస్ట్రేషన్‌తో కలపండి.
- **బహుళ-ఏజెంట్ హ్యాండ్ఆఫ్**: ప్రత్యేక నైపుణ్యాలున్న ఏజెంట్‌ల మధ్య హ్యాండ్ఆఫ్‌లను నిర్వహించడానికి వర్క్‌ఫ్లో ఎడ్జ్‌లు, షరతులతో కూడిన రూటింగ్‌ను ఉపయోగించండి.

## LangChain‌ను హోస్ట్ చేయడం / Microsoft Foundryలో LangGraph ఏజెంట్‌లు

Microsoft Agent Framework **ఫ్రేమ్‌వర్క్‌ల మధ్య పరస్పర అనుకూలమైనది** — MAFతో రూపొందించిన ఏజెంట్‌లకే మీరు పరిమితం కారు. మీరు ఇప్పటికే **LangChain** లేదా **LangGraph**, తో ఏజెంట్‌ను రూపొందించి ఉంటే, దాన్ని **Microsoft Foundry హోస్ట్ చేసిన ఏజెంట్‌గా** నడపవచ్చు. అప్పుడు Foundry మీ కోసం రన్‌టైమ్, సెషన్‌లు, స్కేలింగ్, ఐడెంటిటీ, ప్రోటోకాల్ ఎండ్‌పాయింట్‌లను నిర్వహిస్తుంది; మీ ఏజెంట్ లాజిక్ మాత్రం LangGraphలోనే ఉంటుంది.

ఇది `langchain_azure_ai.agents.hosting` ప్యాకేజీతో సాధ్యమవుతుంది. ఈ ప్యాకేజీ, Foundry హోస్ట్ చేసిన ఏజెంట్‌లు ఉపయోగించే అదే ప్రోటోకాల్‌ల ద్వారా కంపైల్ చేసిన LangGraph గ్రాఫ్‌ను అందిస్తుంది.

**1. హోస్టింగ్ ఎక్స్‌ట్రాను ఇన్‌స్టాల్ చేయండి:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ఈ `hosting` ఎక్స్‌ట్రా Foundry ప్రోటోకాల్ లైబ్రరీలను ఇన్‌స్టాల్ చేస్తుంది: `azure-ai-agentserver-responses` (OpenAI-అనుకూల `/responses` ఎండ్‌పాయింట్) మరియు `azure-ai-agentserver-invocations` (సాధారణ `/invocations` ఎండ్‌పాయింట్).

**2. హోస్టింగ్ ప్రోటోకాల్‌ను ఎంచుకోండి:**

| ప్రోటోకాల్ | హోస్ట్ క్లాస్ | ఎండ్‌పాయింట్ | ఎప్పుడు ఉపయోగించాలి |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI-అనుకూల చాట్, స్ట్రీమింగ్, ప్రతిస్పందన చరిత్ర, సంభాషణ థ్రెడింగ్ కావాలనుకున్నప్పుడు — సంభాషణాత్మక ఏజెంట్‌లకు సిఫార్సు చేయబడిన డిఫాల్ట్ ఎంపిక. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | కస్టమ్ JSON ఆకృతి, వెబ్‌హుక్ తరహా ఎండ్‌పాయింట్ లేదా సంభాషణేతర ప్రాసెసింగ్ అవసరమైనప్పుడు. |

ఎందుకంటే **Foundryలో ఏజెంట్‌ల అభివృద్ధికి ప్రధాన API Responses API**, కాబట్టి, చాలా ఏజెంట్‌ల కోసం `ResponsesHostServer` తో ప్రారంభించండి.

**3. ఎన్విరాన్‌మెంట్ వేరియబుల్‌లను కాన్ఫిగర్ చేయండి** (`az login` ముందుగా, తద్వారా `DefaultAzureCredential` ఆథెంటికేట్ చేయగలదు):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

తర్వాత ఏజెంట్ Foundryలో హోస్ట్ చేసిన ఏజెంట్‌గా నడిచినప్పుడు, ప్లాట్‌ఫారమ్ దీన్ని `FOUNDRY_PROJECT_ENDPOINT` స్వయంచాలకంగా అందిస్తుంది.

**4. Responses ప్రోటోకాల్ ద్వారా LangGraph ఏజెంట్‌ను అందుబాటులో ఉంచండి:**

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

దీన్ని స్థానికంగా `python main.py`తో నడిపి, ఆపై Responses అభ్యర్థనను పంపండి `http://localhost:8088/responses`.

**ముఖ్య ప్రవర్తనలు:**

- **సంభాషణలు**: క్లయింట్‌లు దీన్ని పంపడం ద్వారా సంభాషణను కొనసాగిస్తారు `previous_response_id` లేదా ఒక `conversation` ID. మీ గ్రాఫ్‌ను LangGraph చెక్‌పాయింటర్‌తో కంపైల్ చేస్తే, Foundry సంభాషణ స్థితిని ఆ చెక్‌పాయింట్‌కు అనుసంధానిస్తుంది (ఉత్పత్తి వినియోగంలో మన్నికైన చెక్‌పాయింటర్‌ను ఉపయోగించండి; `MemorySaver` స్థానిక పరీక్షలకు సరిపోతుంది).
- **హ్యూమన్-ఇన్-ది-లూప్**: మీ గ్రాఫ్ LangGraphను ఉపయోగిస్తే, `interrupt()`, `ResponsesHostServer` పెండింగ్‌లో ఉన్న అంతరాయాన్ని Responses `function_call` / `mcp_approval_request` ఐటమ్‌గా అందిస్తుంది; క్లయింట్‌లు సరిపోలే `function_call_output` / `mcp_approval_response`.
- **తో తిరిగి ప్రారంభిస్తారు**: ఈ స్థానిక `ResponsesHostServer` ఉదాహరణ ఒక్కటే Foundry డిప్లాయ్‌మెంట్ టెంప్లేట్ కాదు. నిజమైన డిప్లాయ్‌మెంట్ కోసం, ప్రస్తుత [హోస్ట్ చేసిన ఏజెంట్ త్వరిత ప్రారంభ మార్గదర్శిని](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)అనుసరించి, దాని LangChain/LangGraph మార్గాన్ని ఎంచుకుని, నిర్వహణలో ఉన్న [Foundry హోస్ట్ చేసిన ఏజెంట్ ఉదాహరణ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ను ఉపయోగించండి. డిప్లాయ్‌మెంట్‌కు **Foundry Project Manager** పాత్రతో పాటు ప్రాజెక్ట్‌కు సంబంధించిన అదనపు ముందస్తు అవసరాలు ఉంటాయి; వనరులను ఏర్పాటు చేసే ముందు టెంప్లేట్‌ను పరిశీలించండి.

ఈ ఉదాహరణ యొక్క స్థానికంగా అమలు చేయగల సంస్కరణ [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)లో ఉంది. Invocations ప్రోటోకాల్, అనుకూల అభ్యర్థన స్కీమాలు, సమస్యల పరిష్కారంతో సహా పూర్తి LangGraph హోస్టింగ్ మార్గదర్శకం కోసం, [LangGraph ఏజెంట్లను Foundry హోస్ట్ చేసిన ఏజెంట్లుగా హోస్ట్ చేయడం](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) చూడండి.

## కోడ్ నమూనాలు 

Microsoft Agent Framework కోసం కోడ్ నమూనాలను ఈ రిపాజిటరీలో `xx-python-agent-framework` మరియు `xx-dotnet-agent-framework` ఫైళ్ల కింద కనుగొనవచ్చు.

## Microsoft Agent Framework గురించి ఇంకా ప్రశ్నలు ఉన్నాయా?

ఇతర అభ్యాసకులను కలుసుకోవడానికి, ఆఫీస్ అవర్స్‌లో పాల్గొనడానికి, మీ AI ఏజెంట్ల ప్రశ్నలకు సమాధానాలు పొందడానికి [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)లో చేరండి.
## మునుపటి పాఠం

[AI ఏజెంట్ల కోసం మెమరీ](../13-agent-memory/README.md)

## తదుపరి పాఠం

[కంప్యూటర్ వినియోగ ఏజెంట్లను (CUA) రూపొందించడం](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->