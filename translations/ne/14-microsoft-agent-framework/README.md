# Microsoft Agent Framework को अन्वेषण

![Agent Framework](../../../translated_images/ne/lesson-14-thumbnail.90df0065b9d234ee.webp)

### परिचय

यस पाठमा समेटिने विषयहरू:

- Microsoft Agent Framework बुझ्ने: मुख्य सुविधाहरू र महत्त्व  
- Microsoft Agent Framework का मुख्य अवधारणाहरूको अन्वेषण
- उन्नत MAF ढाँचाहरू: कार्यप्रवाह, मिडलवेयर र मेमोरी

## सिकाइका लक्ष्यहरू

यो पाठ पूरा गरेपछि, तपाईंले निम्न कुरा गर्न सक्नुहुनेछ:

- Microsoft Agent Framework प्रयोग गरेर उत्पादनका लागि तयार AI एजेन्टहरू निर्माण गर्ने
- आफ्ना एजेन्टिक प्रयोगका अवस्थाहरूमा Microsoft Agent Framework का मुख्य सुविधाहरू लागू गर्ने
- कार्यप्रवाह, मिडलवेयर र अवलोकनीयतासहितका उन्नत ढाँचाहरू प्रयोग गर्ने

## कोड नमुनाहरू 

का लागि कोड नमुनाहरू [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) यस रिपोजिटरीमा यी फाइलहरूअन्तर्गत फेला पार्न सकिन्छ `xx-python-agent-framework` र `xx-dotnet-agent-framework` फाइलहरू।

## Microsoft Agent Framework बुझ्ने

