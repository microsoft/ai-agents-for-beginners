# Microsoft Agent Framework-ஐ ஆராய்தல்

![Agent Framework](../../../translated_images/ta/lesson-14-thumbnail.90df0065b9d234ee.webp)

### அறிமுகம்

இந்தப் பாடத்தில் உள்ளடக்கப்படுபவை:

- Microsoft Agent Framework-ஐப் புரிந்துகொள்ளுதல்: முக்கிய அம்சங்களும் மதிப்பும்  
- Microsoft Agent Framework-இன் முக்கியக் கருத்துகளை ஆராய்தல்
- மேம்பட்ட MAF வடிவங்கள்: பணிப்பாய்வுகள், மிடில்வேர் மற்றும் நினைவகம்

## கற்றல் இலக்குகள்

இந்தப் பாடத்தை முடித்த பிறகு, பின்வருவனவற்றைச் செய்ய உங்களுக்குத் தெரிந்திருக்கும்:

- Microsoft Agent Framework-ஐப் பயன்படுத்தி உற்பத்திக்குத் தயாரான AI முகவர்களை உருவாக்குதல்
- உங்கள் முகவர் சார்ந்த பயன்பாட்டு நிலைகளுக்கு Microsoft Agent Framework-இன் முக்கிய அம்சங்களைப் பயன்படுத்துதல்
- பணிப்பாய்வுகள், மிடில்வேர் மற்றும் கண்காணிப்புத்திறன் உள்ளிட்ட மேம்பட்ட வடிவங்களைப் பயன்படுத்துதல்

## குறியீட்டு எடுத்துக்காட்டுகள் 

இதற்கான குறியீட்டு எடுத்துக்காட்டுகள் [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) இந்தக் களஞ்சியத்தில் `xx-python-agent-framework` மற்றும் `xx-dotnet-agent-framework` கோப்புகளின் கீழ் காணலாம்.

## Microsoft Agent Framework-ஐப் புரிந்துகொள்ளுதல்

![Framework அறிமுகம்](../../../translated_images/ta/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) என்பது AI முகவர்களை உருவாக்குவதற்கான Microsoft-இன் ஒருங்கிணைந்த கட்டமைப்பாகும். உற்பத்தி மற்றும் ஆராய்ச்சி சூழல்களில் காணப்படும் பல்வகை முகவர் சார்ந்த பயன்பாட்டு நிலைகளை இது நெகிழ்வாகக் கையாள்கிறது. அவற்றில்:

- **தொடர் முகவர் ஒருங்கிணைப்பு** படிப்படியான பணிப்பாய்வுகள் தேவைப்படும் சூழல்களில்.
- **ஒரேநேர ஒருங்கிணைப்பு** முகவர்கள் ஒரே நேரத்தில் பணிகளை முடிக்க வேண்டிய சூழல்களில்.
- **குழு உரையாடல் ஒருங்கிணைப்பு** ஒரே பணியில் முகவர்கள் ஒன்றிணைந்து செயல்படக்கூடிய சூழல்களில்.
- **ஒப்படைப்பு ஒருங்கிணைப்பு** துணைப் பணிகள் முடிவடையும்போது முகவர்கள் பணியை ஒருவரிடமிருந்து மற்றொருவருக்கு ஒப்படைக்கும் சூழல்களில்.
- **காந்த ஈர்ப்பு ஒருங்கிணைப்பு** ஒரு மேலாளர் முகவர் பணிப் பட்டியலை உருவாக்கி மாற்றி, பணியை முடிக்க துணை முகவர்களின் ஒருங்கிணைப்பைக் கையாளும் சூழல்களில்.

AI முகவர்களை உற்பத்திச் சூழலில் வழங்குவதற்காக, MAF பின்வரும் அம்சங்களையும் கொண்டுள்ளது:

