[![नियोजन डिझाइन पॅटर्न](../../../translated_images/mr/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(या धड्याचा व्हिडिओ पाहण्यासाठी वरील प्रतिमेवर क्लिक करा)_

# नियोजन डिझाइन

## परिचय

या धड्यात पुढील गोष्टींचा समावेश असेल

* एक स्पष्ट सर्वसमावेशक उद्दिष्ट निश्चित करणे आणि गुंतागुंतीचे कार्य व्यवस्थापित करता येण्याजोग्या कामांमध्ये विभागणे.
* अधिक विश्वासार्ह आणि मशीन-वाचनीय प्रतिसादांसाठी संरचित आउटपुटचा उपयोग करणे.
* गतिशील कामे आणि अनपेक्षित इनपुट हाताळण्यासाठी इव्हेंट-आधारित दृष्टिकोन लागू करणे.

## शिकण्याची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर, तुम्हाला पुढील गोष्टी समजलेल्या असतील:

* AI एजंटसाठी सर्वसमावेशक उद्दिष्ट ओळखणे आणि निश्चित करणे, जेणेकरून काय साध्य करायचे आहे हे त्याला स्पष्टपणे कळेल.
* गुंतागुंतीचे कार्य व्यवस्थापित करता येण्याजोग्या उपकार्यांमध्ये विभागणे आणि त्यांना तार्किक क्रमाने मांडणे.
* एजंटना योग्य साधने (उदा., शोध साधने किंवा डेटा विश्लेषणाची साधने) देणे, ती कधी आणि कशी वापरायची हे ठरवणे आणि उद्भवणाऱ्या अनपेक्षित परिस्थिती हाताळणे.
* उपकार्यांच्या परिणामांचे मूल्यमापन करणे, कामगिरी मोजणे आणि अंतिम आउटपुट सुधारण्यासाठी कृतींची पुनरावृत्ती करणे.

## सर्वसमावेशक उद्दिष्ट निश्चित करणे आणि कार्याचे विभाजन करणे

![उद्दिष्टे आणि कार्ये निश्चित करणे](../../../translated_images/mr/defining-goals-tasks.d70439e19e37c47a.webp)

वास्तविक जगातील बहुतेक कामे एका टप्प्यात पूर्ण करण्यासाठी खूप गुंतागुंतीची असतात. AI एजंटला त्याच्या नियोजनाला आणि कृतींना दिशा देण्यासाठी संक्षिप्त उद्दिष्टाची आवश्यकता असते. उदाहरणार्थ, या उद्दिष्टाचा विचार करा:

    "Generate a 3-day travel itinerary."

हे उद्दिष्ट सांगायला सोपे असले तरी त्यात अजून सुधारणा करणे आवश्यक आहे. उद्दिष्ट जितके स्पष्ट असेल तितके एजंट (आणि त्याच्यासोबत काम करणारे मानव) योग्य परिणाम साध्य करण्यावर अधिक लक्ष केंद्रित करू शकतात—उदाहरणार्थ, विमानाच्या पर्यायांसह, हॉटेलच्या शिफारशींसह आणि उपक्रमांच्या सूचनांसह सर्वसमावेशक प्रवास कार्यक्रम तयार करणे.

### कार्याचे विभाजन

मोठी किंवा गुंतागुंतीची कामे लहान, उद्दिष्ट-केंद्रित उपकार्यांमध्ये विभागल्यास अधिक व्यवस्थापित करता येतात.
प्रवास कार्यक्रमाच्या उदाहरणासाठी, तुम्ही उद्दिष्टाचे पुढील उपकार्यांमध्ये विभाजन करू शकता:

* विमानाचे बुकिंग
* हॉटेलचे बुकिंग
* कार भाड्याने घेणे
* वैयक्तिकरण

त्यानंतर प्रत्येक उपकार्य स्वतंत्र एजंट किंवा प्रक्रियांद्वारे हाताळले जाऊ शकते. एक एजंट सर्वोत्तम विमानभाड्याचे पर्याय शोधण्यात विशेषज्ञ असू शकतो, तर दुसरा हॉटेल बुकिंगवर लक्ष केंद्रित करू शकतो, इत्यादी. समन्वय करणारा किंवा “डाउनस्ट्रीम” एजंट हे परिणाम एकत्र करून अंतिम वापरकर्त्यासाठी एक सुसंगत प्रवास कार्यक्रम तयार करू शकतो.

हा मॉड्यूलर दृष्टिकोन टप्प्याटप्प्याने सुधारणा करण्याचीही संधी देतो. उदाहरणार्थ, तुम्ही खाद्यपदार्थांच्या शिफारशी किंवा स्थानिक उपक्रमांच्या सूचना देण्यासाठी विशेषज्ञ एजंट जोडू शकता आणि कालांतराने प्रवास कार्यक्रम अधिक सुधारू शकता.

### संरचित आउटपुट

मोठे भाषा मॉडेल (LLM) संरचित आउटपुट (उदा. JSON) तयार करू शकतात, जे डाउनस्ट्रीम एजंट किंवा सेवांना विश्लेषित आणि प्रक्रिया करणे सोपे जाते. बहु-एजंट संदर्भात हे विशेषतः उपयुक्त आहे, कारण नियोजनाचे आउटपुट मिळाल्यानंतर आपण या कामांवर कृती करू शकतो.

पुढील Python कोडचा नमुना उद्दिष्टाचे उपकार्यांमध्ये विभाजन करून संरचित योजना तयार करणाऱ्या एका साध्या नियोजन एजंटचे उदाहरण दाखवतो:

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

### बहु-एजंट समन्वयासह नियोजन एजंट

या उदाहरणात, सिमॅंटिक राउटर एजंटला वापरकर्त्याची विनंती मिळते (उदा., "माझ्या सहलीसाठी मला हॉटेलची योजना हवी आहे.").

त्यानंतर नियोजक:

* हॉटेलची योजना प्राप्त करतो: नियोजक वापरकर्त्याचा संदेश घेतो आणि सिस्टम प्रॉम्प्टच्या आधारे (उपलब्ध एजंटच्या तपशिलांसह) संरचित प्रवास योजना तयार करतो.
* एजंट आणि त्यांची साधने सूचीबद्ध करतो: एजंट रजिस्ट्रीमध्ये एजंटची यादी (उदा., विमानप्रवास, हॉटेल, कार भाड्याने घेणे आणि उपक्रम यांसाठी) तसेच ते उपलब्ध करून देत असलेली कार्ये किंवा साधने असतात.
* योजना संबंधित एजंटकडे पाठवतो: उपकार्यांच्या संख्येनुसार, नियोजक एकतर संदेश थेट एखाद्या समर्पित एजंटकडे पाठवतो (एकाच कार्याच्या परिस्थितीसाठी) किंवा बहु-एजंट सहकार्यासाठी ग्रुप चॅट मॅनेजरमार्फत समन्वय साधतो.
* परिणामाचा सारांश देतो: शेवटी, नियोजक स्पष्टतेसाठी तयार केलेल्या योजनेचा सारांश देतो.
पुढील Python कोडचा नमुना या टप्प्यांचे उदाहरण दाखवतो:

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

पुढे दिलेले मागील कोडचे आउटपुट आहे; त्यानंतर तुम्ही हे संरचित आउटपुट `assigned_agent` कडे पाठवण्यासाठी आणि अंतिम वापरकर्त्यासाठी प्रवास योजनेचा सारांश देण्यासाठी वापरू शकता.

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

[Foundry नोटबुकची मांडणी](../00-course-setup/README.md#verify-your-setup) पूर्ण करा, त्यानंतर [नियोजन नोटबुक](./code_samples/07-python-agent-framework.ipynb) चालवा. त्यातील बुकिंग साधने अनुकरण केलेली आहेत; प्रवास सेवा क्रेडेन्शियल्सची आवश्यकता नाही.

### पुनरावृत्तीचे नियोजन

काही कामांसाठी वारंवार संवाद किंवा पुनर्नियोजन आवश्यक असते, ज्यात एका उपकार्याचा परिणाम पुढील उपकार्यावर प्रभाव टाकतो. उदाहरणार्थ, विमान बुक करताना एजंटला अनपेक्षित डेटा स्वरूप आढळल्यास, हॉटेल बुकिंगकडे जाण्यापूर्वी त्याला आपली रणनीती बदलावी लागू शकते.

याव्यतिरिक्त, वापरकर्त्याचा अभिप्राय (उदा. वापरकर्त्याला आधीचे विमान अधिक पसंत असल्याचे ठरवणे) अंशतः पुनर्नियोजनास सुरुवात करू शकतो. हा गतिशील, पुनरावृत्तीचा दृष्टिकोन अंतिम उपाय वास्तविक जगातील मर्यादा आणि बदलत्या वापरकर्ता प्राधान्यांशी जुळतो याची खात्री करतो.

उदा. नमुना कोड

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

अधिक सर्वसमावेशक नियोजनासाठी, गुंतागुंतीची कामे सोडवण्यासाठी Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">ब्लॉग पोस्ट</a> नक्की पहा.

## सारांश

या लेखात आपण उपलब्ध एजंटची निवड गतिशीलपणे करू शकणारा नियोजक कसा तयार करायचा याचे उदाहरण पाहिले. नियोजकाचे आउटपुट कामांचे विभाजन करते आणि एजंटना ती कामे पार पाडता यावीत म्हणून त्यांची नेमणूक करते. कार्य पूर्ण करण्यासाठी आवश्यक असलेल्या फंक्शन्स/साधनांचा एजंटना प्रवेश आहे असे गृहीत धरले आहे. एजंटव्यतिरिक्त, अधिक सानुकूलनासाठी तुम्ही प्रतिबिंब, सारांशकार आणि राउंड-रॉबिन चॅट यांसारखे इतर नमुने समाविष्ट करू शकता.

## अतिरिक्त संसाधने

Magentic One - गुंतागुंतीची कामे सोडवणारी एक सर्वसाधारण बहु-एजंट प्रणाली, जिने अनेक आव्हानात्मक एजंटिक बेंचमार्कवर प्रभावी परिणाम मिळवले आहेत. संदर्भ: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. या अंमलबजावणीत ऑर्केस्ट्रेटर कार्य-विशिष्ट योजना तयार करतो आणि ही कामे उपलब्ध एजंटकडे सोपवतो. नियोजनाव्यतिरिक्त, ऑर्केस्ट्रेटर कामाच्या प्रगतीवर लक्ष ठेवण्यासाठी ट्रॅकिंग यंत्रणाही वापरतो आणि आवश्यकतेनुसार पुन्हा योजना आखतो.

### नियोजन डिझाइन पॅटर्नबद्दल आणखी प्रश्न आहेत?

इतर शिकणाऱ्यांना भेटण्यासाठी, कार्यालयीन वेळेत सहभागी होण्यासाठी आणि तुमच्या AI एजंटविषयीच्या प्रश्नांची उत्तरे मिळवण्यासाठी [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) मध्ये सहभागी व्हा.

## मागील धडा

[विश्वासार्ह AI एजंट तयार करणे](../06-building-trustworthy-agents/README.md)

## पुढील धडा

[बहु-एजंट डिझाइन पॅटर्न](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->