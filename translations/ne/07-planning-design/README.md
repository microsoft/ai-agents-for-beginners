[![योजना डिजाइन ढाँचा](../../../translated_images/ne/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(यो पाठको भिडियो हेर्न माथिको तस्बिरमा क्लिक गर्नुहोस्)_

# योजना डिजाइन

## परिचय

यस पाठमा समेटिने विषयहरू

* स्पष्ट समग्र लक्ष्य परिभाषित गर्ने र जटिल कार्यलाई व्यवस्थित गर्न सकिने कार्यहरूमा विभाजन गर्ने।
* अझ भरपर्दो र मेसिनले पढ्न सक्ने जवाफहरूका लागि संरचित आउटपुटको उपयोग गर्ने।
* गतिशील कार्यहरू र अप्रत्याशित इनपुटहरू सम्हाल्न घटना-आधारित दृष्टिकोण लागू गर्ने।

## सिकाइका लक्ष्यहरू

यो पाठ पूरा गरेपछि, तपाईंले निम्न कुराहरू बुझ्नुहुनेछ:

* AI एजेन्टका लागि समग्र लक्ष्य पहिचान गरी तय गर्ने र उसलाई के हासिल गर्नुपर्छ भन्ने कुरा स्पष्ट रूपमा थाहा छ भनी सुनिश्चित गर्ने।
* जटिल कार्यलाई व्यवस्थित गर्न सकिने उपकार्यहरूमा विभाजन गर्ने र तिनलाई तार्किक क्रममा व्यवस्थित गर्ने।
* एजेन्टहरूलाई उपयुक्त उपकरणहरू (जस्तै, खोज उपकरण वा डेटा विश्लेषण उपकरण) प्रदान गर्ने, ती कहिले र कसरी प्रयोग गर्ने भन्ने निर्णय गर्ने, र उत्पन्न हुने अप्रत्याशित अवस्थाहरू सम्हाल्ने।
* उपकार्यका नतिजाहरूको मूल्याङ्कन गर्ने, कार्यसम्पादन मापन गर्ने, र अन्तिम आउटपुट सुधार्नका लागि कार्यहरूमा पुनरावृत्ति गर्ने।

## समग्र लक्ष्य परिभाषित गर्ने र कार्यलाई विभाजन गर्ने

![लक्ष्य र कार्यहरू परिभाषित गर्ने](../../../translated_images/ne/defining-goals-tasks.d70439e19e37c47a.webp)

वास्तविक संसारका धेरैजसो कार्यहरू एउटै चरणमा पूरा गर्न निकै जटिल हुन्छन्। AI एजेन्टलाई आफ्नो योजना र कार्यहरू निर्देशित गर्न एउटा संक्षिप्त उद्देश्य चाहिन्छ। उदाहरणका लागि, यो लक्ष्यलाई विचार गर्नुहोस्:

    "Generate a 3-day travel itinerary."

यो लक्ष्य भन्न सजिलो भए पनि, यसलाई अझ परिष्कृत गर्न आवश्यक छ। लक्ष्य जति स्पष्ट हुन्छ, एजेन्ट (र कुनै पनि मानव सहकर्मीहरू) ले उति राम्रोसँग सही नतिजा हासिल गर्न ध्यान केन्द्रित गर्न सक्छन्, जस्तै उडान विकल्पहरू, होटलका सुझावहरू र गतिविधिका सिफारिसहरू समेटिएको विस्तृत यात्रा कार्यक्रम तयार गर्नु।

### कार्य विघटन

ठूला वा जटिल कार्यहरूलाई साना, लक्ष्य-उन्मुख उपकार्यहरूमा विभाजन गर्दा तिनलाई व्यवस्थापन गर्न सजिलो हुन्छ।
यात्रा कार्यक्रमको उदाहरणमा, तपाईं लक्ष्यलाई यसरी विभाजन गर्न सक्नुहुन्छ:

* उडान बुकिङ
* होटल बुकिङ
* कार भाडामा लिने
* व्यक्तिगत आवश्यकताअनुसार बनाउने

त्यसपछि प्रत्येक उपकार्यलाई समर्पित एजेन्ट वा प्रक्रियाद्वारा पूरा गर्न सकिन्छ। एउटा एजेन्टले सबैभन्दा राम्रो उडानको प्रस्ताव खोज्न विशेष ध्यान दिन सक्छ, अर्कोले होटल बुकिङमा ध्यान दिन सक्छ, र यस्तै। त्यसपछि समन्वय गर्ने वा “तल्लो तहको” एजेन्टले यी नतिजाहरूलाई एकै ठाउँमा मिलाएर अन्तिम प्रयोगकर्ताका लागि सुसंगत यात्रा कार्यक्रम तयार गर्न सक्छ।

यो मोड्युलर दृष्टिकोणले क्रमिक सुधारहरू पनि गर्न दिन्छ। उदाहरणका लागि, तपाईंले खानाका सिफारिस वा स्थानीय गतिविधिका सुझावहरूका लागि विशेष एजेन्टहरू थप्न र समयक्रममा यात्रा कार्यक्रमलाई परिष्कृत गर्न सक्नुहुन्छ।

### संरचित आउटपुट

ठूला भाषा मोडेलहरू (LLM) ले संरचित आउटपुट (जस्तै, JSON) सिर्जना गर्न सक्छन्, जसलाई तल्लो तहका एजेन्ट वा सेवाहरूले विश्लेषण र प्रशोधन गर्न सजिलो हुन्छ। यो बहु-एजेन्ट परिवेशमा विशेष उपयोगी हुन्छ, जहाँ योजना आउटपुट प्राप्त भएपछि हामी यी कार्यहरू गर्न सक्छौँ।

निम्न Python कोड स्निपेटले लक्ष्यलाई उपकार्यहरूमा विभाजन गरी संरचित योजना सिर्जना गर्ने सरल योजना एजेन्ट देखाउँछ:

```python
from pydantic import BaseModel
from enum import Enum
from typing import List, Optional, Union
import json
import os
from typing import Optional
from pprint import pprint
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model
class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum  # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Define the user message
system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Provide your response in JSON format with the following structure:
{'main_task': 'Plan a family trip from Singapore to Melbourne.',
 'subtasks': [{'assigned_agent': 'flight_booking',
               'task_details': 'Book round-trip flights from Singapore to '
                               'Melbourne.'}
    Below are the available agents specialised in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text
pprint(json.loads(response_content))
```

### बहु-एजेन्ट संयोजनसहितको योजना एजेन्ट

यस उदाहरणमा, Semantic Router Agent ले प्रयोगकर्ताको अनुरोध प्राप्त गर्छ (जस्तै, "मलाई आफ्नो यात्राका लागि होटल योजना चाहिन्छ।")।

त्यसपछि योजनाकारले:

* होटल योजना प्राप्त गर्छ: योजनाकारले प्रयोगकर्ताको सन्देश लिन्छ र प्रणाली प्रम्प्टका आधारमा (उपलब्ध एजेन्टहरूको विवरणसहित) संरचित यात्रा योजना तयार गर्छ।
* एजेन्टहरू र तिनका उपकरणहरूको सूची बनाउँछ: एजेन्ट रजिस्ट्रीमा एजेन्टहरूको सूची (जस्तै, उडान, होटल, कार भाडा र गतिविधिहरूका लागि) साथै तिनले प्रदान गर्ने प्रकार्य वा उपकरणहरू हुन्छन्।
* योजनालाई सम्बन्धित एजेन्टहरूकहाँ पठाउँछ: उपकार्यहरूको सङ्ख्याअनुसार, योजनाकारले सन्देश सीधै समर्पित एजेन्टकहाँ पठाउँछ (एकल-कार्यका अवस्थाहरूमा) वा बहु-एजेन्ट सहकार्यका लागि समूह च्याट प्रबन्धकमार्फत समन्वय गर्छ।
* नतिजाको सारांश प्रस्तुत गर्छ: अन्त्यमा, योजनाकारले स्पष्टताका लागि तयार गरिएको योजनाको सारांश प्रस्तुत गर्छ।
निम्न Python कोड नमुनाले यी चरणहरू देखाउँछ:

```python

from pydantic import BaseModel

from enum import Enum
from typing import List, Optional, Union

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model

class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool
import json
import os
from typing import Optional

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the client

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

from pprint import pprint

# Define the user message

system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text

# Print the response content after loading it as JSON

pprint(json.loads(response_content))
```

अघिल्लो कोडबाट प्राप्त आउटपुट तल दिइएको छ। त्यसपछि तपाईं यो संरचित आउटपुटलाई `assigned_agent` मा पठाउन र अन्तिम प्रयोगकर्तालाई यात्रा योजनाको सारांश दिन प्रयोग गर्न सक्नुहुन्छ।

```json
{
    "is_greeting": "False",
    "main_task": "Plan a family trip from Singapore to Melbourne.",
    "subtasks": [
        {
            "assigned_agent": "flight_booking",
            "task_details": "Book round-trip flights from Singapore to Melbourne."
        },
        {
            "assigned_agent": "hotel_booking",
            "task_details": "Find family-friendly hotels in Melbourne."
        },
        {
            "assigned_agent": "car_rental",
            "task_details": "Arrange a car rental suitable for a family of four in Melbourne."
        },
        {
            "assigned_agent": "activities_booking",
            "task_details": "List family-friendly activities in Melbourne."
        },
        {
            "assigned_agent": "destination_info",
            "task_details": "Provide information about Melbourne as a travel destination."
        }
    ]
}
```

[Foundry नोटबुक सेटअप](../00-course-setup/README.md#verify-your-setup) पूरा गर्नुहोस्, त्यसपछि [योजना नोटबुक](./code_samples/07-python-agent-framework.ipynb) चलाउनुहोस्। यसका बुकिङ उपकरणहरू सिमुलेट गरिएका छन्; कुनै पनि यात्रा सेवा प्रमाणहरू आवश्यक पर्दैन।

### पुनरावृत्तीय योजना

केही कार्यहरूमा एकपछि अर्को संवाद वा पुनःयोजना आवश्यक हुन्छ, जहाँ एउटा उपकार्यको नतिजाले अर्को उपकार्यलाई प्रभावित गर्छ। उदाहरणका लागि, उडान बुक गर्ने क्रममा एजेन्टले अप्रत्याशित डेटा ढाँचा फेला पारेमा, होटल बुकिङमा अघि बढ्नुअघि आफ्नो रणनीति परिवर्तन गर्नुपर्ने हुन सक्छ।

साथै, प्रयोगकर्ताको प्रतिक्रिया (जस्तै, कसैले आफूलाई पहिलेको उडान मनपर्ने बताउनु) ले आंशिक पुनःयोजना सुरु गर्न सक्छ। यो गतिशील, पुनरावृत्तीय दृष्टिकोणले अन्तिम समाधान वास्तविक संसारका सीमाहरू र विकसित हुँदै जाने प्रयोगकर्ताका प्राथमिकतासँग मेल खान्छ भन्ने सुनिश्चित गर्छ।

उदाहरणका लागि कोड नमुना

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
#.. same as previous code and pass on the user history, current plan

system_prompt = """You are a planner agent to optimize the
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(
    input=user_message,
    instructions=system_prompt,
    context=f"Previous travel plan - {TravelPlan}",
)
# .. re-plan and send the tasks to respective agents
```

अझ विस्तृत योजना बनाउन जटिल कार्यहरू समाधान गर्ने Magnetic One को <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">ब्लग पोस्ट</a> हेर्नुहोस्।

## सारांश

यस लेखमा, उपलब्ध परिभाषित एजेन्टहरूलाई गतिशील रूपमा चयन गर्न सक्ने योजनाकार कसरी बनाउन सकिन्छ भन्ने उदाहरण हेर्‍यौँ। योजनाकारको आउटपुटले कार्यहरूलाई उपकार्यमा विभाजन गरी एजेन्टहरूलाई तोक्छ, ताकि तिनलाई कार्यान्वयन गर्न सकियोस्। कार्य गर्न आवश्यक पर्ने प्रकार्यहरू/उपकरणहरू एजेन्टहरूसँग उपलब्ध छन् भन्ने मानिएको छ। एजेन्टहरूका अतिरिक्त, अझ अनुकूलित गर्न तपाईंले प्रतिबिम्ब, सारांशकर्ता र राउन्ड रोबिन च्याटजस्ता अन्य ढाँचाहरू पनि समावेश गर्न सक्नुहुन्छ।

## थप स्रोतहरू

Magentic One - जटिल कार्यहरू समाधान गर्ने एक सामान्य प्रयोजनको बहु-एजेन्ट प्रणाली, जसले धेरै चुनौतीपूर्ण एजेन्टिक बेन्चमार्कहरूमा प्रभावशाली नतिजा हासिल गरेको छ। सन्दर्भ: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>। यस कार्यान्वयनमा, संयोजकले कार्य-विशिष्ट योजनाहरू तयार गर्छ र यी कार्यहरू उपलब्ध एजेन्टहरूलाई सुम्पन्छ। योजना बनाउनुका साथै, संयोजकले कार्यको प्रगति अनुगमन गर्न ट्र्याकिङ संयन्त्र पनि प्रयोग गर्छ र आवश्यकतानुसार योजना पुनः बनाउँछ।

### योजना डिजाइन ढाँचाबारे थप प्रश्नहरू छन्?

अन्य सिक्नेहरूसँग भेट्न, कार्यालय समयका सत्रहरूमा सहभागी हुन र आफ्ना AI एजेन्टसम्बन्धी प्रश्नहरूको जवाफ पाउन [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) मा सामेल हुनुहोस्।

## अघिल्लो पाठ

[विश्वसनीय AI एजेन्टहरू निर्माण गर्ने](../06-building-trustworthy-agents/README.md)

## अर्को पाठ

[बहु-एजेन्ट डिजाइन ढाँचा](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->