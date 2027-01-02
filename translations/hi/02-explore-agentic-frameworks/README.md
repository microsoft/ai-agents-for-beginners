[![AI एजेंट फ्रेमवर्क की पड़ताल](../../../translated_images/hi/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(इस पाठ का वीडियो देखने के लिए ऊपर दी गई छवि पर क्लिक करें)_

# AI एजेंट फ्रेमवर्क की पड़ताल

AI एजेंट फ्रेमवर्क ऐसे सॉफ़्टवेयर प्लेटफ़ॉर्म हैं जिन्हें AI एजेंट बनाने, तैनात करने और प्रबंधित करने की प्रक्रिया को सरल बनाने के लिए डिज़ाइन किया गया है। ये फ्रेमवर्क डेवलपरों को पहले से निर्मित घटक, एब्स्ट्रैक्शन और टूल उपलब्ध कराते हैं, जो जटिल AI सिस्टम के विकास को सुव्यवस्थित करते हैं।

ये फ्रेमवर्क AI एजेंट विकास की आम चुनौतियों के लिए मानकीकृत तरीके उपलब्ध कराकर डेवलपरों को अपने ऐप्लिकेशन के विशिष्ट पहलुओं पर ध्यान केंद्रित करने में मदद करते हैं। ये AI सिस्टम बनाने में स्केलेबिलिटी, सुलभता और दक्षता बढ़ाते हैं।

## परिचय 

इस पाठ में शामिल होंगे:

- AI एजेंट फ्रेमवर्क क्या हैं और ये डेवलपरों को क्या हासिल करने में सक्षम बनाते हैं?
- टीमें इनका उपयोग करके अपने एजेंट की क्षमताओं का तेज़ी से प्रोटोटाइप कैसे बना सकती हैं, बार-बार सुधार कैसे कर सकती हैं और उन्हें बेहतर कैसे बना सकती हैं?
- Microsoft द्वारा बनाए गए फ्रेमवर्क और टूल में क्या अंतर हैं (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> और <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- क्या मैं अपने मौजूदा Azure इकोसिस्टम के टूल सीधे एकीकृत कर सकता हूँ, या मुझे स्वतंत्र समाधान चाहिए?
- Microsoft Foundry Agent Service क्या है और यह मेरी कैसे मदद कर रहा है?
- कौन-से Microsoft एजेंट प्रकार आपकी ज़रूरतों के अनुकूल हैं, और Microsoft Copilot harness का (पूर्वावलोकन) रनटाइम को कैसे बदलता है?

## सीखने के लक्ष्य

इस पाठ के लक्ष्य आपको यह समझने में मदद करना हैं:

- AI विकास में AI एजेंट फ्रेमवर्क की भूमिका।
- बुद्धिमान एजेंट बनाने के लिए AI एजेंट फ्रेमवर्क का लाभ कैसे उठाएँ।
- AI एजेंट फ्रेमवर्क से सक्षम होने वाली प्रमुख क्षमताएँ।
- Microsoft Agent Framework और Microsoft Foundry Agent Service के बीच अंतर।
- ऑर्केस्ट्रेशन और रनटाइम का स्वामित्व किसके पास है, इसके आधार पर Microsoft एजेंट प्रकार कैसे चुनें, और किसी एजेंट प्रकार तथा Microsoft Copilot harness के बीच अंतर कैसे पहचानें (पूर्वावलोकन).

## AI एजेंट फ्रेमवर्क क्या हैं और ये डेवलपरों को क्या करने में सक्षम बनाते हैं?

पारंपरिक AI फ्रेमवर्क आपको अपने ऐप्स में AI एकीकृत करने और निम्नलिखित तरीकों से उन्हें बेहतर बनाने में मदद कर सकते हैं:

- **वैयक्तिकरण**: AI उपयोगकर्ता के व्यवहार और प्राथमिकताओं का विश्लेषण करके वैयक्तिकृत सुझाव, सामग्री और अनुभव दे सकता है।
उदाहरण: Netflix जैसी स्ट्रीमिंग सेवाएँ देखने के इतिहास के आधार पर फ़िल्में और शो सुझाने के लिए AI का उपयोग करती हैं, जिससे उपयोगकर्ताओं की सहभागिता और संतुष्टि बढ़ती है।
- **स्वचालन और दक्षता**: AI दोहराए जाने वाले कार्यों को स्वचालित कर सकता है, कार्यप्रवाह को सुव्यवस्थित कर सकता है और परिचालन दक्षता में सुधार कर सकता है।
उदाहरण: ग्राहक सेवा ऐप्स आम पूछताछ संभालने के लिए AI-संचालित चैटबॉट का उपयोग करते हैं, जिससे जवाब देने का समय घटता है और जटिल समस्याओं के लिए मानव एजेंटों को समय मिलता है।
- **बेहतर उपयोगकर्ता अनुभव**: AI वॉइस पहचान, प्राकृतिक भाषा संसाधन और पूर्वानुमानित टेक्स्ट जैसी बुद्धिमान सुविधाएँ देकर समग्र उपयोगकर्ता अनुभव को बेहतर बना सकता है।
उदाहरण: Siri और Google Assistant जैसे वर्चुअल असिस्टेंट वॉइस कमांड को समझने और उनका जवाब देने के लिए AI का उपयोग करते हैं, जिससे उपयोगकर्ताओं के लिए अपने डिवाइस के साथ संवाद करना आसान हो जाता है।

### यह सब अच्छा लगता है, है न? तो फिर हमें AI एजेंट फ्रेमवर्क की ज़रूरत क्यों है?

AI एजेंट फ्रेमवर्क, AI फ्रेमवर्क से कहीं अधिक हैं। इन्हें ऐसे बुद्धिमान एजेंट बनाने में सक्षम करने के लिए डिज़ाइन किया गया है जो विशिष्ट लक्ष्य हासिल करने के लिए उपयोगकर्ताओं, अन्य एजेंटों और परिवेश के साथ संवाद कर सकें। ये एजेंट स्वायत्त व्यवहार दिखा सकते हैं, निर्णय ले सकते हैं और बदलती परिस्थितियों के अनुसार ढल सकते हैं। आइए, AI एजेंट फ्रेमवर्क से मिलने वाली कुछ प्रमुख क्षमताओं पर नज़र डालें:

- **एजेंटों के बीच सहयोग और समन्वय**: ऐसे अनेक AI एजेंट बनाने में सक्षम करें जो जटिल कार्यों को हल करने के लिए साथ काम कर सकें, संवाद कर सकें और समन्वय कर सकें।
- **कार्य स्वचालन और प्रबंधन**: एजेंटों के बीच बहु-चरणीय कार्यप्रवाहों को स्वचालित करने, कार्य सौंपने और कार्यों का गतिशील प्रबंधन करने के तरीके उपलब्ध कराएँ।
- **संदर्भ की समझ और अनुकूलन**: एजेंटों को संदर्भ समझने, बदलते परिवेश के अनुसार ढलने और रीयल-टाइम जानकारी के आधार पर निर्णय लेने की क्षमता दें।

संक्षेप में, एजेंट आपको अधिक काम करने, स्वचालन को अगले स्तर तक ले जाने और ऐसे अधिक बुद्धिमान सिस्टम बनाने देते हैं जो अपने परिवेश से सीख और उसके अनुसार ढल सकते हैं।

## एजेंट की क्षमताओं का तेज़ी से प्रोटोटाइप कैसे बनाएँ, बार-बार सुधार कैसे करें और उन्हें बेहतर कैसे बनाएँ?

यह क्षेत्र तेज़ी से बदल रहा है, लेकिन अधिकांश AI एजेंट फ्रेमवर्क में कुछ बातें समान हैं, जो आपको तेज़ी से प्रोटोटाइप बनाने और सुधार करने में मदद कर सकती हैं—जैसे मॉड्यूलर घटक, सहयोगी टूल और रीयल-टाइम में सीखना। आइए, इन्हें विस्तार से देखें:

- **मॉड्यूलर घटकों का उपयोग करें**: AI SDK पहले से निर्मित घटक उपलब्ध कराते हैं, जैसे AI और मेमोरी कनेक्टर, प्राकृतिक भाषा या कोड प्लगइन का उपयोग करके फ़ंक्शन कॉल करना, प्रॉम्प्ट टेम्पलेट और अन्य सुविधाएँ।
- **सहयोगी टूल का लाभ उठाएँ**: एजेंटों को विशिष्ट भूमिकाओं और कार्यों के साथ डिज़ाइन करें, ताकि वे सहयोगी कार्यप्रवाहों का परीक्षण और उनमें सुधार कर सकें।
- **रीयल-टाइम में सीखें**: ऐसे फ़ीडबैक लूप लागू करें जिनमें एजेंट संवादों से सीखें और अपने व्यवहार को गतिशील रूप से समायोजित करें।

### मॉड्यूलर घटकों का उपयोग करें

Microsoft Agent Framework जैसे SDK पहले से निर्मित घटक उपलब्ध कराते हैं, जैसे AI कनेक्टर, टूल परिभाषाएँ और एजेंट प्रबंधन।

**टीमें इनका उपयोग कैसे कर सकती हैं**: टीमें शुरुआत से सब कुछ बनाए बिना, कार्यशील प्रोटोटाइप तैयार करने के लिए इन घटकों को जल्दी जोड़ सकती हैं, जिससे तेज़ी से प्रयोग और सुधार करना संभव होता है।

**व्यवहार में यह कैसे काम करता है**: आप उपयोगकर्ता के इनपुट से जानकारी निकालने के लिए पहले से निर्मित पार्सर, डेटा संग्रहित करने और वापस पाने के लिए मेमोरी मॉड्यूल, और उपयोगकर्ताओं से संवाद करने के लिए प्रॉम्प्ट जनरेटर का उपयोग कर सकते हैं—इन घटकों को शुरुआत से बनाए बिना।

**उदाहरण कोड**. आइए, एक उदाहरण देखें कि आप Microsoft Agent Framework का उपयोग कैसे कर सकते हैं `FoundryChatClient` ताकि मॉडल टूल कॉलिंग के साथ उपयोगकर्ता के इनपुट का जवाब दे सके:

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

इस उदाहरण से आप देख सकते हैं कि उपयोगकर्ता के इनपुट से मुख्य जानकारी—जैसे उड़ान बुकिंग अनुरोध का प्रस्थान स्थान, गंतव्य और तारीख—निकालने के लिए पहले से निर्मित पार्सर का लाभ कैसे उठाया जा सकता है। इस मॉड्यूलर तरीके से आप उच्च-स्तरीय लॉजिक पर ध्यान केंद्रित कर सकते हैं।

### सहयोगी टूल का लाभ उठाएँ

Microsoft Agent Framework जैसे फ्रेमवर्क ऐसे अनेक एजेंट बनाने में मदद करते हैं जो साथ काम कर सकते हैं।

**टीमें इनका उपयोग कैसे कर सकती हैं**: टीमें एजेंटों को विशिष्ट भूमिकाओं और कार्यों के साथ डिज़ाइन कर सकती हैं, जिससे वे सहयोगी कार्यप्रवाहों का परीक्षण और उनमें सुधार कर सकें तथा सिस्टम की समग्र दक्षता बढ़ा सकें।

**व्यवहार में यह कैसे काम करता है**: आप एजेंटों की ऐसी टीम बना सकते हैं जिसमें हर एजेंट का विशेष कार्य हो, जैसे डेटा प्राप्त करना, विश्लेषण करना या निर्णय लेना। ये एजेंट किसी साझा लक्ष्य को हासिल करने के लिए संवाद कर सकते हैं और जानकारी साझा कर सकते हैं, जैसे उपयोगकर्ता की पूछताछ का जवाब देना या कोई कार्य पूरा करना।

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

पिछले कोड में आप देख सकते हैं कि डेटा का विश्लेषण करने के लिए साथ काम करने वाले अनेक एजेंटों से जुड़ा कार्य कैसे बनाया जा सकता है। हर एजेंट एक विशिष्ट कार्य करता है और इच्छित परिणाम हासिल करने के लिए एजेंटों के समन्वय से कार्य पूरा किया जाता है। विशिष्ट भूमिकाओं वाले समर्पित एजेंट बनाकर आप कार्य की दक्षता और प्रदर्शन बेहतर कर सकते हैं।

### रीयल-टाइम में सीखें

उन्नत फ्रेमवर्क रीयल-टाइम में संदर्भ को समझने और उसके अनुसार ढलने की क्षमताएँ देते हैं।

**टीमें इनका उपयोग कैसे कर सकती हैं**: टीमें ऐसे फ़ीडबैक लूप लागू कर सकती हैं जिनमें एजेंट संवादों से सीखें और अपने व्यवहार को गतिशील रूप से समायोजित करें, जिससे उनकी क्षमताओं में लगातार सुधार और परिष्करण होता है।

**व्यवहार में यह कैसे काम करता है**: एजेंट उपयोगकर्ता फ़ीडबैक, पर्यावरणीय डेटा और कार्य के परिणामों का विश्लेषण करके अपना ज्ञान आधार अपडेट कर सकते हैं, निर्णय लेने के एल्गोरिदम समायोजित कर सकते हैं और समय के साथ प्रदर्शन बेहतर कर सकते हैं। सीखने की यह पुनरावृत्त प्रक्रिया एजेंटों को बदलती परिस्थितियों और उपयोगकर्ता की प्राथमिकताओं के अनुसार ढलने देती है, जिससे सिस्टम की समग्र प्रभावशीलता बढ़ती है।

## Microsoft Agent Framework और Microsoft Foundry Agent Service में क्या अंतर हैं?

इन तरीकों की तुलना करने के कई तरीके हैं, लेकिन आइए उनके डिज़ाइन, क्षमताओं और लक्षित उपयोग के मामलों से जुड़े कुछ प्रमुख अंतर देखें:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework एजेंट और बहु-एजेंट कार्यप्रवाह बनाने के लिए SDK उपलब्ध कराता है। `FoundryChatClient` यह आपके ऐप्लिकेशन को Foundry प्रोजेक्ट में मॉडल परिनियोजन से जोड़ता है; यह Foundry द्वारा प्रबंधित एजेंट नहीं बनाता या प्रकाशित करता। कोड और टूल कॉल करने वाली प्रक्रिया में चलते हैं, और Azure पहचान बिना कुंजी के पहुँच उपलब्ध कराती है।

**उपयोग के मामले**: टूल के उपयोग, बहु-चरणीय कार्यप्रवाहों और एंटरप्राइज़ एकीकरण परिदृश्यों वाले, उत्पादन के लिए तैयार AI एजेंट बनाना।

Microsoft Agent Framework की कुछ महत्वपूर्ण मूल अवधारणाएँ यहाँ दी गई हैं:

- **एजेंट**. `FoundryChatClient` मॉडल क्लाइंट है। इसे कॉल करने से `provider.as_agent()` आपके ऐप्लिकेशन में Agent Framework एजेंट बनता है, जिसे नाम, निर्देश और टूल दिए जाते हैं। एजेंट ये काम कर सकता है:
  - **उपयोगकर्ता के संदेशों को संसाधित करना** और आपके Foundry प्रोजेक्ट में मॉडल परिनियोजन का उपयोग करके जवाब तैयार करना।
  - **टूल को कॉल करना** संवाद के संदर्भ के आधार पर स्वचालित रूप से।
  - **संवाद जारी रखना** जब आपका ऐप्लिकेशन उसी थ्रेड का फिर से उपयोग करता है।

  एजेंट बनाने का तरीका दिखाने वाला कोड स्निपेट यहाँ दिया गया है:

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

- **टूल**. यह फ्रेमवर्क टूल को ऐसे Python फ़ंक्शन के रूप में परिभाषित करने का समर्थन करता है जिन्हें एजेंट स्वचालित रूप से चला सकता है। एजेंट बनाते समय टूल पंजीकृत किए जाते हैं:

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

- **बहु-एजेंट समन्वय**. आप अलग-अलग विशेषज्ञताओं वाले अनेक एजेंट बना सकते हैं और उनके काम का समन्वय कर सकते हैं:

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

- **Azure पहचान एकीकरण**. यह फ्रेमवर्क सुरक्षित, बिना-कुंजी प्रमाणीकरण के लिए `AzureCliCredential` (या `DefaultAzureCredential`) का उपयोग करता है, जिससे API कुंजियों को सीधे प्रबंधित करने की ज़रूरत नहीं पड़ती।

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (जिसे पहले Azure AI Agent Service कहा जाता था) एजेंट बनाने, तैनात करने और स्केल करने के लिए एक प्रबंधित प्लेटफ़ॉर्म है। यह Microsoft Foundry के समर्थित मॉडल और टूल के साथ प्रॉम्प्ट एजेंट, वॉइस-आधारित प्रॉम्प्ट एजेंट और होस्टेड एजेंट का समर्थन करता है।

Foundry पहचान, स्केलिंग और निगरानी की सुविधा देता है। आपका चुना हुआ एजेंट प्रकार तय करता है कि ऑर्केस्ट्रेशन Foundry प्रबंधित करेगा या आपका अपना एजेंट कोड चलाएगा।

मुख्य Python नोटबुक एजेंट को आपके कर्नेल में चलाती है और प्रोजेक्ट के Responses API को अनुरोध भेजती है। एजेंट को Foundry में चलाने के लिए, प्रबंधित प्रॉम्प्ट एजेंट बनाएँ या अपने फ्रेमवर्क कोड को होस्टेड एजेंट के रूप में तैनात करें।

### प्रबंधित प्रॉम्प्ट एजेंट बनाएँ

इसके विपरीत `provider.as_agent()`, `project.agents.create_version()` यह आपके प्रोजेक्ट में एक संस्करणित परिभाषा सहेजता है। यह उदाहरण [पाठ सेटअप](../00-course-setup/README.md)का कॉन्फ़िगरेशन इस्तेमाल करता है। यह मेनू सहायक से एक ही संवाद में दो प्रश्न पूछता है, फिर बनाए गए संवाद और संस्करण को हटा देता है।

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

harness, एक वैकल्पिक रनटाइम है, जिसका उपयोग **नए प्रॉम्प्ट एजेंट**, के लिए किया जाता है; यह कोई दूसरा एजेंट प्रकार नहीं है। यह चलाएँ [harness बनाने और इस्तेमाल करने का नमूना](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) रिपॉज़िटरी के मूल फ़ोल्डर से, पूरा करने के बाद [पाठ सेटअप](../00-course-setup/README.md)। यह प्रोजेक्ट एंडपॉइंट और मॉडल परिनियोजन का उपयोग करता है `.env`, एक विशिष्ट नाम वाला प्रॉम्प्ट एजेंट बनाता है, उसे एजेंट-विशिष्ट Responses क्लाइंट के माध्यम से चलाता है, फिर संवाद और एजेंट को हटा देता है।

यह नमूना harness से अपने अलग-थलग कार्यक्षेत्र में एक काल्पनिक यात्रा-कार्यक्रम बनाने और पढ़ने को कहता है। अंतर्निहित कार्यक्षेत्र टूल डिफ़ॉल्ट रूप से सक्षम होते हैं, लेकिन मॉडल और टूल की उपलब्धता प्रोजेक्ट के क्षेत्र और सेवा नीति पर निर्भर करती है। प्रोजेक्ट में **Foundry User**, की भूमिका चाहिए और मॉडल को ऐसे क्षेत्र में तर्क-विचार तथा टूल कॉलिंग का समर्थन करना चाहिए जहाँ harness समर्थित हो। पूर्वावलोकन सुविधाएँ बदल सकती हैं, और Microsoft उत्पादन के लिए Foundry harness पूर्वावलोकन की अनुशंसा नहीं करता। harness के लिए स्पष्ट रूप से दिया गया संवाद और एजेंट-विशिष्ट एंडपॉइंट आवश्यक है; इसके स्थान पर प्रोजेक्ट-स्तरीय Responses एंडपॉइंट या `previous_response_id`.

### होस्टेड एजेंट तैनात करें

होस्टेड एजेंट आपका फ्रेमवर्क कोड Foundry में चलाता है। ऊपर दिए गए प्रॉम्प्ट-एजेंट उदाहरण से अलग, इस तरीके में ऐप्लिकेशन कोड को पैकेज करके तैनात किया जाता है और इसके लिए **Foundry Project Manager** भूमिका, संगत प्रोजेक्ट/मॉडल और Application Insights जैसी होस्टेड एजेंट की आवश्यकताएँ चाहिए। मौजूदा चरणों के लिए [होस्टेड-एजेंट क्विकस्टार्ट](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) और उसका [Microsoft Agent Framework Responses नमूना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) देखें, जिसमें बनाने, तैनात करने, चलाने और साफ़ करने की पूरी प्रक्रिया दी गई है।

मौजूदा [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) दिखाता है कि फ्रेमवर्क कोड स्थानीय रूप से Responses प्रोटोकॉल कैसे सेवा दे सकता है; केवल इसी से Foundry में परिनियोजन नहीं होता। देखें [Lesson 16](../16-deploying-scalable-agents/README.md) उत्पादन परिनियोजन के तरीकों के लिए।

### मूल अवधारणाएँ

- **एजेंट संस्करण**: Foundry में संग्रहित मॉडल, निर्देश और टूल। एजेंट को नाम से संदर्भित करने पर सेवा हर चरण में उस परिभाषा का उपयोग करती है।
- **संवाद**: सेवा-पक्ष का इतिहास, जिसे दोनों कॉल साझा करते हैं। इसकी ID का फिर से उपयोग करने से मेनू सहायक समझ पाता है कि “वह” किसके बारे में है।
- **रिस्पॉन्स**: एक चरण का परिणाम, जिसमें टेक्स्ट और टूल कॉल शामिल हो सकते हैं। टेक्स्ट उत्तर के लिए पढ़ें `output_text` ।

देखें [Microsoft Foundry प्रॉम्प्ट-एजेंट क्विकस्टार्ट](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) सेवा के जीवनचक्र और अन्य भाषाओं के उदाहरणों के लिए।

**उपयोग के मामले**: Microsoft Foundry Agent Service को उन एंटरप्राइज़ ऐप्लिकेशन के लिए डिज़ाइन किया गया है जिन्हें सुरक्षित, स्केलेबल और लचीली AI एजेंट तैनाती की आवश्यकता होती है।

## इन तरीकों में क्या अंतर है?
 
दोनों तरीकों में समानताएँ लग सकती हैं, लेकिन उनके डिज़ाइन, क्षमताओं और लक्षित उपयोग के मामलों में कुछ प्रमुख अंतर हैं:
 
- **Microsoft Agent Framework (MAF)**: AI एजेंट बनाने के लिए उत्पादन-तैयार SDK है। यह टूल कॉलिंग, संवाद प्रबंधन और Azure पहचान एकीकरण वाले एजेंट बनाने के लिए सुव्यवस्थित API उपलब्ध कराता है।
- **Microsoft Foundry Agent Service**: Microsoft Foundry में एजेंटों के लिए एक प्लेटफ़ॉर्म और परिनियोजन सेवा है। इसमें Azure OpenAI, Azure AI Search, Bing Search और कोड निष्पादन जैसी सेवाओं से अंतर्निहित कनेक्टिविटी मिलती है।
 
अब भी तय नहीं कर पा रहे कि कौन-सा चुनें?

### उपयोग के मामले
 
आइए, कुछ आम उपयोग के मामलों पर गौर करके देखें कि क्या हम आपकी मदद कर सकते हैं:
 
> प्रश्न: मैं उत्पादन के लिए AI एजेंट ऐप्लिकेशन बना रहा हूँ और जल्दी शुरुआत करना चाहता हूँ
>

>उत्तर: Microsoft Agent Framework एक बेहतरीन विकल्प है। यह `FoundryChatClient` के माध्यम से एक सरल, Python-शैली का API उपलब्ध कराता है, जिससे आप कोड की कुछ ही पंक्तियों में टूल और निर्देशों वाले एजेंट परिभाषित कर सकते हैं।

>प्रश्न: मुझे Search और कोड निष्पादन जैसे Azure एकीकरणों के साथ एंटरप्राइज़-स्तरीय परिनियोजन चाहिए
>
> A: Microsoft Foundry Agent Service सबसे उपयुक्त है। यह एक प्लेटफ़ॉर्म सेवा है, जिसमें कई मॉडल, Azure AI Search, Bing Search और Azure Functions के लिए अंतर्निहित क्षमताएँ मिलती हैं। इससे Foundry Portal में अपने एजेंट बनाना और उन्हें बड़े पैमाने पर तैनात करना आसान हो जाता है।
 
> Q: मैं अभी भी उलझन में हूँ, बस मुझे एक विकल्प बताइए
>
> A: अपने एजेंट बनाने के लिए Microsoft Agent Framework से शुरुआत करें, फिर जब उन्हें प्रोडक्शन में तैनात और बड़े पैमाने पर चलाने की ज़रूरत हो, तो Microsoft Foundry Agent Service का उपयोग करें। इस तरीके से आप अपने एजेंट के लॉजिक पर तेज़ी से काम कर सकते हैं और साथ ही एंटरप्राइज़ में तैनाती का स्पष्ट रास्ता भी बनाए रख सकते हैं।
 
आइए मुख्य अंतर को एक तालिका में संक्षेपित करें:

| फ़्रेमवर्क | मुख्य उद्देश्य | मुख्य अवधारणाएँ | उपयोग के मामले |
| --- | --- | --- | --- |
| Microsoft Agent Framework | टूल कॉलिंग वाला सुव्यवस्थित एजेंट SDK | एजेंट, टूल, Azure Identity | AI एजेंट बनाना, टूल का उपयोग, बहु-चरणीय वर्कफ़्लो |
| Microsoft Foundry Agent Service | लचीले मॉडल, एंटरप्राइज़ सुरक्षा, कोड जनरेशन, टूल कॉलिंग | मॉड्यूलरिटी, सहयोग, प्रक्रिया ऑर्केस्ट्रेशन | सुरक्षित, बड़े पैमाने पर चलने वाली और लचीली AI एजेंट तैनाती |

## Microsoft एजेंट के प्रकार एक नज़र में

Microsoft एजेंटों का वर्गीकरण प्लेटफ़ॉर्म के आधार पर करता है, इसलिए एक ही शब्द अलग-अलग विकल्पों को दर्शा सकता है। इस सवाल से शुरुआत करें: **ऑर्केस्ट्रेशन और रनटाइम का नियंत्रण किसके पास है—Microsoft या आपके पास?** ऑर्केस्ट्रेशन का मतलब है तय करना कि आगे क्या होगा: किसी मॉडल को कॉल करना, टूल का उपयोग करना या काम सौंपना। रनटाइम वह परिवेश है जो इन चरणों को पूरा करता है।

इस सवाल को पाठ 01 में बताए गए व्यवहार-आधारित एजेंट प्रकारों से अलग रखें। लक्ष्य-आधारित यात्रा सहायक कई अलग-अलग Microsoft प्लेटफ़ॉर्म का उपयोग कर सकता है। यहाँ आप यह चुन रहे हैं कि उसे कैसे बनाना और चलाना है, न कि उसका लक्ष्य बदल रहे हैं। पहले तय करें कि एजेंट के निष्पादन पर आपको कितना नियंत्रण चाहिए, फिर प्लेटफ़ॉर्म विकल्पों की तुलना करें।

### Microsoft 365 Copilot

अगर आपके उपयोगकर्ता Microsoft 365 Copilot में काम करते हैं, तो Copilot के अपने इंजन को बढ़ाने और अपने इंजन वाले एजेंट को उससे जोड़ने के बीच चुनाव करें। दोनों तरीकों से एजेंट को लोगों के कार्यस्थल पर उपलब्ध कराया जा सकता है; मुख्य अंतर यह है कि उसके मॉडल और ऑर्केस्ट्रेशन को कौन नियंत्रित करता है।

| प्रकार | यह क्या है | इसे कौन चलाता है | इसके साथ बनाएँ |
| --- | --- | --- | --- |
| घोषणात्मक एजेंट | Copilot के ऑर्केस्ट्रेटर और मॉडल में आपके निर्देश, ज्ञान और कार्रवाइयाँ जोड़ता है। Microsoft 365 की सुरक्षा, अनुपालन और ज़िम्मेदार AI संबंधी आवश्यकताएँ विरासत में मिलती हैं। | Microsoft, Microsoft 365 में इंजन चलाता है। एजेंट होस्ट करने की अतिरिक्त ज़रूरत नहीं। | Agent Builder या Copilot Studio; समर्थित प्रो-कोड परिदृश्यों के लिए मौजूदा अनुशंसा Work IQ Dev Tools है। |
| कस्टम इंजन एजेंट | जटिल, स्वायत्त या एजेंट-से-एजेंट परिदृश्यों के लिए आपको मॉडल, ऑर्केस्ट्रेशन, ज्ञान और कौशल चुनने देता है। | आपका चुना हुआ इंजन Copilot के अंतर्निहित ऑर्केस्ट्रेशन से बाहर चलता है। कस्टम समाधानों को Microsoft 365 से बाहर होस्ट करना ज़रूरी है; Copilot Studio एक प्रबंधित विकल्प देता है। | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework। |

सिर्फ़ इस आधार पर चुनाव न करें कि एजेंट किस ऐप में दिखाई देता है। Teams या Outlook का अनुभव होने का मतलब यह नहीं कि वह अपने-आप घोषणात्मक एजेंट है। अगर उस अनुभव के पीछे आपको अपने मॉडल और ऑर्केस्ट्रेशन चाहिए, तो कस्टम इंजन एजेंट पर विचार करें। कस्टम इंजन के साथ, यह सुनिश्चित करने की ज़िम्मेदारी भी आपकी है कि आपका समाधान सुरक्षा, अनुपालन और ज़िम्मेदार AI संबंधी आवश्यकताओं को पूरा करे।

### Microsoft Foundry Agent Service

Azure में, Foundry Agent Service कॉन्फ़िगरेशन और कोड के बीच ऐसा ही विकल्प देता है। जब निर्देश, मॉडल और टूल आपकी ज़रूरत बताते हों, तो प्रॉम्प्ट एजेंट चुनें। जब आपके एप्लिकेशन को फ़्रेमवर्क और ऑर्केस्ट्रेशन देने की ज़रूरत हो, तो होस्टेड एजेंट चुनें।

| प्रकार | यह क्या है | इसे कौन चलाता है | इसे कब चुनें |
| --- | --- | --- | --- |
| प्रॉम्प्ट एजेंट | मॉडल, निर्देशों और टूल का संस्करणयुक्त कॉन्फ़िगरेशन, जिसे Responses API के ज़रिए चलाया जाता है। | Foundry ऑर्केस्ट्रेशन और रनटाइम चलाता है। | आपको ऑर्केस्ट्रेशन कोड तैनात किए बिना सबसे तेज़ रास्ता चाहिए। |
| Microsoft Copilot harness वाला प्रॉम्प्ट एजेंट (पूर्वावलोकन) | वही प्रॉम्प्ट एजेंट प्रकार, जिसमें वैकल्पिक प्रबंधित harness रनटाइम है। | Foundry harness और उसका पृथक कार्यक्षेत्र चलाता है। | आपको समर्थित बहु-चरणीय फ़ाइल, टूल या कौशल संबंधी काम चाहिए और पूर्वावलोकन की सीमाएँ स्वीकार हैं। |
| आवाज़-आधारित प्रॉम्प्ट एजेंट | Voice Live के ज़रिए जुड़ा रीयल-टाइम वॉइस एजेंट। | Foundry वॉइस ऑर्केस्ट्रेशन प्रबंधित करता है। | आपको वॉइस ऑर्केस्ट्रेशन होस्ट किए बिना बोलकर संवाद करने की सुविधा चाहिए। |
| होस्टेड एजेंट | आपका कोड और फ़्रेमवर्क, जैसे Microsoft Agent Framework या LangGraph, कंटेनर में चलता है। | एजेंट के लॉजिक का नियंत्रण आपके पास होता है; Foundry एंडपॉइंट, पहचान, स्केलिंग और अवलोकनीयता उपलब्ध कराता है। | आपको अपना फ़्रेमवर्क, स्थिति, मिडलवेयर या बहु-एजेंट ऑर्केस्ट्रेशन चाहिए। पाठ्यक्रम के Agent Framework कोड के लिए यही तैनाती का रास्ता है। |

Foundry को कॉल करने के लिए सहेजा हुआ एजेंट होना ज़रूरी नहीं है। अगर आपका एप्लिकेशन हर अनुरोध पर मॉडल, निर्देश और टूल देता है, तो सीधे Responses API को कॉल करें। इस विकल्प को सहेजे हुए प्रॉम्प्ट एजेंट से अलग रखें: एजेंट की परिभाषा संस्करणयुक्त Foundry एजेंट संसाधन में नहीं, बल्कि आपके एप्लिकेशन में होती है।

> [!NOTE]
> Foundry घोषणात्मक वर्कफ़्लो (पूर्वावलोकन) 1 दिसंबर 2026 को बंद कर दिए गए। इसके बजाय Microsoft Agent Framework के साथ कोड-आधारित ऑर्केस्ट्रेशन का उपयोग करें। यह बंद होना होस्टेड एजेंटों में कोड-आधारित ऑर्केस्ट्रेशन को प्रभावित नहीं करता। देखें [वर्कफ़्लो माइग्रेशन मार्गदर्शन](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness—एक रनटाइम, एजेंट का नया प्रकार नहीं

Harness मॉडल के आसपास का वह इंजन है जो एजेंट लूप चलाता है। **Microsoft Copilot harness (पूर्वावलोकन)** रनटाइम पर अगला चरण तय करता है, टूल कॉल करता है, कौशल लागू करता है, सैंडबॉक्स में फ़ाइलों के साथ काम करता है और उप-एजेंटों को काम सौंपता है। Microsoft उस लूप और सैंडबॉक्स को चलाता है; आप ज्ञान, कौशल और टूल देते हैं।

**Foundry में (सार्वजनिक पूर्वावलोकन)**, की घोषणा 28 अक्टूबर 2026 को की गई थी; harness प्रॉम्प्ट एजेंटों के लिए एक वैकल्पिक रनटाइम है। आपका संसाधन प्रॉम्प्ट एजेंट ही रहता है और आप उसे Responses API के ज़रिए ही चलाते हैं। इस रनटाइम को चुनने से आपका एजेंट होस्टेड एजेंट नहीं बन जाता।

इसमें अंतर्निहित फ़ाइल-सिस्टम, शेल, वेब-फ़ेच और उप-एजेंट टूल जुड़ते हैं, साथ ही समर्थित MCP टूल और फ़ोल्डर के रूप में पैक किए गए पुनः उपयोग योग्य कौशल भी `SKILL.md`। हर बातचीत के लिए अलग सैंडबॉक्स वाला कार्यक्षेत्र मिलता है। इस विचार को इससे जोड़ें [पाठ 12 में संदर्भ इंजीनियरिंग](../12-context-engineering/README.md): कौशल एजेंट को उसके काम के लिए पुनः उपयोग योग्य प्रक्रियाएँ और सहायक संदर्भ देते हैं।

**Copilot Studio में (पूर्वावलोकन)**, harness मानक harness का एक विकल्प है। बातचीत के स्पष्ट विषय लिखने के बजाय, एजेंट का वर्णन सामान्य भाषा में करें। प्रॉम्प्ट टूल की जगह कौशल लेते हैं, विषयों की जगह hooks आते हैं और code interpreter अंतर्निहित होता है। मेमोरी (पूर्वावलोकन) पिछली बातचीतों से संदर्भ जोड़ती है; अंतर्निहित मेमोरी अवधारणाओं के लिए देखें [पाठ 13](../13-agent-memory/README.md) । इन एजेंटों को बनाना, परखना, मूल्यांकन करना और उनका उपयोग करना, उपयोग-आधारित बिलिंग के ज़रिए Copilot Credits खर्च कर सकता है।

इसे चुनने से पहले पूर्वावलोकन की सीमाएँ जाँच लें। Foundry में, एजेंट बनाते समय ही harness चुनें; आप किसी मौजूदा एजेंट को बदल नहीं सकते और अपना मॉडल लाने की सुविधा समर्थित नहीं है। Copilot Studio में भी इसे बनाते समय चुनना होता है, लेकिन मौजूदा दस्तावेज़ मानक-harness एजेंट से harness-संचालित एजेंट बनाने का समर्थन करते हैं; वापस बदलना समर्थित नहीं है। यह न मानें कि दोनों प्लेटफ़ॉर्म में माइग्रेशन के विकल्प एक जैसे हैं। Microsoft प्रोडक्शन वर्कलोड के लिए Foundry harness पूर्वावलोकन की अनुशंसा नहीं करता।

### मुझे कौन-सा चुनना चाहिए?

> Q: मेरा एजेंट Teams या Outlook में है और मैं चाहता हूँ कि Microsoft सब कुछ चलाए।
>
> A: Microsoft 365 Copilot के इंजन का उपयोग करने वाला घोषणात्मक एजेंट चुनें।

> Q: मुझे Azure में सबसे तेज़, नियंत्रित एजेंट चाहिए।
>
> A: Foundry प्रॉम्प्ट एजेंट से शुरुआत करें।

> Q: मेरे प्रॉम्प्ट एजेंट को फ़ाइलों, टूल और कौशल पर बहु-चरणीय काम करना है और पूर्वावलोकन स्वीकार्य है।
>
> A: Microsoft Copilot harness वाले प्रॉम्प्ट एजेंट पर विचार करें (पूर्वावलोकन).

> Q: मुझे अपना फ़्रेमवर्क, स्थिति, मिडलवेयर या बहु-एजेंट ऑर्केस्ट्रेशन चाहिए।
>
> A: Foundry होस्टेड एजेंट चुनें।

> Q: मुझे अपने मॉडल और ऑर्केस्ट्रेशन चाहिए, लेकिन उपयोगकर्ता एजेंट से Microsoft 365 Copilot में मिलते हैं।
>
> A: कस्टम इंजन एजेंट चुनें।

सामान्य नियम: **Microsoft से दिमाग चलवाना चाहते हैं? घोषणात्मक या प्रॉम्प्ट एजेंट। दिमाग का नियंत्रण खुद चाहिए? कस्टम इंजन या होस्टेड एजेंट.** यहाँ, “दिमाग” का अर्थ ऑर्केस्ट्रेशन है, सिर्फ़ मॉडल चुनना नहीं।

### ज्ञान की जाँच

**1. क्या Microsoft Copilot harness एजेंट का नया प्रकार है?**

<details>
<summary>उत्तर</summary>

नहीं। यह रनटाइम का विकल्प है; Foundry प्रॉम्प्ट एजेंट, प्रॉम्प्ट एजेंट ही रहता है।
</details>

**2. कौन-सा Foundry एजेंट प्रकार Microsoft Agent Framework कोड तैनात करता है?**

<details>
<summary>उत्तर</summary>

होस्टेड एजेंट।
</details>

**3. कौन-सा Microsoft 365 एजेंट प्रकार Copilot के अपने ऑर्केस्ट्रेटर का उपयोग करता है?**

<details>
<summary>उत्तर</summary>

घोषणात्मक एजेंट।
</details>

## क्या मैं अपने मौजूदा Azure इकोसिस्टम टूल सीधे एकीकृत कर सकता हूँ, या मुझे अलग समाधान चाहिए?

जवाब है हाँ—आप अपने मौजूदा Azure इकोसिस्टम टूल सीधे, खास तौर पर Microsoft Foundry Agent Service के साथ एकीकृत कर सकते हैं, क्योंकि इसे अन्य Azure सेवाओं के साथ सहजता से काम करने के लिए बनाया गया है। उदाहरण के लिए, आप Bing, Azure AI Search और Azure Functions को एकीकृत कर सकते हैं। Microsoft Foundry के साथ भी इसका गहरा एकीकरण है।

Microsoft Agent Framework, Azure सेवाओं के साथ इनके ज़रिए भी एकीकृत होता है `FoundryChatClient` और Azure identity, जिससे आप अपने एजेंट टूल से सीधे Azure सेवाओं को कॉल कर सकते हैं।

## नमूना कोड

Foundry notebook के लिए, पूरा करें [पाठ्यक्रम का सेटअप और साइन-इन जाँच](../00-course-setup/README.md#verify-your-setup)। अलग Azure OpenAI notebook सीधे किसी मॉडल को कॉल करता है; वहाँ सफलतापूर्वक चलने से आपके Foundry प्रोजेक्ट की पहुँच की जाँच नहीं होती।

- पोर्टल अभ्यास: [Microsoft Foundry में एजेंट बनाएँ](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot harness के साथ Foundry प्रॉम्प्ट एजेंट बनाएँ और चलाएँ (पूर्वावलोकन)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [होस्टेड Agent Framework एजेंट तैनात करें](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI Agent Frameworks के बारे में और सवाल हैं?

जुड़ें [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) अन्य शिक्षार्थियों से मिलने, कार्यालय समय में शामिल होने और अपने AI एजेंटों से जुड़े सवालों के जवाब पाने के लिए।

## संदर्भ

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework का अवलोकन</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot के घोषणात्मक और कस्टम इंजन एजेंटों की तुलना करें</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service का अवलोकन</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry में प्रॉम्प्ट एजेंट</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">होस्टेड एजेंट तैनात करें</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework होस्टेड-एजेंट नमूना</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">प्रॉम्प्ट एजेंटों के साथ Microsoft Copilot harness का उपयोग करें (पूर्वावलोकन)</a>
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