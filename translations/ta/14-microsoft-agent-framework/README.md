# Microsoft Agent Framework-ஐ ஆராய்தல்

![Agent Framework](../../../translated_images/ta/lesson-14-thumbnail.90df0065b9d234ee.webp)

### அறிமுகம்

இந்தப் பாடத்தில் உள்ளடக்கப்படுபவை:

- Microsoft Agent Framework-ஐப் புரிந்துகொள்வது: முக்கிய அம்சங்களும் மதிப்பும்  
- Microsoft Agent Framework-இன் முக்கியக் கருத்துகளை ஆராய்தல்
- மேம்பட்ட MAF வடிவங்கள்: பணிப்பாய்வுகள், மிடில்வேர் மற்றும் நினைவகம்

## கற்றல் இலக்குகள்

இந்தப் பாடத்தை முடித்த பிறகு, நீங்கள் அறிந்திருப்பீர்கள்:

- Microsoft Agent Framework-ஐப் பயன்படுத்தி தயாரிப்புச் சூழலுக்குத் தயாரான AI முகவர்களை உருவாக்குதல்
- உங்கள் Agentic பயன்பாட்டு நிகழ்வுகளுக்கு Microsoft Agent Framework-இன் முக்கிய அம்சங்களைப் பயன்படுத்துதல்
- பணிப்பாய்வுகள், மிடில்வேர் மற்றும் கண்காணிப்புத்தன்மை உள்ளிட்ட மேம்பட்ட வடிவங்களைப் பயன்படுத்துதல்

## குறியீட்டு எடுத்துக்காட்டுகள் 

இதற்கான குறியீட்டு எடுத்துக்காட்டுகளை [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) இந்தக் களஞ்சியத்தில் `xx-python-agent-framework` மற்றும் `xx-dotnet-agent-framework` கோப்புகளின் கீழ் காணலாம்.

## Microsoft Agent Framework-ஐப் புரிந்துகொள்வது

![Framework அறிமுகம்](../../../translated_images/ta/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) என்பது AI முகவர்களை உருவாக்குவதற்கான Microsoft-இன் ஒருங்கிணைந்த கட்டமைப்பாகும். தயாரிப்பு மற்றும் ஆராய்ச்சிச் சூழல்களில் காணப்படும் பல்வேறு agentic பயன்பாட்டு நிகழ்வுகளைக் கையாள்வதற்கான நெகிழ்வுத்தன்மையை இது வழங்குகிறது. அவற்றில்:

- **வரிசைமுறை முகவர் ஒருங்கிணைப்பு** படிப்படியான பணிப்பாய்வுகள் தேவைப்படும் சூழல்களில்.
- **ஒரேநேர ஒருங்கிணைப்பு** முகவர்கள் ஒரே நேரத்தில் பணிகளை முடிக்க வேண்டிய சூழல்களில்.
- **குழு அரட்டை ஒருங்கிணைப்பு** ஒரே பணியில் முகவர்கள் இணைந்து செயல்படக்கூடிய சூழல்களில்.
- **ஒப்படைப்பு ஒருங்கிணைப்பு** துணைப் பணிகள் முடிந்ததும், முகவர்கள் பணியை ஒருவருக்கொருவர் ஒப்படைக்கும் சூழல்களில்.
- **மேக்னடிக் ஒருங்கிணைப்பு** ஒரு மேலாளர் முகவர் பணிப் பட்டியலை உருவாக்கி மாற்றுவதோடு, பணியை முடிக்க துணை முகவர்களின் ஒருங்கிணைப்பையும் கையாளும் சூழல்களில்.

AI முகவர்களைத் தயாரிப்புச் சூழலில் வழங்குவதற்காக, MAF பின்வரும் அம்சங்களையும் கொண்டுள்ளது:

