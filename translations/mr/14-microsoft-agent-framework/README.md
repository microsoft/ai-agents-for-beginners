# Microsoft Agent Framework चा शोध

![Agent Framework](../../../translated_images/mr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### परिचय

या धड्यात आपण पुढील गोष्टी पाहणार आहोत:

- Microsoft Agent Framework समजून घेणे: मुख्य वैशिष्ट्ये आणि मूल्य  
- Microsoft Agent Framework च्या प्रमुख संकल्पनांचा अभ्यास
- प्रगत MAF पॅटर्न: वर्कफ्लो, मिडलवेअर आणि मेमरी

## अभ्यासाची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर, तुम्हाला पुढील गोष्टी करता येतील:

- Microsoft Agent Framework वापरून उत्पादनासाठी सज्ज AI एजंट तयार करणे
- तुमच्या Agentic वापर-प्रकरणांमध्ये Microsoft Agent Framework ची मुख्य वैशिष्ट्ये लागू करणे
- वर्कफ्लो, मिडलवेअर आणि निरीक्षणक्षमता यांसह प्रगत पॅटर्न वापरणे

## कोड नमुने 

यासाठीचे कोड नमुने [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) या रिपॉझिटरीमध्ये येथे मिळतील `xx-python-agent-framework` आणि `xx-dotnet-agent-framework` फाइल्स.

## Microsoft Agent Framework समजून घेणे

![Framework ची ओळख](../../../translated_images/mr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) हे AI एजंट तयार करण्यासाठी Microsoft चे एकीकृत फ्रेमवर्क आहे. उत्पादन आणि संशोधन या दोन्ही वातावरणांत दिसणाऱ्या विविध प्रकारच्या एजंटिक वापर-प्रकरणांना हाताळण्यासाठी ते लवचिकता देते, त्यात पुढील गोष्टींचा समावेश आहे:

- **क्रमिक एजंट ऑर्केस्ट्रेशन** पायरी-पायरीने वर्कफ्लो आवश्यक असलेल्या परिस्थितींमध्ये.
- **समांतर ऑर्केस्ट्रेशन** जेव्हा एजंटना एकाच वेळी कामे पूर्ण करायची असतात अशा परिस्थितींमध्ये.
- **गट गप्पा ऑर्केस्ट्रेशन** एजंट एका कार्यावर एकत्रितपणे सहयोग करू शकतात अशा परिस्थितींमध्ये.
- **हस्तांतरण ऑर्केस्ट्रेशन** उपकार्ये पूर्ण होताच एजंट एकमेकांकडे कार्य सोपवतात अशा परिस्थितींमध्ये.
- **मॅग्नेटिक ऑर्केस्ट्रेशन** जेव्हा व्यवस्थापक एजंट कार्यसूची तयार करून त्यात बदल करतो आणि कार्य पूर्ण करण्यासाठी सबएजंटमधील समन्वय हाताळतो अशा परिस्थितींमध्ये.

उत्पादनात AI एजंट उपलब्ध करून देण्यासाठी, MAF मध्ये पुढील वैशिष्ट्यांचाही समावेश आहे:

- **निरीक्षणक्षमता** OpenTelemetry च्या वापराद्वारे, ज्यामुळे AI एजंटची प्रत्येक कृती—टूलचा वापर, ऑर्केस्ट्रेशनच्या पायऱ्या, तर्कप्रक्रिया आणि Microsoft Foundry डॅशबोर्डद्वारे कामगिरीचे निरीक्षण यांसह—ट्रॅक करता येते.
- **सुरक्षा** एजंटना Microsoft Foundry वर थेट होस्ट करून, ज्यामध्ये भूमिकेवर आधारित प्रवेश, खाजगी डेटाचे व्यवस्थापन आणि अंगभूत सामग्री सुरक्षा यांसारखी सुरक्षा नियंत्रणे समाविष्ट आहेत.
- **विश्वसनीयता** एजंट थ्रेड आणि वर्कफ्लो थांबवता, पुन्हा सुरू करता आणि त्रुटींमधून सावरता येतात, त्यामुळे दीर्घकाळ चालणाऱ्या प्रक्रिया शक्य होतात.
- **नियंत्रण** मानवी हस्तक्षेपासह वर्कफ्लो समर्थित आहेत, ज्यात काही कार्यांसाठी मानवी मंजुरी आवश्यक असल्याचे चिन्हांकित केले जाते.

Microsoft Agent Framework चे लक्ष परस्पर-सुसंगततेवरही आहे, पुढील प्रकारे:

- **क्लाउड-निरपेक्ष असणे** - एजंट कंटेनरमध्ये, ऑन-प्रिमायसेस आणि अनेक वेगवेगळ्या क्लाउडवर चालू शकतात.
- **प्रदाता-निरपेक्ष असणे** - Azure OpenAI आणि OpenAI सह तुमच्या पसंतीच्या SDK वापरून एजंट तयार करता येतात.
- **मुक्त मानकांचे एकत्रीकरण** - एजंट Agent-to-Agent सारखे प्रोटोकॉल वापरू शकतात(A2A) आणि Model Context Protocol (MCP) इतर एजंट आणि टूल्स शोधण्यासाठी आणि वापरण्यासाठी.
- **प्लगइन आणि कनेक्टर** Microsoft Fabric, SharePoint, Pinecone आणि Qdrant यांसारख्या डेटा व मेमरी सेवांशी जोडणी करता येते.

Microsoft Agent Framework च्या काही मुख्य संकल्पनांमध्ये ही वैशिष्ट्ये कशी लागू होतात ते पाहूया.

तुमचा Microsoft Agent Framework कोड स्थानिक पातळीवर चालवा, Microsoft Foundry वर होस्टेड एजंट म्हणून तैनात करा किंवा Foundry prompt agent शी जोडा. Prompt agent वापरल्यास Foundry त्या एजंटचे ऑर्केस्ट्रेशन चालवते; होस्टेड एजंट तैनात केल्यास ऑर्केस्ट्रेशनची जबाबदारी तुमच्या कोडकडे असते आणि Foundry होस्टिंग व्यवस्थापित करते. पाहा [धडा 02 मधील Microsoft एजंट प्रकारांची झटपट ओळख](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) तुमची फ्रेमवर्क निवड आणि रनटाइम व होस्टिंगच्या निवडी वेगळ्या ठेवण्यासाठी.

## Microsoft Agent Framework च्या मुख्य संकल्पना

### एजंट

![Agent Framework](../../../translated_images/mr/agent-components.410a06daf87b4fef.webp)

**एजंट तयार करणे**

इन्फरन्स सेवा निश्चित करून एजंट तयार केला जातो (LLM प्रदाता), तसेच
AI एजंटने पाळावयाच्या सूचनांचा संच आणि नियुक्त केलेले `name`.
कोर्सच्या अवलंबित्वांची स्थापना करा आणि Microsoft Foundry प्रकल्प कॉन्फिगर करा
याचा वापर करून [कोर्स सेटअप मार्गदर्शक](../00-course-setup/README.md) चालवण्यापूर्वी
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

• **`OpenAIChatClient`**: Responses API वापरते; एजंट आणि टूल्ससाठी हा या कोर्समध्ये वापरला जाणारा अधिक नवीन API आहे.

• **`OpenAIChatCompletionClient`**: Chat Completions API वापरते; हा जुना “संदेश पाठवा, प्रतिसाद मिळवा” API असून अनेक विद्यमान अॅप्स अजूनही तो वापरतात.

या कोर्समध्ये, दोन्ही क्लायंट Microsoft Foundry मधील मॉडेल डिप्लॉयमेंटशी जोडले जातात. तुम्ही त्यांना पुढील मूल्ये देता
आणि `azure_endpoint` तसेच `credential`, यांचा वापर करून `AZURE_OPENAI_ENDPOINT` आणि
`AZURE_OPENAI_DEPLOYMENT` मधील मूल्ये [कोर्स सेटअप मार्गदर्शक](../00-course-setup/README.md):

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

कोणता निवडावा याबद्दल खात्री नसल्यास, निवडा `OpenAIChatClient`. `model` मूल्य म्हणजे
तुमच्या Foundry डिप्लॉयमेंटचे नाव, त्यामुळे ते यानुसार ठरते
[Foundry मॉडेल निवृत्तीचे वेळापत्रक](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
OpenAI च्या वेळापत्रकानुसार नव्हे.

OpenAI-सुसंगत Chat Completions एंडपॉइंटसाठी, त्याची बेस URL आणि मॉडेल निर्दिष्ट करा.
या [MiniMax](https://platform.minimaxi.com/) उदाहरणासाठी हे देखील आवश्यक आहे `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A प्रोटोकॉल वापरणाऱ्या रिमोट एजंटसाठी, पाहा [धडा 11 मधील A2A नमुना](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**एजंट चालवणे**

वापरा `agent.run()` पूर्ण प्रतिसादासाठी. प्रतिसाद येताच अद्यतने मिळवण्यासाठी,
वरून पुनरावृत्ती करा `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

प्रत्येक एजंट रनमध्ये वापरल्या जाणाऱ्या पॅरामीटर्ससारखे पर्याय सानुकूलित करण्याची सुविधाही असू शकते `max_tokens` एजंटद्वारे वापरलेले `tools` त्या एजंटला कॉल करता येणारे आणि अगदी `model` एजंटसाठी वापरलेले मॉडेल.

वापरकर्त्याचे कार्य पूर्ण करण्यासाठी विशिष्ट मॉडेल्स किंवा टूल्स आवश्यक असतील, तेव्हा हे उपयुक्त ठरते.

**टूल्स**

एजंटची व्याख्या करतानाच टूल्स निश्चित करता येतात:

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

तसेच एजंट चालवतानाही:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**एजंट सत्रे**

वापरा `agent.create_session()` आणि प्रत्येक रनसाठी तेच सत्र द्या, जेणेकरून
वेगवेगळ्या टप्प्यांतील संभाषणाची स्थिती टिकून राहील. सत्राशिवाय केलेला रन संदर्भ सामायिक करत नाही
पुढील रनसोबत.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

त्यानंतर, पुढील वापरासाठी सत्र जतन करण्यासाठी त्याचे अनुक्रमीकरण करू शकता:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**एजंट मिडलवेअर**

वापरकर्त्याची कामे पूर्ण करण्यासाठी एजंट टूल्स आणि LLM शी संवाद साधतात. काही परिस्थितींमध्ये, या संवादांच्या मधे काही कृती करायची किंवा त्यांचा मागोवा घ्यायचा असतो. एजंट मिडलवेअरद्वारे हे पुढील प्रकारे करता येते:

*फंक्शन मिडलवेअर*

हे मिडलवेअर एजंट आणि तो कॉल करणार असलेल्या फंक्शन टूलच्या मधे एखादी कृती करण्याची सुविधा देते. उदाहरणार्थ, फंक्शन कॉलची नोंद ठेवायची असल्यास याचा वापर करता येईल./चॅट मिडलवेअर

खालील कोडमध्ये `next` पुढील मिडलवेअर किंवा प्रत्यक्ष फंक्शन कॉल करायचे की नाही हे ठरवते.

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

*चॅट मिडलवेअर*

हे मिडलवेअर एजंट आणि LLM कडे जाणाऱ्या विनंत्यांच्या मधे कृती करण्याची किंवा नोंद ठेवण्याची सुविधा देते.

यात महत्त्वाची माहिती असते, जसे की `messages` AI सेवेकडे पाठवले जाणारे.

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

**एजंट मेमरी**

मध्ये [एजंट मेमरी धडा](../13-agent-memory/README.md), मेमरी का महत्त्वाची आहे हे तुम्ही पाहिले:
यामुळे एजंटला तुम्ही सांगितलेल्या गोष्टी लक्षात ठेवता येतात आणि तुम्हाला त्या पुन्हा सांगाव्या लागत नाहीत.
Microsoft Agent Framework मेमरीसाठी तीन मूलभूत घटक देते; प्रत्येक घटक
मागील घटकावर आधारित असतो. तिन्ही घटक एकाच वेळी वापरण्याची गरज नाही. सत्रांपासून सुरुवात करा आणि
तुमच्या एजंटला गरज भासल्यावर इतर घटक जोडा.

*सत्रांसह अल्पकालीन मेमरी*

एक **सत्र** एका संभाषणाचा इतिहास जतन करते. एजंट बोलताना वापरत असलेली वही म्हणून याचा विचार करा.
वरील एजंट सत्रे विभागात तुम्ही सत्रांबद्दल पाहिले:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

यासाठी काही अतिरिक्त सेटअप करण्याची गरज नाही. Agent Framework सत्रातील संदेश तुमच्यासाठी
अंगभूत **इतिहास प्रदात्याचा** (म्हणजे संदेश लोड आणि सेव्ह करणाऱ्या घटकाचा)
वापर करून जतन करते, ज्याचे नाव `InMemoryHistoryProvider`आहे. ही वही तुमचा प्रोग्राम चालू असेपर्यंतच टिकते.

*संभाषण नंतरसाठी जतन करणे*

अॅप पुन्हा सुरू झाल्यानंतर संभाषण पुढे चालू ठेवण्यासाठी, सत्र जतन करा आणि पुन्हा लोड करा.
`to_dict()` सत्राचा इतिहासासह JSON म्हणून साठवता येईल अशा साध्या डेटामध्ये रूपांतर करते:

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

पुनर्संचयित केलेल्या सत्रात आधीचे संदेश अजूनही असल्यामुळे एजंट “लिस्बन” असे उत्तर देऊ शकतो.
प्रत्यक्ष अॅपमध्ये, स्थानिक फाइलऐवजी प्रत्येक वापरकर्त्यासाठी एक जतन केलेले सत्र डेटाबेसमध्ये ठेवणे
अधिक सामान्य आहे.

*संदर्भ प्रदात्यांसह दीर्घकालीन मेमरी*

कधी कधी एजंटने एखादी गोष्ट *वेगवेगळ्या* संभाषणांदरम्यान लक्षात ठेवावी, उदाहरणार्थ
प्रवाशाला आवडणारी सीट. हे **संदर्भ प्रदाता** हाताळतो. हा एक छोटा क्लास आहे ज्यात
दोन हुक असतात; Agent Framework प्रत्येक रनवेळी त्यांना कॉल करते:

• **`before_run`**: मॉडेलला कॉल करण्यापूर्वी चालते. एजंटने काय लक्षात ठेवावे, उदाहरणार्थ “या प्रवाशाला खिडकीजवळची सीट आवडते”, हे जोडण्यासाठी याचा वापर करा.

• **`after_run`**: मॉडेलने उत्तर दिल्यानंतर चालते. जतन करण्यासारखी नवीन तथ्ये शोधण्यासाठी याचा वापर करा.

एका प्रकारची पसंती लक्षात ठेवणारा एक छोटा प्रदाता येथे आहे:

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

तो वापरण्यासाठी, प्रदाता पुढील ठिकाणी द्या `as_agent()` त्याच `client` तुम्ही येथे तयार केलेल्या
या धड्याच्या सुरुवातीला:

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

दुसरा रन नवीन सत्राने सुरू होतो, त्यामुळे त्याला पहिल्या संभाषणाची माहिती दिसू शकत नाही. तरीही
एजंट खिडकीजवळची सीट सुचवतो, कारण `before_run` जतन केलेली पसंती जोडली
त्याच्या सूचनांमध्ये. सत्रे पूर्वीप्रमाणेच कार्यरत राहतात: तुम्ही स्वतःचा प्रदाता न दिल्यास Agent Framework त्याचा
अंगभूत इतिहास प्रदाता आपोआप जोडते.

या उदाहरणात प्रत्येक वापरकर्त्याच्या पसंती मेमरीमध्ये ठेवल्या आहेत, जे शिकण्यासाठी योग्य आहे.
प्रत्यक्ष अॅपमध्ये, त्या प्रत्येक वापरकर्त्यासाठी डेटाबेसमध्ये जतन कराल. तयार मेमरी सेवा
याच प्रकारे जोडता येतात. उदाहरणार्थ, ऐच्छिक `agent-framework-mem0` पॅकेज (लेखनाच्या वेळी प्री-रिलीज आवृत्ती
होते) पुरवते `Mem0ContextProvider`, जे मेमरी येथे साठवते
[Mem0](../13-agent-memory/README.md#mem0).

**एजंट निरीक्षणक्षमता**

विश्वसनीय आणि देखभाल करण्यास सोप्या एजंटिक प्रणाली तयार करण्यासाठी निरीक्षणक्षमता महत्त्वाची आहे. अधिक चांगल्या निरीक्षणक्षमतेसाठी MAF, ट्रेसिंग आणि मेट्रिक्स उपलब्ध करून देण्यासाठी OpenTelemetry शी एकत्रित होते.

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

MAF मध्ये कार्य पूर्ण करण्यासाठी पूर्वनिश्चित पायऱ्यांचा समावेश असलेले आणि त्या पायऱ्यांमध्ये AI एजंट घटक म्हणून वापरणारे वर्कफ्लो उपलब्ध आहेत.

वर्कफ्लोमध्ये नियंत्रण प्रवाह अधिक चांगल्या प्रकारे हाताळण्यासाठी वेगवेगळे घटक असतात. वर्कफ्लोमुळे पुढील गोष्टीही शक्य होतात **बहु-एजंट ऑर्केस्ट्रेशन** आणि **चेकपॉइंटिंग** वर्कफ्लोची स्थिती जतन करण्यासाठी.

वर्कफ्लोचे मुख्य घटक पुढीलप्रमाणे आहेत:

**एक्झिक्युटर**

एक्झिक्युटर इनपुट संदेश स्वीकारतात, त्यांना नेमून दिलेली कामे करतात आणि नंतर आउटपुट संदेश तयार करतात. यामुळे मोठे कार्य पूर्ण करण्याच्या दिशेने वर्कफ्लो पुढे सरकतो. एक्झिक्युटर AI एजंट किंवा कस्टम लॉजिक असू शकतात.

**एज**

वर्कफ्लोमधील संदेशांचा प्रवाह निश्चित करण्यासाठी एज वापरले जातात. ते पुढील प्रकारचे असू शकतात:

*थेट एज* - एक्झिक्युटरमधील साधे, एक-ते-एक जोड:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*सशर्त एज* - विशिष्ट अट पूर्ण झाल्यानंतर सक्रिय होतात. उदाहरणार्थ, हॉटेलमधील खोल्या उपलब्ध नसल्यास, एखादा एक्झिक्युटर इतर पर्याय सुचवू शकतो.

*स्विच-केस एज* - निश्चित केलेल्या अटींनुसार संदेश वेगवेगळ्या एक्झिक्युटरकडे पाठवतात. उदाहरणार्थ, प्रवास करणाऱ्या ग्राहकाला प्राधान्य प्रवेश असल्यास, त्याची कामे दुसऱ्या वर्कफ्लोद्वारे हाताळली जातील.

*फॅन-आउट एज* - एक संदेश अनेक लक्ष्यांकडे पाठवतात.

*फॅन-इन एज* - वेगवेगळ्या एक्झिक्युटरकडून अनेक संदेश गोळा करून एका लक्ष्याकडे पाठवतात.

**इव्हेंट्स**

पहा `event.type` प्रत्येक `WorkflowEvent` वर काय घडले हे जाणून घेण्यासाठी:

- `started` - वर्कफ्लोची अंमलबजावणी सुरू होते
- `output` - वर्कफ्लो आउटपुट तयार करतो `event.data`
- `failed` - वर्कफ्लो त्रुटीसह संपतो
- `executor_invoked` - एक्झिक्युटर प्रक्रिया सुरू करतो
- `executor_completed` - एक्झिक्युटर प्रक्रिया पूर्ण करतो
- `request_info` - एक्झिक्युटर इनपुटची विनंती करतो. उत्तर पाठवण्यासाठी वापरा `event.request_id` उत्तर पाठवण्यासाठी.

## प्रगत MAF पॅटर्न

वरील विभागांमध्ये Microsoft Agent Framework च्या मुख्य संकल्पना समाविष्ट आहेत. अधिक जटिल एजंट तयार करताना, विचारात घेण्यासाठी येथे काही प्रगत पॅटर्न दिले आहेत:

- **मिडलवेअर संयोजन**: अनेक मिडलवेअर हँडलर एकत्र साखळीत जोडा (लॉगिंग, प्रमाणीकरण, दर-मर्यादा) एजंटच्या वर्तनावर बारकाईने नियंत्रण ठेवण्यासाठी फंक्शन आणि चॅट मिडलवेअर वापरून.
- **वर्कफ्लो चेकपॉइंटिंग**: दीर्घकाळ चालणाऱ्या एजंट प्रक्रिया जतन आणि पुन्हा सुरू करण्यासाठी वर्कफ्लो इव्हेंट्स आणि अनुक्रमीकरण वापरा.
- **डायनॅमिक टूल निवड**: प्रत्येक क्वेरीसाठी केवळ संबंधित टूल्स उपलब्ध करून देण्यासाठी, टूल वर्णनांवरील RAG आणि MAF ची टूल नोंदणी एकत्र वापरा.
- **बहु-एजंट हस्तांतरण**: विशेषीकृत एजंटमधील हस्तांतरणाचे ऑर्केस्ट्रेशन करण्यासाठी वर्कफ्लो एज आणि सशर्त राउटिंग वापरा.

## LangChain होस्ट करणे / Microsoft Foundry वर LangGraph एजंट

Microsoft Agent Framework हे **फ्रेमवर्क-परस्परकार्यक्षम** आहे—तुम्ही MAF वापरून लिहिलेल्या एजंटपुरते मर्यादित नाही. तुमच्याकडे आधीपासून **LangChain** किंवा **LangGraph**, वापरून तयार केलेला एजंट असल्यास, तुम्ही तो **Microsoft Foundry होस्ट केलेला एजंट** म्हणून चालवू शकता. त्यामुळे तुमच्या एजंटचे लॉजिक LangGraph मध्येच राहते, तर Foundry तुमच्यासाठी रनटाइम, सत्रे, स्केलिंग, ओळख आणि प्रोटोकॉल एंडपॉइंट्स व्यवस्थापित करते.

हे `langchain_azure_ai.agents.hosting` पॅकेज वापरून केले जाते. हे पॅकेज Foundry होस्ट केलेले एजंट वापरत असलेल्या त्याच प्रोटोकॉलवर संकलित LangGraph ग्राफ उपलब्ध करून देते.

**१. होस्टिंग अतिरिक्त सुविधा स्थापित करा:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

हे `hosting` अतिरिक्त सुविधा Foundry प्रोटोकॉल लायब्ररी स्थापित करते: `azure-ai-agentserver-responses` (OpenAI-सुसंगत `/responses` एंडपॉइंट) आणि `azure-ai-agentserver-invocations` (जेनेरिक `/invocations` एंडपॉइंट).

**२. होस्टिंग प्रोटोकॉल निवडा:**

| प्रोटोकॉल | होस्ट वर्ग | एंडपॉइंट | कधी वापरावे |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | तुम्हाला OpenAI-सुसंगत चॅट, स्ट्रीमिंग, प्रतिसाद इतिहास आणि संभाषण थ्रेडिंग हवे असल्यास—संभाषणात्मक एजंटसाठी हा शिफारस केलेला डीफॉल्ट पर्याय आहे. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | तुम्हाला सानुकूल JSON संरचना, वेबहुक-शैलीतील एंडपॉइंट किंवा गैर-संभाषणात्मक प्रक्रिया आवश्यक असल्यास. |

कारण **Responses API हे Foundry मधील एजंट-शैलीतील विकासासाठीचे प्राथमिक API आहे**, बहुतेक एजंटसाठी `ResponsesHostServer` यापासून सुरुवात करा.

**३. पर्यावरणीय चल कॉन्फिगर करा** (`az login` प्रथम `DefaultAzureCredential` प्रमाणीकरण करू शकते):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

नंतर एजंट Foundry मध्ये होस्ट केलेला एजंट म्हणून चालल्यावर, प्लॅटफॉर्म `FOUNDRY_PROJECT_ENDPOINT` आपोआप इंजेक्ट करते.

**४. Responses प्रोटोकॉलद्वारे LangGraph एजंट उपलब्ध करा:**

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

तो स्थानिकरित्या `python main.py`वापरून चालवा, आणि मग यावर Responses विनंती पाठवा `http://localhost:8088/responses`.

**मुख्य वर्तन:**

- **संभाषणे**: क्लायंट `previous_response_id` किंवा `conversation` ID देऊन संभाषण पुढे चालू ठेवतात. तुमचा ग्राफ LangGraph चेकपॉइंटरसह संकलित केला असल्यास, Foundry संभाषणाची स्थिती चेकपॉइंटशी जोडते (उत्पादन वातावरणात टिकाऊ चेकपॉइंटर वापरा; `MemorySaver` स्थानिक चाचणीसाठी योग्य आहे).
- **मानवी सहभागाची प्रक्रिया**: तुमचा ग्राफ LangGraph वापरत असल्यास `interrupt()`, `ResponsesHostServer` प्रलंबित इंटरप्ट Responses `function_call` / `mcp_approval_request` आयटम म्हणून दाखवते आणि क्लायंट जुळणारा `function_call_output` / `mcp_approval_response`.
- **Foundry वर तैनात करा**: हा स्थानिक `ResponsesHostServer` उदाहरण स्वतःहून Foundry तैनातीचा नमुना नाही. प्रत्यक्ष तैनातीसाठी, सध्याच्या [होस्ट केलेल्या एजंटच्या क्विकस्टार्टचे](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)LangChain निवडा/LangGraph मार्गाचा वापर करा आणि देखभाल केलेला [Foundry होस्ट केलेल्या एजंटचा नमुना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)वापरा. तैनातीसाठी **Foundry Project Manager** भूमिका आणि प्रकल्पाच्या इतर पूर्वअटी आवश्यक आहेत; संसाधने निर्माण करण्यापूर्वी टेम्पलेटचे पुनरावलोकन करा.

या उदाहरणाची स्थानिकरित्या चालवता येणारी आवृत्ती येथे आहे: [कोड-नमुने/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Invocations प्रोटोकॉल, सानुकूल विनंती स्कीमा आणि समस्यानिवारण यांसह LangGraph होस्टिंगविषयीची संपूर्ण मार्गदर्शिका पाहण्यासाठी, हे पहा: [LangGraph एजंटना Foundry होस्ट केलेले एजंट म्हणून होस्ट करा](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## कोडचे नमुने 

Microsoft Agent Framework चे कोड नमुने या रेपॉझिटरीमध्ये येथे मिळतील `xx-python-agent-framework` आणि `xx-dotnet-agent-framework` फाइल्स.

## Microsoft Agent Framework विषयी आणखी प्रश्न आहेत?

सामील व्हा [Microsoft Foundry Discord मध्ये](https://discord.com/invite/ATgtXmAS5D) इतर शिकणाऱ्यांना भेटण्यासाठी, कार्यालयीन वेळेच्या सत्रांना उपस्थित राहण्यासाठी आणि तुमच्या AI एजंटविषयीच्या प्रश्नांची उत्तरे मिळवण्यासाठी.
## मागील धडा

[AI एजंटसाठी मेमरी](../13-agent-memory/README.md)

## पुढील धडा

[कंप्यूटर वापरणारे एजंट तयार करणे (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->