[![AI एजेन्ट फ्रेमवर्कहरूको अन्वेषण](../../../translated_images/ne/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(यो पाठको भिडियो हेर्न माथिको छविमा क्लिक गर्नुहोस्)_

# AI एजेन्ट फ्रेमवर्कहरूको अन्वेषण गर्नुहोस्

AI एजेन्ट फ्रेमवर्कहरू AI एजेन्टहरूको सिर्जना, परिनियोजन र व्यवस्थापनलाई सरल बनाउन डिजाइन गरिएका सफ्टवेयर प्लेटफर्महरू हुन्। यी फ्रेमवर्कहरूले विकासकर्ताहरूलाई पूर्वनिर्मित कम्पोनेन्टहरू, अमूर्त तहहरू र उपकरणहरू प्रदान गर्छन्, जसले जटिल AI प्रणालीहरूको विकासलाई सुव्यवस्थित बनाउँछन्।

यी फ्रेमवर्कहरूले AI एजेन्ट विकासका साझा चुनौतीहरू समाधान गर्न मानकीकृत तरिकाहरू प्रदान गरेर विकासकर्ताहरूलाई आफ्ना अनुप्रयोगका विशिष्ट पक्षहरूमा ध्यान केन्द्रित गर्न मद्दत गर्छन्। तिनले AI प्रणालीहरू निर्माण गर्दा तिनको विस्तारयोग्यता, पहुँचयोग्यता र दक्षता बढाउँछन्।

## परिचय 

यस पाठमा यी विषयहरू समेटिनेछन्:

- AI एजेन्ट फ्रेमवर्कहरू के हुन् र तिनले विकासकर्ताहरूलाई के गर्न सक्षम बनाउँछन्?
- टोलीहरूले आफ्नो एजेन्टका क्षमताहरू द्रुत रूपमा प्रोटोटाइप बनाउन, पुनरावृत्ति गर्न र सुधार गर्न यी कसरी प्रयोग गर्न सक्छन्?
- Microsoft द्वारा सिर्जना गरिएका फ्रेमवर्क र उपकरणहरू (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> र <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>) बीच के भिन्नताहरू छन्?
- के म आफ्ना विद्यमान Azure इकोसिस्टमका उपकरणहरूलाई सिधै एकीकृत गर्न सक्छु, वा मलाई छुट्टै समाधानहरू चाहिन्छ?
- Microsoft Foundry Agent Service के हो र यसले मलाई कसरी मद्दत गर्छ?
- कुन Microsoft एजेन्ट प्रकारहरू तपाईंका आवश्यकतासँग मेल खान्छन्, र Microsoft Copilot harness (पूर्वावलोकन) ले रनटाइमलाई कसरी परिवर्तन गर्छ?

## सिकाइका लक्ष्यहरू

यस पाठका लक्ष्यहरू तपाईंलाई निम्न कुरा बुझ्न मद्दत गर्नु हुन्:

- AI विकासमा AI एजेन्ट फ्रेमवर्कहरूको भूमिका।
- बुद्धिमान एजेन्टहरू निर्माण गर्न AI एजेन्ट फ्रेमवर्कहरूको उपयोग कसरी गर्ने।
- AI एजेन्ट फ्रेमवर्कहरूले उपलब्ध गराउने प्रमुख क्षमताहरू।
- Microsoft Agent Framework र Microsoft Foundry Agent Service बीचका भिन्नताहरू।
- समन्वय र रनटाइमको स्वामित्व कसको हो भन्ने आधारमा Microsoft एजेन्ट प्रकारहरू कसरी छनोट गर्ने, र एजेन्ट प्रकारलाई Microsoft Copilot harness (पूर्वावलोकन) बाट कसरी छुट्याउने।

## AI एजेन्ट फ्रेमवर्कहरू के हुन् र तिनले विकासकर्ताहरूलाई के गर्न सक्षम बनाउँछन्?

परम्परागत AI फ्रेमवर्कहरूले तपाईंलाई आफ्ना एपहरूमा AI एकीकृत गर्न र तिनलाई निम्न तरिकाले अझ राम्रो बनाउन मद्दत गर्न सक्छन्:

- **व्यक्तिगतकरण**: AI ले प्रयोगकर्ताको व्यवहार र प्राथमिकताहरू विश्लेषण गरेर व्यक्तिगत सिफारिस, सामग्री र अनुभवहरू प्रदान गर्न सक्छ।
उदाहरण: Netflix जस्ता स्ट्रिमिङ सेवाहरूले हेर्ने इतिहासका आधारमा चलचित्र र कार्यक्रमहरू सुझाव दिन AI प्रयोग गर्छन्, जसले प्रयोगकर्ताको सहभागिता र सन्तुष्टि बढाउँछ।
- **स्वचालन र दक्षता**: AI ले दोहोरिने कामहरू स्वचालित गर्न, कार्यप्रवाहलाई सुव्यवस्थित बनाउन र सञ्चालन दक्षता सुधार्न सक्छ।
उदाहरण: ग्राहक सेवा एपहरूले सामान्य सोधपुछको जवाफ दिन AI-सञ्चालित च्याटबोटहरू प्रयोग गर्छन्, जसले प्रतिक्रिया समय घटाउँछ र मानव एजेन्टहरूलाई बढी जटिल समस्याहरूका लागि समय उपलब्ध गराउँछ।
- **उन्नत प्रयोगकर्ता अनुभव**: AI ले आवाज पहिचान, प्राकृतिक भाषा प्रशोधन र भविष्यवाणीमा आधारित पाठजस्ता बुद्धिमान सुविधाहरू प्रदान गरेर समग्र प्रयोगकर्ता अनुभव सुधार्न सक्छ।
उदाहरण: Siri र Google Assistant जस्ता भर्चुअल सहायकहरूले आवाज आदेशहरू बुझ्न र तिनको जवाफ दिन AI प्रयोग गर्छन्, जसले प्रयोगकर्ताहरूलाई आफ्ना उपकरणहरूसँग अन्तरक्रिया गर्न सजिलो बनाउँछ।

### यी सबै राम्रा सुनिन्छन्, त्यसो भए हामीलाई AI एजेन्ट फ्रेमवर्क किन चाहिन्छ?

AI एजेन्ट फ्रेमवर्कहरू सामान्य AI फ्रेमवर्कभन्दा बढी कुरा हुन्। तिनलाई विशिष्ट लक्ष्यहरू हासिल गर्न प्रयोगकर्ता, अन्य एजेन्ट र वातावरणसँग अन्तरक्रिया गर्न सक्ने बुद्धिमान एजेन्टहरू सिर्जना गर्न सक्षम बनाउने गरी डिजाइन गरिएको हो। यी एजेन्टहरूले स्वायत्त व्यवहार देखाउन, निर्णय लिन र बदलिँदो परिस्थितिअनुसार अनुकूल हुन सक्छन्। AI एजेन्ट फ्रेमवर्कहरूले उपलब्ध गराउने केही प्रमुख क्षमताहरू हेरौँ:

- **एजेन्ट सहकार्य र समन्वय**: जटिल कार्यहरू समाधान गर्न एकसाथ काम गर्न, सञ्चार गर्न र समन्वय गर्न सक्ने धेरै AI एजेन्टहरू सिर्जना गर्न सक्षम बनाउँछ।
- **कार्य स्वचालन र व्यवस्थापन**: बहु-चरणीय कार्यप्रवाह स्वचालित गर्ने, कार्यहरू प्रत्यायोजन गर्ने र एजेन्टहरूबीच कार्यहरू गतिशील रूपमा व्यवस्थापन गर्ने संयन्त्रहरू प्रदान गर्छ।
- **सन्दर्भगत बुझाइ र अनुकूलन**: एजेन्टहरूलाई सन्दर्भ बुझ्ने, बदलिँदो वातावरणमा अनुकूल हुने र वास्तविक समयको जानकारीका आधारमा निर्णय लिने क्षमता प्रदान गर्छ।

संक्षेपमा, एजेन्टहरूले तपाईंलाई अझ धेरै काम गर्न, स्वचालनलाई अर्को स्तरमा लैजान र आफ्नो वातावरणबाट अनुकूल हुन तथा सिक्न सक्ने अझ बुद्धिमान प्रणालीहरू सिर्जना गर्न मद्दत गर्छन्।

## एजेन्टका क्षमताहरूलाई द्रुत रूपमा प्रोटोटाइप, पुनरावृत्ति र सुधार कसरी गर्ने?

यो द्रुत रूपमा परिवर्तन भइरहेको क्षेत्र हो, तर अधिकांश AI एजेन्ट फ्रेमवर्कहरूमा साझा केही कुराहरू छन्, जसले तपाईंलाई छिटो प्रोटोटाइप बनाउन र पुनरावृत्ति गर्न मद्दत गर्न सक्छन्; ती हुन् मोड्युलर कम्पोनेन्टहरू, सहकार्यका उपकरणहरू र वास्तविक समयको सिकाइ। यीबारे विस्तृत रूपमा हेरौँ:

- **मोड्युलर कम्पोनेन्टहरू प्रयोग गर्नुहोस्**: AI SDK हरूले AI र Memory कनेक्टरहरू, प्राकृतिक भाषा वा कोड प्लगइनहरू प्रयोग गरेर गरिने function calling, prompt टेम्प्लेटहरू लगायतका पूर्वनिर्मित कम्पोनेन्टहरू उपलब्ध गराउँछन्।
- **सहकार्यका उपकरणहरूको उपयोग गर्नुहोस्**: विशिष्ट भूमिका र कार्यसहित एजेन्टहरू डिजाइन गर्नुहोस्, ताकि तिनले सहकार्यका कार्यप्रवाहहरू परीक्षण र परिष्कृत गर्न सकून्।
- **वास्तविक समयमा सिक्नुहोस्**: एजेन्टहरूले अन्तरक्रियाबाट सिक्ने र आफ्नो व्यवहार गतिशील रूपमा समायोजन गर्ने प्रतिक्रिया चक्रहरू लागू गर्नुहोस्।

### मोड्युलर कम्पोनेन्टहरू प्रयोग गर्नुहोस्

Microsoft Agent Framework जस्ता SDK हरूले AI कनेक्टरहरू, उपकरण परिभाषाहरू र एजेन्ट व्यवस्थापनजस्ता पूर्वनिर्मित कम्पोनेन्टहरू उपलब्ध गराउँछन्।

**टोलीहरूले यी कसरी प्रयोग गर्न सक्छन्**: टोलीहरूले सुरुदेखि सुरु नगरी कार्यशील प्रोटोटाइप बनाउन यी कम्पोनेन्टहरू छिटो जोड्न सक्छन्, जसले द्रुत प्रयोग र पुनरावृत्ति गर्न सम्भव बनाउँछ।

**व्यवहारमा यसले कसरी काम गर्छ**: प्रयोगकर्ताको इनपुटबाट जानकारी निकाल्न पूर्वनिर्मित पार्सर, डेटा भण्डारण र पुनःप्राप्त गर्न मेमोरी मोड्युल, र प्रयोगकर्ताहरूसँग अन्तरक्रिया गर्न prompt जनरेटर प्रयोग गर्न सक्नुहुन्छ; यी कम्पोनेन्टहरू सुरुदेखि निर्माण गर्नुपर्ने आवश्यकता हुँदैन।

**उदाहरण कोड**। उपकरण कल प्रयोग गरेर मोडेललाई प्रयोगकर्ताको इनपुटको जवाफ दिन लगाउन Microsoft Agent Framework लाई `FoundryChatClient` सँग कसरी प्रयोग गर्न सकिन्छ भन्ने उदाहरण हेरौँ:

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

यस उदाहरणबाट तपाईंले देख्न सक्नुहुन्छ कि उडान बुकिङ अनुरोधको प्रस्थानस्थल, गन्तव्य र मितिजस्ता प्रमुख जानकारी प्रयोगकर्ताको इनपुटबाट निकाल्न पूर्वनिर्मित पार्सरको उपयोग कसरी गर्न सकिन्छ। यो मोड्युलर तरिकाले तपाईंलाई उच्च-स्तरीय तर्कमा ध्यान केन्द्रित गर्न दिन्छ।

### सहकार्यका उपकरणहरूको उपयोग गर्नुहोस्

Microsoft Agent Framework जस्ता फ्रेमवर्कहरूले एकसाथ काम गर्न सक्ने धेरै एजेन्टहरू सिर्जना गर्न सहज बनाउँछन्।

**टोलीहरूले यी कसरी प्रयोग गर्न सक्छन्**: टोलीहरूले विशिष्ट भूमिका र कार्यसहित एजेन्टहरू डिजाइन गर्न सक्छन्, जसले उनीहरूलाई सहकार्यका कार्यप्रवाहहरू परीक्षण र परिष्कृत गर्न तथा समग्र प्रणालीको दक्षता सुधार्न सक्षम बनाउँछ।

**व्यवहारमा यसले कसरी काम गर्छ**: डेटा पुनःप्राप्ति, विश्लेषण वा निर्णय लिनेजस्ता विशेष कार्य भएको प्रत्येक एजेन्टसहित एजेन्टहरूको टोली बनाउन सक्नुहुन्छ। प्रयोगकर्ताको प्रश्नको जवाफ दिने वा कुनै कार्य पूरा गर्नेजस्तो साझा लक्ष्य हासिल गर्न यी एजेन्टहरूले सञ्चार गर्न र जानकारी साझा गर्न सक्छन्।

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

अघिल्लो कोडमा तपाईंले देख्नुभएको कुरा भनेको डेटा विश्लेषण गर्न धेरै एजेन्टहरू मिलेर काम गर्ने कार्य कसरी बनाउन सकिन्छ भन्ने हो। प्रत्येक एजेन्टले विशिष्ट कार्य गर्छ, र इच्छित नतिजा हासिल गर्न एजेन्टहरूलाई समन्वय गरेर कार्य सम्पन्न गरिन्छ। विशेष भूमिकासहित समर्पित एजेन्टहरू सिर्जना गरेर तपाईंले कार्यको दक्षता र कार्यसम्पादन सुधार्न सक्नुहुन्छ।

### वास्तविक समयमा सिक्नुहोस्

उन्नत फ्रेमवर्कहरूले वास्तविक समयको सन्दर्भगत बुझाइ र अनुकूलनका क्षमताहरू प्रदान गर्छन्।

**टोलीहरूले यी कसरी प्रयोग गर्न सक्छन्**: टोलीहरूले एजेन्टहरूले अन्तरक्रियाबाट सिक्ने र आफ्नो व्यवहार गतिशील रूपमा समायोजन गर्ने प्रतिक्रिया चक्रहरू लागू गर्न सक्छन्, जसले क्षमताहरूमा निरन्तर सुधार र परिष्करण ल्याउँछ।

**व्यवहारमा यसले कसरी काम गर्छ**: एजेन्टहरूले आफ्नो ज्ञान आधार अद्यावधिक गर्न, निर्णय लिने एल्गोरिदमहरू समायोजन गर्न र समयक्रममा कार्यसम्पादन सुधार्न प्रयोगकर्ताको प्रतिक्रिया, वातावरणीय डेटा र कार्यका नतिजाहरू विश्लेषण गर्न सक्छन्। यो पुनरावृत्त सिकाइ प्रक्रियाले एजेन्टहरूलाई बदलिँदो परिस्थिति र प्रयोगकर्ताका प्राथमिकताअनुसार अनुकूल हुन सक्षम बनाउँछ, जसले समग्र प्रणालीको प्रभावकारिता बढाउँछ।

## Microsoft Agent Framework र Microsoft Foundry Agent Service बीच के भिन्नताहरू छन्?

यी तरिकाहरू तुलना गर्ने धेरै आधार छन्, तर तिनको डिजाइन, क्षमता र लक्षित प्रयोग अवस्थाका सन्दर्भमा केही प्रमुख भिन्नताहरू हेरौँ:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework ले एजेन्टहरू र बहु-एजेन्ट कार्यप्रवाहहरू निर्माण गर्न SDK हरू प्रदान गर्छ। `FoundryChatClient` ले तपाईंको एप्लिकेसनलाई Foundry परियोजनामा रहेको मोडेल परिनियोजनसँग जोड्छ; यसले Foundry द्वारा व्यवस्थित एजेन्ट सिर्जना वा प्रकाशित गर्दैन। कोड र उपकरणहरू कल गर्ने प्रक्रियाभित्रै चल्छन्, र Azure identity ले keyless पहुँच उपलब्ध गराउँछ।

**प्रयोग अवस्थाहरू**: उपकरण प्रयोग, बहु-चरणीय कार्यप्रवाह र इन्टरप्राइज एकीकरणका अवस्थासहित उत्पादनका लागि तयार AI एजेन्टहरू निर्माण गर्नु।

Microsoft Agent Framework का केही महत्त्वपूर्ण मुख्य अवधारणाहरू यहाँ छन्:

- **एजेन्टहरू**। `FoundryChatClient` मोडेल क्लाइन्ट हो। `provider.as_agent()` कल गर्दा तपाईंको एप्लिकेसनमा नाम, निर्देशन र उपकरणहरूसहित कन्फिगर गरिएको Agent Framework एजेन्ट सिर्जना हुन्छ। एजेन्टले:
  - Foundry परियोजनामा भएको मोडेल परिनियोजन प्रयोग गरेर **प्रयोगकर्ताका सन्देशहरू प्रशोधन** गर्न र जवाफहरू सिर्जना गर्न सक्छ।
  - कुराकानीको सन्दर्भका आधारमा **उपकरणहरू स्वचालित रूपमा आह्वान** गर्न सक्छ।
  - तपाईंको एप्लिकेसनले उही थ्रेड पुनःप्रयोग गर्दा **कुराकानी जारी राख्न** सक्छ।

एजेन्ट सिर्जना गर्ने तरिका देखाउने कोड स्निपेट यहाँ छ:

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

- **उपकरणहरू**। फ्रेमवर्कले एजेन्टले स्वचालित रूपमा आह्वान गर्न सक्ने Python फङ्सनका रूपमा उपकरणहरू परिभाषित गर्न समर्थन गर्छ। एजेन्ट सिर्जना गर्दा उपकरणहरू दर्ता गरिन्छन्:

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

- **बहु-एजेन्ट समन्वय**। तपाईं फरक विशेषज्ञता भएका धेरै एजेन्टहरू सिर्जना गरेर तिनको काम समन्वय गर्न सक्नुहुन्छ:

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

- **Azure Identity एकीकरण**। API कुञ्जीहरू सिधै व्यवस्थापन गर्नुपर्ने आवश्यकता हटाउँदै, सुरक्षित र कुञ्जीविहीन प्रमाणीकरणका लागि फ्रेमवर्कले `AzureCliCredential` (वा `DefaultAzureCredential`) प्रयोग गर्छ।

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (पहिले Azure AI Agent Service) एजेन्टहरू निर्माण, परिनियोजन र विस्तार गर्नका लागि व्यवस्थित प्लेटफर्म हो। यसले Microsoft Foundry का समर्थित मोडेल र उपकरणहरूसहित prompt एजेन्टहरू, आवाजमा आधारित prompt एजेन्टहरू र होस्ट गरिएका एजेन्टहरूलाई समर्थन गर्छ।

Foundry ले पहिचान, विस्तार र अवलोकनीयता उपलब्ध गराउँछ। तपाईंले छनोट गरेको एजेन्ट प्रकारले Foundry ले समन्वय व्यवस्थापन गर्छ वा तपाईंको आफ्नै एजेन्ट कोड चलाउँछ भन्ने निर्धारण गर्छ।

मुख्य Python नोटबुकले एजेन्टलाई तपाईंको कर्नेलमा चलाउँछ र परियोजनाको Responses API मा अनुरोधहरू पठाउँछ। त्यसको सट्टा Foundry मा एजेन्ट चलाउन व्यवस्थित prompt एजेन्ट सिर्जना गर्नुहोस्, वा आफ्नो फ्रेमवर्क कोडलाई होस्ट गरिएको एजेन्टका रूपमा परिनियोजन गर्नुहोस्।

### व्यवस्थित prompt एजेन्ट सिर्जना गर्नुहोस्

`provider.as_agent()` भन्दा फरक, `project.agents.create_version()` ले तपाईंको परियोजनामा संस्करणसहितको परिभाषा सुरक्षित गर्छ। यो उदाहरणले [पाठ्यक्रम सेटअप](../00-course-setup/README.md) बाट कन्फिगरेसन प्रयोग गर्छ। यसले मेनु सहायकलाई एउटै कुराकानीमा दुईवटा प्रश्न सोध्छ, त्यसपछि कुराकानी र यसले सिर्जना गरेको संस्करण हटाउँछ।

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

### Microsoft Copilot harness (पूर्वावलोकन) सँग prompt एजेन्ट सिर्जना गर्नुहोस्

harness अर्को एजेन्ट प्रकार होइन, **नयाँ prompt एजेन्ट** का लागि वैकल्पिक रनटाइम हो। [harness सिर्जना र आह्वानको नमुना](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) चलाउनुअघि [पाठ्यक्रम सेटअप](../00-course-setup/README.md) पूरा गर्नुहोस्, अनि रिपोजिटरीको मूल डाइरेक्टरीबाट नमुना चलाउनुहोस्। यसले `.env` मा रहेको परियोजनाको endpoint र मोडेल परिनियोजन प्रयोग गर्छ, अद्वितीय नाम भएको prompt एजेन्ट सिर्जना गर्छ, एजेन्टको दायरामा सीमित Responses क्लाइन्टमार्फत त्यसलाई आह्वान गर्छ, अनि कुराकानी र एजेन्ट मेटाउँछ।

नमुनाले harness लाई त्यसको छुट्टै कार्यक्षेत्रमा काल्पनिक यात्राको योजना सिर्जना गर्न र पढ्न अनुरोध गर्छ। अन्तर्निर्मित कार्यक्षेत्र उपकरणहरू पूर्वनिर्धारित रूपमा सक्षम हुन्छन्, तर मोडेल र उपकरणहरूको उपलब्धता परियोजनाको क्षेत्र र सेवा नीतिमा निर्भर गर्छ। परियोजनालाई **Foundry User** भूमिका चाहिन्छ, र मोडेलले harness लाई समर्थन गर्ने क्षेत्रमा तर्क र उपकरण आह्वानलाई समर्थन गरेको हुनुपर्छ। पूर्वावलोकन सुविधाहरू परिवर्तन हुन सक्छन्, र Microsoft ले Foundry harness पूर्वावलोकनलाई उत्पादनमा प्रयोग गर्न सिफारिस गर्दैन। harness लाई स्पष्ट रूपमा निर्दिष्ट गरिएको कुराकानी र एजेन्ट-दायराको endpoint चाहिन्छ; यसलाई परियोजना-स्तरको Responses endpoint वा `previous_response_id` ले प्रतिस्थापन नगर्नुहोस्।

### होस्ट गरिएको एजेन्ट परिनियोजन गर्नुहोस्

होस्ट गरिएको एजेन्टले तपाईंको फ्रेमवर्क कोड Foundry मा चलाउँछ। माथिको prompt-एजेन्ट उदाहरणभन्दा फरक, यस तरिकाले एप्लिकेसन कोड प्याकेज र परिनियोजन गरिन्छ, र यसका लागि **Foundry Project Manager** भूमिका, उपयुक्त परियोजना/मोडेल र Application Insights जस्ता होस्ट गरिएका एजेन्टका पूर्वसर्तहरू चाहिन्छ। हालको सुरुदेखि अन्त्यसम्मको सिर्जना, परिनियोजन, आह्वान र सफाइ कार्यप्रवाहका लागि [होस्ट गरिएको एजेन्टको द्रुत सुरुवात](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) र यसको [Microsoft Agent Framework Responses नमुना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) पालना गर्नुहोस्।

विद्यमान [पाठ १४ LangGraph Responses होस्ट](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ले फ्रेमवर्क कोडले Responses प्रोटोकललाई स्थानीय रूपमा सेवा दिन सक्ने तरिका देखाउँछ; यो आफैँमा Foundry परिनियोजन होइन। उत्पादन परिनियोजनका ढाँचाहरूका लागि [पाठ १६](../16-deploying-scalable-agents/README.md) हेर्नुहोस्।

### मुख्य अवधारणाहरू

- **एजेन्ट संस्करण**: Foundry मा भण्डारण गरिएका मोडेल, निर्देशन र उपकरणहरू। एजेन्टलाई नामले जनाउँदा सेवाले प्रत्येक चरणमा त्यो परिभाषा प्रयोग गर्छ।
- **कुराकानी**: दुवै कलले साझा गर्ने सेवा-पक्षको इतिहास। यसको ID पुनःप्रयोग गर्दा मेनु सहायकले “यो” भन्नाले के बुझिएको हो भनेर बुझ्न सक्छ।
- **जवाफ**: एउटा चरणको नतिजा, जसमा पाठ र उपकरण कलहरू समावेश हुन सक्छन्। पाठको जवाफका लागि `output_text` पढ्नुहोस्।

सेवाको जीवनचक्र र अन्य भाषाका उदाहरणहरूका लागि [Microsoft Foundry prompt-एजेन्टको द्रुत सुरुवात](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) हेर्नुहोस्।

**प्रयोग अवस्थाहरू**: Microsoft Foundry Agent Service सुरक्षित, विस्तारयोग्य र लचिलो AI एजेन्ट परिनियोजन आवश्यक पर्ने इन्टरप्राइज एप्लिकेसनहरूका लागि डिजाइन गरिएको हो।

## यी तरिकाहरूबीच के भिन्नता छ?
 
यी दुईमा केही समानता भएजस्तो सुनिन्छ, तर तिनको डिजाइन, क्षमता र लक्षित प्रयोग अवस्थाका सन्दर्भमा केही प्रमुख भिन्नताहरू छन्:
 
- **Microsoft Agent Framework (MAF)**: AI एजेन्टहरू निर्माण गर्न उत्पादनका लागि तयार SDK हो। यसले उपकरण आह्वान, कुराकानी व्यवस्थापन र Azure identity एकीकरणसहित एजेन्टहरू सिर्जना गर्न सुव्यवस्थित API प्रदान गर्छ।
- **Microsoft Foundry Agent Service**: एजेन्टहरूका लागि Microsoft Foundry भित्रको प्लेटफर्म र परिनियोजन सेवा हो। यसले Azure OpenAI, Azure AI Search, Bing Search र कोड कार्यान्वयनजस्ता सेवाहरूसँग अन्तर्निर्मित जडान सुविधा दिन्छ।
 
अझै पनि कुन छनोट गर्ने भन्नेमा निश्चित हुनुहुन्न?

### प्रयोग अवस्थाहरू
 
केही साझा प्रयोग अवस्थाहरू हेरेर हामी तपाईंलाई मद्दत गर्न सक्छौँ कि हेरौँ:
 
> प्रश्न: म उत्पादनका लागि AI एजेन्ट एप्लिकेसनहरू निर्माण गर्दैछु र छिटो सुरु गर्न चाहन्छु
>

>उत्तर: Microsoft Agent Framework राम्रो विकल्प हो। यसले `FoundryChatClient` मार्फत सरल, Python-जस्तो API प्रदान गर्छ, जसले तपाईंलाई केही लाइनको कोडमै उपकरण र निर्देशनसहित एजेन्टहरू परिभाषित गर्न दिन्छ।

>प्रश्न: मलाई Search र कोड कार्यान्वयनजस्ता Azure एकीकरणसहित इन्टरप्राइज-स्तरको परिनियोजन चाहिन्छ
>
> उत्तर: Microsoft Foundry Agent Service सबैभन्दा उपयुक्त छ। यो धेरै मोडेलहरू, Azure AI Search, Bing Search र Azure Functions का लागि अन्तर्निर्मित क्षमताहरू प्रदान गर्ने प्लेटफर्म सेवा हो। यसले Foundry Portal मा आफ्ना एजेन्टहरू निर्माण गर्न र तिनलाई ठूलो स्तरमा डिप्लोय गर्न सजिलो बनाउँछ।
 
> प्रश्न: म अझै अलमलमा छु, मलाई एउटा विकल्प मात्र दिनुहोस्
>
> उत्तर: आफ्ना एजेन्टहरू निर्माण गर्न Microsoft Agent Framework बाट सुरु गर्नुहोस्, त्यसपछि उत्पादन वातावरणमा तिनलाई डिप्लोय र स्केल गर्न आवश्यक पर्दा Microsoft Foundry Agent Service प्रयोग गर्नुहोस्। यो तरिकाले तपाईंलाई एजेन्टको तर्कमा छिटो पुनरावृत्ति गर्न दिन्छ र साथै उद्यम-स्तरीय डिप्लोयमेन्टका लागि स्पष्ट मार्ग पनि दिन्छ।
 
मुख्य भिन्नताहरूलाई तालिकामा सारांश गरौँ:

| फ्रेमवर्क | केन्द्रबिन्दु | मुख्य अवधारणाहरू | प्रयोगका अवस्थाहरू |
| --- | --- | --- | --- |
| Microsoft Agent Framework | उपकरण कलिङसहितको सरल एजेन्ट SDK | एजेन्टहरू, उपकरणहरू, Azure Identity | AI एजेन्ट निर्माण, उपकरण प्रयोग, बहु-चरणीय कार्यप्रवाह |
| Microsoft Foundry Agent Service | लचिला मोडेलहरू, उद्यम सुरक्षा, कोड उत्पादन, उपकरण कलिङ | मोड्युलारिटी, सहकार्य, प्रक्रिया संयोजन | सुरक्षित, स्केलेबल र लचिलो AI एजेन्ट डिप्लोयमेन्ट |

## Microsoft एजेन्टका प्रकारहरू एक नजरमा

Microsoft ले प्लेटफर्मका आधारमा एजेन्टहरूलाई वर्गीकृत गर्छ, त्यसैले एउटै शब्दले फरक विकल्पहरू जनाउन सक्छ। एउटा प्रश्नबाट सुरु गर्नुहोस्: **संयोजन र रनटाइमको स्वामित्व कसको हुन्छ — Microsoft को वा तपाईंको?** संयोजन भन्नाले त्यसपछि के हुन्छ भन्ने निर्णय गर्नु हो: मोडेल कल गर्ने, उपकरण प्रयोग गर्ने वा काम सुम्पने। रनटाइम भनेको ती चरणहरू कार्यान्वयन गर्ने वातावरण हो।

यो प्रश्नलाई Lesson 01 का व्यवहार-आधारित एजेन्टका प्रकारहरूबाट अलग राख्नुहोस्। लक्ष्यमा आधारित यात्रा सहायकले विभिन्न Microsoft प्लेटफर्महरू प्रयोग गर्न सक्छ। यहाँ तपाईंले एजेन्ट कसरी निर्माण गर्ने र चलाउने भन्ने छनोट गर्दै हुनुहुन्छ, यसको लक्ष्य परिवर्तन गर्दै हुनुहुन्न। पहिले एजेन्टको कार्यान्वयनको कति भागको स्वामित्व तपाईंले लिनुपर्ने हो निर्णय गर्नुहोस्, त्यसपछि प्लेटफर्मका विकल्पहरू तुलना गर्नुहोस्।

### Microsoft 365 Copilot

यदि तपाईंका प्रयोगकर्ताहरू Microsoft 365 Copilot मा काम गर्छन् भने, Copilot कै इन्जिन विस्तार गर्ने र आफ्नै इन्जिन भएको एजेन्ट जोड्नेमध्ये छनोट गर्नुहोस्। दुवै तरिकाले एजेन्टलाई मानिसहरूले काम गर्ने ठाउँमा उपलब्ध गराउन सक्छन्; मुख्य भिन्नता भनेको यसका मोडेलहरू र संयोजन कसले नियन्त्रण गर्छ भन्ने हो।

| प्रकार | यो के हो | कसले चलाउँछ | यसबाट निर्माण गर्नुहोस् |
| --- | --- | --- | --- |
| घोषणात्मक एजेन्ट | Copilot को संयोजक र मोडेलहरूमा तपाईंका निर्देशन, ज्ञान र कार्यहरू थप्छ। Microsoft 365 का सुरक्षा, अनुपालन र Responsible AI आवश्यकताहरू अपनाउँछ। | Microsoft ले Microsoft 365 मा इन्जिन चलाउँछ। छुट्टै एजेन्ट होस्टिङ आवश्यक पर्दैन। | Agent Builder वा Copilot Studio; समर्थित प्रो-कोड परिदृश्यहरूका लागि हालको सिफारिस Work IQ Dev Tools हो। |
| कस्टम इन्जिन एजेन्ट | जटिल, स्वायत्त वा एजेन्ट-देखि-एजेन्ट परिदृश्यहरूका लागि मोडेलहरू, संयोजन, ज्ञान र सीपहरू छनोट गर्न दिन्छ। | तपाईंले रोजेको इन्जिन Copilot को अन्तर्निर्मित संयोजनबाहिर चल्छ। कस्टम समाधानहरूलाई Microsoft 365 बाहिर होस्ट गर्नुपर्छ; Copilot Studio ले व्यवस्थित विकल्प प्रदान गर्छ। | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework। |

एजेन्ट देखिने एपका आधारमा मात्र छनोट नगर्नुहोस्। Teams वा Outlook मा उपलब्ध अनुभवले स्वतः घोषणात्मक एजेन्ट भन्ने अर्थ दिँदैन। उक्त अनुभव पछाडि आफ्नै मोडेल र संयोजन आवश्यक छ भने, त्यसको सट्टा कस्टम इन्जिन एजेन्ट विचार गर्नुहोस्। कस्टम इन्जिन प्रयोग गर्दा आफ्नो समाधानले सुरक्षा, अनुपालन र Responsible AI सम्बन्धी आवश्यकताहरू पूरा गर्छ भन्ने सुनिश्चित गर्ने जिम्मेवारी पनि तपाईंको हुन्छ।

### Microsoft Foundry Agent Service

Azure मा Foundry Agent Service ले कन्फिगरेसन र कोडमध्ये यस्तै छनोट दिन्छ। तपाईंलाई चाहिने कुरा निर्देशनहरू, मोडेल र उपकरणहरूले वर्णन गर्छन् भने prompt agent छनोट गर्नुहोस्। तपाईंको एप्लिकेसनले फ्रेमवर्क र संयोजन उपलब्ध गराउनुपर्ने भए hosted agent छनोट गर्नुहोस्।

| प्रकार | यो के हो | कसले चलाउँछ | यो बेला छनोट गर्नुहोस् |
| --- | --- | --- | --- |
| Prompt agent | Responses API मार्फत आह्वान गरिने मोडेल, निर्देशन र उपकरणहरूको संस्करणयुक्त कन्फिगरेसन। | Foundry ले संयोजन र रनटाइम चलाउँछ। | संयोजन कोड डिप्लोय नगरी सबैभन्दा छिटो मार्ग चाहनुहुन्छ। |
| Microsoft Copilot harness सहितको prompt agent (पूर्वावलोकन) | उही prompt-agent प्रकार, वैकल्पिक व्यवस्थित harness रनटाइमसहित। | Foundry ले harness र यसको पृथक कार्यक्षेत्र चलाउँछ। | तपाईंलाई समर्थित बहु-चरणीय फाइल, उपकरण वा सीपको काम चाहिन्छ र पूर्वावलोकनका सीमितताहरू स्वीकार्य छन्। |
| आवाजमा आधारित prompt agent | Voice Live मार्फत जडान गरिएको वास्तविक-समयको आवाज एजेन्ट। | Foundry ले आवाज संयोजन व्यवस्थापन गर्छ। | आवाज संयोजन होस्ट नगरी बोलेर गरिने अन्तरक्रिया चाहिन्छ। |
| Hosted agent | Microsoft Agent Framework वा LangGraph जस्ता तपाईंको कोड र फ्रेमवर्क, कन्टेनरमा चल्ने। | एजेन्टको तर्क तपाईंको स्वामित्वमा हुन्छ; Foundry ले एन्डपोइन्ट, पहिचान, स्केलिङ र अवलोकनयोग्यता उपलब्ध गराउँछ। | आफ्नै फ्रेमवर्क, अवस्था, मिडलवेयर वा बहु-एजेन्ट संयोजन चाहिन्छ। यो कोर्सको Agent Framework कोडका लागि डिप्लोयमेन्ट मार्ग हो। |

Foundry कल गर्नका लागि सुरक्षित गरिएको एजेन्ट आवश्यक पर्दैन। यदि तपाईंको एप्लिकेसनले प्रत्येक अनुरोधमा मोडेल, निर्देशन र उपकरणहरू उपलब्ध गराउँछ भने Responses API सिधै कल गर्नुहोस्। यो विकल्पलाई सुरक्षित गरिएको prompt agent भन्दा अलग राख्नुहोस्: एजेन्टको परिभाषा संस्करणयुक्त Foundry agent स्रोतमा नभई तपाईंको एप्लिकेसनमा रहन्छ।

> [!NOTE]
> Foundry का घोषणात्मक कार्यप्रवाहहरू (पूर्वावलोकन) 1 डिसेम्बर 2026 मा सेवा निवृत्त भए। यसको सट्टा Microsoft Agent Framework प्रयोग गरी कोड-आधारित संयोजन गर्नुहोस्। यो सेवा निवृत्तिले hosted agents भित्रको कोड-आधारित संयोजनलाई असर गर्दैन। [कार्यप्रवाह माइग्रेसन मार्गदर्शन](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code) हेर्नुहोस्।

### Microsoft Copilot harness — नयाँ एजेन्ट प्रकार होइन, रनटाइम हो

Harness भनेको एजेन्ट चक्र चलाउने मोडेल वरिपरिको इन्जिन हो। **Microsoft Copilot harness (पूर्वावलोकन)** ले रनटाइममा अर्को चरण तय गर्छ, उपकरणहरू कल गर्छ, सीपहरू लागू गर्छ, स्यान्डबक्समा फाइलहरूसँग काम गर्छ र उप-एजेन्टहरूलाई कार्य सुम्पन्छ। Microsoft ले त्यो चक्र र स्यान्डबक्स चलाउँछ; तपाईंले ज्ञान, सीप र उपकरणहरू उपलब्ध गराउनुहुन्छ।

**Foundry मा (सार्वजनिक पूर्वावलोकन)**, 28 अक्टोबर 2026 मा घोषणा गरिएको harness, prompt agents का लागि वैकल्पिक रनटाइम हो। तपाईंको स्रोत prompt agent नै रहन्छ र तपाईंले अझै पनि यसलाई Responses API मार्फत आह्वान गर्नुहुन्छ। यो रनटाइम छनोट गर्दा तपाईंको एजेन्ट hosted agent मा परिणत हुँदैन।

यसले अन्तर्निर्मित फाइल प्रणाली, शेल, वेब-फेच र उप-एजेन्ट उपकरणहरू थप्छ, साथै समर्थित MCP उपकरणहरू र `SKILL.md` सहित फोल्डरका रूपमा प्याक गरिएका पुनःप्रयोगयोग्य सीपहरू पनि समावेश गर्छ। प्रत्येक कुराकानीले छुट्टै स्यान्डबक्स गरिएको कार्यक्षेत्र पाउँछ। यो विचारलाई [Lesson 12 मा सन्दर्भ इन्जिनियरिङ](../12-context-engineering/README.md) सँग जोड्नुहोस्: सीपहरूले एजेन्टलाई यसको कामका लागि पुनःप्रयोगयोग्य प्रक्रिया र सहायक सन्दर्भ दिन्छन्।

**Copilot Studio मा (पूर्वावलोकन)**, harness मानक harness को विकल्प हो। स्पष्ट कुराकानीका विषयहरू लेख्नुको सट्टा प्राकृतिक भाषामा एजेन्टको वर्णन गर्नुहोस्। prompt tools को ठाउँमा सीपहरू, topics को ठाउँमा hooks आउँछन् र code interpreter अन्तर्निर्मित हुन्छ। Memory (पूर्वावलोकन) ले अघिल्ला अन्तरक्रियाहरूबाट सन्दर्भ थप्छ; आधारभूत मेमोरी अवधारणाहरूका लागि [Lesson 13](../13-agent-memory/README.md) हेर्नुहोस्। यी एजेन्टहरू निर्माण गर्दा, परीक्षण गर्दा, मूल्याङ्कन गर्दा र प्रयोग गर्दा उपयोग-आधारित बिलिङमार्फत Copilot Credits खर्च हुन सक्छ।

छनोट गर्नुअघि पूर्वावलोकनका सीमाहरू जाँच्नुहोस्। Foundry मा एजेन्ट बनाउँदा मात्र harness छनोट गर्न सकिन्छ; विद्यमान एजेन्टमा यसलाई बदल्न सकिँदैन र आफ्नै मोडेल ल्याउने सुविधा समर्थित छैन। Copilot Studio मा पनि बनाउँदा नै छनोट गर्नुहुन्छ, तर हालको दस्तावेजले मानक-harness एजेन्टबाट harness-सञ्चालित एजेन्ट बनाउने समर्थन गर्छ; फेरि पहिलेकैमा फर्काउने सुविधा समर्थित छैन। दुवै प्लेटफर्ममा माइग्रेसनका विकल्प समान छन् भनी नमान्नुहोस्। उत्पादन वातावरणका वर्कलोडहरूका लागि Microsoft ले Foundry harness पूर्वावलोकन सिफारिस गर्दैन।

### मैले कुन छनोट गर्नुपर्छ?

> प्रश्न: मेरो एजेन्ट Teams वा Outlook मा छ र म Microsoft ले सबै कुरा चलाओस् भन्ने चाहन्छु।
>
> उत्तर: Microsoft 365 Copilot को इन्जिन प्रयोग गर्ने घोषणात्मक एजेन्ट छनोट गर्नुहोस्।

> प्रश्न: मलाई Azure मा सबैभन्दा छिटो, नियन्त्रित एजेन्ट चाहिन्छ।
>
> उत्तर: Foundry prompt agent बाट सुरु गर्नुहोस्।

> प्रश्न: मेरो prompt agent लाई फाइल, उपकरण र सीपको बहु-चरणीय काम चाहिन्छ र पूर्वावलोकन स्वीकार्य छ।
>
> उत्तर: Microsoft Copilot harness (पूर्वावलोकन) सहितको prompt agent विचार गर्नुहोस्।

> प्रश्न: मलाई आफ्नै फ्रेमवर्क, अवस्था, मिडलवेयर वा बहु-एजेन्ट संयोजन चाहिन्छ।
>
> उत्तर: Foundry hosted agent छनोट गर्नुहोस्।

> प्रश्न: मलाई आफ्नै मोडेल र संयोजन चाहिन्छ, तर प्रयोगकर्ताहरूले एजेन्टलाई Microsoft 365 Copilot मा भेट्छन्।
>
> उत्तर: कस्टम इन्जिन एजेन्ट छनोट गर्नुहोस्।

सामान्य नियम: **Microsoft ले मस्तिष्क चलाओस् भन्ने चाहनुहुन्छ? घोषणात्मक वा prompt agent। मस्तिष्कको स्वामित्व आफैँ लिनुपर्छ? कस्टम इन्जिन वा hosted agent।** यहाँ "मस्तिष्क" भन्नाले संयोजन बुझिन्छ, मोडेल छनोट मात्र होइन।

### ज्ञान जाँच

**1. के Microsoft Copilot harness नयाँ एजेन्ट प्रकार हो?**

<details>
<summary>उत्तर</summary>

होइन। यो रनटाइमको छनोट हो; Foundry prompt agent prompt agent नै रहन्छ।
</details>

**2. कुन Foundry एजेन्ट प्रकारले Microsoft Agent Framework कोड डिप्लोय गर्छ?**

<details>
<summary>उत्तर</summary>

Hosted agent।
</details>

**3. कुन Microsoft 365 एजेन्ट प्रकारले Copilot कै संयोजक प्रयोग गर्छ?**

<details>
<summary>उत्तर</summary>

घोषणात्मक एजेन्ट।
</details>

## के म आफ्ना विद्यमान Azure इकोसिस्टम उपकरणहरू सिधै एकीकृत गर्न सक्छु, वा छुट्टै समाधान चाहिन्छ?

उत्तर हो, तपाईं आफ्ना विद्यमान Azure इकोसिस्टम उपकरणहरू विशेषगरी Microsoft Foundry Agent Service सँग सिधै एकीकृत गर्न सक्नुहुन्छ, किनभने यसलाई अन्य Azure सेवाहरूसँग सहज रूपमा काम गर्न बनाइएको हो। उदाहरणका लागि, Bing, Azure AI Search र Azure Functions एकीकृत गर्न सक्नुहुन्छ। Microsoft Foundry सँग पनि गहिरो एकीकरण छ।

Microsoft Agent Framework ले पनि `FoundryChatClient` र Azure identity मार्फत Azure सेवाहरूसँग एकीकृत हुन्छ, जसले तपाईंलाई एजेन्टका उपकरणहरूबाट सिधै Azure सेवाहरू कल गर्न दिन्छ।

## नमुना कोडहरू

Foundry नोटबुकका लागि, [कोर्स सेटअप र साइन-इन जाँचहरू](../00-course-setup/README.md#verify-your-setup) पूरा गर्नुहोस्। छुट्टै Azure OpenAI नोटबुकले सिधै मोडेल कल गर्छ; त्यहाँ सफलतापूर्वक चल्नुले तपाईंको Foundry परियोजनामा पहुँच छ कि छैन भन्ने जाँच गर्दैन।

- पोर्टल अभ्यास: [Microsoft Foundry मा एजेन्ट सिर्जना गर्नुहोस्](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot harness (पूर्वावलोकन) सहित Foundry prompt agent सिर्जना गर्नुहोस् र आह्वान गर्नुहोस्](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Hosted Agent Framework एजेन्ट डिप्लोय गर्नुहोस्](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI एजेन्ट फ्रेमवर्कबारे थप प्रश्नहरू छन्?

अन्य शिक्षार्थीहरूलाई भेट्न, कार्यालय समयका सत्रहरूमा सहभागी हुन र AI Agents सम्बन्धी आफ्ना प्रश्नहरूको उत्तर पाउन [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) मा सामेल हुनुहोस्।

## सन्दर्भहरू

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework को सिंहावलोकन</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot का घोषणात्मक र कस्टम इन्जिन एजेन्टहरू तुलना गर्नुहोस्</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service को सिंहावलोकन</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry मा prompt agents</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Hosted agent डिप्लोय गर्नुहोस्</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework hosted-agent नमुना</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Prompt agents सँग Microsoft Copilot harness प्रयोग गर्नुहोस् (पूर्वावलोकन)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry मा Microsoft Copilot harness घोषणा (28 अक्टोबर 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio मा Microsoft Copilot harness (पूर्वावलोकन)</a>

## अघिल्लो पाठ

[AI एजेन्ट र एजेन्टका प्रयोगका अवस्थाहरूको परिचय](../01-intro-to-ai-agents/README.md)

## अर्को पाठ

[एजेन्टिक डिजाइन ढाँचाहरू बुझ्नुहोस्](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->