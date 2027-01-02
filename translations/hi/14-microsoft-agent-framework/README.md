# Microsoft Agent Framework की पड़ताल

![Agent Framework](../../../translated_images/hi/lesson-14-thumbnail.90df0065b9d234ee.webp)

### परिचय

इस पाठ में शामिल होंगे:

- Microsoft Agent Framework को समझना: मुख्य सुविधाएँ और उनका महत्व  
- Microsoft Agent Framework की मुख्य अवधारणाओं की पड़ताल
- उन्नत MAF पैटर्न: वर्कफ़्लो, मिडलवेयर और मेमोरी

## सीखने के लक्ष्य

इस पाठ को पूरा करने के बाद, आप जानेंगे कि कैसे:

- Microsoft Agent Framework का उपयोग करके प्रोडक्शन के लिए तैयार AI एजेंट बनाएँ
- अपने एजेंटिक उपयोग मामलों में Microsoft Agent Framework की मुख्य सुविधाएँ लागू करें
- वर्कफ़्लो, मिडलवेयर और ऑब्ज़र्वेबिलिटी सहित उन्नत पैटर्न का उपयोग करें

## कोड के नमूने 

के लिए कोड नमूने [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) इस रिपॉज़िटरी में यहाँ मिल सकते हैं `xx-python-agent-framework` और `xx-dotnet-agent-framework` फ़ाइलों में।

## Microsoft Agent Framework को समझना

