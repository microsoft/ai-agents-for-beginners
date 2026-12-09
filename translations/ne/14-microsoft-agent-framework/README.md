# Microsoft Agent Framework को अन्वेषण

![Agent Framework](../../../translated_images/ne/lesson-14-thumbnail.90df0065b9d234ee.webp)

### परिचय

यस पाठमा समेटिने विषयहरू:

- Microsoft Agent Framework बुझ्ने: मुख्य सुविधाहरू र मूल्य  
- Microsoft Agent Framework का मुख्य अवधारणाहरूको अन्वेषण
- उन्नत MAF ढाँचाहरू: कार्यप्रवाह, मिडलवेयर र मेमोरी

## सिकाइका लक्ष्यहरू

यो पाठ पूरा गरेपछि, तपाईंले यी काम गर्न सक्नुहुनेछ:

- Microsoft Agent Framework प्रयोग गरेर उत्पादनका लागि तयार AI एजेन्टहरू बनाउने
- आफ्ना Agentic प्रयोगका अवस्थाहरूमा Microsoft Agent Framework का मुख्य सुविधाहरू लागू गर्ने
- कार्यप्रवाह, मिडलवेयर र अवलोकनीयतासहित उन्नत ढाँचाहरू प्रयोग गर्ने

## कोडका नमुनाहरू 

कोडका नमुनाहरू [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) यस रिपोजिटरीमा यहाँ फेला पार्न सकिन्छ: `xx-python-agent-framework` र `xx-dotnet-agent-framework` फाइलहरू।

## Microsoft Agent Framework बुझ्ने

