[![نمط تصميم التخطيط](../../../translated_images/ar/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(انقر على الصورة أعلاه لمشاهدة فيديو هذا الدرس)_

# تصميم التخطيط

## المقدمة

سيتناول هذا الدرس

* تحديد هدف عام واضح وتقسيم مهمة معقدة إلى مهام يمكن إدارتها.
* الاستفادة من المخرجات المنظّمة للحصول على استجابات أكثر موثوقية وقابلة للقراءة آليًا.
* تطبيق نهج قائم على الأحداث للتعامل مع المهام الديناميكية والمدخلات غير المتوقعة.

## أهداف التعلّم

بعد إكمال هذا الدرس، ستكون لديك معرفة بما يلي:

* تحديد هدف عام لوكيل ذكاء اصطناعي ووضعه، مع ضمان معرفة الوكيل بوضوح بما يجب تحقيقه.
* تقسيم مهمة معقدة إلى مهام فرعية يمكن إدارتها وتنظيمها في تسلسل منطقي.
* تزويد الوكلاء بالأدوات المناسبة (مثل أدوات البحث أو أدوات تحليل البيانات)، وتحديد متى وكيف تُستخدم، والتعامل مع المواقف غير المتوقعة التي تطرأ.
* تقييم نتائج المهام الفرعية، وقياس الأداء، وتكرار الإجراءات لتحسين المخرجات النهائية.

## تحديد الهدف العام وتقسيم المهمة

![تحديد الأهداف والمهام](../../../translated_images/ar/defining-goals-tasks.d70439e19e37c47a.webp)

معظم المهام الواقعية معقدة للغاية بحيث لا يمكن إنجازها في خطوة واحدة. يحتاج وكيل الذكاء الاصطناعي إلى هدف موجز لتوجيه تخطيطه وإجراءاته. على سبيل المثال، فكّر في الهدف التالي:

    "Generate a 3-day travel itinerary."

رغم سهولة صياغته، لا يزال هذا الهدف بحاجة إلى مزيد من التحديد. كلما كان الهدف أوضح، زادت قدرة الوكيل (وأي متعاونين بشريين) على التركيز على تحقيق النتيجة المناسبة، مثل إنشاء برنامج رحلة شامل يتضمن خيارات الرحلات الجوية وتوصيات الفنادق واقتراحات الأنشطة.

### تقسيم المهام

تصبح المهام الكبيرة أو المعقدة أسهل في إدارتها عند تقسيمها إلى مهام فرعية أصغر وموجّهة نحو هدف.
في مثال برنامج رحلة السفر، يمكنك تقسيم الهدف إلى:

* حجز الرحلات الجوية
* حجز الفندق
* استئجار سيارة
* التخصيص

يمكن بعد ذلك إسناد كل مهمة فرعية إلى وكلاء أو عمليات مخصصة. فقد يتخصص أحد الوكلاء في البحث عن أفضل عروض الرحلات الجوية، بينما يركز آخر على حجوزات الفنادق، وهكذا. بعد ذلك، يمكن لوكيل تنسيق أو وكيل «لاحق» تجميع هذه النتائج في برنامج رحلة متكامل للمستخدم النهائي.

يتيح هذا النهج المعياري أيضًا إجراء تحسينات تدريجية. فعلى سبيل المثال، يمكنك إضافة وكلاء متخصصين لتوصيات الطعام أو اقتراحات الأنشطة المحلية وتحسين برنامج الرحلة بمرور الوقت.

### المخرجات المنظّمة

يمكن لنماذج اللغة الكبيرة (LLMs) إنشاء مخرجات منظّمة (مثل JSON) يسهل على الوكلاء أو الخدمات اللاحقة تحليلها ومعالجتها. ويكون هذا مفيدًا بشكل خاص في سياق متعدد الوكلاء، حيث يمكننا تنفيذ هذه المهام بعد استلام مخرجات التخطيط.

يوضح مقتطف Python التالي وكيل تخطيط بسيطًا يقسم هدفًا إلى مهام فرعية وينشئ خطة منظّمة:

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

### وكيل تخطيط مع تنسيق متعدد الوكلاء

في هذا المثال، يتلقى وكيل التوجيه الدلالي طلبًا من المستخدم (مثل: "أحتاج إلى خطة فندق لرحلتي.").

ثم يقوم المخطِّط بما يلي:

* استلام خطة الفندق: يتلقى المخطِّط رسالة المستخدم، وينشئ خطة سفر منظّمة استنادًا إلى موجه النظام (بما في ذلك تفاصيل الوكلاء المتاحين).
* عرض الوكلاء وأدواتهم: يحتوي سجل الوكلاء على قائمة بالوكلاء (مثل وكلاء الرحلات الجوية والفنادق واستئجار السيارات والأنشطة)، إلى جانب الوظائف أو الأدوات التي يقدمونها.
* توجيه الخطة إلى الوكلاء المعنيين: وفقًا لعدد المهام الفرعية، إما أن يرسل المخطِّط الرسالة مباشرةً إلى وكيل مخصص (في سيناريوهات المهام الفردية)، أو ينسق عبر مدير دردشة جماعية للتعاون بين الوكلاء المتعددين.
* تلخيص النتيجة: أخيرًا، يلخص المخطِّط الخطة المُنشأة لتوضيحها.
يوضح نموذج التعليمات البرمجية التالي بلغة Python هذه الخطوات:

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

ما يلي هو مخرجات التعليمات البرمجية السابقة، ويمكنك بعد ذلك استخدام هذه المخرجات المنظّمة للتوجيه إلى `assigned_agent` وتلخيص خطة السفر للمستخدم النهائي.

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

أكمل [إعداد دفتر ملاحظات Foundry](../00-course-setup/README.md#verify-your-setup)، ثم شغّل [دفتر التخطيط](./code_samples/07-python-agent-framework.ipynb). أدوات الحجز فيه محاكاة؛ ولا حاجة إلى بيانات اعتماد لخدمات السفر.

### التخطيط التكراري

تتطلب بعض المهام تبادلًا متكررًا أو إعادة تخطيط، حيث تؤثر نتيجة إحدى المهام الفرعية في المهمة التالية. على سبيل المثال، إذا اكتشف الوكيل تنسيق بيانات غير متوقع أثناء حجز الرحلات الجوية، فقد يحتاج إلى تكييف استراتيجيته قبل الانتقال إلى حجوزات الفنادق.

بالإضافة إلى ذلك، يمكن لملاحظات المستخدم (مثل قرار شخص بتفضيل رحلة جوية أبكر) أن تؤدي إلى إعادة تخطيط جزئية. يضمن هذا النهج الديناميكي والتكراري توافق الحل النهائي مع قيود العالم الواقعي وتغيّر تفضيلات المستخدم.

مثال على التعليمات البرمجية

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

لمزيد من التخطيط الشامل، اطّلع على <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">منشور المدونة</a> الخاص بـ Magnetic One لحل المهام المعقدة.

## الملخص

تناولنا في هذا المقال مثالًا على كيفية إنشاء مخطِّط يمكنه اختيار الوكلاء المتاحين المحددين ديناميكيًا. تقسم مخرجات المخطِّط المهام وتُسنِدها إلى الوكلاء حتى يتسنى تنفيذها. ويُفترض أن لدى الوكلاء إمكانية الوصول إلى الوظائف/الأدوات اللازمة لتنفيذ المهمة. وإلى جانب الوكلاء، يمكنك تضمين أنماط أخرى مثل التأمل والتلخيص والدردشة بالتناوب، لمزيد من التخصيص.

## موارد إضافية

Magentic One - نظام متعدد الوكلاء عام لحل المهام المعقدة، وقد حقق نتائج مثيرة للإعجاب في العديد من معايير تقييم الوكلاء الصعبة. المرجع: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. في هذا التنفيذ، ينشئ المنسّق خططًا خاصة بالمهام ويفوض هذه المهام إلى الوكلاء المتاحين. وإلى جانب التخطيط، يستخدم المنسّق أيضًا آلية تتبع لمراقبة تقدم المهمة وإعادة التخطيط حسب الحاجة.

### هل لديك المزيد من الأسئلة حول نمط تصميم التخطيط؟

انضم إلى [Discord الخاص بـ Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) للتعرّف على متعلمين آخرين، وحضور ساعات الاستقبال، والحصول على إجابات لأسئلتك حول وكلاء الذكاء الاصطناعي.

## الدرس السابق

[إنشاء وكلاء ذكاء اصطناعي جديرين بالثقة](../06-building-trustworthy-agents/README.md)

## الدرس التالي

[نمط تصميم متعدد الوكلاء](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->