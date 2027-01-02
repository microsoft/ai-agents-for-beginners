[![योजना डिजाइन प्रतिमान](../../../translated_images/ne/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(माथिको छविमा क्लिक गरेर यस पाठको भिडियो हेर्नुहोस्)_

# योजना डिजाइन

## परिचय

यस पाठमा समेटिने विषयहरू

* स्पष्ट समग्र लक्ष्य परिभाषित गर्ने र जटिल कार्यलाई व्यवस्थापनयोग्य कार्यहरूमा विभाजन गर्ने।
* थप भरपर्दो र मेसिनले पढ्न सक्ने प्रतिक्रियाका लागि संरचित आउटपुटको उपयोग गर्ने।
* गतिशील कार्यहरू र अप्रत्याशित इनपुटहरू सम्हाल्न घटना-सञ्चालित दृष्टिकोण लागू गर्ने।

## सिकाइका लक्ष्यहरू

यो पाठ पूरा गरेपछि, तपाईंले निम्न कुराहरू बुझ्नुहुनेछ:

* एआई एजेन्टका लागि समग्र लक्ष्य पहिचान गरी तय गर्ने, ताकि उसलाई के हासिल गर्नुपर्ने हो भन्ने स्पष्ट होस्।
* जटिल कार्यलाई व्यवस्थापनयोग्य उपकार्यहरूमा विभाजन गर्ने र तिनलाई तार्किक क्रममा व्यवस्थित गर्ने।
* एजेन्टहरूलाई उपयुक्त उपकरणहरू उपलब्ध गराउने (जस्तै, खोज उपकरण वा डेटा विश्लेषण उपकरण), ती कहिले र कसरी प्रयोग गर्ने भन्ने निर्णय गर्ने, र आइपर्ने अप्रत्याशित अवस्थाहरू सम्हाल्ने।
* उपकार्यका नतिजाहरू मूल्याङ्कन गर्ने, कार्यसम्पादन मापन गर्ने र अन्तिम आउटपुट सुधार्नका लागि कार्यहरूमा पुनरावृत्ति गर्ने।

## समग्र लक्ष्य परिभाषित गर्ने र कार्यलाई विभाजन गर्ने

![लक्ष्य र कार्यहरू परिभाषित गर्ने](../../../translated_images/ne/defining-goals-tasks.d70439e19e37c47a.webp)

वास्तविक संसारका धेरैजसो कार्यहरू एउटै चरणमा पूरा गर्न निकै जटिल हुन्छन्। एआई एजेन्टलाई आफ्नो योजना र कार्यहरूलाई मार्गदर्शन गर्ने संक्षिप्त उद्देश्य चाहिन्छ। उदाहरणका लागि, यो लक्ष्य विचार गर्नुहोस्:

    "Generate a 3-day travel itinerary."

यो लक्ष्य बताउन सरल भए पनि, यसलाई अझ परिष्कृत गर्न आवश्यक छ। लक्ष्य जति स्पष्ट हुन्छ, एजेन्टले त्यति नै राम्रोसँग (र कुनै पनि मानव सहकार्यकर्ताले) उडानका विकल्पहरू, होटलका सिफारिसहरू र गतिविधिका सुझावहरू समेटिएको विस्तृत यात्रा-योजना बनाउनेजस्ता सही नतिजा हासिल गर्न ध्यान केन्द्रित गर्न सक्छन्।

### कार्य विभाजन

ठूला वा जटिल कार्यहरूलाई साना, लक्ष्यकेन्द्रित उपकार्यहरूमा विभाजन गर्दा व्यवस्थापन गर्न सजिलो हुन्छ।
यात्रा-योजनाको उदाहरणका लागि, तपाईं लक्ष्यलाई यसरी विभाजन गर्न सक्नुहुन्छ:

* उडान बुकिङ
* होटल बुकिङ
* कार भाडामा लिने
* व्यक्तिगत आवश्यकताअनुसार बनाउने

त्यसपछि प्रत्येक उपकार्य विशेष एजेन्ट वा प्रक्रियाद्वारा पूरा गर्न सकिन्छ। एउटा एजेन्टले उत्कृष्ट उडान सम्झौताहरू खोज्नमा विशेषज्ञता हासिल गर्न सक्छ, अर्कोले होटल बुकिङमा ध्यान दिन सक्छ, र यस्तै गरी अघि बढ्न सक्छ। त्यसपछि समन्वयकारी वा “डाउनस्ट्रीम” एजेन्टले यी नतिजाहरूलाई अन्तिम प्रयोगकर्ताका लागि एउटै सुसंगत यात्रा-योजनामा समेट्न सक्छ।

यो मोड्युलर दृष्टिकोणले चरणबद्ध सुधारहरू पनि सम्भव बनाउँछ। उदाहरणका लागि, तपाईंले खाना सिफारिस वा स्थानीय गतिविधिका सुझावका लागि विशेष एजेन्टहरू थप्न र समयसँगै यात्रा-योजनालाई परिष्कृत गर्न सक्नुहुन्छ।

### संरचित आउटपुट

ठूला भाषा मोडेलहरू (LLMs) ले संरचित आउटपुट उत्पन्न गर्न सक्छन् (जस्तै, JSON) जसलाई डाउनस्ट्रीम एजेन्ट वा सेवाहरूले विश्लेषण र प्रशोधन गर्न सजिलो हुन्छ। यो विशेष गरी बहु-एजेन्ट परिवेशमा उपयोगी हुन्छ, जहाँ योजना आउटपुट प्राप्त भएपछि हामी यी कार्यहरू गर्न सक्छौँ।

निम्न Python कोडले लक्ष्यलाई उपकार्यहरूमा विभाजन गरी संरचित योजना उत्पन्न गर्ने सरल योजना एजेन्ट देखाउँछ:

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

यस उदाहरणमा, Semantic Router Agent ले प्रयोगकर्ताको अनुरोध प्राप्त गर्छ (जस्तै, “मलाई मेरो यात्राका लागि होटल योजना चाहिन्छ।”).

त्यसपछि योजनाकारले:

* होटल योजना प्राप्त गर्छ: योजनाकारले प्रयोगकर्ताको सन्देश लिन्छ र प्रणाली प्रम्प्टका आधारमा (उपलब्ध एजेन्टहरूको विवरणसहित), संरचित यात्रा योजना उत्पन्न गर्छ।
* एजेन्टहरू र तिनका उपकरणहरूको सूची बनाउँछ: एजेन्ट रजिस्ट्रीमा एजेन्टहरूको सूची हुन्छ (जस्तै, उडान, होटल, कार भाडा र गतिविधिहरूका लागि) साथै तिनीहरूले उपलब्ध गराउने प्रकार्य वा उपकरणहरू पनि हुन्छन्।
* योजनालाई सम्बन्धित एजेन्टहरूकहाँ पठाउँछ: उपकार्यहरूको सङ्ख्याका आधारमा, योजनाकारले सन्देश सिधै समर्पित एजेन्टकहाँ पठाउँछ (एकल-कार्यका अवस्थाहरूमा) वा बहु-एजेन्ट सहकार्यका लागि समूह च्याट प्रबन्धकमार्फत समन्वय गर्छ।
* नतिजाको सारांश दिन्छ: अन्त्यमा, योजनाकारले स्पष्टताका लागि उत्पन्न योजनाको सारांश दिन्छ।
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

अघिल्लो कोडबाट प्राप्त आउटपुट तल छ; त्यसपछि तपाईं यो संरचित आउटपुटलाई मार्गनिर्देशन गर्न प्रयोग गर्न सक्नुहुन्छ `assigned_agent` र अन्तिम प्रयोगकर्ताका लागि यात्रा योजनाको सारांश दिन।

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

पूरा गर्नुहोस् [Foundry नोटबुक सेटअप](../00-course-setup/README.md#verify-your-setup)त्यसपछि चलाउनुहोस् [योजना नोटबुक](./code_samples/07-python-agent-framework.ipynb)। यसका बुकिङ उपकरणहरू सिमुलेट गरिएका छन्; कुनै यात्रा सेवा प्रमाणपत्र आवश्यक पर्दैन।

### पुनरावृत्त योजना

केही कार्यहरूमा एकपछि अर्को संवाद वा पुनःयोजना आवश्यक हुन्छ, जहाँ एउटा उपकार्यको नतिजाले अर्को उपकार्यलाई प्रभावित गर्छ। उदाहरणका लागि, उडान बुक गर्ने क्रममा एजेन्टले अप्रत्याशित डेटा ढाँचा पत्ता लगाएमा, होटल बुकिङ अघि बढाउनुअघि आफ्नो रणनीति अनुकूल बनाउनुपर्ने हुन सक्छ।

यसका अतिरिक्त, प्रयोगकर्ताको प्रतिक्रियाले (जस्तै, कुनै व्यक्तिले पहिलेको उडान रोज्ने निर्णय गर्नु) आंशिक पुनःयोजना सुरु गर्न सक्छ। यो गतिशील, पुनरावृत्त दृष्टिकोणले अन्तिम समाधान वास्तविक संसारका सीमितता र बदलिँदो प्रयोगकर्ता प्राथमिकतासँग मेल खाने सुनिश्चित गर्छ।

उदाहरणका लागि नमुना कोड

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

अझ विस्तृत योजना बनाउन Magnetic One हेर्नुहोस् <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">ब्लगपोस्ट</a> जटिल कार्यहरू समाधान गर्न।

## सारांश

यस लेखमा, उपलब्ध परिभाषित एजेन्टहरू गतिशील रूपमा चयन गर्न सक्ने योजनाकार कसरी बनाउन सकिन्छ भन्ने उदाहरण हेर्‍यौँ। योजनाकारको आउटपुटले कार्यहरूलाई विभाजन गर्छ र तिनलाई कार्यान्वयन गर्न सकिने गरी एजेन्टहरू तोक्छ। एजेन्टहरूसँग कार्यहरू पूरा गर्न आवश्यक/उपकरणहरूमा पहुँच छ भन्ने मानिएको छ। एजेन्टहरूका अतिरिक्त, थप अनुकूलनका लागि तपाईं प्रतिबिम्ब, सारांशकर्ता र राउन्ड-रोबिन च्याटजस्ता अन्य प्रतिमानहरू पनि समावेश गर्न सक्नुहुन्छ।

## थप स्रोतहरू

Magentic One — जटिल कार्यहरू समाधान गर्ने सामान्य प्रयोजनको बहु-एजेन्ट प्रणाली, जसले विभिन्न चुनौतीपूर्ण एजेन्टिक बेन्चमार्कहरूमा प्रभावशाली नतिजा हासिल गरेको छ। सन्दर्भ: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>। यस कार्यान्वयनमा, संयोजकले कार्य-विशिष्ट योजनाहरू बनाउँछ र यी कार्यहरू उपलब्ध एजेन्टहरूलाई सुम्पन्छ। योजना बनाउनुका साथै, संयोजकले कार्यको प्रगति निगरानी गर्न ट्र्याकिङ प्रणाली पनि प्रयोग गर्छ र आवश्यकताअनुसार पुनःयोजना बनाउँछ।

### योजना डिजाइन प्रतिमानबारे थप प्रश्न छन्?

सामेल हुनुहोस् [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) अन्य सिक्नेहरूसँग भेट्न, कार्यालय समयका सत्रहरूमा सहभागी हुन र आफ्ना एआई एजेन्टसम्बन्धी प्रश्नहरूको उत्तर पाउन।

## अघिल्लो पाठ

[विश्वसनीय एआई एजेन्टहरू निर्माण गर्ने](../06-building-trustworthy-agents/README.md)

## अर्को पाठ

[बहु-एजेन्ट डिजाइन प्रतिमान](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->