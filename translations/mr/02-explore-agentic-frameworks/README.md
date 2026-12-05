[![एआय एजंट फ्रेमवर्क्सचा शोध](../../../translated_images/mr/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(व्हिडीओ पाहण्यासाठी वरील प्रतिमा क्लिक करा)_

# एआय एजंट फ्रेमवर्क्सचा शोध

एआय एजंट फ्रेमवर्क्स हे सॉफ्टवेअर प्लॅटफॉर्म आहेत जे एआय एजंट तयार करणे, प्रक्षेपित करणे आणि व्यवस्थापित करणे सुलभ करण्यासाठी डिझाइन केलेले आहेत. हे फ्रेमवर्क्स विकसकांना पूर्वनिर्मित घटक, संक्षेप आणि साधने प्रदान करतात ज्यामुळे जटिल एआय प्रणालींचा विकास सोपा होतो.

हे फ्रेमवर्क्स विकसकांना त्यांच्या अनुप्रयोगांच्या विशेष बाबींवर लक्ष केंद्रित करण्यास मदत करतात, AI एजंट विकासातील सामान्य अडचणींसाठी प्रमाणित दृष्टिकोन प्रदान करून. ते स्केलेबिलिटी, प्रवेशयोग्यता, आणि कार्यक्षमता वाढवतात.

## परिचय

या धड्यात खालील विषयांचा समावेश असेल:

- एआय एजंट फ्रेमवर्क्स काय आहेत आणि ते विकसकांना काय साध्य करता येते?
- टीम्स कसे वापरू शकतात वेगाने प्रोटोटाइपिंग, पुनरावृत्ती, आणि एजंटच्या क्षमतांमध्ये सुधारणा करण्यासाठी?
- मायक्रोसॉफ्टने तयार केलेल्या फ्रेमवर्क्स आणि उपकरणांमधील फरक काय आहेत (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> आणि <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- माझ्या विद्यमान Azure पर्यावरणातील उपकरणे थेट कशी एकत्र करू शकतो, की स्वातंत्र्यपूर्ण सोल्यूशन्स आवश्यक आहेत?
- Microsoft Foundry Agent Service काय आहे आणि ते मला कसे मदत करते?
- कोणते Microsoft एजंट प्रकार तुमच्या गरजा पूर्ण करतात, आणि Microsoft Copilot हार्नेस (पूर्वावलोकन) रंटाइम कसा बदलतो?

## शिक्षणाचे उद्दिष्टे

या धड्याचे उद्दिष्टे तुम्हाला समजून घेण्यात मदत करणे आहे:

- एआय विकासामध्ये एआय एजंट फ्रेमवर्क्सची भूमिका.
- बुद्धिमान एजंट तयार करण्यासाठी एआय एजंट फ्रेमवर्क्सचा कसा उपयोग करावा.
- एआय एजंट फ्रेमवर्क्सद्वारे सक्षम केलेल्या मुख्य क्षमतांची ओळख.
- Microsoft Agent Framework आणि Microsoft Foundry Agent Service मधील मुख्य फरक.
- कोणत्या Microsoft एजंट प्रकार निवडायचे, जेथे ऑर्केस्ट्रेशन आणि रंटाइमचा मालक कोण आहे, तसेच Microsoft Copilot हार्नेस (पूर्वावलोकन) शी एजंट प्रकार कसा वेगळा आहे.

## एआय एजंट फ्रेमवर्क्स काय आहेत आणि ते विकसकांना काय सक्षम करतात?

पारंपरिक एआय फ्रेमवर्क्स तुमच्या अ‍ॅप्समध्ये एआय एकत्र करण्यास आणि या अ‍ॅप्स सुधारण्यासाठी खालील प्रकारांनी मदत करतात:

- **वैयक्तिकीकरण**: एआय वापरकर्त्यांच्या वर्तनाचा आणि पसंतींचा विश्लेषण करून वैयक्तिक शिफारसी, सामग्री, आणि अनुभव प्रदान करतो.
उदाहरण: नेटफ्लिक्ससारख्या स्ट्रीमिंग सेवा एआय वापरून पाहणी इतिहासावर आधारित चित्रपट आणि शो सुचवतात, ज्यामुळे वापरकर्ता सहभाग आणि समाधान वाढते.
- **स्वयंचलन आणि कार्यक्षमता**: एआय पुनरावृत्ती कामे स्वयंचलित करून, कार्यप्रवाह सुव्यवस्थित करून आणि कार्यप्रणाली कार्यक्षमतेत सुधारणा करतो.
उदाहरण: ग्राहक सेवा अ‍ॅप्समध्ये एआय-चालित चॅटबॉट वापरून सामान्य विचारांना हाताळले जाते, ज्यामुळे प्रतिसाद वेळ कमी होतो आणि मानव एजंट अधिक जटिल समस्यांसाठी मोकळे राहतात.
- **सुधारित वापरकर्ता अनुभव**: एआय आवाज ओळख, नैसर्गिक भाषा प्रक्रिया, आणि पूर्वसूचक मजकूर यांसारखे बुद्धिमान वैशिष्ट्ये प्रदान करून संपूर्ण वापरकर्ता अनुभव सुधारतो.
उदाहरण: सिरि आणि गूगल असिस्टंट सारखे आभासी सहाय्यक आवाज आदेश समजून त्यांची प्रतिक्रिया देण्यासाठी एआय वापरतात, ज्यामुळे वापरकर्त्यांना उपकरणांशी संवाद साधणे सोपे होते.

### ते सगळे छान आहे ना, मग आपल्याला एआय एजंट फ्रेमवर्क का हवा आहे?

एआय एजंट फ्रेमवर्क्स फक्त एआय फ्रेमवर्क्सपेक्षा अधिक काही असतात. त्यांचा उद्देश बुद्धिमान एजंट तयार करणे आहे जे वापरकर्त्यांशी, इतर एजंटशी आणि पर्यावरणाशी संवाद साधून विशिष्ट उद्दिष्टे साध्य करू शकतात. हे एजंट स्वायत्त व्यवहार प्रदर्शित करू शकतात, निर्णय घेऊ शकतात, आणि बदलत्या परिस्थितीशी जुळून घेऊ शकतात. चला पाहूया एआय एजंट फ्रेमवर्क्स सक्षम करतात अशा काही मुख्य क्षमतांना:

- **एजंट सहकार्य आणि समन्वय**: अनेक AI एजंट तयार करण्यास सक्षम करतात जे एकत्र काम करू शकतात, संवाद साधू शकतात, आणि जटिल कामे सोडवण्यासाठी समन्वय साधू शकतात.
- **कामांचे स्वयंचलन आणि व्यवस्थापन**: बहु-टप्प्यांचे कार्यप्रवाह स्वयंचलित करण्यासाठी, कामे वाटप करण्यासाठी, आणि एजंट्समध्ये गतिशील कामे व्यवस्थापित करण्यासाठी साधने प्रदान करतात.
- **संदर्भात्मक समज आणि जुळवून घेणे**: एजंट्सना संदर्भ समजून घेण्याची, बदलत्या वातावरणाशी जुळवून घेण्याची, आणि रिअल-टाइम माहितीवर आधारित निर्णय घेण्याची क्षमता देतात.

एकूणच, एजंट तुम्हाला अधिक करण्याची क्षमता देतात, स्वयंचलन पुढील पायरीवर नेतात, अधिक बुद्धिमान प्रणाली तयार करतात ज्या पर्यावरणापासून शिकू आणि जुळवून घेऊ शकतात.

## एजंटच्या क्षमतांमध्ये वेगाने प्रोटोटाइपिंग, पुनरावृत्ती, आणि सुधारणा कशी करावी?

हा एक जलद बदलणारा क्षेत्र आहे, पण बहुतेक एआय एजंट फ्रेमवर्क्समध्ये काही सामान्य बाबी आहेत ज्या वेगाने प्रोटोटाइपिंग आणि पुनरावृत्ती करण्यास मदत करतात - म्हणजे मॉड्यूलर घटक, सहकारी साधने, आणि रिअल-टाइम शिक्षण. चला यावर सविस्तर चर्चा करूया:

- **मॉड्यूलर घटक वापरा**: AI SDKs मध्ये पूर्वनिर्मित घटक असतात ज्यात AI आणि मेमरी कनेक्टर्स, नैसर्गिक भाषा किंवा कोड प्लगइन्सद्वारे फंक्शन कॉलिंग, प्रॉम्प्ट टेम्पलेट्स आणि बरंच काही.
- **सहकार्य साधने वापरा**: विशिष्ट भूमिका आणि कामांसाठी एजंट डिझाइन करा, जेणेकरून ते सहकार्य कार्यप्रवाह चाचणी आणि सुधारणा करू शकतील.
- **रिअल-टाइम शिकणे**: अभिप्राय लूप्स अंमलात आणा जिथे एजंट संवादांमधून शिकतात आणि आपले वर्तन गतिशीलपणे समायोजित करतात.

### मॉड्यूलर घटक वापरा

Microsoft Agent Framework सारखे SDKs पूर्वनिर्मित घटक देतात जसे की AI कनेक्टर्स, टूल डिफिनिशन्स, आणि एजंट व्यवस्थापन.

**टीम्स कसे वापरू शकतात**: टीम्स या घटकांची जलद रचना करून कार्यक्षम प्रोटोटाइप तयार करू शकतात, ज्यामुळे प्रयोग आणि पुनरावृत्तीवर जलद काम करता येते.

**व्यावहारिक उपयोग**: तुम्ही वापरकर्त्याच्या इनपुटमधून माहिती काढण्यासाठी पूर्वनिर्मित पार्सर, डेटा साठवण्यासाठी आणि पुनर्प्राप्तीसाठी मेमरी मॉड्यूल, आणि वापरकर्त्यांशी संवाद साधण्यासाठी प्रॉम्प्ट जनरेटर वापरू शकता, हे सगळं सुरुवातीपासून तयार न करता.

**उदाहरण कोड**. चला बघूया Microsoft Agent Framework वापरून `FoundryChatClient` सह वापरकर्त्याच्या इनपुटला टूल कॉलिंगसह प्रतिसाद कसा द्यायचा:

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

या उदाहरणातून तुम्हाला दिसेल की वापरकर्त्याच्या इनपुटमधून उड्डाण बुकिंग विनंतीसाठी मूळ, गंतव्य, आणि तारीख यांसारखी महत्त्वाची माहिती काढण्यासाठी पूर्वनिर्मित पार्सर कसा वापरायचा. हा मॉड्यूलर दृष्टिकोन तुम्हाला उच्च-स्तरीय लॉजिकवर लक्ष देण्यास मदत करतो.

### सहकार्य साधने वापरा

Microsoft Agent Framework सारखे फ्रेमवर्क्स अनेक एजंट एकत्र काम करू शकतील असे बनवतात.

**टीम्स कसे वापरू शकतात**: टीम्स विशिष्ट भूमिका आणि कामांसह एजंट डिझाइन करू शकतात, ज्यामुळे ते सहकार्य कार्यप्रवाह चाचणी आणि सुधारणा करू शकतात व संपूर्ण प्रणाली कार्यक्षमता वाढवू शकतात.

**व्यावहारिक उपयोग**: तुम्ही विविध कार्ये करणाऱ्या एजंट्सची टीम तयार करू शकता, जसे की डेटा पुनर्प्राप्ती, विश्लेषण किंवा निर्णय घेणे. हे एजंट्स संवाद साधू शकतात आणि माहिती सामायिक करू शकतात, जसे वापरकर्त्याच्या प्रश्नाचे उत्तर देणे किंवा कार्य पूर्ण करणे.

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

मागील कोडमध्ये तुम्हाला दिसेल की तुम्ही कसे अनेक एजंट्सना सामील करून डेटा विश्लेषणासाठी एक काम तयार करू शकता. प्रत्येक एजंट विशिष्ट कार्य करतो, आणि काम एजंट्सच्या समन्वयामध्ये पार पडते ज्यामुळे अपेक्षित निकाल साध्य होतो. अशा प्रकारे विशिष्ट भूमिका असलेले समर्पित एजंट तयार करून तुम्ही कामाची कार्यक्षमता आणि कार्यप्रदर्शन सुधारू शकता.

### रिअल-टाइम शिकणे

प्रगत फ्रेमवर्क्स रिअल-टाइम संदर्भ समज आणि जुळवून घेण्याच्या क्षमतांसह येतात.

**टीम्स कसे वापरू शकतात**: टीम्स अभिप्राय लूप्स तयार करू शकतात जिथे एजंट संवादातून शिकतात आणि आपले वर्तन गतिशीलपणे समायोजित करतात, ज्यामुळे नियमित सुधारणा आणि क्षमता तपशीलवार होतात.

**व्यावहारिक उपयोग**: एजंट वापरकर्ता अभिप्राय, पर्यावरणीय डेटा, आणि कामांचे परिणाम विश्लेषित करून त्यांच्या ज्ञानाधारात बदल करतात, निर्णय घेण्याच्या अल्गोरिदममध्ये सुधारणा करतात, आणि वेळेनुसार कार्यक्षमता वाढवतात. या पुनरावृत्ती शिक्षण प्रक्रियेमुळे एजंट बदलत्या परिस्थिती व वापरकर्त्यांच्या प्राधान्यांशी जुळू शकतात, परिणामी संपूर्ण प्रणालीची कार्यक्षमतेत वाढ होते.

## Microsoft Agent Framework आणि Microsoft Foundry Agent Service मधील फरक काय आहेत?

या दृष्टिकोनांची तुलना करण्याचे अनेक मार्ग आहेत, पण त्यांच्या डिझाइन, क्षमता, आणि लक्ष्य वापर प्रकरणांच्या दृष्टीने काही मुख्य फरक पाहूया:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework एक साधी SDK प्रदान करतो जी `FoundryChatClient` वापरून AI एजंट तयार करण्यासाठी आहे. हा विकसकांना एजंट तयार करण्यास मदत करतो जे Azure OpenAI मॉडेल्सचा लाभ घेतात, टूल कॉलिंग, संवाद व्यवस्थापन, आणि Azure ओळख/सुरक्षा यांसह.

**वापर प्रकरणे**: उत्पादनासाठी तयार AI एजंट तयार करणे ज्यामध्ये टूल वापर, बहु-टप्प्यांचे कार्यप्रवाह, आणि एंटरप्राइझ एकत्रीकरण हे समाविष्ट आहे.

Microsoft Agent Framework ची काही महत्वाची मूलभूत संकल्पना:

- **एजंट्स**. एक एजंट `FoundryChatClient` द्वारे तयार केला जातो आणि नाव, सूचना, आणि उपकरणांसह संरचित केला जातो. एजंट खालील गोष्टी करू शकतो:
  - **वापरकर्ता संदेश प्रक्रिया** करणे आणि Azure OpenAI मॉडेल्स वापरून प्रतिसाद तयार करणे.
  - **संवादाच्या संदर्भानुसार टूल्सना स्वयंचलित कॉल करणे.**
  - **अनेक संवादांमध्ये चर्चा स्थिती टिकवून ठेवणे.**

  येथे एक एजंट तयार करण्याचा कोड स्निपेट आहे:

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

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **उपकरणे**. फ्रेमवर्क Python फंक्शन्स म्हणून टूल्सचे परिभाषित करणे समर्थन करतो जे एजंट आपोआप कॉल करू शकतो. एजंट तयार करताना उपकरणे नोंदणीकृत केली जातात:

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

- **मल्टी-एजंट समन्वय**. तुम्ही वेगवेगळ्या विशेषतांसह अनेक एजंट तयार करू शकता आणि त्यांचे कार्य समन्वयित करू शकता:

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

- **Azure ओळख एकत्रीकरण**. फ्रेमवर्क सुरक्षित, कीलेस प्रमाणीकरणासाठी `AzureCliCredential` (किंवा `DefaultAzureCredential`) वापरतो, ज्यामुळे API की व्यवस्थापनाची गरज नसते.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (पूर्वी Azure AI Agent Service) हा एजंट तयार करणे, प्रक्षेपित करणे, आणि स्केल करण्यासाठी व्यवस्थापित प्लॅटफॉर्म आहे. तो प्रॉम्प्ट एजंट्स, व्हॉइस-आधारित प्रॉम्प्ट एजंट्स आणि होस्टेड एजंट्स यांना समर्थन देतो, आणि Microsoft Foundry कडून मॉडेल्स व टूल्स साठी पुरवठा करतो.

Foundry ओळख, स्केलिंग, आणि निरीक्षण प्रदान करतो. तुमच्या एजंट प्रकारावर अवलंबून Foundry ऑर्केस्ट्रेशन व्यवस्थापित करते किंवा तुमचा स्वतःचा एजंट कोड चालवते.

हा कोर्स Microsoft Agent Framework सह Foundry Agent Service V2 वापरतो. Foundry-व्यवस्थापित होस्टिंग हवा असल्यास तुमचा फ्रेमवर्क कोड होस्टेड एजंट म्हणून तैनात करा.

पूर्वावलोकन स्थिती क्षमतेवर अवलंबून असते. Microsoft Copilot हार्नेस (पूर्वावलोकन) ही एक ऐच्छिक रंटाइम आहे, पूर्ण सेवाची स्थिती नाही.

SDK स्निपेट्स आणि थ्रेड/रन संकल्पना खाली जुन्या Agent Service API चे उदाहरण देतात, कोर्सच्या V2 Responses API स्टॅक नाही. कृपया त्या मॉडेलसाठी लिंक केलेले [सध्याचे प्रॉम्प्ट-एजंट दस्तऐवज](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) वापरा. जुना उदाहरण वापरकर्त्याने परिभाषित केलेल्या टूलसह एजंट तयार करतो:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### मूलभूत संकल्पना

Microsoft Foundry Agent Service मध्ये खालील मूलभूत संकल्पना आहेत:

- **एजंट**. Microsoft Foundry Agent Service Microsoft Foundry शी एकत्रित आहे. Microsoft Foundry मध्ये, AI एजंट "स्मार्ट" मायक्रोसर्व्हिस म्हणून काम करतो जो प्रश्नांची उत्तरे देऊ शकतो (RAG), क्रिया करू शकतो, किंवा workflows पूर्णपणे स्वयंचलित करू शकतो. तो जनरेटिव्ह AI मॉडेल्सची ताकद आणि वास्तविक डेटा स्रोतांशी संवाद करण्याची क्षमता असलेल्या टूल्सचा वापर करून हे साध्य करतो. एक एजंट उदाहरण येथे आहे:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    या उदाहरणात, एजंट तयार केला आहे ज्याचा मॉडेल `gpt-5-mini`, नाव `my-agent`, आणि सूचना `You are helpful agent` आहेत. एजंट कोड व्याख्या कार्ये करण्यासाठी टूल्स आणि संसाधने ठेवले आहे.

- **थ्रेड आणि संदेश**. थ्रेड हा आणखी एक महत्त्वाचा संकल्पना आहे. तो एजंट आणि वापरकर्त्याच्या संवाद किंवा परस्परसंवादाचे प्रतिनिधित्व करतो. थ्रेड्स वापरून संवादाचा प्रगती ट्रॅक करता येतो, संदर्भ माहिती साठवता येते, आणि संवादाची स्थिती व्यवस्थापित करता येते. थ्रेडचे उदाहरण येथे आहे:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    मागील कोडमध्ये, थ्रेड तयार केला जातो. त्यानंतर, थ्रेडला संदेश पाठविला जातो. `create_and_process_run` कॉल करून, एजंटला थ्रेडवर काम करण्यास सांगितले जाते. शेवटी, संदेश प्राप्त केले जातात आणि लॉगमध्ये एजंटची प्रतिक्रिया पाहिली जाते. संदेश संवादाच्या प्रगतीचे निर्देशक असतात, जे वापरकर्ता आणि एजंट यांच्यातील संवाद प्रगती दर्शवितात. हे देखील समजणे आवश्यक आहे की संदेश वेगवेगळ्या प्रकारांचे असू शकतात जसे की मजकूर, प्रतिमा, किंवा फाइल, म्हणजे एजंटच्या कार्याचा परिणाम प्रतिमा किंवा मजकूर स्वरूपात असू शकतो. एक विकसक म्हणून, तुम्ही नंतर या माहितीचा वापर प्रतिसाद अधिक प्रक्रियेसाठी किंवा वापरकर्त्यास सादर करण्यासाठी करू शकता.

- **Microsoft Agent Framework सह समाकलित**. Microsoft Foundry Agent Service Microsoft Agent Framework सह सहजपणे काम करतो, म्हणजे तुम्ही `FoundryChatClient` वापरून एजंट तयार करू शकता आणि Agent Service द्वारे उत्पादनासाठी तैनात करू शकता.

**वापर प्रकरणे**: Microsoft Foundry Agent Service सुरक्षित, स्केलेबल, आणि लवचीक AI एजंट डिप्लॉयमेंट आवश्यक असलेल्या एंटरप्राइझ अनुप्रयोगांसाठी डिझाइन केले आहे.

## या दृष्टिकोनांमधील फरक काय आहे?
 
थोडेसे ओव्हरलॅप वाटते, पण त्यांच्या डिझाइन, क्षमता, आणि लक्ष्य वापर प्रकरणांच्या दृष्टीने काही मुख्य फरक आहेत:
 
- **Microsoft Agent Framework (MAF)**: AI एजंट तयार करण्यासाठी उत्पादनासाठी तयार SDK आहे. टूल कॉलिंग, संवाद व्यवस्थापन, आणि Azure ओळख समाकलनासाठी सुलभ API प्रदान करतो.
- **Microsoft Foundry Agent Service**: Microsoft Foundry मध्ये एजंटसाठी एक प्लॅटफॉर्म आणि डिप्लॉयमेंट सेवा. Azure OpenAI, Azure AI Search, Bing Search आणि कोड एक्सिक्यूशन सारख्या सेवा यांशी इनबिल्ट कनेक्टिव्हिटी देते.
 
अजूनही कोणते निवडायचे हे नक्की नाही का?

### वापर प्रकरणे
 
काही सामान्य वापर प्रकरणांद्वारे तुम्हाला मदत होईल का बघूया:
 
> प्रश्न: मी उत्पादनासाठी AI एजंट अनुप्रयोग तयार करत आहे आणि लवकर सुरुवात करू इच्छितो
>

>उत्तर: Microsoft Agent Framework हा एक उत्तम पर्याय आहे. तो अंगभूत साधने आणि सूचनांसह एजंट्स तयार करण्यासाठी `FoundryChatClient` मध्ये सोपा, पायथॉनसारखा API प्रदान करतो.

>प्रश्न: मला Azure एकत्रिकरणांसह एंटरप्राइझ-ग्रेड डिप्लॉयमेंट आवश्यक आहे, जसे Search आणि कोड कार्यान्वयन
>
>उत्तर: Microsoft Foundry Agent Service सर्वोत्तम आहे. हे एक प्लॅटफॉर्म सेवा आहे, जी अनेक मॉडेल्स, Azure AI Search, Bing Search, आणि Azure Functions यांसाठी अंगभूत क्षमता देते. Foundry पोर्टलमध्ये एजंट तयार करणे आणि मोठ्या प्रमाणावर तैनात करणे सोपे करते.
 
> प्रश्न: मला अजूनही संभ्रम आहे, मला फक्त एक पर्याय द्या
>
>उत्तर: Microsoft Agent Framework वापरून तुमचे एजंट तयार करा, आणि नंतर उत्पादनात डिप्लॉय व स्केल करायचे असतील तर Microsoft Foundry Agent Service वापरा. या दृष्टीकोनाने तुम्हाला एजंट लॉजिकवर जलद पुनरावृत्ती करण्यास अनुमती मिळते, आणि एंटरप्राइझ डिप्लॉयमेंटसाठी स्पष्ट मार्गदेखील मिळतो.
 
महत्वाच्या फरकांचा सारांश एका तक्त्यामध्ये पाहूया:

| फ्रेमवर्क | लक्ष केंद्रित करणे | मूलभूत संकल्पना | वापर प्रकरणे |
| --- | --- | --- | --- | 
| Microsoft Agent Framework | टूल कॉलिंगसह सुलभ एजंट SDK | एजंट्स, टूल्स, Azure ओळख | AI एजंट तयार करणे, टूलचा वापर, बहु-स्तरीय कामप्रवाह |
| Microsoft Foundry Agent Service | लवचिक मॉडेल, एंटरप्राइझ सुरक्षा, कोड जनरेशन, टूल कॉलिंग | मॉड्युलॅरिटी, सहकार्य, प्रक्रिया संघटना | सुरक्षित, प्रमाणित, आणि लवचिक AI एजंट तैनात करणे |

## Microsoft एजंट प्रकार एक नजरात

Microsoft एजंट्सना प्लॅटफॉर्मनुसार वर्गीकृत करते, त्यामुळे एकच शब्द वेगवेगळ्या पर्यायांसाठी वापरला जाऊ शकतो. या प्रश्नाने सुरूवात करा: **संघटना आणि रनटाइम कोण हाताळतो — Microsoft की तुम्ही?** संघटना म्हणजे पुढे काय करायचं ते ठरवणं: मॉडेल कॉल करणं, टूल वापरणं, किंवा काम सुपूर्द करणं. रनटाइम म्हणजे असा वातावरण ज्यामध्ये ती पावले स्थान पावतात.

तो प्रश्न लेसन 01 मधील वर्तणूक-आधारित एजंट प्रकारांपासून वेगळा ठेवा. एक लक्ष्य-आधारित प्रवास सहाय्यक अनेक भिन्न Microsoft प्लॅटफॉर्म वापरू शकतो. येथे, तुम्ही ते कसे तयार आणि चालवायचे ते निवडत आहात, त्याचा लक्ष्य बदलत नाही. प्रथम एजंटच्या अंमलबजावणीचा किती भाग तुम्हाला हवे ते ठरवा, मग प्लॅटफॉर्म पर्यायांची तुलना करा.

### Microsoft 365 Copilot

जर तुमचे वापरकर्ते Microsoft 365 Copilot मध्ये काम करत असतील, तर Copilotचा स्वतःचा इंजिन वाढवण्यास किंवा तुमच्याच इंजिनसह एजंट कनेक्ट करण्यास निवडा. दोन्ही दृष्टिकोन एजंट लोक काम करत असलेल्या ठिकाणी ठेऊ शकतात; महत्त्वाचा फरक म्हणजे ज्याचा मॉडेल्स आणि संघटना नियंत्रण आहे तो कोण आहे.

| प्रकार | काय आहे | कोण चालवतो | यासह तयार करा |
| --- | --- | --- | --- |
| विधानात्मक एजंट | Copilotच्या संघटक आणि मॉडेल्समध्ये तुमच्या सूचना, ज्ञान आणि क्रिया जोडतो. Microsoft 365 सुरक्षा, अनुरूपता आणि जबाबदार AI आवश्यकता वारसाहक्काने मिळतात. | Microsoft Microsoft 365 मध्ये इंजिन चालवतो. अतिरिक्त एजंट होस्टिंग नाही. | Agent Builder किंवा Copilot Studio; समर्थित प्रो-कोड सीनारीओसाठी सध्याचे शिफारस Work IQ Dev Tools आहे. |
| कस्टम इंजिन एजंट | जटिल, स्वायत्त किंवा एजंट-टू-एजंट सीनारीओसाठी मॉडेल्स, संघटना, ज्ञान आणि कौशल्ये निवडण्याची अनुमती देते. | तुमच्या निवडलेल्या इंजिनने Copilotच्या अंगभूत संघटनेच्या बाहेर चालवले जाते. कस्टम सोल्यूशन्सना Microsoft 365 बाहेर होस्टिंग आवश्यक आहे; Copilot Studio व्यवस्थापित पर्याय पुरवते. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

फक्त Apps पाहून एजंट निवडू नका जिथे एजंट दिसतो. Teams किंवा Outlook अनुभव म्हणजे विधानात्मक एजंट नाही असे नाही. जर तुम्हाला त्या अनुभवामागे स्वतःच्या मॉडेल्स आणि संघटनेची गरज असेल, तर कस्टम इंजिन एजंटचा विचार करा. कस्टम इंजिनसोबत, तुम्ही तुमच्या सोल्यूशनची सुरक्षा, अनुरूपता आणि जबाबदार AI गरजा पूर्ण करणे ही जबाबदारी देखील सांभाळता.

### Microsoft Foundry Agent Service

Azure मध्ये, Foundry Agent Service कॉन्फिगरेशन आणि कोड यांच्यामध्ये समान निवड देते. जेव्हा तुम्हाला काय हवे ते सूचना, मॉडेल, आणि टूल्सद्वारे वर्णन केले जातो तेव्हा prompt एजंट निवडा. तुमच्या ऍप्लिकेशनला फ्रेमवर्क आणि संघटना उपलब्ध करावी लागे तेव्हा होस्टेड एजंट निवडा.

| प्रकार | काय आहे | कोण चालवतो | तेव्हा निवडा |
| --- | --- | --- | --- |
| Prompt एजंट | मॉडेल, सूचना आणि टूल्सचे आवृत्तीसह कॉन्फिगरेशन, Responses API द्वारे तोंडाळलेले. | Foundry संघटना आणि रनटाइम चालवतो. | तुम्हाला जलद मार्ग हवा आहे ज्यात संघटना कोड तैनात करणे आवश्यक नाही. |
| व्हॉइस-आधारित prompt एजंट | Voice Live द्वारे जोडलेला रिअल-टाइम व्हॉइस एजंट. | Foundry व्हॉइस संघटना सांभाळतो. | तुम्हाला होस्टिंगशिवाय संभाषणासाठी व्हॉइस इंटरॅक्शन हवे आहे. |
| होस्टेड एजंट | तुमचा कोड आणि फ्रेमवर्क, जसे की Microsoft Agent Framework किंवा LangGraph, कंटेनरमध्ये चालत आहे. | एजंट लॉजिकची जबाबदारी तुम्ही घेता; Foundry एंडपॉइंट, ओळख, स्केलिंग, आणि निरीक्षण पुरवतो. | तुम्हाला तुमचा फ्रेमवर्क, अवस्था, मिडलवेअर, किंवा बहु-एजंट संघटना हवी आहे. हा कोर्सच्या Agent Framework कोडसाठी तैनातीचा मार्ग आहे. |

Foundry कॉल करण्यासाठी जतन केलेले एजंट आवश्यक नाही. Responses API थेट कॉल करा जर तुमच्या ऍप्लिकेशनकडून मॉडेल, सूचना, आणि टूल्स प्रत्येक विनंतीवर पुरवले जात असतील. हा पर्याय जतन केलेल्या prompt एजंटपासून वेगळा ठेवा: एजंट व्याख्या तुमच्या ऍप्लिकेशनमध्ये आहे, कोणत्याही आवृत्तीसह Foundry एजंट संसाधनात नाही.

> [!NOTE]
> Foundry विधानात्मक वर्कफ्लोज (पूर्वावलोकन) 1 डिसेंबर 2026 रोजी बंद करण्यात आले. याऐवजी Microsoft Agent Frameworkसह कोड-आधारित संघटनेचा वापर करा. हा बंद होणे होस्टेड एजंटमधील कोड-आधारित संघटनेवर परिणाम करत नाही. [वर्कफ्लो स्थलांतर मार्गदर्शन](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code) पाहा.

### Microsoft Copilot harness — नवीन एजंट प्रकार नाही तर एक रनटाइम

harness म्हणजे मॉडेलभोवती इंजिन जे एजंट लूप चालवते. **Microsoft Copilot harness (पूर्वावलोकन)** runtime मध्ये पुढील पाऊल ठरवते, टूल्स कॉल करते, कौशल्य लागू करते, सॅंडबॉक्समध्ये फाइल्ससह काम करते, आणि सू-बॅजंट्सना कामे सुपूर्द करते. Microsoft तो लूप आणि सॅंडबॉक्स चालवते; तुम्ही ज्ञान, कौशल्य, आणि टूल पुरवता.

**Foundry मध्ये (सार्वजनिक पूर्वावलोकन)**, 28 ऑक्टोबर 2026 रोजी जाहीर, harness prompt एजंटसाठी ऐच्छिक रनटाइम आहे. तुमचा रिसोर्स prompt एजंटच राहतो, आणि तुम्ही अजूनही Responses API द्वारे तोंडाळता. हा रनटाइम निवडल्याने तुमचा एजंट होस्टेड एजंटमध्ये परिवर्तन होत नाही.

यामध्ये इनबिल्ट फाइल-सिस्टीम, शेल, वेब-फेच, आणि सू-बॅजंट टूल्स आहेत, परमिटेड MCP टूल्स आणि पुन्हा वापरयोग्य कौशल्यांसोबत जे `SKILL.md` या फोल्डर्समध्ये पॅकेज केले गेले आहेत. प्रत्येक संभाषणाला स्वतंत्र सॅंडबॉक्स वर्कस्पेस मिळते. या संकल्पनेला [लेसन 12 मधील कंटेक्स्ट इंजिनिअरिंग](../12-context-engineering/README.md) शी जोडा: कौशल्ये एजंटला पुन्हा वापरता येणाऱ्या प्रक्रियांशी आणि त्याच्या कामासाठी आवश्यक संदर्भाशी जोडतात.

**Copilot Studio मध्ये (पूर्वावलोकन)**, harness हा पर्यायी स्टँडर्ड harness आहे. एजंटचे वर्णन नॅचरल लँग्वेजमध्ये करा, स्पष्ट संभाषण विषय तयार करण्याऐवजी. कौशल्ये prompt टूल्सचे स्थान घेतात, हुक्स विषयांचे स्थान घेतात, आणि कोड इंटरप्रिटर अंतर्भूत आहे. मेमरी (पूर्वावलोकन) मागील संवादांचा संदर्भ जोडते; मूलभूत मेमरी संकल्पनांसाठी [लेसन 13](../13-agent-memory/README.md) पाहा. हे एजंट तयार करणे, चाचणी करणे, मूल्यांकन करणे, आणि वापरणे Copilot क्रेडिट्स वापरून उपयोगावर आधारित बिलिंग करू शकते.

निवडण्यापूर्वी पूर्वावलोकन मर्यादा तपासा. Foundry मध्ये, एजंट तयार करताना harness निवडा; अस्तित्वात असलेला एजंट बदलता येत नाही, आणि bring-your-own-model समर्थित नाही. Copilot Studio मध्येही तयार करताना निवडा, पण सध्याच्या दस्तऐवजात स्टँडर्ड harness एजंटमधून harness-पॉवर्ड एजंट तयार करण्यास समर्थन आहे; परत बदल करण्याला समर्थन नाही. दोन प्लॅटफॉर्म समान स्थलांतर पर्याय देतात असे समजू नका. Microsoft Foundry harness पूर्वावलोकन उत्पादन लोडसाठी शिफारस करत नाही.

### मी कोणता निवडावा?

> Q: माझा एजंट Teams किंवा Outlook मध्ये आहे, आणि मला Microsoft सर्व काही चालवावे असे वाटते.
>
> A: Microsoft 365 Copilot च्या इंजिन वापरून विधानात्मक एजंट निवडा.

> Q: मला Azure मध्ये सर्वात जलद आणि नियंत्रित एजंट हवा आहे.
>
> A: Foundry prompt एजंटसह प्रारंभ करा.

> Q: माझ्या prompt एजंटला बहु-स्तरीय फाइल, टूल, आणि कौशल्य कार्यक्षमता हवी आहे, आणि पूर्वावलोकन ठीक आहे.
>
> A: Microsoft Copilot harness (पूर्वावलोकन) असलेल्या prompt एजंटचा विचार करा.

> Q: मला स्वतःचा फ्रेमवर्क, अवस्था, मिडलवेअर, किंवा बहु-एजंट संघटना पाहिजे.
>
> A: Foundry होस्टेड एजंट निवडा.

> Q: मला स्वतःचे मॉडेल्स आणि संघटना हवे आहेत, पण वापरकर्ते एजंट Microsoft 365 Copilot मध्ये भेटतात.
>
> A: कस्टम इंजिन एजंट निवडा.

नियम: **Microsoft ला बुद्धी चालवायची आहे? विधानात्मक किंवा prompt एजंट. तुम्हाला बुद्धी स्वतःकडे हवी आहे? कस्टम इंजिन किंवा होस्टेड एजंट.** येथे "बुद्धी" म्हणजे संघटना, फक्त मॉडेल निवड नाही.

### ज्ञान तपासणी

**१. Microsoft Copilot harness नवीन एजंट प्रकार आहे का?**

<details>
<summary>उत्तर</summary>

नाही. तो रनटाइम पर्याय आहे; Foundry prompt एजंट prompt एजंटच राहतो.
</details>

**२. Foundry मधील कोणता एजंट प्रकार Microsoft Agent Framework कोड तैनात करतो?**

<details>
<summary>उत्तर</summary>

होस्टेड एजंट.
</details>

**३. कोणता Microsoft 365 एजंट प्रकार Copilot च्या स्वतःच्या संघटकाशी वापरतो?**

<details>
<summary>उत्तर</summary>

विधानात्मक एजंट.
</details>

## मी माझे विद्यमान Azure पर्यावरण टूल थेट एकत्र करू शकतो का, किंवा स्वतंत्र सोल्यूशन्स आवश्यक आहेत?

उत्तर होय आहे, तुम्ही Microsoft Foundry Agent Service सह खासकरून तुमचे विद्यमान Azure पर्यावरण टूल थेट एकत्र करू शकता कारण ते इतर Azure सेवांशी सुलभपणे काम करण्यासाठी तयार केले गेले आहे. उदाहरणार्थ, तुम्ही Bing, Azure AI Search, आणि Azure Functions एकत्र करू शकता. Microsoft Foundry सहही खोल समाकलन आहे.

Microsoft Agent Framework देखील Azure सेवा `FoundryChatClient` आणि Azure ओळखीमार्फत एकत्र करते, ज्यामुळे तुम्ही तुमच्या एजंट टूल्समधून थेट Azure सेवा कॉल करू शकता.

## नमुना कोड्स

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI एजंट फ्रेमवर्कबद्दल अधिक प्रश्न आहेत का?

अन्य शिकणाऱ्यांशी भेटण्यासाठी, ऑफिस तासात सहभागी होण्यासाठी आणि तुमचे AI एजंट प्रश्न विचारण्यासाठी [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) मध्ये सहभागी व्हा.

## संदर्भ

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework आढावा</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot विधानात्मक व कस्टम इंजिन एजंट्सची तुलना</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service आढावा</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry मधील prompt एजंट</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">प्रॉम्प्ट एजंटसह Microsoft Copilot harness वापरा (पूर्वावलोकन)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry मध्ये Microsoft Copilot harness घोषणा (28 ऑक्टोबर 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio मधील Microsoft Copilot harness (पूर्वावलोकन)</a>

## मागील धडा

[AI एजंट्स आणि एजंट वापर प्रकरणे परिचय](../01-intro-to-ai-agents/README.md)

## पुढील धडा

[एजंटिक डिझाईन पॅटर्न समजून घेणे](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->