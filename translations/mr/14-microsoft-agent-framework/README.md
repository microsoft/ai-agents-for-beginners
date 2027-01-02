# Microsoft Agent Framework चा आढावा

![Agent Framework](../../../translated_images/mr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### परिचय

या धड्यात आपण पुढील गोष्टी पाहणार आहोत:

- Microsoft Agent Framework समजून घेणे: प्रमुख वैशिष्ट्ये आणि मूल्य  
- Microsoft Agent Framework च्या प्रमुख संकल्पनांचा आढावा
- प्रगत MAF पॅटर्न: वर्कफ्लो, मिडलवेअर आणि मेमरी

## अध्ययनाची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर, तुम्हाला पुढील गोष्टी करता येतील:

- Microsoft Agent Framework वापरून उत्पादनासाठी तयार AI एजंट तयार करणे
- तुमच्या एजंटिक वापर प्रकरणांमध्ये Microsoft Agent Framework ची मूलभूत वैशिष्ट्ये लागू करणे
- वर्कफ्लो, मिडलवेअर आणि ऑब्झर्व्हेबिलिटीसह प्रगत पॅटर्न वापरणे

## कोड नमुने 

यासाठीचे कोड नमुने [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) या रिपॉझिटरीमध्ये पुढील ठिकाणी मिळतील `xx-python-agent-framework` आणि `xx-dotnet-agent-framework` फाइल्स.

## Microsoft Agent Framework समजून घेणे

![Framework ची ओळख](../../../translated_images/mr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) हे AI एजंट तयार करण्यासाठी Microsoft चे एकीकृत फ्रेमवर्क आहे. उत्पादन आणि संशोधन या दोन्ही वातावरणांमध्ये दिसणाऱ्या विविध एजंटिक वापर प्रकरणांना हाताळण्यासाठी ते लवचिकता देते, ज्यात पुढील गोष्टींचा समावेश आहे:

- **अनुक्रमिक एजंट ऑर्केस्ट्रेशन** टप्प्याटप्प्याने वर्कफ्लो आवश्यक असलेल्या परिस्थितींमध्ये.
- **समांतर ऑर्केस्ट्रेशन** एजंटना एकाच वेळी कार्ये पूर्ण करावी लागतात अशा परिस्थितींमध्ये.
- **गट-चॅट ऑर्केस्ट्रेशन** एजंट एका कार्यावर एकत्रितपणे सहकार्य करू शकतात अशा परिस्थितींमध्ये.
- **हस्तांतरण ऑर्केस्ट्रेशन** उपकार्ये पूर्ण झाल्यावर एजंट एकमेकांकडे कार्य सोपवतात अशा परिस्थितींमध्ये.
- **मॅग्नेटिक ऑर्केस्ट्रेशन** व्यवस्थापक एजंट कार्यांची यादी तयार करून बदलतो आणि कार्य पूर्ण करण्यासाठी उप-एजंटमधील समन्वय हाताळतो अशा परिस्थितींमध्ये.

AI एजंट उत्पादनात वापरण्यासाठी MAF मध्ये पुढील वैशिष्ट्यांचाही समावेश आहे:

- **ऑब्झर्व्हेबिलिटी** OpenTelemetry च्या वापराद्वारे, AI एजंटची प्रत्येक कृती—टूल कॉल, ऑर्केस्ट्रेशनमधील टप्पे आणि रीझनिंग फ्लो यांसह—नोंदवली जाते; तसेच Microsoft Foundry डॅशबोर्डद्वारे कार्यक्षमतेवर देखरेख ठेवता येते.
- **सुरक्षा** Microsoft Foundry वर एजंट स्थानिकरीत्या होस्ट करून; यात भूमिका-आधारित प्रवेश, खाजगी डेटाचे व्यवस्थापन आणि अंगभूत कंटेंट सेफ्टी यांसारखी सुरक्षा नियंत्रणे समाविष्ट आहेत.
- **विश्वसनीयता** एजंट थ्रेड्स आणि वर्कफ्लो थांबवता, पुन्हा सुरू करता आणि त्रुटींमधून पुनर्प्राप्त करता येतात, ज्यामुळे दीर्घकाळ चालणारी प्रक्रिया शक्य होते.
- **नियंत्रण** ह्युमन-इन-द-लूप वर्कफ्लोला समर्थन दिले जाते; त्यामध्ये मानवी मंजुरी आवश्यक असल्याचे कार्यांवर चिन्हांकित केले जाते.

Microsoft Agent Framework पुढील प्रकारे परस्परकार्यशील राहण्यावरही लक्ष केंद्रित करते:

- **क्लाउड-अज्ञेय असणे** - एजंट कंटेनरमध्ये, ऑन-प्रिमाइसेस आणि विविध क्लाउडवर चालू शकतात.
- **प्रदाता-अज्ञेय असणे** - Azure OpenAI आणि OpenAI सह तुमच्या पसंतीच्या SDK द्वारे एजंट तयार करता येतात.
- **खुल्या मानकांचे एकत्रीकरण** - एजंट Agent-to-Agent सारखे प्रोटोकॉल वापरू शकतात(A2A) आणि Model Context Protocol (MCP) इतर एजंट आणि टूल्स शोधण्यासाठी व वापरण्यासाठी.
- **प्लगइन आणि कनेक्टर्स** Microsoft Fabric, SharePoint, Pinecone आणि Qdrant यांसारख्या डेटा व मेमरी सेवांशी कनेक्शन करता येतात.

Microsoft Agent Framework च्या काही मूलभूत संकल्पनांमध्ये ही वैशिष्ट्ये कशी लागू होतात ते पाहूया.

तुमचा Microsoft Agent Framework कोड स्थानिकरीत्या चालवा, होस्टेड एजंट म्हणून Microsoft Foundry वर तैनात करा किंवा Foundry prompt agent शी कनेक्ट करा. Prompt agent वापरल्यास Foundry त्या एजंटचे ऑर्केस्ट्रेशन चालवते; होस्टेड एजंट तैनात केल्यास ऑर्केस्ट्रेशनची जबाबदारी तुमच्या कोडकडे असते, तर Foundry होस्टिंग व्यवस्थापित करते. पाहा [धडा 02 मधील Microsoft एजंट प्रकारांचा थोडक्यात आढावा](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) तुमच्या फ्रेमवर्कची निवड आणि रनटाइम व होस्टिंगच्या निवडी वेगळ्या ठेवण्यासाठी.

## Microsoft Agent Framework च्या प्रमुख संकल्पना

### एजंट

![Agent Framework](../../../translated_images/mr/agent-components.410a06daf87b4fef.webp)

**एजंट तयार करणे**

इन्फरन्स सेवा परिभाषित करून एजंट तयार केले जातात (LLM प्रदाता), AI एजंटने पाळावयाच्या
सूचनांचा संच आणि नियुक्त केलेले `name`.
कोर्सची अवलंबने इन्स्टॉल करा आणि तुमचा Microsoft Foundry प्रकल्प कॉन्फिगर करा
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

Agent Framework मध्ये दोन OpenAI क्लायंटही आहेत. त्यांच्यातील फरक म्हणजे ते कोणते
API कॉल करतात:

• **`OpenAIChatClient`**: Responses API वापरते; एजंट आणि टूल्ससाठी या कोर्समध्ये वापरले जाणारे हे नवीन API आहे.

• **`OpenAIChatCompletionClient`**: Chat Completions API वापरते; हे जुने “संदेश पाठवा, उत्तर मिळवा” API आहे, जे अनेक विद्यमान अॅप्स अजूनही वापरतात.

या कोर्समध्ये दोन्ही क्लायंट Microsoft Foundry मधील मॉडेल डिप्लॉयमेंटशी कनेक्ट होतात. तुम्ही त्यांना
ही मूल्ये `azure_endpoint` आणि `credential`देता; यासाठी `AZURE_OPENAI_ENDPOINT` आणि
`AZURE_OPENAI_DEPLOYMENT` मूल्ये [कोर्स सेटअप मार्गदर्शक](../00-course-setup/README.md):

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

यापैकी कोणता निवडायचा हे निश्चित नसेल, तर निवडा `OpenAIChatClient`. `model` मूल्य हे
तुमच्या Foundry डिप्लॉयमेंटचे नाव असते, त्यामुळे ते
[Foundry मॉडेलच्या निवृत्ती वेळापत्रकानुसार](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
असते, OpenAI च्या वेळापत्रकानुसार नाही.

OpenAI-सुसंगत Chat Completions एंडपॉइंटसाठी, त्याची base URL आणि मॉडेल निर्दिष्ट करा.
या [MiniMax](https://platform.minimaxi.com/) उदाहरणासाठी हेही आवश्यक आहे `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A प्रोटोकॉल वापरणाऱ्या रिमोट एजंटसाठी, पाहा [धडा 11 मधील A2A नमुना](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**एजंट चालवणे**

पूर्ण प्रतिसादासाठी वापरा `agent.run()` अद्यतने येताच मिळवण्यासाठी,
वर लूप चालवा `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

प्रत्येक एजंट रनमध्ये एजंट वापरत असलेले `max_tokens` मॉडेल, `tools` एजंटला कॉल करता येणारी टूल्स आणि एजंटसाठी वापरले जाणारे `model` स्वतःचे मॉडेल यांसारखे पॅरामीटर्स सानुकूलित करण्याचे पर्यायही असू शकतात.

वापरकर्त्याचे कार्य पूर्ण करण्यासाठी विशिष्ट मॉडेल किंवा टूल्स आवश्यक असतील, तेव्हा हे उपयोगी ठरते.

**टूल्स**

एजंट परिभाषित करतानाच टूल्स परिभाषित करता येतात:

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

वापरा `agent.create_session()` आणि प्रत्येक रनसाठी तेच सत्र द्या, म्हणजे
फेऱ्यांमधील संभाषणाची स्थिती कायम राहते. सत्राशिवाय केलेला रन संदर्भ सामायिक करत नाही
आणि त्यामुळे नंतरच्या रनलाही संदर्भ मिळत नाही.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

नंतर वापरण्यासाठी तुम्ही सत्राचे सिरियलायझेशन करून ते साठवू शकता:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**एजंट मिडलवेअर**

वापरकर्त्याची कार्ये पूर्ण करण्यासाठी एजंट टूल्स आणि LLM शी संवाद साधतात. काही परिस्थितींमध्ये, या संवादांच्या दरम्यान एखादी कृती करायची किंवा तिचा मागोवा घ्यायचा असतो. एजंट मिडलवेअरद्वारे हे करता येते:

*फंक्शन मिडलवेअर*

हे मिडलवेअर एजंट आणि तो कॉल करणार असलेल्या फंक्शन/टूल यांच्या दरम्यान एखादी कृती करण्याची सुविधा देते. उदाहरणार्थ, फंक्शन कॉलची लॉग नोंद ठेवायची असल्यास याचा उपयोग होतो.

खालील कोडमध्ये `next` पुढील मिडलवेअर कॉल करायचे की प्रत्यक्ष फंक्शन, हे ठरवते.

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

हे मिडलवेअर एजंट आणि LLM कडे पाठवल्या जाणाऱ्या विनंत्यांच्या दरम्यान एखादी कृती करण्याची किंवा तिची नोंद ठेवण्याची सुविधा देते.

यामध्ये `messages` AI सेवेकडे पाठवली जाणारी माहिती असते.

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

मध्ये [एजंट मेमरी धड्यात](../13-agent-memory/README.md)तुम्ही मेमरी का महत्त्वाची आहे हे पाहिले:
यामुळे एजंटला तुम्ही सांगितलेल्या गोष्टी आठवतात आणि तुम्हाला त्या पुन्हा सांगाव्या लागत नाहीत.
Microsoft Agent Framework मेमरीसाठी तीन मूलभूत घटक देते आणि प्रत्येक घटक
आधीच्या घटकावर आधारलेला आहे. हे तिन्ही एकाच वेळी वापरण्याची गरज नाही. सत्रांपासून सुरुवात करा आणि
एजंटला गरज भासेल तेव्हा इतर घटक जोडा.

*सत्रांसह अल्पकालीन मेमरी*

एक **सत्र** एका संभाषणाचा इतिहास जतन करते. एजंट तुम्ही बोलत असताना वापरत असलेली
नोंदवही समजा. वरील एजंट सत्रे विभागात तुम्ही सत्रे पाहिली:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

काहीही अतिरिक्त सेटअप करण्याची गरज नाही. Agent Framework सत्रातील संदेश तुमच्यासाठी
अंगभूत **इतिहास प्रदात्याचा** (—संदेश लोड आणि सेव्ह करणाऱ्या घटकाचा—वापर करून)
नावाचा `InMemoryHistoryProvider`साठवतो. ही नोंदवही तुमचा प्रोग्राम चालू असेपर्यंतच टिकते.

*संभाषण नंतरसाठी जतन करणे*

अॅप पुन्हा सुरू केल्यानंतर संभाषण पुढे चालू ठेवण्यासाठी सत्र जतन करा आणि ते पुन्हा लोड करा.
`to_dict()` सत्राचा इतिहासासह साध्या डेटामध्ये रूपांतर करते, जो तुम्ही JSON म्हणून साठवू शकता:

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

पुनर्संचयित सत्रात आधीचे
संदेश अजूनही असल्यामुळे एजंट “Lisbon” असे उत्तर देऊ शकतो. प्रत्यक्ष अॅपमध्ये, स्थानिक फाइलऐवजी डेटाबेसमध्ये प्रत्येक वापरकर्त्यासाठी एक जतन केलेले सत्र ठेवणे
सामान्यतः योग्य ठरेल.

*कॉन्टेक्स्ट प्रदात्यांसह दीर्घकालीन मेमरी*

कधी कधी एजंटने *वेगवेगळ्या* संभाषणांमध्येही एखादी गोष्ट लक्षात ठेवावी, उदाहरणार्थ
प्रवाशाची आवडती सीट. हे **कॉन्टेक्स्ट प्रदाता** हाताळतो. हा एक छोटा क्लास आहे, ज्यामध्ये
दोन hooks असतात आणि Agent Framework प्रत्येक रनमध्ये त्यांना कॉल करते:

• **`before_run`**: मॉडेलला कॉल करण्यापूर्वी चालते. एजंटने काय लक्षात ठेवावे हे जोडण्यासाठी वापरा; उदाहरणार्थ, “या प्रवाशाला खिडकीजवळची सीट आवडते”.

• **`after_run`**: मॉडेलचे उत्तर आल्यानंतर चालते. जतन करण्यासारखी नवीन माहिती शोधण्यासाठी वापरा.

एका प्रकारची पसंती लक्षात ठेवणारा छोटा प्रदाता येथे आहे:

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

तो वापरण्यासाठी, प्रदाता `as_agent()` सोबत द्या आणि तेच `client` वापरा, जे तुम्ही या धड्याच्या
सुरुवातीला तयार केले:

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

दुसरा रन नवीन सत्र सुरू करतो, त्यामुळे त्याला पहिल्या संभाषणाचा संदर्भ दिसत नाही. तरीही
एजंट खिडकीजवळची सीट सुचवतो, कारण `before_run` ने जतन केलेली पसंती
त्याच्या सूचनांमध्ये जोडली. सत्रे पूर्वीप्रमाणेच कार्यरत राहतात: तुम्ही स्वतःचा प्रदाता दिला नाही, तर Agent Framework आपोआप
अंगभूत इतिहास प्रदाता जोडते.

हे उदाहरण प्रत्येक वापरकर्त्याच्या पसंती मेमरीमध्ये ठेवते; शिकण्यासाठी हे ठीक आहे.
प्रत्यक्ष अॅपमध्ये, त्या डेटाबेसमध्ये प्रत्येक वापरकर्त्यानुसार जतन कराल. तयार मेमरी सेवा
याच पद्धतीने जोडता येतात. उदाहरणार्थ, ऐच्छिक `agent-framework-mem0` पॅकेज (लेखनाच्या वेळी प्री-रिलीज आवृत्ती
होते) हे उपलब्ध करून देते `Mem0ContextProvider`, जे मेमरी साठवते
[Mem0 मध्ये](../13-agent-memory/README.md#mem0).

**एजंट ऑब्झर्व्हेबिलिटी**

विश्वसनीय आणि देखभाल करण्यास सोप्या एजंटिक प्रणाली तयार करण्यासाठी ऑब्झर्व्हेबिलिटी महत्त्वाची आहे. अधिक चांगल्या ऑब्झर्व्हेबिलिटीसाठी MAF, ट्रेसिंग आणि मेटर्स उपलब्ध करून देण्यासाठी OpenTelemetry शी एकत्रित होते.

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

MAF मध्ये कार्य पूर्ण करण्यासाठी पूर्वनिर्धारित टप्प्यांचा समावेश असलेले वर्कफ्लो उपलब्ध आहेत; या टप्प्यांमध्ये AI एजंट घटक म्हणून समाविष्ट असतात.

वर्कफ्लोमध्ये नियंत्रण प्रवाह अधिक चांगल्या प्रकारे हाताळणारे विविध घटक असतात. वर्कफ्लोमुळे पुढील गोष्टीही शक्य होतात: **बहु-एजंट ऑर्केस्ट्रेशन** आणि **चेकपॉइंटिंग** वर्कफ्लोची स्थिती जतन करण्यासाठी.

वर्कफ्लोचे मुख्य घटक पुढीलप्रमाणे आहेत:

**एक्झिक्यूटर्स**

एक्झिक्यूटर्स इनपुट संदेश स्वीकारतात, त्यांना नेमून दिलेली कार्ये करतात आणि नंतर आउटपुट संदेश तयार करतात. यामुळे मोठे कार्य पूर्ण होण्याच्या दिशेने वर्कफ्लो पुढे सरकतो. एक्झिक्यूटर्स AI एजंट किंवा कस्टम लॉजिक असू शकतात.

**एजेस**

वर्कफ्लोमधील संदेशांचा प्रवाह निश्चित करण्यासाठी एजेस वापरले जातात. त्यांचे प्रकार पुढीलप्रमाणे असू शकतात:

*थेट एजेस* - एक्झिक्यूटर्समधील साधे एक-ते-एक कनेक्शन:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*सशर्त एजेस* - विशिष्ट अट पूर्ण झाल्यावर सक्रिय होतात. उदाहरणार्थ, हॉटेलमधील खोल्या उपलब्ध नसतील, तर एक्झिक्यूटर इतर पर्याय सुचवू शकतो.

*स्विच-केस एजेस* - निश्चित केलेल्या अटींनुसार संदेश वेगवेगळ्या एक्झिक्यूटर्सकडे पाठवतात. उदाहरणार्थ, प्रवाशाला प्राधान्य प्रवेश असल्यास त्याचे कार्य दुसऱ्या वर्कफ्लोद्वारे हाताळले जाऊ शकते.

*फॅन-आउट एजेस* - एक संदेश अनेक लक्ष्यांकडे पाठवतात.

*फॅन-इन एजेस* - वेगवेगळ्या एक्झिक्यूटर्सकडून अनेक संदेश गोळा करून एका लक्ष्याकडे पाठवतात.

**इव्हेंट्स**

वर्कफ्लोची ऑब्झर्व्हेबिलिटी अधिक चांगली करण्यासाठी, MAF अंमलबजावणीसाठी पुढील अंगभूत इव्हेंट्स देते:

- `WorkflowStartedEvent`  - वर्कफ्लोची अंमलबजावणी सुरू होते
- `WorkflowOutputEvent` - वर्कफ्लो आउटपुट तयार करतो
- `WorkflowErrorEvent` - वर्कफ्लोमध्ये त्रुटी येते
- `ExecutorInvokeEvent`  - एक्झिक्यूटर प्रक्रिया सुरू करतो
- `ExecutorCompleteEvent`  - एक्झिक्यूटर प्रक्रिया पूर्ण करतो
- `RequestInfoEvent` - विनंती जारी केली जाते

## प्रगत MAF पॅटर्न

वरील विभागांमध्ये Microsoft Agent Framework च्या प्रमुख संकल्पना समाविष्ट केल्या आहेत. अधिक गुंतागुंतीचे एजंट तयार करताना, पुढील प्रगत पॅटर्नचा विचार करा:

- **मिडलवेअरची जोडणी**: एकाधिक मिडलवेअर हँडलर्सची साखळी तयार करा (लॉगिंग, प्रमाणीकरण, रेट-लिमिटिंग) आणि एजंटच्या वर्तनावर सूक्ष्म नियंत्रण ठेवण्यासाठी फंक्शन व चॅट मिडलवेअर वापरा.
- **वर्कफ्लो चेकपॉइंटिंग**: दीर्घकाळ चालणाऱ्या एजंट प्रक्रिया जतन करण्यासाठी आणि पुन्हा सुरू करण्यासाठी वर्कफ्लो इव्हेंट्स व सिरियलायझेशन वापरा.
- **डायनॅमिक टूल निवड**: प्रत्येक क्वेरीसाठी फक्त संबंधित टूल्स दाखवण्यासाठी, टूल वर्णनांवरील RAG आणि MAF चे टूल रजिस्ट्रेशन एकत्र वापरा.
- **बहु-एजंट हस्तांतरण**: विशेषीकृत एजंटमधील कार्यहस्तांतरणाचे ऑर्केस्ट्रेशन करण्यासाठी वर्कफ्लो एजेस आणि सशर्त राउटिंग वापरा.

## LangChain होस्ट करणे / Microsoft Foundry वर LangGraph एजंट

Microsoft Agent Framework हे **फ्रेमवर्क-इंटरऑपरेबल** आहे — तुम्ही MAF वापरून लिहिलेल्या एजंटपुरते मर्यादित नाही. तुमच्याकडे आधीपासून **LangChain** किंवा **LangGraph**, म्हणून चालवू शकता **Microsoft Foundry होस्टेड एजंट** जेणेकरून Foundry तुमच्यासाठी रनटाइम, सत्रे, स्केलिंग, ओळख आणि प्रोटोकॉल एंडपॉइंट्स व्यवस्थापित करेल, तर तुमचा एजंट लॉजिक LangGraph मध्येच राहील.

हे `langchain_azure_ai.agents.hosting` पॅकेज वापरून केले जाते. हे पॅकेज Foundry होस्टेड एजंट वापरत असलेल्या त्याच प्रोटोकॉलद्वारे संकलित LangGraph ग्राफ उपलब्ध करून देते.

**१. होस्टिंगसाठीचे अतिरिक्त पॅकेज इन्स्टॉल करा:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

हे `hosting` अतिरिक्त पॅकेज Foundry प्रोटोकॉल लायब्ररी इन्स्टॉल करते: `azure-ai-agentserver-responses` (OpenAI-सुसंगत `/responses` एंडपॉइंट) आणि `azure-ai-agentserver-invocations` (सर्वसाधारण `/invocations` एंडपॉइंट).

**२. होस्टिंग प्रोटोकॉल निवडा:**

| प्रोटोकॉल | होस्ट वर्ग | एंडपॉइंट | कधी वापरावे |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | तुम्हाला OpenAI-सुसंगत चॅट, स्ट्रीमिंग, प्रतिसाद इतिहास आणि संभाषण थ्रेडिंग हवे असल्यास — संभाषणात्मक एजंटसाठी हा शिफारस केलेला डीफॉल्ट पर्याय आहे. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | तुम्हाला कस्टम JSON रचना, वेबहुक-शैलीतील एंडपॉइंट किंवा संभाषणात्मक नसलेली प्रक्रिया आवश्यक असल्यास. |

कारण **Foundry मध्ये एजंट-शैलीतील विकासासाठी Responses API हा प्राथमिक API आहे**, बहुतेक एजंटसाठी `ResponsesHostServer` पासून सुरुवात करा.

**३. पर्यावरणीय चल कॉन्फिगर करा** (`az login` आधी `DefaultAzureCredential` प्रमाणीकरण करू शकेल):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

एजंट नंतर Foundry मध्ये होस्टेड एजंट म्हणून चालेल तेव्हा, प्लॅटफॉर्म `FOUNDRY_PROJECT_ENDPOINT` आपोआप इंजेक्ट करते.

**४. Responses प्रोटोकॉलद्वारे LangGraph एजंट उपलब्ध करून द्या:**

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

तो स्थानिक पातळीवर यासह चालवा `python main.py`, त्यानंतर `http://localhost:8088/responses`.

**मुख्य वर्तन:**

- **संभाषणे**: क्लायंट `previous_response_id` किंवा `conversation` ID देऊन संभाषण पुढे चालू ठेवतात. तुमचा ग्राफ LangGraph चेकपॉइंटरसह संकलित केलेला असल्यास, Foundry संभाषणाची स्थिती चेकपॉइंटशी जोडते (उत्पादन वातावरणात टिकाऊ चेकपॉइंटर वापरा; `MemorySaver` स्थानिक चाचणीसाठी योग्य आहे).
- **मानवी हस्तक्षेपाची प्रक्रिया**: तुमचा ग्राफ LangGraph वापरत असल्यास `interrupt()`, `ResponsesHostServer` प्रलंबित व्यत्यय Responses `function_call` / `mcp_approval_request` आयटम म्हणून दर्शवते आणि क्लायंट जुळणारा आयटम वापरून पुढे सुरू ठेवतात `function_call_output` / `mcp_approval_response`.
- **Foundry वर तैनात करा**: हे स्थानिक `ResponsesHostServer` उदाहरण स्वतःहून Foundry तैनातीचा साचा नाही. प्रत्यक्ष तैनातीसाठी, सध्याची [होस्टेड-एजंट द्रुत प्रारंभ मार्गदर्शिका](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)निवडा, त्यातील LangChain/LangGraph मार्ग वापरा आणि देखभाल केलेला [Foundry होस्टेड-एजंट नमुना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)तैनातीसाठी **Foundry Project Manager** भूमिका आणि प्रकल्पासाठीच्या अतिरिक्त पूर्वअटी आवश्यक आहेत; संसाधने तरतूद करण्यापूर्वी साच्याचे पुनरावलोकन करा.

या उदाहरणाची स्थानिक पातळीवर चालवता येणारी आवृत्ती येथे आहे: [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Invocations प्रोटोकॉल, कस्टम विनंती स्कीमा आणि समस्यानिवारणासह LangGraph होस्टिंगच्या संपूर्ण मार्गदर्शकासाठी, हे पहा: [LangGraph एजंटना Foundry होस्टेड एजंट म्हणून होस्ट करा](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## कोड नमुने 

Microsoft Agent Framework साठीचे कोड नमुने या रिपॉझिटरीमध्ये येथे मिळतील: `xx-python-agent-framework` आणि `xx-dotnet-agent-framework` फाइल्स.

## Microsoft Agent Framework बद्दल आणखी प्रश्न आहेत?

सामील व्हा [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) इतर शिकणाऱ्यांना भेटण्यासाठी, कार्यालयीन वेळेतील सत्रांना उपस्थित राहण्यासाठी आणि तुमच्या AI एजंट्सविषयीच्या प्रश्नांची उत्तरे मिळवण्यासाठी.
## मागील धडा

[AI एजंट्ससाठी मेमरी](../13-agent-memory/README.md)

## पुढील धडा

[कॉम्प्युटर वापरणारे एजंट तयार करणे (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->