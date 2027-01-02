[![नियोजन डिज़ाइन पैटर्न](../../../translated_images/hi/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(इस पाठ का वीडियो देखने के लिए ऊपर दी गई छवि पर क्लिक करें)_

# नियोजन डिज़ाइन

## परिचय

इस पाठ में शामिल होगा

* एक स्पष्ट समग्र लक्ष्य निर्धारित करना और जटिल कार्य को प्रबंधनीय कार्यों में बाँटना।
* अधिक विश्वसनीय और मशीन-पठनीय प्रतिक्रियाओं के लिए संरचित आउटपुट का लाभ उठाना।
* गतिशील कार्यों और अप्रत्याशित इनपुट को सँभालने के लिए इवेंट-आधारित दृष्टिकोण अपनाना।

## सीखने के लक्ष्य

इस पाठ को पूरा करने के बाद, आप इन बातों को समझ पाएँगे:

* AI एजेंट के लिए समग्र लक्ष्य पहचानना और निर्धारित करना, ताकि उसे स्पष्ट रूप से पता हो कि क्या हासिल करना है।
* किसी जटिल कार्य को प्रबंधनीय उपकार्यों में बाँटना और उन्हें तार्किक क्रम में व्यवस्थित करना।
* एजेंटों को सही टूल देना (जैसे, खोज टूल या डेटा विश्लेषण टूल)और तय करना कि उनका उपयोग कब और कैसे किया जाए, साथ ही उत्पन्न होने वाली अप्रत्याशित परिस्थितियों को सँभालना।
* उपकार्यों के परिणामों का मूल्यांकन करना, प्रदर्शन मापना और अंतिम आउटपुट को बेहतर बनाने के लिए कार्रवाइयों को दोहराना।

## समग्र लक्ष्य निर्धारित करना और कार्य को बाँटना

![लक्ष्य और कार्य निर्धारित करना](../../../translated_images/hi/defining-goals-tasks.d70439e19e37c47a.webp)

वास्तविक दुनिया के अधिकांश कार्य इतने जटिल होते हैं कि उन्हें एक ही चरण में पूरा नहीं किया जा सकता। AI एजेंट को अपनी योजना और कार्रवाइयों का मार्गदर्शन करने के लिए एक संक्षिप्त उद्देश्य चाहिए। उदाहरण के लिए, इस लक्ष्य पर विचार करें:

    "Generate a 3-day travel itinerary."

इसे बताना सरल है, फिर भी इसे और स्पष्ट करने की आवश्यकता है। लक्ष्य जितना स्पष्ट होगा, एजेंट उतनी ही बेहतर तरह से (और उसके साथ काम करने वाले लोग) सही परिणाम हासिल करने पर ध्यान केंद्रित कर पाएँगे, जैसे उड़ान के विकल्पों, होटल की सिफ़ारिशों और गतिविधियों के सुझावों वाला एक व्यापक यात्रा-कार्यक्रम बनाना।

### कार्य का विघटन

बड़े या जटिल कार्यों को छोटे, लक्ष्य-केंद्रित उपकार्यों में बाँटने पर उन्हें सँभालना आसान हो जाता है।
यात्रा-कार्यक्रम के उदाहरण के लिए, आप लक्ष्य को इन उपकार्यों में बाँट सकते हैं:

* उड़ान बुक करना
* होटल बुक करना
* कार किराए पर लेना
* वैयक्तिकरण

इसके बाद प्रत्येक उपकार्य को समर्पित एजेंटों या प्रक्रियाओं द्वारा पूरा किया जा सकता है। एक एजेंट सबसे अच्छे उड़ान सौदे खोजने में विशेषज्ञ हो सकता है, दूसरा होटल बुकिंग पर ध्यान दे सकता है, इत्यादि। फिर एक समन्वयकारी या “डाउनस्ट्रीम” एजेंट इन परिणामों को संकलित करके अंतिम उपयोगकर्ता के लिए एक सुसंगत यात्रा-कार्यक्रम बना सकता है।

यह मॉड्यूलर तरीका क्रमिक सुधारों की भी अनुमति देता है। उदाहरण के लिए, आप भोजन संबंधी सुझावों या स्थानीय गतिविधियों के सुझावों के लिए विशेष एजेंट जोड़ सकते हैं और समय के साथ यात्रा-कार्यक्रम को बेहतर बना सकते हैं।

### संरचित आउटपुट

बड़े भाषा मॉडल (LLM) संरचित आउटपुट जनरेट कर सकते हैं (जैसे, JSON) जिसे डाउनस्ट्रीम एजेंट या सेवाएँ आसानी से पार्स और प्रोसेस कर सकती हैं। यह बहु-एजेंट संदर्भ में विशेष रूप से उपयोगी है, जहाँ नियोजन आउटपुट प्राप्त होने के बाद हम इन कार्यों को आगे बढ़ा सकते हैं।

निम्नलिखित Python स्निपेट एक सरल नियोजन एजेंट का उदाहरण देता है, जो किसी लक्ष्य को उपकार्यों में बाँटकर एक संरचित योजना बनाता है:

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

### बहु-एजेंट ऑर्केस्ट्रेशन वाला नियोजन एजेंट

इस उदाहरण में, एक Semantic Router Agent उपयोगकर्ता का अनुरोध प्राप्त करता है (जैसे, “मुझे अपनी यात्रा के लिए होटल की योजना चाहिए।”).

इसके बाद प्लानर:

* होटल योजना प्राप्त करता है: प्लानर उपयोगकर्ता का संदेश लेता है और सिस्टम प्रॉम्प्ट के आधार पर (जिसमें उपलब्ध एजेंटों का विवरण शामिल होता है)एक संरचित यात्रा योजना बनाता है।
* एजेंटों और उनके टूल की सूची देता है: एजेंट रजिस्ट्री में एजेंटों की सूची होती है (जैसे, उड़ान, होटल, कार किराए पर लेने और गतिविधियों के लिए) साथ ही उनके द्वारा दिए जाने वाले फ़ंक्शन या टूल भी होते हैं।
* योजना को संबंधित एजेंटों तक पहुँचाता है: उपकार्यों की संख्या के आधार पर, प्लानर संदेश सीधे किसी समर्पित एजेंट को भेजता है (एकल-कार्य वाले परिदृश्यों में) या बहु-एजेंट सहयोग के लिए ग्रुप चैट मैनेजर के ज़रिए समन्वय करता है।
* परिणाम का सारांश देता है: अंत में, प्लानर स्पष्टता के लिए बनाई गई योजना का सारांश प्रस्तुत करता है।
निम्नलिखित Python कोड का नमूना इन चरणों को दर्शाता है:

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

आगे दिया गया आउटपुट पिछले कोड से प्राप्त होता है; इसके बाद आप इस संरचित आउटपुट का उपयोग रूट करने के लिए कर सकते हैं `assigned_agent` और अंतिम उपयोगकर्ता के लिए यात्रा योजना का सारांश बनाने के लिए।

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

पूरा करें [Foundry नोटबुक सेटअप](../00-course-setup/README.md#verify-your-setup)और फिर चलाएँ [नियोजन नोटबुक](./code_samples/07-python-agent-framework.ipynb)। इसके बुकिंग टूल सिम्युलेटेड हैं; यात्रा सेवा के किसी क्रेडेंशियल की आवश्यकता नहीं है।

### पुनरावृत्तीय नियोजन

कुछ कार्यों में आगे-पीछे की प्रक्रिया या दोबारा नियोजन की आवश्यकता होती है, जहाँ एक उपकार्य का परिणाम अगले उपकार्य को प्रभावित करता है। उदाहरण के लिए, यदि उड़ान बुक करते समय एजेंट को किसी अप्रत्याशित डेटा फ़ॉर्मैट का पता चलता है, तो होटल बुकिंग पर आगे बढ़ने से पहले उसे अपनी रणनीति बदलनी पड़ सकती है।

इसके अतिरिक्त, उपयोगकर्ता की प्रतिक्रिया (जैसे, किसी व्यक्ति का यह तय करना कि उसे पहले की उड़ान पसंद है) आंशिक रूप से दोबारा योजना बनाने की प्रक्रिया शुरू कर सकती है। यह गतिशील, पुनरावृत्तीय दृष्टिकोण सुनिश्चित करता है कि अंतिम समाधान वास्तविक दुनिया की बाधाओं और उपयोगकर्ता की बदलती प्राथमिकताओं के अनुरूप हो।

उदाहरण के लिए कोड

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

अधिक व्यापक नियोजन के लिए Magnetic One देखें <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">ब्लॉग पोस्ट</a> जटिल कार्यों को हल करने के बारे में।

## सारांश

इस लेख में हमने एक ऐसे प्लानर का उदाहरण देखा है जो उपलब्ध एजेंटों में से एजेंटों को गतिशील रूप से चुन सकता है। प्लानर का आउटपुट कार्यों को उपकार्यों में बाँटता है और एजेंटों को सौंपता है, ताकि उन्हें पूरा किया जा सके। यह माना गया है कि एजेंटों के पास फ़ंक्शन तक पहुँच है/जो कार्य पूरा करने के लिए आवश्यक टूल हैं। एजेंटों के अतिरिक्त, आप इसे और अनुकूलित करने के लिए रिफ़्लेक्शन, सारांशकार और राउंड-रॉबिन चैट जैसे अन्य पैटर्न भी शामिल कर सकते हैं।

## अतिरिक्त संसाधन

Magentic One—जटिल कार्यों को हल करने वाला एक सामान्य-उद्देश्यीय बहु-एजेंट सिस्टम, जिसने कई चुनौतीपूर्ण एजेंटिक बेंचमार्क पर प्रभावशाली परिणाम हासिल किए हैं। संदर्भ: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>। इस कार्यान्वयन में, ऑर्केस्ट्रेटर कार्य-विशिष्ट योजनाएँ बनाता है और ये कार्य उपलब्ध एजेंटों को सौंपता है। नियोजन के अतिरिक्त, ऑर्केस्ट्रेटर कार्य की प्रगति पर नज़र रखने के लिए एक ट्रैकिंग तंत्र का भी उपयोग करता है और आवश्यकता पड़ने पर फिर से योजना बनाता है।

### नियोजन डिज़ाइन पैटर्न के बारे में और प्रश्न हैं?

शामिल हों [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) अन्य शिक्षार्थियों से मिलने, कार्यालय समय में भाग लेने और अपने AI एजेंटों से जुड़े प्रश्नों के उत्तर पाने के लिए।

## पिछला पाठ

[विश्वसनीय AI एजेंट बनाना](../06-building-trustworthy-agents/README.md)

## अगला पाठ

[बहु-एजेंट डिज़ाइन पैटर्न](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->