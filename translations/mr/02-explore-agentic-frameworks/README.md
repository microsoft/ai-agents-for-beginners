[![AI एजंट फ्रेमवर्क्सचा आढावा](../../../translated_images/mr/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(या धड्याचा व्हिडिओ पाहण्यासाठी वरील प्रतिमेवर क्लिक करा)_

# AI एजंट फ्रेमवर्क्सचा आढावा

AI एजंट फ्रेमवर्क्स ही AI एजंट्सची निर्मिती, तैनाती आणि व्यवस्थापन सुलभ करण्यासाठी तयार केलेली सॉफ्टवेअर प्लॅटफॉर्म्स आहेत. ही फ्रेमवर्क्स विकसकांना पूर्वनिर्मित घटक, अॅब्स्ट्रॅक्शन्स आणि साधने पुरवतात, ज्यामुळे जटिल AI प्रणालींचा विकास अधिक सुलभ होतो.

AI एजंट विकासातील सामान्य आव्हानांसाठी प्रमाणित पद्धती पुरवून ही फ्रेमवर्क्स विकसकांना त्यांच्या अनुप्रयोगांच्या वैशिष्ट्यपूर्ण पैलूंवर लक्ष केंद्रित करण्यास मदत करतात. AI प्रणाली उभारताना त्या विस्तारक्षमता, सुलभता आणि कार्यक्षमता वाढवतात.

## प्रस्तावना 

या धड्यात पुढील गोष्टींचा समावेश असेल:

- AI एजंट फ्रेमवर्क्स म्हणजे काय आणि त्यांचा वापर करून विकसक काय साध्य करू शकतात?
- एजंटच्या क्षमता झटपट प्रोटोटाइप करण्यासाठी, पुनरावृत्तीने सुधारण्यासाठी आणि अधिक सक्षम करण्यासाठी टीम्स यांचा वापर कसा करू शकतात?
- Microsoft ने तयार केलेल्या फ्रेमवर्क्स आणि साधनांमध्ये काय फरक आहे (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> आणि <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- मी माझ्या विद्यमान Azure इकोसिस्टममधील साधने थेट एकत्रित करू शकतो का, की मला स्वतंत्र उपायांची गरज आहे?
- Microsoft Foundry Agent Service म्हणजे काय आणि ते मला कशी मदत करते?
- तुमच्या गरजांसाठी कोणते Microsoft एजंट प्रकार योग्य आहेत आणि Microsoft Copilot harness (पूर्वावलोकन) रनटाइममध्ये काय बदल घडवते?

## अध्ययनाची उद्दिष्टे

या धड्याची उद्दिष्टे तुम्हाला पुढील गोष्टी समजून घेण्यास मदत करणे आहेत:

- AI विकासात AI एजंट फ्रेमवर्क्सची भूमिका.
- बुद्धिमान एजंट तयार करण्यासाठी AI एजंट फ्रेमवर्क्सचा प्रभावी वापर कसा करावा.
- AI एजंट फ्रेमवर्क्समुळे उपलब्ध होणाऱ्या प्रमुख क्षमता.
- Microsoft Agent Framework आणि Microsoft Foundry Agent Service यांमधील फरक.
- ऑर्केस्ट्रेशन आणि रनटाइमची मालकी कोणाकडे आहे यानुसार Microsoft एजंट प्रकार कसे निवडावेत आणि एजंट प्रकार व Microsoft Copilot harness यांमधील फरक कसा ओळखावा (पूर्वावलोकन).

## AI एजंट फ्रेमवर्क्स म्हणजे काय आणि त्यांचा वापर करून विकसक काय करू शकतात?

पारंपरिक AI फ्रेमवर्क्स तुम्हाला तुमच्या अॅप्समध्ये AI समाकलित करून पुढील प्रकारे ती अधिक चांगली बनवण्यास मदत करू शकतात:

- **वैयक्तिकीकरण**: वापरकर्त्यांचे वर्तन आणि पसंतींचे विश्लेषण करून AI वैयक्तिकृत शिफारसी, आशय आणि अनुभव देऊ शकते.
उदाहरण: Netflix सारख्या स्ट्रीमिंग सेवा पाहण्याच्या इतिहासावर आधारित चित्रपट आणि कार्यक्रम सुचवण्यासाठी AI वापरतात, ज्यामुळे वापरकर्त्यांचा सहभाग आणि समाधान वाढते.
- **स्वयंचलन आणि कार्यक्षमता**: AI पुनरावृत्तीची कामे स्वयंचलित करू शकते, कार्यप्रवाह सुलभ करू शकते आणि कार्यात्मक कार्यक्षमता सुधारू शकते.
उदाहरण: ग्राहक सेवा अॅप्स सामान्य प्रश्न हाताळण्यासाठी AI-आधारित चॅटबॉट्स वापरतात. यामुळे प्रतिसादाचा वेळ कमी होतो आणि अधिक गुंतागुंतीच्या समस्यांसाठी मानवी एजंट्स मोकळे होतात.
- **वापरकर्ता अनुभवात सुधारणा**: आवाज ओळखणे, नैसर्गिक भाषा प्रक्रिया आणि अंदाजाधारित मजकूर यांसारखी बुद्धिमान वैशिष्ट्ये देऊन AI एकूण वापरकर्ता अनुभव सुधारू शकते.
उदाहरण: Siri आणि Google Assistant सारखे आभासी सहाय्यक आवाजातील आदेश समजून घेण्यासाठी आणि त्यांना प्रतिसाद देण्यासाठी AI वापरतात, त्यामुळे वापरकर्त्यांना त्यांच्या उपकरणांशी संवाद साधणे सोपे होते.

### हे सगळे छान वाटते, नाही का? मग AI एजंट फ्रेमवर्कची गरज का आहे?

AI एजंट फ्रेमवर्क्स ही केवळ AI फ्रेमवर्क्सपेक्षा अधिक व्यापक संकल्पना आहे. विशिष्ट उद्दिष्टे साध्य करण्यासाठी वापरकर्ते, इतर एजंट्स आणि पर्यावरणाशी संवाद साधू शकणारे बुद्धिमान एजंट तयार करण्यासाठी ती बनवली आहेत. हे एजंट स्वायत्तपणे वागू शकतात, निर्णय घेऊ शकतात आणि बदलत्या परिस्थितींशी जुळवून घेऊ शकतात. AI एजंट फ्रेमवर्क्समुळे उपलब्ध होणाऱ्या काही प्रमुख क्षमतांकडे पाहूया:

- **एजंट्समधील सहकार्य आणि समन्वय**: गुंतागुंतीची कामे सोडवण्यासाठी एकत्र काम करू, संवाद साधू आणि समन्वय साधू शकणारे अनेक AI एजंट तयार करण्याची सुविधा देते.
- **कामांचे स्वयंचलन आणि व्यवस्थापन**: अनेक टप्प्यांच्या कार्यप्रवाहांचे स्वयंचलन, कामांचे प्रतिनिधीकरण आणि एजंट्समधील कामांचे गतिशील व्यवस्थापन यांसाठी यंत्रणा पुरवते.
- **संदर्भाचे आकलन आणि अनुकूलन**: संदर्भ समजून घेणे, बदलत्या वातावरणाशी जुळवून घेणे आणि रिअल-टाइम माहितीच्या आधारे निर्णय घेणे या क्षमता एजंट्सना देते.

थोडक्यात सांगायचे तर, एजंट्समुळे तुम्ही अधिक काम करू शकता, स्वयंचलनाची पुढची पायरी गाठू शकता आणि आपल्या पर्यावरणातून शिकून त्यानुसार जुळवून घेणाऱ्या अधिक बुद्धिमान प्रणाली तयार करू शकता.

## एजंटच्या क्षमतांचे झटपट प्रोटोटाइप, पुनरावृत्ती आणि सुधारणा कशी करावी?

हे क्षेत्र झपाट्याने बदलत आहे; तरीही बहुतांश AI एजंट फ्रेमवर्क्समध्ये काही समान बाबी असतात, ज्या तुम्हाला झटपट प्रोटोटाइप आणि पुनरावृत्ती करण्यास मदत करू शकतात—उदाहरणार्थ मॉड्युलर घटक, सहयोगी साधने आणि रिअल-टाइम शिक्षण. चला, यांचा सविस्तर विचार करूया:

- **मॉड्युलर घटक वापरा**: AI SDKs मध्ये AI आणि मेमरी कनेक्टर्स, नैसर्गिक भाषेद्वारे किंवा कोड प्लगइन्सद्वारे फंक्शन कॉलिंग, प्रॉम्प्ट टेम्पलेट्स आणि इतर पूर्वनिर्मित घटक उपलब्ध असतात.
- **सहयोगी साधनांचा उपयोग करा**: विशिष्ट भूमिका आणि कामांसह एजंट्स तयार करा, जेणेकरून ते सहयोगी कार्यप्रवाहांची चाचणी घेऊ शकतील आणि त्यात सुधारणा करू शकतील.
- **रिअल-टाइममध्ये शिका**: एजंट्स संवादांमधून शिकतील आणि त्यांचे वर्तन गतिशीलपणे बदलतील अशी फीडबॅक चक्रे लागू करा.

### मॉड्युलर घटक वापरा

Microsoft Agent Framework सारखी SDKs AI कनेक्टर्स, टूल व्याख्या आणि एजंट व्यवस्थापन यांसारखे पूर्वनिर्मित घटक देतात.

**टीम्स हे कसे वापरू शकतात**: टीम्स सुरुवातीपासून सर्वकाही तयार न करता हे घटक पटकन एकत्र करून कार्यरत प्रोटोटाइप तयार करू शकतात, ज्यामुळे जलद प्रयोग आणि पुनरावृत्ती शक्य होते.

**प्रत्यक्षात हे कसे कार्य करते**: वापरकर्त्याच्या इनपुटमधून माहिती काढण्यासाठी पूर्वनिर्मित पार्सर, डेटा साठवण्यासाठी आणि पुन्हा मिळवण्यासाठी मेमरी मॉड्यूल, तसेच वापरकर्त्यांशी संवाद साधण्यासाठी प्रॉम्प्ट जनरेटर वापरता येतो. हे घटक सुरुवातीपासून तयार करण्याची गरज नसते.

**उदाहरण कोड**. Microsoft Agent Framework कसे वापरता येईल याचे उदाहरण पाहूया; त्याचा वापर `FoundryChatClient` मॉडेलकडून टूल कॉलिंगद्वारे वापरकर्त्याच्या इनपुटला प्रतिसाद मिळवण्यासाठी:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

या उदाहरणातून तुम्ही पूर्वनिर्मित पार्सरचा वापर करून वापरकर्त्याच्या इनपुटमधून विमान प्रवासाच्या बुकिंग विनंतीचे मूळ ठिकाण, गंतव्यस्थान आणि तारीख यांसारखी महत्त्वाची माहिती कशी काढू शकता हे दिसते. या मॉड्युलर पद्धतीमुळे तुम्ही उच्च-स्तरीय तर्कावर लक्ष केंद्रित करू शकता.

### सहयोगी साधनांचा उपयोग करा

Microsoft Agent Framework सारखी फ्रेमवर्क्स एकत्र काम करू शकणारे अनेक एजंट तयार करण्यास मदत करतात.

**टीम्स हे कसे वापरू शकतात**: टीम्स विशिष्ट भूमिका आणि कामांसह एजंट्स तयार करू शकतात, ज्यामुळे सहयोगी कार्यप्रवाहांची चाचणी आणि सुधारणा करणे तसेच संपूर्ण प्रणालीची कार्यक्षमता वाढवणे शक्य होते.

**प्रत्यक्षात हे कसे कार्य करते**: डेटा मिळवणे, विश्लेषण करणे किंवा निर्णय घेणे यांसारखी विशेष कामे करणाऱ्या एजंट्सची टीम तयार करता येते. वापरकर्त्याच्या प्रश्नाचे उत्तर देणे किंवा एखादे काम पूर्ण करणे यांसारखे समान उद्दिष्ट साध्य करण्यासाठी हे एजंट संवाद साधू शकतात आणि माहितीची देवाणघेवाण करू शकतात.

**उदाहरण कोड (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

मागील कोडमध्ये अनेक एजंट्स एकत्र काम करून डेटाचे विश्लेषण करतात असे कार्य कसे तयार करता येते हे दिसते. प्रत्येक एजंट विशिष्ट कार्य करतो आणि अपेक्षित परिणाम साध्य करण्यासाठी एजंट्समध्ये समन्वय साधून ते कार्य पूर्ण केले जाते. विशेष भूमिका असलेले समर्पित एजंट तयार केल्याने कामाची कार्यक्षमता आणि कामगिरी सुधारू शकते.

### रिअल-टाइममध्ये शिका

प्रगत फ्रेमवर्क्स रिअल-टाइममध्ये संदर्भ समजून घेण्याच्या आणि त्यानुसार जुळवून घेण्याच्या क्षमता देतात.

**टीम्स हे कसे वापरू शकतात**: टीम्स फीडबॅक चक्रे लागू करू शकतात, ज्यात एजंट्स संवादांमधून शिकतात आणि त्यांचे वर्तन गतिशीलपणे बदलतात. त्यामुळे क्षमतांमध्ये सातत्याने सुधारणा आणि परिष्करण होते.

**प्रत्यक्षात हे कसे कार्य करते**: एजंट्स वापरकर्त्यांचा अभिप्राय, पर्यावरणातील डेटा आणि कामांचे परिणाम यांचे विश्लेषण करून त्यांचा ज्ञानसंग्रह अद्ययावत करू शकतात, निर्णय घेण्याचे अल्गोरिदम बदलू शकतात आणि कालांतराने कामगिरी सुधारू शकतात. या पुनरावृत्तीच्या शिक्षण प्रक्रियेमुळे एजंट बदलत्या परिस्थितीशी आणि वापरकर्त्यांच्या पसंतींशी जुळवून घेतात, तसेच एकूण प्रणालीची परिणामकारकता वाढते.

## Microsoft Agent Framework आणि Microsoft Foundry Agent Service यांमध्ये काय फरक आहे?

या पद्धतींची तुलना करण्याचे अनेक मार्ग आहेत; पण त्यांच्या रचना, क्षमता आणि लक्ष्यित वापरप्रकरणांच्या दृष्टीने काही प्रमुख फरक पाहूया:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework एजंट्स आणि बहु-एजंट कार्यप्रवाह तयार करण्यासाठी SDKs पुरवते. `FoundryChatClient` तुमचा अनुप्रयोग Foundry प्रकल्पातील मॉडेल डिप्लॉयमेंटशी जोडते; ते Foundry-व्यवस्थापित एजंट तयार किंवा प्रकाशित करत नाही. कोड आणि साधने कॉल करणाऱ्या प्रक्रियेत चालतात, आणि Azure identity की न वापरता प्रवेश देते.

**वापरप्रकरणे**: टूल्सचा वापर, अनेक टप्प्यांचे कार्यप्रवाह आणि एंटरप्राइझ समाकलन परिस्थितींसह उत्पादनासाठी सज्ज AI एजंट तयार करणे.

Microsoft Agent Framework च्या काही महत्त्वाच्या मूलभूत संकल्पना पुढीलप्रमाणे आहेत:

- **एजंट्स**. `FoundryChatClient` हे मॉडेल क्लायंट आहे. याला कॉल केल्यास `provider.as_agent()` तुमच्या अनुप्रयोगात Agent Framework एजंट तयार होतो; त्याचे नाव, सूचना आणि टूल्स कॉन्फिगर केले जातात. एजंट पुढील गोष्टी करू शकतो:
  - **वापरकर्त्यांचे संदेश प्रक्रिया करणे** आणि तुमच्या Foundry प्रकल्पातील मॉडेल डिप्लॉयमेंटचा वापर करून उत्तरे तयार करणे.
  - **टूल्स कॉल करणे** संभाषणाच्या संदर्भानुसार स्वयंचलितपणे.
  - **संभाषण सुरू ठेवणे** तुमचा अनुप्रयोग तोच थ्रेड पुन्हा वापरत असल्यास.

  एजंट कसा तयार करायचा हे दाखवणारा कोड स्निपेट येथे आहे:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **टूल्स**. एजंट आपोआप वापरू शकेल अशी Python फंक्शन्स टूल्स म्हणून परिभाषित करण्याची सुविधा हे फ्रेमवर्क देते. एजंट तयार करताना टूल्सची नोंदणी केली जाते:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **बहु-एजंट समन्वय**. वेगवेगळे विशेषीकरण असलेले अनेक एजंट तयार करून त्यांच्या कामात समन्वय साधता येतो:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Azure Identity समाकलन**. हे फ्रेमवर्क सुरक्षित, की-विरहित प्रमाणीकरणासाठी `AzureCliCredential` (किंवा `DefaultAzureCredential`) वापरते; त्यामुळे API की थेट व्यवस्थापित करण्याची गरज राहत नाही.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (पूर्वी Azure AI Agent Service) ही एजंट तयार करण्यासाठी, तैनात करण्यासाठी आणि विस्तारण्यायोग्य बनवण्यासाठी व्यवस्थापित प्लॅटफॉर्म आहे. ती Microsoft Foundry मधील समर्थित मॉडेल्स आणि टूल्ससह प्रॉम्प्ट एजंट्स, आवाज-आधारित प्रॉम्प्ट एजंट्स आणि होस्ट केलेले एजंट्स यांना समर्थन देते.

Foundry ओळख, विस्तारक्षमता आणि निरीक्षणक्षमता पुरवते. तुम्ही निवडलेल्या एजंट प्रकारावरून Foundry ऑर्केस्ट्रेशन व्यवस्थापित करेल की तुमचा स्वतःचा एजंट कोड चालवेल हे ठरते.

मुख्य Python नोटबुक एजंट तुमच्या कर्नलमध्ये चालवते आणि प्रकल्पाच्या Responses API कडे विनंत्या पाठवते. त्याऐवजी एजंट Foundry मध्ये चालवण्यासाठी व्यवस्थापित प्रॉम्प्ट एजंट तयार करा किंवा तुमचा फ्रेमवर्क कोड होस्ट केलेला एजंट म्हणून तैनात करा.

### व्यवस्थापित प्रॉम्प्ट एजंट तयार करा

याच्या विपरीत, `provider.as_agent()`, `project.agents.create_version()` तुमच्या प्रकल्पात आवृत्तीबद्ध व्याख्या जतन करते. हे उदाहरण [कोर्स सेटअप](../00-course-setup/README.md)मधील कॉन्फिगरेशन वापरते. हे मेनू सहाय्यकाला एकाच संभाषणात दोन प्रश्न विचारते, त्यानंतर तयार केलेले संभाषण आणि आवृत्ती काढून टाकते.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Microsoft Copilot harness वापरून प्रॉम्प्ट एजंट तयार करा (पूर्वावलोकन)

harness हा **नवीन प्रॉम्प्ट एजंटसाठी**, पर्यायी रनटाइम आहे; तो एजंटचा दुसरा प्रकार नाही. रेपॉझिटरीच्या मूळ फोल्डरमधून [harness तयार करणे आणि सुरू करणे याचा नमुना](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) पूर्ण केल्यानंतर चालवा: [कोर्स सेटअप](../00-course-setup/README.md). हा नमुना `.env`मधील प्रकल्प एंडपॉइंट आणि मॉडेल डिप्लॉयमेंट वापरतो, अद्वितीय नावाचा प्रॉम्प्ट एजंट तयार करतो, एजंट-व्याप्तीच्या Responses क्लायंटद्वारे त्याला चालवतो आणि नंतर संभाषण व एजंट हटवतो.

या नमुन्यात harness ला त्याच्या स्वतंत्र वर्कस्पेसमध्ये काल्पनिक प्रवास-कार्यक्रम तयार करून वाचण्यास सांगितले आहे. अंगभूत वर्कस्पेस टूल्स डीफॉल्टनुसार सक्षम असतात; मात्र मॉडेल आणि टूल्सची उपलब्धता प्रकल्पाचा प्रदेश आणि सेवा धोरणावर अवलंबून असते. प्रकल्पासाठी **Foundry User**, भूमिका आवश्यक आहे. तसेच harness ला समर्थन देणाऱ्या प्रदेशात मॉडेलने तर्कशक्ती आणि टूल कॉलिंगला समर्थन दिले पाहिजे. पूर्वावलोकन वैशिष्ट्ये बदलू शकतात आणि उत्पादनासाठी Foundry harness पूर्वावलोकन वापरण्याची Microsoft शिफारस करत नाही. harness साठी स्पष्ट संभाषण आणि एजंट-व्याप्तीचा एंडपॉइंट आवश्यक आहे; त्याऐवजी प्रकल्प-स्तरीय Responses एंडपॉइंट किंवा `previous_response_id`.

### होस्ट केलेला एजंट तैनात करा

होस्ट केलेला एजंट तुमचा फ्रेमवर्क कोड Foundry मध्ये चालवतो. वरील प्रॉम्प्ट-एजंट उदाहरणापेक्षा वेगळा हा पर्याय अनुप्रयोगाचा कोड पॅकेज करून तैनात करतो आणि त्यासाठी **Foundry Project Manager** भूमिका, सुसंगत प्रकल्प/मॉडेल आणि Application Insights सारख्या होस्ट केलेल्या एजंटच्या पूर्वअटी आवश्यक आहेत. पुढील सूचनांचे पालन करा: [होस्ट केलेल्या एजंटसाठीची जलद सुरुवात](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) आणि त्यातील [Microsoft Agent Framework Responses नमुना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) यांच्या मदतीने तयार करणे, तैनात करणे, सुरू करणे आणि साफसफाई करणे असा अद्ययावत सुरुवातीपासून शेवटपर्यंतचा कार्यप्रवाह पूर्ण करा.

विद्यमान [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) फ्रेमवर्क कोड Responses प्रोटोकॉल स्थानिक पातळीवर कसा हाताळू शकतो हे दाखवतो; मात्र तो स्वतःहून Foundry तैनाती नाही. पहा: [Lesson 16](../16-deploying-scalable-agents/README.md) उत्पादन तैनातीच्या पद्धतींसाठी.

### मूलभूत संकल्पना

- **एजंट आवृत्ती**: Foundry मध्ये साठवलेले मॉडेल, सूचना आणि टूल्स. एजंटचा नावाने संदर्भ दिल्यास सेवा प्रत्येक टर्नमध्ये ती व्याख्या वापरू शकते.
- **संभाषण**: सेवेच्या बाजूला साठवलेला इतिहास, जो दोन्ही कॉल्समध्ये सामायिक असतो. त्याचा ID पुन्हा वापरल्यास मेनू सहाय्यकाला “ते” कशासाठी वापरले आहे हे समजते.
- **प्रतिसाद**: एका टर्नचा परिणाम; त्यात मजकूर आणि टूल कॉल्स असू शकतात. मजकूरातील उत्तरासाठी वाचा: `output_text` मजकूरातील उत्तरासाठी.

पहा: [Microsoft Foundry प्रॉम्प्ट-एजंटसाठीची जलद सुरुवात](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) सेवेचा जीवनचक्र आणि इतर भाषांतील उदाहरणांसाठी.

**वापरप्रकरणे**: Microsoft Foundry Agent Service ही सुरक्षित, विस्तारक्षम आणि लवचिक AI एजंट तैनातीची गरज असलेल्या एंटरप्राइझ अनुप्रयोगांसाठी तयार केली आहे.

## या पद्धतींमध्ये काय फरक आहे?
 
या पद्धतींमध्ये काही साम्य आहे असे वाटू शकते; परंतु त्यांच्या रचना, क्षमता आणि लक्ष्यित वापरप्रकरणांच्या दृष्टीने काही प्रमुख फरक आहेत:
 
- **Microsoft Agent Framework (MAF)**: AI एजंट तयार करण्यासाठीचे उत्पादनासाठी सज्ज SDK आहे. टूल कॉलिंग, संभाषण व्यवस्थापन आणि Azure identity समाकलनासह एजंट तयार करण्यासाठी ते सुलभ API देते.
- **Microsoft Foundry Agent Service**: Microsoft Foundry मधील एजंट्ससाठीचे प्लॅटफॉर्म आणि तैनाती सेवा आहे. Azure OpenAI, Azure AI Search, Bing Search आणि कोड अंमलबजावणीसारख्या सेवांशी ती अंगभूत कनेक्टिव्हिटी देते.
 
तरीही कोणता पर्याय निवडावा हे समजत नाहीये?

### वापरप्रकरणे
 
काही सामान्य वापरप्रकरणे पाहून आम्ही तुम्हाला मदत करू शकतो का ते पाहूया:
 
> प्रश्न: मी उत्पादनासाठी AI एजंट अनुप्रयोग तयार करत आहे आणि लवकर सुरुवात करू इच्छितो
>

>उत्तर: Microsoft Agent Framework हा एक उत्तम पर्याय आहे. तो `FoundryChatClient` द्वारे सोपा, Python-सुलभ API देतो, ज्याच्या मदतीने तुम्ही केवळ काही ओळींच्या कोडमध्ये टूल्स आणि सूचना असलेले एजंट परिभाषित करू शकता.

>प्रश्न: Search आणि कोड अंमलबजावणीसारख्या Azure समाकलनांसह एंटरप्राइझ-स्तरीय तैनातीची मला गरज आहे
>
> उ: Microsoft Foundry Agent Service हा सर्वात योग्य पर्याय आहे. ही एक प्लॅटफॉर्म सेवा आहे, जी अनेक मॉडेल्स, Azure AI Search, Bing Search आणि Azure Functions यांसाठी अंगभूत क्षमता देते. Foundry Portal मध्ये एजंट तयार करणे आणि त्यांना मोठ्या प्रमाणावर तैनात करणे यामुळे सोपे होते.
 
> प्र: मला अजूनही गोंधळ होतोय, फक्त एक पर्याय सांगा
>
> उ: तुमचे एजंट तयार करण्यासाठी Microsoft Agent Framework पासून सुरुवात करा; आणि त्यांना उत्पादन वातावरणात तैनात व मोठ्या प्रमाणावर चालवण्याची गरज असेल तेव्हा Microsoft Foundry Agent Service वापरा. या दृष्टिकोनामुळे एजंटच्या लॉजिकवर झटपट पुनरावृत्ती करता येते आणि एंटरप्राइझमध्ये तैनातीसाठी स्पष्ट मार्गही मिळतो.
 
मुख्य फरकांचा सारांश एका तक्त्यात पाहूया:

| फ्रेमवर्क | मुख्य उद्देश | मूलभूत संकल्पना | वापराची उदाहरणे |
| --- | --- | --- | --- |
| Microsoft Agent Framework | टूल कॉलिंगसह सुव्यवस्थित एजंट SDK | एजंट, टूल्स, Azure Identity | AI एजंट तयार करणे, टूल्सचा वापर, अनेक टप्प्यांचे वर्कफ्लो |
| Microsoft Foundry Agent Service | लवचिक मॉडेल्स, एंटरप्राइझ सुरक्षा, कोड निर्मिती, टूल कॉलिंग | मॉड्युलॅरिटी, सहयोग, प्रक्रिया ऑर्केस्ट्रेशन | सुरक्षित, विस्तारक्षम आणि लवचिक AI एजंट तैनाती |

## Microsoft एजंटचे प्रकार एका नजरेत

Microsoft प्लॅटफॉर्मनुसार एजंटचे वर्गीकरण करते, त्यामुळे एकाच शब्दाचा अर्थ वेगवेगळे पर्याय असू शकतात. एका प्रश्नापासून सुरुवात करा: **ऑर्केस्ट्रेशन आणि रनटाइम कोणाच्या ताब्यात आहे — Microsoft च्या की तुमच्या?** ऑर्केस्ट्रेशन म्हणजे पुढे काय करायचे हे ठरवणे: मॉडेलला कॉल करायचा, टूल वापरायचे की काम दुसऱ्याकडे सोपवायचे. रनटाइम हे वातावरण आहे, जे या पायऱ्या पार पाडते.

हा प्रश्न Lesson 01 मधील वर्तनावर आधारित एजंटच्या प्रकारांपासून वेगळा ठेवा. उद्दिष्टाधारित प्रवास सहाय्यक Microsoft च्या अनेक वेगवेगळ्या प्लॅटफॉर्मचा वापर करू शकतो. इथे तुम्ही ते कसे तयार करायचे आणि चालवायचे हे निवडत आहात; त्याचे उद्दिष्ट बदलत नाही. एजंटच्या अंमलबजावणीचा किती भाग तुमच्या ताब्यात हवा हे आधी ठरवा, मग प्लॅटफॉर्मच्या पर्यायांची तुलना करा.

### Microsoft 365 Copilot

तुमचे वापरकर्ते Microsoft 365 Copilot मध्ये काम करत असतील, तर Copilot चे स्वतःचे इंजिन विस्तारित करायचे की स्वतःचे इंजिन असलेला एजंट जोडायचा, हे निवडा. दोन्ही पद्धतींनी एजंट लोक जिथे काम करतात तिथे उपलब्ध होऊ शकतो; मुख्य फरक एवढाच की त्याचे मॉडेल्स आणि ऑर्केस्ट्रेशन कोण नियंत्रित करते.

| प्रकार | तो काय आहे | कोण चालवते | कशाच्या मदतीने तयार करायचा |
| --- | --- | --- | --- |
| घोषणात्मक एजंट | तुमच्या सूचना, ज्ञान आणि कृती Copilot च्या ऑर्केस्ट्रेटर व मॉडेल्समध्ये जोडतो. Microsoft 365 ची सुरक्षा, अनुपालन आणि Responsible AI आवश्यकता लागू होतात. | Microsoft Microsoft 365 मध्ये इंजिन चालवते. एजंट होस्ट करण्याची वेगळी गरज नाही. | Agent Builder किंवा Copilot Studio; समर्थित प्रो-कोड परिस्थितींसाठी सध्याची शिफारस Work IQ Dev Tools आहे. |
| कस्टम इंजिन एजंट | जटिल, स्वायत्त किंवा एजंट-टू-एजंट परिस्थितींसाठी मॉडेल्स, ऑर्केस्ट्रेशन, ज्ञान आणि कौशल्ये निवडण्याची मुभा देतो. | तुम्ही निवडलेले इंजिन Copilot च्या अंगभूत ऑर्केस्ट्रेशनच्या बाहेर चालते. कस्टम सोल्यूशन्स Microsoft 365 च्या बाहेर होस्ट करावे लागतात; Copilot Studio हा व्यवस्थापित पर्याय देते. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

एजंट कोणत्या अॅपमध्ये दिसतो यावरूनच निवड करू नका. Teams किंवा Outlook मधील अनुभव म्हणजे घोषणात्मक एजंटच असेल असे नाही. त्या अनुभवामागे तुमची स्वतःची मॉडेल्स आणि ऑर्केस्ट्रेशन हवी असल्यास, त्याऐवजी कस्टम इंजिन एजंटचा विचार करा. कस्टम इंजिन वापरताना, तुमचे सोल्यूशन सुरक्षा, अनुपालन आणि Responsible AI च्या आवश्यकता पूर्ण करते याची खात्री करण्याची जबाबदारीही तुमची असते.

### Microsoft Foundry Agent Service

Azure मध्ये Foundry Agent Service कॉन्फिगरेशन आणि कोड यांमधील असाच पर्याय देते. सूचना, मॉडेल आणि टूल्स यांतून तुमची गरज स्पष्ट होत असेल तर prompt agent निवडा. तुमच्या अॅप्लिकेशनने फ्रेमवर्क आणि ऑर्केस्ट्रेशन पुरवणे आवश्यक असेल तर hosted agent निवडा.

| प्रकार | तो काय आहे | कोण चालवते | कधी निवडावा |
| --- | --- | --- | --- |
| Prompt agent | मॉडेल, सूचना आणि टूल्सचे आवृत्तीबद्ध कॉन्फिगरेशन, ज्याला Responses API द्वारे कॉल केले जाते. | Foundry ऑर्केस्ट्रेशन आणि रनटाइम चालवते. | ऑर्केस्ट्रेशन कोड तैनात न करता सर्वात जलद मार्ग हवा आहे. |
| Microsoft Copilot harness असलेला prompt agent (पूर्वावलोकन) | तोच prompt-agent प्रकार, पण पर्यायी व्यवस्थापित harness रनटाइमसह. | Foundry harness आणि त्याचे विलग वर्कस्पेस चालवते. | अनेक टप्प्यांची फाइल, टूल किंवा कौशल्यांशी संबंधित कामासाठी समर्थन हवे आहे आणि पूर्वावलोकनाच्या मर्यादा मान्य आहेत. |
| आवाज-आधारित prompt agent | Voice Live द्वारे जोडलेला रिअल-टाइम व्हॉइस एजंट. | Foundry व्हॉइस ऑर्केस्ट्रेशन व्यवस्थापित करते. | व्हॉइस ऑर्केस्ट्रेशन होस्ट न करता बोलून संवाद साधायचा आहे. |
| Hosted agent | तुमचा कोड आणि Microsoft Agent Framework किंवा LangGraph सारखे फ्रेमवर्क कंटेनरमध्ये चालते. | एजंटचे लॉजिक तुमच्या ताब्यात असते; Foundry एंडपॉइंट, ओळख, स्केलिंग आणि निरीक्षणक्षमता पुरवते. | तुमचे स्वतःचे फ्रेमवर्क, स्थिती, मिडलवेअर किंवा मल्टी-एजंट ऑर्केस्ट्रेशन हवे आहे. या अभ्यासक्रमातील Agent Framework कोडसाठी हाच तैनातीचा मार्ग आहे. |

Foundry ला कॉल करण्यासाठी सेव्ह केलेला एजंट आवश्यक नाही. प्रत्येक विनंतीवर तुमचे अॅप्लिकेशन मॉडेल, सूचना आणि टूल्स पुरवत असेल, तर Responses API ला थेट कॉल करा. हा पर्याय सेव्ह केलेल्या prompt agent पासून वेगळा ठेवा: एजंटची व्याख्या आवृत्तीबद्ध Foundry agent संसाधनात नसून तुमच्या अॅप्लिकेशनमध्ये असते.

> [!NOTE]
> Foundry declarative workflows (पूर्वावलोकन) 1 डिसेंबर 2026 रोजी निवृत्त झाले. त्याऐवजी Microsoft Agent Framework वापरून कोड-आधारित ऑर्केस्ट्रेशन करा. या निवृत्तीचा hosted agents मधील कोड-आधारित ऑर्केस्ट्रेशनवर परिणाम होत नाही. पाहा: [वर्कफ्लो स्थलांतर मार्गदर्शन](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — नवीन एजंट प्रकार नव्हे, तर रनटाइम

Harness हे मॉडेलभोवतीचे इंजिन आहे, जे एजंट लूप चालवते. हा **Microsoft Copilot harness (पूर्वावलोकन)** रनटाइममध्ये पुढची पायरी ठरवतो, टूल्स कॉल करतो, कौशल्ये लागू करतो, सँडबॉक्समधील फाइल्सवर काम करतो आणि उप-एजंटना काम सोपवतो. Microsoft हा लूप आणि सँडबॉक्स चालवते; तुम्ही ज्ञान, कौशल्ये आणि टूल्स पुरवता.

**Foundry मध्ये (सार्वजनिक पूर्वावलोकन)**, 28 ऑक्टोबर 2026 रोजी घोषित केलेले harness हे prompt agents साठी पर्यायी रनटाइम आहे. तुमचा संसाधन prompt agent च राहतो आणि तुम्ही त्याला Responses API द्वारेच कॉल करता. हा रनटाइम निवडल्याने तुमचा एजंट hosted agent होत नाही.

यात अंगभूत फाइल-सिस्टम, शेल, वेब-फेच आणि उप-एजंट टूल्स, तसेच समर्थित MCP टूल्स आणि फोल्डरच्या स्वरूपात पॅकेज केलेली पुन्हा वापरता येणारी कौशल्ये समाविष्ट आहेत `SKILL.md`. [Lesson 12 मधील context engineering](../12-context-engineering/README.md)या संकल्पनेशी जोडून पाहा: कौशल्यांमुळे एजंटला कामासाठी पुन्हा वापरता येणाऱ्या प्रक्रिया आणि पूरक संदर्भ मिळतात.

**Copilot Studio मध्ये (पूर्वावलोकन)**, harness हा मानक harness चा पर्याय आहे. स्पष्ट संभाषण-विषय तयार करण्याऐवजी एजंटचे वर्णन नैसर्गिक भाषेत करा. कौशल्ये prompt tools ची जागा घेतात, hooks हे topics ची जागा घेतात आणि code interpreter अंगभूत असतो. मेमरी (पूर्वावलोकन) मागील संवादांमधील संदर्भ जोडते; मेमरीच्या मूलभूत संकल्पनांसाठी [Lesson 13](../13-agent-memory/README.md) पाहा. या एजंटची निर्मिती, चाचणी, मूल्यमापन आणि वापर यांसाठी वापर-आधारित बिलिंगद्वारे Copilot Credits खर्च होऊ शकतात.

हा पर्याय निवडण्यापूर्वी पूर्वावलोकनाच्या मर्यादा तपासा. Foundry मध्ये एजंट तयार करतानाच harness निवडा; आधीपासून असलेल्या एजंटसाठी ते बदलता येत नाही आणि स्वतःचे मॉडेल वापरण्यास समर्थन नाही. Copilot Studio मध्येही निर्मितीच्या वेळी निवड करावी लागते; मात्र सध्याच्या दस्तऐवजीकरणानुसार मानक-harness एजंटपासून harness-आधारित एजंट तयार करता येतो; परत हस्तांतरित करणे समर्थित नाही. दोन्ही प्लॅटफॉर्ममध्ये स्थलांतराचे पर्याय सारखेच आहेत असे गृहीत धरू नका. उत्पादन वर्कलोडसाठी Microsoft Foundry harness पूर्वावलोकनाची शिफारस करत नाही.

### मी कोणता पर्याय निवडावा?

> प्र: माझा एजंट Teams किंवा Outlook मध्ये आहे आणि सर्व काही Microsoft ने चालवावे असे मला वाटते.
>
> उ: Microsoft 365 Copilot चे इंजिन वापरणारा घोषणात्मक एजंट निवडा.

> प्र: Azure मध्ये सर्वात जलद, नियमनबद्ध एजंट हवा आहे.
>
> उ: Foundry prompt agent पासून सुरुवात करा.

> प्र: माझ्या prompt agent ला अनेक टप्प्यांचे फाइल, टूल आणि कौशल्यांशी संबंधित काम करायचे आहे आणि पूर्वावलोकन वापरणे मला मान्य आहे.
>
> उ: Microsoft Copilot harness असलेल्या prompt agent चा विचार करा (पूर्वावलोकन).

> प्र: मला माझे स्वतःचे फ्रेमवर्क, स्थिती, मिडलवेअर किंवा मल्टी-एजंट ऑर्केस्ट्रेशन हवे आहे.
>
> उ: Foundry hosted agent निवडा.

> प्र: मला माझी स्वतःची मॉडेल्स आणि ऑर्केस्ट्रेशन हवे आहे, पण वापरकर्त्यांना एजंट Microsoft 365 Copilot मध्ये दिसावा.
>
> उ: कस्टम इंजिन एजंट निवडा.

साधारण नियम: **विचारशक्ती Microsoft ने चालवावी आहे? घोषणात्मक किंवा prompt agent. विचारशक्ती तुमच्या ताब्यात हवी आहे? कस्टम इंजिन किंवा hosted agent.** इथे “विचारशक्ती” म्हणजे ऑर्केस्ट्रेशन, केवळ मॉडेल निवड नव्हे.

### ज्ञानपडताळणी

**1. Microsoft Copilot harness हा नवीन एजंट प्रकार आहे का?**

<details>
<summary>उत्तर</summary>

नाही. हा रनटाइमचा पर्याय आहे; Foundry prompt agent हा prompt agent च राहतो.
</details>

**2. कोणता Foundry agent प्रकार Microsoft Agent Framework कोड तैनात करतो?**

<details>
<summary>उत्तर</summary>

Hosted agent.
</details>

**3. कोणता Microsoft 365 एजंट प्रकार Copilot चा स्वतःचा ऑर्केस्ट्रेटर वापरतो?**

<details>
<summary>उत्तर</summary>

घोषणात्मक एजंट.
</details>

## मी माझ्या सध्याच्या Azure इकोसिस्टममधील टूल्स थेट एकत्रित करू शकतो का, की स्वतंत्र सोल्यूशन्सची गरज आहे?

होय, तुम्ही Azure इकोसिस्टममधील सध्याची टूल्स थेट Microsoft Foundry Agent Service सोबत एकत्रित करू शकता; विशेषतः ही सेवा इतर Azure सेवांसोबत सहजपणे काम करण्यासाठी तयार केली आहे. उदाहरणार्थ, तुम्ही Bing, Azure AI Search आणि Azure Functions एकत्रित करू शकता. Microsoft Foundry सोबतही सखोल एकत्रीकरण आहे.

Microsoft Agent Framework Azure सेवांसोबतही एकत्रित होते, याद्वारे `FoundryChatClient` आणि Azure identity, ज्यामुळे तुम्ही तुमच्या एजंट टूल्समधून थेट Azure सेवांना कॉल करू शकता.

## नमुना कोड

Foundry नोटबुकसाठी, हे पूर्ण करा: [अभ्यासक्रम सेटअप आणि साइन-इन तपासण्या](../00-course-setup/README.md#verify-your-setup). स्वतंत्र Azure OpenAI नोटबुक मॉडेलला थेट कॉल करते; तिथे यशस्वीपणे चालल्याने तुमच्या Foundry प्रोजेक्टचा प्रवेश तपासला जात नाही.

- पोर्टलमधील सराव: [Microsoft Foundry मध्ये एजंट तयार करा](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot harness सह Foundry prompt agent तयार करा आणि कॉल करा (पूर्वावलोकन)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Hosted Agent Framework एजंट तैनात करा](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI Agent Frameworks बद्दल आणखी प्रश्न आहेत?

सामील व्हा: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) इतर शिकणाऱ्यांना भेटण्यासाठी, कार्यालयीन वेळांच्या सत्रांना उपस्थित राहण्यासाठी आणि AI एजंट्सविषयीच्या तुमच्या प्रश्नांची उत्तरे मिळवण्यासाठी.

## संदर्भ

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework चा आढावा</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot घोषणात्मक आणि कस्टम इंजिन एजंटची तुलना करा</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service चा आढावा</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry मधील prompt agents</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Hosted agent तैनात करा</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework hosted-agent नमुना</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Prompt agents सोबत Microsoft Copilot harness वापरा (पूर्वावलोकन)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry मधील Microsoft Copilot harness ची घोषणा (28 ऑक्टोबर 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio मधील Microsoft Copilot harness (पूर्वावलोकन)</a>

## मागील धडा

[AI एजंट आणि एजंट वापराच्या उदाहरणांची ओळख](../01-intro-to-ai-agents/README.md)

## पुढील धडा

[Agentic Design Patterns समजून घेणे](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->