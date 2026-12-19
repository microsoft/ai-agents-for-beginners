[![الگوی طراحی برنامه‌ریزی](../../../translated_images/fa/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(برای دیدن ویدئوی این درس، روی تصویر بالا کلیک کنید)_

# طراحی برنامه‌ریزی

## مقدمه

در این درس به این موارد می‌پردازیم

* تعریف یک هدف کلی روشن و تقسیم کار پیچیده به کارهای قابل‌مدیریت.
* استفاده از خروجی ساختاریافته برای دریافت پاسخ‌هایی قابل‌اعتمادتر و قابل‌خواندن برای ماشین.
* به‌کارگیری رویکردی رویدادمحور برای مدیریت کارهای پویا و ورودی‌های پیش‌بینی‌نشده.

## اهداف یادگیری

پس از پایان این درس، با موارد زیر آشنا خواهید شد:

* شناسایی و تعیین هدفی کلی برای عامل هوش مصنوعی، به‌گونه‌ای که دقیقاً بداند چه چیزی باید محقق شود.
* تقسیم یک کار پیچیده به زیروظایف قابل‌مدیریت و مرتب‌کردن آن‌ها در توالی‌ای منطقی.
* در اختیار عامل‌ها قراردادن ابزارهای مناسب (برای مثال، ابزارهای جست‌وجو یا تحلیل داده)و تصمیم‌گیری دربارهٔ زمان و نحوهٔ استفاده از آن‌ها و مدیریت موقعیت‌های پیش‌بینی‌نشده‌ای که پیش می‌آیند.
* ارزیابی نتایج زیروظایف، سنجش عملکرد و تکرار اقدامات برای بهبود خروجی نهایی.

## تعریف هدف کلی و تقسیم یک کار

![تعریف هدف‌ها و کارها](../../../translated_images/fa/defining-goals-tasks.d70439e19e37c47a.webp)

بیشتر کارهای دنیای واقعی آن‌قدر پیچیده‌اند که نمی‌توان آن‌ها را در یک گام انجام داد. عامل هوش مصنوعی برای هدایت برنامه‌ریزی و اقداماتش به هدفی روشن و مختصر نیاز دارد. برای نمونه، هدف زیر را در نظر بگیرید:

    "Generate a 3-day travel itinerary."

بیان این هدف ساده است، اما همچنان به دقیق‌ترشدن نیاز دارد. هرچه هدف روشن‌تر باشد، عامل بهتر می‌تواند (و هر همکار انسانی) بر دستیابی به نتیجهٔ درست تمرکز کنند؛ برای مثال، تهیهٔ برنامهٔ سفر جامعی شامل گزینه‌های پرواز، پیشنهادهای هتل و فعالیت‌های پیشنهادی.

### تقسیم کار

وقتی کارهای بزرگ یا پیچیده به زیروظایف کوچک‌تر و هدف‌محور تقسیم شوند، مدیریت آن‌ها آسان‌تر می‌شود.
برای نمونهٔ برنامهٔ سفر، می‌توانید هدف را به این بخش‌ها تقسیم کنید:

* رزرو پرواز
* رزرو هتل
* اجارهٔ خودرو
* شخصی‌سازی

سپس می‌توان هر زیروظیفه را به عامل‌ها یا فرایندهای ویژهٔ آن سپرد. ممکن است عاملی در یافتن بهترین پیشنهادهای پرواز تخصص داشته باشد و عامل دیگری روی رزرو هتل تمرکز کند و به همین ترتیب ادامه یابد. سپس یک عامل هماهنگ‌کننده یا «پایین‌دستی» می‌تواند این نتایج را در قالب برنامهٔ سفری منسجم برای کاربر نهایی گردآوری کند.

این رویکرد ماژولار همچنین امکان بهبودهای تدریجی را فراهم می‌کند. برای نمونه، می‌توانید عامل‌های ویژه‌ای برای پیشنهاد غذا یا معرفی فعالیت‌های محلی اضافه کنید و به‌مرور برنامهٔ سفر را بهبود دهید.

### خروجی ساختاریافته

مدل‌های زبانی بزرگ (مدل‌های زبانی بزرگ) می‌توانند خروجی ساختاریافته تولید کنند (برای مثال، JSON) که تجزیه و پردازش آن برای عامل‌ها یا سرویس‌های پایین‌دستی آسان‌تر است. این قابلیت به‌ویژه در بافت چندعاملی مفید است؛ جایی که پس از دریافت خروجی برنامه‌ریزی می‌توانیم این کارها را اجرا کنیم.

قطعه‌کد پایتون زیر نمونه‌ای ساده از عامل برنامه‌ریزی را نشان می‌دهد که هدفی را به زیروظایف تقسیم می‌کند و برنامه‌ای ساختاریافته تولید می‌کند:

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

### عامل برنامه‌ریزی با ارکستراسیون چندعاملی

در این نمونه، یک عامل مسیریاب معنایی درخواست کاربر را دریافت می‌کند (برای مثال، «برای سفرم به برنامه‌ای برای رزرو هتل نیاز دارم.»).

سپس برنامه‌ریز این کارها را انجام می‌دهد:

* دریافت برنامهٔ هتل: برنامه‌ریز پیام کاربر را می‌گیرد و بر اساس اعلان سیستمی (که جزئیات عامل‌های در دسترس را دربرمی‌گیرد)یک برنامهٔ سفر ساختاریافته تولید می‌کند.
* فهرست‌کردن عامل‌ها و ابزارهایشان: فهرست عامل‌ها، فهرستی از عامل‌ها را در خود دارد (برای مثال، عامل‌های پرواز، هتل، اجارهٔ خودرو و فعالیت‌ها) همراه با توابع یا ابزارهایی که ارائه می‌دهند.
* مسیریابی برنامه به عامل‌های مربوطه: بسته به تعداد زیروظایف، برنامه‌ریز پیام را مستقیماً به عاملی ویژه می‌فرستد (در حالت‌هایی که فقط یک کار وجود دارد) یا برای همکاری چندعاملی، از طریق مدیر گفت‌وگوی گروهی هماهنگی می‌کند.
* خلاصه‌کردن نتیجه: در پایان، برنامه‌ریز برنامهٔ تولیدشده را برای وضوح بیشتر خلاصه می‌کند.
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

خروجی کد قبلی در ادامه آمده است؛ سپس می‌توانید از این خروجی ساختاریافته برای مسیریابی `assigned_agent` و خلاصه‌کردن برنامهٔ سفر برای کاربر نهایی استفاده کنید.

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

مراحل [راه‌اندازی دفترچهٔ یادداشت Foundry](../00-course-setup/README.md#verify-your-setup)را کامل کنید و سپس [دفترچهٔ برنامه‌ریزی](./code_samples/07-python-agent-framework.ipynb)را اجرا کنید. ابزارهای رزرو آن شبیه‌سازی شده‌اند؛ نیازی به اطلاعات کاربری سرویس‌های مسافرتی نیست.

### برنامه‌ریزی تکرارشونده

برخی کارها به رفت‌وبرگشت یا برنامه‌ریزی دوباره نیاز دارند؛ در این حالت، نتیجهٔ یک زیروظیفه بر زیروظیفهٔ بعدی اثر می‌گذارد. برای نمونه، اگر عامل هنگام رزرو پرواز با قالب داده‌ای پیش‌بینی‌نشده‌ای روبه‌رو شود، ممکن است پیش از ادامه‌دادن به رزرو هتل، راهبرد خود را تغییر دهد.

همچنین، بازخورد کاربر (برای مثال، تصمیم یک انسان مبنی بر ترجیح پروازی زودتر) می‌تواند باعث برنامه‌ریزی دوبارهٔ بخشی از کار شود. این رویکرد پویا و تکرارشونده تضمین می‌کند که راهکار نهایی با محدودیت‌های دنیای واقعی و ترجیحات در حال تغییر کاربر هم‌راستا باشد.

برای نمونه، کد را ببینید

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

برای برنامه‌ریزی جامع‌تر، حتماً نگاهی به <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">مقالهٔ وبلاگ</a> دربارهٔ حل کارهای پیچیده بیندازید.

## خلاصه

در این مقاله نمونه‌ای دیدیم از اینکه چگونه می‌توانیم برنامه‌ریزی‌گر‌ای بسازیم که عامل‌های موجودِ تعریف‌شده را به‌صورت پویا انتخاب کند. خروجی برنامه‌ریز کارها را به زیروظایف تقسیم می‌کند و عامل‌ها را به آن‌ها اختصاص می‌دهد تا اجرا شوند. فرض بر این است که عامل‌ها به توابع/و ابزارهای موردنیاز برای انجام کار دسترسی دارند. علاوه بر عامل‌ها، می‌توانید الگوهای دیگری مانند بازاندیشی، خلاصه‌ساز و گفت‌وگوی نوبتی را هم برای سفارشی‌سازی بیشتر به‌کار بگیرید.

## منابع بیشتر

Magentic One — یک سامانهٔ چندعاملی همه‌منظوره برای حل کارهای پیچیده که در چندین معیارسنج چالش‌برانگیز عامل‌محور به نتایج چشمگیری دست یافته است. مرجع: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. در این پیاده‌سازی، ارکستراتور برنامه‌هایی ویژهٔ هر کار ایجاد می‌کند و آن‌ها را به عامل‌های در دسترس می‌سپارد. ارکستراتور علاوه بر برنامه‌ریزی، از سازوکاری برای ردیابی و پایش پیشرفت کار استفاده می‌کند و در صورت نیاز دوباره برنامه‌ریزی می‌کند.

### دربارهٔ الگوی طراحی برنامه‌ریزی پرسش‌های بیشتری دارید؟

به [دیسکورد Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) بپیوندید تا با یادگیرندگان دیگر آشنا شوید، در ساعات پرسش‌وپاسخ شرکت کنید و پاسخ پرسش‌هایتان را دربارهٔ عامل‌های هوش مصنوعی دریافت کنید.

## درس قبلی

[ساخت عامل‌های هوش مصنوعی قابل‌اعتماد](../06-building-trustworthy-agents/README.md)

## درس بعدی

[الگوی طراحی چندعاملی](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->