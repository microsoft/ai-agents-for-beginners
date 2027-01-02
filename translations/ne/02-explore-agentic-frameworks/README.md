[![AI एजेन्ट फ्रेमवर्कहरूको अन्वेषण](../../../translated_images/ne/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(यस पाठको भिडियो हेर्न माथिको तस्बिरमा क्लिक गर्नुहोस्)_

# AI एजेन्ट फ्रेमवर्कहरूको अन्वेषण

AI एजेन्ट फ्रेमवर्कहरू AI एजेन्टहरूको सिर्जना, परिनियोजन र व्यवस्थापनलाई सरल बनाउन डिजाइन गरिएका सफ्टवेयर प्लेटफर्म हुन्। यी फ्रेमवर्कहरूले विकासकर्तालाई पहिल्यै तयार गरिएका कम्पोनेन्ट, अमूर्तीकरण र उपकरणहरू उपलब्ध गराउँछन्, जसले जटिल AI प्रणालीहरूको विकासलाई सुव्यवस्थित बनाउँछन्।

यी फ्रेमवर्कहरूले AI एजेन्ट विकासका साझा चुनौतीहरूका लागि मानकीकृत उपाय उपलब्ध गराएर विकासकर्तालाई आफ्ना अनुप्रयोगका विशिष्ट पक्षहरूमा ध्यान केन्द्रित गर्न मद्दत गर्छन्। तिनले AI प्रणालीहरू निर्माण गर्दा विस्तारयोग्यता, पहुँचयोग्यता र दक्षता बढाउँछन्।

## परिचय 

यस पाठमा यी विषयहरू समेटिनेछन्:

- AI एजेन्ट फ्रेमवर्कहरू के हुन् र तिनले विकासकर्तालाई के गर्न सक्षम बनाउँछन्?
- टोलीहरूले आफ्ना एजेन्टका क्षमता छिटो नमुना बनाउन, पुनरावृत्ति गर्न र सुधार्न यी कसरी प्रयोग गर्न सक्छन्?
- Microsoft द्वारा सिर्जना गरिएका फ्रेमवर्कहरू र उपकरणहरूबीच के भिन्नता छ (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> र <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- के म आफ्ना विद्यमान Azure इकोसिस्टमका उपकरणहरूलाई सिधै एकीकृत गर्न सक्छु, वा छुट्टै समाधान चाहिन्छ?
- Microsoft Foundry Agent Service के हो र यसले मलाई कसरी मद्दत गर्छ?
- Microsoft का कुन एजेन्ट प्रकारहरू तपाईंको आवश्यकता अनुकूल छन्, र Microsoft Copilot harness ले कसरी (पूर्वावलोकन) रनटाइम परिवर्तन गर्छ?

## सिकाइका उद्देश्यहरू

यस पाठका उद्देश्य तपाईंलाई यी कुराहरू बुझ्न मद्दत गर्नु हुन्:

- AI विकासमा AI एजेन्ट फ्रेमवर्कहरूको भूमिका।
- बुद्धिमान एजेन्टहरू निर्माण गर्न AI एजेन्ट फ्रेमवर्कहरू कसरी उपयोग गर्ने।
- AI एजेन्ट फ्रेमवर्कहरूले उपलब्ध गराउने मुख्य क्षमताहरू।
- Microsoft Agent Framework र Microsoft Foundry Agent Service बीचका भिन्नताहरू।
- अर्केस्ट्रेसन र रनटाइमको स्वामित्व कसको छ भन्ने आधारमा Microsoft एजेन्टका प्रकार कसरी छनोट गर्ने, र एजेन्ट प्रकारलाई Microsoft Copilot harness (पूर्वावलोकन).

## AI एजेन्ट फ्रेमवर्कहरू के हुन् र तिनले विकासकर्तालाई के गर्न सक्षम बनाउँछन्?

परम्परागत AI फ्रेमवर्कहरूले तपाईंका एपहरूमा AI एकीकृत गर्न र निम्न तरिकाले ती एपहरूलाई अझ राम्रो बनाउन मद्दत गर्छन्:

- **निजीकरण**: AI ले प्रयोगकर्ताको व्यवहार र प्राथमिकताहरू विश्लेषण गरी व्यक्तिगत सिफारिस, सामग्री र अनुभवहरू उपलब्ध गराउन सक्छ।
उदाहरण: Netflix जस्ता स्ट्रिमिङ सेवाहरूले हेर्ने इतिहासका आधारमा चलचित्र र कार्यक्रमहरू सुझाउन AI प्रयोग गर्छन्, जसले प्रयोगकर्ताको संलग्नता र सन्तुष्टि बढाउँछ।
- **स्वचालन र दक्षता**: AI ले दोहोरिने कामहरू स्वचालित गर्न, कार्यप्रवाह सुव्यवस्थित बनाउन र सञ्चालन दक्षता सुधार्न सक्छ।
उदाहरण: ग्राहक सेवा एपहरूले सामान्य प्रश्नहरूको जवाफ दिन AI-सञ्चालित च्याटबोट प्रयोग गर्छन्, जसले प्रतिक्रिया समय घटाउँछ र जटिल समस्याहरूका लागि मानव एजेन्टहरूलाई समय उपलब्ध गराउँछ।
- **प्रयोगकर्ता अनुभवमा सुधार**: AI ले आवाज पहिचान, प्राकृतिक भाषा प्रशोधन र भविष्यसूचक पाठजस्ता बुद्धिमान सुविधाहरू उपलब्ध गराएर समग्र प्रयोगकर्ता अनुभव सुधार्न सक्छ।
उदाहरण: Siri र Google Assistant जस्ता भर्चुअल सहायकहरूले आवाज आदेशहरू बुझ्न र तिनको जवाफ दिन AI प्रयोग गर्छन्, जसले प्रयोगकर्तालाई आफ्ना उपकरणहरूसँग अन्तरक्रिया गर्न सजिलो बनाउँछ।

### यी सबै राम्रा सुनिन्छन्, होइन र? त्यसो भए हामीलाई AI एजेन्ट फ्रेमवर्क किन चाहिन्छ?

AI एजेन्ट फ्रेमवर्कहरू सामान्य AI फ्रेमवर्कभन्दा बढी हुन्। तिनलाई विशिष्ट लक्ष्य हासिल गर्न प्रयोगकर्ता, अन्य एजेन्ट र वातावरणसँग अन्तरक्रिया गर्न सक्ने बुद्धिमान एजेन्टहरू सिर्जना गर्न सक्षम बनाउने गरी डिजाइन गरिएको हो। यी एजेन्टहरूले स्वायत्त व्यवहार देखाउन, निर्णय लिन र बदलिँदो अवस्थाअनुसार आफूलाई अनुकूल बनाउन सक्छन्। AI एजेन्ट फ्रेमवर्कहरूले उपलब्ध गराउने केही प्रमुख क्षमताहरू हेरौँ:

- **एजेन्टहरूबीच सहकार्य र समन्वय**: जटिल कार्यहरू समाधान गर्न सँगै काम गर्न, सञ्चार गर्न र समन्वय गर्न सक्ने धेरै AI एजेन्टहरू सिर्जना गर्न सक्षम बनाउँछ।
- **कार्य स्वचालन र व्यवस्थापन**: एजेन्टहरूबीच बहुचरणीय कार्यप्रवाह स्वचालित गर्ने, कार्य प्रत्यायोजन गर्ने र कार्यहरू गतिशील रूपमा व्यवस्थापन गर्ने संयन्त्र उपलब्ध गराउँछ।
- **सन्दर्भ बुझाइ र अनुकूलन**: एजेन्टहरूलाई सन्दर्भ बुझ्न, बदलिँदो वातावरणअनुसार अनुकूल हुन र वास्तविक-समयको जानकारीका आधारमा निर्णय लिन सक्ने क्षमता प्रदान गर्छ।

संक्षेपमा, एजेन्टहरूले तपाईंलाई अझ धेरै गर्न, स्वचालनलाई अर्को स्तरमा पुर्‍याउन र आफ्नो वातावरणबाट अनुकूलन तथा सिक्न सक्ने अझ बुद्धिमान प्रणालीहरू सिर्जना गर्न सक्षम बनाउँछन्।

## एजेन्टका क्षमताहरूलाई छिटो नमुना बनाउने, पुनरावृत्ति गर्ने र सुधार्ने तरिका

यो क्षेत्र द्रुत रूपमा परिवर्तन भइरहेको छ, तर धेरैजसो AI एजेन्ट फ्रेमवर्कमा पाइने केही साझा कुराले तपाईंलाई छिटो नमुना बनाउन र पुनरावृत्ति गर्न मद्दत गर्न सक्छन्—जस्तै मोड्युलर कम्पोनेन्टहरू, सहकार्यका उपकरणहरू र वास्तविक-समयमा सिकाइ। आउनुहोस्, यीबारे विस्तारमा हेरौँ:

- **मोड्युलर कम्पोनेन्टहरू प्रयोग गर्नुहोस्**: AI SDK हरूले AI र मेमोरी कनेक्टर, प्राकृतिक भाषा वा कोड प्लगइनमार्फत फङ्सन कल गर्ने सुविधा, प्रम्प्ट टेम्प्लेट र अन्य पहिल्यै तयार गरिएका कम्पोनेन्टहरू उपलब्ध गराउँछन्।
- **सहकार्यका उपकरणहरू उपयोग गर्नुहोस्**: विशिष्ट भूमिका र कार्य भएका एजेन्टहरू डिजाइन गर्नुहोस्, जसले तिनलाई सहकार्यात्मक कार्यप्रवाहहरू परीक्षण र परिष्कृत गर्न सक्षम बनाउँछ।
- **वास्तविक-समयमा सिक्नुहोस्**: एजेन्टहरूले अन्तरक्रियाबाट सिक्ने र आफ्नो व्यवहार गतिशील रूपमा समायोजन गर्ने प्रतिक्रिया चक्रहरू लागू गर्नुहोस्।

### मोड्युलर कम्पोनेन्टहरू प्रयोग गर्नुहोस्

Microsoft Agent Framework जस्ता SDK हरूले AI कनेक्टर, उपकरण परिभाषा र एजेन्ट व्यवस्थापनजस्ता पहिल्यै तयार गरिएका कम्पोनेन्टहरू उपलब्ध गराउँछन्।

**टोलीहरूले यी कसरी प्रयोग गर्न सक्छन्**: टोलीहरूले सुरुदेखि बनाउनुपर्ने आवश्यकता बिना नै यी कम्पोनेन्टहरूलाई छिटो जोडेर कार्यात्मक प्रोटोटाइप बनाउन सक्छन्, जसले छिटो प्रयोग र पुनरावृत्ति गर्न अनुमति दिन्छ।

**व्यवहारमा यसको काम गर्ने तरिका**: प्रयोगकर्ताको इनपुटबाट जानकारी निकाल्न पहिल्यै तयार गरिएको पार्सर, डेटा भण्डारण र पुनःप्राप्त गर्न मेमोरी मोड्युल, र प्रयोगकर्तासँग अन्तरक्रिया गर्न प्रम्प्ट जनरेटर प्रयोग गर्न सक्नुहुन्छ—यी कम्पोनेन्टहरू सुरुदेखि आफैँ बनाउनुपर्दैन।

**उदाहरण कोड**. उपकरण कलिङ प्रयोग गरेर मोडेललाई प्रयोगकर्ताको इनपुटको जवाफ दिन लगाउन Microsoft Agent Framework कसरी प्रयोग गर्न सकिन्छ भन्ने उदाहरण हेरौँ `FoundryChatClient` सँग:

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

यस उदाहरणबाट तपाईंले देख्न सक्नुहुन्छ कि उडान बुकिङ अनुरोधमा प्रयोगकर्ताको इनपुटबाट प्रस्थान स्थान, गन्तव्य र मितिजस्ता मुख्य जानकारी निकाल्न पहिल्यै तयार गरिएको पार्सर कसरी उपयोग गर्न सकिन्छ। यो मोड्युलर उपायले तपाईंलाई उच्च-स्तरीय तर्कमा ध्यान केन्द्रित गर्न दिन्छ।

### सहकार्यका उपकरणहरू उपयोग गर्नुहोस्

Microsoft Agent Framework जस्ता फ्रेमवर्कहरूले सँगै काम गर्न सक्ने धेरै एजेन्टहरू सिर्जना गर्न सहज बनाउँछन्।

**टोलीहरूले यी कसरी प्रयोग गर्न सक्छन्**: टोलीहरूले विशिष्ट भूमिका र कार्य भएका एजेन्टहरू डिजाइन गर्न सक्छन्, जसले सहकार्यात्मक कार्यप्रवाहहरू परीक्षण र परिष्कृत गर्न तथा समग्र प्रणालीको दक्षता सुधार्न सक्षम बनाउँछ।

**व्यवहारमा यसको काम गर्ने तरिका**: डेटा पुनःप्राप्ति, विश्लेषण वा निर्णय लिने जस्ता विशेष काम गर्ने एजेन्टहरू भएको टोली बनाउन सक्नुहुन्छ। प्रयोगकर्ताको प्रश्नको जवाफ दिने वा कार्य पूरा गर्ने जस्ता साझा लक्ष्य हासिल गर्न यी एजेन्टहरूले सञ्चार र जानकारी आदानप्रदान गर्न सक्छन्।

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

अघिल्लो कोडमा तपाईंले देख्नुभएको कुरा भनेको डेटा विश्लेषण गर्न धेरै एजेन्टहरू मिलेर काम गर्ने कार्य कसरी सिर्जना गर्न सकिन्छ भन्ने हो। प्रत्येक एजेन्टले विशेष काम गर्छ र चाहिएको नतिजा हासिल गर्न एजेन्टहरूलाई समन्वय गरेर कार्य पूरा गरिन्छ। विशेष भूमिकासहित समर्पित एजेन्टहरू सिर्जना गरेर तपाईंले कार्यको दक्षता र कार्यसम्पादन सुधार्न सक्नुहुन्छ।

### वास्तविक-समयमा सिक्नुहोस्

उन्नत फ्रेमवर्कहरूले वास्तविक-समयमा सन्दर्भ बुझ्ने र अनुकूल हुने क्षमताहरू उपलब्ध गराउँछन्।

**टोलीहरूले यी कसरी प्रयोग गर्न सक्छन्**: टोलीहरूले एजेन्टहरूले अन्तरक्रियाबाट सिक्ने र आफ्नो व्यवहार गतिशील रूपमा समायोजन गर्ने प्रतिक्रिया चक्रहरू लागू गर्न सक्छन्, जसले क्षमताहरूलाई निरन्तर सुधार र परिष्कृत गर्छ।

**व्यवहारमा यसको काम गर्ने तरिका**: एजेन्टहरूले प्रयोगकर्ताको प्रतिक्रिया, वातावरणीय डेटा र कार्यका नतिजाहरू विश्लेषण गरी आफ्नो ज्ञान आधार अद्यावधिक गर्न, निर्णय प्रक्रियाका एल्गोरिदम समायोजन गर्न र समयसँगै कार्यसम्पादन सुधार्न सक्छन्। यो पुनरावृत्तिमूलक सिकाइ प्रक्रियाले एजेन्टहरूलाई बदलिँदो अवस्था र प्रयोगकर्ताका प्राथमिकताअनुसार अनुकूल हुन सक्षम बनाउँछ र समग्र प्रणालीको प्रभावकारिता बढाउँछ।

## Microsoft Agent Framework र Microsoft Foundry Agent Service बीच के भिन्नता छ?

यी उपायहरूको तुलना गर्ने धेरै तरिका छन्, तर तिनको डिजाइन, क्षमता र लक्षित प्रयोगका आधारमा केही मुख्य भिन्नताहरू हेरौँ:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework ले एजेन्टहरू र बहु-एजेन्ट कार्यप्रवाहहरू निर्माण गर्न SDK हरू उपलब्ध गराउँछ। `FoundryChatClient` यसले तपाईंको अनुप्रयोगलाई Foundry परियोजनामा रहेको मोडेल परिनियोजनसँग जोड्छ; यसले Foundry द्वारा व्यवस्थापित एजेन्ट सिर्जना वा प्रकाशित गर्दैन। कोड र उपकरणहरू कल गर्ने प्रक्रियाभित्र चल्छन् र Azure identity ले कुञ्जीबिनाको पहुँच उपलब्ध गराउँछ।

**प्रयोगका अवस्थाहरू**: उपकरण प्रयोग, बहुचरणीय कार्यप्रवाह र इन्टरप्राइज एकीकरण आवश्यक पर्ने, उत्पादनका लागि तयार AI एजेन्टहरू निर्माण गर्नु।

Microsoft Agent Framework का केही महत्त्वपूर्ण मूल अवधारणाहरू यहाँ छन्:

- **एजेन्टहरू**. `FoundryChatClient` मोडेल क्लाइन्ट हो। यसलाई कल गर्दा `provider.as_agent()` तपाईंको अनुप्रयोगमा नाम, निर्देशन र उपकरणहरूसहित कन्फिगर गरिएको Agent Framework एजेन्ट सिर्जना हुन्छ। एजेन्टले यी काम गर्न सक्छ:
  - **प्रयोगकर्ताका सन्देशहरू प्रशोधन गर्ने** र तपाईंको Foundry परियोजनामा रहेको मोडेल परिनियोजन प्रयोग गरी जवाफहरू सिर्जना गर्ने।
  - **उपकरणहरू कल गर्ने** कुराकानीको सन्दर्भका आधारमा स्वचालित रूपमा।
  - **कुराकानी जारी राख्ने** तपाईंको अनुप्रयोगले उही थ्रेड पुनः प्रयोग गर्दा।

  एजेन्ट कसरी सिर्जना गर्ने भन्ने देखाउने कोडको अंश यहाँ छ:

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

- **उपकरणहरू**. यो फ्रेमवर्कले एजेन्टले स्वचालित रूपमा प्रयोग गर्न सक्ने Python फङ्सनका रूपमा उपकरणहरू परिभाषित गर्न समर्थन गर्छ। एजेन्ट सिर्जना गर्दा उपकरणहरू दर्ता गरिन्छन्:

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

- **बहु-एजेन्ट समन्वय**. तपाईंले फरक विशेषज्ञता भएका धेरै एजेन्टहरू सिर्जना गरी तिनको काम समन्वय गर्न सक्नुहुन्छ:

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

- **Azure Identity एकीकरण**. फ्रेमवर्कले सुरक्षित, कुञ्जीबिनाको प्रमाणीकरणका लागि `AzureCliCredential` (वा `DefaultAzureCredential`) प्रयोग गर्छ, जसले API कुञ्जीहरू सिधै व्यवस्थापन गर्नुपर्ने आवश्यकता हटाउँछ।

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (पहिले Azure AI Agent Service) एजेन्टहरू निर्माण, परिनियोजन र विस्तार गर्नका लागि व्यवस्थापित प्लेटफर्म हो। यसले Microsoft Foundry का समर्थित मोडेल र उपकरणहरूसहित प्रम्प्ट एजेन्ट, आवाजमा आधारित प्रम्प्ट एजेन्ट र होस्ट गरिएका एजेन्टहरूलाई समर्थन गर्छ।

Foundry ले पहिचान, विस्तारक्षमता र अवलोकनीयता उपलब्ध गराउँछ। Foundry ले अर्केस्ट्रेसन व्यवस्थापन गर्छ वा तपाईंको आफ्नै एजेन्ट कोड चलाउँछ भन्ने कुरा तपाईंले रोजेको एजेन्ट प्रकारमा निर्भर हुन्छ।

मुख्य Python नोटबुकले एजेन्टलाई तपाईंको कर्नेलमा चलाउँछ र परियोजनाको Responses API मा अनुरोध पठाउँछ। यसको सट्टा एजेन्ट Foundry मा चलाउन व्यवस्थापित प्रम्प्ट एजेन्ट सिर्जना गर्नुहोस् वा आफ्नो फ्रेमवर्क कोडलाई होस्ट गरिएको एजेन्टका रूपमा परिनियोजन गर्नुहोस्।

### व्यवस्थापित प्रम्प्ट एजेन्ट सिर्जना गर्नुहोस्

भन्दा फरक, `provider.as_agent()`, `project.agents.create_version()` ले तपाईंको परियोजनामा संस्करणसहितको परिभाषा सुरक्षित गर्छ। यो उदाहरणले [पाठ्यक्रम सेटअप](../00-course-setup/README.md)बाटको कन्फिगरेसन प्रयोग गर्छ। यसले एउटै कुराकानीमा मेनु सहायकलाई दुई प्रश्न सोध्छ, त्यसपछि सिर्जना गरेको कुराकानी र संस्करण हटाउँछ।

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

### Microsoft Copilot harness प्रयोग गरेर प्रम्प्ट एजेन्ट सिर्जना गर्नुहोस् (पूर्वावलोकन)

harness भनेको **नयाँ प्रम्प्ट एजेन्ट**, का लागि वैकल्पिक रनटाइम हो; यो अर्को एजेन्ट प्रकार होइन। [harness सिर्जना र आह्वान गर्ने नमुना](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) पूरा गरेपछि [पाठ्यक्रम सेटअप](../00-course-setup/README.md)भण्डारको मूल डाइरेक्टरीबाट चलाउनुहोस्। यसले परियोजनाको endpoint र मोडेल परिनियोजन `.env`मा प्रयोग गर्छ, अद्वितीय नाम भएको प्रम्प्ट एजेन्ट सिर्जना गर्छ, एजेन्ट-विशिष्ट Responses क्लाइन्टमार्फत त्यसलाई आह्वान गर्छ, र त्यसपछि कुराकानी तथा एजेन्ट मेटाउँछ।

यस नमुनाले harness लाई अलग कार्यक्षेत्रमा काल्पनिक यात्रा कार्यक्रम सिर्जना गर्न र पढ्न लगाउँछ। अन्तर्निर्मित कार्यक्षेत्र उपकरणहरू पूर्वनिर्धारित रूपमा सक्षम हुन्छन्, तर मोडेल र उपकरणहरूको उपलब्धता परियोजनाको क्षेत्र र सेवा नीतिमा निर्भर गर्छ। परियोजनालाई **Foundry User**, चाहिन्छ र मोडेलले harness लाई समर्थन गर्ने क्षेत्रमा reasoning र tool calling समर्थन गर्नुपर्छ। पूर्वावलोकन सुविधाहरू परिवर्तन हुन सक्छन् र Microsoft ले उत्पादनका लागि Foundry harness preview सिफारिस गर्दैन। harness लाई स्पष्ट कुराकानी र एजेन्ट-विशिष्ट endpoint चाहिन्छ; यसलाई परियोजना-स्तरको Responses endpoint वा `previous_response_id`.

### होस्ट गरिएको एजेन्ट परिनियोजन गर्नुहोस्

होस्ट गरिएको एजेन्टले तपाईंको फ्रेमवर्क कोड Foundry मा चलाउँछ। माथिको प्रम्प्ट एजेन्ट उदाहरणभन्दा फरक, यो उपायले अनुप्रयोग कोडलाई प्याकेज गरी परिनियोजन गर्छ र यसलाई **Foundry Project Manager** भूमिका, उपयुक्त परियोजना/मोडेल र Application Insights जस्ता होस्ट गरिएका एजेन्टका पूर्वआवश्यकताहरू चाहिन्छ। हालसालैको सुरुदेखि अन्त्यसम्मको सिर्जना, परिनियोजन, आह्वान र सफाइ कार्यप्रवाहका लागि [होस्ट गरिएको एजेन्टको द्रुत सुरुवात](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) र यसको [Microsoft Agent Framework Responses नमुना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) अनुसरण गर्नुहोस्।

विद्यमान [पाठ १४ को LangGraph Responses होस्ट](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ले फ्रेमवर्क कोडले Responses प्रोटोकललाई स्थानीय रूपमा कसरी सेवा दिन सक्छ भन्ने देखाउँछ; यो आफैँमा Foundry परिनियोजन होइन। हेर्नुहोस् [पाठ १६](../16-deploying-scalable-agents/README.md) उत्पादन परिनियोजनका ढाँचाहरूका लागि।

### मुख्य अवधारणाहरू

- **एजेन्ट संस्करण**: Foundry मा भण्डारण गरिएको मोडेल, निर्देशन र उपकरणहरू। एजेन्टलाई नामले सन्दर्भ गर्दा सेवाले प्रत्येक चरणमा त्यो परिभाषा प्रयोग गर्न सक्छ।
- **कुराकानी**: दुवै कलले साझा गर्ने सेवा-पक्षीय इतिहास। यसको ID पुनः प्रयोग गर्दा मेनु सहायकले “त्यो” ले केलाई जनाउँछ भन्ने बुझ्न सक्छ।
- **प्रतिक्रिया**: एउटा चरणको नतिजा, जसमा पाठ र उपकरण कलहरू समावेश हुन सक्छन्। पाठको जवाफका लागि `output_text` पढ्नुहोस्।

हेर्नुहोस् [Microsoft Foundry प्रम्प्ट-एजेन्टको द्रुत सुरुवात](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) सेवा जीवनचक्र र अन्य भाषाका उदाहरणहरूका लागि।

**प्रयोगका अवस्थाहरू**: Microsoft Foundry Agent Service सुरक्षित, विस्तारयोग्य र लचिलो AI एजेन्ट परिनियोजन आवश्यक पर्ने इन्टरप्राइज अनुप्रयोगहरूका लागि डिजाइन गरिएको हो।

## यी उपायहरूबीच के भिन्नता छ?
 
यीबीच केही समानता देखिए पनि तिनको डिजाइन, क्षमता र लक्षित प्रयोगका आधारमा केही मुख्य भिन्नताहरू छन्:
 
- **Microsoft Agent Framework (MAF)**: AI एजेन्टहरू निर्माण गर्न उत्पादनका लागि तयार SDK हो। यसले उपकरण कलिङ, कुराकानी व्यवस्थापन र Azure identity एकीकरणसहित एजेन्टहरू सिर्जना गर्न सुव्यवस्थित API उपलब्ध गराउँछ।
- **Microsoft Foundry Agent Service**: Microsoft Foundry मा एजेन्टहरूका लागि प्लेटफर्म र परिनियोजन सेवा हो। यसले Azure OpenAI, Azure AI Search, Bing Search र कोड कार्यान्वयनजस्ता सेवाहरूसँग अन्तर्निर्मित जडान उपलब्ध गराउँछ।
 
अझै कुन छनोट गर्ने भन्ने निश्चित हुनुहुन्न?

### प्रयोगका अवस्थाहरू
 
केही सामान्य प्रयोगका अवस्थाहरू हेरेर हामी तपाईंलाई मद्दत गर्न सक्छौँ कि हेरौँ:
 
> प्रश्न: म उत्पादनका लागि AI एजेन्ट अनुप्रयोगहरू बनाउँदै छु र छिटो सुरु गर्न चाहन्छु
>

>उत्तर: Microsoft Agent Framework राम्रो विकल्प हो। यसले `FoundryChatClient` मार्फत सरल, Python-शैलीको API उपलब्ध गराउँछ, जसबाट तपाईंले केही लाइन कोडमै उपकरण र निर्देशन भएका एजेन्टहरू परिभाषित गर्न सक्नुहुन्छ।

>प्रश्न: मलाई Search र कोड कार्यान्वयनजस्ता Azure एकीकरणसहित इन्टरप्राइज-स्तरको परिनियोजन चाहिन्छ
>
> A: Microsoft Foundry Agent Service सबैभन्दा उपयुक्त विकल्प हो। यो धेरै मोडेल, Azure AI Search, Bing Search र Azure Functions का लागि निर्मित सुविधाहरू उपलब्ध गराउने प्लेटफर्म सेवा हो। यसले Foundry Portal मा आफ्ना एजेन्टहरू बनाउन र तिनलाई ठूलो स्तरमा डिप्लोय गर्न सजिलो बनाउँछ।
 
> Q: म अझै अलमलमा छु, मलाई एउटा मात्र विकल्प दिनुहोस्
>
> A: आफ्ना एजेन्टहरू बनाउन Microsoft Agent Framework बाट सुरु गर्नुहोस्, अनि उत्पादनमा तिनलाई डिप्लोय र ठूलो स्तरमा विस्तार गर्नुपर्ने बेला Microsoft Foundry Agent Service प्रयोग गर्नुहोस्। यो तरिकाले तपाईंलाई एजेन्टको तर्कमा छिटो सुधार गर्दै उद्यमस्तरको डिप्लोयमेन्टतर्फ स्पष्ट बाटो राख्न दिन्छ।
 
मुख्य भिन्नताहरूलाई तालिकामा सारांश गरौँ:

| फ्रेमवर्क | केन्द्रबिन्दु | मुख्य अवधारणाहरू | प्रयोगका उदाहरणहरू |
| --- | --- | --- | --- |
| Microsoft Agent Framework | टुल कलिङ भएको सुव्यवस्थित एजेन्ट SDK | एजेन्टहरू, टुलहरू, Azure Identity | AI एजेन्टहरू बनाउने, टुल प्रयोग, बहु-चरणीय कार्यप्रवाहहरू |
| Microsoft Foundry Agent Service | लचिला मोडेलहरू, उद्यमस्तरको सुरक्षा, कोड उत्पादन, टुल कलिङ | मोड्युलारिटी, सहकार्य, प्रक्रिया संयोजन | सुरक्षित, विस्तारयोग्य र लचिलो AI एजेन्ट डिप्लोयमेन्ट |

## Microsoft का एजेन्टका प्रकारहरू एक नजरमा

Microsoft ले प्लेटफर्मका आधारमा एजेन्टहरू वर्गीकरण गर्छ, त्यसैले एउटै शब्दले फरक विकल्पहरू जनाउन सक्छ। एउटा प्रश्नबाट सुरु गर्नुहोस्: **संयोजन र रनटाइमको जिम्मा कसको हो — Microsoft को वा तपाईंको?** संयोजन भनेको अब के हुन्छ भन्ने निर्णय गर्नु हो: मोडेल बोलाउने, टुल प्रयोग गर्ने वा काम सुम्पने। रनटाइम भनेको यी चरणहरू कार्यान्वयन गर्ने वातावरण हो।

यस प्रश्नलाई Lesson 01 मा भएका व्यवहारमा आधारित एजेन्टका प्रकारहरूभन्दा अलग राख्नुहोस्। लक्ष्यमा आधारित यात्रा सहायकले विभिन्न Microsoft प्लेटफर्महरू प्रयोग गर्न सक्छ। यहाँ तपाईं त्यसलाई कसरी बनाउने र चलाउने भन्ने छनोट गर्दै हुनुहुन्छ, यसको लक्ष्य परिवर्तन गर्दै हुनुहुन्न। पहिले एजेन्टको कार्यान्वयनको कति भाग तपाईं आफैँले सम्हाल्नुपर्छ भन्ने तय गर्नुहोस्, त्यसपछि प्लेटफर्मका विकल्पहरू तुलना गर्नुहोस्।

### Microsoft 365 Copilot

यदि तपाईंका प्रयोगकर्ताहरू Microsoft 365 Copilot मा काम गर्छन् भने, Copilot को आफ्नै इन्जिन विस्तार गर्ने वा आफ्नै इन्जिन भएको एजेन्ट जोड्ने विकल्प रोज्नुहोस्। दुवै तरिकाले मानिसहरूले काम गर्ने ठाउँमा एजेन्ट उपलब्ध गराउन सक्छन्; मुख्य भिन्नता यसको मोडेल र संयोजनलाई कसले नियन्त्रण गर्छ भन्ने हो।

| प्रकार | यो के हो | कसले चलाउँछ | यसबाट बनाउनुहोस् |
| --- | --- | --- | --- |
| घोषणात्मक एजेन्ट | Copilot को संयोजक र मोडेलमा तपाईंका निर्देशन, ज्ञान र कार्यहरू थप्छ। Microsoft 365 का सुरक्षा, अनुपालन र जिम्मेवार AI आवश्यकताहरू पालना गर्छ। | Microsoft ले Microsoft 365 मा इन्जिन चलाउँछ। एजेन्ट होस्ट गर्ने छुट्टै व्यवस्था आवश्यक छैन। | Agent Builder वा Copilot Studio; समर्थित प्रो-कोड परिदृश्यहरूका लागि हालको सिफारिस Work IQ Dev Tools हो। |
| अनुकूलित इन्जिन एजेन्ट | जटिल, स्वायत्त वा एजेन्ट-देखि-एजेन्ट परिदृश्यहरूका लागि मोडेल, संयोजन, ज्ञान र सीपहरू छनोट गर्न दिन्छ। | तपाईंले छानेको इन्जिन Copilot को निर्मित संयोजनबाहिर चल्छ। अनुकूलित समाधानहरू Microsoft 365 बाहिर होस्ट गर्नुपर्छ; Copilot Studio ले व्यवस्थित विकल्प उपलब्ध गराउँछ। | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework। |

एजेन्ट कुन एपमा देखिन्छ भन्ने आधारमा मात्र छनोट नगर्नुहोस्। Teams वा Outlook मा उपलब्ध अनुभव हुनुको अर्थ एजेन्ट घोषणात्मक नै हो भन्ने हुँदैन। त्यस अनुभवको पछाडि आफ्नै मोडेल र संयोजन चाहिन्छ भने, त्यसको सट्टा अनुकूलित इन्जिन एजेन्ट विचार गर्नुहोस्। अनुकूलित इन्जिन प्रयोग गर्दा आफ्नो समाधानले सुरक्षा, अनुपालन र जिम्मेवार AI का आवश्यकताहरू पूरा गरेको सुनिश्चित गर्ने जिम्मेवारी पनि तपाईंको हुन्छ।

### Microsoft Foundry Agent Service

Azure मा Foundry Agent Service ले कन्फिगरेसन र कोडबीच उस्तै छनोट दिन्छ। निर्देशन, मोडेल र टुलहरूले तपाईंलाई चाहिएको कुरा पूरा गर्छन् भने prompt agent रोज्नुहोस्। तपाईंको अनुप्रयोगले फ्रेमवर्क र संयोजन उपलब्ध गराउनुपर्ने भए hosted agent रोज्नुहोस्।

| प्रकार | यो के हो | कसले चलाउँछ | कहिले छान्ने |
| --- | --- | --- | --- |
| Prompt agent | Responses API मार्फत आह्वान गरिने मोडेल, निर्देशन र टुलहरूको संस्करणयुक्त कन्फिगरेसन। | Foundry ले संयोजन र रनटाइम चलाउँछ। | संयोजन कोड डिप्लोय नगरी सबैभन्दा छिटो उपाय चाहनुहुन्छ। |
| Microsoft Copilot harness भएको prompt agent (पूर्वावलोकन) | वैकल्पिक व्यवस्थित harness रनटाइमसहितको उही prompt-agent प्रकार। | Foundry ले harness र यसको अलग गरिएको कार्यक्षेत्र चलाउँछ। | तपाईंलाई समर्थित बहु-चरणीय फाइल, टुल वा सीपसम्बन्धी काम चाहिन्छ र पूर्वावलोकनका सीमाहरू स्वीकार्य छन्। |
| आवाजमा आधारित prompt agent | Voice Live मार्फत जोडिएको वास्तविक-समयको आवाज एजेन्ट। | Foundry ले आवाज संयोजन व्यवस्थापन गर्छ। | आवाज संयोजन होस्ट नगरी बोलचालमा आधारित अन्तरक्रिया चाहिन्छ। |
| Hosted agent | Microsoft Agent Framework वा LangGraph जस्ता तपाईंका कोड र फ्रेमवर्क कन्टेनरमा चल्ने। | एजेन्टको तर्क तपाईंको स्वामित्वमा हुन्छ; Foundry ले एन्डपोइन्ट, पहिचान, स्केलिङ र अवलोकनयोग्यता उपलब्ध गराउँछ। | तपाईंलाई आफ्नै फ्रेमवर्क, अवस्था, मिडलवेयर वा बहु-एजेन्ट संयोजन चाहिन्छ। यो पाठ्यक्रमको Agent Framework कोडका लागि डिप्लोयमेन्ट मार्ग हो। |

Foundry लाई कल गर्न सेभ गरिएको एजेन्ट आवश्यक हुँदैन। तपाईंको अनुप्रयोगले प्रत्येक अनुरोधमा मोडेल, निर्देशन र टुलहरू उपलब्ध गराउँछ भने Responses API सिधै कल गर्नुहोस्। यो विकल्पलाई सेभ गरिएको prompt agent भन्दा अलग राख्नुहोस्: एजेन्टको परिभाषा संस्करणयुक्त Foundry एजेन्ट स्रोतमा नभई तपाईंको अनुप्रयोगमा रहन्छ।

> [!NOTE]
> Foundry घोषणात्मक कार्यप्रवाहहरू (पूर्वावलोकन) १ डिसेम्बर २०२६ मा अवकाश लिइयो। यसको सट्टा Microsoft Agent Framework प्रयोग गरी कोडमा आधारित संयोजन गर्नुहोस्। यो अवकाशले hosted agent भित्रको कोडमा आधारित संयोजनलाई असर गर्दैन। हेर्नुहोस् [कार्यप्रवाह स्थानान्तरणसम्बन्धी मार्गदर्शन](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — नयाँ एजेन्ट प्रकार होइन, रनटाइम हो

Harness भनेको एजेन्ट लुप चलाउने मोडेल वरिपरिको इन्जिन हो। **Microsoft Copilot harness (पूर्वावलोकन)** ले रनटाइममा अर्को चरण निर्धारण गर्छ, टुलहरू बोलाउँछ, सीपहरू लागू गर्छ, स्यान्डबक्समा फाइलहरूसँग काम गर्छ र उप-एजेन्टहरूलाई काम सुम्पन्छ। Microsoft ले त्यो लुप र स्यान्डबक्स चलाउँछ; तपाईंले ज्ञान, सीप र टुलहरू उपलब्ध गराउनुहुन्छ।

**Foundry मा (सार्वजनिक पूर्वावलोकन)**, २८ अक्टोबर २०२६ मा घोषणा गरिएको harness, prompt agent का लागि वैकल्पिक रनटाइम हो। तपाईंको स्रोत prompt agent नै रहन्छ र तपाईंले त्यसलाई अझै Responses API मार्फत आह्वान गर्नुहुन्छ। यो रनटाइम छनोट गर्दा तपाईंको एजेन्ट hosted agent मा परिणत हुँदैन।

यसले निर्मित फाइल प्रणाली, शेल, वेब-फेच र उप-एजेन्ट टुलहरू थप्छ; साथै समर्थित MCP टुलहरू र फोल्डरका रूपमा प्याक गरिएका पुनःप्रयोगयोग्य सीपहरू, जसमा `SKILL.md`। हरेक कुराकानीले छुट्टै स्यान्डबक्सयुक्त कार्यक्षेत्र पाउँछ। यो अवधारणालाई [Lesson 12 को कन्टेक्स्ट इन्जिनियरिङ](../12-context-engineering/README.md)सँग जोड्नुहोस्: सीपहरूले एजेन्टलाई आफ्नो कामका लागि पुनःप्रयोगयोग्य प्रक्रिया र सहायक सन्दर्भ दिन्छन्।

**Copilot Studio मा (पूर्वावलोकन)**, यो मानक harness को विकल्प हो। स्पष्ट कुराकानीका विषयहरू लेख्नुको सट्टा प्राकृतिक भाषामा एजेन्टको वर्णन गर्नुहोस्। सीपहरूले prompt टुलहरूको ठाउँ लिन्छन्, hooks ले विषयहरूको ठाउँ लिन्छन् र code interpreter पहिलेबाटै समावेश हुन्छ। मेमोरी (पूर्वावलोकन) ले अघिल्ला अन्तरक्रियाबाट सन्दर्भ थप्छ; अन्तर्निहित मेमोरी अवधारणाहरूका लागि [Lesson 13](../13-agent-memory/README.md) हेर्नुहोस्। यी एजेन्टहरू बनाउने, परीक्षण गर्ने, मूल्याङ्कन गर्ने र प्रयोग गर्दा प्रयोगमा आधारित बिलिङमार्फत Copilot Credits खर्च हुन सक्छ।

छनोट गर्नुअघि पूर्वावलोकनका सीमाहरू जाँच गर्नुहोस्। Foundry मा एजेन्ट सिर्जना गर्दा मात्र harness छान्नुहोस्; विद्यमान एजेन्ट बदल्न सकिँदैन र आफ्नै मोडेल प्रयोग गर्ने सुविधा समर्थित छैन। Copilot Studio मा पनि सिर्जना गर्दा नै छनोट गरिन्छ, तर हालको दस्तावेजले मानक-harness एजेन्टबाट harness-सञ्चालित एजेन्ट बनाउन समर्थन गर्छ; फेरि फर्काउने सुविधा समर्थित छैन। दुवै प्लेटफर्ममा स्थानान्तरणका विकल्प उस्तै छन् भनेर नमान्नुहोस्। Microsoft ले उत्पादनका कामभारका लागि Foundry harness पूर्वावलोकन सिफारिस गर्दैन।

### मैले कुन छान्नुपर्छ?

> Q: मेरो एजेन्ट Teams वा Outlook मा छ र Microsoft ले सबै कुरा चलाओस् भन्ने चाहन्छु।
>
> A: Microsoft 365 Copilot को इन्जिन प्रयोग गर्ने घोषणात्मक एजेन्ट छान्नुहोस्।

> Q: Azure मा सबैभन्दा छिटो, नियन्त्रित एजेन्ट चाहिन्छ।
>
> A: Foundry prompt agent बाट सुरु गर्नुहोस्।

> Q: मेरो prompt agent लाई बहु-चरणीय फाइल, टुल र सीपको काम चाहिन्छ र पूर्वावलोकन स्वीकार्य छ।
>
> A: Microsoft Copilot harness भएको prompt agent विचार गर्नुहोस् (पूर्वावलोकन).

> Q: मलाई आफ्नै फ्रेमवर्क, अवस्था, मिडलवेयर वा बहु-एजेन्ट संयोजन चाहिन्छ।
>
> A: Foundry hosted agent छान्नुहोस्।

> Q: मलाई आफ्नै मोडेल र संयोजन चाहिन्छ, तर प्रयोगकर्ताहरूले एजेन्टसँग Microsoft 365 Copilot मा अन्तरक्रिया गर्छन्।
>
> A: अनुकूलित इन्जिन एजेन्ट छान्नुहोस्।

सामान्य नियम: **Microsoft ले दिमाग चलाओस् भन्ने चाहनुहुन्छ? घोषणात्मक वा prompt agent। दिमागको जिम्मा आफैँ लिनु छ? अनुकूलित इन्जिन वा hosted agent.** यहाँ, "दिमाग" भन्नाले संयोजन बुझिन्छ, मोडेल छनोट मात्र होइन।

### ज्ञान परीक्षण

**१. के Microsoft Copilot harness नयाँ एजेन्ट प्रकार हो?**

<details>
<summary>उत्तर</summary>

होइन। यो रनटाइमको छनोट हो; Foundry prompt agent, prompt agent नै रहन्छ।
</details>

**२. कुन Foundry एजेन्ट प्रकारले Microsoft Agent Framework कोड डिप्लोय गर्छ?**

<details>
<summary>उत्तर</summary>

Hosted agent।
</details>

**३. कुन Microsoft 365 एजेन्ट प्रकारले Copilot को आफ्नै संयोजक प्रयोग गर्छ?**

<details>
<summary>उत्तर</summary>

घोषणात्मक एजेन्ट।
</details>

## के म आफ्ना विद्यमान Azure इकोसिस्टमका टुलहरू सिधै एकीकृत गर्न सक्छु, वा छुट्टै समाधान चाहिन्छ?

उत्तर हो, तपाईं आफ्ना विद्यमान Azure इकोसिस्टमका टुलहरू सिधै Microsoft Foundry Agent Service सँग एकीकृत गर्न सक्नुहुन्छ, विशेष गरी यो अन्य Azure सेवाहरूसँग सहज रूपमा काम गर्न बनाइएको छ। उदाहरणका लागि Bing, Azure AI Search र Azure Functions एकीकृत गर्न सक्नुहुन्छ। Microsoft Foundry सँग पनि गहिरो एकीकरण छ।

Microsoft Agent Framework ले पनि Azure सेवाहरूसँग एकीकृत गर्छ `FoundryChatClient` र Azure identity मार्फत, जसले तपाईंलाई एजेन्टका टुलबाट Azure सेवाहरू सिधै कल गर्न दिन्छ।

## नमुना कोडहरू

Foundry नोटबुकका लागि, पूरा गर्नुहोस् [पाठ्यक्रमको सेटअप र साइन-इन जाँचहरू](../00-course-setup/README.md#verify-your-setup)। छुट्टै Azure OpenAI नोटबुकले मोडेललाई सिधै कल गर्छ; त्यहाँ सफलतापूर्वक चल्नुले तपाईंको Foundry परियोजनामा पहुँच छ कि छैन भन्ने जाँच्दैन।

- पोर्टल अभ्यास: [Microsoft Foundry मा एजेन्ट सिर्जना गर्नुहोस्](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot harness सहित Foundry prompt agent सिर्जना गरी आह्वान गर्नुहोस् (पूर्वावलोकन)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Hosted Agent Framework एजेन्ट डिप्लोय गर्नुहोस्](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI एजेन्ट फ्रेमवर्कबारे अझै प्रश्न छन्?

सामेल हुनुहोस् [Microsoft Foundry Discord मा](https://discord.com/invite/ATgtXmAS5D) अन्य शिक्षार्थीहरूसँग भेट्न, कार्यालय समयमा सहभागी हुन र AI एजेन्टसम्बन्धी आफ्ना प्रश्नहरूको उत्तर पाउन।

## सन्दर्भहरू

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework को परिचय</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot का घोषणात्मक र अनुकूलित इन्जिन एजेन्टहरू तुलना गर्नुहोस्</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service को परिचय</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry मा Prompt agent हरू</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Hosted agent डिप्लोय गर्नुहोस्</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework hosted-agent नमुना</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Prompt agent हरूसँग Microsoft Copilot harness प्रयोग गर्नुहोस् (पूर्वावलोकन)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry मा Microsoft Copilot harness को घोषणा (२८ अक्टोबर २०२६)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio मा Microsoft Copilot harness (पूर्वावलोकन)</a>

## अघिल्लो पाठ

[AI एजेन्ट र एजेन्ट प्रयोगका उदाहरणहरूको परिचय](../01-intro-to-ai-agents/README.md)

## अर्को पाठ

[एजेन्टिक डिजाइनका ढाँचाहरू बुझ्दै](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->