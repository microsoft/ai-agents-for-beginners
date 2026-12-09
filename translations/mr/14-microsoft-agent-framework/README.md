# Microsoft Agent Framework चा शोध

![Agent Framework](../../../translated_images/mr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### परिचय

या धड्यात आपण शिकणार आहोत:

- Microsoft Agent Framework समजून घेणे: प्रमुख वैशिष्ट्ये आणि मूल्य  
- Microsoft Agent Framework मधील प्रमुख संकल्पनांचा शोध
- प्रगत MAF पॅटर्न: वर्कफ्लो, मिडलवेअर आणि मेमरी

## अभ्यासाची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर, तुम्हाला हे करता येईल:

- उत्पादनासाठी सज्ज AI एजंट तयार करणे
- तुमच्या एजंटिक वापराच्या प्रकरणांमध्ये Microsoft Agent Framework ची प्रमुख वैशिष्ट्ये लागू करणे
- वर्कफ्लो, मिडलवेअर आणि ऑब्झर्व्हेबिलिटी यांसारखे प्रगत पॅटर्न वापरणे

## कोड नमुने 

यासाठीचे कोड नमुने [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) या रेपॉझिटरीमध्ये येथे आढळतील: `xx-python-agent-framework` आणि `xx-dotnet-agent-framework` फाइल्स.

## Microsoft Agent Framework समजून घेणे

![Framework परिचय](../../../translated_images/mr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) हे AI एजंट तयार करण्यासाठी Microsoft चे एकीकृत फ्रेमवर्क आहे. उत्पादन आणि संशोधन या दोन्ही वातावरणांमध्ये आढळणाऱ्या विविध एजंटिक वापराच्या प्रकरणांना हाताळण्यासाठी ते लवचिकता देते, त्यात पुढील गोष्टींचा समावेश आहे:

- **क्रमिक एजंट ऑर्केस्ट्रेशन** ज्या परिस्थितींमध्ये टप्प्याटप्प्याने वर्कफ्लो आवश्यक असतात.
- **समांतर ऑर्केस्ट्रेशन** ज्या परिस्थितींमध्ये एजंटना एकाच वेळी कामे पूर्ण करावी लागतात.
- **ग्रुप चॅट ऑर्केस्ट्रेशन** ज्या परिस्थितींमध्ये एजंट एखाद्या कामावर एकत्र सहयोग करू शकतात.
- **हँडऑफ ऑर्केस्ट्रेशन** ज्या परिस्थितींमध्ये उपकामे पूर्ण झाल्यावर एजंट एकमेकांकडे काम सोपवतात.
- **मॅग्नेटिक ऑर्केस्ट्रेशन** ज्या परिस्थितींमध्ये व्यवस्थापक एजंट कामांची यादी तयार करून त्यात बदल करतो आणि काम पूर्ण करण्यासाठी उप-एजंटमधील समन्वय हाताळतो.

AI एजंटना उत्पादनात वापरण्यासाठी सज्ज करण्याकरिता, MAF मध्ये पुढील वैशिष्ट्यांचाही समावेश आहे:

- **ऑब्झर्व्हेबिलिटी** OpenTelemetry च्या वापराद्वारे, AI एजंटची प्रत्येक कृती—ज्यात टूल इनव्होकेशन, ऑर्केस्ट्रेशनच्या पायऱ्या, रिझनिंग फ्लो आणि Microsoft Foundry डॅशबोर्डद्वारे कार्यप्रदर्शनाचे निरीक्षण यांचा समावेश आहे.
- **सुरक्षा** एजंटना Microsoft Foundry वर स्थानिकरीत्या होस्ट करून; यात भूमिका-आधारित प्रवेश, खाजगी डेटाचे हाताळणे आणि अंगभूत सामग्री सुरक्षा यांसारखी सुरक्षा नियंत्रणे समाविष्ट आहेत.
- **टिकाऊपणा** एजंट थ्रेड्स आणि वर्कफ्लो थांबवता, पुन्हा सुरू करता आणि त्रुटींमधून पुनर्प्राप्त करता येतात, त्यामुळे दीर्घकाळ चालणाऱ्या प्रक्रिया शक्य होतात.
- **नियंत्रण** मानवी सहभाग असलेले वर्कफ्लो समर्थित आहेत; त्यात काही कामांना मानवी मंजुरी आवश्यक असल्याचे चिन्हांकित केले जाते.

Microsoft Agent Framework हे पुढील मार्गांनी परस्पर-सुसंगत राहण्यावरही लक्ष केंद्रित करते:

- **क्लाउड-निरपेक्ष असणे** - एजंट कंटेनरमध्ये, ऑन-प्रिमाइसेसवर आणि विविध क्लाउडवर चालू शकतात.
- **प्रदाता-निरपेक्ष असणे** - Azure OpenAI आणि OpenAI सह, तुमच्या पसंतीच्या SDK द्वारे एजंट तयार करता येतात
- **मुक्त मानकांचे एकत्रीकरण** - एजंट Agent-to-Agent सारखे प्रोटोकॉल वापरू शकतात(A2A) आणि Model Context Protocol (MCP) यांच्या मदतीने इतर एजंट आणि टूल्स शोधून वापरू शकतात.
- **प्लगइन्स आणि कनेक्टर्स** - Microsoft Fabric, SharePoint, Pinecone आणि Qdrant यांसारख्या डेटा व मेमरी सेवांशी कनेक्शन जोडता येतात.

Microsoft Agent Framework च्या काही मुख्य संकल्पनांमध्ये ही वैशिष्ट्ये कशी लागू होतात ते पाहूया.

तुमचा Microsoft Agent Framework कोड स्थानिकरीत्या चालवा, होस्ट केलेला एजंट म्हणून Microsoft Foundry वर तैनात करा किंवा Foundry prompt agent शी कनेक्ट करा. Prompt agent वापरल्यास Foundry त्या एजंटचे ऑर्केस्ट्रेशन चालवते; होस्ट केलेला एजंट तैनात केल्यास ऑर्केस्ट्रेशनची जबाबदारी तुमच्या कोडकडे असते, तर होस्टिंग Foundry सांभाळते. पाहा [धडा 02 मधील Microsoft एजंट प्रकारांचा झटपट आढावा](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) फ्रेमवर्कची निवड आणि रनटाइम व होस्टिंगच्या निवडी वेगळ्या ठरवण्यासाठी.

## Microsoft Agent Framework च्या मुख्य संकल्पना

### एजंट

![Agent Framework](../../../translated_images/mr/agent-components.410a06daf87b4fef.webp)

**एजंट तयार करणे**

एजंट तयार करण्यासाठी इन्फरन्स सेवा निश्चित केली जाते (LLM प्रदाता),
AI एजंटने पाळावयाच्या सूचनांचा संच आणि नियुक्त केलेले `name`.
कोर्सच्या अवलंबित्वांची स्थापना करा आणि तुमचा Microsoft Foundry प्रोजेक्ट कॉन्फिगर करा
वापरून [कोर्स सेटअप मार्गदर्शक](../00-course-setup/README.md) चालवण्यापूर्वी
ही उदाहरणे.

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

स्वतंत्र Azure OpenAI एंडपॉइंटसाठी, पाहा [धडा 2 मधील Azure OpenAI नमुना](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
तुम्ही OpenAI देखील वापरत असल्यास, तुमच्या वातावरणात सेट करा `OPENAI_API_KEY` तुमच्या वातावरणात. `OpenAIChatClient`
Responses API वापरते आणि `OpenAIChatCompletionClient` Chat Completions API वापरते.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI-सुसंगत Chat Completions एंडपॉइंटसाठी, त्याचा बेस URL आणि मॉडेल निर्दिष्ट करा.
हे [MiniMax](https://platform.minimaxi.com/) उदाहरणासाठी देखील आवश्यक आहे `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A प्रोटोकॉल वापरणाऱ्या रिमोट एजंटसाठी, पाहा [धडा 11 मधील A2A नमुना](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**एजंट चालवणे**

वापरा `agent.run()` पूर्ण प्रतिसादासाठी. अपडेट्स उपलब्ध होताच मिळवण्यासाठी,
यावर पुनरावृत्ती करा `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

प्रत्येक एजंट रनमध्ये पॅरामीटर्स सानुकूलित करण्याचे पर्यायही असू शकतात, उदाहरणार्थ `max_tokens` एजंटद्वारे वापरलेले `tools` तो एजंट कॉल करू शकणारे `model` एजंटसाठी वापरलेले

वापरकर्त्याचे काम पूर्ण करण्यासाठी विशिष्ट मॉडेल्स किंवा टूल्स आवश्यक असतील अशा परिस्थितींमध्ये हे उपयुक्त ठरते.

**टूल्स**

एजंट परिभाषित करतानाही टूल्स परिभाषित करता येतात:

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

आणि एजंट चालवतानाही:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**एजंट सत्रे**

वापरा `agent.create_session()` आणि प्रत्येक रनमध्ये तेच सत्र द्या, जेणेकरून
टर्न्सदरम्यान संभाषणाची स्थिती कायम राहील. सत्राशिवाय चालवलेल्या रनचा संदर्भ
नंतरच्या रनसोबत सामायिक होत नाही.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

त्यानंतर, सत्र नंतर वापरण्यासाठी सिरीयलाइझ करून साठवता येते:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**एजंट मिडलवेअर**

वापरकर्त्याची कामे पूर्ण करण्यासाठी एजंट टूल्स आणि LLM शी संवाद साधतात. काही परिस्थितींमध्ये, या संवादांदरम्यान कृती करायची किंवा त्यांचा मागोवा ठेवायचा असतो. एजंट मिडलवेअरद्वारे हे करता येते:

*फंक्शन मिडलवेअर*

हे मिडलवेअर एजंट आणि तो कॉल करणार असलेल्या फंक्शन/टूल यांच्यामध्ये कृती करण्याची परवानगी देते. फंक्शन कॉलची लॉगिंग करायची असल्यास, याचा उपयोग होऊ शकतो.

खालील कोडमध्ये, `next` पुढील मिडलवेअर की प्रत्यक्ष फंक्शन कॉल करायचे हे ठरवते.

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

*चॅट मिडलवेअर*

हे मिडलवेअर एजंट आणि LLM कडे जाणाऱ्या विनंत्यांदरम्यान कृती करण्याची किंवा लॉग ठेवण्याची परवानगी देते.

यात पुढीलसारखी महत्त्वाची माहिती असते: `messages` AI सेवेकडे पाठवली जाणारी.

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

**एजंट मेमरी**

धड्यात सांगितल्याप्रमाणे, `Agentic Memory` वेगवेगळ्या संदर्भांमध्ये एजंट कार्य करू शकण्यासाठी मेमरी हा महत्त्वाचा घटक आहे. MAF मध्ये मेमरीचे अनेक प्रकार आहेत:

*इन-मेमरी स्टोरेज*

अॅप्लिकेशन रनटाइमदरम्यान सत्रांमध्ये साठवलेली ही मेमरी असते.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*पर्सिस्टंट मेसेजेस*

वेगवेगळ्या सत्रांमधील संभाषणाचा इतिहास साठवण्यासाठी ही मेमरी वापरली जाते. ती पुढील वापरून परिभाषित केली जाते: `chat_message_store_factory` :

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

*डायनॅमिक मेमरी*

एजंट चालवण्यापूर्वी ही मेमरी संदर्भात जोडली जाते. ही मेमरी mem0 सारख्या बाह्य सेवांमध्ये साठवता येते:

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

**एजंट ऑब्झर्व्हेबिलिटी**

विश्वसनीय आणि देखभाल-सुलभ एजंटिक प्रणाली तयार करण्यासाठी ऑब्झर्व्हेबिलिटी महत्त्वाची आहे. अधिक चांगली ऑब्झर्व्हेबिलिटी मिळावी यासाठी MAF, ट्रेसिंग आणि मेटर्स पुरवण्यासाठी OpenTelemetry शी एकत्रित होते.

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

### वर्कफ्लो

MAF मध्ये काम पूर्ण करण्यासाठी पूर्वनिर्धारित पायऱ्या असलेले वर्कफ्लो उपलब्ध आहेत; या पायऱ्यांमध्ये AI एजंट घटक म्हणून समाविष्ट असतात.

वर्कफ्लो वेगवेगळ्या घटकांनी बनलेले असतात, ज्यामुळे नियंत्रण प्रवाह अधिक चांगल्या प्रकारे हाताळता येतो. वर्कफ्लोद्वारे पुढील गोष्टीही शक्य होतात: **मल्टी-एजंट ऑर्केस्ट्रेशन** आणि **चेकपॉइंटिंग** वर्कफ्लोची स्थिती जतन करण्यासाठी.

वर्कफ्लोचे मुख्य घटक असे आहेत:

**एक्झिक्यूटर्स**

एक्झिक्यूटर्स इनपुट संदेश घेतात, त्यांना नेमून दिलेली कामे करतात आणि आउटपुट संदेश तयार करतात. यामुळे मोठे काम पूर्ण करण्याच्या दिशेने वर्कफ्लो पुढे जातो. एक्झिक्यूटर AI एजंट किंवा कस्टम लॉजिक असू शकतो.

**एजेस**

वर्कफ्लोमध्ये संदेशांचा प्रवाह परिभाषित करण्यासाठी एजेस वापरले जातात. त्यांचे प्रकार असे असू शकतात:

*डायरेक्ट एजेस* - एक्झिक्यूटर्समधील साधे एकास-एक कनेक्शन:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*कंडिशनल एजेस* - विशिष्ट अट पूर्ण झाल्यावर सक्रिय होतात. उदाहरणार्थ, हॉटेलमधील खोल्या उपलब्ध नसल्यास, एक्झिक्यूटर इतर पर्याय सुचवू शकतो.

*स्विच-केस एजेस* - परिभाषित अटींनुसार संदेश वेगवेगळ्या एक्झिक्यूटर्सकडे पाठवतात. उदाहरणार्थ, प्रवास करणाऱ्या ग्राहकाला प्राधान्य प्रवेश असल्यास, त्याची कामे दुसऱ्या वर्कफ्लोद्वारे हाताळली जातील.

*फॅन-आउट एजेस* - एक संदेश अनेक लक्ष्यांकडे पाठवतात.

*फॅन-इन एजेस* - वेगवेगळ्या एक्झिक्यूटर्सकडून आलेले अनेक संदेश गोळा करून एका लक्ष्याकडे पाठवतात.

**इव्हेंट्स**

वर्कफ्लोची ऑब्झर्व्हेबिलिटी अधिक चांगली करण्यासाठी, MAF मध्ये अंमलबजावणीदरम्यान घडणाऱ्या इव्हेंट्स अंगभूत स्वरूपात उपलब्ध आहेत, त्यात पुढील गोष्टींचा समावेश आहे:

- `WorkflowStartedEvent`  - वर्कफ्लोची अंमलबजावणी सुरू होते
- `WorkflowOutputEvent` - वर्कफ्लो आउटपुट तयार करतो
- `WorkflowErrorEvent` - वर्कफ्लोमध्ये त्रुटी येते
- `ExecutorInvokeEvent`  - एक्झिक्यूटर प्रक्रिया सुरू करतो
- `ExecutorCompleteEvent`  - एक्झिक्यूटर प्रक्रिया पूर्ण करतो
- `RequestInfoEvent` - विनंती पाठवली जाते

## प्रगत MAF पॅटर्न

वरील विभागांमध्ये Microsoft Agent Framework च्या प्रमुख संकल्पना दिल्या आहेत. अधिक गुंतागुंतीचे एजंट तयार करताना, पुढील प्रगत पॅटर्नचा विचार करा:

- **मिडलवेअरचे संयोजन**: अनेक मिडलवेअर हँडलर्सची साखळी तयार करा (लॉगिंग, ऑथेंटिकेशन, रेट-लिमिटिंग) एजंटच्या वर्तनावर बारकाईने नियंत्रण ठेवण्यासाठी फंक्शन आणि चॅट मिडलवेअर वापरून.
- **वर्कफ्लो चेकपॉइंटिंग**: दीर्घकाळ चालणाऱ्या एजंट प्रक्रिया जतन आणि पुन्हा सुरू करण्यासाठी वर्कफ्लो इव्हेंट्स आणि सिरीयलायझेशन वापरा.
- **डायनॅमिक टूल निवड**: प्रत्येक क्वेरीसाठी फक्त संबंधित टूल्स दाखवण्यासाठी, टूल वर्णनांवरील RAG आणि MAF चे टूल रजिस्ट्रेशन एकत्र वापरा.
- **मल्टी-एजंट हँडऑफ**: विशेषीकृत एजंटमधील हँडऑफ ऑर्केस्ट्रेट करण्यासाठी वर्कफ्लो एजेस आणि कंडिशनल रूटिंग वापरा.

## LangChain एजंट होस्ट करणे / Microsoft Foundry वर LangGraph एजंट

Microsoft Agent Framework हे **फ्रेमवर्क-परस्पर-सुसंगत** आहे—तुम्ही MAF वापरून लिहिलेल्या एजंटपुरते मर्यादित नाही. तुमच्याकडे आधीपासून तयार केलेला एजंट **LangChain** किंवा **LangGraph**, मध्ये असल्यास, तुम्ही त्याला **Microsoft Foundry होस्टेड एजंट** म्हणून चालवू शकता. त्यामुळे Foundry तुमच्यासाठी रनटाइम, सत्रे, स्केलिंग, ओळख आणि प्रोटोकॉल एंडपॉइंट्स व्यवस्थापित करते, तर तुमचे एजंट लॉजिक LangGraph मध्येच राहते.

हे पुढील `langchain_azure_ai.agents.hosting` पॅकेजद्वारे केले जाते. हे पॅकेज, Foundry होस्टेड एजंट वापरत असलेल्या त्याच प्रोटोकॉलद्वारे कंपाइल केलेला LangGraph ग्राफ उपलब्ध करून देते.

**1. होस्टिंग एक्स्ट्रा इन्स्टॉल करा:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

हे `hosting` एक्स्ट्रा Foundry प्रोटोकॉल लायब्ररी इन्स्टॉल करते: `azure-ai-agentserver-responses` (OpenAI-सुसंगत `/responses` एंडपॉइंट) आणि `azure-ai-agentserver-invocations` (सर्वसाधारण `/invocations` एंडपॉइंट).

**2. होस्टिंग प्रोटोकॉल निवडा:**

| प्रोटोकॉल | होस्ट क्लास | एंडपॉइंट | कधी वापरावे |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | तुम्हाला OpenAI-सुसंगत चॅट, स्ट्रीमिंग, प्रतिसाद इतिहास आणि संभाषण थ्रेडिंग हवे असल्यास—संभाषणात्मक एजंटसाठी शिफारस केलेला डीफॉल्ट पर्याय. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | तुम्हाला कस्टम JSON रचना, वेबहुक-शैलीतील एंडपॉइंट किंवा गैर-संभाषणात्मक प्रक्रिया हवी असल्यास. |

कारण **Foundry मधील एजंट-शैलीच्या विकासासाठी Responses API हे प्राथमिक API आहे**, म्हणून सुरुवात करा `ResponsesHostServer` बहुतेक एजंटसाठी.

**3. एन्व्हायर्नमेंट व्हेरिएबल्स कॉन्फिगर करा** (`az login` प्रथम, जेणेकरून `DefaultAzureCredential` प्रमाणीकरण करू शकेल):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

एजंट नंतर Foundry मध्ये होस्टेड एजंट म्हणून चालवल्यावर, प्लॅटफॉर्म हे इंजेक्ट करते `FOUNDRY_PROJECT_ENDPOINT` आपोआप.

**4. Responses प्रोटोकॉलद्वारे LangGraph एजंट उपलब्ध करा:**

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

स्थानिकरीत्या चालवा `python main.py`आणि नंतर Responses विनंती पाठवा `http://localhost:8088/responses`.

**महत्त्वाचे वर्तन:**

- **संभाषणे**: पुढील देऊन क्लायंट संभाषण सुरू ठेवतात `previous_response_id` किंवा `conversation` ID. तुमचा ग्राफ LangGraph चेकपॉइंटर वापरून कंपाइल केला असल्यास, Foundry संभाषणाची स्थिती चेकपॉइंटशी जोडते (उत्पादनात टिकाऊ चेकपॉइंटर वापरा; `MemorySaver` स्थानिक चाचणीसाठी योग्य आहे).
- **ह्युमन-इन-द-लूप**: तुमचा ग्राफ LangGraph वापरत असल्यास, `interrupt()`, `ResponsesHostServer` प्रलंबित इंटरप्ट Responses `function_call` / `mcp_approval_request` आयटम म्हणून उपलब्ध करते आणि क्लायंट जुळणारा `function_call_output` / `mcp_approval_response`.
- **सह पुन्हा सुरू करतात**: हे स्थानिक `ResponsesHostServer` उदाहरण स्वतःहून Foundry तैनातीचा टेम्पलेट नाही. प्रत्यक्ष तैनातीसाठी, सध्याच्या सूचनांचे पालन करा: [होस्टेड-एजंट क्विकस्टार्ट](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), त्यात LangChain/चा LangGraph मार्ग निवडा आणि देखभाल केलेला [Foundry होस्टेड-एजंट नमुना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)वापरा. तैनातीसाठी **Foundry Project Manager** भूमिका आणि प्रोजेक्टच्या इतर पूर्वतयारी आवश्यक आहेत; संसाधनांची तरतूद करण्यापूर्वी टेम्पलेट तपासा.

या उदाहरणाची चालवता येण्याजोगी स्थानिक आवृत्ती [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) येथे आहे. Invocations प्रोटोकॉल, सानुकूल विनंती स्कीमा आणि समस्या निवारण यांसह LangGraph होस्टिंगच्या संपूर्ण मार्गदर्शनासाठी, [LangGraph एजंटना Foundry होस्ट केलेले एजंट म्हणून होस्ट करा](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) पहा.

## कोड नमुने 

Microsoft Agent Framework साठीचे कोड नमुने या रेपॉझिटरीमध्ये `xx-python-agent-framework` आणि `xx-dotnet-agent-framework` फाइल्सखाली मिळू शकतात.

## Microsoft Agent Framework बद्दल आणखी प्रश्न आहेत?

इतर शिकणाऱ्यांना भेटण्यासाठी, कार्यालयीन वेळांना उपस्थित राहण्यासाठी आणि तुमच्या AI एजंट्सच्या प्रश्नांची उत्तरे मिळवण्यासाठी [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) मध्ये सामील व्हा.
## मागील धडा

[AI एजंट्ससाठी मेमरी](../13-agent-memory/README.md)

## पुढील धडा

[कॉम्प्युटर वापरणारे एजंट्स (CUA) तयार करणे](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->