![Framework का परिचय](../../../translated_images/hi/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI एजेंट बनाने के लिए Microsoft का एकीकृत फ़्रेमवर्क है। यह प्रोडक्शन और अनुसंधान, दोनों परिवेशों में दिखने वाले एजेंटिक उपयोग मामलों की व्यापक विविधता को पूरा करने की सुविधा देता है, जिनमें शामिल हैं:

- **क्रमिक एजेंट ऑर्केस्ट्रेशन** ऐसे परिदृश्यों में जहाँ चरण-दर-चरण वर्कफ़्लो की आवश्यकता होती है।
- **समवर्ती ऑर्केस्ट्रेशन** ऐसे परिदृश्यों में जहाँ एजेंटों को एक ही समय पर कार्य पूरे करने होते हैं।
- **ग्रुप चैट ऑर्केस्ट्रेशन** ऐसे परिदृश्यों में जहाँ एजेंट किसी एक कार्य पर मिलकर सहयोग कर सकते हैं।
- **हैंडऑफ़ ऑर्केस्ट्रेशन** ऐसे परिदृश्यों में जहाँ उपकार्य पूरे होने पर एजेंट एक-दूसरे को कार्य सौंपते हैं।
- **मैग्नेटिक ऑर्केस्ट्रेशन** ऐसे परिदृश्यों में जहाँ एक प्रबंधक एजेंट कार्य-सूची बनाता और संशोधित करता है तथा कार्य पूरा करने के लिए उप-एजेंटों के समन्वय का प्रबंधन करता है।

प्रोडक्शन में AI एजेंट उपलब्ध कराने के लिए, MAF में ये सुविधाएँ भी शामिल हैं:

- **ऑब्ज़र्वेबिलिटी** OpenTelemetry के उपयोग से, जहाँ AI एजेंट की हर कार्रवाई—जिसमें टूल इनवोकेशन, ऑर्केस्ट्रेशन के चरण, रीजनिंग फ़्लो और Microsoft Foundry डैशबोर्ड के ज़रिए प्रदर्शन की निगरानी शामिल हैं।
- **सुरक्षा** एजेंटों को सीधे Microsoft Foundry पर होस्ट करके, जिसमें भूमिका-आधारित पहुँच, निजी डेटा प्रबंधन और अंतर्निहित सामग्री सुरक्षा जैसे सुरक्षा नियंत्रण शामिल हैं।
- **स्थायित्व** क्योंकि एजेंट थ्रेड और वर्कफ़्लो रुक सकते हैं, फिर से शुरू हो सकते हैं और त्रुटियों से उबर सकते हैं, जिससे लंबे समय तक चलने वाली प्रक्रियाएँ संभव होती हैं।
- **नियंत्रण** क्योंकि ह्यूमन-इन-द-लूप वर्कफ़्लो समर्थित हैं, जहाँ कार्यों को मानव अनुमोदन आवश्यक होने के रूप में चिह्नित किया जाता है।

Microsoft Agent Framework का ध्यान इंटरऑपरेबिलिटी पर भी है, जिसके लिए यह:

- **क्लाउड-निरपेक्ष है** - एजेंट कंटेनरों में, ऑन-प्रिमाइसेस और कई अलग-अलग क्लाउड पर चल सकते हैं।
- **प्रदाता-निरपेक्ष है** - एजेंट आपके पसंदीदा SDK के ज़रिए बनाए जा सकते हैं, जिनमें Azure OpenAI और OpenAI शामिल हैं
- **ओपन मानकों को एकीकृत करता है** - एजेंट Agent-to-Agent जैसे प्रोटोकॉल(A2A) और Model Context Protocol (MCP) का उपयोग करके दूसरे एजेंटों और टूलों को खोज और इस्तेमाल कर सकते हैं।
- **प्लगइन और कनेक्टर** - Microsoft Fabric, SharePoint, Pinecone और Qdrant जैसी डेटा और मेमोरी सेवाओं से कनेक्शन बनाए जा सकते हैं।

आइए देखें कि Microsoft Agent Framework की कुछ मुख्य अवधारणाओं पर ये सुविधाएँ कैसे लागू होती हैं।

अपना Microsoft Agent Framework कोड स्थानीय रूप से चलाएँ, इसे होस्ट किए गए एजेंट के रूप में Microsoft Foundry पर डिप्लॉय करें, या इसे Foundry प्रॉम्प्ट एजेंट से कनेक्ट करें। प्रॉम्प्ट एजेंट का उपयोग करने पर Foundry उस एजेंट का ऑर्केस्ट्रेशन चलाता है; होस्ट किया गया एजेंट डिप्लॉय करने पर आपका कोड ऑर्केस्ट्रेशन संभालता है, जबकि Foundry होस्टिंग का प्रबंधन करता है। देखें [पाठ 02 में Microsoft एजेंट प्रकारों का संक्षिप्त परिचय](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ताकि आप अपने फ़्रेमवर्क के चुनाव को रनटाइम और होस्टिंग के चुनाव से अलग रख सकें।

## Microsoft Agent Framework की मुख्य अवधारणाएँ

### एजेंट

![Agent Framework](../../../translated_images/hi/agent-components.410a06daf87b4fef.webp)

**एजेंट बनाना**

एजेंट बनाने के लिए इनफ़रेंस सेवा परिभाषित करें (LLM प्रदाता),
AI एजेंट के लिए निर्देशों का एक सेट और एक निर्धारित `name`.
कोर्स की निर्भरताएँ इंस्टॉल करें और अपना Microsoft Foundry प्रोजेक्ट कॉन्फ़िगर करें
चलाने से पहले [कोर्स की सेटअप गाइड](../00-course-setup/README.md) का उपयोग करके
इन उदाहरणों को।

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

अलग Azure OpenAI एंडपॉइंट के लिए देखें [पाठ 2 का Azure OpenAI नमूना](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework में दो OpenAI क्लाइंट भी शामिल हैं। उनके बीच अंतर इस बात का है कि वे कौन-सा
API कॉल करते हैं:

• **`OpenAIChatClient`**: Responses API का उपयोग करता है—यह नया API है, जिसे यह कोर्स एजेंटों और टूलों के लिए इस्तेमाल करता है।

• **`OpenAIChatCompletionClient`**: Chat Completions API का उपयोग करता है—यह पुराना “संदेश भेजें, संदेश पाएँ” API है, जिसका इस्तेमाल अब भी कई मौजूदा ऐप करते हैं।

इस कोर्स में, दोनों क्लाइंट Microsoft Foundry में मॉडल डिप्लॉयमेंट से कनेक्ट होते हैं। उन्हें पास करें
को `azure_endpoint` और `credential`का उपयोग करके, `AZURE_OPENAI_ENDPOINT` और
`AZURE_OPENAI_DEPLOYMENT` से प्राप्त मानों का उपयोग करें [कोर्स की सेटअप गाइड](../00-course-setup/README.md):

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

अगर आप तय नहीं कर पा रहे हैं कि किसे चुनें, तो चुनें `OpenAIChatClient`। `model` मान आपके Foundry डिप्लॉयमेंट का
नाम है, इसलिए यह इसके अनुसार चलता है
[Foundry मॉडल रिटायरमेंट शेड्यूल](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
न कि OpenAI के।

OpenAI-संगत Chat Completions एंडपॉइंट के लिए, उसका बेस URL और मॉडल निर्दिष्ट करें।
यह [MiniMax](https://platform.minimaxi.com/) उदाहरण भी यह आवश्यक करता है `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A प्रोटोकॉल का उपयोग करने वाले रिमोट एजेंटों के लिए, देखें [पाठ 11 का A2A नमूना](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**एजेंट चलाना**

पूरी प्रतिक्रिया के लिए उपयोग करें `agent.run()` । अपडेट आते ही पाने के लिए,
पर क्रम से चलें `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

हर एजेंट रन में पैरामीटर अनुकूलित करने के विकल्प भी हो सकते हैं, जैसे `max_tokens` एजेंट द्वारा उपयोग किया गया `tools` वे टूल जिन्हें एजेंट कॉल कर सकता है, और यहाँ तक कि `model` एजेंट के लिए उपयोग किया गया स्वयं मॉडल।

यह उन मामलों में उपयोगी है जहाँ उपयोगकर्ता का कार्य पूरा करने के लिए खास मॉडल या टूल आवश्यक हों।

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

उपयोग करें `agent.create_session()` और हर रन में वही सत्र पास करें, ताकि
बातचीत की स्थिति अलग-अलग चरणों में बनी रहे। बिना सत्र के किया गया रन संदर्भ साझा नहीं करता
किसी बाद के रन के साथ।

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

इसके बाद आप सत्र को क्रमबद्ध करके बाद में उपयोग के लिए संग्रहित कर सकते हैं:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**एजेंट मिडलवेयर**

उपयोगकर्ता के कार्य पूरे करने के लिए एजेंट टूल और LLM के साथ इंटरैक्ट करते हैं। कुछ परिदृश्यों में, हम इन इंटरैक्शन के बीच में कार्रवाई करना या उन्हें ट्रैक करना चाहते हैं। एजेंट मिडलवेयर हमें यह करने देता है:

*फ़ंक्शन मिडलवेयर*

यह मिडलवेयर एजेंट और उसके द्वारा कॉल किए जाने वाले फ़ंक्शन/टूल के बीच कार्रवाई करने देता है। इसका एक उदाहरण है फ़ंक्शन कॉल को लॉग करना।

नीचे दिए गए कोड में `next` यह तय करता है कि अगला मिडलवेयर कॉल किया जाए या वास्तविक फ़ंक्शन।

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

यह मिडलवेयर एजेंट और LLM को भेजे जाने वाले अनुरोधों के बीच कार्रवाई करने या लॉग करने देता है।

इसमें महत्वपूर्ण जानकारी होती है, जैसे `messages` जो AI सेवा को भेजे जा रहे हैं।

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

में [Agent Memory पाठ](../13-agent-memory/README.md)आपने देखा कि मेमोरी क्यों महत्वपूर्ण है:
इससे एजेंट को आपकी बताई बातें याद रहती हैं, इसलिए आपको उन्हें दोहराना नहीं पड़ता।
Microsoft Agent Framework मेमोरी के लिए तीन बुनियादी घटक देता है, और हर घटक
पिछले घटक पर आधारित है। आपको तीनों की एक साथ ज़रूरत नहीं है। सत्रों से शुरुआत करें और
जब आपके एजेंट को ज़रूरत हो, तब दूसरे घटक जोड़ें।

*सत्रों के साथ अल्पकालिक मेमोरी*

एक **सत्र** एक बातचीत का इतिहास रखता है। इसे उस नोटपैड की तरह समझें जिसे एजेंट
आपकी बातचीत के दौरान अपने पास रखता है। आपने ऊपर एजेंट सत्र अनुभाग में सत्र देखे:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

इसे सेटअप करने के लिए कुछ अतिरिक्त नहीं करना होता। Agent Framework सत्र में संदेशों को
आपके लिए, एक अंतर्निहित **इतिहास प्रदाता** (का उपयोग करके रखता है—यह एक ऐसा घटक है जो संदेशों को लोड और सेव करता है)
जिसे कहा जाता है `InMemoryHistoryProvider`. यह नोटपैड केवल तब तक रहता है, जब तक आपका प्रोग्राम चलता है।

*बातचीत को बाद के लिए सहेजना*

ऐप रीस्टार्ट होने के बाद बातचीत जारी रखने के लिए, सत्र को सेव करें और फिर से लोड करें।
`to_dict()` सत्र और उसके इतिहास को साधारण डेटा में बदल देता है, जिसे आप JSON के रूप में संग्रहित कर सकते हैं:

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

एजेंट “Lisbon” का जवाब दे सकता है, क्योंकि पुनर्स्थापित सत्र में पहले के
संदेश अब भी मौजूद हैं। आमतौर पर वास्तविक ऐप में हर उपयोगकर्ता का एक सहेजा हुआ सत्र स्थानीय फ़ाइल के बजाय
डेटाबेस में रखा जाएगा।

*कॉन्टेक्स्ट प्रदाताओं के साथ दीर्घकालिक मेमोरी*

कभी-कभी एजेंट को कोई तथ्य अलग-अलग *बातचीतों* में याद रखना चाहिए, जैसे किसी
यात्री की पसंदीदा सीट। एक **कॉन्टेक्स्ट प्रदाता** यह काम करता है। यह एक छोटी-सी क्लास है, जिसमें
दो हुक होते हैं जिन्हें Agent Framework हर रन पर कॉल करता है:

• **`before_run`**: मॉडल को कॉल करने से पहले चलता है। एजेंट को याद रखने योग्य बातें जोड़ने के लिए इसका उपयोग करें, जैसे “इस यात्री को खिड़की वाली सीट पसंद है।”

• **`after_run`**: मॉडल के जवाब के बाद चलता है। रखने योग्य नए तथ्य पहचानने के लिए इसका उपयोग करें।

यहाँ एक छोटा प्रदाता है, जो एक तरह की पसंद याद रखता है:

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

इसे इस्तेमाल करने के लिए, प्रदाता को पास करें `as_agent()` उसी `client` के साथ जिसे आपने इस पाठ की
शुरुआत में बनाया था:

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

दूसरा रन नया सत्र शुरू करता है, इसलिए वह पहली बातचीत नहीं देख सकता। फिर भी
एजेंट खिड़की वाली सीट सुझाता है, क्योंकि `before_run` ने सहेजी गई पसंद को अपने निर्देशों में
जोड़ दिया। सत्र पहले की तरह काम करते रहते हैं: Agent Framework अपने-आप अंतर्निहित
इतिहास प्रदाता जोड़ता है, जब तक कि आप अपना प्रदाता न दें।

इस उदाहरण में सभी उपयोगकर्ताओं की पसंद मेमोरी में रखी जाती हैं, जो सीखने के लिए ठीक है।
वास्तविक ऐप में आप उन्हें हर उपयोगकर्ता के लिए डेटाबेस में सहेजेंगे। तैयार मेमोरी सेवाएँ
इसी तरह जुड़ती हैं। उदाहरण के लिए, वैकल्पिक `agent-framework-mem0` पैकेज (एक प्रीरिलीज़ संस्करण है
लेखन के समय) प्रदान करता है `Mem0ContextProvider`, जो मेमोरी को इसमें संग्रहित करता है
[Mem0](../13-agent-memory/README.md#mem0).

**एजेंट ऑब्ज़र्वेबिलिटी**

विश्वसनीय और रखरखाव योग्य एजेंटिक सिस्टम बनाने के लिए ऑब्ज़र्वेबिलिटी महत्वपूर्ण है। बेहतर ऑब्ज़र्वेबिलिटी के लिए MAF, ट्रेसिंग और मेट्रिक्स उपलब्ध कराने हेतु OpenTelemetry के साथ एकीकृत होता है।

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

MAF ऐसे पूर्वनिर्धारित चरणों वाले वर्कफ़्लो प्रदान करता है जो किसी कार्य को पूरा करते हैं और उन चरणों में AI एजेंटों को घटकों के रूप में शामिल करते हैं।

वर्कफ़्लो अलग-अलग घटकों से बने होते हैं, जो नियंत्रण प्रवाह को बेहतर ढंग से संभालने देते हैं। वर्कफ़्लो ये सुविधाएँ भी देते हैं **बहु-एजेंट ऑर्केस्ट्रेशन** और **चेकपॉइंटिंग** ताकि वर्कफ़्लो की स्थितियाँ सहेजी जा सकें।

वर्कफ़्लो के मुख्य घटक हैं:

**एक्ज़ीक्यूटर**

एक्ज़ीक्यूटर इनपुट संदेश प्राप्त करते हैं, उन्हें सौंपे गए कार्य करते हैं और फिर आउटपुट संदेश बनाते हैं। इससे बड़े कार्य को पूरा करने की दिशा में वर्कफ़्लो आगे बढ़ता है। एक्ज़ीक्यूटर AI एजेंट या कस्टम लॉजिक हो सकते हैं।

**एज**

एज का उपयोग वर्कफ़्लो में संदेशों के प्रवाह को परिभाषित करने के लिए किया जाता है। ये हो सकते हैं:

*डायरेक्ट एज* - एक्ज़ीक्यूटरों के बीच सरल, एक-से-एक कनेक्शन:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*कंडीशनल एज* - किसी शर्त के पूरा होने पर सक्रिय होते हैं। उदाहरण के लिए, होटल के कमरे उपलब्ध न होने पर एक एक्ज़ीक्यूटर अन्य विकल्प सुझा सकता है।

*स्विच-केस एज* - निर्धारित शर्तों के आधार पर संदेशों को अलग-अलग एक्ज़ीक्यूटरों तक भेजते हैं। उदाहरण के लिए, यदि यात्रा करने वाले ग्राहक को प्राथमिकता वाली पहुँच है, तो उनके कार्य किसी दूसरे वर्कफ़्लो से संभाले जाएँगे।

*फ़ैन-आउट एज* - एक संदेश कई लक्ष्यों को भेजते हैं।

*फ़ैन-इन एज* - अलग-अलग एक्ज़ीक्यूटरों से कई संदेश इकट्ठा करके एक लक्ष्य तक भेजते हैं।

**इवेंट**

वर्कफ़्लो की बेहतर ऑब्ज़र्वेबिलिटी के लिए, MAF निष्पादन के दौरान उपयोग होने वाले अंतर्निहित इवेंट देता है, जिनमें शामिल हैं:

- `WorkflowStartedEvent`  - वर्कफ़्लो का निष्पादन शुरू होता है
- `WorkflowOutputEvent` - वर्कफ़्लो आउटपुट देता है
- `WorkflowErrorEvent` - वर्कफ़्लो में त्रुटि आती है
- `ExecutorInvokeEvent`  - एक्ज़ीक्यूटर प्रोसेसिंग शुरू करता है
- `ExecutorCompleteEvent`  - एक्ज़ीक्यूटर प्रोसेसिंग पूरी करता है
- `RequestInfoEvent` - अनुरोध जारी किया जाता है

## उन्नत MAF पैटर्न

ऊपर के अनुभाग Microsoft Agent Framework की मुख्य अवधारणाओं को कवर करते हैं। अधिक जटिल एजेंट बनाते समय, इन उन्नत पैटर्न पर विचार करें:

- **मिडलवेयर संयोजन**: कई मिडलवेयर हैंडलर को श्रृंखला में जोड़ें (लॉगिंग, प्रमाणीकरण, दर-सीमा निर्धारण) एजेंट के व्यवहार पर बारीक नियंत्रण के लिए फ़ंक्शन और चैट मिडलवेयर का उपयोग करें।
- **वर्कफ़्लो चेकपॉइंटिंग**: लंबे समय तक चलने वाली एजेंट प्रक्रियाओं को सहेजने और फिर से शुरू करने के लिए वर्कफ़्लो इवेंट और क्रमबद्धता का उपयोग करें।
- **गतिशील टूल चयन**: हर क्वेरी के लिए केवल प्रासंगिक टूल प्रस्तुत करने हेतु, टूल विवरणों पर RAG को MAF के टूल रजिस्ट्रेशन के साथ मिलाएँ।
- **बहु-एजेंट हैंडऑफ़**: विशेषज्ञ एजेंटों के बीच हैंडऑफ़ व्यवस्थित करने के लिए वर्कफ़्लो एज और कंडीशनल रूटिंग का उपयोग करें।

## LangChain की होस्टिंग / Microsoft Foundry पर LangGraph एजेंट

Microsoft Agent Framework है **फ़्रेमवर्क-इंटरऑपरेबल** — आप MAF के साथ लिखे गए एजेंटों तक सीमित नहीं हैं। यदि आपके पास पहले से बना हुआ एजेंट है **LangChain** या **LangGraph**, तो आप इसे एक **Microsoft Foundry पर होस्ट किए गए एजेंट** के रूप में चला सकते हैं, ताकि Foundry आपके लिए रनटाइम, सत्रों, स्केलिंग, पहचान और प्रोटोकॉल एंडपॉइंट का प्रबंधन करे, जबकि आपके एजेंट का तर्क LangGraph में ही रहे।

यह `langchain_azure_ai.agents.hosting` पैकेज का उपयोग करके किया जाता है, जो Foundry पर होस्ट किए गए एजेंटों द्वारा उपयोग किए जाने वाले समान प्रोटोकॉल पर एक संकलित LangGraph ग्राफ़ उपलब्ध कराता है।

**1. होस्टिंग एक्स्ट्रा इंस्टॉल करें:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

यह `hosting` एक्स्ट्रा Foundry प्रोटोकॉल लाइब्रेरी इंस्टॉल करता है: `azure-ai-agentserver-responses` (OpenAI-संगत `/responses` एंडपॉइंट) और `azure-ai-agentserver-invocations` (सामान्य `/invocations` एंडपॉइंट).

**2. होस्टिंग प्रोटोकॉल चुनें:**

| प्रोटोकॉल | होस्ट क्लास | एंडपॉइंट | कब उपयोग करें |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | आप OpenAI-संगत चैट, स्ट्रीमिंग, रिस्पॉन्स इतिहास और बातचीत को क्रमबद्ध रखने की सुविधा चाहते हैं — संवादात्मक एजेंटों के लिए यह अनुशंसित डिफ़ॉल्ट है। |
| **Invocations** | `InvocationsHostServer` | `/invocations` | आपको कस्टम JSON आकार, webhook-शैली का एंडपॉइंट या गैर-संवादात्मक प्रोसेसिंग चाहिए। |

चूँकि **Foundry में एजेंट-शैली के विकास के लिए Responses API प्राथमिक API है**, इससे शुरुआत करें `ResponsesHostServer` अधिकांश एजेंटों के लिए।

**3. एनवायरनमेंट वैरिएबल कॉन्फ़िगर करें** (`az login` पहले, ताकि `DefaultAzureCredential` प्रमाणीकरण कर सके):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

जब एजेंट बाद में Foundry में होस्ट किए गए एजेंट के रूप में चलता है, तो प्लेटफ़ॉर्म इसे इंजेक्ट करता है `FOUNDRY_PROJECT_ENDPOINT` स्वचालित रूप से।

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

इसे स्थानीय रूप से चलाएँ `python main.py`, फिर एक Responses अनुरोध भेजें `http://localhost:8088/responses`.

**मुख्य व्यवहार:**

- **बातचीत**: क्लाइंट पास करके बातचीत जारी रखते हैं `previous_response_id` या एक `conversation` ID। यदि आपका ग्राफ़ LangGraph चेकपॉइंटर के साथ संकलित है, तो Foundry बातचीत की स्थिति को चेकपॉइंट से जोड़ता है (प्रोडक्शन में टिकाऊ चेकपॉइंटर का उपयोग करें; `MemorySaver` स्थानीय परीक्षण के लिए उपयुक्त है).
- **ह्यूमन-इन-द-लूप**: यदि आपका ग्राफ़ LangGraph का उपयोग करता है `interrupt()`, `ResponsesHostServer` तो यह लंबित इंटरप्ट को Responses `function_call` / `mcp_approval_request` आइटम के रूप में दिखाता है, और क्लाइंट उससे मेल खाने वाले आइटम के साथ आगे बढ़ते हैं `function_call_output` / `mcp_approval_response`.
- **Foundry पर डिप्लॉय करें**: यह स्थानीय `ResponsesHostServer` उदाहरण अपने आप में Foundry डिप्लॉयमेंट टेम्पलेट नहीं है। वास्तविक डिप्लॉयमेंट के लिए, मौजूदा [होस्ट किए गए एजेंट की क्विकस्टार्ट गाइड](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)का LangChain/LangGraph पथ चुनें और अनुरक्षित [Foundry पर होस्ट किए गए एजेंट का नमूना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)का उपयोग करें। डिप्लॉयमेंट के लिए **Foundry Project Manager** भूमिका और परियोजना से जुड़ी अतिरिक्त पूर्वापेक्षाएँ आवश्यक हैं; संसाधन उपलब्ध कराने से पहले टेम्पलेट की समीक्षा करें।

इस उदाहरण का चलाने योग्य स्थानीय संस्करण यहाँ उपलब्ध है: [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)। Invocations प्रोटोकॉल, कस्टम अनुरोध स्कीमा और समस्या-निवारण सहित, LangGraph होस्टिंग की पूरी जानकारी के लिए देखें [LangGraph एजेंटों को Foundry पर होस्ट किए गए एजेंट के रूप में होस्ट करें](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## कोड नमूने 

Microsoft Agent Framework के कोड नमूने इस रिपॉज़िटरी में इन फ़ाइलों के अंतर्गत मिल सकते हैं: `xx-python-agent-framework` और `xx-dotnet-agent-framework` फ़ाइलें।

## Microsoft Agent Framework के बारे में और प्रश्न हैं?

शामिल हों [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) अन्य शिक्षार्थियों से मिलने, कार्यालय समय में भाग लेने और अपने AI एजेंटों से जुड़े प्रश्नों के उत्तर पाने के लिए।
## पिछला पाठ

[AI एजेंटों के लिए मेमोरी](../13-agent-memory/README.md)

## अगला पाठ

[कंप्यूटर उपयोग करने वाले एजेंट बनाना (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->