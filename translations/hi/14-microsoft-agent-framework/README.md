# Microsoft Agent Framework का अन्वेषण

![एजेंट फ़्रेमवर्क](../../../translated_images/hi/lesson-14-thumbnail.90df0065b9d234ee.webp)

### परिचय

इस पाठ में शामिल होंगे:

- Microsoft Agent Framework को समझना: प्रमुख सुविधाएँ और उपयोगिता  
- Microsoft Agent Framework की प्रमुख अवधारणाओं का अन्वेषण
- उन्नत MAF पैटर्न: वर्कफ़्लो, मिडलवेयर और मेमोरी

## सीखने के लक्ष्य

इस पाठ को पूरा करने के बाद, आप जानेंगे कि कैसे:

- Microsoft Agent Framework का उपयोग करके उत्पादन-तैयार AI एजेंट बनाएँ
- अपने Agentic उपयोग मामलों में Microsoft Agent Framework की मुख्य सुविधाएँ लागू करें
- वर्कफ़्लो, मिडलवेयर और अवलोकनीयता सहित उन्नत पैटर्न का उपयोग करें

## कोड के उदाहरण 

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) के कोड उदाहरण इस रिपॉज़िटरी में `xx-python-agent-framework` और `xx-dotnet-agent-framework` फ़ाइलों के अंतर्गत मिल सकते हैं।

## Microsoft Agent Framework को समझना

