[![منصوبہ بندی کا ڈیزائن پیٹرن](../../../translated_images/ur/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(اس سبق کی ویڈیو دیکھنے کے لیے اوپر دی گئی تصویر پر کلک کریں)_

# منصوبہ بندی کا ڈیزائن

## تعارف

اس سبق میں یہ موضوعات شامل ہوں گے

* ایک واضح مجموعی مقصد متعین کرنا اور پیچیدہ کام کو قابلِ انتظام کاموں میں تقسیم کرنا۔
* زیادہ قابلِ اعتماد اور مشین کے ذریعے پڑھے جا سکنے والے جوابات کے لیے منظم آؤٹ پٹ سے فائدہ اٹھانا۔
* متحرک کاموں اور غیر متوقع اِن پٹس کو سنبھالنے کے لیے ایونٹ پر مبنی طریقۂ کار اپنانا۔

## سیکھنے کے اہداف

یہ سبق مکمل کرنے کے بعد، آپ درج ذیل باتوں کو سمجھ سکیں گے:

* AI ایجنٹ کے لیے ایک مجموعی مقصد شناخت کرنا اور مقرر کرنا، تاکہ اسے واضح طور پر معلوم ہو کہ کیا حاصل کرنا ہے۔
* پیچیدہ کام کو قابلِ انتظام ذیلی کاموں میں تقسیم کرنا اور انہیں منطقی ترتیب میں منظم کرنا۔
* ایجنٹس کو مناسب ٹولز سے لیس کرنا (مثلاً، تلاش کے ٹولز یا ڈیٹا اینالیٹکس ٹولز)، یہ طے کرنا کہ انہیں کب اور کیسے استعمال کیا جائے، اور پیش آنے والی غیر متوقع صورتِ حال سے نمٹنا۔
* ذیلی کاموں کے نتائج کا جائزہ لینا، کارکردگی کی پیمائش کرنا، اور حتمی آؤٹ پٹ کو بہتر بنانے کے لیے اقدامات کو دہرانا۔

## مجموعی مقصد کی وضاحت اور کام کو تقسیم کرنا

![مقاصد اور کاموں کی وضاحت](../../../translated_images/ur/defining-goals-tasks.d70439e19e37c47a.webp)

حقیقی دنیا کے زیادہ تر کام اتنے پیچیدہ ہوتے ہیں کہ انہیں ایک ہی مرحلے میں مکمل نہیں کیا جا سکتا۔ AI ایجنٹ کو اپنی منصوبہ بندی اور اقدامات کی رہنمائی کے لیے ایک مختصر مقصد درکار ہوتا ہے۔ مثال کے طور پر، اس مقصد پر غور کریں:

    "Generate a 3-day travel itinerary."

اگرچہ اسے بیان کرنا آسان ہے، پھر بھی اس میں مزید وضاحت کی ضرورت ہے۔ مقصد جتنا واضح ہوگا، اتنا ہی بہتر ایجنٹ (اور اس کے ساتھ کام کرنے والے انسان) درست نتیجہ حاصل کرنے پر توجہ دے سکتے ہیں، مثلاً پرواز کے اختیارات، ہوٹل کی تجاویز اور سرگرمیوں کی سفارشات پر مشتمل ایک جامع سفری منصوبہ بنانا۔

### کام کی تقسیم

بڑے یا پیچیدہ کاموں کو چھوٹے، مقصد پر مبنی ذیلی کاموں میں تقسیم کرنے سے انہیں سنبھالنا آسان ہو جاتا ہے۔
سفری منصوبے کی مثال میں، آپ مقصد کو ان حصوں میں تقسیم کر سکتے ہیں:

* پرواز کی بکنگ
* ہوٹل کی بکنگ
* کار کرائے پر لینا
* ذاتی ترجیحات کے مطابق بنانا

اس کے بعد ہر ذیلی کام مخصوص ایجنٹس یا عمل کے ذریعے انجام دیا جا سکتا ہے۔ ایک ایجنٹ پروازوں کے بہترین سودے تلاش کرنے میں مہارت رکھ سکتا ہے، جبکہ دوسرا ہوٹل کی بکنگ پر توجہ دے سکتا ہے، وغیرہ۔ اس کے بعد ایک مربوط کرنے والا یا “اگلے مرحلے کا” ایجنٹ ان نتائج کو یکجا کرکے آخری صارف کے لیے ایک مربوط سفری منصوبہ تیار کر سکتا ہے۔

یہ ماڈیولر طریقۂ کار بتدریج بہتری لانے کی بھی اجازت دیتا ہے۔ مثال کے طور پر، آپ کھانے کی سفارشات یا مقامی سرگرمیوں کی تجاویز کے لیے مخصوص ایجنٹس شامل کر سکتے ہیں اور وقت کے ساتھ سفری منصوبے کو بہتر بنا سکتے ہیں۔

### منظم آؤٹ پٹ

بڑے لینگویج ماڈلز (LLMs) منظم آؤٹ پٹ تیار کر سکتے ہیں (مثلاً JSON) جسے اگلے مرحلے کے ایجنٹس یا سروسز کے لیے پارس کرنا اور پراسیس کرنا آسان ہوتا ہے۔ یہ متعدد ایجنٹس والے ماحول میں خاص طور پر مفید ہے، جہاں منصوبہ بندی کا آؤٹ پٹ موصول ہونے کے بعد ہم ان کاموں کو انجام دے سکتے ہیں۔

درج ذیل Python کوڈ کا ٹکڑا ایک سادہ منصوبہ بندی کرنے والے ایجنٹ کی مثال دیتا ہے، جو ایک مقصد کو ذیلی کاموں میں تقسیم کرکے ایک منظم منصوبہ تیار کرتا ہے:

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

### متعدد ایجنٹس کی آرکیسٹریشن کے ساتھ منصوبہ بندی کرنے والا ایجنٹ

اس مثال میں، Semantic Router Agent کو صارف کی درخواست موصول ہوتی ہے (مثلاً، ”مجھے اپنے سفر کے لیے ہوٹل کا منصوبہ چاہیے۔“).

اس کے بعد منصوبہ ساز:

* ہوٹل کا منصوبہ وصول کرتا ہے: منصوبہ ساز صارف کا پیغام لیتا ہے اور، سسٹم پرامپٹ کی بنیاد پر (جس میں دستیاب ایجنٹس کی تفصیلات شامل ہیں)، ایک منظم سفری منصوبہ تیار کرتا ہے۔
* ایجنٹس اور ان کے ٹولز کی فہرست بناتا ہے: ایجنٹ رجسٹری میں ایجنٹس کی فہرست موجود ہوتی ہے (مثلاً پرواز، ہوٹل، کار کرائے پر لینے اور سرگرمیوں کے لیے) اور ان کے فراہم کردہ فنکشنز یا ٹولز بھی شامل ہوتے ہیں۔
* منصوبہ متعلقہ ایجنٹس کو بھیجتا ہے: ذیلی کاموں کی تعداد کے لحاظ سے، منصوبہ ساز پیغام براہِ راست کسی مخصوص ایجنٹ کو بھیجتا ہے (ایک ہی کام والے منظرناموں میں) یا متعدد ایجنٹس کے باہمی تعاون کے لیے گروپ چیٹ مینیجر کے ذریعے رابطہ کاری کرتا ہے۔
* نتیجے کا خلاصہ پیش کرتا ہے: آخر میں، منصوبہ ساز وضاحت کے لیے تیار کردہ منصوبے کا خلاصہ پیش کرتا ہے۔
درج ذیل Python کوڈ کی مثال ان مراحل کو واضح کرتی ہے:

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

پچھلے کوڈ کا آؤٹ پٹ درج ذیل ہے، اور پھر آپ اس منظم آؤٹ پٹ کو استعمال کرکے اسے بھیج سکتے ہیں `assigned_agent` اور آخری صارف کے لیے سفری منصوبے کا خلاصہ پیش کر سکتے ہیں۔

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

مکمل کریں [Foundry نوٹ بک کی ترتیب](../00-course-setup/README.md#verify-your-setup)، پھر چلائیں [منصوبہ بندی کی نوٹ بک](./code_samples/07-python-agent-framework.ipynb)۔ اس کے بکنگ ٹولز فرضی ہیں؛ کسی سفری سروس کی اسناد کی ضرورت نہیں۔

### تکراری منصوبہ بندی

کچھ کاموں میں بار بار آگے پیچھے ہونے یا دوبارہ منصوبہ بندی کی ضرورت ہوتی ہے، جہاں ایک ذیلی کام کا نتیجہ اگلے کام پر اثر انداز ہوتا ہے۔ مثال کے طور پر، اگر پروازیں بک کرتے وقت ایجنٹ کو ڈیٹا کا کوئی غیر متوقع فارمیٹ ملے، تو ہوٹل کی بکنگ سے پہلے اسے اپنی حکمتِ عملی تبدیل کرنا پڑ سکتی ہے۔

اس کے علاوہ، صارف کی رائے (مثلاً، کسی انسان کا یہ فیصلہ کرنا کہ وہ پہلے والی پرواز کو ترجیح دیتا ہے) جزوی طور پر دوبارہ منصوبہ بندی کا باعث بن سکتی ہے۔ یہ متحرک اور تکراری طریقۂ کار یقینی بناتا ہے کہ حتمی حل حقیقی دنیا کی پابندیوں اور صارف کی بدلتی ترجیحات کے مطابق ہو۔

مثالی کوڈ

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

مزید جامع منصوبہ بندی کے لیے Magnetic One ضرور دیکھیں <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">بلاگ پوسٹ</a> جو پیچیدہ کاموں کو حل کرنے سے متعلق ہے۔

## خلاصہ

اس مضمون میں ہم نے ایک ایسی مثال دیکھی ہے جس میں دستیاب متعین ایجنٹس کو متحرک طور پر منتخب کرنے والا منصوبہ ساز بنایا جا سکتا ہے۔ منصوبہ ساز کا آؤٹ پٹ کاموں کو تقسیم کرتا ہے اور ایجنٹس کو تفویض کرتا ہے، تاکہ وہ انہیں انجام دے سکیں۔ یہ فرض کیا گیا ہے کہ ایجنٹس کو فنکشنز تک رسائی حاصل ہے/اور کام انجام دینے کے لیے درکار ٹولز تک بھی۔ ایجنٹس کے علاوہ، مزید تخصیص کے لیے آپ دیگر پیٹرنز بھی شامل کر سکتے ہیں، جیسے عکاسی، خلاصہ ساز، اور راؤنڈ رابن چیٹ۔

## اضافی وسائل

Magentic One — ایک عمومی نوعیت کا متعدد ایجنٹس پر مشتمل نظام ہے، جو پیچیدہ کاموں کو حل کرنے کے لیے بنایا گیا ہے اور متعدد مشکل ایجنٹ بینچ مارکس میں متاثر کن نتائج حاصل کر چکا ہے۔ حوالہ: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>۔ اس نفاذ میں آرکیسٹریٹر کام کے لیے مخصوص منصوبے بناتا ہے اور یہ کام دستیاب ایجنٹس کو سونپتا ہے۔ منصوبہ بندی کے علاوہ، آرکیسٹریٹر کام کی پیش رفت پر نظر رکھنے کے لیے ایک ٹریکنگ نظام بھی استعمال کرتا ہے اور ضرورت کے مطابق دوبارہ منصوبہ بندی کرتا ہے۔

### Planning Design Pattern کے بارے میں مزید سوالات ہیں؟

شامل ہوں [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) تاکہ دوسرے سیکھنے والوں سے مل سکیں، دفتری اوقات میں شرکت کر سکیں اور AI ایجنٹس سے متعلق اپنے سوالات کے جوابات حاصل کر سکیں۔

## پچھلا سبق

[قابلِ اعتماد AI ایجنٹس بنانا](../06-building-trustworthy-agents/README.md)

## اگلا سبق

[متعدد ایجنٹس کا ڈیزائن پیٹرن](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->