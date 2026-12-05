[![AI एजेंट फ्रेमवर्क का अन्वेषण](../../../translated_images/hi/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(इस पाठ का वीडियो देखने के लिए ऊपर चित्र पर क्लिक करें)_

# AI एजेंट फ्रेमवर्क का अन्वेषण करें

AI एजेंट फ्रेमवर्क सॉफ़्टवेयर प्लेटफ़ॉर्म हैं जो AI एजेंट्स के निर्माण, तैनाती और प्रबंधन को सरल बनाने के लिए डिज़ाइन किए गए हैं। ये फ्रेमवर्क डेवलपर्स को पूर्व-निर्मित घटक, अमूर्तताएँ, और उपकरण प्रदान करते हैं जो जटिल AI सिस्टम के विकास को सहज बनाते हैं।

ये फ्रेमवर्क डेवलपर्स को उनके अनुप्रयोगों के अद्वितीय पहलुओं पर ध्यान केंद्रित करने में सहायता करते हैं, सामान्य समस्याओं के लिए मानकीकृत दृष्टिकोण प्रदान करते हुए। ये AI सिस्टम के निर्माण में स्केलेबिलिटी, पहुँचनीयता, और दक्षता को बढ़ाते हैं।

## परिचय

इस पाठ में निम्न विषय शामिल होंगे:

- AI एजेंट फ्रेमवर्क क्या हैं और वे डेवलपर्स को क्या हासिल करने में सक्षम बनाते हैं?
- टीमें अपने एजेंट की क्षमताओं को जल्दी प्रोटोटाइप, पुनरावृत्त और सुधारने के लिए इनका उपयोग कैसे कर सकती हैं?
- Microsoft द्वारा बनाई गई फ्रेमवर्क और टूल्स में क्या अंतर हैं (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> और <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- क्या मैं अपने मौजूदा Azure पारिस्थितिकी तंत्र के टूल सीधे एकीकृत कर सकता हूँ, या मुझे स्वतंत्र समाधान की आवश्यकता है?
- Microsoft Foundry Agent Service क्या है और यह मेरी कैसे सहायता कर रहा है?
- कौन से Microsoft एजेंट प्रकार आपकी आवश्यकताओं के अनुकूल हैं, और Microsoft Copilot harness (पूर्वावलोकन) रनटाइम को कैसे बदलता है?

## सीखने के लक्ष्य

इस पाठ का उद्देश्य आपको निम्न समझने में मदद करना है:

- AI विकास में AI एजेंट फ्रेमवर्क की भूमिका।
- बुद्धिमान एजेंट बनाने के लिए AI एजेंट फ्रेमवर्क का लाभ उठाना।
- AI एजेंट फ्रेमवर्क द्वारा सक्षम प्रमुख क्षमताएँ।
- Microsoft Agent Framework और Microsoft Foundry Agent Service के बीच अंतर।
- Microsoft एजेंट प्रकारों का चयन कैसे करें – कौन ऑर्केस्ट्रेशन और रनटाइम नियंत्रित करता है, और Microsoft Copilot harness (पूर्वावलोकन) से एक एजेंट प्रकार को अलग कैसे करें।

## AI एजेंट फ्रेमवर्क क्या हैं और वे डेवलपर्स को क्या करने देते हैं?

पारंपरिक AI फ्रेमवर्क आपकी एप्लिकेशन में AI एकीकृत करने और इन्हें बेहतर बनाने में निम्नलिखित तरीकों से मदद कर सकते हैं:

- **व्यक्तिकरण**: AI उपयोगकर्ता के व्यवहार और पसंद का विश्लेषण कर व्यक्तिगत सिफारिशें, सामग्री, और अनुभव प्रदान कर सकता है।
उदाहरण: Netflix जैसे स्ट्रीमिंग सेवाएं AI का उपयोग करके देखने के इतिहास के आधार पर फिल्में और शो सुझाते हैं, जिससे उपयोगकर्ता की भागीदारी और संतुष्टि बढ़ती है।
- **स्वचालन और दक्षता**: AI दोहराव वाले कार्यों को स्वचालित कर सकता है, वर्कफ़्लोज़ को सुव्यवस्थित कर सकता है, और परिचालन दक्षता में सुधार कर सकता है।
उदाहरण: ग्राहक सेवा ऐप्स AI-समर्थित चैटबॉट्स का उपयोग सामान्य पूछताछ संभालने के लिए करते हैं, जिससे प्रतिक्रिया समय कम होता है और जटिल मुद्दों के लिए मानव एजेंट उपलब्ध रहते हैं।
- **संपूर्ण उपयोगकर्ता अनुभव में सुधार**: AI बुद्धिमान सुविधाएं प्रदान कर उपयोगकर्ता अनुभव को बेहतर बनाता है, जैसे कि वॉइस रिकग्निशन, प्राकृतिक भाषा संसाधन, और पूर्वानुमानित टेक्स्ट।
उदाहरण: सिरी और Google असिस्टेंट जैसे वर्चुअल असिस्टेंट AI का उपयोग करते हैं ताकि वे वॉइस कमांड्स को समझ सकें और उत्तर दे सकें, जिससे उपयोगकर्ताओं के लिए अपने उपकरणों के साथ संपर्क आसान हो जाता है।

### ये सब तो बढ़िया है, तो फिर हमें AI एजेंट फ्रेमवर्क की ज़रूरत क्यों है?

AI एजेंट फ्रेमवर्क केवल AI फ्रेमवर्क से कुछ अधिक हैं। इन्हें इस प्रकार डिज़ाइन किया गया है कि वे बुद्धिमान एजेंटों का सृजन सक्षम करें, जो उपयोगकर्ताओं, अन्य एजेंटों, और पर्यावरण के साथ बातचीत कर विशिष्ट लक्ष्यों को प्राप्त कर सकें। ये एजेंट स्वायत्त व्यवहार प्रदर्शित कर सकते हैं, निर्णय ले सकते हैं, और बदलती परिस्थितियों के अनुसार अनुकूलित हो सकते हैं। आइए AI एजेंट फ्रेमवर्क द्वारा सक्षम कुछ प्रमुख क्षमताओं पर नज़र डालें:

- **एजेंट सहयोग और समन्वय**: कई AI एजेंटों का निर्माण सक्षम करें जो मिलकर काम कर सकें, संवाद कर सकें, और जटिल कार्यों को हल करने के लिए समन्वय कर सकें।
- **कार्यक्षेत्र स्वचालन और प्रबंधन**: बहु-चरण वर्कफ़्लोज़, कार्य वितरण, और एजेंटों के बीच गतिशील कार्य प्रबंधन के लिए तंत्र प्रदान करें।
- **प्रसंगात्मक समझ और अनुकूलन**: एजेंटों को संदर्भ समझने, बदलते वातावरण के अनुसार ढलने, और वास्तविक समय की जानकारी के आधार पर निर्णय लेने में सक्षम बनाएं।

सारांश में, एजेंट आपको अधिक करने देते हैं, स्वचालन को अगले स्तर पर ले जाते हैं, और अधिक बुद्धिमान सिस्टम बनाते हैं जो अपने वातावरण से सीख और अनुकूलित हो सकते हैं।

## एजेंट की क्षमताओं को जल्दी प्रोटोटाइप, पुनरावृत्त, और सुधारने का तरीका?

यह एक तीव्र गति वाला क्षेत्र है, लेकिन अधिकांश AI एजेंट फ्रेमवर्क में ऐसी कुछ सामान्य विशेषताएँ होती हैं जो आपको तेजी से प्रोटोटाइप बनाने और पुनरावृत्त करने में सहायता कर सकती हैं, जैसे मॉड्यूलर घटक, सहयोगात्मक टूल, और वास्तविक समय शिक्षा। आइए इनपर विस्तार से चर्चा करें:

- **मॉड्यूलर घटकों का उपयोग करें**: AI SDK पूर्व-निर्मित घटक जैसे AI और मेमोरी कनेक्टर, प्राकृतिक भाषा या कोड प्लगइन्स का उपयोग करके फ़ंक्शन कॉल, प्रॉम्प्ट टेम्पलेट्स, और अधिक प्रदान करता है।
- **सहयोगात्मक टूल का लाभ उठाएं**: विशिष्ट भूमिकाओं और कार्यों वाले एजेंट डिज़ाइन करें, जिससे वे सहयोगात्मक वर्कफ़्लोज़ का परीक्षण और परिष्कृत कर सकें।
- **वास्तविक समय में सीखें**: ऐसे फीडबैक लूप लागू करें जहाँ एजेंट बातचीत से सीखें और अपनी व्यवहार को गतिशील रूप से समायोजित करें।

### मॉड्यूलर घटकों का उपयोग करें

Microsoft Agent Framework जैसे SDK पूर्व-निर्मित घटक जैसे AI कनेक्टर, टूल परिभाषाएँ, और एजेंट प्रबंधन प्रदान करते हैं।

**टीमें इनका उपयोग कैसे कर सकती हैं**: टीमें तेजी से इन घटकों को जोड़कर बिना शुरुआत से निर्माण किए एक कार्यात्मक प्रोटोटाइप बना सकती हैं, जिससे तेज़ प्रयोग और पुनरावृत्ति संभव होती है।

**व्यावहारिक उपयोग**: आप उपयोगकर्ता इनपुट से जानकारी निकालने के लिए एक पूर्व-निर्मित पार्सर, डाटा संग्रह और पुनः प्राप्ति के लिए मेमोरी मॉड्यूल, और उपयोगकर्ताओं के साथ संवाद के लिए प्रॉम्प्ट जनरेटर का उपयोग कर सकते हैं, बिना इन घटकों को स्वयं बनाएं।

**उदाहरण कोड**। आइए Microsoft Agent Framework के साथ `FoundryChatClient` का उपयोग करके देखें कि मॉडल उपयोगकर्ता इनपुट पर टूल कॉलिंग के साथ कैसे प्रतिक्रिया देता है:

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

इस उदाहरण से आप देख सकते हैं कि आप कैसे पूर्व-निर्मित पार्सर का उपयोग कर उपयोगकर्ता इनपुट से महत्वपूर्ण जानकारी जैसे उड़ान बुकिंग के मूल स्थान, गंतव्य, और तिथि निकाल सकते हैं। यह मॉड्यूलर तरीका उच्च स्तरीय लॉजिक पर ध्यान केंद्रित करने देता है।

### सहयोगात्मक टूल का लाभ उठाएं

Microsoft Agent Framework जैसे फ्रेमवर्क्स कई एजेंटों के साथ सहयोग करना सक्षम बनाते हैं।

**टीमें इनका उपयोग कैसे करें**: टीमें विशिष्ट भूमिकाओं और कार्यों वाले एजेंट डिज़ाइन कर सकती हैं, जो सहयोगात्मक वर्कफ़्लोज़ का परीक्षण और सुधार कर सकें, और कुल सिस्टम दक्षता बढ़ा सकें।

**व्यावहारिक उपयोग**: आप एजेंटों की एक टीम बना सकते हैं जहाँ प्रत्येक एजेंट का विशेष कार्य होता है, जैसे डाटा पुनः प्राप्ति, विश्लेषण, या निर्णय लेना। ये एजेंट संवाद कर सकते हैं और सूचना साझा कर सकते हैं ताकि उपयोगकर्ता प्रश्न का उत्तर दे सकें या कार्य पूरा कर सकें।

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

पिछले कोड में आप देख सकते हैं कि एक कार्य कैसे बनाया गया है जिसमें कई एजेंट मिलकर डेटा का विश्लेषण करते हैं। हर एजेंट एक विशिष्ट कार्य करता है, और कार्य एजेंटों के समन्वय के द्वारा निष्पादित किया जाता है ताकि वांछित परिणाम प्राप्त हो। विशेषीकृत भूमिकाओं वाले एजेंट बनाकर आप कार्य की दक्षता और प्रदर्शन बढ़ा सकते हैं।

### वास्तविक समय में सीखें

उन्नत फ्रेमवर्क वास्तविक समय संदर्भ समझ और अनुकूलन के लिए क्षमताएं प्रदान करते हैं।

**टीमें इनका उपयोग कैसे करें**: टीमें फीडबैक लूप्स लागू कर सकती हैं जहाँ एजेंट बातचीत से सीखते हैं और अपनी व्यवहार को गतिशील रूप से समायोजित करते हैं, जिससे निरंतर सुधार और क्षमता में विकास होता है।

**व्यावहारिक उपयोग**: एजेंट उपयोगकर्ता प्रतिक्रिया, पर्यावरणीय डेटा, और कार्य परिणामों का विश्लेषण कर अपनी ज्ञान आधार को अपडेट कर सकते हैं, निर्णय लेने के एल्गोरिदम समायोजित कर सकते हैं, और समय के साथ प्रदर्शन में सुधार कर सकते हैं। यह पुनरावृत्त सीखने की प्रक्रिया एजेंटों को बदलती परिस्थितियों और उपयोगकर्ता प्राथमिकताओं के अनुरूप बनाने में सक्षम बनाती है, जिससे समग्र सिस्टम की प्रभावशीलता बढ़ती है।

## Microsoft Agent Framework और Microsoft Foundry Agent Service में क्या अंतर हैं?

इन दृष्टिकोणों की तुलना करने के कई तरीके हैं, लेकिन आइए उनके डिज़ाइन, क्षमताओं, और लक्षित उपयोग मामलों की प्रमुख अंतरों को देखें:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework AI एजेंट निर्माण के लिए एक सुव्यवस्थित SDK प्रदान करता है जो `FoundryChatClient` का उपयोग करता है। यह डेवलपर्स को एजेंट बनाने की अनुमति देता है जो Azure OpenAI मॉडल का लाभ उठाते हैं, जिनमें टूल कॉलिंग, संवाद प्रबंधन, और Azure आइडेंटिटी के माध्यम से एंटरप्राइस-ग्रेड सुरक्षा होती है।

**उपयोग के मामले**: टूल उपयोग, बहु-चरण वर्कफ़्लोज़, और एंटरप्राइज इंटीग्रेशन परिदृश्यों के साथ उत्पादन-तैयार AI एजेंट बनाना।

Microsoft Agent Framework के कुछ महत्वपूर्ण मूलभूत अवधारणाएँ:

- **एजेंट्स**. एक एजेंट `FoundryChatClient` के माध्यम से बनाया जाता है और नाम, निर्देश, और टूल्स के साथ विन्यस्त होता है। एजेंट कर सकता है:
  - **उपयोगकर्ता संदेशों को संसाधित करना** और Azure OpenAI मॉडल का उपयोग करके प्रतिक्रियाएँ उत्पन्न करना।
  - **टूल्स को कॉल करना** बातचीत के संदर्भ के आधार पर स्वचालित रूप से।
  - **कई इंटरैक्शन के दौरान वार्तालाप स्थिति बनाए रखना**।

  यहाँ एक कोड स्निपेट है जो दिखाता है कि एजेंट कैसे बनाया जाता है:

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

- **टूल्स**. फ्रेमवर्क ऐसे टूल्स को परिभाषित करने का समर्थन करता है जो Python फ़ंक्शन के रूप में एजेंट द्वारा स्वचालित रूप से कॉल किए जा सकते हैं। टूल्स एजेंट बनाने के समय पंजीकृत किए जाते हैं:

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

- **मल्टी-एजेंट समन्वय**. आप विभिन्न विशेषज्ञताओं वाले कई एजेंट बना सकते हैं और उनके कार्यों का समन्वय कर सकते हैं:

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

- **Azure आइडेंटिटी एकीकरण**. फ्रेमवर्क सुरक्षित, बिना कुंजी वाले प्रमाणीकरण के लिए `AzureCliCredential` (या `DefaultAzureCredential`) का उपयोग करता है, जिससे API कुंजियों का प्रबंधन आवश्यक नहीं रहता।

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (पूर्व में Azure AI Agent Service) एजेंटों के निर्माण, तैनाती, और स्केलिंग के लिए एक प्रबंधित प्लेटफ़ॉर्म है। यह प्रॉम्प्ट एजेंट, वॉइस-आधारित प्रॉम्प्ट एजेंट, और होस्टेड एजेंट का समर्थन करता है, Microsoft Foundry से समर्थित मॉडलों और टूल्स के साथ।

Foundry आइडेंटिटी, स्केलिंग, और ऑब्ज़र्वेबिलिटी प्रदान करता है। आपका चुना गया एजेंट प्रकार निर्धारित करता है कि Foundry ऑर्केस्ट्रेशन प्रबंधित करता है या आप अपना एजेंट कोड चलाते हैं।

यह कोर्स Microsoft Agent Framework का उपयोग Foundry Agent Service V2 के साथ करता है। जब आप Foundry-प्रबंधित होस्टिंग चाहते हैं तो अपना फ्रेमवर्क कोड होस्टेड एजेंट के रूप में तैनात करें।

पूर्वावलोकन स्थिति क्षमता पर निर्भर करती है। Microsoft Copilot harness (पूर्वावलोकन) एक वैकल्पिक रनटाइम है, न कि पूरे सेवा की स्थिति।

नीचे दी गई SDK स्निपेट्स और थ्रेड/रन अवधारणाएँ पुराने Agent Service API को प्रदर्शित करती हैं, न कि पाठ्यक्रम के V2 Responses API स्टैक को। इसके लिए लिंक किए गए [वर्तमान प्रॉम्प्ट-एजेंट दस्तावेज़ीकरण](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) का उपयोग करें। पुराने उदाहरण में एक उपयोगकर्ता-परिभाषित टूल के साथ एजेंट बनाया गया है:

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

### मूलभूत अवधारणाएँ

Microsoft Foundry Agent Service में निम्नलिखित मूल अवधारणाएँ हैं:

- **एजेंट**. Microsoft Foundry Agent Service Microsoft Foundry के साथ एकीकृत होता है। Microsoft Foundry में, एक AI एजेंट एक "स्मार्ट" माइक्रोसर्विस की तरह कार्य करता है जिसका उपयोग प्रश्नों का उत्तर देने (RAG), क्रियाकलाप करने, या कार्यप्रवाहों को पूरी तरह से स्वचालित करने के लिए किया जाता है। यह जेनरेटीव AI मॉडल की शक्ति को टूल्स के साथ संयोजित करके वास्तविक दुनिया के डेटा स्रोतों तक पहुँच और इंटरैक्शन की अनुमति देता है। यहां एक एजेंट का उदाहरण है:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    इस उदाहरण में, एक एजेंट बनता है जिसका मॉडल `gpt-5-mini`, नाम `my-agent`, और निर्देश `You are helpful agent` हैं। एजेंट कोड व्याख्या कार्य करने के लिए टूल्स और संसाधनों से लैस है।

- **थ्रेड और संदेश**. थ्रेड एक और महत्वपूर्ण अवधारणा है। यह एजेंट और उपयोगकर्ता के बीच वार्तालाप या इंटरैक्शन को प्रदर्शित करता है। थ्रेड्स वार्तालाप की प्रगति को ट्रैक करने, संदर्भ जानकारी संग्रहित करने, और इंटरैक्शन की स्थिति को प्रबंधित करने के लिए उपयोग किए जाते हैं। यहाँ एक थ्रेड का उदाहरण है:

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

    पिछले कोड में, एक थ्रेड बनाया गया। उसके बाद, थ्रेड को संदेश भेजा गया। `create_and_process_run` कॉल करके, एजेंट से थ्रेड पर कार्य करने को कहा गया। अंत में, संदेशों को प्राप्त कर लॉग किया गया ताकि एजेंट की प्रतिक्रिया देखी जा सके। ये संदेश उपयोगकर्ता और एजेंट के बीच बातचीत की प्रगति को संकेत देते हैं। यह समझना भी महत्वपूर्ण है कि संदेश विभिन्न प्रकार के हो सकते हैं जैसे टेक्स्ट, छवि, या फ़ाइल, जो एजेंट के काम का परिणाम होता है। डेवलपर के रूप में आप इस जानकारी का उपयोग प्रतिक्रिया को आगे संसाधित करने या उपयोगकर्ता को प्रस्तुत करने के लिए कर सकते हैं।

- **Microsoft Agent Framework के साथ एकीकरण**. Microsoft Foundry Agent Service Microsoft Agent Framework के साथ निर्बाध रूप से काम करता है, जिसका अर्थ है कि आप `FoundryChatClient` का उपयोग करके एजेंट बना सकते हैं और उन्हें उत्पादन परिदृश्यों के लिए Agent Service के माध्यम से तैनात कर सकते हैं।

**उपयोग के मामले**: Microsoft Foundry Agent Service उन एंटरप्राइज अनुप्रयोगों के लिए डिज़ाइन किया गया है जिन्हें सुरक्षित, स्केलेबल, और लचीले AI एजेंट तैनाती की आवश्यकता होती है।

## इन तरीकों के बीच क्या अंतर है?
 
यह लगता है कि कुछ अतिव्याप्ति है, लेकिन उनके डिज़ाइन, क्षमताओं, और लक्षित उपयोग मामलों के संदर्भ में कुछ महत्वपूर्ण अंतर हैं:
 
- **Microsoft Agent Framework (MAF)**: AI एजेंट बनाने के लिए एक उत्पादन-तैयार SDK है। यह टूल कॉलिंग, संवाद प्रबंधन, और Azure पहचान एकीकरण के साथ एजेंट बनाने के लिए एक सुव्यवस्थित API प्रदान करता है।
- **Microsoft Foundry Agent Service**: Microsoft Foundry में एजेंटों के लिए एक प्लेटफ़ॉर्म और तैनाती सेवा है। यह Azure OpenAI, Azure AI Search, Bing Search, और कोड निष्पादन जैसी सेवाओं से अंतर्निहित कनेक्टिविटी प्रदान करता है।
 
अभी भी तय नहीं कर पाए कि किसे चुनना है?

### उपयोग के मामले
 
आइए कुछ सामान्य उपयोग मामलों के माध्यम से आपको मदद करने की कोशिश करते हैं:
 
> प्रश्न: मैं उत्पादन AI एजेंट अनुप्रयोग बना रहा हूँ और जल्दी शुरू करना चाहता हूँ
>

>उत्तर: Microsoft Agent Framework एक अच्छा विकल्प है। यह `FoundryChatClient` के माध्यम से सरल, Python-सदृश API प्रदान करता है जो आपको केवल कुछ पंक्तियों में टूल्स और निर्देशों के साथ एजेंट परिभाषित करने देता है।

>प्रश्न: मुझे Azure इंटीग्रेशन जैसे Search और कोड निष्पादन के साथ एंटरप्राइज-ग्रेड तैनाती चाहिए
>
>उत्तर: Microsoft Foundry Agent Service सबसे उपयुक्त है। यह एक प्लेटफ़ॉर्म सेवा है जो कई मॉडलों, Azure AI Search, Bing Search और Azure Functions के लिए अंतर्निहित क्षमताएं प्रदान करती है। Foundry Portal में अपने एजेंट बनाना और उन्हें पैमाने पर तैनात करना आसान बनाता है।
 
> प्रश्न: मैं अभी भी भ्रमित हूँ, मुझे बस एक विकल्प दीजिए
>
>उत्तर: Microsoft Agent Framework के साथ अपने एजेंट बनाना शुरू करें, और जब आपको उत्पादन में तैनाती और स्केलिंग करनी हो तब Microsoft Foundry Agent Service का उपयोग करें। यह तरीका आपको एजेंट लॉजिक पर तेजी से पुनरावृत्ति करने देता है जबकि एंटरप्राइज तैनाती के लिए स्पष्ट मार्ग प्रदान करता है।
 
आइए एक तालिका में प्रमुख अंतरों का सारांश प्रस्तुत करें:

| फ्रेमवर्क | फोकस | मूल अवधारणाएँ | उपयोग के मामले |
| --- | --- | --- | --- | 
| Microsoft Agent Framework | उपकरण कॉलिंग के साथ सुव्यवस्थित एजेंट SDK | एजेंट्स, उपकरण, Azure पहचान | AI एजेंट्स बनाना, उपकरण उपयोग, बहु-चरण कार्यप्रवाह |
| Microsoft Foundry Agent Service | लचीले मॉडल, उद्यम सुरक्षा, कोड जनरेशन, उपकरण कॉलिंग | माड्यूलरिटी, सहयोग, प्रक्रिया समन्वयन | सुरक्षित, स्केलेबल और लचीला AI एजेंट परिनियोजन |

## माइक्रोसॉफ्ट एजेंट प्रकारों पर एक नजर

माइक्रोसॉफ्ट एजेंट्स को प्लेटफ़ॉर्म के आधार पर वर्गीकृत करता है, इसलिए एक ही शब्द अलग-अलग विकल्पों का वर्णन कर सकता है। एक प्रश्न से शुरू करें: **ओर्केस्ट्रेशन और रनटाइम किसके पास है — माइक्रोसॉफ्ट या आपके पास?** ओर्केस्ट्रेशन का मतलब है निर्णय लेना कि अगला क्या होगा: मॉडल कॉल करना, उपकरण उपयोग करना, या कार्य सौंपना। रनटाइम वह वातावरण है जो उन चरणों को निष्पादित करता है।

उस प्रश्न को लेसन 01 के व्यवहार-आधारित एजेंट प्रकारों से अलग रखें। एक लक्ष्य-आधारित यात्रा सहायक कई विभिन्न माइक्रोसॉफ्ट प्लेटफ़ॉर्म का उपयोग कर सकता है। यहां, आप यह चुन रहे हैं कि इसे कैसे बनाना और चलाना है, न कि इसके लक्ष्य को बदलना है। पहले तय करें कि एजेंट के निष्पादन का कितना भाग आपको नियंत्रित करना है, फिर प्लेटफ़ॉर्म विकल्पों की तुलना करें।

### Microsoft 365 Copilot

यदि आपके उपयोगकर्ता Microsoft 365 Copilot में काम करते हैं, तो Copilot के अपने इंजन का विस्तार करने और अपने स्वयं के इंजन वाले एजेंट को जोड़ने के बीच चुनें। दोनों तरीके लोगों के काम करने के स्थान पर एजेंट रख सकते हैं; महत्वपूर्ण अंतर यह है कि इसके मॉडल और ऑर्केस्ट्रेशन कौन नियंत्रित करता है।

| प्रकार | यह क्या है | इसे कौन चलाता है | इसके साथ बनाएं |
| --- | --- | --- | --- |
| घोषणा-आधारित एजेंट | आपके निर्देश, ज्ञान, और क्रियाओं को Copilot के ऑर्केस्ट्रेटर और मॉडल में जोड़ता है। यह Microsoft 365 सुरक्षा, अनुपालन, और उत्तरदायी AI आवश्यकताओं का inherits करता है। | माइक्रोसॉफ्ट Microsoft 365 में इंजन चलाता है। कोई अतिरिक्त एजेंट होस्टिंग नहीं। | Agent Builder या Copilot Studio; समर्थित प्रो-कोड परिदृश्यों के लिए वर्तमान सिफारिश Work IQ Dev Tools है। |
| कस्टम इंजन एजेंट | जटिल, स्वायत्त, या एजेंट-से-एजेंट परिदृश्यों के लिए मॉडल, ऑर्केस्ट्रेशन, ज्ञान, और कौशल चुनने देता है। | आपका चुना हुआ इंजन Copilot के अंतर्निहित ऑर्केस्ट्रेशन के बाहर चलता है। कस्टम समाधान Microsoft 365 के बाहर होस्टिंग की आवश्यकता है; Copilot Studio एक प्रबंधित विकल्प प्रदान करता है। | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework। |

केवल उस ऐप से चुनाव न करें जहां एजेंट दिखाई देता है। Teams या Outlook अनुभव अपने आप में घोषणा-आधारित एजेंट का मतलब नहीं है। यदि आपको उस अनुभव के पीछे अपने मॉडल और ऑर्केस्ट्रेशन की आवश्यकता है, तो कस्टम इंजन एजेंट पर विचार करें। कस्टम इंजन के साथ, आप यह सुनिश्चित करने के लिए भी ज़िम्मेदार हैं कि आपका समाधान इसकी सुरक्षा, अनुपालन, और जिम्मेदार AI आवश्यकताओं से मेल खाता है।

### Microsoft Foundry Agent Service

Azure में, Foundry Agent Service एक समान विकल्प प्रदान करता है — कॉन्फ़िगरेशन और कोड के बीच। निर्देश, मॉडल, और उपकरणों द्वारा बताया गया जबाव देने वाला एजेंट चुनें। जब आपका एप्लिकेशन फ्रेमवर्क और ऑर्केस्ट्रेशन प्रदान करता है तो एक होस्टेड एजेंट चुनें।

| प्रकार | यह क्या है | इसे कौन चलाता है | इसे कब चुनें |
| --- | --- | --- | --- |
| जबावदाता एजेंट | मॉडल, निर्देश, और उपकरणों का एक संस्करणयुक्त कॉन्फ़िगरेशन, जो Responses API के माध्यम से Invoke होता है। | Foundry ऑर्केस्ट्रेशन और रनटाइम चलाता है। | आप बिना ऑर्केस्ट्रेशन कोड तैनात किए सबसे तेज़ रास्ता चाहते हैं। |
| वॉइस-आधारित जबावदाता एजेंट | Voice Live द्वारा कनेक्टेड एक वास्तविक समय वॉइस एजेंट। | Foundry वॉइस ऑर्केस्ट्रेशन का प्रबंधन करता है। | आपको आवाज़ आधारित संपर्क चाहिए बिना वॉइस ऑर्केस्ट्रेशन होस्टिंग के। |
| होस्टेड एजेंट | आपका कोड और फ्रेमवर्क, जैसे Microsoft Agent Framework या LangGraph, कंटेनर में चलते हैं। | आप एजेंट लॉजिक के मालिक हैं; Foundry एंडपॉइंट, पहचान, स्केलिंग, और ऑब्ज़र्वेबिलिटी उपलब्ध कराता है। | आपको अपने स्वयं के फ्रेमवर्क, स्थिति, मिडलवेयर, या बहु-एजेंट ऑर्केस्ट्रेशन की आवश्यकता है। यह कोर्स के Agent Framework कोड के लिए परिनियोजन मार्ग है। |

Foundry को कॉल करने के लिए एक सहेजे हुए एजेंट की आवश्यकता नहीं है। यदि आपका एप्लिकेशन प्रत्येक अनुरोध पर मॉडल, निर्देश, और उपकरण प्रदान करता है, तो सीधे Responses API को कॉल करें। इस विकल्प को एक सहेजे हुए जबावदाता एजेंट से अलग रखें: एजेंट की परिभाषा आपके एप्लिकेशन में रहती है न कि संस्करणयुक्त Foundry एजेंट संसाधन में।

> [!NOTE]
> Foundry घोषणा-आधारित वर्कफ़्लो (पूर्वावलोकन) 1 दिसंबर 2026 को समाप्त हो गया। इसके बजाय Microsoft Agent Framework के साथ कोड-आधारित ऑर्केस्ट्रेशन का उपयोग करें। यह समाप्ति होस्टेड एजेंटों में कोड-आधारित ऑर्केस्ट्रेशन को प्रभावित नहीं करती। देखें [वर्कफ़्लो माइग्रेशन गाइडेंस](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code)।

### Microsoft Copilot harness — एक रनटाइम, नया एजेंट प्रकार नहीं

एक हार्नेस मॉडल के आसपास का इंजन होता है जो एजेंट लूप चलाता है। **Microsoft Copilot harness (पूर्वावलोकन)** रनटाइम पर अगला कदम तय करता है, उपकरण कॉल करता है, कौशल लागू करता है, सैंडबॉक्स में फ़ाइलों के साथ काम करता है, और सबएजेंट्स को कार्य सौंपता है। Microsoft वह लूप और सैंडबॉक्स चलाता है; आप ज्ञान, कौशल, और उपकरण प्रदान करते हैं।

**Foundry (सार्वजनिक पूर्वावलोकन)** में, जो 28 अक्टूबर 2026 को घोषित किया गया, हार्नेस जबावदाता एजेंटों के लिए एक वैकल्पिक रनटाइम है। आपका संसाधन तब भी एक जबावदाता एजेंट ही रहता है, और आप इसे अभी भी Responses API के माध्यम से Invoke करते हैं। इस रनटाइम का चयन आपके एजेंट को होस्टेड एजेंट नहीं बनाता।

यह अंतर्निहित फ़ाइल-सिस्टम, शेल, वेब-फेच, और सबएजेंट उपकरण, साथ ही समर्थित MCP उपकरण और `SKILL.md` के रूप में पैकेज किये गए पुन: उपयोग योग्य कौशल प्रदान करता है। प्रत्येक वार्तालाप को एक अलग सैंडबॉक्सड वर्कस्पेस मिलता है। इस विचार को [लेसन 12 में संदर्भ इंजीनियरिंग](../12-context-engineering/README.md) से जोड़ें: कौशल एजेंट को पुन: उपयोग योग्य प्रक्रियाएं और उसके कार्य के लिए सहायक संदर्भ देते हैं।

**Copilot Studio (पूर्वावलोकन)** में, हार्नेस मानक हार्नेस का एक विकल्प है। एजेंट का वर्णन प्राकृतिक भाषा में करें बजाय स्पष्ट वार्तालाप विषयों को बनाने के। कौशल, जबाव उपकरणों की जगह लेते हैं, हुक विषयों की जगह लेते हैं, और कोड इंटरप्रेटर अंतर्निर्मित है। मेमोरी (पूर्वावलोकन) पिछले इंटरैक्शन से संदर्भ जोड़ता है; बुनियादी मेमोरी अवधारणाओं के लिए [लेसन 13](../13-agent-memory/README.md) देखें। इन एजेंटों का निर्माण, परीक्षण, मूल्यांकन और उपयोग Copilot Credits के माध्यम से उपयोग-आधारित बिलिंग खपत कर सकता है।

इसे चुनने से पहले पूर्वावलोकन सीमाओं की जांच करें। Foundry में, हार्नेस केवल एजेंट बनाने के समय चुनें; आप मौजूदा एजेंट को स्विच नहीं कर सकते, और अपना मॉडल लाना समर्थित नहीं है। Copilot Studio में, आप इसे बनाने पर भी चुनते हैं, लेकिन वर्तमान डाक्यूमेंटेशन मानक हार्नेस एजेंट से हार्नेस-संचालित एजेंट बनाने को समर्थन देता है; वापस ट्रांसफर समर्थित नहीं है। यह न मानें कि दोनों प्लेटफ़ॉर्म के माइग्रेशन विकल्प समान हैं। माइक्रोसॉफ्ट Foundry हार्नेस पूर्वावलोकन को उत्पादन वर्कलोड के लिए सिफारिश नहीं करता।

### मुझे कौन सा चुनना चाहिए?

> प्रश्न: मेरा एजेंट Teams या Outlook में है, और मैं चाहता हूं कि माइक्रोसॉफ्ट सब कुछ चलाए।
>
> उत्तर: Microsoft 365 Copilot के इंजन का उपयोग करके एक घोषणा-आधारित एजेंट चुनें।

> प्रश्न: मैं Azure में सबसे तेज़ शासित एजेंट चाहता हूँ।
>
> उत्तर: Foundry जबावदाता एजेंट के साथ शुरू करें।

> प्रश्न: मेरी जबावदाता एजेंट को बहु-चरण फ़ाइल, उपकरण, और कौशल कार्य की जरूरत है, और पूर्वावलोकन ठीक है।
>
> उत्तर: Microsoft Copilot harness (पूर्वावलोकन) के साथ जबावदाता एजेंट पर विचार करें।

> प्रश्न: मुझे अपने स्वयं के फ्रेमवर्क, स्थिति, मिडलवेयर, या बहु-एजेंट ऑर्केस्ट्रेशन की आवश्यकता है।
>
> उत्तर: Foundry होस्टेड एजेंट चुनें।

> प्रश्न: मुझे अपने मॉडल और ऑर्केस्ट्रेशन की जरूरत है, लेकिन उपयोगकर्ता एजेंट से Microsoft 365 Copilot में मिलते हैं।
>
> उत्तर: कस्टम इंजन एजेंट चुनें।

नियम: **माइक्रोसॉफ्ट मस्तिष्क चलाए? घोषणा-आधारित या जबावदाता एजेंट। मस्तिष्क खुद संभालना है? कस्टम इंजन या होस्टेड एजेंट।** यहाँ, "मस्तिष्क" का मतलब ऑर्केस्ट्रेशन है, सिर्फ मॉडल चयन नहीं।

### ज्ञान परीक्षण

**1. क्या Microsoft Copilot harness नया एजेंट प्रकार है?**

<details>
<summary>उत्तर</summary>

नहीं। यह एक रनटाइम विकल्प है; Foundry जबावदाता एजेंट तब भी जबावदाता एजेंट रहता है।
</details>

**2. कौन सा Foundry एजेंट प्रकार Microsoft Agent Framework कोड तैनात करता है?**

<details>
<summary>उत्तर</summary>

एक होस्टेड एजेंट।
</details>

**3. कौन सा Microsoft 365 एजेंट प्रकार Copilot के अपने ऑर्केस्ट्रेटर का उपयोग करता है?**

<details>
<summary>उत्तर</summary>

एक घोषणा-आधारित एजेंट।
</details>

## क्या मैं अपने मौजूदा Azure इकोसिस्टम टूल्स को सीधे एकीकृत कर सकता हूं, या मुझे स्टैंडअलोन समाधान चाहिए?

उत्तर है हाँ, आप विशेष रूप से Microsoft Foundry Agent Service के साथ अपने मौजूदा Azure इकोसिस्टम टूल्स को सीधे एकीकृत कर सकते हैं, क्योंकि इसे अन्य Azure सेवाओं के साथ सहज रूप से काम करने के लिए बनाया गया है। उदाहरण के लिए, आप Bing, Azure AI Search, और Azure Functions को एकीकृत कर सकते हैं। Microsoft Foundry के साथ भी गहरा एकीकरण है।

Microsoft Agent Framework भी Azure सेवाओं के साथ `FoundryChatClient` और Azure पहचान के माध्यम से एकीकृत होता है, जिससे आप अपने एजेंट उपकरणों से Azure सेवाओं को सीधे कॉल कर सकते हैं।

## उदाहरण कोड

- पायथन: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- पायथन: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI एजेंट फ्रेमवर्क के बारे में और प्रश्न हैं?

अन्य शिक्षार्थियों से मिलने, ऑफिस आवर्स में भाग लेने और अपने AI एजेंट्स के प्रश्नों का उत्तर पाने के लिए [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) में शामिल हों।

## संदर्भ

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework का अवलोकन</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot declaração e कस्टम इंजन एजेंट की तुलना</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service का अवलोकन</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry में जबावदाता एजेंट</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">जबावदाता एजेंटों के साथ Microsoft Copilot हार्नेस का उपयोग (पूर्वावलोकन)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry में Microsoft Copilot हार्नेस घोषणा (28 अक्टूबर 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio में Microsoft Copilot हार्नेस (पूर्वावलोकन)</a>

## पिछला पाठ

[AI एजेंट्स और एजेंट उपयोग प्रकरणों का परिचय](../01-intro-to-ai-agents/README.md)

## अगला पाठ

[एजेंटिक डिजाइन पैटर्न को समझना](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->