- **கண்காணிப்புத்தன்மை** OpenTelemetry-ஐப் பயன்படுத்தி, கருவி அழைப்பு, ஒருங்கிணைப்புப் படிகள், பகுத்தறிவுச் செயலோட்டங்கள் உள்ளிட்ட AI முகவரின் ஒவ்வொரு செயலையும் கண்காணித்தல்; மேலும் Microsoft Foundry டாஷ்போர்டுகள் மூலம் செயல்திறனைக் கண்காணித்தல்.
- **பாதுகாப்பு** முகவர்களை Microsoft Foundry-இல் நேரடியாக ஹோஸ்ட் செய்வதன் மூலம்; இதில் பங்கு அடிப்படையிலான அணுகல், தனிப்பட்ட தரவுக் கையாளுதல் மற்றும் உள்ளமைந்த உள்ளடக்கப் பாதுகாப்பு போன்ற பாதுகாப்புக் கட்டுப்பாடுகள் அடங்கும்.
- **நீடித்த செயல்பாடு** முகவர் இழைகள் மற்றும் பணிப்பாய்வுகளை இடைநிறுத்தவும், மீண்டும் தொடரவும், பிழைகளிலிருந்து மீட்டெடுக்கவும் முடியும்; இதனால் நீண்ட நேரம் இயங்கும் செயல்முறைகள் சாத்தியமாகின்றன.
- **கட்டுப்பாடு** மனிதர் பங்கேற்கும் பணிப்பாய்வுகள் ஆதரிக்கப்படுகின்றன; அவற்றில் சில பணிகளுக்கு மனித ஒப்புதல் தேவை எனக் குறிக்கலாம்.

Microsoft Agent Framework, பின்வரும் வழிகளில் இயங்குதன்மையையும் மையமாகக் கொண்டுள்ளது:

- **கிளவுட் சார்பற்றதாக இருத்தல்** - முகவர்கள் கண்டெய்னர்களில், வளாகத்திலுள்ள சேவையகங்களில் மற்றும் பல்வேறு கிளவுட்களில் இயங்கலாம்.
- **வழங்குநர் சார்பற்றதாக இருத்தல்** - Azure OpenAI, OpenAI உள்ளிட்ட உங்களுக்கு விருப்பமான SDK வழியாக முகவர்களை உருவாக்கலாம்
- **திறந்த தரநிலைகளை ஒருங்கிணைத்தல்** - முகவர்கள் Agent-to-Agent போன்ற நெறிமுறைகளைப் பயன்படுத்தலாம்(A2A) மற்றும் Model Context Protocol (MCP) ஆகியவற்றின் மூலம் பிற முகவர்களையும் கருவிகளையும் கண்டறிந்து பயன்படுத்தலாம்.
- **செருகுநிரல்கள் மற்றும் இணைப்பிகள்** - Microsoft Fabric, SharePoint, Pinecone மற்றும் Qdrant போன்ற தரவு மற்றும் நினைவகச் சேவைகளுடன் இணைப்புகளை ஏற்படுத்தலாம்.

Microsoft Agent Framework-இன் சில முக்கியக் கருத்துகளுக்கு இந்த அம்சங்கள் எவ்வாறு பயன்படுத்தப்படுகின்றன என்பதைப் பார்ப்போம்.

உங்கள் Microsoft Agent Framework குறியீட்டை உள்ளூரில் இயக்கலாம், ஹோஸ்ட் செய்யப்பட்ட முகவராக Microsoft Foundry-இல் பயன்படுத்தலாம் அல்லது Foundry prompt agent-உடன் இணைக்கலாம். Prompt agent-ஐப் பயன்படுத்தினால், அந்த முகவரின் ஒருங்கிணைப்பை Foundry இயக்கும்; ஹோஸ்ட் செய்யப்பட்ட முகவராகப் பயன்படுத்தினால், ஒருங்கிணைப்பை உங்கள் குறியீடு நிர்வகிக்கும், அதே நேரத்தில் ஹோஸ்டிங்கை Foundry நிர்வகிக்கும். பார்க்கவும் [பாடம் 02-இல் Microsoft முகவர் வகைகள் ஒரே பார்வையில்](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) உங்கள் கட்டமைப்புத் தேர்வையும் இயக்கநேரம் மற்றும் ஹோஸ்டிங் தேர்வுகளையும் தனித்தனியாகப் புரிந்துகொள்ள.

## Microsoft Agent Framework-இன் முக்கியக் கருத்துகள்

### முகவர்கள்

![Agent Framework](../../../translated_images/ta/agent-components.410a06daf87b4fef.webp)

**முகவர்களை உருவாக்குதல்**

ஊகச் சேவையை வரையறுப்பதன் மூலம் முகவர் உருவாக்கம் செய்யப்படுகிறது (LLM வழங்குநர்)என்பதையும், AI முகவர் பின்பற்ற வேண்டிய
வழிமுறைகளின் தொகுப்பையும், ஒதுக்கப்பட்ட `name`.
பாடநெறிக்கான சார்புகளை நிறுவி, உங்கள் Microsoft Foundry திட்டத்தை உள்ளமைக்கவும்
பயன்படுத்தி [பாடநெறி அமைவு வழிகாட்டியை](../00-course-setup/README.md) இயக்குவதற்கு முன்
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

