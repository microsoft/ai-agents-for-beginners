# Microsoft Agent Framework का अन्वेषण

![Agent Framework](../../../translated_images/hi/lesson-14-thumbnail.90df0065b9d234ee.webp)

### परिचय

इस पाठ में शामिल होगा:

- Microsoft Agent Framework को समझना: मुख्य विशेषताएँ और महत्व  
- Microsoft Agent Framework की मुख्य अवधारणाओं का अन्वेषण
- उन्नत MAF पैटर्न: वर्कफ़्लो, मिडलवेयर और मेमोरी

## सीखने के लक्ष्य

इस पाठ को पूरा करने के बाद, आप जानेंगे कि कैसे:

- Microsoft Agent Framework का उपयोग करके प्रोडक्शन के लिए तैयार AI एजेंट बनाएँ
- अपने Agentic उपयोग मामलों में Microsoft Agent Framework की मुख्य सुविधाएँ लागू करें
- वर्कफ़्लो, मिडलवेयर और ऑब्ज़र्वेबिलिटी सहित उन्नत पैटर्न का उपयोग करें

## कोड नमूने 

के लिए कोड नमूने [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) इस रिपॉज़िटरी में यहाँ मिल सकते हैं `xx-python-agent-framework` और `xx-dotnet-agent-framework` फ़ाइलों में।

## Microsoft Agent Framework को समझना

