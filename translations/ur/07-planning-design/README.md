[![منصوبہ بندی کا ڈیزائن پیٹرن](../../../translated_images/ur/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(اس سبق کی ویڈیو دیکھنے کے لیے اوپر دی گئی تصویر پر کلک کریں)_

# منصوبہ بندی کا ڈیزائن

## تعارف

اس سبق میں یہ موضوعات شامل ہوں گے

* ایک واضح مجموعی مقصد متعین کرنا اور ایک پیچیدہ کام کو قابلِ انتظام کاموں میں تقسیم کرنا۔
* زیادہ قابلِ اعتماد اور مشین کے ذریعے پڑھے جانے کے قابل جوابات کے لیے منظم آؤٹ پٹ سے فائدہ اٹھانا۔
* متحرک کاموں اور غیر متوقع اِن پٹس سے نمٹنے کے لیے ایونٹ پر مبنی طریقہ اپنانا۔

## تعلیمی اہداف

یہ سبق مکمل کرنے کے بعد، آپ درج ذیل باتوں کو سمجھ چکے ہوں گے:

* AI ایجنٹ کے لیے ایک مجموعی مقصد کی شناخت اور تعین کرنا، تاکہ اسے واضح طور پر معلوم ہو کہ کیا حاصل کرنا ہے۔
* ایک پیچیدہ کام کو قابلِ انتظام ذیلی کاموں میں تقسیم کرنا اور انہیں منطقی ترتیب میں منظم کرنا۔
* ایجنٹس کو درست ٹولز (مثلاً تلاش کے ٹولز یا ڈیٹا اینالیٹکس ٹولز) فراہم کرنا، یہ طے کرنا کہ انہیں کب اور کیسے استعمال کیا جائے، اور پیش آنے والے غیر متوقع حالات سے نمٹنا۔
* ذیلی کاموں کے نتائج کا جائزہ لینا، کارکردگی کی پیمائش کرنا، اور حتمی آؤٹ پٹ کو بہتر بنانے کے لیے اقدامات پر نظرِ ثانی کرنا۔

## مجموعی مقصد کی وضاحت اور کام کو تقسیم کرنا

![اہداف اور کاموں کی وضاحت](../../../translated_images/ur/defining-goals-tasks.d70439e19e37c47a.webp)

حقیقی دنیا کے زیادہ تر کام اتنے پیچیدہ ہوتے ہیں کہ انہیں ایک ہی مرحلے میں انجام نہیں دیا جا سکتا۔ AI ایجنٹ کو اپنی منصوبہ بندی اور اقدامات کی رہنمائی کے لیے ایک مختصر مقصد درکار ہوتا ہے۔ مثال کے طور پر، اس مقصد پر غور کریں:

    "Generate a 3-day travel itinerary."

اگرچہ اسے بیان کرنا آسان ہے، پھر بھی اس میں مزید وضاحت کی ضرورت ہے۔ مقصد جتنا واضح ہوگا، ایجنٹ (اور اس کے ساتھ کام کرنے والے انسان) اتنا ہی بہتر طور پر درست نتیجہ حاصل کرنے پر توجہ دے سکیں گے، مثلاً پرواز کے اختیارات، ہوٹل کی تجاویز، اور سرگرمیوں کی سفارشات پر مشتمل ایک جامع سفری منصوبہ بنانا۔

### کام کی تقسیم

بڑے یا پیچیدہ کاموں کو چھوٹے، مقصد پر مبنی ذیلی کاموں میں تقسیم کرنے سے انہیں زیادہ آسانی سے انجام دیا جا سکتا ہے۔
سفری منصوبے کی مثال میں، آپ مقصد کو ان حصوں میں تقسیم کر سکتے ہیں:

* پرواز کی بکنگ
* ہوٹل کی بکنگ
* کار کرائے پر لینا
* ذاتی ترجیحات کے مطابق بنانا

اس کے بعد ہر ذیلی کام کو مخصوص ایجنٹس یا عمل کے ذریعے انجام دیا جا سکتا ہے۔ ایک ایجنٹ بہترین پروازوں کے سودے تلاش کرنے میں مہارت رکھ سکتا ہے، دوسرا ہوٹل کی بکنگ پر توجہ دے سکتا ہے، وغیرہ۔ پھر ایک رابطہ کار یا "اگلا مرحلہ سنبھالنے والا" ایجنٹ ان نتائج کو یکجا کرکے آخری صارف کے لیے ایک مربوط سفری منصوبہ تیار کر سکتا ہے۔

یہ ماڈیولر طریقہ بتدریج بہتریاں شامل کرنے کی بھی اجازت دیتا ہے۔ مثال کے طور پر، آپ کھانے کی سفارشات یا مقامی سرگرمیوں کی تجاویز کے لیے مخصوص ایجنٹس شامل کر سکتے ہیں اور وقت کے ساتھ سفری منصوبے کو بہتر بنا سکتے ہیں۔

### منظم آؤٹ پٹ

بڑے زبان کے ماڈلز (LLMs) منظم آؤٹ پٹ (مثلاً JSON) تیار کر سکتے ہیں، جسے اگلے مرحلے کے ایجنٹس یا سروسز زیادہ آسانی سے پڑھ اور پراسیس کر سکتے ہیں۔ یہ متعدد ایجنٹس کے سیاق و سباق میں خاص طور پر مفید ہے، جہاں منصوبہ بندی کا آؤٹ پٹ موصول ہونے کے بعد ہم ان کاموں کو انجام دے سکتے ہیں۔

درج ذیل Python کوڈ کا ٹکڑا ایک سادہ منصوبہ بندی کرنے والے ایجنٹ کی مثال دکھاتا ہے، جو ایک مقصد کو ذیلی کاموں میں تقسیم کرکے ایک منظم منصوبہ تیار کرتا ہے:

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

### متعدد ایجنٹس کے آرکیسٹریشن کے ساتھ منصوبہ بندی کرنے والا ایجنٹ

اس مثال میں، ایک Semantic Router Agent صارف کی درخواست وصول کرتا ہے (مثلاً، "مجھے اپنے سفر کے لیے ہوٹل کا منصوبہ چاہیے۔")۔

اس کے بعد منصوبہ ساز:

* ہوٹل کا منصوبہ وصول کرتا ہے: منصوبہ ساز صارف کا پیغام لیتا ہے اور سسٹم پرامپٹ (جس میں دستیاب ایجنٹس کی تفصیلات شامل ہیں) کی بنیاد پر ایک منظم سفری منصوبہ تیار کرتا ہے۔
* ایجنٹس اور ان کے ٹولز کی فہرست بناتا ہے: ایجنٹ رجسٹری میں ایجنٹس کی فہرست (مثلاً پرواز، ہوٹل، کار کرائے پر لینے، اور سرگرمیوں کے لیے) اور ان کے فراہم کردہ فنکشنز یا ٹولز شامل ہوتے ہیں۔
* منصوبہ متعلقہ ایجنٹس کو بھیجتا ہے: ذیلی کاموں کی تعداد کے مطابق، منصوبہ ساز یا تو پیغام براہِ راست کسی مخصوص ایجنٹ کو بھیجتا ہے (ایک کام والے حالات میں) یا متعدد ایجنٹس کے باہمی تعاون کے لیے گروپ چیٹ مینیجر کے ذریعے رابطہ کرتا ہے۔
* نتیجے کا خلاصہ پیش کرتا ہے: آخر میں، منصوبہ ساز وضاحت کے لیے تیار کردہ منصوبے کا خلاصہ پیش کرتا ہے۔
درج ذیل Python کوڈ کا نمونہ ان مراحل کی وضاحت کرتا ہے:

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

اس کے بعد پچھلے کوڈ کا آؤٹ پٹ دیا گیا ہے، اور آپ اس منظم آؤٹ پٹ کو `assigned_agent` تک پہنچانے اور آخری صارف کے لیے سفری منصوبے کا خلاصہ پیش کرنے کے لیے استعمال کر سکتے ہیں۔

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

[Foundry نوٹ بک کا سیٹ اپ](../00-course-setup/README.md#verify-your-setup) مکمل کریں، پھر [منصوبہ بندی کی نوٹ بک](./code_samples/07-python-agent-framework.ipynb) چلائیں۔ اس کے بکنگ ٹولز محض نقل کیے گئے ہیں؛ سفری سروس کی اسناد کی ضرورت نہیں۔

### تکراری منصوبہ بندی

کچھ کاموں میں آگے پیچھے کی کارروائی یا دوبارہ منصوبہ بندی درکار ہوتی ہے، جہاں ایک ذیلی کام کا نتیجہ اگلے کام پر اثر انداز ہوتا ہے۔ مثال کے طور پر، اگر پروازوں کی بکنگ کے دوران ایجنٹ کو ڈیٹا کی کوئی غیر متوقع شکل ملتی ہے، تو ہوٹل کی بکنگ پر آگے بڑھنے سے پہلے اسے اپنی حکمتِ عملی بدلنے کی ضرورت پڑ سکتی ہے۔

اس کے علاوہ، صارف کی رائے (مثلاً کسی انسان کا یہ فیصلہ کرنا کہ وہ پہلے کی پرواز کو ترجیح دیتا ہے) جزوی طور پر دوبارہ منصوبہ بندی کا باعث بن سکتی ہے۔ یہ متحرک اور تکراری طریقہ یقینی بناتا ہے کہ حتمی حل حقیقی دنیا کی پابندیوں اور صارف کی بدلتی ترجیحات سے مطابقت رکھتا ہو۔

مثلاً، نمونہ کوڈ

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

مزید جامع منصوبہ بندی کے لیے، پیچیدہ کاموں کے حل کی خاطر Magnetic One کا <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">بلاگ پوسٹ</a> ضرور دیکھیں۔

## خلاصہ

اس مضمون میں ہم نے ایک ایسی مثال دیکھی ہے کہ ہم ایک ایسا منصوبہ ساز کیسے بنا سکتے ہیں جو دستیاب اور متعین کردہ ایجنٹس کو متحرک طور پر منتخب کر سکے۔ منصوبہ ساز کا آؤٹ پٹ کاموں کو تقسیم کرتا ہے اور ایجنٹس کو تفویض کرتا ہے تاکہ انہیں انجام دیا جا سکے۔ یہ فرض کیا جاتا ہے کہ ایجنٹس کو کام انجام دینے کے لیے درکار فنکشنز/ٹولز تک رسائی حاصل ہے۔ ایجنٹس کے علاوہ، مزید تخصیص کے لیے آپ عکاسی، خلاصہ ساز، اور راؤنڈ رابن چیٹ جیسے دیگر پیٹرنز بھی شامل کر سکتے ہیں۔

## اضافی وسائل

Magentic One - پیچیدہ کاموں کو حل کرنے کے لیے ایک عمومی کثیر ایجنٹ نظام، جس نے متعدد چیلنجنگ ایجنٹک بینچ مارکس میں متاثر کن نتائج حاصل کیے ہیں۔ حوالہ: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>۔ اس نفاذ میں آرکیسٹریٹر کام سے متعلق مخصوص منصوبے بناتا ہے اور یہ کام دستیاب ایجنٹس کو سونپتا ہے۔ منصوبہ بندی کے علاوہ، آرکیسٹریٹر کام کی پیش رفت کی نگرانی کے لیے ایک ٹریکنگ میکانزم بھی استعمال کرتا ہے اور ضرورت پڑنے پر نئے سرے سے منصوبہ بندی کرتا ہے۔

### منصوبہ بندی کے ڈیزائن پیٹرن کے بارے میں مزید سوالات ہیں؟

دوسرے سیکھنے والوں سے ملنے، دفتری اوقات کے سیشنز میں شرکت کرنے اور AI ایجنٹس سے متعلق اپنے سوالات کے جوابات حاصل کرنے کے لیے [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) میں شامل ہوں۔

## پچھلا سبق

[قابلِ اعتماد AI ایجنٹس بنانا](../06-building-trustworthy-agents/README.md)

## اگلا سبق

[کثیر ایجنٹ ڈیزائن پیٹرن](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->