![Framework को परिचय](../../../translated_images/ne/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI एजेन्टहरू बनाउनका लागि Microsoft को एकीकृत फ्रेमवर्क हो। यसले उत्पादन र अनुसन्धान दुवै परिवेशमा देखिने एजेन्टसम्बन्धी विविध प्रयोगका अवस्थाहरूलाई सम्बोधन गर्ने लचकता प्रदान गर्छ, जसमा यी समावेश छन्:

- **क्रमिक एजेन्ट समन्वय** चरणबद्ध कार्यप्रवाह आवश्यक पर्ने अवस्थाहरूमा।
- **समवर्ती समन्वय** एजेन्टहरूले एकै समयमा कार्यहरू पूरा गर्नुपर्ने अवस्थाहरूमा।
- **समूह च्याट समन्वय** एजेन्टहरूले एउटै कार्यमा सहकार्य गर्न सक्ने अवस्थाहरूमा।
- **ह्यान्डअफ समन्वय** उपकार्यहरू पूरा हुँदै जाँदा एजेन्टहरूले एकअर्कालाई कार्य सुम्पिने अवस्थाहरूमा।
- **चुम्बकीय समन्वय** प्रबन्धक एजेन्टले कार्यसूची सिर्जना र परिमार्जन गर्ने तथा कार्य पूरा गर्न उप-एजेन्टहरूको समन्वय गर्ने अवस्थाहरूमा।

उत्पादनमा AI एजेन्टहरू उपलब्ध गराउन, MAF मा यी सुविधाहरू पनि समावेश छन्:

- **अवलोकनीयता** OpenTelemetry को प्रयोगद्वारा, जसले AI एजेन्टका हरेक कार्यलाई समेट्छ—उपकरण आह्वान, समन्वयका चरण, तर्कका प्रवाह, र Microsoft Foundry ड्यासबोर्डमार्फत कार्यसम्पादनको अनुगमनसमेत।
- **सुरक्षा** Microsoft Foundry मा एजेन्टहरूलाई प्रत्यक्ष होस्ट गरेर, जसमा भूमिका-आधारित पहुँच, निजी डेटाको व्यवस्थापन र अन्तर्निर्मित सामग्री सुरक्षा जस्ता सुरक्षा नियन्त्रणहरू समावेश छन्।
- **दिगोपन** किनकि एजेन्टका थ्रेड र कार्यप्रवाहहरू रोकिन, पुनःसुरु हुन र त्रुटिबाट पुनःप्राप्त हुन सक्छन्, जसले लामो समय चल्ने प्रक्रियाहरू सम्भव बनाउँछ।
- **नियन्त्रण** किनकि मानवको संलग्नता भएका कार्यप्रवाहहरू समर्थित छन् र मानवको स्वीकृति आवश्यक पर्ने भनी कार्यहरू चिन्हित गर्न सकिन्छ।

Microsoft Agent Framework अन्तरसञ्चालनीय हुनमा पनि केन्द्रित छ, जसका लागि:

- **क्लाउड-निरपेक्ष हुनु** - एजेन्टहरू कन्टेनरमा, परिसरमै र विभिन्न क्लाउडहरूमा चल्न सक्छन्।
- **प्रदायक-निरपेक्ष हुनु** - Azure OpenAI र OpenAI लगायत आफूले रुचाएको SDK मार्फत एजेन्टहरू बनाउन सकिन्छ
- **खुला मापदण्डहरू एकीकृत गर्नु** - एजेन्टहरूले Agent-to-Agent जस्ता प्रोटोकलहरू(A2A) र Model Context Protocol (MCP) प्रयोग गरेर अन्य एजेन्ट र उपकरणहरू पत्ता लगाउन र प्रयोग गर्न सक्छन्।
- **प्लगइन र कनेक्टरहरू** - Microsoft Fabric, SharePoint, Pinecone र Qdrant जस्ता डेटा तथा मेमोरी सेवाहरूसँग जडान गर्न सकिन्छ।

Microsoft Agent Framework का केही मुख्य अवधारणाहरूमा यी सुविधाहरू कसरी लागू हुन्छन्, हेरौँ।

आफ्नो Microsoft Agent Framework कोड स्थानीय रूपमा चलाउनुहोस्, Microsoft Foundry मा होस्ट गरिएको एजेन्टका रूपमा डिप्लोय गर्नुहोस्, वा Foundry prompt agent सँग जडान गर्नुहोस्। Prompt agent प्रयोग गर्दा Foundry ले त्यस एजेन्टको समन्वय चलाउँछ; होस्ट गरिएको एजेन्ट डिप्लोय गर्दा तपाईंको कोडले समन्वयको जिम्मा लिन्छ र Foundry ले होस्टिङ व्यवस्थापन गर्छ। [पाठ 02 मा Microsoft एजेन्टका प्रकारहरू एक नजरमा हेर्नुहोस्](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ताकि तपाईंको फ्रेमवर्क छनोटलाई रनटाइम र होस्टिङका छनोटहरूबाट अलग राख्न सकियोस्।

## Microsoft Agent Framework का मुख्य अवधारणाहरू

### एजेन्टहरू

![Agent Framework](../../../translated_images/ne/agent-components.410a06daf87b4fef.webp)

**एजेन्टहरू सिर्जना गर्ने**

एजेन्ट सिर्जना गर्दा अनुमान सेवा परिभाषित गरिन्छ (LLM प्रदायक), एउटा
AI एजेन्टले पालना गर्नुपर्ने निर्देशनहरूको समूह र तोकिएको `name`.
पाठका निर्भरताहरू स्थापना गर्नुहोस् र आफ्नो Microsoft Foundry परियोजना कन्फिगर गर्नुहोस्
चलाउनुअघि [पाठको सेटअप मार्गदर्शिका](../00-course-setup/README.md) प्रयोग गरेर
यी उदाहरणहरू।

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

स्वतन्त्र Azure OpenAI endpoint का लागि, हेर्नुहोस् [पाठ 2 को Azure OpenAI नमुना](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
यदि तपाईं OpenAI पनि प्रयोग गर्नुहुन्छ भने, यसलाई आफ्नो वातावरणमा सेट गर्नुहोस्। `OPENAI_API_KEY` आफ्नो वातावरणमा। `OpenAIChatClient`
Responses API प्रयोग गर्छ र `OpenAIChatCompletionClient` Chat Completions API प्रयोग गर्छ।

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI-सँग मिल्ने Chat Completions endpoint का लागि, यसको आधार URL र मोडेल निर्दिष्ट गर्नुहोस्।
यो [MiniMax](https://platform.minimaxi.com/) उदाहरणका लागि पनि आवश्यक छ `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A प्रोटोकल प्रयोग गर्ने रिमोट एजेन्टहरूका लागि, हेर्नुहोस् [पाठ 11 को A2A नमुना](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**एजेन्टहरू चलाउने**

प्रयोग गर्नुहोस् `agent.run()` पूरा प्रतिक्रिया प्राप्त गर्न। अपडेटहरू आइपुग्दै गर्दा प्राप्त गर्न,
यसमा क्रमशः प्रक्रिया गर्नुहोस् `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

प्रत्येक एजेन्ट रनमा प्यारामिटरहरू अनुकूलित गर्ने विकल्पहरू पनि हुन सक्छन्, जस्तै `max_tokens` एजेन्टले प्रयोग गर्ने `tools` त्यो एजेन्टले कल गर्न सक्ने उपकरणहरू, र एजेन्टका लागि प्रयोग गरिने `model` नै।

प्रयोगकर्ताको कार्य पूरा गर्न विशेष मोडेल वा उपकरणहरू आवश्यक पर्ने अवस्थाहरूमा यो उपयोगी हुन्छ।

**उपकरणहरू**

एजेन्ट परिभाषित गर्दा पनि उपकरणहरू परिभाषित गर्न सकिन्छ:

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

र एजेन्ट चलाउँदा पनि:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**एजेन्ट सत्रहरू**

प्रयोग गर्नुहोस् `agent.create_session()` र प्रत्येक रनमा उही सत्र पास गरेर
टर्नहरूबीचको कुराकानीको अवस्था कायम राख्नुहोस्। सत्रबिनाको रनले पछिल्लो रनसँग सन्दर्भ साझा गर्दैन
।

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

त्यसपछि सत्रलाई पछि प्रयोग गर्नका लागि सिरियलाइज गरेर भण्डारण गर्न सक्नुहुन्छ:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**एजेन्ट मिडलवेयर**

एजेन्टहरूले प्रयोगकर्ताका कार्यहरू पूरा गर्न उपकरण र LLM सँग अन्तरक्रिया गर्छन्। केही अवस्थाहरूमा, यी अन्तरक्रियाको बीचमा काम गर्न वा तिनलाई ट्र्याक गर्न चाहन्छौँ। एजेन्ट मिडलवेयरले यी माध्यमबाट त्यसो गर्न सक्षम बनाउँछ:

*फङ्सन मिडलवेयर*

यो मिडलवेयरले एजेन्ट र फङ्सन/उपकरणबीच कुनै कार्य गर्न दिन्छ। उदाहरणका लागि, फङ्सन कलको लग राख्न चाहनुहुन्छ भने यो उपयोगी हुन्छ।

तलको कोडमा `next` अर्को मिडलवेयर चलाउने कि वास्तविक फङ्सन चलाउने भन्ने कुरा निर्धारण गर्छ।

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

*च्याट मिडलवेयर*

यो मिडलवेयरले एजेन्ट र LLM का अनुरोधहरूबीच कुनै कार्य गर्न वा लग राख्न दिन्छ।

यसमा यस्ता महत्त्वपूर्ण जानकारी समावेश हुन्छन्: `messages` AI सेवामा पठाइँदै गरेका।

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

**एजेन्ट मेमोरी**

अघिल्लो `Agentic Memory` पाठमा छलफल गरिएझैँ, एजेन्टलाई विभिन्न सन्दर्भमा काम गर्न सक्षम बनाउन मेमोरी महत्त्वपूर्ण तत्त्व हो। MAF ले विभिन्न प्रकारका मेमोरीहरू प्रदान गर्छ:

*इन-मेमोरी भण्डारण*

यो एप्लिकेसन चलिरहेको अवधिमा सत्रहरूमा भण्डारण गरिने मेमोरी हो।

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*स्थायी सन्देशहरू*

विभिन्न सत्रहरूमा कुराकानीको इतिहास भण्डारण गर्दा यो मेमोरी प्रयोग गरिन्छ। यसलाई निम्न प्रयोग गरेर परिभाषित गरिन्छ `chat_message_store_factory` :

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

*गतिशील मेमोरी*

एजेन्टहरू चलाउनुअघि यो मेमोरी सन्दर्भमा थपिन्छ। यी मेमोरीहरू mem0 जस्ता बाह्य सेवाहरूमा भण्डारण गर्न सकिन्छ:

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

**एजेन्ट अवलोकनीयता**

विश्वसनीय र मर्मत गर्न सजिलो एजेन्टिक प्रणालीहरू बनाउन अवलोकनीयता महत्त्वपूर्ण छ। राम्रो अवलोकनीयताका लागि MAF ले OpenTelemetry सँग एकीकृत भएर ट्रेसिङ र मेट्रिक्स प्रदान गर्छ।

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

### कार्यप्रवाहहरू

MAF ले कार्य पूरा गर्नका लागि पूर्वपरिभाषित चरणहरू भएका र ती चरणहरूमा AI एजेन्टलाई घटकका रूपमा समावेश गर्ने कार्यप्रवाहहरू प्रदान गर्छ।

कार्यप्रवाहहरू विभिन्न घटकबाट बनेका हुन्छन्, जसले प्रवाहमाथि राम्रो नियन्त्रण दिन्छन्। कार्यप्रवाहले यी पनि सक्षम बनाउँछन्: **बहु-एजेन्ट समन्वय** र **चेकपोइन्टिङ** कार्यप्रवाहका अवस्थाहरू सुरक्षित गर्न।

कार्यप्रवाहका मुख्य घटकहरू यी हुन्:

**एक्जिक्युटरहरू**

एक्जिक्युटरहरूले इनपुट सन्देश प्राप्त गर्छन्, आफूलाई तोकिएको कार्य गर्छन् र त्यसपछि आउटपुट सन्देश दिन्छन्। यसले ठूलो कार्य पूरा गर्न कार्यप्रवाहलाई अगाडि बढाउँछ। एक्जिक्युटर AI एजेन्ट वा अनुकूलित तर्क हुन सक्छन्।

**एजहरू**

कार्यप्रवाहमा सन्देशको प्रवाह परिभाषित गर्न एजहरू प्रयोग गरिन्छ। यी प्रकारका हुन सक्छन्:

*प्रत्यक्ष एजहरू* - एक्जिक्युटरहरूबीचका सरल एक-देखि-एक जडानहरू:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*ससर्त एजहरू* - निश्चित सर्त पूरा भएपछि सक्रिय हुन्छन्। उदाहरणका लागि, होटलका कोठाहरू उपलब्ध नभएमा एक्जिक्युटरले अन्य विकल्प सुझाउन सक्छ।

*स्विच-केस एजहरू* - परिभाषित सर्तका आधारमा सन्देशहरूलाई विभिन्न एक्जिक्युटरतर्फ पठाउँछन्। उदाहरणका लागि, यात्रासम्बन्धी ग्राहकसँग प्राथमिकता पहुँच भएमा उनका कार्यहरू अर्को कार्यप्रवाहमार्फत सम्हालिन्छन्।

*फ्यान-आउट एजहरू* - एउटा सन्देशलाई धेरै गन्तव्यमा पठाउँछन्।

*फ्यान-इन एजहरू* - विभिन्न एक्जिक्युटरबाट आएका धेरै सन्देश सङ्कलन गरी एउटै गन्तव्यमा पठाउँछन्।

**घटनाहरू**

कार्यप्रवाहको राम्रो अवलोकनीयता प्रदान गर्न, MAF ले कार्यान्वयनका लागि यी अन्तर्निर्मित घटनाहरू उपलब्ध गराउँछ:

- `WorkflowStartedEvent`  - कार्यप्रवाहको कार्यान्वयन सुरु हुन्छ
- `WorkflowOutputEvent` - कार्यप्रवाहले आउटपुट दिन्छ
- `WorkflowErrorEvent` - कार्यप्रवाहमा त्रुटि आउँछ
- `ExecutorInvokeEvent`  - एक्जिक्युटरले प्रक्रिया सुरु गर्छ
- `ExecutorCompleteEvent`  - एक्जिक्युटरले प्रक्रिया पूरा गर्छ
- `RequestInfoEvent` - अनुरोध जारी गरिन्छ

## उन्नत MAF ढाँचाहरू

माथिका खण्डहरूमा Microsoft Agent Framework का मुख्य अवधारणाहरू समेटिएका छन्। अझ जटिल एजेन्टहरू बनाउँदा विचार गर्नुपर्ने केही उन्नत ढाँचाहरू यहाँ छन्:

- **मिडलवेयर संयोजन**: धेरै मिडलवेयर ह्यान्डलरहरूलाई शृङ्खलाबद्ध गर्नुहोस् (लगिङ, प्रमाणीकरण, दर-सीमा निर्धारण) एजेन्टको व्यवहारलाई सूक्ष्म रूपमा नियन्त्रण गर्न फङ्सन र च्याट मिडलवेयर प्रयोग गरेर।
- **कार्यप्रवाह चेकपोइन्टिङ**: लामो समय चल्ने एजेन्ट प्रक्रियाहरू सुरक्षित र पुनःसुरु गर्न कार्यप्रवाहका घटना तथा सिरियलाइजेसन प्रयोग गर्नुहोस्।
- **गतिशील उपकरण छनोट**: प्रत्येक क्वेरीका लागि सान्दर्भिक उपकरणहरू मात्र देखाउन, उपकरणका विवरणमा RAG र MAF को उपकरण दर्ता संयोजन गर्नुहोस्।
- **बहु-एजेन्ट ह्यान्डअफ**: विशेषज्ञ एजेन्टहरूबीच कार्य सुम्पिने प्रक्रिया समन्वय गर्न कार्यप्रवाहका एज र ससर्त राउटिङ प्रयोग गर्नुहोस्।

## LangChain एजेन्टहरू होस्ट गर्ने / Microsoft Foundry मा LangGraph एजेन्टहरू

Microsoft Agent Framework **फ्रेमवर्क-अन्तरप्रचालनीय** छ — तपाईं MAF बाट बनाइएका एजेन्टमा मात्र सीमित हुनुहुन्न। यदि तपाईंसँग पहिले नै **LangChain** वा **LangGraph**, बाट बनाइएको एजेन्ट छ भने, तपाईंले यसलाई **Microsoft Foundry मा होस्ट गरिएको एजेन्ट** का रूपमा चलाउन सक्नुहुन्छ, जसले गर्दा तपाईंको एजेन्टको तर्क LangGraph मै रहँदा Foundry ले रनटाइम, सत्र, स्केलिङ, पहिचान र प्रोटोकल endpoint हरू व्यवस्थापन गर्छ।

यो निम्न `langchain_azure_ai.agents.hosting` प्याकेज प्रयोग गरेर गरिन्छ, जसले Foundry मा होस्ट गरिएका एजेन्टहरूले प्रयोग गर्ने उही प्रोटोकलमार्फत कम्पाइल गरिएको LangGraph ग्राफ उपलब्ध गराउँछ।

**1. होस्टिङका लागि आवश्यक अतिरिक्त प्याकेज स्थापना गर्नुहोस्:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

यो `hosting` अतिरिक्त प्याकेजले Foundry का प्रोटोकल लाइब्रेरीहरू स्थापना गर्छ: `azure-ai-agentserver-responses` (OpenAI-सँग मिल्ने `/responses` endpoint) र `azure-ai-agentserver-invocations` (सामान्य `/invocations` endpoint).

**2. होस्टिङ प्रोटोकल छनोट गर्नुहोस्:**

| प्रोटोकल | होस्ट क्लास | Endpoint | प्रयोग गर्ने अवस्था |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | तपाईंलाई OpenAI-सँग मिल्ने च्याट, स्ट्रिमिङ, प्रतिक्रिया इतिहास र कुराकानी थ्रेडिङ चाहिन्छ भने — संवादात्मक एजेन्टहरूका लागि सिफारिस गरिएको पूर्वनिर्धारित विकल्प। |
| **Invocations** | `InvocationsHostServer` | `/invocations` | तपाईंलाई अनुकूलित JSON ढाँचा, webhook-जस्तो endpoint वा संवादबाहेकको प्रक्रिया चाहिन्छ भने। |

किनकि **Foundry मा एजेन्ट-शैलीको विकासका लागि Responses API नै मुख्य API हो**, त्यसैले धेरैजसो एजेन्टका लागि सुरुमा `ResponsesHostServer` प्रयोग गर्नुहोस्।

**3. वातावरणका चरहरू कन्फिगर गर्नुहोस्** (`az login` पहिले, ताकि `DefaultAzureCredential` प्रमाणीकरण गर्न सकोस्):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

पछि एजेन्ट Foundry मा होस्ट गरिएको एजेन्टका रूपमा चल्दा, प्लेटफर्मले `FOUNDRY_PROJECT_ENDPOINT` स्वचालित रूपमा उपलब्ध गराउँछ।

**4. Responses प्रोटोकलमार्फत LangGraph एजेन्ट उपलब्ध गराउनुहोस्:**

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

यसलाई स्थानीय रूपमा चलाउनुहोस् `python main.py`, त्यसपछि Responses अनुरोध पठाउनुहोस् `http://localhost:8088/responses`.

**मुख्य व्यवहारहरू:**

- **कुराकानीहरू**: क्लाइन्टहरूले यी पास गरेर कुराकानी जारी राख्छन्: `previous_response_id` वा `conversation` ID। तपाईंको ग्राफ LangGraph checkpointer सहित कम्पाइल गरिएको छ भने, Foundry ले कुराकानीको अवस्था चेकपोइन्टमा जोड्छ (उत्पादनमा दिगो checkpointer प्रयोग गर्नुहोस्; `MemorySaver` स्थानीय परीक्षणका लागि ठीक छ).
- **मानवको संलग्नता**: तपाईंको ग्राफले LangGraph प्रयोग गर्छ भने, `interrupt()`, `ResponsesHostServer` प्रतीक्षारत अवरोधलाई Responses `function_call` / `mcp_approval_request` आइटमका रूपमा देखाउँछ, र क्लाइन्टहरूले मिल्दो `function_call_output` / `mcp_approval_response`.
- **Foundry मा डिप्लोय गर्नुहोस्**: यो स्थानीय `ResponsesHostServer` उदाहरण आफैँमा Foundry डिप्लोयमेन्ट टेम्प्लेट होइन। वास्तविक डिप्लोयमेन्टका लागि हालको [होस्ट गरिएको एजेन्टको द्रुत सुरुवात मार्गदर्शिका](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)अनुसरण गर्नुहोस्, यसको LangChain/LangGraph मार्ग छनोट गर्नुहोस् र अद्यावधिक राखिएको [Foundry मा होस्ट गरिएको एजेन्टको नमुना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)प्रयोग गर्नुहोस्। डिप्लोयमेन्टका लागि **Foundry Project Manager** भूमिका र परियोजनासम्बन्धी थप पूर्वसर्तहरू आवश्यक पर्छन्; स्रोतहरू उपलब्ध गराउनुअघि टेम्प्लेटको समीक्षा गर्नुहोस्।

यस उदाहरणको चलाउन मिल्ने स्थानीय संस्करण [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) मा छ। Invocations प्रोटोकल, अनुकूलित अनुरोध स्किमाहरू, र समस्या समाधानसमेत समेटिएको LangGraph होस्टिङको पूर्ण मार्गदर्शनका लागि [LangGraph एजेन्टहरूलाई Foundry होस्ट गरिएका एजेन्टका रूपमा होस्ट गर्नुहोस्](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) हेर्नुहोस्।

## कोडका नमुनाहरू 

Microsoft Agent Framework का कोड नमुनाहरू यस रिपोजिटरीमा `xx-python-agent-framework` र `xx-dotnet-agent-framework` फाइलहरूअन्तर्गत भेट्टाउन सकिन्छ।

## Microsoft Agent Framework बारे अझै प्रश्नहरू छन्?

अन्य सिक्नेहरूसँग भेट्न, कार्यालय समयका सत्रहरूमा सहभागी हुन र आफ्ना AI एजेन्टसम्बन्धी प्रश्नहरूको उत्तर पाउन [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) मा सहभागी हुनुहोस्।
## अघिल्लो पाठ

[AI एजेन्टहरूका लागि स्मृति](../13-agent-memory/README.md)

## अर्को पाठ

[कम्प्युटर प्रयोग गर्ने एजेन्टहरू (CUA) निर्माण](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->