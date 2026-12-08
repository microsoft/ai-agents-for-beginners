# Microsoft Agent Framework-ஐ ஆராய்தல்

![Agent Framework](../../../translated_images/ta/lesson-14-thumbnail.90df0065b9d234ee.webp)

### அறிமுகம்

இந்தப் பாடத்தில் கற்றுக்கொள்வது:

- Microsoft Agent Framework-ஐப் புரிந்துகொள்ளுதல்: முக்கிய அம்சங்களும் பயன்களும்  
- Microsoft Agent Framework-இன் முக்கியக் கருத்துகளை ஆராய்தல்
- மேம்பட்ட MAF வடிவங்கள்: பணிப்பாய்வுகள், மிடில்வேர் மற்றும் நினைவகம்

## கற்றல் இலக்குகள்

இந்தப் பாடத்தை முடித்த பிறகு, நீங்கள் பின்வருவனவற்றைச் செய்யத் தெரிந்திருப்பீர்கள்:

- உற்பத்திச் சூழலுக்குத் தயாரான AI முகவர்களை Microsoft Agent Framework-ஐப் பயன்படுத்தி உருவாக்குதல்
- உங்கள் முகவர் சார்ந்த பயன்பாட்டு நிகழ்வுகளுக்கு Microsoft Agent Framework-இன் முக்கிய அம்சங்களைப் பயன்படுத்துதல்
- பணிப்பாய்வுகள், மிடில்வேர், கண்காணிப்புத்திறன் உள்ளிட்ட மேம்பட்ட வடிவங்களைப் பயன்படுத்துதல்

## குறியீட்டு எடுத்துக்காட்டுகள் 

இதற்கான குறியீட்டு எடுத்துக்காட்டுகள் [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) இந்தக் களஞ்சியத்தில் பின்வரும் இடத்தில் காணலாம் `xx-python-agent-framework` மற்றும் `xx-dotnet-agent-framework` கோப்புகள்.

## Microsoft Agent Framework-ஐப் புரிந்துகொள்ளுதல்

![Framework அறிமுகம்](../../../translated_images/ta/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) என்பது AI முகவர்களை உருவாக்குவதற்கான Microsoft-இன் ஒருங்கிணைந்த கட்டமைப்பாகும். உற்பத்தி மற்றும் ஆராய்ச்சிச் சூழல்களில் காணப்படும் பல்வகையான முகவர் சார்ந்த பயன்பாட்டு நிகழ்வுகளுக்குத் தீர்வளிக்கும் நெகிழ்வுத்தன்மையை இது வழங்குகிறது. அவற்றில் சில:

- **தொடர்ச்சியான முகவர் ஒருங்கிணைப்பு** படிப்படியான பணிப்பாய்வுகள் தேவைப்படும் சூழல்களில்.
- **ஒரேநேர ஒருங்கிணைப்பு** முகவர்கள் ஒரே நேரத்தில் பணிகளை முடிக்க வேண்டிய சூழல்களில்.
- **குழு அரட்டை ஒருங்கிணைப்பு** ஒரே பணியில் முகவர்கள் இணைந்து செயல்படக்கூடிய சூழல்களில்.
- **பணிமாற்ற ஒருங்கிணைப்பு** துணைப் பணிகள் முடிவடையும்போது, முகவர்கள் பணியை ஒன்றிலிருந்து மற்றொன்றுக்கு ஒப்படைக்கும் சூழல்களில்.
- **மேக்னெட்டிக் ஒருங்கிணைப்பு** ஒரு மேலாளர் முகவர் பணிப் பட்டியலை உருவாக்கி மாற்றுவதோடு, பணியை முடிக்கத் துணை முகவர்களின் ஒருங்கிணைப்பையும் கையாளும் சூழல்களில்.

உற்பத்திச் சூழலில் AI முகவர்களை வழங்க, MAF பின்வரும் அம்சங்களையும் கொண்டுள்ளது:

- **கண்காணிப்புத்திறன்** OpenTelemetry-ஐப் பயன்படுத்துவதன் மூலம், கருவி அழைப்புகள், ஒருங்கிணைப்புப் படிகள், பகுத்தறிவு ஓட்டங்கள் உள்ளிட்ட AI முகவரின் ஒவ்வொரு செயலையும் கண்காணிக்கலாம்; Microsoft Foundry டாஷ்போர்டுகள் வழியாகச் செயல்திறனையும் கண்காணிக்கலாம்.
- **பாதுகாப்பு** Microsoft Foundry-இல் முகவர்களை நேரடியாக ஹோஸ்ட் செய்வதன் மூலம்; இதில் பங்கு அடிப்படையிலான அணுகல், தனிப்பட்ட தரவைக் கையாளுதல் மற்றும் உள்ளமைந்த உள்ளடக்கப் பாதுகாப்பு போன்ற பாதுகாப்புக் கட்டுப்பாடுகள் உள்ளன.
- **நிலைத்தன்மை** முகவர் திரிகளும் பணிப்பாய்வுகளும் இடைநிறுத்தப்படலாம், மீண்டும் தொடங்கலாம், பிழைகளிலிருந்து மீளலாம்; இதனால் நீண்ட நேரம் இயங்கும் செயல்முறைகளைச் சாத்தியமாக்குகிறது.
- **கட்டுப்பாடு** மனிதர் பங்கேற்கும் பணிப்பாய்வுகள் ஆதரிக்கப்படுகின்றன; அவற்றில் மனித ஒப்புதல் தேவைப்படும் பணிகள் எனக் குறிக்கலாம்.

Microsoft Agent Framework, ஒன்றோடொன்று இயங்கும் தன்மையையும் பின்வருவனவற்றின் மூலம் வழங்குகிறது:

- **கிளவுட் சார்பற்றதாக இருப்பது** - முகவர்கள் கண்டெய்னர்களிலும், உள்ளகச் சேவையகங்களிலும், பல்வேறு கிளவுட்களிலும் இயங்கலாம்.
- **வழங்குநர் சார்பற்றதாக இருப்பது** - Azure OpenAI, OpenAI உள்ளிட்ட உங்கள் விருப்ப SDK-ஐப் பயன்படுத்தி முகவர்களை உருவாக்கலாம்.
- **திறந்த தரநிலைகளை ஒருங்கிணைத்தல்** - முகவர்கள் Agent-to-Agent போன்ற நெறிமுறைகளைப் பயன்படுத்தலாம்(A2A) மற்றும் Model Context Protocol (MCP) ஆகியவற்றின் மூலம் பிற முகவர்களையும் கருவிகளையும் கண்டறிந்து பயன்படுத்தலாம்.
- **செருகுநிரல்களும் இணைப்பிகளும்** - Microsoft Fabric, SharePoint, Pinecone, Qdrant போன்ற தரவு மற்றும் நினைவகச் சேவைகளுடன் இணைப்புகளை உருவாக்கலாம்.

Microsoft Agent Framework-இன் சில முக்கியக் கருத்துகளில் இந்த அம்சங்கள் எவ்வாறு பயன்படுத்தப்படுகின்றன என்பதைப் பார்ப்போம்.

உங்கள் Microsoft Agent Framework குறியீட்டை உள்ளூரில் இயக்கலாம், ஹோஸ்ட் செய்யப்பட்ட முகவராக Microsoft Foundry-க்கு வரிசைப்படுத்தலாம் அல்லது Foundry prompt agent-உடன் இணைக்கலாம். Prompt agent-ஐப் பயன்படுத்தும்போது, அந்த முகவரின் ஒருங்கிணைப்பை Foundry இயக்குகிறது; ஹோஸ்ட் செய்யப்பட்ட முகவராக வரிசைப்படுத்தினால், உங்கள் குறியீடு ஒருங்கிணைப்பை நிர்வகிக்கும்போது Foundry ஹோஸ்டிங்கை நிர்வகிக்கிறது. மதிப்பாய்வு செய்யவும் [பாடம் 02-இல் Microsoft முகவர்களின் வகைகளை ஒரே பார்வையில்](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) உங்கள் framework தேர்வையும் இயக்கச் சூழல் மற்றும் ஹோஸ்டிங் தேர்வுகளையும் தனித்தனியாகப் புரிந்துகொள்ள.

## Microsoft Agent Framework-இன் முக்கியக் கருத்துகள்