தனித்த Azure OpenAI முனைப்புள்ளிக்கான தகவலுக்கு, பார்க்கவும் [பாடம் 2 Azure OpenAI எடுத்துக்காட்டு](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework-இல் இரண்டு OpenAI கிளையன்ட்களும் உள்ளன. அவற்றுக்கிடையிலான வேறுபாடு, அவை அழைக்கும்
API ஆகும்:

• **`OpenAIChatClient`**: Responses API-ஐப் பயன்படுத்துகிறது; இது முகவர்களுக்கும் கருவிகளுக்கும் இந்தப் பாடநெறி பயன்படுத்தும் புதிய API ஆகும்.

• **`OpenAIChatCompletionClient`**: Chat Completions API-ஐப் பயன்படுத்துகிறது; இது பல ஏற்கெனவே உள்ள பயன்பாடுகள் இன்னும் பயன்படுத்தும் பழைய “செய்திகளை அனுப்பு, செய்தியைப் பெறு” API ஆகும்.

இந்தப் பாடநெறியில், இரு கிளையன்ட்களும் Microsoft Foundry-இல் உள்ள ஒரு மாதிரி வரிசைப்படுத்தலுடன் இணைகின்றன. அவற்றுக்கு
இந்த மதிப்புகளை `azure_endpoint` மற்றும் `credential`வழங்கவும்; அவை `AZURE_OPENAI_ENDPOINT` மற்றும்
`AZURE_OPENAI_DEPLOYMENT` பாடநெறி அமைவு வழிகாட்டியில் உள்ள [மதிப்புகள்](../00-course-setup/README.md):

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

எதைத் தேர்ந்தெடுப்பது என்று உறுதியாகத் தெரியாவிட்டால், இதைத் தேர்வுசெய்யவும் `OpenAIChatClient`. `model` மதிப்பு என்பது உங்கள் Foundry வரிசைப்படுத்தலின்
பெயர்; எனவே அது பின்வரும் அட்டவணையைப் பின்பற்றும்
[Foundry மாதிரி பயன்பாட்டிலிருந்து நீக்கப்படும் கால அட்டவணையை](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
OpenAI-இன் கால அட்டவணையை அல்ல.

OpenAI-க்கு இணக்கமான Chat Completions முனைப்புள்ளிக்கு, அதன் அடிப்படை URL மற்றும் மாதிரியைக் குறிப்பிடவும்.
இந்த [MiniMax](https://platform.minimaxi.com/) எடுத்துக்காட்டுக்கும் இது தேவைப்படுகிறது `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A நெறிமுறையைப் பயன்படுத்தும் தொலைநிலை முகவர்களுக்கான தகவலுக்கு, பார்க்கவும் [பாடம் 11 A2A எடுத்துக்காட்டு](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**முகவர்களை இயக்குதல்**

பயன்படுத்தவும் `agent.run()` முழுமையான பதிலைப் பெற. புதுப்பிப்புகள் வந்தவுடன் அவற்றைப் பெற,
இவற்றின் வழியாகச் சுழலவும் `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ஒவ்வொரு முகவர் இயக்கத்திலும், பின்வருவன போன்ற அளவுருக்களைத் தனிப்பயனாக்குவதற்கான விருப்பங்களும் இருக்கலாம்: `max_tokens` முகவர் பயன்படுத்தும் `tools` அந்த முகவர் அழைக்கக்கூடிய `model` மற்றும் முகவருக்காகப் பயன்படுத்தப்படும்

பயனரின் பணியை முடிக்க குறிப்பிட்ட மாதிரிகள் அல்லது கருவிகள் தேவைப்படும் சூழல்களில் இது பயனுள்ளதாக இருக்கும்.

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

பயன்படுத்தி `agent.create_session()` ஒவ்வொரு இயக்கத்திற்கும் அதே அமர்வை வழங்கி, உரையாடல் நிலையை
சுற்றுகளுக்கு இடையில் தக்கவைக்கவும். அமர்வு இல்லாமல் இயக்கினால், பின்னர் இயக்கப்படும் செயலுடன் சூழல் பகிரப்படாது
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

பயனர் பணிகளை முடிக்க, முகவர்கள் கருவிகளுடனும் LLM-களுடனும் தொடர்புகொள்கின்றன. சில சூழல்களில், இந்தத் தொடர்புகளுக்கு இடையில் செயல்களைச் செய்யவோ அவற்றைக் கண்காணிக்கவோ விரும்பலாம். முகவர் மிடில்வேர் இதைச் செய்ய உதவுகிறது:

*செயல்பாட்டு மிடில்வேர்*

முகவருக்கும் அது அழைக்கவிருக்கும் செயல்பாட்டுக் கருவிக்கும் இடையில் ஒரு செயலைச் செய்ய இந்த மிடில்வேர் அனுமதிக்கிறது. செயல்பாட்டு அழைப்பைப் பதிவுசெய்ய விரும்புவது இதைப் பயன்படுத்தும் ஒரு எடுத்துக்காட்டாகும்./அழைப்பில் பதிவு செய்வது இதற்கான உதாரணம்.

கீழேயுள்ள குறியீட்டில் `next` அடுத்த மிடில்வேரை அழைக்க வேண்டுமா அல்லது உண்மையான செயல்பாட்டை அழைக்க வேண்டுமா என்பதை வரையறுக்கிறது.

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

*அரட்டை மிடில்வேர்*

முகவருக்கும் LLM-க்கான கோரிக்கைகளுக்கும் இடையில் ஒரு செயலைச் செய்யவோ பதிவு செய்யவோ இந்த மிடில்வேர் அனுமதிக்கிறது.

அனுப்பப்படும் `messages` போன்ற முக்கியத் தகவல்கள் இதில் உள்ளன.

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

**முகவர் நினைவகம்**

இல் உள்ள [முகவர் நினைவகம் பாடத்தில்](../13-agent-memory/README.md)நினைவகம் ஏன் முக்கியம் என்பதைப் பார்த்தீர்கள்:
நீங்கள் கூறியதை முகவர் நினைவில் வைத்திருக்க உதவுகிறது; இதனால் நீங்கள் மீண்டும் மீண்டும் சொல்ல வேண்டியதில்லை.
Microsoft Agent Framework நினைவகத்திற்கான மூன்று அடிப்படை அம்சங்களை வழங்குகிறது; ஒவ்வொன்றும்
முந்தையதை அடிப்படையாகக் கொண்டது. மூன்றையும் ஒரே நேரத்தில் பயன்படுத்த வேண்டியதில்லை. அமர்வுகளுடன் தொடங்கி,
உங்கள் முகவருக்குத் தேவைப்படும் போது மற்றவற்றைச் சேர்க்கவும்.

*அமர்வுகள் மூலம் குறுகியகால நினைவகம்*

ஒரு **அமர்வு** ஒரு உரையாடலின் வரலாற்றை வைத்திருக்கும். நீங்கள் பேசும்போது முகவர் வைத்திருக்கும்
குறிப்பேடாக இதைக் கருதுங்கள். மேலே உள்ள முகவர் அமர்வுகள் பகுதியில் அமர்வுகளைப் பார்த்தீர்கள்:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

கூடுதலாக எதையும் அமைக்க வேண்டியதில்லை. முகவர் Framework, அமர்வில் செய்திகளை உங்களுக்காக
உள்ளமைந்த **வரலாறு வழங்குநரைப்** (பயன்படுத்தி, செய்திகளை ஏற்றி சேமிக்கும் ஒரு கூறு)
எனப்படும் `InMemoryHistoryProvider`வழியாக வைத்திருக்கும். இந்தக் குறிப்பேடு உங்கள் நிரல் இயங்கும் வரை மட்டுமே இருக்கும்.

*உரையாடலைப் பின்னர் சேமித்தல்*

உங்கள் பயன்பாட்டை மீண்டும் தொடங்கிய பிறகும் உரையாடலைத் தொடர, அமர்வைச் சேமித்து மீண்டும் ஏற்றவும்.
`to_dict()` அமர்வையும் அதன் வரலாற்றையும் JSON ஆகச் சேமிக்கக்கூடிய எளிய தரவாக மாற்றுகிறது:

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

மீட்டமைக்கப்பட்ட அமர்வில் முந்தைய செய்திகள் இன்னும் இருப்பதால், முகவர் “லிஸ்பன்” என்று பதிலளிக்க முடியும்.
உண்மையான பயன்பாடு பொதுவாக ஒவ்வொரு பயனருக்கும் தனித்தனியாகச் சேமிக்கப்பட்ட அமர்வை தரவுத்தளத்தில் வைத்திருக்கும்;
உள்ளூர் கோப்பில் அல்ல.

*சூழல் வழங்குநர்கள் மூலம் நீண்டகால நினைவகம்*

சில நேரங்களில், ஒரு உண்மையை முகவர் *வெவ்வேறு* உரையாடல்களிலும் நினைவில் வைத்திருக்க வேண்டும்; உதாரணமாக, ஒரு
பயணியின் விருப்பமான இருக்கை. ஒரு **சூழல் வழங்குநர்** இதைக் கையாளுகிறது. இது Agent Framework ஒவ்வொரு இயக்கத்தின்போதும் அழைக்கும்
இரண்டு ஹூக்குகளைக் கொண்ட சிறிய வகுப்பாகும்:

• **`before_run`**: மாதிரி அழைக்கப்படுவதற்கு முன் இயங்கும். “இந்தப் பயணி ஜன்னலோர இருக்கையை விரும்புகிறார்” போன்ற முகவர் நினைவில் வைத்திருக்க வேண்டியதைச் சேர்க்க இதைப் பயன்படுத்தவும்.

• **`after_run`**: மாதிரி பதிலளித்த பிறகு இயங்கும். நினைவில் வைத்துக்கொள்ள வேண்டிய புதிய உண்மைகளைக் கண்டறிய இதைப் பயன்படுத்தவும்.

ஒரு வகையான விருப்பத்தை நினைவில் வைத்திருக்கும் சிறிய வழங்குநர் இதோ:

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

இதைப் பயன்படுத்த, வழங்குநரை `as_agent()` நீங்கள் உருவாக்கிய அதே `client` உடன் வழங்கவும்
இந்தப் பாடத்தின் தொடக்கத்தில்:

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

இரண்டாவது இயக்கம் புதிய அமர்வைத் தொடங்குவதால், முதல் உரையாடலை அதனால் பார்க்க முடியாது. ஆனாலும்
முகவர் ஜன்னலோர இருக்கையைப் பரிந்துரைக்கிறது; ஏனெனில் `before_run` சேமிக்கப்பட்ட விருப்பத்தைச் சேர்த்தது
அதன் வழிமுறைகளில். அமர்வுகளும் முன்புபோலவே செயல்படும்: நீங்கள் சொந்த வழங்குநரை வழங்காவிட்டால், Agent Framework தானாகவே அதன்
உள்ளமைந்த வரலாறு வழங்குநரைச் சேர்க்கும்.

இந்த எடுத்துக்காட்டு எல்லாப் பயனர்களின் விருப்பங்களையும் நினைவகத்தில் வைத்திருக்கிறது; கற்றலுக்கு இது போதுமானது.
உண்மையான பயன்பாட்டில், அவற்றை ஒவ்வொரு பயனருக்கும் தனித்தனியாகத் தரவுத்தளத்தில் சேமிப்பீர்கள். தயாராக உள்ள நினைவகச் சேவைகளும்
இதே முறையில் இணைகின்றன. எடுத்துக்காட்டாக, விருப்பத்தேர்வான `agent-framework-mem0` தொகுப்பு (முன்வெளியீட்டுப் பதிப்பாக
எழுதப்பட்ட நேரத்தில்) வழங்குகிறது `Mem0ContextProvider`; இது நினைவகங்களை இதில் சேமிக்கிறது
[Mem0](../13-agent-memory/README.md#mem0).

**முகவர் கண்காணிப்புத்தன்மை**

நம்பகமான மற்றும் பராமரிக்கக்கூடிய agentic அமைப்புகளை உருவாக்குவதற்கு கண்காணிப்புத்தன்மை முக்கியமானது. மேம்பட்ட கண்காணிப்புத்தன்மைக்காக, தடமறிதல் மற்றும் அளவீடுகளை வழங்க MAF, OpenTelemetry-உடன் ஒருங்கிணைகிறது.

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

ஒரு பணியை முடிப்பதற்கான முன்வரையறுக்கப்பட்ட படிகளைக் கொண்ட பணிப்பாய்வுகளை MAF வழங்குகிறது; அந்தப் படிகளில் AI முகவர்களும் கூறுகளாக இடம்பெறலாம்.

சிறந்த கட்டுப்பாட்டு ஓட்டத்தை வழங்கும் பல்வேறு கூறுகளால் பணிப்பாய்வுகள் உருவாக்கப்படுகின்றன. மேலும் பணிப்பாய்வுகள் பின்வருவனவற்றையும் சாத்தியமாக்குகின்றன: **பல முகவர் ஒருங்கிணைப்பு** மற்றும் **சோதனைச்சாவடிகள்** பணிப்பாய்வு நிலைகளைச் சேமிக்க.

பணிப்பாய்வின் முக்கியக் கூறுகள்:

**செயலாக்கிகள்**

செயலாக்கிகள் உள்ளீட்டுச் செய்திகளைப் பெற்று, தங்களுக்கு ஒதுக்கப்பட்ட பணிகளைச் செய்து, பின்னர் வெளியீட்டுச் செய்தியை உருவாக்குகின்றன. இதனால் பெரிய பணியை முடிப்பதற்கான பணிப்பாய்வு முன்னேறுகிறது. செயலாக்கிகள் AI முகவராகவோ தனிப்பயன் தர்க்கமாகவோ இருக்கலாம்.

**விளிம்புகள்**

பணிப்பாய்வில் செய்திகளின் ஓட்டத்தை வரையறுக்க விளிம்புகள் பயன்படுகின்றன. அவை பின்வருமாறு இருக்கலாம்:

*நேரடி விளிம்புகள்* - செயலாக்கிகளுக்கு இடையிலான எளிய ஒருவருக்கு ஒன்று இணைப்புகள்:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*நிபந்தனை விளிம்புகள்* - ஒரு குறிப்பிட்ட நிபந்தனை நிறைவேறிய பிறகு செயல்படும். உதாரணமாக, ஹோட்டல் அறைகள் கிடைக்காதபோது, ஒரு செயலாக்கி வேறு விருப்பங்களைப் பரிந்துரைக்கலாம்.

*Switch-case விளிம்புகள்* - வரையறுக்கப்பட்ட நிபந்தனைகளின் அடிப்படையில் செய்திகளை வெவ்வேறு செயலாக்கிகளுக்கு அனுப்பும். உதாரணமாக, பயண வாடிக்கையாளருக்கு முன்னுரிமை அணுகல் இருந்தால், அவரது பணிகள் மற்றொரு பணிப்பாய்வு வழியாகக் கையாளப்படும்.

*பல திசை விளிம்புகள்* - ஒரு செய்தியைப் பல இலக்குகளுக்கு அனுப்பும்.

*ஒன்றிணைப்பு விளிம்புகள்* - வெவ்வேறு செயலாக்கிகளிடமிருந்து பல செய்திகளைச் சேகரித்து, ஒரே இலக்குக்கு அனுப்பும்.

**நிகழ்வுகள்**

ஒவ்வொரு `event.type` மீதும் `WorkflowEvent` என்ன நடந்தது என்பதை அறிய சரிபார்க்கவும்:

- `started` - பணிப்பாய்வு செயலாக்கம் தொடங்குகிறது
- `output` - பணிப்பாய்வு வெளியீட்டை உருவாக்குகிறது `event.data`
- `failed` - பணிப்பாய்வு பிழையுடன் முடிவடைகிறது
- `executor_invoked` - ஒரு செயலாக்கி செயல்பாட்டைத் தொடங்குகிறது
- `executor_completed` - ஒரு செயலாக்கி செயல்பாட்டை முடிக்கிறது
- `request_info` - ஒரு செயலாக்கி உள்ளீட்டைக் கோருகிறது. பதிலை அனுப்ப `event.request_id` பயன்படுத்தவும்.

## மேம்பட்ட MAF வடிவங்கள்

மேலுள்ள பகுதிகள் Microsoft Agent Framework-இன் முக்கியக் கருத்துகளை விளக்குகின்றன. மேலும் சிக்கலான முகவர்களை உருவாக்கும்போது, பின்வரும் மேம்பட்ட வடிவங்களைக் கருத்தில் கொள்ளுங்கள்:

- **மிடில்வேர் சேர்க்கை**: பல மிடில்வேர் கையாளிகளை ஒன்றிணைக்கவும் (பதிவுசெய்தல், அங்கீகாரம், விகிதக் கட்டுப்பாடு) முகவரின் நடத்தையை நுணுக்கமாகக் கட்டுப்படுத்த, செயல்பாட்டு மற்றும் அரட்டை மிடில்வேரைப் பயன்படுத்தி.
- **பணிப்பாய்வு சோதனைச்சாவடிகள்**: நீண்ட நேரம் இயங்கும் முகவர் செயல்முறைகளைச் சேமித்து மீண்டும் தொடர, பணிப்பாய்வு நிகழ்வுகளையும் வரிசைப்படுத்தலையும் பயன்படுத்தவும்.
- **மாறும் கருவித் தேர்வு**: ஒவ்வொரு வினவலுக்கும் தொடர்புடைய கருவிகளை மட்டும் வழங்க, கருவி விளக்கங்களின் மீது RAG-ஐயும் MAF-இன் கருவிப் பதிவையும் இணைக்கவும்.
- **பல முகவர் ஒப்படைப்பு**: சிறப்புத் திறன் கொண்ட முகவர்களுக்கிடையிலான ஒப்படைப்புகளை ஒருங்கிணைக்க, பணிப்பாய்வு விளிம்புகளையும் நிபந்தனை வழிமாற்றலையும் பயன்படுத்தவும்.

## Microsoft Foundry-இல் LangChain / முகவர்களை ஹோஸ்ட் செய்தல் / LangGraph

Microsoft Agent Framework என்பது **கட்டமைப்புகளுக்கிடையே இயங்கக்கூடியது** — MAF மூலம் எழுதப்பட்ட முகவர்களுக்கு மட்டும் நீங்கள் வரையறுக்கப்படவில்லை. ஏற்கெனவே இதைப் பயன்படுத்தி ஒரு முகவரை உருவாக்கியிருந்தால் **LangChain** அல்லது **LangGraph**, அதை **Microsoft Foundry-யில் ஹோஸ்ட் செய்யப்பட்ட முகவராக** இயக்கலாம். இதனால் இயக்கச் சூழல், அமர்வுகள், அளவிடுதல், அடையாளம் மற்றும் நெறிமுறை முனைப்புள்ளிகளை Foundry நிர்வகிக்கும்; உங்கள் முகவர் தர்க்கம் LangGraph-இலேயே இருக்கும்.

இது `langchain_azure_ai.agents.hosting` தொகுப்பின் மூலம் செய்யப்படுகிறது. இந்தத் தொகுப்பு, Foundry-யில் ஹோஸ்ட் செய்யப்பட்ட முகவர்கள் பயன்படுத்தும் அதே நெறிமுறைகள் வழியாகத் தொகுக்கப்பட்ட LangGraph வரைபடத்தை வெளிப்படுத்துகிறது.

**1. ஹோஸ்டிங் கூடுதல் தொகுப்பை நிறுவவும்:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

இந்த `hosting` கூடுதல் தொகுப்பு Foundry நெறிமுறை நூலகங்களை நிறுவுகிறது: `azure-ai-agentserver-responses` (OpenAI-உடன் இணக்கமான `/responses` முனைப்புள்ளி) மற்றும் `azure-ai-agentserver-invocations` (பொதுவான `/invocations` முனைப்புள்ளி).

**2. ஹோஸ்டிங் நெறிமுறையைத் தேர்ந்தெடுக்கவும்:**

| நெறிமுறை | ஹோஸ்ட் வகுப்பு | முனைப்புள்ளி | எப்போது பயன்படுத்துவது |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI-உடன் இணக்கமான அரட்டை, ஸ்ட்ரீமிங், பதில் வரலாறு மற்றும் உரையாடல் தொடர் இணைப்பு தேவைப்படும்போது — உரையாடல் முகவர்களுக்குப் பரிந்துரைக்கப்படும் இயல்புநிலைத் தேர்வு. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | தனிப்பயன் JSON வடிவம், webhook-பாணி முனைப்புள்ளி அல்லது உரையாடல் அல்லாத செயலாக்கம் தேவைப்படும்போது. |

Foundry-யில் முகவர்-பாணி மேம்பாட்டிற்கான முதன்மை API **Responses API என்பதால்**, தொடங்குங்கள் `ResponsesHostServer` பெரும்பாலான முகவர்களுக்கு இதைப் பயன்படுத்துங்கள்.

**3. சூழல் மாறிகளை உள்ளமைக்கவும்** (`az login` முதலில் `DefaultAzureCredential` அங்கீகரிக்க முடியும்):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

பின்னர் முகவர் Foundry-யில் ஹோஸ்ட் செய்யப்பட்ட முகவராக இயங்கும்போது, தளம் இதைத் தானாகச் செலுத்துகிறது `FOUNDRY_PROJECT_ENDPOINT` தானாகவே.

**4. Responses நெறிமுறை வழியாக LangGraph முகவரை வெளிப்படுத்தவும்:**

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

இதை உள்நாட்டில் இயக்கவும் `python main.py`; பின்னர் இதற்கு Responses கோரிக்கையை அனுப்பவும் `http://localhost:8088/responses`.

**முக்கிய செயல்பாடுகள்:**

- **உரையாடல்கள்**: வாடிக்கையாளர்கள் இதை அனுப்புவதன் மூலம் உரையாடலைத் தொடரலாம் `previous_response_id` அல்லது ஒரு `conversation` ID-ஐ. உங்கள் வரைபடம் LangGraph checkpointer மூலம் தொகுக்கப்பட்டிருந்தால், Foundry உரையாடல் நிலையை அந்தச் சோதனைச் சுட்டியுடன் இணைக்கிறது (உற்பத்திச் சூழலில் நீடித்த checkpointer-ஐப் பயன்படுத்தவும்; `MemorySaver` உள்ளூர் சோதனைக்கு இது போதுமானது).
- **மனிதர்-செயல்முறையில்-இணையும் முறை**: உங்கள் வரைபடம் LangGraph-ஐப் பயன்படுத்தினால் `interrupt()`, `ResponsesHostServer` நிலுவையிலுள்ள இடைநிறுத்தத்தை Responses உருப்படியாக வெளிப்படுத்துகிறது `function_call` / `mcp_approval_request` ; வாடிக்கையாளர்கள் பொருந்தும் ஒன்றைப் பயன்படுத்தி மீண்டும் தொடர்வார்கள் `function_call_output` / `mcp_approval_response`.
- **Foundry-க்கு வெளியிடுதல்**: இந்த உள்ளூர் `ResponsesHostServer` எடுத்துக்காட்டு மட்டும் Foundry வெளியீட்டு வார்ப்புரு அல்ல. உண்மையான வெளியீட்டிற்கு, தற்போதைய வழிமுறையைப் பின்பற்றவும் [ஹோஸ்ட் செய்யப்பட்ட முகவர் விரைவுத் தொடக்க வழிகாட்டி](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), அதன் LangChain-ஐத் தேர்ந்தெடுக்கவும்/LangGraph பாதையைப் பயன்படுத்தி, பராமரிக்கப்பட்டு வரும் [Foundry-யில் ஹோஸ்ட் செய்யப்பட்ட முகவர் மாதிரியைப் பயன்படுத்தவும்](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). வெளியீட்டிற்கு **Foundry Project Manager** பங்கு மற்றும் கூடுதல் திட்ட முன்நிபந்தனைகள் தேவை; வளங்களை ஏற்படுத்துவதற்கு முன் வார்ப்புருவை மதிப்பாய்வு செய்யவும்.

இந்த எடுத்துக்காட்டின் இயக்கக்கூடிய உள்ளூர் பதிப்பு இங்கே உள்ளது [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Invocations நெறிமுறை, தனிப்பயன் கோரிக்கை வடிவமைப்புகள் மற்றும் சரிசெய்தல் உள்ளிட்ட LangGraph ஹோஸ்டிங் பற்றிய முழுமையான வழிகாட்டிக்கு, இதைப் பார்க்கவும் [LangGraph முகவர்களை Foundry-யில் ஹோஸ்ட் செய்யப்பட்ட முகவர்களாக ஹோஸ்ட் செய்தல்](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## குறியீட்டு எடுத்துக்காட்டுகள் 

Microsoft Agent Framework-க்கான குறியீட்டு எடுத்துக்காட்டுகளை இந்தக் களஞ்சியத்தில் காணலாம்; அவை `xx-python-agent-framework` கீழ் `xx-dotnet-agent-framework` கோப்புகளாக உள்ளன.

## Microsoft Agent Framework பற்றி மேலும் கேள்விகள் உள்ளனவா?

இதில் இணையுங்கள் [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) மற்ற கற்றலாளர்களைச் சந்திக்கவும், ஆலோசனை நேரங்களில் பங்கேற்கவும், உங்கள் AI முகவர்கள் தொடர்பான கேள்விகளுக்குப் பதில்களைப் பெறவும்.
## முந்தைய பாடம்

[AI முகவர்களுக்கான நினைவகம்](../13-agent-memory/README.md)

## அடுத்த பாடம்

[கணினிப் பயன்பாட்டு முகவர்களை உருவாக்குதல் (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->