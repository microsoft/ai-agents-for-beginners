[![AI एजेंट फ़्रेमवर्क का अन्वेषण](../../../translated_images/hi/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(इस पाठ का वीडियो देखने के लिए ऊपर दी गई छवि पर क्लिक करें)_

# AI एजेंट फ़्रेमवर्क का अन्वेषण

AI एजेंट फ़्रेमवर्क ऐसे सॉफ़्टवेयर प्लेटफ़ॉर्म हैं जिन्हें AI एजेंट बनाने, तैनात करने और प्रबंधित करने की प्रक्रिया आसान बनाने के लिए डिज़ाइन किया गया है। ये फ़्रेमवर्क डेवलपरों को पहले से बने घटक, एब्स्ट्रैक्शन और टूल प्रदान करते हैं, जो जटिल AI सिस्टम के विकास को सरल बनाते हैं।

ये फ़्रेमवर्क AI एजेंट के विकास की आम चुनौतियों के लिए मानकीकृत तरीके प्रदान करके डेवलपरों को अपने एप्लिकेशन के विशिष्ट पहलुओं पर ध्यान केंद्रित करने में मदद करते हैं। ये AI सिस्टम बनाने में स्केलेबिलिटी, पहुँच और दक्षता बढ़ाते हैं।

## परिचय 

इस पाठ में ये विषय शामिल होंगे:

- AI एजेंट फ़्रेमवर्क क्या हैं और ये डेवलपरों को क्या करने में सक्षम बनाते हैं?
- टीमें एजेंट की क्षमताओं का तेज़ी से प्रोटोटाइप बनाने, उनमें सुधार करने और उन्हें बेहतर बनाने के लिए इनका उपयोग कैसे कर सकती हैं?
- Microsoft द्वारा बनाए गए फ़्रेमवर्क और टूल में क्या अंतर हैं (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> और <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- क्या मैं अपने मौजूदा Azure इकोसिस्टम टूल सीधे इंटीग्रेट कर सकता हूँ, या मुझे अलग समाधान चाहिए?
- Microsoft Foundry Agent Service क्या है और यह मेरी कैसे मदद कर रहा है?
- Microsoft एजेंट के कौन-से प्रकार आपकी ज़रूरतों के अनुकूल हैं, और Microsoft Copilot harness (पूर्वावलोकन) रनटाइम को कैसे बदलता है?

## सीखने के लक्ष्य

इस पाठ का उद्देश्य आपको ये बातें समझने में मदद करना है:

- AI विकास में AI एजेंट फ़्रेमवर्क की भूमिका।
- बुद्धिमान एजेंट बनाने के लिए AI एजेंट फ़्रेमवर्क का लाभ कैसे उठाएँ।
- AI एजेंट फ़्रेमवर्क द्वारा सक्षम की जाने वाली प्रमुख क्षमताएँ।
- Microsoft Agent Framework और Microsoft Foundry Agent Service के बीच अंतर।
- ऑर्केस्ट्रेशन और रनटाइम का स्वामित्व किसके पास है, इसके आधार पर Microsoft एजेंट के प्रकार कैसे चुनें, और एजेंट के प्रकार तथा Microsoft Copilot harness में अंतर कैसे पहचानें (पूर्वावलोकन).

## AI एजेंट फ़्रेमवर्क क्या हैं और ये डेवलपरों को क्या करने में सक्षम बनाते हैं?

पारंपरिक AI फ़्रेमवर्क आपको अपने ऐप्स में AI इंटीग्रेट करने और उन्हें इन तरीकों से बेहतर बनाने में मदद कर सकते हैं:

- **वैयक्तिकरण**: AI उपयोगकर्ता के व्यवहार और पसंद का विश्लेषण करके वैयक्तिकृत सुझाव, सामग्री और अनुभव प्रदान कर सकता है।
उदाहरण: Netflix जैसी स्ट्रीमिंग सेवाएँ देखने के इतिहास के आधार पर फ़िल्मों और शो का सुझाव देने के लिए AI का उपयोग करती हैं, जिससे उपयोगकर्ताओं की सहभागिता और संतुष्टि बढ़ती है।
- **स्वचालन और दक्षता**: AI दोहराए जाने वाले कार्यों को स्वचालित कर सकता है, वर्कफ़्लो को सुव्यवस्थित कर सकता है और परिचालन दक्षता में सुधार कर सकता है।
उदाहरण: ग्राहक सेवा ऐप्स आम पूछताछ सँभालने के लिए AI-संचालित चैटबॉट का उपयोग करते हैं। इससे जवाब देने का समय घटता है और मानव एजेंट अधिक जटिल समस्याओं पर ध्यान दे पाते हैं।
- **बेहतर उपयोगकर्ता अनुभव**: AI वॉइस रिकग्निशन, प्राकृतिक भाषा प्रसंस्करण और प्रेडिक्टिव टेक्स्ट जैसी बुद्धिमान सुविधाएँ प्रदान करके उपयोगकर्ता के समग्र अनुभव को बेहतर बना सकता है।
उदाहरण: Siri और Google Assistant जैसे वर्चुअल असिस्टेंट वॉइस कमांड को समझने और उनका जवाब देने के लिए AI का उपयोग करते हैं, जिससे उपयोगकर्ता अपने डिवाइस से आसानी से इंटरैक्ट कर पाते हैं।

### यह सब अच्छा लगता है, है न? तो फिर हमें AI एजेंट फ़्रेमवर्क की ज़रूरत क्यों है?

AI एजेंट फ़्रेमवर्क, AI फ़्रेमवर्क से बढ़कर हैं। इन्हें ऐसे बुद्धिमान एजेंट बनाने के लिए डिज़ाइन किया गया है जो विशिष्ट लक्ष्य हासिल करने के लिए उपयोगकर्ताओं, अन्य एजेंटों और परिवेश के साथ इंटरैक्ट कर सकें। ये एजेंट स्वायत्त रूप से व्यवहार कर सकते हैं, निर्णय ले सकते हैं और बदलती परिस्थितियों के अनुसार ढल सकते हैं। आइए AI एजेंट फ़्रेमवर्क द्वारा सक्षम कुछ प्रमुख क्षमताओं पर नज़र डालें:

- **एजेंटों के बीच सहयोग और समन्वय**: ऐसे कई AI एजेंट बनाने में सक्षम बनाता है जो जटिल कार्यों को हल करने के लिए साथ काम कर सकते हैं, संवाद कर सकते हैं और समन्वय कर सकते हैं।
- **कार्य स्वचालन और प्रबंधन**: एजेंटों के बीच कई चरणों वाले वर्कफ़्लो को स्वचालित करने, कार्य सौंपने और गतिशील रूप से कार्य प्रबंधित करने के तरीके प्रदान करता है।
- **संदर्भ की समझ और अनुकूलन**: एजेंटों को संदर्भ समझने, बदलते परिवेश के अनुसार ढलने और रीयल-टाइम जानकारी के आधार पर निर्णय लेने की क्षमता देता है।

संक्षेप में, एजेंट आपको और अधिक करने, स्वचालन को अगले स्तर तक ले जाने और ऐसे अधिक बुद्धिमान सिस्टम बनाने में मदद करते हैं जो अपने परिवेश से सीखकर उसके अनुसार ढल सकें।

## एजेंट की क्षमताओं का तेज़ी से प्रोटोटाइप कैसे बनाएँ, उनमें सुधार कैसे करें और उन्हें बेहतर कैसे बनाएँ?

यह क्षेत्र तेज़ी से बदल रहा है, लेकिन अधिकांश AI एजेंट फ़्रेमवर्क में कुछ बातें समान हैं जो आपको तेज़ी से प्रोटोटाइप बनाने और उसमें सुधार करने में मदद कर सकती हैं—जैसे मॉड्यूलर घटक, सहयोगी टूल और रीयल-टाइम लर्निंग। आइए इनके बारे में जानें:

- **मॉड्यूलर घटकों का उपयोग करें**: AI SDK पहले से बने घटक प्रदान करते हैं, जैसे AI और मेमोरी कनेक्टर, प्राकृतिक भाषा या कोड प्लगइन का उपयोग करके फ़ंक्शन कॉलिंग, प्रॉम्प्ट टेम्पलेट और अन्य सुविधाएँ।
- **सहयोगी टूल का लाभ उठाएँ**: विशिष्ट भूमिकाओं और कार्यों वाले एजेंट डिज़ाइन करें, ताकि वे सहयोगी वर्कफ़्लो का परीक्षण और उसमें सुधार कर सकें।
- **रीयल-टाइम में सीखें**: ऐसे फ़ीडबैक लूप लागू करें जिनमें एजेंट इंटरैक्शन से सीखें और अपने व्यवहार को गतिशील रूप से समायोजित करें।

### मॉड्यूलर घटकों का उपयोग करें

Microsoft Agent Framework जैसे SDK पहले से बने घटक प्रदान करते हैं, जैसे AI कनेक्टर, टूल की परिभाषाएँ और एजेंट प्रबंधन।

**टीमें इनका उपयोग कैसे कर सकती हैं**: टीमें शुरुआत से सब कुछ बनाए बिना, इन घटकों को जल्दी से जोड़कर एक काम करने वाला प्रोटोटाइप बना सकती हैं। इससे तेज़ी से प्रयोग और सुधार करना संभव होता है।

**व्यवहार में यह कैसे काम करता है**: आप उपयोगकर्ता के इनपुट से जानकारी निकालने के लिए पहले से बना पार्सर, डेटा संग्रहीत करने और वापस पाने के लिए मेमोरी मॉड्यूल, और उपयोगकर्ताओं के साथ इंटरैक्ट करने के लिए प्रॉम्प्ट जनरेटर का उपयोग कर सकते हैं—इन घटकों को शुरू से बनाने की ज़रूरत नहीं पड़ती।

**उदाहरण कोड**. आइए एक उदाहरण देखें कि आप Microsoft Agent Framework का उपयोग कैसे कर सकते हैं `FoundryChatClient` ताकि टूल कॉलिंग की मदद से मॉडल उपयोगकर्ता के इनपुट का जवाब दे सके:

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

इस उदाहरण में आप देख सकते हैं कि उपयोगकर्ता के इनपुट से मुख्य जानकारी निकालने के लिए पहले से बने पार्सर का लाभ कैसे उठाया जा सकता है—जैसे उड़ान बुकिंग अनुरोध में प्रस्थान स्थान, गंतव्य और तारीख। यह मॉड्यूलर तरीका आपको उच्च-स्तरीय लॉजिक पर ध्यान देने देता है।

### सहयोगी टूल का लाभ उठाएँ

Microsoft Agent Framework जैसे फ़्रेमवर्क ऐसे कई एजेंट बनाने में मदद करते हैं जो साथ मिलकर काम कर सकते हैं।

**टीमें इनका उपयोग कैसे कर सकती हैं**: टीमें विशिष्ट भूमिकाओं और कार्यों वाले एजेंट डिज़ाइन कर सकती हैं, जिससे वे सहयोगी वर्कफ़्लो का परीक्षण और उसमें सुधार कर सकें और सिस्टम की समग्र दक्षता बढ़ा सकें।

**व्यवहार में यह कैसे काम करता है**: आप एजेंटों की एक टीम बना सकते हैं जिसमें हर एजेंट का एक विशिष्ट कार्य हो, जैसे डेटा प्राप्त करना, उसका विश्लेषण करना या निर्णय लेना। ये एजेंट किसी साझा लक्ष्य—जैसे उपयोगकर्ता की क्वेरी का जवाब देना या कोई कार्य पूरा करना—को हासिल करने के लिए संवाद कर सकते हैं और जानकारी साझा कर सकते हैं।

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

पिछले कोड में आप देख सकते हैं कि डेटा का विश्लेषण करने के लिए कई एजेंटों को साथ मिलकर काम करने वाला कार्य कैसे बनाया जा सकता है। हर एजेंट एक विशिष्ट काम करता है और वांछित परिणाम पाने के लिए एजेंटों के समन्वय से कार्य पूरा किया जाता है। विशिष्ट भूमिकाओं वाले समर्पित एजेंट बनाकर आप कार्य की दक्षता और प्रदर्शन बेहतर कर सकते हैं।

### रीयल-टाइम में सीखें

उन्नत फ़्रेमवर्क रीयल-टाइम में संदर्भ को समझने और उसके अनुसार ढलने की क्षमताएँ प्रदान करते हैं।

**टीमें इनका उपयोग कैसे कर सकती हैं**: टीमें ऐसे फ़ीडबैक लूप लागू कर सकती हैं जिनमें एजेंट इंटरैक्शन से सीखें और अपने व्यवहार को गतिशील रूप से समायोजित करें। इससे उनकी क्षमताओं में लगातार सुधार और निखार आता है।

**व्यवहार में यह कैसे काम करता है**: एजेंट उपयोगकर्ता के फ़ीडबैक, पर्यावरणीय डेटा और कार्य के परिणामों का विश्लेषण करके अपना नॉलेज बेस अपडेट कर सकते हैं, निर्णय लेने के एल्गोरिदम समायोजित कर सकते हैं और समय के साथ प्रदर्शन बेहतर कर सकते हैं। सीखने की यह क्रमिक प्रक्रिया एजेंटों को बदलती परिस्थितियों और उपयोगकर्ता की पसंद के अनुसार ढलने में सक्षम बनाती है, जिससे सिस्टम की समग्र प्रभावशीलता बढ़ती है।

## Microsoft Agent Framework और Microsoft Foundry Agent Service में क्या अंतर है?

इन तरीकों की तुलना करने के कई तरीके हैं, लेकिन आइए डिज़ाइन, क्षमताओं और लक्षित उपयोग के मामलों के लिहाज़ से कुछ प्रमुख अंतरों पर नज़र डालें:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework एजेंट और मल्टी-एजेंट वर्कफ़्लो बनाने के लिए SDK प्रदान करता है। `FoundryChatClient` यह आपके एप्लिकेशन को Foundry प्रोजेक्ट में मॉडल डिप्लॉयमेंट से जोड़ता है; यह Foundry द्वारा प्रबंधित एजेंट नहीं बनाता और न ही उसे प्रकाशित करता है। कोड और टूल कॉल करने वाली प्रक्रिया में चलते हैं, और Azure identity बिना कुंजी के पहुँच प्रदान करती है।

**उपयोग के मामले**: टूल का उपयोग करने वाले, कई चरणों वाले वर्कफ़्लो और एंटरप्राइज़ इंटीग्रेशन परिदृश्यों के लिए प्रोडक्शन-तैयार AI एजेंट बनाना।

Microsoft Agent Framework की कुछ महत्वपूर्ण मूल अवधारणाएँ ये हैं:

- **एजेंट**. `FoundryChatClient` मॉडल क्लाइंट है। `provider.as_agent()` कॉल करने से आपके एप्लिकेशन में Agent Framework एजेंट बनता है, जिसे एक नाम, निर्देश और टूल के साथ कॉन्फ़िगर किया जाता है। एजेंट ये काम कर सकता है:
  - **उपयोगकर्ता के संदेशों को प्रोसेस करना** और आपके Foundry प्रोजेक्ट में मॉडल डिप्लॉयमेंट का उपयोग करके जवाब तैयार करना।
  - **टूल कॉल करना** संवाद के संदर्भ के आधार पर स्वचालित रूप से।
  - **संवाद जारी रखना** जब आपका एप्लिकेशन उसी थ्रेड का दोबारा उपयोग करे।

  यहाँ एजेंट बनाने का कोड स्निपेट दिया गया है:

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

- **टूल**. यह फ़्रेमवर्क Python फ़ंक्शन के रूप में टूल परिभाषित करने का समर्थन करता है, जिन्हें एजेंट स्वचालित रूप से इस्तेमाल कर सकता है। एजेंट बनाते समय टूल रजिस्टर किए जाते हैं:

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

- **मल्टी-एजेंट समन्वय**. आप अलग-अलग विशेषज्ञता वाले कई एजेंट बना सकते हैं और उनके काम का समन्वय कर सकते हैं:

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

- **Azure identity इंटीग्रेशन**. फ़्रेमवर्क सुरक्षित, बिना कुंजी वाले प्रमाणीकरण के लिए `AzureCliCredential` (या `DefaultAzureCredential`) का उपयोग करता है, जिससे API कुंजियों को सीधे प्रबंधित करने की ज़रूरत नहीं रहती।

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (जिसे पहले Azure AI Agent Service कहा जाता था) एजेंट बनाने, तैनात करने और स्केल करने के लिए एक प्रबंधित प्लेटफ़ॉर्म है। यह Microsoft Foundry के समर्थित मॉडल और टूल के साथ प्रॉम्प्ट एजेंट, वॉइस-आधारित प्रॉम्प्ट एजेंट और होस्टेड एजेंट का समर्थन करता है।

Foundry पहचान, स्केलिंग और ऑब्ज़र्वेबिलिटी प्रदान करता है। आपके द्वारा चुने गए एजेंट का प्रकार तय करता है कि ऑर्केस्ट्रेशन Foundry प्रबंधित करेगा या आपका अपना एजेंट कोड चलाएगा।

मुख्य Python notebook एजेंट को आपके kernel में चलाती है और प्रोजेक्ट के Responses API को अनुरोध भेजती है। एजेंट को Foundry में चलाने के लिए, एक प्रबंधित प्रॉम्प्ट एजेंट बनाएँ या अपने फ़्रेमवर्क कोड को होस्टेड एजेंट के रूप में डिप्लॉय करें।

### प्रबंधित प्रॉम्प्ट एजेंट बनाएँ

इसके विपरीत `provider.as_agent()`, `project.agents.create_version()` यह आपके प्रोजेक्ट में एक संस्करणयुक्त परिभाषा सहेजता है। यह उदाहरण [पाठ्यक्रम सेटअप](../00-course-setup/README.md)में दिए गए कॉन्फ़िगरेशन का उपयोग करता है। यह मेन्यू असिस्टेंट से एक ही बातचीत में दो सवाल पूछता है, फिर बातचीत और बनाई गई परिभाषा को हटा देता है।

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

### Microsoft Copilot harness के साथ प्रॉम्प्ट एजेंट बनाएँ (पूर्वावलोकन)

harness एक **नए प्रॉम्प्ट एजेंट**, के लिए वैकल्पिक रनटाइम है; यह एजेंट का कोई दूसरा प्रकार नहीं है। [harness बनाने और लागू करने का नमूना](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) को पूरा करने के बाद रिपॉज़िटरी के रूट से चलाएँ [पाठ्यक्रम सेटअप](../00-course-setup/README.md)। यह `.env`में दिए गए प्रोजेक्ट एंडपॉइंट और मॉडल डिप्लॉयमेंट का उपयोग करके, अनूठे नाम वाला प्रॉम्प्ट एजेंट बनाता है, एजेंट-स्कोप वाले Responses क्लाइंट के ज़रिए उसे चलाता है, फिर बातचीत और एजेंट को हटा देता है।

इस नमूने में harness से एक काल्पनिक यात्रा-कार्यक्रम बनाने और उसे पढ़ने के लिए कहा जाता है, जो उसके अलग-थलग workspace में होता है। बिल्ट-इन workspace टूल डिफ़ॉल्ट रूप से सक्षम होते हैं, लेकिन मॉडल और टूल की उपलब्धता प्रोजेक्ट के क्षेत्र और सेवा नीति पर निर्भर करती है। प्रोजेक्ट के लिए **Foundry User**, भूमिका ज़रूरी है और मॉडल को ऐसे क्षेत्र में reasoning और tool calling का समर्थन करना चाहिए जहाँ harness समर्थित हो। पूर्वावलोकन सुविधाएँ बदल सकती हैं, और Microsoft प्रोडक्शन के लिए Foundry harness के पूर्वावलोकन की अनुशंसा नहीं करता। harness के लिए स्पष्ट रूप से एक बातचीत और एजेंट-स्कोप वाला एंडपॉइंट ज़रूरी है; इसे प्रोजेक्ट-स्तरीय Responses एंडपॉइंट या `previous_response_id`.

### होस्टेड एजेंट डिप्लॉय करें

होस्टेड एजेंट आपका फ़्रेमवर्क कोड Foundry में चलाता है। ऊपर दिए गए प्रॉम्प्ट-एजेंट उदाहरण से अलग, इस तरीके में एप्लिकेशन कोड को पैकेज और डिप्लॉय किया जाता है और इसके लिए **Foundry Project Manager** भूमिका, एक संगत प्रोजेक्ट/मॉडल और Application Insights जैसी होस्टेड-एजेंट की पूर्वापेक्षाएँ आवश्यक हैं। [होस्टेड-एजेंट क्विकस्टार्ट](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) और उसके [Microsoft Agent Framework Responses नमूने](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) का पालन करें; इनमें एजेंट बनाने, डिप्लॉय करने, चलाने और साफ़ करने का नवीनतम शुरू-से-अंत तक का वर्कफ़्लो दिया गया है।

मौजूदा [पाठ 14 का LangGraph Responses होस्ट](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) दिखाता है कि फ़्रेमवर्क कोड Responses प्रोटोकॉल को स्थानीय रूप से कैसे सेवा दे सकता है; यह अपने-आप में Foundry डिप्लॉयमेंट नहीं है। देखें [पाठ 16](../16-deploying-scalable-agents/README.md) प्रोडक्शन डिप्लॉयमेंट के तरीकों के लिए।

### मूल अवधारणाएँ

- **एजेंट संस्करण**: Foundry में संग्रहीत मॉडल, निर्देश और टूल। एजेंट को नाम से संदर्भित करने पर सेवा हर चरण में उस परिभाषा का उपयोग करती है।
- **बातचीत**: सेवा की ओर संग्रहीत इतिहास, जिसे दोनों कॉल साझा करते हैं। इसकी ID का दोबारा उपयोग करने पर मेन्यू असिस्टेंट समझ पाता है कि “वह” किसके लिए कहा गया है।
- **रिस्पॉन्स**: एक चरण का परिणाम, जिसमें टेक्स्ट और टूल कॉल शामिल हो सकते हैं। टेक्स्ट जवाब के लिए `output_text` पढ़ें।

देखें [Microsoft Foundry प्रॉम्प्ट-एजेंट क्विकस्टार्ट](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) सेवा के लाइफ़साइकल और अन्य भाषाओं के उदाहरणों के लिए।

**उपयोग के मामले**: Microsoft Foundry Agent Service को ऐसे एंटरप्राइज़ एप्लिकेशन के लिए डिज़ाइन किया गया है जिन्हें सुरक्षित, स्केलेबल और लचीले AI एजेंट डिप्लॉयमेंट की ज़रूरत होती है।

## इन तरीकों में क्या अंतर है?
 
इनमें समानता लग सकती है, लेकिन डिज़ाइन, क्षमताओं और लक्षित उपयोग के मामलों के लिहाज़ से कुछ प्रमुख अंतर हैं:
 
- **Microsoft Agent Framework (MAF)**: AI एजेंट बनाने के लिए एक प्रोडक्शन-तैयार SDK है। यह टूल कॉलिंग, बातचीत प्रबंधन और Azure identity इंटीग्रेशन वाले एजेंट बनाने के लिए सुव्यवस्थित API प्रदान करता है।
- **Microsoft Foundry Agent Service**: Microsoft Foundry में एजेंटों के लिए एक प्लेटफ़ॉर्म और डिप्लॉयमेंट सेवा है। यह Azure OpenAI, Azure AI Search, Bing Search और कोड एक्ज़ीक्यूशन जैसी सेवाओं से बिल्ट-इन कनेक्टिविटी प्रदान करती है।
 
अब भी तय नहीं कर पा रहे कि कौन-सा चुनें?

### उपयोग के मामले
 
आइए कुछ आम उपयोग के मामलों पर नज़र डालें और देखें कि हम आपकी मदद कैसे कर सकते हैं:
 
> प्रश्न: मैं प्रोडक्शन AI एजेंट एप्लिकेशन बना रहा हूँ और जल्दी शुरुआत करना चाहता हूँ
>

>उत्तर: Microsoft Agent Framework एक बेहतरीन विकल्प है। यह `FoundryChatClient` के ज़रिए एक सरल, Pythonic API प्रदान करता है, जिससे आप कोड की कुछ ही पंक्तियों में टूल और निर्देशों वाले एजेंट परिभाषित कर सकते हैं।

>प्रश्न: मुझे Search और कोड एक्ज़ीक्यूशन जैसे Azure इंटीग्रेशन के साथ एंटरप्राइज़-स्तरीय डिप्लॉयमेंट चाहिए
>
> उ: Microsoft Foundry Agent Service सबसे उपयुक्त है। यह एक प्लेटफ़ॉर्म सेवा है, जो कई मॉडलों, Azure AI Search, Bing Search और Azure Functions के लिए अंतर्निर्मित क्षमताएँ प्रदान करती है। इससे Foundry Portal में अपने एजेंट बनाना और उन्हें बड़े पैमाने पर परिनियोजित करना आसान हो जाता है।
 
> प्र: मैं अभी भी उलझन में हूँ, बस मुझे एक विकल्प बताइए
>
> उ: अपने एजेंट बनाने के लिए Microsoft Agent Framework से शुरुआत करें, फिर जब आपको उन्हें प्रोडक्शन में परिनियोजित और बड़े पैमाने पर चलाने की ज़रूरत हो, तो Microsoft Foundry Agent Service का उपयोग करें। इस तरीके से आप अपने एजेंट के लॉजिक पर तेज़ी से काम कर सकते हैं और साथ ही एंटरप्राइज़ परिनियोजन का स्पष्ट रास्ता भी बना रहता है।
 
आइए, मुख्य अंतरों का सारांश एक तालिका में देखें:

| फ़्रेमवर्क | मुख्य उद्देश्य | मुख्य अवधारणाएँ | उपयोग के मामले |
| --- | --- | --- | --- |
| Microsoft Agent Framework | टूल कॉलिंग वाला सुव्यवस्थित एजेंट SDK | एजेंट, टूल, Azure Identity | AI एजेंट बनाना, टूल का उपयोग, कई चरणों वाले वर्कफ़्लो |
| Microsoft Foundry Agent Service | लचीले मॉडल, एंटरप्राइज़ सुरक्षा, कोड जनरेशन, टूल कॉलिंग | मॉड्यूलरिटी, सहयोग, प्रोसेस ऑर्केस्ट्रेशन | सुरक्षित, स्केलेबल और लचीले AI एजेंट का परिनियोजन |

## Microsoft एजेंट के प्रकार एक नज़र में

Microsoft एजेंटों को प्लेटफ़ॉर्म के आधार पर वर्गीकृत करता है, इसलिए एक ही शब्द अलग-अलग विकल्पों के लिए इस्तेमाल हो सकता है। इस सवाल से शुरुआत करें: **ऑर्केस्ट्रेशन और रनटाइम का मालिक कौन है — Microsoft या आप?** ऑर्केस्ट्रेशन का मतलब है तय करना कि आगे क्या होगा: किसी मॉडल को कॉल करना, टूल का इस्तेमाल करना या काम सौंपना। रनटाइम वह वातावरण है जो इन चरणों को पूरा करता है।

पाठ 01 में बताए गए व्यवहार-आधारित एजेंट प्रकारों से इस सवाल को अलग रखें। लक्ष्य-आधारित यात्रा सहायक कई अलग-अलग Microsoft प्लेटफ़ॉर्म का उपयोग कर सकता है। यहाँ आप यह चुन रहे हैं कि इसे कैसे बनाना और चलाना है, इसका लक्ष्य बदलना नहीं। पहले तय करें कि एजेंट के निष्पादन का कितना हिस्सा आपको अपने नियंत्रण में रखना है, फिर प्लेटफ़ॉर्म के विकल्पों की तुलना करें।

### Microsoft 365 Copilot

यदि आपके उपयोगकर्ता Microsoft 365 Copilot में काम करते हैं, तो Copilot के अपने इंजन को विस्तारित करने और अपने इंजन वाले एजेंट को उससे जोड़ने के बीच चुनें। दोनों तरीकों से एजेंट को वहाँ उपलब्ध कराया जा सकता है जहाँ लोग काम करते हैं; मुख्य अंतर यह है कि उसके मॉडल और ऑर्केस्ट्रेशन को कौन नियंत्रित करता है।

| प्रकार | यह क्या है | इसे कौन चलाता है | इससे बनाएँ |
| --- | --- | --- | --- |
| Declarative agent | Copilot के ऑर्केस्ट्रेटर और मॉडल में आपके निर्देश, ज्ञान और कार्रवाइयाँ जोड़ता है। Microsoft 365 की सुरक्षा, अनुपालन और Responsible AI आवश्यकताओं का पालन करता है। | Microsoft, Microsoft 365 में इंजन चलाता है। एजेंट को होस्ट करने की अतिरिक्त ज़रूरत नहीं। | Agent Builder या Copilot Studio; समर्थित प्रो-कोड परिदृश्यों के लिए Work IQ Dev Tools की मौजूदा अनुशंसा की जाती है। |
| Custom engine agent | जटिल, स्वायत्त या एजेंट-से-एजेंट परिदृश्यों के लिए आपको मॉडल, ऑर्केस्ट्रेशन, ज्ञान और कौशल चुनने देता है। | आपका चुना हुआ इंजन, Copilot के अंतर्निर्मित ऑर्केस्ट्रेशन के बाहर चलता है। कस्टम समाधानों को Microsoft 365 के बाहर होस्ट करना ज़रूरी है; Copilot Studio एक प्रबंधित विकल्प देता है। | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

केवल उस ऐप के आधार पर चुनाव न करें जहाँ एजेंट दिखाई देता है। Teams या Outlook का अनुभव होने का यह मतलब अपने-आप नहीं है कि वह declarative agent है। अगर उस अनुभव के पीछे आपको अपने मॉडल और ऑर्केस्ट्रेशन चाहिए, तो इसके बजाय custom engine agent पर विचार करें। कस्टम इंजन के साथ, यह सुनिश्चित करने की ज़िम्मेदारी भी आपकी है कि आपका समाधान सुरक्षा, अनुपालन और Responsible AI की आवश्यकताओं को पूरा करता है।

### Microsoft Foundry Agent Service

Azure में, Foundry Agent Service कॉन्फ़िगरेशन और कोड के बीच ऐसा ही विकल्प देता है। जब आपकी ज़रूरत को निर्देश, मॉडल और टूल पूरा करते हों, तो prompt agent चुनें। जब आपके एप्लिकेशन को फ़्रेमवर्क और ऑर्केस्ट्रेशन देना हो, तो hosted agent चुनें।

| प्रकार | यह क्या है | इसे कौन चलाता है | इसे तब चुनें जब |
| --- | --- | --- | --- |
| Prompt agent | मॉडल, निर्देशों और टूल का संस्करणित कॉन्फ़िगरेशन, जिसे Responses API के ज़रिए चलाया जाता है। | Foundry ऑर्केस्ट्रेशन और रनटाइम चलाता है। | आप ऑर्केस्ट्रेशन कोड परिनियोजित किए बिना सबसे तेज़ रास्ता चाहते हैं। |
| Microsoft Copilot harness वाला prompt agent (पूर्वावलोकन) | वही prompt agent प्रकार, जिसमें वैकल्पिक प्रबंधित harness रनटाइम है। | Foundry harness और उसका अलग-थलग वर्कस्पेस चलाता है। | आपको समर्थित बहु-चरणीय फ़ाइल, टूल या कौशल वाला काम चाहिए और आप पूर्वावलोकन की सीमाएँ स्वीकार करते हैं। |
| आवाज़-आधारित prompt agent | Voice Live के ज़रिए जुड़ा रियल-टाइम वॉइस एजेंट। | Foundry वॉइस ऑर्केस्ट्रेशन प्रबंधित करता है। | आपको वॉइस ऑर्केस्ट्रेशन होस्ट किए बिना मौखिक बातचीत चाहिए। |
| Hosted agent | Microsoft Agent Framework या LangGraph जैसा आपका कोड और फ़्रेमवर्क, जो कंटेनर में चलता है। | एजेंट के लॉजिक का स्वामित्व आपके पास है; Foundry एंडपॉइंट, पहचान, स्केलिंग और ऑब्ज़र्वेबिलिटी उपलब्ध कराता है। | आपको अपना फ़्रेमवर्क, स्टेट, मिडलवेयर या बहु-एजेंट ऑर्केस्ट्रेशन चाहिए। यह पाठ के Agent Framework कोड के लिए परिनियोजन का रास्ता है। |

Foundry को कॉल करने के लिए सेव किया हुआ एजेंट होना ज़रूरी नहीं है। अगर आपका एप्लिकेशन हर अनुरोध पर मॉडल, निर्देश और टूल उपलब्ध कराता है, तो सीधे Responses API को कॉल करें। इस विकल्प को सेव किए गए prompt agent से अलग समझें: यहाँ एजेंट की परिभाषा, संस्करणित Foundry agent संसाधन के बजाय आपके एप्लिकेशन में रहती है।

> [!NOTE]
> Foundry के declarative workflows (पूर्वावलोकन) 1 दिसंबर 2026 को बंद हो गए। इसके बजाय Microsoft Agent Framework के साथ कोड-आधारित ऑर्केस्ट्रेशन का उपयोग करें। इस बंद होने से hosted agents में कोड-आधारित ऑर्केस्ट्रेशन प्रभावित नहीं होता। [वर्कफ़्लो माइग्रेशन मार्गदर्शन](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code) देखें।

### Microsoft Copilot harness — एजेंट का नया प्रकार नहीं, बल्कि एक रनटाइम

Harness, मॉडल के चारों ओर मौजूद वह इंजन है जो एजेंट लूप चलाता है। **Microsoft Copilot harness (पूर्वावलोकन)** रनटाइम पर अगला चरण तय करता है, टूल कॉल करता है, कौशल लागू करता है, सैंडबॉक्स में फ़ाइलों के साथ काम करता है और काम सबएजेंट को सौंपता है। Microsoft उस लूप और सैंडबॉक्स को चलाता है; आप ज्ञान, कौशल और टूल उपलब्ध कराते हैं।

**Foundry में (सार्वजनिक पूर्वावलोकन)**, जिसकी घोषणा 28 अक्टूबर 2026 को हुई, harness prompt agents के लिए एक वैकल्पिक रनटाइम है। आपका संसाधन prompt agent ही रहता है और आप इसे अब भी Responses API के ज़रिए चलाते हैं। इस रनटाइम को चुनने से आपका एजेंट hosted agent नहीं बन जाता।

इसमें अंतर्निर्मित फ़ाइल-सिस्टम, शेल, वेब-फ़ेच और सबएजेंट टूल शामिल हैं, साथ ही समर्थित MCP टूल और `SKILL.md` के साथ फ़ोल्डर के रूप में पैक किए गए पुनः उपयोग योग्य कौशल भी हैं। हर बातचीत को एक अलग सैंडबॉक्स वाला वर्कस्पेस मिलता है। इस विचार को [पाठ 12 में संदर्भ इंजीनियरिंग](../12-context-engineering/README.md) से जोड़ें: कौशल एजेंट को उसके काम के लिए पुनः उपयोग की जा सकने वाली प्रक्रियाएँ और सहायक संदर्भ देते हैं।

**Copilot Studio में (पूर्वावलोकन)**, harness, मानक harness का विकल्प है। बातचीत के स्पष्ट विषय लिखने के बजाय, एजेंट का वर्णन सामान्य भाषा में करें। कौशल prompt tools की जगह लेते हैं, hooks विषयों की जगह लेते हैं और code interpreter पहले से शामिल है। Memory (पूर्वावलोकन) पिछली बातचीतों का संदर्भ जोड़ती है; इसके मूलभूत मेमोरी विचारों के लिए [पाठ 13](../13-agent-memory/README.md) देखें। इन एजेंटों को बनाने, परीक्षण करने, मूल्यांकन करने और उपयोग करने पर उपयोग-आधारित बिलिंग के ज़रिए Copilot Credits खर्च हो सकते हैं।

इसे चुनने से पहले पूर्वावलोकन की सीमाएँ जाँचें। Foundry में, एजेंट बनाते समय ही harness चुनें; आप किसी मौजूदा एजेंट को बदल नहीं सकते और अपना मॉडल लाना समर्थित नहीं है। Copilot Studio में भी आप इसे बनाते समय चुनते हैं, लेकिन मौजूदा दस्तावेज़ मानक-harness एजेंट से harness-संचालित एजेंट बनाने का समर्थन करते हैं; वापस स्थानांतरित करना समर्थित नहीं है। यह न मानें कि दोनों प्लेटफ़ॉर्म में माइग्रेशन के विकल्प एक जैसे हैं। Microsoft, प्रोडक्शन वर्कलोड के लिए Foundry harness पूर्वावलोकन की अनुशंसा नहीं करता।

### मुझे कौन-सा चुनना चाहिए?

> प्र: मेरा एजेंट Teams या Outlook में है और मैं चाहता हूँ कि Microsoft सब कुछ चलाए।
>
> उ: Microsoft 365 Copilot के इंजन का उपयोग करने वाला declarative agent चुनें।

> प्र: मुझे Azure में सबसे तेज़ी से नियंत्रित एजेंट चाहिए।
>
> उ: Foundry prompt agent से शुरुआत करें।

> प्र: मेरे prompt agent को कई चरणों में फ़ाइल, टूल और कौशल पर काम करना है, और पूर्वावलोकन ठीक है।
>
> उ: Microsoft Copilot harness (पूर्वावलोकन) वाले prompt agent पर विचार करें।

> प्र: मुझे अपना फ़्रेमवर्क, स्टेट, मिडलवेयर या बहु-एजेंट ऑर्केस्ट्रेशन चाहिए।
>
> उ: Foundry hosted agent चुनें।

> प्र: मुझे अपने मॉडल और ऑर्केस्ट्रेशन चाहिए, लेकिन उपयोगकर्ताओं को एजेंट Microsoft 365 Copilot में दिखे।
>
> उ: Custom engine agent चुनें।

सामान्य नियम: **क्या आप चाहते हैं कि Microsoft दिमाग चलाए? Declarative या prompt agent चुनें। क्या दिमाग का स्वामित्व आपको चाहिए? Custom engine या hosted agent चुनें।** यहाँ, "दिमाग" का मतलब ऑर्केस्ट्रेशन है, केवल मॉडल चुनना नहीं।

### ज्ञान-जाँच

**1. क्या Microsoft Copilot harness एजेंट का नया प्रकार है?**

<details>
<summary>उत्तर</summary>

नहीं। यह रनटाइम का एक विकल्प है; Foundry prompt agent, prompt agent ही रहता है।
</details>

**2. Foundry का कौन-सा एजेंट प्रकार Microsoft Agent Framework कोड परिनियोजित करता है?**

<details>
<summary>उत्तर</summary>

Hosted agent.
</details>

**3. Microsoft 365 का कौन-सा एजेंट प्रकार Copilot के अपने ऑर्केस्ट्रेटर का उपयोग करता है?**

<details>
<summary>उत्तर</summary>

Declarative agent.
</details>

## क्या मैं अपने मौजूदा Azure इकोसिस्टम टूल सीधे जोड़ सकता हूँ, या मुझे अलग समाधान चाहिए?

इसका जवाब है, हाँ। आप अपने मौजूदा Azure इकोसिस्टम टूल सीधे, विशेष रूप से Microsoft Foundry Agent Service के साथ जोड़ सकते हैं, क्योंकि इसे अन्य Azure सेवाओं के साथ निर्बाध रूप से काम करने के लिए बनाया गया है। उदाहरण के लिए, आप Bing, Azure AI Search और Azure Functions को जोड़ सकते हैं। Microsoft Foundry के साथ भी इसका गहरा एकीकरण है।

Microsoft Agent Framework, `FoundryChatClient` और Azure identity के ज़रिए Azure सेवाओं के साथ भी एकीकृत होता है, जिससे आप सीधे अपने एजेंट टूल से Azure सेवाओं को कॉल कर सकते हैं।

## नमूना कोड

Foundry नोटबुक के लिए, [कोर्स सेटअप और साइन-इन जाँचें](../00-course-setup/README.md#verify-your-setup) पूरी करें। अलग Azure OpenAI नोटबुक सीधे किसी मॉडल को कॉल करती है; वहाँ सफलतापूर्वक चलने से आपके Foundry प्रोजेक्ट तक पहुँच की जाँच नहीं होती।

- पोर्टल अभ्यास: [Microsoft Foundry में एजेंट बनाएँ](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot harness (पूर्वावलोकन) के साथ Foundry prompt agent बनाएँ और चलाएँ](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Hosted Agent Framework agent परिनियोजित करें](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI एजेंट फ़्रेमवर्क के बारे में और सवाल हैं?

अन्य शिक्षार्थियों से मिलने, कार्यालय समय में शामिल होने और AI एजेंटों से जुड़े अपने सवालों के जवाब पाने के लिए [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) से जुड़ें।

## संदर्भ

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework का अवलोकन</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot declarative और custom engine agents की तुलना करें</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service का अवलोकन</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry में prompt agents</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Hosted agent परिनियोजित करें</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework hosted-agent का नमूना</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Prompt agents के साथ Microsoft Copilot harness का उपयोग करें (पूर्वावलोकन)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry में Microsoft Copilot harness की घोषणा (28 अक्टूबर 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio में Microsoft Copilot harness (पूर्वावलोकन)</a>

## पिछला पाठ

[AI एजेंटों और एजेंट उपयोग के मामलों का परिचय](../01-intro-to-ai-agents/README.md)

## अगला पाठ

[एजेंटिक डिज़ाइन पैटर्न को समझना](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->