### முகவர்கள்

![Agent Framework](../../../translated_images/ta/agent-components.410a06daf87b4fef.webp)

**முகவர்களை உருவாக்குதல்**

முகவரை உருவாக்க, ஊகச் சேவையை வரையறுக்க வேண்டும் (LLM வழங்குநர்), ஒரு
AI முகவர் பின்பற்ற வேண்டிய வழிமுறைகளின் தொகுப்பு மற்றும் ஒதுக்கப்பட்ட `name`.
பாடநெறிக்குத் தேவையான சார்புகளை நிறுவி, உங்கள் Microsoft Foundry திட்டத்தை உள்ளமைக்கவும்
ஐப் பயன்படுத்தி [பாடநெறி அமைவு வழிகாட்டி](../00-course-setup/README.md) இயக்குவதற்கு முன்
இந்த எடுத்துக்காட்டுகள்.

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

தனித்த Azure OpenAI endpoint-க்கு, இதைப் பார்க்கவும் [பாடம் 2 Azure OpenAI எடுத்துக்காட்டு](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
நீங்கள் OpenAI-யையும் பயன்படுத்தினால், இதை அமைக்கவும் `OPENAI_API_KEY` உங்கள் சூழலில். `OpenAIChatClient`
Responses API-ஐப் பயன்படுத்துகிறது; `OpenAIChatCompletionClient` Chat Completions API-ஐப் பயன்படுத்துகிறது.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI-உடன் இணக்கமான Chat Completions endpoint-க்கு, அதன் அடிப்படை URL மற்றும் மாதிரியைக் குறிப்பிடவும்.
இந்த [MiniMax](https://platform.minimaxi.com/) எடுத்துக்காட்டுக்கும் இது தேவைப்படுகிறது `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A நெறிமுறையைப் பயன்படுத்தும் தொலைநிலை முகவர்களுக்கு, இதைப் பார்க்கவும் [பாடம் 11 A2A எடுத்துக்காட்டு](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**முகவர்களை இயக்குதல்**

பயன்படுத்தவும் `agent.run()` முழுமையான பதிலைப் பெற. புதுப்பிப்புகள் வந்தவுடன் அவற்றைப் பெற,
ஒவ்வொன்றாகச் செயலாக்கவும் `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ஒவ்வொரு முகவர் இயக்கத்திற்கும், பின்வருவது போன்ற அளவுருக்களைத் தனிப்பயனாக்க விருப்பங்களையும் அமைக்கலாம் `max_tokens` முகவர் பயன்படுத்தும் `tools` அந்த முகவர் அழைக்கக்கூடிய, மேலும் `model` முகவருக்காகப் பயன்படுத்தப்படும்

பயனரின் பணியை முடிக்கச் சில குறிப்பிட்ட மாதிரிகள் அல்லது கருவிகள் தேவைப்படும் சூழல்களில் இது பயனுள்ளதாக இருக்கும்.

**கருவிகள்**

முகவரை வரையறுக்கும்போதே கருவிகளை வரையறுக்கலாம்:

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

மேலும் முகவரை இயக்கும்போதும் வரையறுக்கலாம்:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**முகவர் அமர்வுகள்**

பயன்படுத்தவும் `agent.create_session()` ஒவ்வொரு இயக்கத்திற்கும் அதே அமர்வை வழங்கி,
திரைகளுக்கிடையிலான உரையாடல் நிலையைத் தக்கவைக்கவும். அமர்வு இல்லாமல் இயக்கினால், பின்னர் நடைபெறும் இயக்கத்துடன் சூழல் பகிரப்படாது
.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

பின்னர் பயன்படுத்துவதற்காக அமர்வை வரிசைப்படுத்திச் சேமிக்கலாம்:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**முகவர் மிடில்வேர்**

பயனரின் பணிகளை முடிக்க முகவர்கள் கருவிகளுடனும் LLM-களுடனும் தொடர்புகொள்கின்றன. சில சூழல்களில், இந்தத் தொடர்புகளுக்கு இடையே செயல்களைச் செயல்படுத்தவோ கண்காணிக்கவோ விரும்பலாம். முகவர் மிடில்வேர் இதைச் செய்ய உதவுவது:

*செயல்பாட்டு மிடில்வேர்*

முகவருக்கும் அது அழைக்கவிருக்கும் செயல்பாட்டுக் கருவிக்கும் இடையில் ஒரு செயலைச் செயல்படுத்த இந்த மிடில்வேர் உதவுகிறது./செயல்பாட்டு அழைப்பைப் பதிவு செய்ய விரும்பும் சூழலில் இதைப் பயன்படுத்தலாம்.

கீழே உள்ள குறியீட்டில் `next` அடுத்த மிடில்வேரையா அல்லது உண்மையான செயல்பாட்டையா அழைக்க வேண்டும் என்பதை வரையறுக்கிறது.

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

*அரட்டை மிடில்வேர்*

முகவருக்கும் LLM-க்கான கோரிக்கைகளுக்கும் இடையில் ஒரு செயலைச் செயல்படுத்தவோ பதிவு செய்யவோ இந்த மிடில்வேர் உதவுகிறது.

இதில் பின்வருவது போன்ற முக்கியமான தகவல்கள் அடங்கும் `messages` AI சேவைக்கு அனுப்பப்படும்.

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

**முகவர் நினைவகம்**

இதில் விவரிக்கப்பட்டுள்ளபடி `Agentic Memory` பாடத்தில், வெவ்வேறு சூழல்களில் முகவர் செயல்படுவதற்கு நினைவகம் முக்கியமான கூறாகும். MAF பல்வேறு வகையான நினைவகங்களை வழங்குகிறது:

*நினைவகத்திலுள்ள சேமிப்பு*

இது பயன்பாடு இயங்கும்போது அமர்வுகளில் சேமிக்கப்படும் நினைவகமாகும்.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*நிரந்தரச் செய்திகள்*

வெவ்வேறு அமர்வுகளுக்கிடையிலான உரையாடல் வரலாற்றைச் சேமிக்க இந்த நினைவகம் பயன்படுகிறது. இது பின்வருவதைப் பயன்படுத்தி வரையறுக்கப்படுகிறது `chat_message_store_factory` :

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

*இயங்குநிலை நினைவகம்*

முகவர்களை இயக்குவதற்கு முன் இந்த நினைவகம் சூழலுடன் சேர்க்கப்படுகிறது. இந்த நினைவகங்களை mem0 போன்ற வெளிப்புறச் சேவைகளில் சேமிக்கலாம்:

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

**முகவர் கண்காணிப்புத்திறன்**

நம்பகமான, பராமரிக்கக்கூடிய முகவர் சார்ந்த அமைப்புகளை உருவாக்கக் கண்காணிப்புத்திறன் முக்கியமானது. சிறந்த கண்காணிப்புத்திறனுக்கான தடமறிதலையும் அளவீடுகளையும் வழங்க, MAF OpenTelemetry-ஐ ஒருங்கிணைக்கிறது.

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

### பணிப்பாய்வுகள்

ஒரு பணியை முடிக்க முன்வரையறுக்கப்பட்ட படிகளையும், அந்தப் படிகளில் கூறுகளாகச் செயல்படும் AI முகவர்களையும் MAF பணிப்பாய்வுகளாக வழங்குகிறது.

செயலோட்டத்தைச் சிறப்பாகக் கட்டுப்படுத்த உதவும் பல்வேறு கூறுகளால் பணிப்பாய்வுகள் உருவாக்கப்படுகின்றன. பணிப்பாய்வுகள் மேலும் பின்வருவனவற்றையும் சாத்தியமாக்குகின்றன **பல-முகவர் ஒருங்கிணைப்பு** மற்றும் **சோதனைச் சாவடிகளை உருவாக்குதல்** பணிப்பாய்வு நிலைகளைச் சேமிக்க.

பணிப்பாய்வின் முக்கியக் கூறுகள்:

**செயலாக்கிகள்**

செயலாக்கிகள் உள்ளீட்டுச் செய்திகளைப் பெற்று, ஒதுக்கப்பட்ட பணிகளைச் செய்து, பின்னர் வெளியீட்டுச் செய்தியை உருவாக்குகின்றன. இதன் மூலம் பெரிய பணியை முடிப்பதற்கான பணிப்பாய்வு முன்னேறுகிறது. செயலாக்கிகள் AI முகவராகவோ தனிப்பயன் தர்க்கமாகவோ இருக்கலாம்.

**விளிம்புகள்**

பணிப்பாய்வில் செய்திகளின் ஓட்டத்தை வரையறுக்க விளிம்புகள் பயன்படுகின்றன. அவை பின்வருமாறு இருக்கலாம்:

*நேரடி விளிம்புகள்* - செயலாக்கிகளுக்கிடையிலான எளிய ஒன்றுக்கு ஒன்று இணைப்புகள்:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*நிபந்தனை விளிம்புகள்* - குறிப்பிட்ட நிபந்தனை நிறைவேறிய பிறகு செயல்படுத்தப்படும். எடுத்துக்காட்டாக, ஹோட்டல் அறைகள் கிடைக்காதபோது, ஒரு செயலாக்கி வேறு விருப்பங்களைப் பரிந்துரைக்கலாம்.

*Switch-case விளிம்புகள்* - வரையறுக்கப்பட்ட நிபந்தனைகளின் அடிப்படையில் செய்திகளை வெவ்வேறு செயலாக்கிகளுக்கு அனுப்பும். எடுத்துக்காட்டாக, பயண வாடிக்கையாளருக்கு முன்னுரிமை அணுகல் இருந்தால், அவர்களின் பணிகள் வேறொரு பணிப்பாய்வின் மூலம் கையாளப்படும்.

*ஒன்றிலிருந்து பலவற்றுக்கு அனுப்பும் விளிம்புகள்* - ஒரு செய்தியைப் பல இலக்குகளுக்கு அனுப்பும்.

*பலவற்றிலிருந்து ஒன்றுக்கு அனுப்பும் விளிம்புகள்* - வெவ்வேறு செயலாக்கிகளிடமிருந்து பல செய்திகளைச் சேகரித்து, ஒரே இலக்குக்கு அனுப்பும்.

**நிகழ்வுகள்**

பணிப்பாய்வுகளைச் சிறப்பாகக் கண்காணிக்க, அவற்றின் இயக்கத்திற்கான உள்ளமைந்த நிகழ்வுகளை MAF வழங்குகிறது. அவற்றில் சில:

- `WorkflowStartedEvent`  - பணிப்பாய்வு இயக்கம் தொடங்குகிறது
- `WorkflowOutputEvent` - பணிப்பாய்வு வெளியீட்டை உருவாக்குகிறது
- `WorkflowErrorEvent` - பணிப்பாய்வில் பிழை ஏற்படுகிறது
- `ExecutorInvokeEvent`  - செயலாக்கி செயலாக்கத்தைத் தொடங்குகிறது
- `ExecutorCompleteEvent`  - செயலாக்கி செயலாக்கத்தை முடிக்கிறது
- `RequestInfoEvent` - ஒரு கோரிக்கை அனுப்பப்படுகிறது

## மேம்பட்ட MAF வடிவங்கள்

மேலுள்ள பகுதிகள் Microsoft Agent Framework-இன் முக்கியக் கருத்துகளை விளக்குகின்றன. மேலும் சிக்கலான முகவர்களை உருவாக்கும்போது, பின்வரும் மேம்பட்ட வடிவங்களைக் கருத்தில் கொள்ளுங்கள்:

- **மிடில்வேர் சேர்க்கை**: பல மிடில்வேர் கையாளிகளைத் தொடராக இணைக்கவும் (பதிவுசெய்தல், அங்கீகாரம், அழைப்பு வரம்பு விதித்தல்) முகவரின் நடத்தையை நுணுக்கமாகக் கட்டுப்படுத்த செயல்பாட்டு மற்றும் அரட்டை மிடில்வேரைப் பயன்படுத்தி.
- **பணிப்பாய்வு சோதனைச் சாவடிகள்**: நீண்ட நேரம் இயங்கும் முகவர் செயல்முறைகளைச் சேமித்து மீண்டும் தொடங்க, பணிப்பாய்வு நிகழ்வுகளையும் வரிசைப்படுத்துதலையும் பயன்படுத்தவும்.
- **இயங்குநிலை கருவித் தேர்வு**: ஒவ்வொரு வினவலுக்கும் தொடர்புடைய கருவிகளை மட்டுமே வழங்க, கருவி விளக்கங்களின் மீதான RAG-ஐ MAF-இன் கருவிப் பதிவுடன் இணைக்கவும்.
- **பல-முகவர் பணிமாற்றம்**: சிறப்புப் பணிகளில் நிபுணத்துவம் பெற்ற முகவர்களுக்கிடையிலான பணிமாற்றங்களை ஒருங்கிணைக்க, பணிப்பாய்வு விளிம்புகளையும் நிபந்தனை வழிமாற்றத்தையும் பயன்படுத்தவும்.

## LangChain முகவர்களை ஹோஸ்ட் செய்தல் / Microsoft Foundry-இல் LangGraph முகவர்களை ஹோஸ்ட் செய்தல்

Microsoft Agent Framework **framework-களுடன் இயங்கக்கூடியது** — MAF-இல் எழுதப்பட்ட முகவர்களுக்கு மட்டும் நீங்கள் கட்டுப்படுத்தப்படவில்லை. ஏற்கெனவே இதைப் பயன்படுத்தி ஒரு முகவரை உருவாக்கியிருந்தால் **LangChain** அல்லது **LangGraph**, அதை ஒரு **Microsoft Foundry-இல் ஹோஸ்ட் செய்யப்பட்ட முகவராக** இயக்கலாம்; இதனால் Foundry இயக்கச்சூழல், அமர்வுகள், அளவிடுதல், அடையாளம் மற்றும் நெறிமுறை endpoint-களை நிர்வகிக்கும்; அதேவேளை உங்கள் முகவர் தர்க்கம் LangGraph-இல் இருக்கும்.

இதைப் பயன்படுத்திச் செய்யலாம் `langchain_azure_ai.agents.hosting` தொகுக்கப்பட்ட LangGraph வரைபடத்தை, Foundry-இல் ஹோஸ்ட் செய்யப்பட்ட முகவர்கள் பயன்படுத்தும் அதே நெறிமுறைகள் வழியாக வழங்கும் package.

**1. ஹோஸ்டிங் கூடுதல் தொகுப்பை நிறுவவும்:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

இந்த `hosting` கூடுதல் தொகுப்பு Foundry நெறிமுறை நூலகங்களை நிறுவுகிறது: `azure-ai-agentserver-responses` (OpenAI-உடன் இணக்கமான `/responses` endpoint) மற்றும் `azure-ai-agentserver-invocations` (பொதுவான `/invocations` endpoint).

**2. ஹோஸ்டிங் நெறிமுறையைத் தேர்ந்தெடுக்கவும்:**

| நெறிமுறை | ஹோஸ்ட் வகுப்பு | Endpoint | எப்போது பயன்படுத்துவது |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | உரையாடல் முகவர்களுக்குப் பரிந்துரைக்கப்படும் இயல்புநிலைத் தேர்வான OpenAI-உடன் இணக்கமான அரட்டை, ஸ்ட்ரீமிங், பதில் வரலாறு மற்றும் உரையாடல் தொடர் வசதிகள் தேவைப்படும்போது. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | தனிப்பயன் JSON வடிவம், webhook-பாணி endpoint அல்லது உரையாடல் சாராத செயலாக்கம் தேவைப்படும்போது. |

ஏனெனில் **Foundry-இல் முகவர் பாணி மேம்பாட்டிற்கான முதன்மை API Responses API ஆகும்**, தொடங்குங்கள் `ResponsesHostServer` பெரும்பாலான முகவர்களுக்கு.

**3. சூழல் மாறிகளை உள்ளமைக்கவும்** (`az login` முதலில்; அப்போதுதான் `DefaultAzureCredential` அங்கீகரிக்க முடியும்):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

முகவர் பின்னர் Foundry-இல் ஹோஸ்ட் செய்யப்பட்ட முகவராக இயங்கும்போது, தளம் இதை வழங்கும் `FOUNDRY_PROJECT_ENDPOINT` தானாகவே.

**4. Responses நெறிமுறை வழியாக LangGraph முகவரை வழங்கவும்:**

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

உள்ளூரில் இதை இயக்கவும் `python main.py`; பின்னர் இதற்கு Responses கோரிக்கையை அனுப்பவும் `http://localhost:8088/responses`.

**முக்கியச் செயல்பாடுகள்:**

- **உரையாடல்கள்**: வாடிக்கையாளர்கள் பின்வருவதை வழங்கி உரையாடலைத் தொடரலாம் `previous_response_id` அல்லது ஒரு `conversation` ID-ஐ. உங்கள் வரைபடம் LangGraph checkpointer-உடன் தொகுக்கப்பட்டிருந்தால், Foundry உரையாடல் நிலையை அந்தச் சோதனைச்சாவியுடன் இணைக்கும் (உற்பத்திச் சூழலில் நீடித்த checkpointer-ஐப் பயன்படுத்தவும்; `MemorySaver` உள்ளூர் சோதனைக்கு ஏற்றது).
- **மனிதர் பங்கேற்பு**: உங்கள் வரைபடம் LangGraph-ஐப் பயன்படுத்தினால் `interrupt()`, `ResponsesHostServer` நிலுவையிலுள்ள இடைநிறுத்தத்தை Responses `function_call` / `mcp_approval_request` உருப்படியாக வழங்கும்; வாடிக்கையாளர்கள் பொருந்தும் ஒன்றைக் கொண்டு மீண்டும் தொடர்வார்கள் `function_call_output` / `mcp_approval_response`.
- **Foundry-க்கு வரிசைப்படுத்தவும்**: இந்த உள்ளூர் `ResponsesHostServer` எடுத்துக்காட்டு மட்டும் Foundry வரிசைப்படுத்தல் வார்ப்புருவாகாது. உண்மையான வரிசைப்படுத்தலுக்கு, தற்போதைய வழிமுறையைப் பின்பற்றவும் [ஹோஸ்ட் செய்யப்பட்ட முகவருக்கான விரைவுத் தொடக்க வழிகாட்டி](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent); அதன் LangChain/LangGraph வழியைத் தேர்ந்தெடுத்து, பராமரிக்கப்படும் [Foundry-இல் ஹோஸ்ட் செய்யப்பட்ட முகவர் எடுத்துக்காட்டைப் பயன்படுத்தவும்](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). வரிசைப்படுத்தலுக்கு **Foundry Project Manager** பங்கு மற்றும் திட்டத்துக்கான கூடுதல் முன்நிபந்தனைகள் தேவைப்படும்; வளங்களை ஒதுக்குவதற்கு முன் வார்ப்புருவை மதிப்பாய்வு செய்யவும்.

இந்த எடுத்துக்காட்டின் இயக்கக்கூடிய உள்ளூர் பதிப்பு [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) இல் உள்ளது. Invocations நெறிமுறை, தனிப்பயன் கோரிக்கை ஸ்கீமாக்கள் மற்றும் சிக்கல் தீர்த்தல் உள்ளிட்ட LangGraph ஹோஸ்டிங் வழிகாட்டியை முழுமையாகப் பார்க்க, [Foundry ஹோஸ்ட் செய்யப்பட்ட ஏஜென்ட்களாக LangGraph ஏஜென்ட்களை ஹோஸ்ட் செய்தல்](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) என்பதைப் பார்க்கவும்.

## குறியீட்டு மாதிரிகள் 

Microsoft Agent Framework-க்கான குறியீட்டு மாதிரிகள் இந்தக் களஞ்சியத்தில் `xx-python-agent-framework` மற்றும் `xx-dotnet-agent-framework` கோப்புகளின் கீழ் கிடைக்கின்றன.

## Microsoft Agent Framework குறித்து மேலும் கேள்விகள் உள்ளனவா?

மற்ற கற்றலாளர்களைச் சந்திக்கவும், அலுவலக நேரங்களில் கலந்துகொள்ளவும், உங்கள் AI Agents கேள்விகளுக்கான பதில்களைப் பெறவும் [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) இல் இணையுங்கள்.
## முந்தைய பாடம்

[AI ஏஜென்ட்களுக்கான நினைவகம்](../13-agent-memory/README.md)

## அடுத்த பாடம்

[கணினிப் பயன்பாட்டு ஏஜென்ட்களை உருவாக்குதல் (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->