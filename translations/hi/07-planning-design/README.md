[![योजना डिज़ाइन पैटर्न](../../../translated_images/hi/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(इस पाठ का वीडियो देखने के लिए ऊपर दी गई छवि पर क्लिक करें)_

# योजना डिज़ाइन

## परिचय

इस पाठ में शामिल होगा

* एक स्पष्ट समग्र लक्ष्य तय करना और जटिल कार्य को प्रबंधनीय कार्यों में बाँटना।
* अधिक विश्वसनीय और मशीन-पठनीय प्रतिक्रियाओं के लिए संरचित आउटपुट का उपयोग करना।
* गतिशील कार्यों और अप्रत्याशित इनपुट को संभालने के लिए इवेंट-आधारित तरीका अपनाना।

## सीखने के लक्ष्य

इस पाठ को पूरा करने के बाद, आपको इन बातों की समझ होगी:

* AI एजेंट के लिए एक समग्र लक्ष्य पहचानना और निर्धारित करना, ताकि उसे स्पष्ट रूप से पता हो कि क्या हासिल करना है।
* किसी जटिल कार्य को प्रबंधनीय उपकार्यों में बाँटना और उन्हें तार्किक क्रम में व्यवस्थित करना।
* एजेंटों को सही टूल (जैसे, खोज टूल या डेटा विश्लेषण टूल) देना, यह तय करना कि उनका उपयोग कब और कैसे किया जाएगा, और उत्पन्न होने वाली अप्रत्याशित परिस्थितियों को संभालना।
* उपकार्यों के परिणामों का मूल्यांकन करना, प्रदर्शन मापना और अंतिम आउटपुट को बेहतर बनाने के लिए कार्रवाइयों को दोहराकर सुधारना।

## समग्र लक्ष्य तय करना और कार्य को बाँटना

![लक्ष्य और कार्य तय करना](../../../translated_images/hi/defining-goals-tasks.d70439e19e37c47a.webp)

वास्तविक दुनिया के ज़्यादातर कार्य इतने जटिल होते हैं कि उन्हें एक ही चरण में पूरा नहीं किया जा सकता। AI एजेंट को अपनी योजना और कार्रवाइयों का मार्गदर्शन करने के लिए एक संक्षिप्त उद्देश्य चाहिए। उदाहरण के लिए, इस लक्ष्य पर विचार करें:

    "Generate a 3-day travel itinerary."

लक्ष्य को बताना सरल है, लेकिन इसे अभी भी और स्पष्ट करने की ज़रूरत है। लक्ष्य जितना स्पष्ट होगा, एजेंट (और उसके साथ काम करने वाले लोग) सही परिणाम हासिल करने पर उतना ही बेहतर ढंग से ध्यान केंद्रित कर पाएँगे—जैसे कि उड़ान के विकल्पों, होटल की सिफ़ारिशों और गतिविधियों के सुझावों सहित एक विस्तृत यात्रा-कार्यक्रम बनाना।

### कार्य का विघटन

बड़े या जटिल कार्यों को छोटे, लक्ष्य-उन्मुख उपकार्यों में बाँटने से उन्हें प्रबंधित करना आसान हो जाता है।
यात्रा-कार्यक्रम के उदाहरण के लिए, आप लक्ष्य को इन हिस्सों में बाँट सकते हैं:

* उड़ान बुक करना
* होटल बुक करना
* कार किराए पर लेना
* वैयक्तिकरण

इसके बाद प्रत्येक उपकार्य को समर्पित एजेंटों या प्रक्रियाओं द्वारा पूरा किया जा सकता है। एक एजेंट सबसे अच्छे उड़ान सौदे खोजने में विशेषज्ञ हो सकता है, दूसरा होटल बुकिंग पर ध्यान दे सकता है, और इसी तरह आगे भी। इसके बाद समन्वय करने वाला या “डाउनस्ट्रीम” एजेंट इन नतीजों को संकलित करके अंतिम उपयोगकर्ता के लिए एक संपूर्ण यात्रा-कार्यक्रम बना सकता है।

यह मॉड्यूलर तरीका धीरे-धीरे सुधार करने की सुविधा भी देता है। उदाहरण के लिए, आप भोजन संबंधी सुझावों या स्थानीय गतिविधियों के सुझावों के लिए विशेष एजेंट जोड़ सकते हैं और समय के साथ यात्रा-कार्यक्रम को बेहतर बना सकते हैं।

### संरचित आउटपुट

बड़े भाषा मॉडल (LLM) संरचित आउटपुट (जैसे JSON) तैयार कर सकते हैं, जिसे डाउनस्ट्रीम एजेंटों या सेवाओं के लिए पार्स और प्रोसेस करना आसान होता है। यह कई एजेंटों वाले संदर्भ में विशेष रूप से उपयोगी है, जहाँ योजना का आउटपुट प्राप्त होने के बाद हम इन कार्यों को पूरा कर सकते हैं।

निम्नलिखित Python कोड का अंश एक सरल योजना एजेंट को दिखाता है, जो किसी लक्ष्य को उपकार्यों में बाँटता है और एक संरचित योजना तैयार करता है:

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

### बहु-एजेंट ऑर्केस्ट्रेशन वाला योजना एजेंट

इस उदाहरण में, एक Semantic Router Agent को उपयोगकर्ता का अनुरोध मिलता है (जैसे, "मुझे अपनी यात्रा के लिए होटल की योजना चाहिए।").

इसके बाद योजनाकार:

* होटल योजना प्राप्त करता है: योजनाकार उपयोगकर्ता का संदेश लेता है और सिस्टम प्रॉम्प्ट (जिसमें उपलब्ध एजेंटों का विवरण शामिल है) के आधार पर एक संरचित यात्रा योजना तैयार करता है।
* एजेंटों और उनके टूल की सूची बनाता है: एजेंट रजिस्ट्री में एजेंटों (जैसे, उड़ान, होटल, कार किराए पर लेने और गतिविधियों के लिए) की सूची होती है, साथ ही उनके द्वारा दिए जाने वाले फ़ंक्शन या टूल भी होते हैं।
* योजना को संबंधित एजेंटों तक भेजता है: उपकार्यों की संख्या के आधार पर, योजनाकार या तो संदेश सीधे किसी समर्पित एजेंट को भेजता है (एकल-कार्य वाले मामलों में) या कई एजेंटों के सहयोग के लिए समूह चैट मैनेजर के ज़रिए समन्वय करता है।
* परिणाम का सारांश देता है: अंत में, योजनाकार स्पष्टता के लिए तैयार की गई योजना का सारांश देता है।
Python कोड का निम्नलिखित उदाहरण इन चरणों को दिखाता है:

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

नीचे पिछले कोड का आउटपुट दिया गया है। इसके बाद आप इस संरचित आउटपुट का उपयोग `assigned_agent` तक रूट करने और अंतिम उपयोगकर्ता के लिए यात्रा योजना का सारांश देने में कर सकते हैं।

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

[Foundry नोटबुक सेटअप](../00-course-setup/README.md#verify-your-setup) पूरा करें, फिर [योजना नोटबुक](./code_samples/07-python-agent-framework.ipynb) चलाएँ। इसके बुकिंग टूल अनुकरण किए गए हैं; यात्रा सेवा के क्रेडेंशियल की ज़रूरत नहीं है।

### पुनरावृत्त योजना

कुछ कार्यों में आगे-पीछे संवाद या दोबारा योजना बनाने की ज़रूरत होती है, जहाँ एक उपकार्य का परिणाम अगले कार्य को प्रभावित करता है। उदाहरण के लिए, अगर उड़ानें बुक करते समय एजेंट को किसी अनपेक्षित डेटा फ़ॉर्मैट का पता चलता है, तो होटल बुकिंग पर आगे बढ़ने से पहले उसे अपनी रणनीति में बदलाव करना पड़ सकता है।

इसके अलावा, उपयोगकर्ता की प्रतिक्रिया (जैसे, किसी व्यक्ति का यह तय करना कि उसे पहले वाली उड़ान पसंद है) योजना के किसी हिस्से को फिर से बनाने की ज़रूरत पैदा कर सकती है। यह गतिशील, पुनरावृत्त तरीका सुनिश्चित करता है कि अंतिम समाधान वास्तविक दुनिया की सीमाओं और उपयोगकर्ता की बदलती प्राथमिकताओं के अनुरूप हो।

जैसे, नमूना कोड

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

अधिक व्यापक योजना के लिए, जटिल कार्यों को हल करने हेतु Magnetic One का <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">ब्लॉग पोस्ट</a> ज़रूर देखें।

## सारांश

इस लेख में हमने एक ऐसा योजनाकार बनाने का उदाहरण देखा, जो परिभाषित उपलब्ध एजेंटों में से गतिशील रूप से एजेंट चुन सकता है। योजनाकार का आउटपुट कार्यों को उपकार्यों में बाँटता है और एजेंटों को असाइन करता है, ताकि उन्हें पूरा किया जा सके। यह माना गया है कि एजेंटों के पास कार्य करने के लिए आवश्यक फ़ंक्शन/टूल उपलब्ध हैं। एजेंटों के अलावा, आप और भी अनुकूलन के लिए प्रतिबिंब, सारांशकर्ता और राउंड-रॉबिन चैट जैसे अन्य पैटर्न शामिल कर सकते हैं।

## अतिरिक्त संसाधन

Magentic One — जटिल कार्यों को हल करने के लिए एक सामान्य-उद्देश्य वाली बहु-एजेंट प्रणाली, जिसने कई चुनौतीपूर्ण एजेंटिक बेंचमार्क पर प्रभावशाली परिणाम हासिल किए हैं। संदर्भ: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>। इस कार्यान्वयन में ऑर्केस्ट्रेटर कार्य-विशिष्ट योजनाएँ बनाता है और ये कार्य उपलब्ध एजेंटों को सौंपता है। योजना बनाने के अलावा, ऑर्केस्ट्रेटर कार्य की प्रगति पर नज़र रखने के लिए एक ट्रैकिंग तंत्र का भी उपयोग करता है और ज़रूरत के अनुसार फिर से योजना बनाता है।

### योजना डिज़ाइन पैटर्न के बारे में और प्रश्न हैं?

अन्य शिक्षार्थियों से मिलने, कार्यालय समय में भाग लेने और AI एजेंटों से जुड़े अपने सवालों के जवाब पाने के लिए [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) से जुड़ें।

## पिछला पाठ

[विश्वसनीय AI एजेंट बनाना](../06-building-trustworthy-agents/README.md)

## अगला पाठ

[बहु-एजेंट डिज़ाइन पैटर्न](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->