- **கண்காணிப்புத்திறன்** OpenTelemetry-ஐப் பயன்படுத்தி, கருவி அழைப்புகள், ஒருங்கிணைப்புப் படிகள், பகுத்தறிவுச் செயலோட்டங்கள் மற்றும் Microsoft Foundry டாஷ்போர்டுகள் வழியாகச் செயல்திறன் கண்காணிப்பு உள்ளிட்ட AI முகவரின் ஒவ்வொரு செயலையும் கண்காணித்தல்.
- **பாதுகாப்பு** பங்கு அடிப்படையிலான அணுகல், தனிப்பட்ட தரவைக் கையாளுதல் மற்றும் உள்ளமைக்கப்பட்ட உள்ளடக்கப் பாதுகாப்பு போன்ற பாதுகாப்புக் கட்டுப்பாடுகளைக் கொண்ட Microsoft Foundry-இல் முகவர்களை நேரடியாக ஹோஸ்ட் செய்வதன் மூலம்.
- **நீடித்த செயல்பாடு** முகவர் இழைகளும் பணிப்பாய்வுகளும் இடைநிறுத்தப்பட்டு, மீண்டும் தொடங்கி, பிழைகளிலிருந்து மீளக்கூடும்; இதனால் நீண்ட நேரம் இயங்கும் செயல்முறைகள் சாத்தியமாகின்றன.
- **கட்டுப்பாடு** மனித ஒப்புதல் தேவைப்படுவதாகப் பணிகளைக் குறிக்கும், செயல்முறையின் நடுவே மனிதர் ஈடுபடும் பணிப்பாய்வுகள் ஆதரிக்கப்படுவதால்.

Microsoft Agent Framework இயங்குதன்மையிலும் கவனம் செலுத்துகிறது:

- **கிளவுட் சார்பற்றதாக இருப்பதன் மூலம்** - முகவர்கள் கண்டெய்னர்களிலும், உள்நிலைச் சேவையகங்களிலும், பல்வேறு கிளவுட்களிலும் இயங்கலாம்.
- **வழங்குநர் சார்பற்றதாக இருப்பதன் மூலம்** - Azure OpenAI, OpenAI உள்ளிட்ட உங்களுக்கு விருப்பமான SDK மூலம் முகவர்களை உருவாக்கலாம்.
- **திறந்த தரநிலைகளை ஒருங்கிணைப்பதன் மூலம்** - முகவர்கள் Agent-to-Agent போன்ற நெறிமுறைகளைப் பயன்படுத்தலாம்(A2A) மற்றும் Model Context Protocol (MCP) ஆகியவற்றின் மூலம் பிற முகவர்களையும் கருவிகளையும் கண்டறிந்து பயன்படுத்தலாம்.
- **செருகுநிரல்களும் இணைப்பிகளும்** - Microsoft Fabric, SharePoint, Pinecone மற்றும் Qdrant போன்ற தரவு மற்றும் நினைவகச் சேவைகளுடன் இணைப்புகளை ஏற்படுத்தலாம்.

Microsoft Agent Framework-இன் சில முக்கியக் கருத்துகளில் இந்த அம்சங்கள் எவ்வாறு பயன்படுத்தப்படுகின்றன என்பதைப் பார்ப்போம்.

உங்கள் Microsoft Agent Framework குறியீட்டை உள்ளூரில் இயக்கலாம், ஹோஸ்ட் செய்யப்பட்ட முகவராக Microsoft Foundry-இல் நிலைநிறுத்தலாம் அல்லது Foundry prompt agent-உடன் இணைக்கலாம். Prompt agent-ஐப் பயன்படுத்தும்போது, அந்த முகவரின் ஒருங்கிணைப்பை Foundry இயக்குகிறது; ஹோஸ்ட் செய்யப்பட்ட முகவரை நிலைநிறுத்தும்போது, Foundry ஹோஸ்டிங்கை நிர்வகிக்க, உங்கள் குறியீடு ஒருங்கிணைப்பைக் கட்டுப்படுத்துகிறது. வேறுபாட்டைப் புரிந்துகொள்ள, [பாடம் 02-இல் Microsoft முகவர் வகைகள் பற்றிய சுருக்கத்தைப் பாருங்கள்](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) உங்கள் கட்டமைப்புத் தேர்வை, இயக்க நேரம் மற்றும் ஹோஸ்டிங் தேர்வுகளிலிருந்து தனித்துப் புரிந்துகொள்ள.

## Microsoft Agent Framework-இன் முக்கியக் கருத்துகள்

### முகவர்கள்

![Agent Framework](../../../translated_images/ta/agent-components.410a06daf87b4fef.webp)

**முகவர்களை உருவாக்குதல்**

ஊகச் சேவையை வரையறுப்பதன் மூலம் முகவர் உருவாக்கம் செய்யப்படுகிறது (LLM வழங்குநர்), ஒரு
AI முகவர் பின்பற்ற வேண்டிய வழிமுறைகளின் தொகுப்பு மற்றும் ஒதுக்கப்பட்ட `name`.
பாடத்திற்கான சார்புகளை நிறுவி, உங்கள் Microsoft Foundry திட்டத்தை உள்ளமைக்கவும்
ஐப் பயன்படுத்தி [பாடத்திற்கான அமைவு வழிகாட்டி](../00-course-setup/README.md) இயக்குவதற்கு முன்
இந்த எடுத்துக்காட்டுகளை.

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