![Framework परिचय](../../../translated_images/ne/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI एजेन्टहरू निर्माण गर्न Microsoft को एकीकृत फ्रेमवर्क हो। यसले उत्पादन र अनुसन्धान दुवै वातावरणमा देखिने विविध एजेन्टिक प्रयोगका अवस्थाहरू सम्बोधन गर्न लचिलोपन प्रदान गर्छ, जसमा यी समावेश छन्:

- **क्रमिक एजेन्ट संयोजन** चरणबद्ध कार्यप्रवाह आवश्यक पर्ने अवस्थाहरूमा।
- **समवर्ती संयोजन** एजेन्टहरूले एकै समयमा कार्यहरू पूरा गर्नुपर्ने अवस्थाहरूमा।
- **समूह कुराकानी संयोजन** एजेन्टहरूले एउटा कार्यमा मिलेर काम गर्न सक्ने अवस्थाहरूमा।
- **हस्तान्तरण संयोजन** उपकार्यहरू पूरा हुँदै जाँदा एजेन्टहरूले कार्य एकअर्कालाई हस्तान्तरण गर्ने अवस्थाहरूमा।
- **चुम्बकीय संयोजन** प्रबन्धक एजेन्टले कार्यसूची सिर्जना र परिमार्जन गरी कार्य पूरा गर्न उप-एजेन्टहरूको समन्वय गर्ने अवस्थाहरूमा।

उत्पादनमा AI एजेन्टहरू उपलब्ध गराउन, MAF मा यी सुविधाहरू पनि समावेश छन्:

- **अवलोकनीयता** OpenTelemetry को प्रयोगद्वारा, जहाँ उपकरण आह्वान, संयोजनका चरणहरू, तर्क प्रक्रिया र Microsoft Foundry ड्यासबोर्डमार्फत कार्यसम्पादन निगरानीलगायत AI एजेन्टका हरेक गतिविधि समेटिन्छन्।
- **सुरक्षा** Microsoft Foundry मा एजेन्टहरूलाई मूल रूपमा होस्ट गरेर, जसमा भूमिका-आधारित पहुँच, निजी डेटाको व्यवस्थापन र अन्तर्निर्मित सामग्री सुरक्षा जस्ता सुरक्षा नियन्त्रणहरू समावेश छन्।
- **दिगोपन** किनकि एजेन्ट थ्रेडहरू र कार्यप्रवाहहरू रोक्न, पुनःसुरु गर्न र त्रुटिबाट पुनःप्राप्त गर्न सकिन्छ, जसले लामो समय चल्ने प्रक्रियालाई सम्भव बनाउँछ।
- **नियन्त्रण** किनकि मानवको सहभागितासहितका कार्यप्रवाहहरू समर्थित छन्, जहाँ कार्यहरूलाई मानव स्वीकृति आवश्यक पर्ने भनी चिन्ह लगाइन्छ।

Microsoft Agent Framework ले यी उपायमार्फत अन्तरसञ्चालनीयतामा पनि ध्यान केन्द्रित गर्छ:

- **क्लाउड-निरपेक्ष हुनु** - एजेन्टहरू कन्टेनरमा, आफ्नै परिसरमा र विभिन्न क्लाउडहरूमा चल्न सक्छन्।
- **प्रदायक-निरपेक्ष हुनु** - Azure OpenAI र OpenAI लगायत आफूले रुचाएको SDK प्रयोग गरेर एजेन्टहरू सिर्जना गर्न सकिन्छ
- **खुला मानकहरू एकीकृत गर्नु** - एजेन्टहरूले Agent-to-Agent जस्ता प्रोटोकलहरू(A2A) र Model Context Protocol (MCP) प्रयोग गरेर अन्य एजेन्ट र उपकरणहरू पत्ता लगाउन र प्रयोग गर्न सक्छन्।
- **प्लगइन र कनेक्टरहरू** - Microsoft Fabric, SharePoint, Pinecone र Qdrant जस्ता डेटा तथा मेमोरी सेवाहरूसँग जडान गर्न सकिन्छ।

Microsoft Agent Framework का केही मुख्य अवधारणाहरूमा यी सुविधाहरू कसरी लागू हुन्छन्, हेरौँ।

आफ्नो Microsoft Agent Framework कोड स्थानीय रूपमा चलाउनुहोस्, यसलाई होस्ट गरिएको एजेन्टका रूपमा Microsoft Foundry मा डिप्लोय गर्नुहोस्, वा Foundry prompt agent सँग जडान गर्नुहोस्। Prompt agent प्रयोग गर्दा Foundry ले त्यस एजेन्टको संयोजन चलाउँछ; होस्ट गरिएको एजेन्ट डिप्लोय गर्दा तपाईंको कोडले संयोजनको जिम्मेवारी लिन्छ र Foundry ले होस्टिङ व्यवस्थापन गर्छ। समीक्षा गर्नुहोस् [पाठ 02 मा Microsoft का एजेन्ट प्रकारहरू एक नजरमा](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) आफ्नो फ्रेमवर्क छनोटलाई रनटाइम र होस्टिङ छनोटबाट अलग राख्न।

## Microsoft Agent Framework का मुख्य अवधारणाहरू

### एजेन्टहरू

![Agent Framework](../../../translated_images/ne/agent-components.410a06daf87b4fef.webp)

**एजेन्टहरू सिर्जना गर्ने**

इन्फरेन्स सेवा परिभाषित गरेर एजेन्ट सिर्जना गरिन्छ (LLM प्रदायक), AI एजेन्टले पालना गर्नुपर्ने
निर्देशनहरूको समूह, र तोकिएको `name`.
पाठका निर्भरताहरू स्थापना गर्नुहोस् र आफ्नो Microsoft Foundry परियोजना कन्फिगर गर्नुहोस्
प्रयोग गरेर [पाठको सेटअप मार्गदर्शिका](../00-course-setup/README.md) चलाउनुअघि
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

स्वतन्त्र Azure OpenAI एन्डपोइन्टका लागि, हेर्नुहोस् [पाठ २ को Azure OpenAI नमुना](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework मा दुईवटा OpenAI क्लाइन्ट पनि समावेश छन्। तिनीहरूबीचको फरक भनेको तिनीहरूले कुन
API कल गर्छन् भन्ने हो:

• **`OpenAIChatClient`**: Responses API प्रयोग गर्छ, जुन एजेन्ट र उपकरणहरूका लागि यो पाठले प्रयोग गर्ने नयाँ API हो।

• **`OpenAIChatCompletionClient`**: Chat Completions API प्रयोग गर्छ, जुन पुरानो “सन्देश पठाउने, जवाफ पाउने” API हो र धेरै विद्यमान एपहरूले अझै प्रयोग गर्छन्।

यस पाठमा दुवै क्लाइन्टले Microsoft Foundry मा रहेको मोडेल डिप्लोयमेन्टसँग जडान गर्छन्। तपाईंले तिनीहरूलाई
यी `azure_endpoint` र `credential`दिँदा, `AZURE_OPENAI_ENDPOINT` र
`AZURE_OPENAI_DEPLOYMENT` मानहरू प्रयोग गर्नुहोस्, जुन [पाठको सेटअप मार्गदर्शिका](../00-course-setup/README.md):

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

यदि कुन रोज्ने भन्नेमा निश्चित हुनुहुन्न भने, रोज्नुहोस् `OpenAIChatClient`। `model` मान भनेको
तपाईंको Foundry डिप्लोयमेन्टको नाम हो, त्यसैले यो OpenAI को सट्टा
[Foundry मोडेल अवकाश तालिका](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
अनुसार चल्छ।

OpenAI-सँग मिल्ने Chat Completions एन्डपोइन्टका लागि, यसको आधार URL र मोडेल निर्दिष्ट गर्नुहोस्।
यस [MiniMax](https://platform.minimaxi.com/) उदाहरणका लागि यो पनि आवश्यक हुन्छ `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A प्रोटोकल प्रयोग गर्ने रिमोट एजेन्टहरूका लागि, हेर्नुहोस् [पाठ ११ को A2A नमुना](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**एजेन्टहरू चलाउने**

प्रयोग गर्नुहोस् `agent.run()` पूरा जवाफका लागि। जवाफहरू आइपुग्दै गर्दा अद्यावधिकहरू प्राप्त गर्न,
मा इटरेट गर्नुहोस् `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

प्रत्येक एजेन्ट रनमा यस्ता प्यारामिटरहरू अनुकूलित गर्ने विकल्पहरू पनि हुन सक्छन् `max_tokens` एजेन्टले प्रयोग गर्ने, `tools` त्यो एजेन्टले कल गर्न सक्ने, र यहाँसम्म कि एजेन्टका लागि प्रयोग हुने `model` आफैँलाई पनि

प्रयोगकर्ताको कार्य पूरा गर्न खास मोडेल वा उपकरणहरू आवश्यक पर्ने अवस्थाहरूमा यो उपयोगी हुन्छ।

**उपकरणहरू**

एजेन्ट परिभाषित गर्दा नै उपकरणहरू परिभाषित गर्न सकिन्छ:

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

प्रयोग गर्नुहोस् `agent.create_session()` र प्रत्येक रनमा उही सत्र पठाउनुहोस्, ताकि
पालोहरूबीचको कुराकानीको अवस्था कायम रहोस्। सत्रबिनाको रनले सन्दर्भ साझा गर्दैन
पछिको रनसँग।

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

त्यसपछि सत्रलाई पछि प्रयोग गर्नका लागि क्रमबद्ध गरेर भण्डारण गर्न सक्नुहुन्छ:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**एजेन्ट मिडलवेयर**

एजेन्टहरूले प्रयोगकर्ताका कार्यहरू पूरा गर्न उपकरण र LLM सँग अन्तरक्रिया गर्छन्। केही अवस्थाहरूमा, हामी यी अन्तरक्रियाहरूको बीचमा कुनै कार्य कार्यान्वयन वा ट्र्याक गर्न चाहन्छौँ। एजेन्ट मिडलवेयरले यसो गर्न निम्न उपायहरू दिन्छ:

*फङ्सन मिडलवेयर*

यो मिडलवेयरले एजेन्ट र यसले कल गर्ने फङ्सन उपकरणबीच कुनै कार्य कार्यान्वयन गर्न दिन्छ। उदाहरणका लागि, फङ्सन कलको लग राख्न चाहँदा यसको प्रयोग गर्न सकिन्छ।/च्याट मिडलवेयर

तलको कोडमा `next` अर्को मिडलवेयर वा वास्तविक फङ्सन कल गर्ने भन्ने निर्धारण गर्छ।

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

*च्याट मिडलवेयर*

यो मिडलवेयरले एजेन्ट र LLM बीच हुने अनुरोधहरूबीच कुनै कार्य कार्यान्वयन गर्न वा लग राख्न दिन्छ।

यसमा यस्तो महत्त्वपूर्ण जानकारी समावेश हुन्छ `messages` जुन AI सेवामा पठाइँदै छ।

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

**एजेन्ट मेमोरी**

मा [एजेन्ट मेमोरी पाठ](../13-agent-memory/README.md), तपाईंले मेमोरी किन महत्त्वपूर्ण छ भन्ने देख्नुभयो:
यसले एजेन्टलाई तपाईंले भनेका कुरा सम्झन दिन्छ, त्यसैले तपाईंले आफूलाई दोहोर्‍याइरहनु पर्दैन।
Microsoft Agent Framework ले मेमोरीका लागि तीनवटा आधारभूत संरचना दिन्छ, र प्रत्येकले
अघिल्लोमा आधारित भएर काम गर्छ। तीनवटै एकैचोटि चाहिँदैन। सत्रहरूबाट सुरु गर्नुहोस् र
आफ्नो एजेन्टलाई आवश्यक पर्दा अरू थप्नुहोस्।

*सत्रहरूमार्फत अल्पकालीन मेमोरी*

एउटा **सत्रले** एउटै कुराकानीको इतिहास राख्छ। यसलाई एजेन्टले तपाईंसँग कुरा गर्दा राख्ने नोटबुकका रूपमा
सम्झनुहोस्। तपाईंले माथिको एजेन्ट सत्रहरू खण्डमा सत्रहरूबारे जानिसक्नुभएको छ:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

थप केही सेटअप गर्नु पर्दैन। Agent Framework ले सत्रमा सन्देशहरू तपाईंका लागि राख्छ,
अन्तर्निर्मित **इतिहास प्रदायक** (नामको, जुन सन्देशहरू लोड र सुरक्षित गर्ने एउटा घटक हो)
भन्ने `InMemoryHistoryProvider`प्रयोग गरेर। यो नोटबुक तपाईंको कार्यक्रम चलुन्जेल मात्र रहन्छ।

*कुराकानीलाई पछि प्रयोग गर्न सुरक्षित गर्ने*

तपाईंको एप पुनःसुरु भएपछि पनि कुराकानी जारी राख्न, सत्र सुरक्षित गरेर फेरि लोड गर्नुहोस्।
`to_dict()` सत्रलाई इतिहाससहित JSON का रूपमा भण्डारण गर्न मिल्ने साधारण डेटामा रूपान्तरण गर्छ:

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

पुनःस्थापित सत्रमा पहिलेका सन्देशहरू अझै भएकाले एजेन्टले “Lisbon” जवाफ दिन सक्छ।
वास्तविक एपले सामान्यतया प्रत्येक प्रयोगकर्ताका लागि स्थानीय फाइलमा नभई डेटाबेसमा एउटा सुरक्षित सत्र राख्नेछ।
दीर्घकालीन मेमोरी र सन्दर्भ प्रदायकहरू

*कहिलेकाहीँ एजेन्टले कुनै तथ्य*

फरक-फरक *कुराकानीहरूमा पनि सम्झनुपर्छ, जस्तै* यात्रुको मनपर्ने सिट। एउटा
सन्दर्भ प्रदायकले **यो काम गर्छ। यो एउटा सानो क्लास हो, जसमा** दुईवटा हुक हुन्छन्, जसलाई Agent Framework ले प्रत्येक रनमा कल गर्छ:
मोडेल कल गर्नुअघि चल्छ। एजेन्टले सम्झनुपर्ने कुरा थप्न यसलाई प्रयोग गर्नुहोस्, जस्तै “यो यात्रुले झ्यालतर्फको सिट रुचाउँछन्।”

• **`before_run`**: मोडेलले जवाफ दिएपछि चल्छ। राख्नलायक नयाँ तथ्यहरू पहिचान गर्न यसलाई प्रयोग गर्नुहोस्।

• **`after_run`**: एउटा प्रकारको प्राथमिकता सम्झने सानो प्रदायक यस्तो छ:

यसलाई प्रयोग गर्न, प्रदायकलाई पास गर्नुहोस्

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

मा, उही `as_agent()` सँग `client` जुन तपाईंले यस पाठको
सुरुमा सिर्जना गर्नुभएको थियो:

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

दोस्रो रनले नयाँ सत्र सुरु गर्छ, त्यसैले यसले पहिलो कुराकानी देख्न सक्दैन।
तैपनि एजेन्टले झ्यालतर्फको सिट सुझाउँछ, किनकि `before_run` ले सुरक्षित गरिएको प्राथमिकता
आफ्ना निर्देशनहरूमा थपेको थियो। सत्रहरूले पहिलेकै रूपमा काम गरिरहन्छन्: तपाईंले आफ्नै प्रदायक नदिएसम्म Agent Framework ले
आफ्नो अन्तर्निर्मित इतिहास प्रदायक स्वतः थप्छ।

यो उदाहरणले सबै प्रयोगकर्ताका प्राथमिकताहरू मेमोरीमा राख्छ, जुन सिकाइका लागि ठीक छ।
वास्तविक एपमा तपाईंले तिनलाई डेटाबेसमा प्रत्येक प्रयोगकर्ताका लागि सुरक्षित गर्नुहुनेछ। पहिले नै तयार मेमोरी सेवाहरू पनि
यस्तै तरिकाले जोडिन्छन्। उदाहरणका लागि, वैकल्पिक `agent-framework-mem0` प्याकेजले (लेखनको समयमा
पूर्व-रिलिज संस्करणमा रहेको) उपलब्ध गराउँछ `Mem0ContextProvider`, जसले मेमोरीहरू
[Mem0 मा भण्डारण गर्छ।](../13-agent-memory/README.md#mem0).

**एजेन्ट अवलोकनीयता**

विश्वसनीय र मर्मत गर्न सजिला एजेन्टिक प्रणालीहरू निर्माण गर्न अवलोकनीयता महत्त्वपूर्ण हुन्छ। राम्रो अवलोकनीयताका लागि MAF ले OpenTelemetry सँग एकीकृत भएर ट्रेस र मिटरहरू उपलब्ध गराउँछ।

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

MAF ले कार्य पूरा गर्नका लागि पूर्वनिर्धारित चरणहरू भएका र ती चरणहरूमा AI एजेन्टहरूलाई घटकका रूपमा समावेश गर्ने कार्यप्रवाहहरू उपलब्ध गराउँछ।

कार्यप्रवाहहरू राम्रो नियन्त्रण प्रवाह दिने विभिन्न घटकहरूबाट बनेका हुन्छन्। कार्यप्रवाहहरूले **बहु-एजेन्ट संयोजन** र **चेकपोइन्टिङ** मार्फत कार्यप्रवाहका अवस्थाहरू सुरक्षित गर्न पनि सक्षम बनाउँछन्।

कार्यप्रवाहका मुख्य घटकहरू यी हुन्:

**एक्जिक्युटरहरू**

एक्जिक्युटरहरूले इनपुट सन्देश प्राप्त गर्छन्, तोकिएको कार्य गर्छन् र त्यसपछि आउटपुट सन्देश उत्पादन गर्छन्। यसले ठूलो कार्य पूरा गर्ने दिशामा कार्यप्रवाहलाई अगाडि बढाउँछ। एक्जिक्युटर AI एजेन्ट वा आफूले परिभाषित गरेको तर्क हुन सक्छ।

**एजहरू**

कार्यप्रवाहमा सन्देशको प्रवाह परिभाषित गर्न एजहरू प्रयोग गरिन्छ। यी प्रकारका हुन सक्छन्:

*प्रत्यक्ष एजहरू* - एक्जिक्युटरहरूबीचका सरल एक-देखि-एक जडानहरू:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*ससर्त एजहरू* - निश्चित सर्त पूरा भएपछि सक्रिय हुन्छन्। उदाहरणका लागि, होटलका कोठाहरू उपलब्ध नभएमा, एक्जिक्युटरले अन्य विकल्पहरू सुझाउन सक्छ।

*स्विच-केस एजहरू* - परिभाषित सर्तहरूका आधारमा सन्देशहरूलाई विभिन्न एक्जिक्युटरतर्फ पठाउँछन्। उदाहरणका लागि, यात्रु ग्राहकसँग प्राथमिकता पहुँच छ भने उनीहरूको कार्य अर्को कार्यप्रवाहमार्फत सम्हालिनेछ।

*फ्यान-आउट एजहरू* - एउटा सन्देश धेरै गन्तव्यमा पठाउँछन्।

*फ्यान-इन एजहरू* - विभिन्न एक्जिक्युटरबाट धेरै सन्देश सङ्कलन गरी एउटै गन्तव्यमा पठाउँछन्।

**घटनाहरू**

प्रत्येक `event.type` मा `WorkflowEvent` के भयो भनेर हेर्न जाँच गर्नुहोस्:

- `started` - कार्यप्रवाहको कार्यान्वयन सुरु हुन्छ
- `output` - कार्यप्रवाहले आउटपुट उत्पादन गर्छ `event.data`
- `failed` - कार्यप्रवाह त्रुटिसहित समाप्त हुन्छ
- `executor_invoked` - एक्जिक्युटरले प्रक्रिया गर्न सुरु गर्छ
- `executor_completed` - एक्जिक्युटरले प्रक्रिया पूरा गर्छ
- `request_info` - एक्जिक्युटरले इनपुट माग्छ। जवाफ पठाउन प्रयोग गर्नुहोस् `event.request_id` ।

## उन्नत MAF ढाँचाहरू

माथिका खण्डहरूमा Microsoft Agent Framework का मुख्य अवधारणाहरू समेटिएका छन्। अझ जटिल एजेन्टहरू बनाउँदै जाँदा, विचार गर्नुपर्ने केही उन्नत ढाँचाहरू यहाँ छन्:

- **मिडलवेयर संयोजन**: धेरै मिडलवेयर ह्यान्डलरहरूलाई शृङ्खलाबद्ध गर्नुहोस् (लगिङ, प्रमाणीकरण, दर-सीमितीकरण) फङ्सन र च्याट मिडलवेयर प्रयोग गरी एजेन्टको व्यवहारलाई सूक्ष्म रूपमा नियन्त्रण गर्न।
- **कार्यप्रवाह चेकपोइन्टिङ**: लामो समय चल्ने एजेन्ट प्रक्रियाहरू सुरक्षित गर्न र पुनःसुरु गर्न कार्यप्रवाहका घटना र क्रमबद्धता प्रयोग गर्नुहोस्।
- **गतिशील उपकरण छनोट**: प्रत्येक प्रश्नका लागि सान्दर्भिक उपकरणहरू मात्र देखाउन उपकरणका विवरणमाथि RAG र MAF को उपकरण दर्ता संयोजन गर्नुहोस्।
- **बहु-एजेन्ट हस्तान्तरण**: विशेषज्ञ एजेन्टहरूबीच हस्तान्तरण संयोजन गर्न कार्यप्रवाहका एजहरू र ससर्त राउटिङ प्रयोग गर्नुहोस्।

## LangChain होस्टिङ / Microsoft Foundry मा LangGraph एजेन्टहरू

Microsoft Agent Framework एक **फ्रेमवर्क-अन्तरक्रियायोग्य** — तपाईं MAF प्रयोग गरेर लेखिएका एजेन्टहरूमा मात्र सीमित हुनुहुन्न। यदि तपाईंले पहिले नै **LangChain** वा **LangGraph**, लाई **Microsoft Foundry होस्ट गरिएको एजेन्ट** का रूपमा चलाउन सक्नुहुन्छ, जसले गर्दा Foundry ले रनटाइम, सत्रहरू, स्केलिङ, पहिचान र प्रोटोकल एन्डपोइन्टहरू व्यवस्थापन गर्छ, जबकि तपाईंको एजेन्टको तर्क LangGraph मै रहन्छ।

यो `langchain_azure_ai.agents.hosting` प्याकेजमार्फत गरिन्छ, जसले Foundry hosted agents ले प्रयोग गर्ने उही प्रोटोकलहरूमा कम्पाइल गरिएको LangGraph ग्राफ उपलब्ध गराउँछ।

**१. होस्टिङ एक्स्ट्रा इन्स्टल गर्नुहोस्:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

यो `hosting` एक्स्ट्राले Foundry का प्रोटोकल लाइब्रेरीहरू इन्स्टल गर्छ: `azure-ai-agentserver-responses` (OpenAI-सँग मिल्दो `/responses` एन्डपोइन्ट) र `azure-ai-agentserver-invocations` (सामान्य `/invocations` एन्डपोइन्ट).

**२. होस्टिङ प्रोटोकल छान्नुहोस्:**

| प्रोटोकल | होस्ट क्लास | एन्डपोइन्ट | कहिले प्रयोग गर्ने |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | तपाईंलाई OpenAI-सँग मिल्दो च्याट, स्ट्रिमिङ, प्रतिक्रिया इतिहास र कुराकानी थ्रेडिङ चाहिन्छ — संवादात्मक एजेन्टहरूका लागि सिफारिस गरिएको पूर्वनिर्धारित विकल्प। |
| **Invocations** | `InvocationsHostServer` | `/invocations` | तपाईंलाई अनुकूलित JSON संरचना, वेबहुक-जस्तो एन्डपोइन्ट वा गैर-संवादात्मक प्रशोधन चाहिन्छ। |

किनभने **Responses API Foundry मा एजेन्ट-शैलीको विकासका लागि प्राथमिक API हो**, धेरैजसो एजेन्टहरूका लागि `ResponsesHostServer` बाट सुरु गर्नुहोस्।

**३. वातावरणीय चरहरू कन्फिगर गर्नुहोस्** (`az login` पहिले, ताकि `DefaultAzureCredential` ले प्रमाणीकरण गर्न सकोस्):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

पछि एजेन्ट Foundry मा होस्ट गरिएको एजेन्टका रूपमा चल्दा, प्लेटफर्मले `FOUNDRY_PROJECT_ENDPOINT` लाई स्वतः उपलब्ध गराउँछ।

**४. Responses प्रोटोकलमार्फत LangGraph एजेन्ट उपलब्ध गराउनुहोस्:**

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

यसलाई स्थानीय रूपमा चलाउनुहोस् `python main.py`, त्यसपछि `http://localhost:8088/responses`.

**मुख्य व्यवहारहरू:**

- **कुराकानीहरू**: क्लाइन्टहरूले `previous_response_id` वा एउटा `conversation` ID दिएर कुराकानी जारी राख्न सक्छन्। तपाईंको ग्राफ LangGraph चेकपोइन्टरसँग कम्पाइल गरिएको छ भने, Foundry ले कुराकानीको अवस्था चेकपोइन्टसँग जोड्छ (उत्पादन वातावरणमा टिकाउ चेकपोइन्टर प्रयोग गर्नुहोस्; `MemorySaver` स्थानीय परीक्षणका लागि उपयुक्त छ).
- **मानवको सहभागिता**: तपाईंको ग्राफले LangGraph `interrupt()`, `ResponsesHostServer` ले विचाराधीन अवरोधलाई Responses `function_call` / `mcp_approval_request` आइटमका रूपमा देखाउँछ, र क्लाइन्टहरूले मिल्दो `function_call_output` / `mcp_approval_response`.
- **Foundry मा डिप्लोय गर्नुहोस्**: यो स्थानीय `ResponsesHostServer` उदाहरण आफैँमा Foundry डिप्लोयमेन्ट टेम्प्लेट होइन। वास्तविक डिप्लोयमेन्टका लागि हालको [होस्ट गरिएको एजेन्टको द्रुत सुरुवात गाइड](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)छान्नुहोस्, त्यसपछि यसको LangChain/LangGraph मार्ग प्रयोग गर्नुहोस् र नियमित रूपमा अद्यावधिक गरिने [Foundry होस्ट गरिएको एजेन्टको नमुना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)। डिप्लोयमेन्टका लागि **Foundry Project Manager** भूमिका र परियोजनासम्बन्धी थप पूर्वसर्तहरू आवश्यक पर्छन्; स्रोतहरू उपलब्ध गराउनुअघि टेम्प्लेटको समीक्षा गर्नुहोस्।

यस उदाहरणको स्थानीय रूपमा चलाउन सकिने संस्करण [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)मा छ। Invocations प्रोटोकल, अनुकूलित अनुरोध स्किमाहरू र समस्या समाधानसमेत समेटिएको LangGraph होस्टिङको पूर्ण निर्देशिकाका लागि हेर्नुहोस् [LangGraph एजेन्टहरूलाई Foundry होस्ट गरिएका एजेन्टका रूपमा होस्ट गर्नुहोस्](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## कोड नमुनाहरू 

Microsoft Agent Framework का कोड नमुनाहरू यस रिपोजिटरीमा `xx-python-agent-framework` र `xx-dotnet-agent-framework` फाइलहरूमा भेट्टाउन सकिन्छ।

## Microsoft Agent Framework बारे थप प्रश्नहरू छन्?

सामेल हुनुहोस् [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) अन्य सिक्ने व्यक्तिहरूसँग भेट्न, कार्यालय समयमा सहभागी हुन र आफ्ना AI एजेन्टसम्बन्धी प्रश्नहरूको उत्तर पाउन।
## अघिल्लो पाठ

[AI एजेन्टहरूका लागि मेमोरी](../13-agent-memory/README.md)

## अर्को पाठ

[कम्प्युटर प्रयोग गर्ने एजेन्टहरू निर्माण गर्नुहोस् (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->