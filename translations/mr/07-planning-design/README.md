[![नियोजन डिझाइन पॅटर्न](../../../translated_images/mr/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(या धड्याचा व्हिडिओ पाहण्यासाठी वरील प्रतिमेवर क्लिक करा)_

# नियोजन डिझाइन

## परिचय

या धड्यात आपण पाहणार आहोत

* एक स्पष्ट सर्वसाधारण उद्दिष्ट निश्चित करणे आणि गुंतागुंतीचे कार्य व्यवस्थापित करता येतील अशा कामांमध्ये विभागणे.
* अधिक विश्वासार्ह आणि मशीन-वाचनीय प्रतिसादांसाठी संरचित आउटपुटचा लाभ घेणे.
* बदलत्या कार्यांचा आणि अनपेक्षित इनपुटचा सामना करण्यासाठी इव्हेंट-आधारित दृष्टिकोन वापरणे.

## शिकण्याची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर, तुम्हाला पुढील गोष्टी समजतील:

* एआय एजंटसाठी सर्वसाधारण उद्दिष्ट ओळखणे आणि निश्चित करणे, जेणेकरून त्याला काय साध्य करायचे आहे हे स्पष्टपणे कळेल.
* गुंतागुंतीचे कार्य व्यवस्थापित करता येतील अशा उपकार्यांमध्ये विभागणे आणि त्यांची तार्किक क्रमाने मांडणी करणे.
* एजंटना योग्य साधने उपलब्ध करून देणे (उदा., शोध साधने किंवा डेटा विश्लेषणाची साधने)ती कधी आणि कशी वापरायची हे ठरवणे आणि उद्भवणाऱ्या अनपेक्षित परिस्थिती हाताळणे.
* उपकार्यांचे परिणाम तपासणे, कामगिरी मोजणे आणि अंतिम आउटपुट सुधारण्यासाठी कृतींमध्ये पुनरावृत्तीने बदल करणे.

## सर्वसाधारण उद्दिष्ट निश्चित करणे आणि कार्याची विभागणी करणे

![उद्दिष्टे आणि कार्ये निश्चित करणे](../../../translated_images/mr/defining-goals-tasks.d70439e19e37c47a.webp)

वास्तविक जगातील बहुतेक कार्ये एका टप्प्यात पूर्ण करण्यासाठी खूप गुंतागुंतीची असतात. एआय एजंटला त्याच्या नियोजनाला आणि कृतींना दिशा देण्यासाठी संक्षिप्त उद्दिष्टाची गरज असते. उदाहरणार्थ, हे उद्दिष्ट विचारात घ्या:

    "Generate a 3-day travel itinerary."

हे सांगायला सोपे असले, तरी त्यात अजून सुधारणा करण्याची गरज आहे. उद्दिष्ट जितके स्पष्ट असेल, तितका एजंट (आणि त्याच्यासोबत काम करणारे मानव) योग्य परिणाम साध्य करण्यावर अधिक लक्ष केंद्रित करू शकतात; उदाहरणार्थ, विमानांच्या पर्यायांसह, हॉटेलच्या शिफारशींसह आणि उपक्रमांच्या सूचनांसह सर्वसमावेशक प्रवास-आराखडा तयार करणे.

### कार्याची विभागणी

मोठी किंवा गुंतागुंतीची कार्ये लहान, उद्दिष्ट-केंद्रित उपकार्यांमध्ये विभागल्यास अधिक व्यवस्थापित करता येतात.
प्रवास-आराखड्याच्या उदाहरणासाठी, तुम्ही उद्दिष्टाची पुढील उपकार्यांमध्ये विभागणी करू शकता:

* विमानाचे तिकीट बुक करणे
* हॉटेल बुक करणे
* गाडी भाड्याने घेणे
* वैयक्तिक गरजांनुसार रूपांतर

त्यानंतर प्रत्येक उपकार्य स्वतंत्र एजंट किंवा प्रक्रियांद्वारे हाताळता येते. एक एजंट सर्वोत्तम विमानभाडे शोधण्यात विशेष प्रावीण्य मिळवू शकतो, तर दुसरा हॉटेल बुकिंगवर लक्ष केंद्रित करतो, वगैरे. समन्वय साधणारा किंवा “पुढील टप्प्यातील” एजंट हे परिणाम एकत्र करून अंतिम वापरकर्त्यासाठी एक सुसंगत प्रवास-आराखडा तयार करू शकतो.

या मॉड्यूलर दृष्टिकोनामुळे टप्प्याटप्प्याने सुधारणा करणेही शक्य होते. उदाहरणार्थ, तुम्ही खाद्यपदार्थांच्या शिफारशी किंवा स्थानिक उपक्रमांच्या सूचना देणारे विशेष एजंट जोडू शकता आणि कालांतराने प्रवास-आराखडा अधिक चांगला करू शकता.

### संरचित आउटपुट

मोठे भाषा मॉडेल (LLM) संरचित आउटपुट तयार करू शकतात (उदा., JSON) जे पुढील टप्प्यातील एजंट किंवा सेवांना विश्लेषित आणि प्रक्रिया करणे अधिक सोपे जाते. बहु-एजंट संदर्भात हे विशेषतः उपयुक्त आहे; नियोजनाचे आउटपुट मिळाल्यानंतर आपण या कार्यांवर कृती करू शकतो.

खालील Python कोडचा तुकडा उपकार्यांमध्ये उद्दिष्टाची विभागणी करणारा आणि संरचित आराखडा तयार करणारा साधा नियोजन एजंट दाखवतो:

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

या उदाहरणात, Semantic Router Agent ला वापरकर्त्याची विनंती मिळते (उदा., “माझ्या सहलीसाठी मला हॉटेलचा आराखडा हवा आहे.”).

त्यानंतर नियोजक:

* हॉटेलचा आराखडा तयार करतो: नियोजक वापरकर्त्याचा संदेश घेतो आणि सिस्टम प्रॉम्प्टच्या आधारे (उपलब्ध एजंट्सच्या तपशीलांसह)संरचित प्रवास-आराखडा तयार करतो.
* एजंट आणि त्यांची साधने सूचीबद्ध करतो: एजंट रजिस्ट्रीमध्ये एजंट्सची यादी असते (उदा., विमानप्रवास, हॉटेल, गाडी भाड्याने घेणे आणि उपक्रम यांसाठीचे एजंट) तसेच ते देत असलेली फंक्शन्स किंवा साधने.
* आराखडा संबंधित एजंट्सकडे पाठवतो: उपकार्यांच्या संख्येनुसार, नियोजक संदेश थेट विशेष एजंटकडे पाठवतो (एकाच कार्याच्या परिस्थितीत) किंवा बहु-एजंट सहकार्यासाठी समूह चॅट व्यवस्थापकाद्वारे समन्वय साधतो.
* परिणामाचा सारांश देतो: शेवटी, नियोजक स्पष्टतेसाठी तयार केलेल्या आराखड्याचा सारांश देतो.
खालील Python कोड नमुना हे टप्पे दाखवतो:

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

मागील कोडचे आउटपुट पुढे दिले आहे; या संरचित आउटपुटचा वापर करून तुम्ही मार्गक्रमित करू शकता `assigned_agent` आणि अंतिम वापरकर्त्यासाठी प्रवास-आराखड्याचा सारांश देऊ शकता.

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

पूर्ण करा [Foundry नोटबुक सेटअप](../00-course-setup/README.md#verify-your-setup)त्यानंतर चालवा [नियोजन नोटबुक](./code_samples/07-python-agent-framework.ipynb)त्यातील बुकिंग साधने सिम्युलेटेड आहेत; प्रवास सेवांची क्रेडेन्शियल्स आवश्यक नाहीत.

### पुनरावृत्तीने नियोजन

काही कार्यांसाठी पुढे-मागे संवाद किंवा पुन्हा नियोजन करावे लागते; एका उपकार्याचा परिणाम पुढील उपकार्यावर प्रभाव टाकतो. उदाहरणार्थ, विमान बुक करताना एजंटला अनपेक्षित डेटा फॉरमॅट आढळल्यास, हॉटेल बुकिंगकडे जाण्यापूर्वी त्याला आपली रणनीती बदलावी लागू शकते.

तसेच, वापरकर्त्याचा अभिप्राय (उदा., वापरकर्त्याला आधीचे विमान अधिक पसंत असल्याचे एखाद्या व्यक्तीने ठरवणे) यामुळे आराखड्याचा काही भाग पुन्हा आखला जाऊ शकतो. हा गतिशील, पुनरावृत्तीचा दृष्टिकोन अंतिम उपाय वास्तविक जगातील मर्यादा आणि बदलत्या वापरकर्ता-प्राधान्यांशी जुळतो याची खात्री देतो.

उदा., नमुना कोड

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

अधिक सर्वसमावेशक नियोजनासाठी Magnetic One नक्की पाहा <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">ब्लॉग पोस्ट</a> गुंतागुंतीची कार्ये सोडवण्याबद्दल.

## सारांश

या लेखात, उपलब्ध एजंट्सपैकी योग्य एजंट गतिशीलपणे निवडणारा नियोजक आपण कसा तयार करू शकतो याचे उदाहरण पाहिले. नियोजकाचे आउटपुट कार्यांची विभागणी करते आणि ती कार्यान्वित करता यावीत म्हणून एजंट्स नेमते. असे गृहीत धरले आहे की एजंट्सना फंक्शन्सचा प्रवेश आहे/कार्य पूर्ण करण्यासाठी आवश्यक असलेली साधने. एजंट्ससोबतच, अधिक सानुकूलनासाठी तुम्ही प्रतिबिंबन, सारांशकार आणि राउंड-रॉबिन चॅट यांसारखे इतर पॅटर्नही समाविष्ट करू शकता.

## अतिरिक्त संसाधने

Magentic One — गुंतागुंतीची कार्ये सोडवण्यासाठीची एक सर्वसाधारण बहु-एजंट प्रणाली; तिने अनेक आव्हानात्मक एजंट-बेंचमार्कमध्ये प्रभावी निकाल मिळवले आहेत. संदर्भ: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. या अंमलबजावणीत ऑर्केस्ट्रेटर कार्यविशिष्ट आराखडे तयार करतो आणि ही कार्ये उपलब्ध एजंट्सकडे सोपवतो. नियोजनासोबतच, कार्याच्या प्रगतीवर लक्ष ठेवण्यासाठी आणि आवश्यकतेनुसार पुन्हा नियोजन करण्यासाठी ऑर्केस्ट्रेटर एक ट्रॅकिंग यंत्रणाही वापरतो.

### नियोजन डिझाइन पॅटर्नबद्दल आणखी प्रश्न आहेत?

सामील व्हा [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) इतर शिकणाऱ्यांना भेटण्यासाठी, कार्यालयीन वेळांमध्ये सहभागी होण्यासाठी आणि तुमच्या एआय एजंट्सबद्दलच्या प्रश्नांची उत्तरे मिळवण्यासाठी.

## मागील धडा

[विश्वासार्ह एआय एजंट तयार करणे](../06-building-trustworthy-agents/README.md)

## पुढील धडा

[बहु-एजंट डिझाइन पॅटर्न](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->