தனித்த Azure OpenAI endpoint-க்கு, இதைப் பாருங்கள்: [பாடம் 2 Azure OpenAI எடுத்துக்காட்டு](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework-இல் இரண்டு OpenAI கிளையன்ட்களும் உள்ளன. அவற்றுக்கிடையிலான வேறுபாடு, அவை அழைக்கும்
API ஆகும்:

• **`OpenAIChatClient`**: Responses API-ஐப் பயன்படுத்துகிறது; முகவர்கள் மற்றும் கருவிகளுக்காக இந்தப் பாடத்தில் பயன்படுத்தப்படும் புதிய API இதுவாகும்.

• **`OpenAIChatCompletionClient`**: Chat Completions API-ஐப் பயன்படுத்துகிறது; ஏற்கெனவே உள்ள பல செயலிகள் இன்னும் பயன்படுத்தும் பழைய “செய்திகளை அனுப்பு, பதிலைப் பெறு” API இதுவாகும்.

இந்தப் பாடத்தில், இரண்டு கிளையன்ட்களும் Microsoft Foundry-இல் உள்ள மாதிரி நிலைநிறுத்தலுடன் இணைகின்றன. அவற்றுக்கு நீங்கள் வழங்குவது
அவற்றை `azure_endpoint` மற்றும் `credential`, இவற்றைப் பயன்படுத்தி `AZURE_OPENAI_ENDPOINT` மற்றும்
`AZURE_OPENAI_DEPLOYMENT` இவற்றின் மதிப்புகளை [பாடத்திற்கான அமைவு வழிகாட்டி](../00-course-setup/README.md):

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

எதைத் தேர்வுசெய்வது என்று தெரியாவிட்டால், இதைத் தேர்ந்தெடுக்கவும் `OpenAIChatClient`. `model` மதிப்பு என்பது
உங்கள் Foundry நிலைநிறுத்தலின் பெயர்; எனவே அது
[Foundry மாதிரி ஓய்வுபெறும் அட்டவணையைப்](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
பின்பற்றும்; OpenAI-இன் அட்டவணையை அல்ல.

OpenAI-உடன் இணக்கமான Chat Completions endpoint-க்கு, அதன் base URL மற்றும் மாதிரியைக் குறிப்பிடவும்.
இந்த [MiniMax](https://platform.minimaxi.com/) எடுத்துக்காட்டிற்கும் இது தேவைப்படுகிறது `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A நெறிமுறையைப் பயன்படுத்தும் தொலைநிலை முகவர்களுக்கு, இதைப் பாருங்கள்: [பாடம் 11 A2A எடுத்துக்காட்டு](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**முகவர்களை இயக்குதல்**

பயன்படுத்தவும் `agent.run()` முழுமையான பதிலைப் பெற. புதுப்பிப்புகள் வந்தவுடன் அவற்றைப் பெற,
இதன் வழியாகச் சுழலவும் `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ஒவ்வொரு முகவர் இயக்கத்திலும், பின்வருவன போன்ற அளவுருக்களைத் தனிப்பயனாக்கும் விருப்பங்களும் இருக்கலாம்: `max_tokens` முகவர் பயன்படுத்தும் `tools` அந்த முகவர் அழைக்கக்கூடிய `model` மற்றும் முகவருக்குப் பயன்படுத்தப்படும்

பயனரின் பணியை முடிக்கக் குறிப்பிட்ட மாதிரிகள் அல்லது கருவிகள் தேவைப்படும் சூழல்களில் இது பயனுள்ளதாக இருக்கும்.

**கருவிகள்**

முகவரை வரையறுக்கும் போதே கருவிகளை வரையறுக்கலாம்:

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

அதேபோல் முகவரை இயக்கும்போதும் வரையறுக்கலாம்:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**முகவர் அமர்வுகள்**

பயன்படுத்தவும் `agent.create_session()` ஒவ்வொரு இயக்கத்திற்கும் அதே அமர்வை வழங்கி,
உரையாடல் நிலையைத் தொடர்ச்சியான சுற்றுகளிலும் பராமரிக்கவும். அமர்வு இல்லாமல் இயக்கினால், அதன் சூழல்
பின்னர் நடைபெறும் இயக்கத்துடன் பகிரப்படாது.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

பின்னர் பயன்படுத்துவதற்காக அமர்வைத் தொடர் வடிவமாக்கி சேமிக்கலாம்:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**முகவர் மிடில்வேர்**

பயனரின் பணிகளை முடிக்க முகவர்கள் கருவிகளுடனும் LLM-களுடனும் தொடர்புகொள்கிறார்கள். சில சூழல்களில், இந்தத் தொடர்புகளுக்கு இடையில் செயல்படுத்தவோ கண்காணிக்கவோ விரும்பலாம். முகவர் மிடில்வேர் இதைச் செய்ய உதவுகிறது:

*செயல்பாட்டு மிடில்வேர்*

இந்த மிடில்வேர், முகவருக்கும் அது அழைக்கவிருக்கும் செயல்பாட்டுக் கருவிக்கும் இடையில் ஒரு செயலைச் செயல்படுத்த அனுமதிக்கிறது. செயல்பாட்டு அழைப்பைப் பதிவு செய்ய விரும்புவது இதற்கான எடுத்துக்காட்டு./செயல்பாட்டு அழைப்பைப் பதிவு செய்ய விரும்பும் சூழலில் இதைப் பயன்படுத்தலாம்.

கீழேயுள்ள குறியீட்டில் `next` அடுத்து வரும் மிடில்வேரையா அல்லது உண்மையான செயல்பாட்டையா அழைக்க வேண்டும் என்பதை வரையறுக்கிறது.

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

இந்த மிடில்வேர், முகவருக்கும் LLM-க்கான கோரிக்கைகளுக்கும் இடையில் ஒரு செயலைச் செயல்படுத்தவோ பதிவு செய்யவோ அனுமதிக்கிறது.

இதில் முக்கியமான தகவல்கள் உள்ளன; உதாரணமாக, `messages` AI சேவைக்கு அனுப்பப்படும்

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

இல் [முகவர் நினைவகம் பாடத்தில்](../13-agent-memory/README.md)நினைவகம் ஏன் முக்கியம் என்பதைப் பார்த்தீர்கள்:
நீங்கள் சொன்னவற்றை முகவர் நினைவில் வைத்துக்கொள்ள இது உதவுவதால், ஒரே விஷயத்தை மீண்டும் சொல்ல வேண்டியதில்லை.
Microsoft Agent Framework நினைவகத்திற்கான மூன்று அடிப்படை அம்சங்களை வழங்குகிறது; ஒவ்வொன்றும்
முந்தையதன் மேல் கட்டமைக்கப்படுகிறது. மூன்றையும் ஒரே நேரத்தில் பயன்படுத்தத் தேவையில்லை. அமர்வுகளுடன் தொடங்கி,
உங்கள் முகவருக்குத் தேவையானபோது மற்றவற்றைச் சேர்க்கவும்.

*அமர்வுகளுடன் குறுகியகால நினைவகம்*

ஒரு **அமர்வு** ஒரு உரையாடலின் வரலாற்றை வைத்திருக்கும். நீங்கள் பேசும்போது முகவர் பயன்படுத்தும் குறிப்பேடாக இதைக்
கருதலாம். மேலே உள்ள முகவர் அமர்வுகள் பகுதியில் அமர்வுகளைப் பார்த்தீர்கள்:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

தனியாக எதையும் அமைக்கத் தேவையில்லை. Agent Framework அமர்வில் செய்திகளை உங்களுக்காக
உள்ளமைக்கப்பட்ட **வரலாற்று வழங்குநரைப்** (பயன்படுத்தி, செய்திகளை ஏற்றி சேமிக்கும் ஒரு கூறான)
எனப்படும் `InMemoryHistoryProvider`மூலம் வைத்திருக்கிறது. இந்தக் குறிப்பேடு உங்கள் நிரல் இயங்கும் வரை மட்டுமே இருக்கும்.

*உரையாடலைப் பின்னர் சேமித்தல்*

உங்கள் செயலி மீண்டும் தொடங்கிய பிறகும் உரையாடலைத் தொடர, அமர்வைச் சேமித்து மீண்டும் ஏற்றவும்.
`to_dict()` அமர்வை, அதன் வரலாறு உட்பட, JSON ஆகச் சேமிக்கக்கூடிய எளிய தரவாக மாற்றுகிறது:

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

மீட்டெடுக்கப்பட்ட அமர்வில் முந்தைய செய்திகள் இன்னும் இருப்பதால், முகவர் “லிஸ்பன்” என்று பதிலளிக்க முடியும்.
உண்மையான செயலியில், உள்ளூர் கோப்பில் சேமிப்பதற்குப் பதிலாக, ஒவ்வொரு பயனருக்கும் ஒரு சேமிக்கப்பட்ட அமர்வைத் தரவுத்தளத்தில் வைத்திருப்பது வழக்கம்.
உள்ளூர் கோப்பில் அல்ல.

*சூழல் வழங்குநர்களுடன் நீண்டகால நினைவகம்*

சில நேரங்களில், ஒரு முகவர் ஒரு உண்மையை *வெவ்வேறு* உரையாடல்களிலும் நினைவில் வைத்திருக்க வேண்டும்; உதாரணமாக, ஒரு
பயணியின் விருப்பமான இருக்கை. இதை **சூழல் வழங்குநர்** கையாளுகிறது. இது ஒரு சிறிய வகுப்பு; இதில்
ஒவ்வொரு இயக்கத்தின்போதும் Agent Framework அழைக்கும் இரண்டு ஹூக்குகள் உள்ளன:

• **`before_run`**: மாதிரி அழைக்கப்படுவதற்கு முன் இயங்கும். “இந்தப் பயணி ஜன்னலோர இருக்கையை விரும்புகிறார்” போன்ற, முகவர் நினைவில் கொள்ள வேண்டியவற்றைச் சேர்க்க இதைப் பயன்படுத்தவும்.

• **`after_run`**: மாதிரி பதிலளித்த பிறகு இயங்கும். நினைவில் வைத்துக்கொள்ளத் தகுந்த புதிய உண்மைகளைக் கண்டறிய இதைப் பயன்படுத்தவும்.

ஒரு வகையான விருப்பத்தை நினைவில் கொள்ளும் சிறிய வழங்குநர் இதோ:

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

இதைப் பயன்படுத்த, வழங்குநரை இதனுடன் இணைக்கவும் `as_agent()` நீங்கள் உருவாக்கிய அதே `client` இந்தப் பாடத்தின்
தொடக்கத்தில்:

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

இரண்டாவது இயக்கம் புதிய அமர்வில் தொடங்குகிறது; எனவே முதல் உரையாடலை அதனால் காண முடியாது. இருப்பினும்
முகவர் ஜன்னலோர இருக்கையைப் பரிந்துரைக்கிறது, ஏனெனில் `before_run` சேமிக்கப்பட்ட விருப்பத்தைச் சேர்த்தது
அதன் வழிமுறைகளில். அமர்வுகளும் முன்புபோலவே செயல்படும்: உங்கள் சொந்த வழங்குநரை வழங்காவிட்டால், Agent Framework தானாகவே அதன்
உள்ளமைக்கப்பட்ட வரலாற்று வழங்குநரைச் சேர்க்கிறது.

இந்த எடுத்துக்காட்டு எல்லாப் பயனர்களின் விருப்பங்களையும் நினைவகத்தில் வைத்திருக்கிறது; கற்றலுக்காக இது போதுமானது.
உண்மையான செயலியில், அவற்றை ஒவ்வொரு பயனருக்கும் தனித்தனியாகத் தரவுத்தளத்தில் சேமிப்பீர்கள். தயாராக உள்ள நினைவகச் சேவைகளையும் இதேபோல் இணைக்கலாம்.
உதாரணமாக, விருப்பத் தேர்வாகக் கிடைக்கும் `agent-framework-mem0` தொகுப்பு (முன்வெளியீட்டுப் பதிப்பு
இந்த ஆவணம் எழுதப்பட்ட நேரத்தில்) வழங்குகிறது `Mem0ContextProvider`, இது நினைவகங்களை இதில் சேமிக்கிறது
[Mem0](../13-agent-memory/README.md#mem0).

**முகவர் கண்காணிப்புத்திறன்**

நம்பகமான, பராமரிக்கக்கூடிய முகவர் சார்ந்த அமைப்புகளை உருவாக்கக் கண்காணிப்புத்திறன் முக்கியமானது. சிறந்த கண்காணிப்புத்திறனுக்கான தடமறிதலையும் அளவீடுகளையும் வழங்க MAF, OpenTelemetry-உடன் ஒருங்கிணைகிறது.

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

MAF, ஒரு பணியை முடிப்பதற்கான முன்வரையறுக்கப்பட்ட படிகளைக் கொண்ட பணிப்பாய்வுகளை வழங்குகிறது; அந்தப் படிகளில் AI முகவர்களும் கூறுகளாக இடம்பெறலாம்.

செயலோட்டத்தைச் சிறப்பாகக் கட்டுப்படுத்த உதவும் பல்வேறு கூறுகளால் பணிப்பாய்வுகள் உருவாக்கப்படுகின்றன. பணிப்பாய்வுகள் மேலும் ஆதரிப்பவை: **பல முகவர் ஒருங்கிணைப்பு** மற்றும் **சோதனைச்சாவடி அமைத்தல்** பணிப்பாய்வு நிலைகளைச் சேமித்தல்.

பணிப்பாய்வின் அடிப்படைக் கூறுகள்:

**செயலாக்கிகள்**

செயலாக்கிகள் உள்ளீட்டுச் செய்திகளைப் பெற்று, தங்களுக்கு ஒதுக்கப்பட்ட பணிகளைச் செய்து, பின்னர் வெளியீட்டுச் செய்தியை உருவாக்குகின்றன. இதன் மூலம் பெரிய பணியை முடிப்பதை நோக்கிப் பணிப்பாய்வு முன்னேறுகிறது. செயலாக்கிகள் AI முகவர்களாகவோ தனிப்பயன் தர்க்கமாகவோ இருக்கலாம்.

**விளிம்புகள்**

பணிப்பாய்வில் செய்திகளின் ஓட்டத்தை வரையறுக்க விளிம்புகள் பயன்படுகின்றன. அவை பின்வருமாறு இருக்கலாம்:

*நேரடி விளிம்புகள்* - செயலாக்கிகளுக்கு இடையிலான எளிய, ஒன்றுக்கு ஒன்று இணைப்புகள்:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*நிபந்தனை விளிம்புகள்* - குறிப்பிட்ட நிபந்தனை நிறைவேறிய பிறகு செயல்படும். உதாரணமாக, ஹோட்டல் அறைகள் கிடைக்காதபோது, ஒரு செயலாக்கி வேறு விருப்பங்களைப் பரிந்துரைக்கலாம்.

*Switch-case விளிம்புகள்* - வரையறுக்கப்பட்ட நிபந்தனைகளின் அடிப்படையில் செய்திகளை வெவ்வேறு செயலாக்கிகளுக்கு அனுப்பும். உதாரணமாக, பயண வாடிக்கையாளருக்கு முன்னுரிமை அணுகல் இருந்தால், அவர்களின் பணிகள் மற்றொரு பணிப்பாய்வு வழியாகக் கையாளப்படும்.

*Fan-out விளிம்புகள்* - ஒரு செய்தியைப் பல இலக்குகளுக்கு அனுப்பும்.

*Fan-in விளிம்புகள்* - வெவ்வேறு செயலாக்கிகளிடமிருந்து பல செய்திகளைச் சேகரித்து, ஒரே இலக்குக்கு அனுப்பும்.

**நிகழ்வுகள்**

பணிப்பாய்வுகளின் கண்காணிப்புத்திறனை மேம்படுத்த, செயல்பாட்டின்போது பின்வருவன உள்ளிட்ட உள்ளமைக்கப்பட்ட நிகழ்வுகளை MAF வழங்குகிறது:

- `WorkflowStartedEvent`  - பணிப்பாய்வு செயல்பாடு தொடங்குகிறது
- `WorkflowOutputEvent` - பணிப்பாய்வு ஒரு வெளியீட்டை உருவாக்குகிறது
- `WorkflowErrorEvent` - பணிப்பாய்வில் பிழை ஏற்படுகிறது
- `ExecutorInvokeEvent`  - செயலாக்கி செயலாக்கத்தைத் தொடங்குகிறது
- `ExecutorCompleteEvent`  - செயலாக்கி செயலாக்கத்தை முடிக்கிறது
- `RequestInfoEvent` - ஒரு கோரிக்கை அனுப்பப்படுகிறது

## மேம்பட்ட MAF வடிவங்கள்

மேலுள்ள பகுதிகள் Microsoft Agent Framework-இன் முக்கியக் கருத்துகளை விளக்குகின்றன. மேலும் சிக்கலான முகவர்களை உருவாக்கும்போது, பின்வரும் மேம்பட்ட வடிவங்களைக் கருத்தில் கொள்ளுங்கள்:

- **மிடில்வேர் சேர்க்கை**: பல மிடில்வேர் கையாளிகளைத் தொடர் அமைப்பில் இணைக்கவும் (பதிவுசெய்தல், அங்கீகாரம், விகிதக் கட்டுப்பாடு) செயல்பாட்டு மற்றும் அரட்டை மிடில்வேரைப் பயன்படுத்தி, முகவரின் நடத்தையை நுணுக்கமாகக் கட்டுப்படுத்தவும்.
- **பணிப்பாய்வு சோதனைச்சாவடி அமைத்தல்**: நீண்ட நேரம் இயங்கும் முகவர் செயல்முறைகளைச் சேமித்து மீண்டும் தொடங்க, பணிப்பாய்வு நிகழ்வுகளையும் தொடர் வடிவாக்கத்தையும் பயன்படுத்தவும்.
- **மாறும் கருவித் தேர்வு**: ஒவ்வொரு வினவலுக்கும் பொருத்தமான கருவிகளை மட்டும் வழங்க, கருவி விளக்கங்கள் மீதான RAG-ஐ MAF-இன் கருவிப் பதிவுடன் இணைக்கவும்.
- **பல முகவர் ஒப்படைப்பு**: சிறப்புப் பணிக்கான முகவர்களுக்கிடையிலான ஒப்படைப்புகளை ஒருங்கிணைக்க, பணிப்பாய்வு விளிம்புகளையும் நிபந்தனை வழிமாற்றத்தையும் பயன்படுத்தவும்.

## Microsoft Foundry-இல் LangChain-ஐ ஹோஸ்ட் செய்தல் / Microsoft Foundry-இல் LangGraph முகவர்களை ஹோஸ்ட் செய்தல்

Microsoft Agent Framework என்பது **framework-உடன் இயங்கக்கூடியது** — MAF மூலம் எழுதப்பட்ட முகவர்களுக்கு மட்டும் நீங்கள் கட்டுப்பட்டிருக்க வேண்டியதில்லை. ஏற்கெனவே **LangChain** அல்லது **LangGraph**, முகவரை உருவாக்கியிருந்தால், அதை **Microsoft Foundry-யில் ஹோஸ்ட் செய்யப்பட்ட முகவராக** இயக்கலாம். அப்போது உங்கள் முகவரின் தர்க்கம் LangGraph-இலேயே இருக்கும்; அதே நேரத்தில் இயக்கநேரம், அமர்வுகள், அளவிடுதல், அடையாளம் மற்றும் நெறிமுறை எண்ட்பாயிண்ட்களை Foundry நிர்வகிக்கும்.

இதை `langchain_azure_ai.agents.hosting` தொகுப்பைப் பயன்படுத்திச் செய்யலாம். இது தொகுக்கப்பட்ட LangGraph வரைபடத்தை, Foundry-யில் ஹோஸ்ட் செய்யப்பட்ட முகவர்கள் பயன்படுத்தும் அதே நெறிமுறைகள் வழியாக வழங்குகிறது.

**1. ஹோஸ்டிங் கூடுதல் தொகுப்பை நிறுவவும்:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

இந்த `hosting` கூடுதல் தொகுப்பு Foundry நெறிமுறை நூலகங்களை நிறுவுகிறது: `azure-ai-agentserver-responses` (OpenAI-உடன் இணக்கமான `/responses` எண்ட்பாயிண்ட்) மற்றும் `azure-ai-agentserver-invocations` (பொதுவான `/invocations` எண்ட்பாயிண்ட்).

**2. ஹோஸ்டிங் நெறிமுறையைத் தேர்ந்தெடுக்கவும்:**

| நெறிமுறை | ஹோஸ்ட் வகுப்பு | எண்ட்பாயிண்ட் | எப்போது பயன்படுத்துவது |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI-உடன் இணக்கமான அரட்டை, ஸ்ட்ரீமிங், பதில் வரலாறு மற்றும் உரையாடல் தொடரிழைப்பு தேவைப்பட்டால் — உரையாடல் முகவர்களுக்குப் பரிந்துரைக்கப்படும் இயல்புநிலைத் தேர்வு. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | தனிப்பயன் JSON வடிவம், webhook பாணி எண்ட்பாயிண்ட் அல்லது உரையாடல் சாராத செயலாக்கம் தேவைப்பட்டால். |

ஏனெனில் **Foundry-யில் முகவர் உருவாக்கத்திற்கான முதன்மை API Responses API ஆகும்**, ஆகவே பெரும்பாலான முகவர்களுக்கு `ResponsesHostServer` உடன் தொடங்குங்கள்.

**3. சூழல் மாறிகளை உள்ளமைக்கவும்** (`az login` முதலில் `DefaultAzureCredential` அங்கீகரிக்கப்பட):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

பின்னர் முகவர் Foundry-யில் ஹோஸ்ட் செய்யப்பட்ட முகவராக இயங்கும்போது, தளம் தானாகவே `FOUNDRY_PROJECT_ENDPOINT` உட்செலுத்தும்.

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

உள்ளூரில் இதை இயக்கவும் `python main.py`, பின்னர் இதற்கு Responses கோரிக்கையை அனுப்பவும் `http://localhost:8088/responses`.

**முக்கிய செயல்பாடுகள்:**

- **உரையாடல்கள்**: வாடிக்கையாளர்கள் `previous_response_id` அல்லது ஒரு `conversation` ID-ஐ வழங்குவதன் மூலம் உரையாடலைத் தொடரலாம். உங்கள் வரைபடம் LangGraph checkpointer மூலம் தொகுக்கப்பட்டிருந்தால், Foundry உரையாடல் நிலையை checkpoint-உடன் இணைக்கும் (உற்பத்திச் சூழலில் நிலைத்த checkpointer-ஐப் பயன்படுத்தவும்; `MemorySaver` உள்ளூர் சோதனைக்கு ஏற்றது).
- **மனிதர் தலையீடு**: உங்கள் வரைபடம் LangGraph-ஐப் பயன்படுத்தினால் `interrupt()`, `ResponsesHostServer` நிலுவையிலுள்ள இடைநிறுத்தத்தை Responses `function_call` / `mcp_approval_request` உருப்படியாக வழங்கும்; பொருந்தும் ஒன்றைப் பயன்படுத்தி வாடிக்கையாளர்கள் தொடர்வார்கள் `function_call_output` / `mcp_approval_response`.
- **Foundry-யில் பயன்படுத்தவும்**: இந்த உள்ளூர் `ResponsesHostServer` எடுத்துக்காட்டு மட்டும் Foundry பயன்பாட்டுக்கான மாதிரி அல்ல. உண்மையான பயன்பாட்டிற்கு, தற்போதைய [ஹோஸ்ட் செய்யப்பட்ட முகவர் விரைவு தொடக்க வழிகாட்டியைப்](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)பின்பற்றி, அதன் LangChain/LangGraph வழியைத் தேர்ந்தெடுத்து, பராமரிக்கப்படும் [Foundry-யில் ஹோஸ்ட் செய்யப்பட்ட முகவர் மாதிரியைப்](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)பயன்படுத்தவும். பயன்பாட்டிற்கு **Foundry Project Manager** பங்கு மற்றும் கூடுதல் திட்ட முன்தேவைகள் தேவை; வளங்களை உருவாக்குவதற்கு முன் மாதிரியை மதிப்பாய்வு செய்யவும்.

இந்த எடுத்துக்காட்டின் உள்ளூரில் இயக்கக்கூடிய பதிப்பு இங்கு உள்ளது: [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Invocations நெறிமுறை, தனிப்பயன் கோரிக்கைத் திட்டங்கள் மற்றும் சிக்கல் தீர்க்கும் வழிமுறைகள் உள்ளிட்ட முழுமையான LangGraph ஹோஸ்டிங் விளக்கத்திற்கு, இதைப் பார்க்கவும்: [LangGraph முகவர்களை Foundry-யில் ஹோஸ்ட் செய்யப்பட்ட முகவர்களாக ஹோஸ்ட் செய்யவும்](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## குறியீட்டு எடுத்துக்காட்டுகள் 

Microsoft Agent Framework-க்கான குறியீட்டு எடுத்துக்காட்டுகள் இந்தக் களஞ்சியத்தில் `xx-python-agent-framework` மற்றும் `xx-dotnet-agent-framework` கோப்புகளின் கீழ் காணப்படுகின்றன.

## Microsoft Agent Framework குறித்து மேலும் கேள்விகள் உள்ளனவா?

இதில் இணையுங்கள்: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) மற்ற கற்றவர்களைச் சந்திக்கவும், அலுவலக நேர அமர்வுகளில் பங்கேற்கவும், உங்கள் AI முகவர்கள் குறித்த கேள்விகளுக்குப் பதில்களைப் பெறவும்.
## முந்தைய பாடம்

[AI முகவர்களுக்கான நினைவகம்](../13-agent-memory/README.md)

## அடுத்த பாடம்

[கணினிப் பயன்பாட்டு முகவர்களை உருவாக்குதல் (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->