![Framework का परिचय](../../../translated_images/hi/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI एजेंट बनाने के लिए Microsoft का एकीकृत फ़्रेमवर्क है। यह प्रोडक्शन और शोध परिवेशों में दिखने वाले एजेंट-आधारित उपयोग मामलों की विस्तृत विविधता को संबोधित करने की सुविधा देता है, जिनमें शामिल हैं:

- **अनुक्रमिक एजेंट ऑर्केस्ट्रेशन** ऐसे परिदृश्यों में जहाँ चरण-दर-चरण वर्कफ़्लो की आवश्यकता होती है।
- **समवर्ती ऑर्केस्ट्रेशन** ऐसे परिदृश्यों में जहाँ एजेंटों को एक ही समय में कार्य पूरे करने होते हैं।
- **ग्रुप चैट ऑर्केस्ट्रेशन** ऐसे परिदृश्यों में जहाँ एजेंट किसी एक कार्य पर मिलकर सहयोग कर सकते हैं।
- **हैंडऑफ़ ऑर्केस्ट्रेशन** ऐसे परिदृश्यों में जहाँ उपकार्य पूरे होने पर एजेंट एक-दूसरे को कार्य सौंपते हैं।
- **मैग्नेटिक ऑर्केस्ट्रेशन** ऐसे परिदृश्यों में जहाँ एक मैनेजर एजेंट कार्य-सूची बनाता और संशोधित करता है तथा कार्य पूरा करने के लिए सबएजेंटों के समन्वय का प्रबंधन करता है।

प्रोडक्शन में AI एजेंट उपलब्ध कराने के लिए, MAF में ये सुविधाएँ भी शामिल हैं:

- **ऑब्ज़र्वेबिलिटी** OpenTelemetry के उपयोग से, जहाँ AI एजेंट की हर गतिविधि—जिसमें टूल का आह्वान, ऑर्केस्ट्रेशन के चरण और तर्क-प्रक्रिया शामिल हैं—ट्रैक की जाती है, साथ ही Microsoft Foundry डैशबोर्ड के ज़रिए प्रदर्शन की निगरानी भी होती है।
- **सुरक्षा** एजेंटों को मूल रूप से Microsoft Foundry पर होस्ट करके, जिसमें भूमिका-आधारित पहुँच, निजी डेटा प्रबंधन और अंतर्निहित सामग्री सुरक्षा जैसे सुरक्षा नियंत्रण शामिल हैं।
- **दृढ़ता** क्योंकि एजेंट थ्रेड और वर्कफ़्लो रुक सकते हैं, फिर से शुरू हो सकते हैं और त्रुटियों से उबर सकते हैं, जिससे लंबे समय तक चलने वाली प्रक्रियाएँ संभव होती हैं।
- **नियंत्रण** क्योंकि ह्यूमन-इन-द-लूप वर्कफ़्लो समर्थित हैं, जहाँ कार्यों को मानव अनुमोदन की आवश्यकता वाले के रूप में चिह्नित किया जाता है।

Microsoft Agent Framework का ध्यान अंतर-संचालनीयता पर भी है, जिसके लिए यह:

- **क्लाउड-अज्ञेय है** - एजेंट कंटेनरों में, ऑन-प्रिमाइसेस और कई अलग-अलग क्लाउड पर चल सकते हैं।
- **प्रदाता-अज्ञेय है** - एजेंट आपके पसंदीदा SDK के ज़रिए बनाए जा सकते हैं, जिनमें Azure OpenAI और OpenAI शामिल हैं
- **ओपन मानकों को एकीकृत करता है** - एजेंट Agent-to-Agent जैसे प्रोटोकॉल का उपयोग कर सकते हैं(A2A) और Model Context Protocol (MCP) के ज़रिए अन्य एजेंटों और टूलों को खोजने और उनका उपयोग करने के लिए।
- **प्लगइन और कनेक्टर** - Microsoft Fabric, SharePoint, Pinecone और Qdrant जैसी डेटा और मेमोरी सेवाओं से कनेक्शन बनाए जा सकते हैं।

आइए देखें कि Microsoft Agent Framework की कुछ मुख्य अवधारणाओं में इन सुविधाओं का उपयोग कैसे होता है।

अपना Microsoft Agent Framework कोड स्थानीय रूप से चलाएँ, इसे Microsoft Foundry पर होस्ट किए गए एजेंट के रूप में डिप्लॉय करें, या इसे Foundry prompt agent से कनेक्ट करें। Prompt agent का उपयोग करने का मतलब है कि Foundry उस एजेंट का ऑर्केस्ट्रेशन चलाता है; होस्ट किया गया एजेंट डिप्लॉय करने का मतलब है कि ऑर्केस्ट्रेशन आपके कोड के नियंत्रण में रहता है, जबकि Foundry होस्टिंग का प्रबंधन करता है। समीक्षा करें [पाठ 02 में Microsoft एजेंट प्रकारों पर एक नज़र](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ताकि अपने फ़्रेमवर्क के चुनाव को रनटाइम और होस्टिंग के चुनाव से अलग रख सकें।

## Microsoft Agent Framework की मुख्य अवधारणाएँ

### एजेंट

![Agent Framework](../../../translated_images/hi/agent-components.410a06daf87b4fef.webp)

**एजेंट बनाना**

एजेंट बनाने के लिए अनुमान सेवा (LLM प्रदाता)को परिभाषित किया जाता है, साथ ही AI एजेंट के लिए निर्देशों का एक
समुच्चय और उसे सौंपा गया `name`.
पाठ की निर्भरताएँ इंस्टॉल करें और अपना Microsoft Foundry प्रोजेक्ट कॉन्फ़िगर करें
इस्तेमाल करके [पाठ की सेटअप मार्गदर्शिका](../00-course-setup/README.md) चलाने से पहले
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

अलग Azure OpenAI endpoint के लिए देखें [पाठ 2 का Azure OpenAI नमूना](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework में दो OpenAI क्लाइंट भी शामिल हैं। इनमें अंतर इस बात का है कि वे किस
API को कॉल करते हैं:

• **`OpenAIChatClient`**: Responses API का उपयोग करता है, जो नया API है और इस पाठ्यक्रम में एजेंटों तथा टूलों के लिए इस्तेमाल किया जाता है।

• **`OpenAIChatCompletionClient`**: Chat Completions API का उपयोग करता है, जो पुराना “संदेश भेजें, संदेश वापस पाएँ” API है और अभी भी कई मौजूदा ऐप इस्तेमाल करते हैं।

इस पाठ्यक्रम में, दोनों क्लाइंट Microsoft Foundry में मॉडल डिप्लॉयमेंट से कनेक्ट होते हैं। इन्हें दें
उन्हें `azure_endpoint` और `credential`का उपयोग करके, `AZURE_OPENAI_ENDPOINT` और
`AZURE_OPENAI_DEPLOYMENT` से प्राप्त मान [पाठ की सेटअप मार्गदर्शिका](../00-course-setup/README.md):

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

अगर आपको तय नहीं है कि कौन-सा चुनें, तो चुनें `OpenAIChatClient`। `model` मान आपके Foundry डिप्लॉयमेंट का
नाम है, इसलिए यह
[Foundry मॉडल रिटायरमेंट शेड्यूल](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
का अनुसरण करता है, OpenAI के शेड्यूल का नहीं।

OpenAI-संगत Chat Completions endpoint के लिए, उसका base URL और मॉडल निर्दिष्ट करें।
इस [MiniMax](https://platform.minimaxi.com/) उदाहरण के लिए यह भी आवश्यक है `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A प्रोटोकॉल का उपयोग करने वाले रिमोट एजेंटों के लिए देखें [पाठ 11 का A2A नमूना](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**एजेंट चलाना**

पूरा उत्तर पाने के लिए उपयोग करें `agent.run()` । अपडेट आते ही पाने के लिए,
पर पुनरावृत्ति करें `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

एजेंट के हर रन में पैरामीटर अनुकूलित करने के विकल्प भी हो सकते हैं, जैसे `max_tokens` एजेंट द्वारा उपयोग किया जाने वाला `tools` वह एजेंट किन टूलों को कॉल कर सकता है, और यहाँ तक कि `model` एजेंट के लिए उपयोग किया जाने वाला स्वयं

यह उन मामलों में उपयोगी है जहाँ उपयोगकर्ता का कार्य पूरा करने के लिए विशिष्ट मॉडल या टूल आवश्यक हों।

**टूल**

एजेंट को परिभाषित करते समय भी टूल परिभाषित किए जा सकते हैं:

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
बातचीत की स्थिति अलग-अलग चरणों में बनी रहे। बिना सत्र वाला रन संदर्भ साझा नहीं करता
आगे के रन के साथ।

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

इसके बाद, सत्र को बाद में उपयोग करने के लिए क्रमबद्ध करके सहेज सकते हैं:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**एजेंट मिडलवेयर**

एजेंट उपयोगकर्ता के कार्य पूरे करने के लिए टूलों और LLM के साथ इंटरैक्ट करते हैं। कुछ परिस्थितियों में हम इन इंटरैक्शन के बीच कोई क्रिया करना या उन्हें ट्रैक करना चाहते हैं। एजेंट मिडलवेयर हमें यह करने देता है:

*फ़ंक्शन मिडलवेयर*

यह मिडलवेयर एजेंट और उसके द्वारा कॉल किए जाने वाले फ़ंक्शन/टूल के बीच कोई क्रिया करने देता है। उदाहरण के लिए, फ़ंक्शन कॉल की लॉगिंग करने के लिए इसका उपयोग किया जा सकता है।

नीचे दिए गए कोड में `next` यह तय करता है कि अगला मिडलवेयर कॉल किया जाए या वास्तविक फ़ंक्शन।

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

*चैट मिडलवेयर*

यह मिडलवेयर एजेंट और LLM को भेजे जाने वाले अनुरोधों के बीच कोई क्रिया करने या उसे लॉग करने देता है।

इसमें महत्वपूर्ण जानकारी होती है, जैसे `messages` जो AI सेवा को भेजे जा रहे हैं।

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

**एजेंट मेमोरी**

में [एजेंट मेमोरी पाठ](../13-agent-memory/README.md)आपने देखा कि मेमोरी क्यों महत्वपूर्ण है:
इससे एजेंट आपकी बताई बातें याद रख सकता है, इसलिए आपको उन्हें दोहराना नहीं पड़ता।
Microsoft Agent Framework मेमोरी के लिए तीन आधारभूत घटक देता है, और हर घटक
पिछले घटक पर आधारित है। आपको तीनों की एक साथ आवश्यकता नहीं है। सत्रों से शुरुआत करें और
जब आपके एजेंट को उनकी ज़रूरत हो, तब बाकी जोड़ें।

*सत्रों के साथ अल्पकालिक मेमोरी*

एक **सत्र** एक बातचीत का इतिहास रखता है। इसे उस नोटपैड की तरह समझें जिसे एजेंट
आपके बात करते समय अपने पास रखता है। ऊपर एजेंट सत्र वाले अनुभाग में आपने सत्र देखे:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

सेटअप के लिए कुछ अतिरिक्त नहीं करना पड़ता। Agent Framework सत्र में संदेश आपके लिए
अंतर्निहित **इतिहास प्रदाता** (नामक घटक का उपयोग करके रखता है, जो संदेशों को लोड और सहेजता है)
जिसे `InMemoryHistoryProvider`कहा जाता है। यह नोटपैड केवल तब तक रहता है जब तक आपका प्रोग्राम चलता है।

*बातचीत को बाद के लिए सहेजना*

ऐप रीस्टार्ट होने के बाद बातचीत जारी रखने के लिए, सत्र सहेजें और उसे फिर से लोड करें।
`to_dict()` सत्र—उसके इतिहास सहित—को ऐसे सादे डेटा में बदलता है जिसे आप JSON के रूप में सहेज सकते हैं:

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

एजेंट “लिस्बन” का उत्तर दे सकता है, क्योंकि बहाल किए गए सत्र में पहले के
संदेश अब भी मौजूद हैं। वास्तविक ऐप आम तौर पर हर उपयोगकर्ता के लिए एक सहेजा हुआ सत्र डेटाबेस में रखेगा,
न कि किसी स्थानीय फ़ाइल में।

*कॉन्टेक्स्ट प्रोवाइडर के साथ दीर्घकालिक मेमोरी*

कभी-कभी एजेंट को कोई तथ्य अलग-अलग *बातचीतों* में याद रखना चाहिए, जैसे किसी
यात्री की पसंदीदा सीट। एक **कॉन्टेक्स्ट प्रोवाइडर** यह काम करता है। यह एक छोटी क्लास है, जिसमें
दो हुक होते हैं जिन्हें Agent Framework हर रन पर कॉल करता है:

• **`before_run`**: मॉडल को कॉल किए जाने से पहले चलता है। इसका उपयोग एजेंट को याद रखने वाली बात जोड़ने के लिए करें, जैसे “यह यात्री खिड़की वाली सीट पसंद करता है।”

• **`after_run`**: मॉडल के उत्तर देने के बाद चलता है। इसका उपयोग याद रखने लायक नए तथ्य पहचानने के लिए करें।

यहाँ एक छोटा प्रोवाइडर है जो एक प्रकार की पसंद याद रखता है:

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

इसे उपयोग करने के लिए, प्रोवाइडर को पास करें `as_agent()` उसी `client` के साथ जिसे आपने बनाया था
इस पाठ की शुरुआत में:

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
एजेंट खिड़की वाली सीट सुझाता है, क्योंकि `before_run` ने सहेजी गई पसंद को
अपने निर्देशों में जोड़ दिया। सत्र पहले की तरह काम करते रहते हैं: Agent Framework अपना
अंतर्निहित इतिहास प्रदाता अपने-आप जोड़ता है, जब तक कि आप अपना प्रदाता न दें।

इस उदाहरण में सभी उपयोगकर्ताओं की पसंद मेमोरी में रखी जाती है, जो सीखने के लिए ठीक है।
वास्तविक ऐप में आप उन्हें हर उपयोगकर्ता के लिए डेटाबेस में सहेजेंगे। तैयार मेमोरी सेवाएँ भी
इसी तरह प्लग इन होती हैं। उदाहरण के लिए, वैकल्पिक `agent-framework-mem0` पैकेज (लेखन के समय प्री-रिलीज़
संस्करण) प्रदान करता है `Mem0ContextProvider`, जो मेमोरी को यहाँ संग्रहीत करता है
[Mem0](../13-agent-memory/README.md#mem0).

**एजेंट ऑब्ज़र्वेबिलिटी**

विश्वसनीय और रखरखाव योग्य एजेंट-आधारित प्रणालियाँ बनाने के लिए ऑब्ज़र्वेबिलिटी महत्वपूर्ण है। बेहतर ऑब्ज़र्वेबिलिटी के लिए MAF, ट्रेसिंग और मीटर उपलब्ध कराने हेतु OpenTelemetry के साथ एकीकृत होता है।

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

MAF ऐसे पूर्व-निर्धारित चरणों वाले वर्कफ़्लो प्रदान करता है जो किसी कार्य को पूरा करते हैं और उन चरणों में AI एजेंटों को घटकों के रूप में शामिल करते हैं।

वर्कफ़्लो अलग-अलग घटकों से बने होते हैं, जो नियंत्रण प्रवाह को बेहतर ढंग से नियंत्रित करने देते हैं। वर्कफ़्लो यह भी सक्षम करते हैं **बहु-एजेंट ऑर्केस्ट्रेशन** और **चेकपॉइंटिंग** ताकि वर्कफ़्लो की स्थितियाँ सहेजी जा सकें।

वर्कफ़्लो के मुख्य घटक हैं:

**एक्ज़ीक्यूटर**

एक्ज़ीक्यूटर इनपुट संदेश प्राप्त करते हैं, उन्हें सौंपे गए कार्य करते हैं और फिर आउटपुट संदेश उत्पन्न करते हैं। इससे बड़ा कार्य पूरा करने की दिशा में वर्कफ़्लो आगे बढ़ता है। एक्ज़ीक्यूटर AI एजेंट या कस्टम लॉजिक हो सकते हैं।

**एज**

वर्कफ़्लो में संदेशों का प्रवाह परिभाषित करने के लिए एज का उपयोग किया जाता है। ये हो सकते हैं:

*डायरेक्ट एज* - एक्ज़ीक्यूटरों के बीच सरल, एक-से-एक कनेक्शन:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*कंडीशनल एज* - किसी शर्त के पूरा होने पर सक्रिय होते हैं। उदाहरण के लिए, होटल के कमरे उपलब्ध न होने पर एक्ज़ीक्यूटर दूसरे विकल्प सुझा सकता है।

*स्विच-केस एज* - परिभाषित शर्तों के आधार पर संदेशों को अलग-अलग एक्ज़ीक्यूटरों तक पहुँचाते हैं। उदाहरण के लिए, यदि यात्रा करने वाले ग्राहक को प्राथमिकता वाली पहुँच है, तो उनके कार्य किसी अन्य वर्कफ़्लो के ज़रिए पूरे किए जाएँगे।

*फ़ैन-आउट एज* - एक संदेश को कई लक्ष्यों तक भेजते हैं।

*फ़ैन-इन एज* - अलग-अलग एक्ज़ीक्यूटरों से कई संदेश एकत्र करके एक लक्ष्य तक भेजते हैं।

**इवेंट**

जाँचें `event.type` हर `WorkflowEvent` पर कि क्या हुआ:

- `started` - वर्कफ़्लो का निष्पादन शुरू होता है
- `output` - वर्कफ़्लो एक आउटपुट उत्पन्न करता है `event.data`
- `failed` - वर्कफ़्लो त्रुटि के साथ समाप्त होता है
- `executor_invoked` - एक्ज़ीक्यूटर प्रोसेसिंग शुरू करता है
- `executor_completed` - एक्ज़ीक्यूटर प्रोसेसिंग पूरी करता है
- `request_info` - एक्ज़ीक्यूटर इनपुट का अनुरोध करता है। उत्तर भेजने के लिए उपयोग करें `event.request_id` .

## उन्नत MAF पैटर्न

ऊपर दिए गए अनुभागों में Microsoft Agent Framework की मुख्य अवधारणाएँ शामिल हैं। अधिक जटिल एजेंट बनाते समय, इन उन्नत पैटर्न पर विचार करें:

- **मिडलवेयर संयोजन**: कई मिडलवेयर हैंडलर को श्रृंखलाबद्ध करें (लॉगिंग, प्रमाणीकरण, दर-सीमा निर्धारण) और फ़ंक्शन तथा चैट मिडलवेयर का उपयोग करके एजेंट के व्यवहार पर सूक्ष्म नियंत्रण पाएँ।
- **वर्कफ़्लो चेकपॉइंटिंग**: लंबे समय तक चलने वाली एजेंट प्रक्रियाओं को सहेजने और फिर से शुरू करने के लिए वर्कफ़्लो इवेंट और क्रमबद्धता का उपयोग करें।
- **डायनेमिक टूल चयन**: हर क्वेरी के लिए केवल प्रासंगिक टूल उपलब्ध कराने हेतु टूल विवरणों पर RAG को MAF के टूल पंजीकरण के साथ संयोजित करें।
- **बहु-एजेंट हैंडऑफ़**: विशेषज्ञ एजेंटों के बीच हैंडऑफ़ का ऑर्केस्ट्रेशन करने के लिए वर्कफ़्लो एज और सशर्त रूटिंग का उपयोग करें।

## Microsoft Foundry पर LangChain / एजेंट होस्ट करना

Microsoft Agent Framework **फ़्रेमवर्क-इंटरऑपरेबल** है — आप केवल MAF के साथ लिखे गए एजेंटों तक सीमित नहीं हैं। यदि आपके पास पहले से **LangChain** या **LangGraph** के साथ बनाया गया कोई एजेंट है, तो आप उसे **Microsoft Foundry होस्टेड एजेंट** के रूप में चला सकते हैं, ताकि Foundry आपके लिए रनटाइम, सेशन, स्केलिंग, पहचान और प्रोटोकॉल एंडपॉइंट प्रबंधित करे, जबकि आपके एजेंट का लॉजिक LangGraph में ही रहे।

यह `langchain_azure_ai.agents.hosting` पैकेज के ज़रिए किया जाता है, जो एक कंपाइल किए गए LangGraph ग्राफ़ को उन्हीं प्रोटोकॉल के माध्यम से उपलब्ध कराता है जिनका उपयोग Foundry होस्टेड एजेंट करते हैं।

**1. होस्टिंग एक्स्ट्रा इंस्टॉल करें:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` एक्स्ट्रा, Foundry प्रोटोकॉल लाइब्रेरी इंस्टॉल करता है: `azure-ai-agentserver-responses` (OpenAI-संगत `/responses` एंडपॉइंट) और `azure-ai-agentserver-invocations` (जेनेरिक `/invocations` एंडपॉइंट)।

**2. होस्टिंग प्रोटोकॉल चुनें:**

| प्रोटोकॉल | होस्ट क्लास | एंडपॉइंट | इसका उपयोग तब करें जब |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | आपको OpenAI-संगत चैट, स्ट्रीमिंग, रिस्पॉन्स हिस्ट्री और बातचीत को थ्रेड करने की सुविधा चाहिए — संवादात्मक एजेंटों के लिए यह अनुशंसित डिफ़ॉल्ट है। |
| **Invocations** | `InvocationsHostServer` | `/invocations` | आपको कस्टम JSON संरचना, webhook-शैली का एंडपॉइंट या गैर-संवादात्मक प्रोसेसिंग चाहिए। |

क्योंकि **Responses API, Foundry में एजेंट-शैली के विकास के लिए प्राथमिक API है**, इसलिए अधिकांश एजेंटों के लिए `ResponsesHostServer` से शुरुआत करें।

**3. एनवायरनमेंट वेरिएबल कॉन्फ़िगर करें** (पहले `az login`, ताकि `DefaultAzureCredential` प्रमाणित हो सके):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

जब एजेंट बाद में Foundry में होस्टेड एजेंट के रूप में चलेगा, तब प्लेटफ़ॉर्म `FOUNDRY_PROJECT_ENDPOINT` को अपने आप इंजेक्ट करेगा।

**4. Responses प्रोटोकॉल के माध्यम से LangGraph एजेंट उपलब्ध कराएं:**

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

इसे `python main.py` के साथ स्थानीय रूप से चलाएं, फिर `http://localhost:8088/responses` पर Responses अनुरोध भेजें।

**मुख्य व्यवहार:**

- **बातचीत**: क्लाइंट `previous_response_id` या `conversation` ID देकर बातचीत जारी रखते हैं। यदि आपका ग्राफ़ LangGraph चेकपॉइंटर के साथ कंपाइल किया गया है, तो Foundry बातचीत की स्थिति को चेकपॉइंट से जोड़ता है (प्रोडक्शन में टिकाऊ चेकपॉइंटर का उपयोग करें; स्थानीय परीक्षण के लिए `MemorySaver` ठीक है)।
- **ह्यूमन-इन-द-लूप**: यदि आपका ग्राफ़ LangGraph `interrupt()` का उपयोग करता है, तो `ResponsesHostServer` लंबित इंटरप्ट को Responses `function_call` / `mcp_approval_request` आइटम के रूप में दिखाता है, और क्लाइंट मिलते-जुलते `function_call_output` / `mcp_approval_response` के साथ आगे बढ़ते हैं।
- **Foundry पर डिप्लॉय करें**: यह स्थानीय `ResponsesHostServer` उदाहरण अपने आप में Foundry डिप्लॉयमेंट टेम्पलेट नहीं है। वास्तविक डिप्लॉयमेंट के लिए, मौजूदा [होस्टेड-एजेंट क्विकस्टार्ट](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) का पालन करें, उसका LangChain/LangGraph पथ चुनें, और अनुरक्षित [Foundry होस्टेड-एजेंट सैंपल](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) का उपयोग करें। डिप्लॉयमेंट के लिए **Foundry Project Manager** भूमिका और प्रोजेक्ट की कुछ अतिरिक्त पूर्वापेक्षाएँ आवश्यक हैं; संसाधनों का प्रावधान करने से पहले टेम्पलेट की समीक्षा करें।

इस उदाहरण का चलाने योग्य स्थानीय संस्करण [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) में है। LangGraph होस्टिंग की पूरी प्रक्रिया, जिसमें Invocations प्रोटोकॉल, कस्टम अनुरोध स्कीमा और समस्या निवारण शामिल हैं, देखने के लिए [LangGraph एजेंटों को Foundry होस्टेड एजेंट के रूप में होस्ट करें](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) देखें।

## कोड सैंपल 

Microsoft Agent Framework के कोड सैंपल इस रिपॉज़िटरी में `xx-python-agent-framework` और `xx-dotnet-agent-framework` फ़ाइलों के अंतर्गत मिल सकते हैं।

## Microsoft Agent Framework के बारे में और सवाल हैं?

अन्य शिक्षार्थियों से मिलने, ऑफिस आवर्स में भाग लेने और अपने AI एजेंटों से जुड़े सवालों के जवाब पाने के लिए [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) से जुड़ें।
## पिछला पाठ

[AI एजेंटों के लिए मेमोरी](../13-agent-memory/README.md)

## अगला पाठ

[कंप्यूटर उपयोग करने वाले एजेंट बनाना (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->