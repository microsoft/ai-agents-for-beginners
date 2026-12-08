[![အစီအစဉ်ရေးဆွဲခြင်း ဒီဇိုင်းပုံစံ](../../../translated_images/my/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(ဤသင်ခန်းစာ၏ ဗီဒီယိုကို ကြည့်ရန် အပေါ်ကပုံကို နှိပ်ပါ)_

# အစီအစဉ်ရေးဆွဲခြင်း ဒီဇိုင်း

## မိတ်ဆက်

ဤသင်ခန်းစာတွင် အောက်ပါတို့ကို လေ့လာပါမည်

* ရှင်းလင်းသော အလုံးစုံရည်မှန်းချက်တစ်ခု သတ်မှတ်ခြင်းနှင့် ရှုပ်ထွေးသောလုပ်ငန်းကို စီမံခန့်ခွဲနိုင်သည့် လုပ်ငန်းငယ်များအဖြစ် ခွဲခြမ်းခြင်း။
* ပိုမိုယုံကြည်စိတ်ချရပြီး စက်ဖြင့်ဖတ်ရှုနိုင်သော တုံ့ပြန်ချက်များရရှိရန် ဖွဲ့စည်းပုံကျသော အထွက်ကို အသုံးချခြင်း။
* ပြောင်းလဲနေသောလုပ်ငန်းများနှင့် မမျှော်လင့်ထားသော ထည့်သွင်းချက်များကို ကိုင်တွယ်ရန် ဖြစ်ရပ်အခြေပြုနည်းလမ်းကို အသုံးချခြင်း။

## သင်ယူမှုရည်မှန်းချက်များ

ဤသင်ခန်းစာကို ပြီးဆုံးသောအခါ အောက်ပါတို့ကို နားလည်လာပါမည်-

* AI agent တစ်ခုအတွက် အလုံးစုံရည်မှန်းချက်တစ်ခုကို သတ်မှတ်ပြီး ချမှတ်ကာ၊ ရရှိရမည့်အရာကို ၎င်းက ရှင်းလင်းစွာ သိရှိကြောင်း သေချာစေခြင်း။
* ရှုပ်ထွေးသောလုပ်ငန်းတစ်ခုကို စီမံခန့်ခွဲနိုင်သည့် လုပ်ငန်းခွဲများအဖြစ် ခွဲခြမ်းပြီး ယုတ္တိရှိသော အစီအစဉ်အတိုင်း စီစဉ်ခြင်း။
* သင့်လျော်သောကိရိယာများ (ဥပမာ၊ ရှာဖွေရေးကိရိယာများ သို့မဟုတ် ဒေတာခွဲခြမ်းစိတ်ဖြာရေးကိရိယာများ) ဖြင့် agent များကို ပံ့ပိုးပေးခြင်း၊ ၎င်းတို့ကို မည်သည့်အချိန်နှင့် မည်သို့အသုံးပြုမည်ကို ဆုံးဖြတ်ခြင်း၊ ဖြစ်ပေါ်လာသော မမျှော်လင့်ထားသည့် အခြေအနေများကို ကိုင်တွယ်ခြင်း။
* လုပ်ငန်းခွဲရလဒ်များကို အကဲဖြတ်ခြင်း၊ စွမ်းဆောင်ရည်ကို တိုင်းတာခြင်းနှင့် နောက်ဆုံးအထွက်ကို ပိုမိုကောင်းမွန်စေရန် လုပ်ဆောင်ချက်များကို ထပ်ခါတလဲလဲ ပြင်ဆင်ခြင်း။

## အလုံးစုံရည်မှန်းချက်ကို သတ်မှတ်ခြင်းနှင့် လုပ်ငန်းတစ်ခုကို ခွဲခြမ်းခြင်း

![ရည်မှန်းချက်များနှင့် လုပ်ငန်းများကို သတ်မှတ်ခြင်း](../../../translated_images/my/defining-goals-tasks.d70439e19e37c47a.webp)

လက်တွေ့ဘဝရှိ လုပ်ငန်းအများစုသည် အဆင့်တစ်ဆင့်တည်းဖြင့် ဆောင်ရွက်ရန် အလွန်ရှုပ်ထွေးသည်။ AI agent တစ်ခုသည် ၎င်း၏အစီအစဉ်ရေးဆွဲမှုနှင့် လုပ်ဆောင်ချက်များကို လမ်းညွှန်ပေးရန် တိုတောင်းရှင်းလင်းသော ရည်မှန်းချက်တစ်ခု လိုအပ်သည်။ ဥပမာ၊ အောက်ပါရည်မှန်းချက်ကို စဉ်းစားကြည့်ပါ-

    "Generate a 3-day travel itinerary."

ဖော်ပြရလွယ်ကူသော်လည်း ၎င်းကို ပိုမိုတိကျအောင် ပြုပြင်ရန် လိုအပ်နေဆဲဖြစ်သည်။ ရည်မှန်းချက် ပိုမိုရှင်းလင်းလေလေ၊ မှန်ကန်သောရလဒ်ကို ရရှိရန် agent (နှင့် ပူးပေါင်းလုပ်ဆောင်သူများ) အတွက် ပိုမိုအာရုံစိုက်နိုင်လေလေဖြစ်သည်။ ဥပမာ၊ လေယာဉ်ရွေးချယ်စရာများ၊ ဟိုတယ်အကြံပြုချက်များနှင့် လုပ်ဆောင်စရာအကြံပြုချက်များ ပါဝင်သော ပြည့်စုံသည့် ခရီးစဉ်အစီအစဉ်တစ်ခု ဖန်တီးခြင်း။

### လုပ်ငန်းခွဲခြမ်းခြင်း

ကြီးမားသော သို့မဟုတ် ရှုပ်ထွေးသောလုပ်ငန်းများကို ပိုမိုသေးငယ်ပြီး ရည်မှန်းချက်ကို ဦးတည်သော လုပ်ငန်းခွဲများအဖြစ် ခွဲလိုက်သောအခါ စီမံခန့်ခွဲရ ပိုမိုလွယ်ကူလာသည်။
ခရီးစဉ်အစီအစဉ် ဥပမာအတွက် ရည်မှန်းချက်ကို အောက်ပါအတိုင်း ခွဲခြမ်းနိုင်သည်-

* လေယာဉ်လက်မှတ် ဘွတ်ကင်လုပ်ခြင်း
* ဟိုတယ် ဘွတ်ကင်လုပ်ခြင်း
* ကားငှားရမ်းခြင်း
* စိတ်ကြိုက်ပြင်ဆင်ခြင်း

ထို့နောက် လုပ်ငန်းခွဲတစ်ခုစီကို သီးသန့် agent များ သို့မဟုတ် လုပ်ငန်းစဉ်များက ဆောင်ရွက်နိုင်သည်။ Agent တစ်ခုက အကောင်းဆုံးလေယာဉ်လက်မှတ်ဈေးနှုန်းများကို ရှာဖွေရာတွင် အထူးပြုနိုင်ပြီး၊ နောက်တစ်ခုက ဟိုတယ်ဘွတ်ကင်များကို အာရုံစိုက်နိုင်သည်။ ညှိနှိုင်းပေးသော သို့မဟုတ် “နောက်ဆင့်” agent တစ်ခုက ထိုရလဒ်များကို စုစည်းပြီး အသုံးပြုသူထံ ပေးပို့မည့် ခရီးစဉ်အစီအစဉ်တစ်ခုအဖြစ် ပြုလုပ်နိုင်သည်။

ဤမော်ဂျူလာနည်းလမ်းသည် တဖြည်းဖြည်း တိုးချဲ့ပြင်ဆင်နိုင်စေသည်။ ဥပမာ၊ အစားအသောက်အကြံပြုချက်များ သို့မဟုတ် ဒေသတွင်းလှုပ်ရှားမှုအကြံပြုချက်များအတွက် အထူးပြု agent များကို ထပ်ထည့်ပြီး ခရီးစဉ်အစီအစဉ်ကို အချိန်နှင့်အမျှ ပိုမိုကောင်းမွန်အောင် ပြင်ဆင်နိုင်သည်။

### ဖွဲ့စည်းပုံကျသော အထွက်

Large Language Model (LLM) များသည် နောက်ဆင့်ရှိ agent များ သို့မဟုတ် ဝန်ဆောင်မှုများအတွက် ဖတ်ရှုခွဲခြမ်းစိတ်ဖြာပြီး လုပ်ဆောင်ရန် ပိုမိုလွယ်ကူသော ဖွဲ့စည်းပုံကျသည့် အထွက် (ဥပမာ၊ JSON) ကို ထုတ်ပေးနိုင်သည်။ စီမံကိန်းရေးဆွဲမှုအထွက်ကို လက်ခံရရှိပြီးနောက် ဤလုပ်ငန်းများကို လုပ်ဆောင်နိုင်သည့် multi-agent အခြေအနေတွင် ၎င်းသည် အထူးအသုံးဝင်သည်။

အောက်ပါ Python ကုဒ်နမူနာတွင် ရည်မှန်းချက်တစ်ခုကို လုပ်ငန်းခွဲများအဖြစ် ခွဲခြမ်းပြီး ဖွဲ့စည်းပုံကျသော အစီအစဉ်တစ်ခု ထုတ်ပေးသည့် ရိုးရှင်းသော အစီအစဉ်ရေးဆွဲရေး agent ကို ပြသထားသည်-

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

### Multi-Agent ညှိနှိုင်းဆောင်ရွက်မှုပါဝင်သော အစီအစဉ်ရေးဆွဲရေး Agent

ဤဥပမာတွင် Semantic Router Agent တစ်ခုက အသုံးပြုသူတောင်းဆိုချက်တစ်ခုကို (ဥပမာ၊ "ကျွန်ုပ်၏ခရီးစဉ်အတွက် ဟိုတယ်အစီအစဉ်တစ်ခု လိုအပ်ပါသည်။") လက်ခံရရှိသည်။

ထို့နောက် အစီအစဉ်ရေးဆွဲသူသည်-

* ဟိုတယ်အစီအစဉ်ကို လက်ခံရယူသည်- အစီအစဉ်ရေးဆွဲသူသည် အသုံးပြုသူ၏ မက်ဆေ့ချ်ကို ရယူပြီး စနစ်အချက်ပြချက် (ရရှိနိုင်သော agent အသေးစိတ်အချက်အလက်များအပါအဝင်) ကို အခြေခံကာ ဖွဲ့စည်းပုံကျသော ခရီးသွားအစီအစဉ်တစ်ခုကို ထုတ်ပေးသည်။
* Agent များနှင့် ၎င်းတို့၏ကိရိယာများကို စာရင်းပြုစုသည်- Agent registry တွင် လေယာဉ်၊ ဟိုတယ်၊ ကားငှားရမ်းမှုနှင့် လှုပ်ရှားမှုများအတွက် agent များကဲ့သို့သော agent များစာရင်းကို ၎င်းတို့ပေးအပ်သည့် လုပ်ဆောင်ချက်များ သို့မဟုတ် ကိရိယာများနှင့်အတူ သိမ်းဆည်းထားသည်။
* အစီအစဉ်ကို သက်ဆိုင်ရာ agent များထံ လမ်းကြောင်းပို့ပေးသည်- လုပ်ငန်းခွဲအရေအတွက်အပေါ် မူတည်၍ အစီအစဉ်ရေးဆွဲသူသည် မက်ဆေ့ချ်ကို သီးသန့် agent တစ်ခုထံ တိုက်ရိုက်ပို့သည် (လုပ်ငန်းတစ်ခုတည်းပါသော အခြေအနေများအတွက်) သို့မဟုတ် agent များစွာ ပူးပေါင်းလုပ်ဆောင်ရန် group chat manager မှတစ်ဆင့် ညှိနှိုင်းဆောင်ရွက်သည်။
* ရလဒ်ကို အကျဉ်းချုပ်သည်- နောက်ဆုံးတွင် အစီအစဉ်ရေးဆွဲသူသည် ရှင်းလင်းစေရန် ထုတ်ပေးထားသော အစီအစဉ်ကို အကျဉ်းချုပ်သည်။
အောက်ပါ Python ကုဒ်နမူနာတွင် ဤအဆင့်များကို ဖော်ပြထားသည်-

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

ယခင်ကုဒ်မှ ထွက်လာသောအရာမှာ အောက်ပါအတိုင်းဖြစ်သည်။ ထို့နောက် ဤဖွဲ့စည်းပုံကျသော အထွက်ကို အသုံးပြု၍ `assigned_agent` ထံ လမ်းကြောင်းပို့ကာ အသုံးပြုသူထံ ခရီးစဉ်အစီအစဉ်ကို အကျဉ်းချုပ်ပေးနိုင်သည်။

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

[Foundry notebook စနစ်ထည့်သွင်းမှု](../00-course-setup/README.md#verify-your-setup) ကို ပြီးစီးအောင်လုပ်ပြီး၊ ထို့နောက် [planning notebook](./code_samples/07-python-agent-framework.ipynb) ကို လုပ်ဆောင်ပါ။ ၎င်း၏ ဘွတ်ကင်ကိရိယာများသည် သရုပ်ပြထားခြင်းဖြစ်၍ ခရီးသွားဝန်ဆောင်မှုအထောက်အထားများ မလိုအပ်ပါ။

### ထပ်ခါတလဲလဲ အစီအစဉ်ရေးဆွဲခြင်း

အချို့လုပ်ငန်းများတွင် အပြန်အလှန်တုံ့ပြန်မှု သို့မဟုတ် အစီအစဉ်ပြန်လည်ရေးဆွဲမှု လိုအပ်ပြီး လုပ်ငန်းခွဲတစ်ခု၏ရလဒ်သည် နောက်လုပ်ငန်းခွဲကို သက်ရောက်မှုရှိသည်။ ဥပမာ၊ လေယာဉ်ဘွတ်ကင်လုပ်နေစဉ် agent က မမျှော်လင့်ထားသော ဒေတာပုံစံတစ်ခုကို တွေ့ရှိပါက ဟိုတယ်ဘွတ်ကင်များသို့ မရွှေ့မီ ၎င်း၏နည်းဗျူဟာကို ပြင်ဆင်ရန် လိုအပ်နိုင်သည်။

ထို့အပြင် အသုံးပြုသူ၏ အကြံပြုချက် (ဥပမာ၊ ပိုစောသောလေယာဉ်ကို နှစ်သက်ကြောင်း လူတစ်ဦးက ဆုံးဖြတ်ခြင်း) သည် အစီအစဉ်၏ တစ်စိတ်တစ်ပိုင်းကို ပြန်လည်ရေးဆွဲစေနိုင်သည်။ ဤပြောင်းလဲနိုင်ပြီး ထပ်ခါတလဲလဲ ဆောင်ရွက်သော နည်းလမ်းသည် နောက်ဆုံးဖြေရှင်းချက်ကို လက်တွေ့ကန့်သတ်ချက်များနှင့် ပြောင်းလဲလာသော အသုံးပြုသူအကြိုက်များနှင့် ကိုက်ညီစေသည်။

ဥပမာ ကုဒ်နမူနာ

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

ပိုမိုပြည့်စုံသော အစီအစဉ်ရေးဆွဲမှုအတွက် ရှုပ်ထွေးသောလုပ်ငန်းများကို ဖြေရှင်းပေးသည့် Magnetic One ၏ <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">ဘလော့ဂ်ဆောင်းပါး</a> ကို ကြည့်ရှုပါ။

## အကျဉ်းချုပ်

ဤဆောင်းပါးတွင် သတ်မှတ်ထားသော ရရှိနိုင်သည့် agent များကို အစီအစဉ်ရေးဆွဲသူက အခြေအနေအလိုက် ရွေးချယ်နိုင်အောင် ဖန်တီးပုံ ဥပမာတစ်ခုကို လေ့လာခဲ့ကြသည်။ အစီအစဉ်ရေးဆွဲသူ၏ အထွက်သည် လုပ်ငန်းများကို ခွဲခြမ်းပြီး ဆောင်ရွက်နိုင်ရန် agent များကို တာဝန်ပေးသည်။ လုပ်ငန်းကို ဆောင်ရွက်ရန် လိုအပ်သော လုပ်ဆောင်ချက်များ/ကိရိယာများကို agent များက အသုံးပြုနိုင်သည်ဟု ယူဆထားသည်။ Agent များအပြင် ပိုမိုစိတ်ကြိုက်ပြင်ဆင်နိုင်ရန် reflection၊ summarizer နှင့် round robin chat ကဲ့သို့သော အခြားပုံစံများကိုလည်း ထည့်သွင်းနိုင်သည်။

## ထပ်ဆောင်းရင်းမြစ်များ

Magentic One - ရှုပ်ထွေးသောလုပ်ငန်းများကို ဖြေရှင်းရန်အတွက် ယေဘုယျရည်ရွယ်ချက်သုံး multi-agent စနစ်တစ်ခုဖြစ်ပြီး စိန်ခေါ်မှုများသော agent စွမ်းဆောင်ရည်စံနှုန်းများစွာတွင် အထင်ကြီးလောက်သော ရလဒ်များ ရရှိထားသည်။ ကိုးကားချက်- <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>။ ဤအကောင်အထည်ဖော်မှုတွင် orchestrator သည် လုပ်ငန်းတစ်ခုချင်းစီအတွက် သီးသန့်အစီအစဉ်များကို ဖန်တီးပြီး ရရှိနိုင်သော agent များထံ လွှဲအပ်သည်။ အစီအစဉ်ရေးဆွဲခြင်းအပြင် orchestrator သည် လုပ်ငန်းတိုးတက်မှုကို စောင့်ကြည့်ရန် ခြေရာခံသည့် ယန္တရားတစ်ခုကိုလည်း အသုံးပြုပြီး လိုအပ်ပါက အစီအစဉ်များကို ပြန်လည်ရေးဆွဲသည်။

### Planning Design Pattern နှင့်ပတ်သက်ပြီး မေးစရာများ ရှိပါသလား။

အခြားသင်ယူသူများနှင့် တွေ့ဆုံရန်၊ ရုံးချိန်အစီအစဉ်များကို တက်ရောက်ရန်နှင့် သင်၏ AI Agent များနှင့်ပတ်သက်သော မေးခွန်းများကို ဖြေကြားပေးရန် [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) တွင် ပါဝင်လိုက်ပါ။

## ယခင်သင်ခန်းစာ

[ယုံကြည်စိတ်ချရသော AI Agent များ တည်ဆောက်ခြင်း](../06-building-trustworthy-agents/README.md)

## နောက်သင်ခန်းစာ

[Multi-Agent ဒီဇိုင်းပုံစံ](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->