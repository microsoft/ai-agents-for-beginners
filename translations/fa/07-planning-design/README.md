[![الگوی طراحی برنامه‌ریزی](../../../translated_images/fa/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(برای تماشای ویدیوی این درس، روی تصویر بالا کلیک کنید)_

# طراحی برنامه‌ریزی

## مقدمه

این درس به موضوعات زیر می‌پردازد

* تعریف یک هدف کلی روشن و تقسیم یک وظیفهٔ پیچیده به وظایف قابل‌مدیریت.
* استفاده از خروجی ساختاریافته برای دریافت پاسخ‌هایی قابل‌اتکاتر و خوانا برای ماشین.
* به‌کارگیری رویکردی رویدادمحور برای مدیریت وظایف پویا و ورودی‌های پیش‌بینی‌نشده.

## اهداف یادگیری

پس از تکمیل این درس، با موارد زیر آشنا خواهید شد:

* شناسایی و تعیین یک هدف کلی برای عامل هوش مصنوعی، به‌گونه‌ای که به‌روشنی بداند چه چیزی باید محقق شود.
* شکستن یک وظیفهٔ پیچیده به زیروظایف قابل‌مدیریت و سازمان‌دهی آن‌ها در یک توالی منطقی.
* مجهز کردن عامل‌ها به ابزارهای مناسب (برای مثال، ابزارهای جست‌وجو یا تحلیل داده)، تصمیم‌گیری دربارهٔ زمان و نحوهٔ استفاده از آن‌ها و مدیریت موقعیت‌های پیش‌بینی‌نشده.
* ارزیابی نتایج زیروظایف، سنجش عملکرد و تکرار اقدامات برای بهبود خروجی نهایی.

## تعریف هدف کلی و شکستن یک وظیفه

![تعریف اهداف و وظایف](../../../translated_images/fa/defining-goals-tasks.d70439e19e37c47a.webp)

بیشتر وظایف دنیای واقعی برای انجام در یک مرحله بیش از حد پیچیده هستند. عامل هوش مصنوعی برای هدایت برنامه‌ریزی و اقداماتش به یک هدف موجز نیاز دارد. برای مثال، این هدف را در نظر بگیرید:

    "Generate a 3-day travel itinerary."

بیان این هدف ساده است، اما همچنان به دقیق‌تر شدن نیاز دارد. هرچه هدف روشن‌تر باشد، عامل (و هر همکار انسانی) بهتر می‌تواند بر دستیابی به نتیجهٔ مطلوب متمرکز شود؛ مثلاً تهیهٔ برنامهٔ سفری جامع شامل گزینه‌های پرواز، پیشنهادهای هتل و فعالیت‌های پیشنهادی.

### تجزیهٔ وظایف

وظایف بزرگ یا پیچیده را می‌توان با تقسیم آن‌ها به زیروظایف کوچک‌تر و هدف‌محور، ساده‌تر مدیریت کرد.
برای نمونهٔ برنامهٔ سفر، می‌توانید هدف را به این بخش‌ها تقسیم کنید:

* رزرو پرواز
* رزرو هتل
* اجارهٔ خودرو
* شخصی‌سازی

سپس می‌توان هر زیروظیفه را به عامل‌ها یا فرایندهای اختصاصی سپرد. ممکن است یک عامل در جست‌وجوی بهترین پیشنهادهای پرواز تخصص داشته باشد، عامل دیگری بر رزرو هتل تمرکز کند و به همین ترتیب. در ادامه، یک عامل هماهنگ‌کننده یا «مرحلهٔ بعدی» می‌تواند این نتایج را در قالب یک برنامهٔ سفر منسجم برای کاربر نهایی گردآوری کند.

این رویکرد ماژولار امکان بهبود تدریجی را نیز فراهم می‌کند. برای نمونه، می‌توانید عامل‌های تخصصی برای پیشنهاد غذا یا پیشنهاد فعالیت‌های محلی اضافه کنید و به‌مرور برنامهٔ سفر را بهبود دهید.

### خروجی ساختاریافته

مدل‌های زبانی بزرگ (LLMها) می‌توانند خروجی ساختاریافته (برای مثال، JSON) تولید کنند که تجزیه و پردازش آن برای عامل‌ها یا سرویس‌های مراحل بعدی آسان‌تر است. این قابلیت به‌ویژه در بافت چندعاملی سودمند است؛ زیرا پس از دریافت خروجی برنامه‌ریزی می‌توانیم این وظایف را اجرا کنیم.

قطعه‌کد پایتون زیر نمونه‌ای از یک عامل برنامه‌ریز ساده را نشان می‌دهد که هدف را به زیروظایف تجزیه می‌کند و یک برنامهٔ ساختاریافته تولید می‌کند:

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

### عامل برنامه‌ریز با هماهنگ‌سازی چندعاملی

در این مثال، یک عامل مسیریاب معنایی درخواست کاربر را دریافت می‌کند (برای مثال، «برای سفرم به برنامه‌ای برای هتل نیاز دارم.»).

سپس برنامه‌ریز:

* برنامهٔ هتل را دریافت می‌کند: برنامه‌ریز پیام کاربر را می‌گیرد و بر اساس یک اعلان سیستمی (شامل جزئیات عامل‌های در دسترس)، یک برنامهٔ سفر ساختاریافته تولید می‌کند.
* عامل‌ها و ابزارهای آن‌ها را فهرست می‌کند: فهرست عامل‌ها، فهرستی از عامل‌ها (برای مثال، پرواز، هتل، اجارهٔ خودرو و فعالیت‌ها) و همچنین توابع یا ابزارهایی را که ارائه می‌دهند، در خود نگه می‌دارد.
* برنامه را به عامل‌های مربوطه هدایت می‌کند: بسته به تعداد زیروظایف، برنامه‌ریز یا پیام را مستقیماً به یک عامل اختصاصی می‌فرستد (برای سناریوهای تک‌وظیفه‌ای) یا از طریق مدیر گفت‌وگوی گروهی برای همکاری چندعاملی هماهنگی می‌کند.
* نتیجه را خلاصه می‌کند: در نهایت، برنامه‌ریز برای شفافیت، برنامهٔ تولیدشده را خلاصه می‌کند.
نمونه‌کد پایتون زیر این مراحل را نشان می‌دهد:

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

در ادامه، خروجی کد قبلی آمده است؛ سپس می‌توانید از این خروجی ساختاریافته برای هدایت به `assigned_agent` و خلاصه‌سازی برنامهٔ سفر برای کاربر نهایی استفاده کنید.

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

[راه‌اندازی دفترچهٔ یادداشت Foundry](../00-course-setup/README.md#verify-your-setup) را کامل کنید، سپس [دفترچهٔ یادداشت برنامه‌ریزی](./code_samples/07-python-agent-framework.ipynb) را اجرا کنید. ابزارهای رزرو آن شبیه‌سازی شده‌اند؛ نیازی به اطلاعات اعتبارنامهٔ سرویس‌های سفر نیست.

### برنامه‌ریزی تکرارشونده

برخی وظایف به رفت‌وبرگشت یا برنامه‌ریزی دوباره نیاز دارند؛ در این حالت، نتیجهٔ یک زیروظیفه بر زیروظیفهٔ بعدی اثر می‌گذارد. برای مثال، اگر عامل هنگام رزرو پرواز با قالب دادهٔ پیش‌بینی‌نشده‌ای روبه‌رو شود، ممکن است لازم باشد پیش از پرداختن به رزرو هتل، راهبرد خود را با آن سازگار کند.

افزون بر این، بازخورد کاربر (برای مثال، تصمیم یک فرد مبنی بر ترجیح پروازی زودتر) می‌تواند برنامه‌ریزی دوبارهٔ بخشی از کار را آغاز کند. این رویکرد پویا و تکرارشونده تضمین می‌کند که راه‌حل نهایی با محدودیت‌های دنیای واقعی و ترجیحات در حال تغییر کاربر هماهنگ باشد.

برای مثال، کد نمونه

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

برای برنامه‌ریزی جامع‌تر، برای حل وظایف پیچیده، حتماً <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">پست وبلاگ</a> Magnetic One را ببینید.

## خلاصه

در این مقاله نمونه‌ای دیدیم از چگونگی ساخت برنامه‌ریزی که بتواند عامل‌های موجودِ تعریف‌شده را به‌صورت پویا انتخاب کند. خروجی برنامه‌ریز، وظایف را تجزیه و عامل‌ها را تعیین می‌کند تا وظایف اجرا شوند. فرض بر این است که عامل‌ها به توابع/ابزارهای موردنیاز برای انجام وظیفه دسترسی دارند. علاوه بر عامل‌ها، می‌توانید الگوهای دیگری مانند بازتاب، خلاصه‌ساز و گفت‌وگوی نوبتی را نیز برای سفارشی‌سازی بیشتر به کار بگیرید.

## منابع بیشتر

Magentic One - یک سامانهٔ چندعاملی همه‌منظوره برای حل وظایف پیچیده که در چندین معیارسنج چالش‌برانگیز عامل‌محور نتایج چشمگیری به دست آورده است. مرجع: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. در این پیاده‌سازی، هماهنگ‌کننده برنامه‌های ویژهٔ هر وظیفه را ایجاد و آن‌ها را به عامل‌های در دسترس واگذار می‌کند. افزون بر برنامه‌ریزی، هماهنگ‌کننده از سازوکاری برای ردیابی و نظارت بر پیشرفت وظیفه استفاده می‌کند و در صورت نیاز دوباره برنامه‌ریزی می‌کند.

### پرسش‌های بیشتری دربارهٔ الگوی طراحی برنامه‌ریزی دارید؟

به [دیسکورد Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) بپیوندید تا با دیگران در حال یادگیری آشنا شوید، در ساعات پرسش‌وپاسخ شرکت کنید و پاسخ پرسش‌های خود دربارهٔ عامل‌های هوش مصنوعی را دریافت کنید.

## درس قبلی

[ساخت عامل‌های هوش مصنوعی قابل‌اعتماد](../06-building-trustworthy-agents/README.md)

## درس بعدی

[الگوی طراحی چندعاملی](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->