![फ़्रेमवर्क का परिचय](../../../translated_images/hi/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI एजेंट बनाने के लिए Microsoft का एकीकृत फ़्रेमवर्क है। यह उत्पादन और अनुसंधान, दोनों परिवेशों में दिखने वाले एजेंटिक उपयोग मामलों की व्यापक विविधता को पूरा करने के लिए लचीलापन प्रदान करता है, जिनमें शामिल हैं:

- ऐसे परिदृश्यों में **अनुक्रमिक एजेंट ऑर्केस्ट्रेशन**, जहाँ चरण-दर-चरण वर्कफ़्लो की आवश्यकता होती है।
- ऐसे परिदृश्यों में **समवर्ती ऑर्केस्ट्रेशन**, जहाँ एजेंटों को एक ही समय पर कार्य पूरे करने होते हैं।
- ऐसे परिदृश्यों में **समूह चैट ऑर्केस्ट्रेशन**, जहाँ एजेंट किसी एक कार्य पर मिलकर सहयोग कर सकते हैं।
- ऐसे परिदृश्यों में **हैंडऑफ़ ऑर्केस्ट्रेशन**, जहाँ उप-कार्य पूरे होने पर एजेंट कार्य एक-दूसरे को सौंपते हैं।
- ऐसे परिदृश्यों में **मैग्नेटिक ऑर्केस्ट्रेशन**, जहाँ एक मैनेजर एजेंट कार्यों की सूची बनाता और संशोधित करता है तथा कार्य पूरा करने के लिए सबएजेंटों के समन्वय का प्रबंधन करता है।

उत्पादन में AI एजेंट उपलब्ध कराने के लिए, MAF में निम्न सुविधाएँ भी शामिल हैं:

- Microsoft Foundry डैशबोर्ड के माध्यम से OpenTelemetry का उपयोग करके **अवलोकनीयता**, जहाँ AI एजेंट की हर गतिविधि—जिसमें टूल का आह्वान, ऑर्केस्ट्रेशन के चरण, रीजनिंग फ़्लो और प्रदर्शन की निगरानी शामिल हैं—पर नज़र रखी जाती है।
- एजेंटों को Microsoft Foundry पर मूल रूप से होस्ट करके **सुरक्षा**, जिसमें भूमिका-आधारित पहुँच, निजी डेटा प्रबंधन और अंतर्निहित सामग्री सुरक्षा जैसे सुरक्षा नियंत्रण शामिल हैं।
- **स्थायित्व**, क्योंकि एजेंट थ्रेड और वर्कफ़्लो रुक सकते हैं, फिर से शुरू हो सकते हैं और त्रुटियों से उबर सकते हैं, जिससे लंबे समय तक चलने वाली प्रक्रियाएँ संभव होती हैं।
- **नियंत्रण**, क्योंकि ऐसे वर्कफ़्लो समर्थित हैं जिनमें मानव की भागीदारी होती है और कार्यों को मानव अनुमोदन की आवश्यकता वाले के रूप में चिह्नित किया जाता है।

Microsoft Agent Framework निम्नलिखित तरीकों से परस्पर-संचालनीय होने पर भी केंद्रित है:

- **क्लाउड-निरपेक्ष होना** - एजेंट कंटेनर में, ऑन-प्रिमाइसेस और कई अलग-अलग क्लाउड पर चल सकते हैं।
- **प्रदाता-निरपेक्ष होना** - एजेंट आपके पसंदीदा SDK के ज़रिए बनाए जा सकते हैं, जिसमें Azure OpenAI और OpenAI शामिल हैं।
- **खुले मानकों को एकीकृत करना** - एजेंट अन्य एजेंटों और टूलों को खोजने और उनका उपयोग करने के लिए Agent-to-Agent(A2A) और Model Context Protocol (MCP) जैसे प्रोटोकॉल का उपयोग कर सकते हैं।
- **प्लगइन और कनेक्टर** - Microsoft Fabric, SharePoint, Pinecone और Qdrant जैसी डेटा और मेमोरी सेवाओं से कनेक्शन बनाए जा सकते हैं।

आइए देखें कि Microsoft Agent Framework की कुछ मुख्य अवधारणाओं पर ये सुविधाएँ कैसे लागू होती हैं।

अपना Microsoft Agent Framework कोड स्थानीय रूप से चलाएँ, उसे होस्ट किए गए एजेंट के रूप में Microsoft Foundry पर तैनात करें, या उसे Foundry prompt agent से कनेक्ट करें। Prompt agent का उपयोग करने पर Foundry उस एजेंट का ऑर्केस्ट्रेशन चलाता है; होस्ट किया गया एजेंट तैनात करने पर आपका कोड ऑर्केस्ट्रेशन संभालता है, जबकि Foundry होस्टिंग का प्रबंधन करता है। अपने फ़्रेमवर्क के चुनाव को रनटाइम और होस्टिंग के विकल्पों से अलग समझने के लिए [पाठ 02 में Microsoft एजेंट के प्रकारों का एक नज़र में अवलोकन](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) देखें।

## Microsoft Agent Framework की मुख्य अवधारणाएँ

### एजेंट

![एजेंट फ़्रेमवर्क](../../../translated_images/hi/agent-components.410a06daf87b4fef.webp)

**एजेंट बनाना**

एजेंट बनाने के लिए inference service (LLM Provider), AI Agent द्वारा अनुसरण किए जाने वाले
निर्देशों का एक सेट और एक असाइन किया गया `name` परिभाषित किया जाता है।
उदाहरण चलाने से पहले, कोर्स की निर्भरताएँ इंस्टॉल करें और अपना Microsoft Foundry प्रोजेक्ट
[कोर्स सेटअप गाइड](../00-course-setup/README.md) का उपयोग करके कॉन्फ़िगर करें।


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

स्टैंडअलोन Azure OpenAI एंडपॉइंट के लिए, [पाठ 2 का Azure OpenAI उदाहरण](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) देखें।
यदि आप OpenAI का भी उपयोग करते हैं, तो अपने परिवेश में `OPENAI_API_KEY` सेट करें। `OpenAIChatClient`
Responses API का उपयोग करता है और `OpenAIChatCompletionClient` Chat Completions API का उपयोग करता है।

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI-संगत Chat Completions एंडपॉइंट के लिए, उसका base URL और मॉडल निर्दिष्ट करें।
इस [MiniMax](https://platform.minimaxi.com/) उदाहरण के लिए `MINIMAX_API_KEY` भी आवश्यक है।

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A प्रोटोकॉल का उपयोग करने वाले रिमोट एजेंटों के लिए, [पाठ 11 का A2A उदाहरण](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb) देखें।

**एजेंट चलाना**

पूरा जवाब पाने के लिए `agent.run()` का उपयोग करें। अपडेट आते ही पाने के लिए,
`agent.run(..., stream=True)` पर इटरेट करें।

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

प्रत्येक एजेंट रन में पैरामीटरों को अनुकूलित करने के विकल्प भी हो सकते हैं, जैसे एजेंट द्वारा उपयोग किया जाने वाला `max_tokens`, वह `tools` जिसे एजेंट कॉल कर सकता है, और यहाँ तक कि एजेंट के लिए स्वयं इस्तेमाल किया जाने वाला `model`।

यह उन मामलों में उपयोगी है जहाँ उपयोगकर्ता का कार्य पूरा करने के लिए विशिष्ट मॉडल या टूल आवश्यक होते हैं।

**टूल**

एजेंट परिभाषित करते समय भी टूल परिभाषित किए जा सकते हैं:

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

और एजेंट चलाते समय भी:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**एजेंट सत्र**

`agent.create_session()` का उपयोग करें और अलग-अलग टर्न के दौरान बातचीत की
स्थिति बनाए रखने के लिए हर रन में वही सत्र पास करें। बिना सत्र वाला रन बाद के किसी रन
के साथ संदर्भ साझा नहीं करता।

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

फिर आप सत्र को बाद में उपयोग के लिए संग्रहीत करने हेतु सीरियलाइज़ कर सकते हैं:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**एजेंट मिडलवेयर**

एजेंट उपयोगकर्ता के कार्य पूरे करने के लिए टूल और LLM के साथ इंटरैक्ट करते हैं। कुछ परिदृश्यों में, हम इन इंटरैक्शन के बीच कोई कार्रवाई करना या उन्हें ट्रैक करना चाहते हैं। एजेंट मिडलवेयर हमें यह करने देता है:

*फ़ंक्शन मिडलवेयर*

यह मिडलवेयर हमें एजेंट और उस फ़ंक्शन/टूल के बीच कोई कार्रवाई करने देता है जिसे वह कॉल करेगा। इसका उपयोग तब किया जा सकता है, जब आप फ़ंक्शन कॉल की लॉगिंग करना चाहें।

नीचे दिए गए कोड में `next` यह निर्धारित करता है कि अगला मिडलवेयर कॉल किया जाए या वास्तविक फ़ंक्शन।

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

*चैट मिडलवेयर*

यह मिडलवेयर हमें एजेंट और LLM को भेजे जाने वाले अनुरोधों के बीच कोई कार्रवाई करने या उसे लॉग करने देता है।

इसमें महत्वपूर्ण जानकारी शामिल होती है, जैसे AI सेवा को भेजे जा रहे `messages`।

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

**एजेंट मेमोरी**

`Agentic Memory` पाठ में बताया गया है कि अलग-अलग संदर्भों में एजेंट को काम करने में सक्षम बनाने के लिए मेमोरी एक महत्वपूर्ण तत्व है। MAF कई अलग-अलग प्रकार की मेमोरी प्रदान करता है:

*इन-मेमोरी स्टोरेज*

यह एप्लिकेशन के रनटाइम के दौरान सत्रों में संग्रहीत मेमोरी है।

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*स्थायी संदेश*

इस मेमोरी का उपयोग अलग-अलग सत्रों में बातचीत का इतिहास संग्रहीत करने के लिए किया जाता है। इसे `chat_message_store_factory` का उपयोग करके परिभाषित किया जाता है:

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

*डायनेमिक मेमोरी*

एजेंट चलाने से पहले यह मेमोरी संदर्भ में जोड़ी जाती है। इन मेमोरी को mem0 जैसी बाहरी सेवाओं में संग्रहीत किया जा सकता है:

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

**एजेंट अवलोकनीयता**

विश्वसनीय और रखरखाव योग्य एजेंटिक सिस्टम बनाने के लिए अवलोकनीयता महत्वपूर्ण है। बेहतर अवलोकनीयता के लिए MAF ट्रेसिंग और मीटर उपलब्ध कराने हेतु OpenTelemetry के साथ एकीकृत होता है।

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

### वर्कफ़्लो

MAF ऐसे पूर्व-निर्धारित चरणों वाले वर्कफ़्लो प्रदान करता है जो किसी कार्य को पूरा करते हैं और उन चरणों में घटकों के रूप में AI एजेंट शामिल करते हैं।

वर्कफ़्लो अलग-अलग घटकों से बने होते हैं जो नियंत्रण प्रवाह को बेहतर बनाते हैं। वर्कफ़्लो **मल्टी-एजेंट ऑर्केस्ट्रेशन** और **चेकपॉइंटिंग** को भी सक्षम करते हैं, ताकि वर्कफ़्लो की स्थितियाँ सहेजी जा सकें।

वर्कफ़्लो के मुख्य घटक हैं:

**एक्ज़ीक्यूटर**

एक्ज़ीक्यूटर इनपुट संदेश प्राप्त करते हैं, उन्हें सौंपे गए कार्य करते हैं और फिर आउटपुट संदेश तैयार करते हैं। इससे बड़े कार्य को पूरा करने की दिशा में वर्कफ़्लो आगे बढ़ता है। एक्ज़ीक्यूटर AI एजेंट या कस्टम लॉजिक हो सकते हैं।

**एज**

वर्कफ़्लो में संदेशों के प्रवाह को परिभाषित करने के लिए एज का उपयोग किया जाता है। ये हो सकते हैं:

*डायरेक्ट एज* - एक्ज़ीक्यूटरों के बीच सरल, एक-से-एक कनेक्शन:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*कंडीशनल एज* - किसी विशिष्ट शर्त के पूरा होने पर सक्रिय होते हैं। उदाहरण के लिए, जब होटल के कमरे उपलब्ध नहीं होते, तो एक्ज़ीक्यूटर अन्य विकल्प सुझा सकता है।

*स्विच-केस एज* - परिभाषित शर्तों के आधार पर संदेशों को अलग-अलग एक्ज़ीक्यूटरों तक भेजते हैं। उदाहरण के लिए, यदि यात्रा करने वाले ग्राहक को प्राथमिकता वाला एक्सेस है, तो उनके कार्य किसी अन्य वर्कफ़्लो के माध्यम से संभाले जाएँगे।

*फ़ैन-आउट एज* - एक संदेश को कई लक्ष्यों तक भेजते हैं।

*फ़ैन-इन एज* - अलग-अलग एक्ज़ीक्यूटरों से कई संदेश एकत्र करके एक लक्ष्य तक भेजते हैं।

**इवेंट**

वर्कफ़्लो की बेहतर अवलोकनीयता प्रदान करने के लिए, MAF निष्पादन हेतु अंतर्निहित इवेंट प्रदान करता है, जिनमें शामिल हैं:

- `WorkflowStartedEvent`  - वर्कफ़्लो का निष्पादन शुरू होता है
- `WorkflowOutputEvent` - वर्कफ़्लो एक आउटपुट तैयार करता है
- `WorkflowErrorEvent` - वर्कफ़्लो में कोई त्रुटि आती है
- `ExecutorInvokeEvent`  - एक्ज़ीक्यूटर प्रोसेसिंग शुरू करता है
- `ExecutorCompleteEvent`  -  एक्ज़ीक्यूटर प्रोसेसिंग पूरी करता है
- `RequestInfoEvent` - एक अनुरोध जारी किया जाता है

## उन्नत MAF पैटर्न

ऊपर दिए गए अनुभागों में Microsoft Agent Framework की मुख्य अवधारणाएँ शामिल हैं। अधिक जटिल एजेंट बनाते समय, इन उन्नत पैटर्न पर विचार करें:

- **मिडलवेयर कंपोज़िशन**: एजेंट के व्यवहार पर बारीक नियंत्रण पाने के लिए फ़ंक्शन और चैट मिडलवेयर का उपयोग करके कई मिडलवेयर हैंडलर (लॉगिंग, ऑथ, रेट-लिमिटिंग) को एक चेन में जोड़ें।
- **वर्कफ़्लो चेकपॉइंटिंग**: लंबे समय तक चलने वाली एजेंट प्रक्रियाओं को सहेजने और फिर से शुरू करने के लिए वर्कफ़्लो इवेंट और सीरियलाइज़ेशन का उपयोग करें।
- **डायनेमिक टूल चयन**: हर क्वेरी के लिए केवल प्रासंगिक टूल प्रस्तुत करने हेतु टूल विवरणों पर RAG को MAF के टूल रजिस्ट्रेशन के साथ जोड़ें।
- **मल्टी-एजेंट हैंडऑफ़**: विशेषज्ञ एजेंटों के बीच हैंडऑफ़ को ऑर्केस्ट्रेट करने के लिए वर्कफ़्लो एज और कंडीशनल रूटिंग का उपयोग करें।

## Microsoft Foundry पर LangChain / LangGraph एजेंट होस्ट करना

Microsoft Agent Framework **फ़्रेमवर्क-परस्पर-संचालनीय** है — आप केवल MAF से लिखे गए एजेंटों तक सीमित नहीं हैं। यदि आपके पास पहले से **LangChain** या **LangGraph** से बना कोई एजेंट है, तो आप उसे **Microsoft Foundry होस्ट किए गए एजेंट** के रूप में चला सकते हैं, ताकि Foundry आपके लिए रनटाइम, सत्र, स्केलिंग, पहचान और प्रोटोकॉल एंडपॉइंट का प्रबंधन करे, जबकि आपके एजेंट का लॉजिक LangGraph में ही रहे।

यह `langchain_azure_ai.agents.hosting` पैकेज से किया जाता है, जो संकलित LangGraph ग्राफ़ को उन्हीं प्रोटोकॉल पर उपलब्ध कराता है जिनका उपयोग Foundry होस्ट किए गए एजेंट करते हैं।

**1. होस्टिंग एक्स्ट्रा इंस्टॉल करें:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` एक्स्ट्रा Foundry प्रोटोकॉल लाइब्रेरी इंस्टॉल करता है: `azure-ai-agentserver-responses` (OpenAI-संगत `/responses` एंडपॉइंट) और `azure-ai-agentserver-invocations` (सामान्य `/invocations` एंडपॉइंट)।

**2. होस्टिंग प्रोटोकॉल चुनें:**

| प्रोटोकॉल | होस्ट क्लास | एंडपॉइंट | इसका उपयोग तब करें जब |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | आपको OpenAI-संगत चैट, स्ट्रीमिंग, रिस्पॉन्स हिस्ट्री और बातचीत को थ्रेड करने की सुविधा चाहिए — संवादात्मक एजेंटों के लिए यह सुझाया गया डिफ़ॉल्ट विकल्प है। |
| **Invocations** | `InvocationsHostServer` | `/invocations` | आपको कस्टम JSON शेप, वेबहुक-शैली का एंडपॉइंट या गैर-संवादात्मक प्रोसेसिंग चाहिए। |

चूँकि **Responses API, Foundry में एजेंट-शैली के विकास के लिए प्राथमिक API है**, इसलिए अधिकांश एजेंटों के लिए `ResponsesHostServer` से शुरुआत करें।

**3. परिवेश वेरिएबल कॉन्फ़िगर करें** (पहले `az login`, ताकि `DefaultAzureCredential` प्रमाणित हो सके):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

एजेंट बाद में Foundry में होस्ट किए गए एजेंट के रूप में चलने पर, प्लेटफ़ॉर्म `FOUNDRY_PROJECT_ENDPOINT` को अपने आप इंजेक्ट करता है।

**4. Responses प्रोटोकॉल पर LangGraph एजेंट उपलब्ध कराएँ:**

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

इसे `python main.py` के साथ स्थानीय रूप से चलाएँ, फिर `http://localhost:8088/responses` को Responses अनुरोध भेजें।

**मुख्य व्यवहार:**

- **बातचीत**: क्लाइंट `previous_response_id` या `conversation` ID पास करके बातचीत जारी रखते हैं। यदि आपका ग्राफ़ LangGraph चेकपॉइंटर के साथ संकलित है, तो Foundry बातचीत की स्थिति को चेकपॉइंट से जोड़ता है (उत्पादन में स्थायी चेकपॉइंटर का उपयोग करें; स्थानीय परीक्षण के लिए `MemorySaver` ठीक है)।
- **मानव की भागीदारी**: यदि आपका ग्राफ़ LangGraph `interrupt()` का उपयोग करता है, तो `ResponsesHostServer` लंबित इंटरप्ट को Responses `function_call` / `mcp_approval_request` आइटम के रूप में दिखाता है, और क्लाइंट उससे मेल खाने वाले `function_call_output` / `mcp_approval_response` के साथ आगे जारी रखते हैं।
- **Foundry पर तैनात करें**: यह स्थानीय `ResponsesHostServer` उदाहरण अपने आप में Foundry परिनियोजन टेम्पलेट नहीं है। वास्तविक परिनियोजन के लिए, मौजूदा [होस्ट किए गए एजेंट की क्विकस्टार्ट](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) का पालन करें, उसका LangChain/LangGraph पथ चुनें और रखरखाव किए गए [Foundry होस्ट किए गए एजेंट के उदाहरण](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) का उपयोग करें। परिनियोजन के लिए **Foundry Project Manager** भूमिका और प्रोजेक्ट की अतिरिक्त पूर्वापेक्षाएँ आवश्यक हैं; संसाधन उपलब्ध कराने से पहले टेम्पलेट की समीक्षा करें।

इस उदाहरण का चलने योग्य स्थानीय संस्करण [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) में है। Invocations प्रोटोकॉल, कस्टम अनुरोध स्कीमा और समस्या निवारण सहित, LangGraph होस्टिंग के संपूर्ण चरण-दर-चरण विवरण के लिए [LangGraph एजेंटों को Foundry होस्टेड एजेंट के रूप में होस्ट करें](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) देखें।

## कोड नमूने 

Microsoft Agent Framework के कोड नमूने इस रिपॉज़िटरी में `xx-python-agent-framework` और `xx-dotnet-agent-framework` फ़ाइलों के अंतर्गत मिल सकते हैं।

## Microsoft Agent Framework के बारे में और सवाल हैं?

अन्य शिक्षार्थियों से मिलने, कार्यालय समय में शामिल होने और अपने AI एजेंटों से जुड़े सवालों के जवाब पाने के लिए [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) से जुड़ें।
## पिछला पाठ

[AI एजेंटों के लिए मेमोरी](../13-agent-memory/README.md)

## अगला पाठ

[कंप्यूटर उपयोग एजेंट (CUA) बनाना](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->