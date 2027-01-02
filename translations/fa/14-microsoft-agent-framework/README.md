# کاوش در Microsoft Agent Framework

![چارچوب Agent](../../../translated_images/fa/lesson-14-thumbnail.90df0065b9d234ee.webp)

### مقدمه

در این درس به این موارد می‌پردازیم:

- آشنایی با Microsoft Agent Framework: ویژگی‌ها و ارزش‌های کلیدی  
- بررسی مفاهیم کلیدی Microsoft Agent Framework
- الگوهای پیشرفته MAF: گردش‌کارها، میان‌افزار و حافظه

## اهداف یادگیری

پس از تکمیل این درس، می‌دانید چگونه:

- عامل‌های هوش مصنوعی آمادهٔ محیط عملیاتی را با Microsoft Agent Framework بسازید
- ویژگی‌های اصلی Microsoft Agent Framework را برای موارد کاربرد عامل‌محور خود به‌کار بگیرید
- از الگوهای پیشرفته، از جمله گردش‌کارها، میان‌افزار و مشاهده‌پذیری، استفاده کنید

## نمونه‌های کد 

نمونه‌های کد مربوط به [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) را می‌توانید در این مخزن، در مسیر `xx-python-agent-framework` و `xx-dotnet-agent-framework` پیدا کنید.

## آشنایی با Microsoft Agent Framework

![معرفی چارچوب](../../../translated_images/fa/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) چارچوب یکپارچهٔ مایکروسافت برای ساخت عامل‌های هوش مصنوعی است. این چارچوب انعطاف‌پذیری لازم برای پاسخ‌گویی به طیف گستردهٔ موارد کاربرد عامل‌محور در محیط‌های عملیاتی و پژوهشی را فراهم می‌کند، از جمله:

- **هماهنگ‌سازی ترتیبی عامل‌ها** در موقعیت‌هایی که به گردش‌کارهای گام‌به‌گام نیاز است.
- **هماهنگ‌سازی هم‌زمان** در موقعیت‌هایی که عامل‌ها باید هم‌زمان وظایفی را انجام دهند.
- **هماهنگ‌سازی گفت‌وگوی گروهی** در موقعیت‌هایی که عامل‌ها می‌توانند برای انجام یک کار با هم همکاری کنند.
- **هماهنگ‌سازی واگذاری کار** در موقعیت‌هایی که عامل‌ها با تکمیل زیروظایف، کار را به یکدیگر واگذار می‌کنند.
- **هماهنگ‌سازی مغناطیسی** در موقعیت‌هایی که یک عامل مدیر، فهرستی از وظایف ایجاد و اصلاح می‌کند و هماهنگی عامل‌های فرعی را برای تکمیل کار بر عهده می‌گیرد.

برای عرضهٔ عامل‌های هوش مصنوعی در محیط عملیاتی، MAF همچنین این قابلیت‌ها را در نظر گرفته است:

- **مشاهده‌پذیری** از طریق استفاده از OpenTelemetry؛ به‌طوری‌که هر کنش عامل هوش مصنوعی، از جمله فراخوانی ابزار، گام‌های هماهنگ‌سازی، جریان‌های استدلال و پایش عملکرد، از طریق داشبوردهای Microsoft Foundry قابل مشاهده است.
- **امنیت** با میزبانی بومی عامل‌ها در Microsoft Foundry که شامل کنترل‌های امنیتی مانند دسترسی مبتنی بر نقش، مدیریت خصوصی داده‌ها و ایمنی محتوای داخلی است.
- **پایداری** زیرا رشته‌ها و گردش‌کارهای عامل می‌توانند متوقف شوند، از سر گرفته شوند و پس از خطا بازیابی شوند؛ این قابلیت اجرای فرایندهای طولانی‌تر را ممکن می‌سازد.
- **کنترل** زیرا از گردش‌کارهایی با حضور انسان در حلقه پشتیبانی می‌شود که در آن‌ها وظایف به تأیید انسانی نیاز دارند.

Microsoft Agent Framework همچنین بر تعامل‌پذیری تمرکز دارد و این کار را از راه‌های زیر انجام می‌دهد:

- **مستقل بودن از ابر** - عامل‌ها می‌توانند در کانتینرها، به‌صورت محلی و در چندین ابر مختلف اجرا شوند.
- **مستقل بودن از ارائه‌دهنده** - عامل‌ها را می‌توان با SDK دلخواه شما، از جمله Azure OpenAI و OpenAI، ایجاد کرد
- **ادغام استانداردهای باز** - عامل‌ها می‌توانند از پروتکل‌هایی مانند Agent-to-Agent(A2A) و Model Context Protocol (MCP) برای کشف و استفاده از عامل‌ها و ابزارهای دیگر بهره بگیرند.
- **افزونه‌ها و اتصال‌دهنده‌ها** - می‌توان به سرویس‌های داده و حافظه مانند Microsoft Fabric، SharePoint، Pinecone و Qdrant متصل شد.

بیایید ببینیم این قابلیت‌ها چگونه در برخی از مفاهیم اصلی Microsoft Agent Framework به‌کار گرفته می‌شوند.

کد Microsoft Agent Framework خود را به‌صورت محلی اجرا کنید، آن را به‌عنوان عامل میزبانی‌شده در Microsoft Foundry مستقر کنید یا به یک عاملِ مبتنی بر اعلان در Foundry وصل کنید. استفاده از عامل مبتنی بر اعلان یعنی Foundry هماهنگ‌سازی آن عامل را اجرا می‌کند؛ اما با استقرار یک عامل میزبانی‌شده، کد شما مسئول هماهنگ‌سازی است و Foundry میزبانی را مدیریت می‌کند. برای تفکیک [انواع عامل‌های مایکروسافت در یک نگاه، در درس ۰۲](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) و انتخاب چارچوب از گزینه‌های زمان اجرا و میزبانی، این مطلب را مرور کنید.

## مفاهیم کلیدی Microsoft Agent Framework

### عامل‌ها

![Agent Framework](../../../translated_images/fa/agent-components.410a06daf87b4fef.webp)

**ایجاد عامل‌ها**

ایجاد عامل با تعریف سرویس استنتاج آغاز می‌شود (ارائه‌دهندهٔ LLM)، مجموعه‌ای از
دستورالعمل‌هایی که عامل هوش مصنوعی باید دنبال کند، و یک `name`.
وابستگی‌های دوره را نصب کنید و پروژهٔ Microsoft Foundry خود را پیکربندی کنید
با استفاده از [راهنمای راه‌اندازی دوره](../00-course-setup/README.md) پیش از اجرای
این نمونه‌ها.

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

برای نقطهٔ پایانی مستقل Azure OpenAI، به [نمونهٔ Azure OpenAI درس ۲](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

همچنین دو کلاینت OpenAI دارد. تفاوت آن‌ها در این است که کدام
API را فراخوانی می‌کنند:

• **`OpenAIChatClient`**: از Responses API استفاده می‌کند؛ API جدیدتری که این دوره برای عامل‌ها و ابزارها به‌کار می‌برد.

• **`OpenAIChatCompletionClient`**: از Chat Completions API استفاده می‌کند؛ API قدیمی‌ترِ ارسال پیام و دریافت پاسخ که بسیاری از برنامه‌های موجود هنوز از آن استفاده می‌کنند.

در این دوره، هر دو کلاینت به استقرار یک مدل در Microsoft Foundry متصل می‌شوند. مقادیر
آن‌ها را `azure_endpoint` و `credential`را با استفاده از `AZURE_OPENAI_ENDPOINT` و
`AZURE_OPENAI_DEPLOYMENT` مقادیر موجود در [راهنمای راه‌اندازی دوره](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

اگر مطمئن نیستید کدام را انتخاب کنید، `OpenAIChatClient`را انتخاب کنید. مقدار `model` نام
استقرار Foundry شماست؛ بنابراین از
[برنامهٔ زمان‌بندی بازنشستگی مدل‌های Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
پیروی می‌کند، نه برنامهٔ OpenAI.

برای یک نقطهٔ پایانی Chat Completions سازگار با OpenAI، نشانی پایه و مدل آن را مشخص کنید.
این [MiniMax](https://platform.minimaxi.com/) نمونه همچنین به `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

برای عامل‌های راه‌دور که از پروتکل A2A استفاده می‌کنند، به [نمونهٔ A2A درس ۱۱](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**اجرای عامل‌ها**

از `agent.run()` برای دریافت پاسخ کامل استفاده کنید. برای دریافت به‌روزرسانی‌ها به‌محض رسیدن،
روی `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

همچنین می‌توان برای هر اجرای عامل، گزینه‌هایی جهت سفارشی‌سازی پارامترهایی مانند `max_tokens` مورد استفادهٔ عامل، `tools` که آن عامل مجاز به فراخوانی آن است، و حتی `model` خودِ عامل تنظیم کرد.

این قابلیت در مواردی سودمند است که برای انجام وظیفهٔ کاربر، به مدل‌ها یا ابزارهای مشخصی نیاز باشد.

**ابزارها**

ابزارها را می‌توان هنگام تعریف عامل نیز مشخص کرد:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

و همچنین هنگام اجرای عامل:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**نشست‌های عامل**

از `agent.create_session()` استفاده کنید و در هر اجرا همان نشست را ارسال کنید تا
وضعیت گفت‌وگو در طول نوبت‌ها حفظ شود. اجرای بدون نشست، زمینه را با اجرای بعدی به اشتراک نمی‌گذارد
، بنابراین اجرای بعدی به آن دسترسی ندارد.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

سپس می‌توانید نشست را سریال‌سازی کنید تا برای استفادهٔ بعدی ذخیره شود:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**میان‌افزار عامل**

عامل‌ها برای انجام وظایف کاربران با ابزارها و LLMها تعامل می‌کنند. در برخی موقعیت‌ها، می‌خواهیم در جریان این تعامل‌ها کنشی را اجرا کنیم یا آن‌ها را ردیابی کنیم. میان‌افزار عامل این کار را از راه‌های زیر ممکن می‌سازد:

*میان‌افزار تابع*

این میان‌افزار امکان اجرای کنش را میان عامل و تابعی فراهم می‌کند/که قرار است فراخوانی کند. برای نمونه، زمانی از آن استفاده می‌شود که بخواهید فراخوانی تابع را ثبت کنید.

در کد زیر، `next` مشخص می‌کند که میان‌افزار بعدی فراخوانی شود یا خود تابع.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*میان‌افزار چت*

این میان‌افزار امکان اجرای کنش یا ثبت گزارش را در فاصلهٔ میان عامل و درخواست‌های ارسالی به LLM فراهم می‌کند.

این شامل اطلاعات مهمی مانند `messages` است که به سرویس هوش مصنوعی فرستاده می‌شوند.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**حافظهٔ عامل**

در درس [حافظهٔ عامل](../13-agent-memory/README.md)دیدید که چرا حافظه اهمیت دارد:
حافظه به عامل امکان می‌دهد آنچه را به او گفته‌اید به خاطر بسپارد؛ بنابراین لازم نیست حرفتان را تکرار کنید.
Microsoft Agent Framework سه ابزار اصلی برای حافظه در اختیارتان می‌گذارد و هرکدام
بر پایهٔ مورد قبلی ساخته می‌شود. لازم نیست هر سه را هم‌زمان به‌کار بگیرید. با نشست‌ها شروع کنید و
وقتی عاملتان به قابلیت‌های دیگر نیاز پیدا کرد، آن‌ها را اضافه کنید.

*حافظهٔ کوتاه‌مدت با نشست‌ها*

یک **نشست** تاریخچهٔ یک گفت‌وگو را نگه می‌دارد. می‌توانید آن را مانند دفترچه‌ای تصور کنید که عامل
هنگام گفت‌وگو با شما نگه می‌دارد. در بخش نشست‌های عامل در بالا با نشست‌ها آشنا شدید:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

نیازی به تنظیمات اضافی نیست. Agent Framework پیام‌ها را در نشست برای
شما نگه می‌دارد و از یک **ارائه‌دهندهٔ تاریخچهٔ داخلی** (استفاده می‌کند؛ مؤلفه‌ای که پیام‌ها را بارگذاری و ذخیره می‌کند)
به نام `InMemoryHistoryProvider`. این دفترچه فقط تا زمانی باقی می‌ماند که برنامه‌تان در حال اجرا باشد.

*ذخیرهٔ گفت‌وگو برای استفادهٔ بعدی*

برای ادامهٔ گفت‌وگو پس از راه‌اندازی دوبارهٔ برنامه، نشست را ذخیره و دوباره بارگذاری کنید.
`to_dict()` نشست، از جمله تاریخچهٔ آن، را به دادهٔ ساده‌ای تبدیل می‌کند که می‌توانید به‌صورت JSON ذخیره کنید:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

عامل می‌تواند پاسخ بدهد: لیسبون، چون نشست بازیابی‌شده همچنان پیام‌های قبلی را در خود دارد.
در یک برنامهٔ واقعی، معمولاً برای هر کاربر یک نشست ذخیره‌شده را در پایگاه داده نگه می‌دارند،
نه در یک فایل محلی.

*حافظهٔ بلندمدت با ارائه‌دهنده‌های زمینه*

گاهی عامل باید واقعیتی را در *گفت‌وگوهای* مختلف به خاطر بسپارد، مثلاً
صندلی دلخواه یک مسافر. این کار را یک **ارائه‌دهندهٔ زمینه** انجام می‌دهد. این یک کلاس کوچک با
دو نقطهٔ اتصال است که Agent Framework در هر اجرا فراخوانی می‌کند:

• **`before_run`**: پیش از فراخوانی مدل اجرا می‌شود. از آن برای افزودن چیزهایی استفاده کنید که عامل باید به خاطر بسپارد، مانند اینکه این مسافر صندلی کنار پنجره را ترجیح می‌دهد.

• **`after_run`**: پس از پاسخ مدل اجرا می‌شود. از آن برای یافتن واقعیت‌های تازه‌ای استفاده کنید که ارزش نگه‌داشتن دارند.

در اینجا یک ارائه‌دهندهٔ کوچک داریم که یک نوع ترجیح را به خاطر می‌سپارد:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

برای استفاده از آن، ارائه‌دهنده را به `as_agent()` همراه با همان `client` که در
ابتدای این درس ایجاد کردید، ارسال کنید:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

اجرای دوم با یک نشست تازه شروع می‌شود، بنابراین به گفت‌وگوی اول دسترسی ندارد. بااین‌حال،
عامل همچنان صندلی کنار پنجره را پیشنهاد می‌کند، زیرا `before_run` ترجیح ذخیره‌شده را به دستورالعمل‌هایش اضافه کرده است
. نشست‌ها نیز مانند گذشته کار می‌کنند: Agent Framework ارائه‌دهندهٔ تاریخچهٔ داخلی خود را
به‌طور خودکار اضافه می‌کند، مگر اینکه ارائه‌دهندهٔ خودتان را مشخص کنید.

این نمونه ترجیحات همهٔ کاربران را در حافظه نگه می‌دارد که برای یادگیری مناسب است.
در یک برنامهٔ واقعی، آن‌ها را برای هر کاربر در پایگاه داده ذخیره می‌کنید. سرویس‌های آمادهٔ حافظه نیز
به همین شیوه به برنامه افزوده می‌شوند. برای نمونه، بستهٔ اختیاری `agent-framework-mem0` بسته (که در زمان نگارش، نسخهٔ پیش‌انتشار
بود،) قابلیت `Mem0ContextProvider`را فراهم می‌کند که حافظه‌ها را در
[Mem0](../13-agent-memory/README.md#mem0).

**مشاهده‌پذیری عامل**

مشاهده‌پذیری برای ساخت سامانه‌های عامل‌محورِ قابل‌اعتماد و نگهداشت‌پذیر اهمیت دارد. MAF با OpenTelemetry یکپارچه می‌شود تا ردگیری‌ها و سنجه‌هایی برای مشاهده‌پذیری بهتر فراهم کند.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### گردش‌کارها

MAF گردش‌کارهایی با گام‌های ازپیش‌تعریف‌شده برای تکمیل یک کار ارائه می‌دهد که عامل‌های هوش مصنوعی را نیز به‌عنوان مؤلفه‌هایی در این گام‌ها در بر می‌گیرند.

گردش‌کارها از مؤلفه‌های گوناگونی ساخته می‌شوند که امکان کنترل بهتر جریان را فراهم می‌کنند. گردش‌کارها همچنین از **هماهنگ‌سازی چندعاملی** و **نقطهٔ بازرسی** برای ذخیرهٔ وضعیت گردش‌کار پشتیبانی می‌کنند.

مؤلفه‌های اصلی یک گردش‌کار عبارت‌اند از:

**اجراکننده‌ها**

اجراکننده‌ها پیام‌های ورودی را دریافت می‌کنند، وظایف محول‌شده را انجام می‌دهند و سپس پیام خروجی تولید می‌کنند. به این ترتیب، گردش‌کار برای تکمیل وظیفهٔ بزرگ‌تر پیش می‌رود. اجراکننده می‌تواند عامل هوش مصنوعی یا منطق سفارشی باشد.

**یال‌ها**

یال‌ها برای تعریف جریان پیام‌ها در گردش‌کار به‌کار می‌روند. انواع آن‌ها عبارت‌اند از:

*یال‌های مستقیم* - اتصال‌های سادهٔ یک‌به‌یک میان اجراکننده‌ها:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*یال‌های شرطی* - پس از برآورده‌شدن شرطی مشخص فعال می‌شوند. برای مثال، اگر اتاق‌های هتل موجود نباشند، یک اجراکننده می‌تواند گزینه‌های دیگری پیشنهاد کند.

*یال‌های چندشاخه‌ای* - پیام‌ها را بر اساس شرایط تعریف‌شده به اجراکننده‌های مختلف هدایت می‌کنند. برای مثال، اگر مشتریِ مسافر دسترسی ویژه داشته باشد، وظایف او از طریق گردش‌کار دیگری انجام می‌شوند.

*یال‌های پخش* - یک پیام را به چند مقصد می‌فرستند.

*یال‌های تجمیع* - چند پیام را از اجراکننده‌های مختلف گردآوری می‌کنند و به یک مقصد می‌فرستند.

**رویدادها**

برای بهبود مشاهده‌پذیری گردش‌کارها، MAF رویدادهای داخلی اجرای گردش‌کار را ارائه می‌دهد، از جمله:

- `WorkflowStartedEvent`  - اجرای گردش‌کار آغاز می‌شود
- `WorkflowOutputEvent` - گردش‌کار خروجی تولید می‌کند
- `WorkflowErrorEvent` - گردش‌کار با خطا مواجه می‌شود
- `ExecutorInvokeEvent`  - اجراکننده پردازش را آغاز می‌کند
- `ExecutorCompleteEvent`  - اجراکننده پردازش را به پایان می‌رساند
- `RequestInfoEvent` - درخواستی صادر می‌شود

## الگوهای پیشرفتهٔ MAF

بخش‌های بالا مفاهیم کلیدی Microsoft Agent Framework را پوشش می‌دهند. هنگام ساخت عامل‌های پیچیده‌تر، الگوهای پیشرفتهٔ زیر را نیز در نظر بگیرید:

- **ترکیب میان‌افزارها**: چندین مدیریت‌کنندهٔ میان‌افزار را به هم زنجیر کنید (مانند ثبت گزارش، احراز هویت و محدودسازی نرخ) و با استفاده از میان‌افزار تابع و چت، کنترل دقیقی بر رفتار عامل داشته باشید.
- **نقطهٔ بازرسی گردش‌کار**: برای ذخیره و ازسرگیری فرایندهای طولانی‌مدت عامل، از رویدادهای گردش‌کار و سریال‌سازی استفاده کنید.
- **انتخاب پویای ابزار**: بازیابی تقویت‌شده با تولید (RAG) را بر اساس توصیف ابزارها با ثبت ابزارهای MAF ترکیب کنید تا برای هر پرس‌وجو فقط ابزارهای مرتبط ارائه شوند.
- **واگذاری کار میان چند عامل**: برای هماهنگ‌سازی واگذاری کار میان عامل‌های تخصصی، از یال‌های گردش‌کار و مسیریابی شرطی استفاده کنید.

## میزبانی عامل‌های LangChain / و LangGraph در Microsoft Foundry

Microsoft Agent Framework **قابل‌هم‌کنش با چارچوب‌های دیگر است** — محدود به عامل‌هایی نیستید که با MAF نوشته شده‌اند. اگر از قبل عاملی ساخته‌اید که با **LangChain** یا **LangGraph**, می‌توانید آن را به‌عنوان یک **عامل میزبانی‌شده در Microsoft Foundry** اجرا کنید تا Foundry زمان اجرا، نشست‌ها، مقیاس‌پذیری، هویت و نقاط پایانی پروتکل را مدیریت کند و منطق عامل شما در LangGraph باقی بماند.

این کار با استفاده از `langchain_azure_ai.agents.hosting` انجام می‌شود؛ این بسته یک گراف کامپایل‌شده LangGraph را از طریق همان پروتکل‌هایی ارائه می‌کند که عامل‌های میزبانی‌شده در Foundry استفاده می‌کنند.

**۱. افزونه میزبانی را نصب کنید:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

افزونه `hosting` کتابخانه‌های پروتکل Foundry را نصب می‌کند: `azure-ai-agentserver-responses` (نقطه پایانی سازگار با OpenAI `/responses` و) نقطه پایانی عمومی `azure-ai-agentserver-invocations` (و `/invocations` نقطه پایانی).

**۲. پروتکل میزبانی را انتخاب کنید:**

| پروتکل | کلاس میزبان | نقطه پایانی | زمان استفاده |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | وقتی به گفت‌وگوی سازگار با OpenAI، جریان‌سازی، تاریخچه پاسخ‌ها و رشته‌بندی مکالمه نیاز دارید — گزینه پیش‌فرض پیشنهادی برای عامل‌های مکالمه‌ای. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | وقتی به قالب JSON سفارشی، نقطه پایانی به سبک webhook یا پردازش غیرمکالمه‌ای نیاز دارید. |

از آنجا که **Responses API، رابط برنامه‌نویسی اصلی برای توسعه عامل‌محور در Foundry است،**, برای `ResponsesHostServer` بیشتر عامل‌ها از آن شروع کنید.

**۳. متغیرهای محیطی را پیکربندی کنید** (`az login` ابتدا تا `DefaultAzureCredential` بتواند احراز هویت کند):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

وقتی عامل بعداً به‌عنوان عامل میزبانی‌شده در Foundry اجرا شود، پلتفرم آن را به‌طور خودکار تزریق می‌کند `FOUNDRY_PROJECT_ENDPOINT` .

**۴. عامل LangGraph را از طریق پروتکل Responses ارائه کنید:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

آن را به‌صورت محلی با `python main.py`اجرا کنید، سپس یک درخواست Responses به `http://localhost:8088/responses`.

**رفتارهای کلیدی:**

- **مکالمات**: کلاینت‌ها با ارسال `previous_response_id` یا یک `conversation` شناسه، مکالمه را ادامه می‌دهند. اگر گراف شما با یک بررسی‌گر نقطه‌ای LangGraph کامپایل شده باشد، Foundry وضعیت مکالمه را به نقطه بررسی پیوند می‌دهد (در محیط عملیاتی از یک بررسی‌گر نقطه‌ای پایدار استفاده کنید؛ `MemorySaver` برای آزمایش محلی مناسب است).
- **حضور انسان در حلقه**: اگر گراف شما از LangGraph استفاده کند، `interrupt()`, `ResponsesHostServer` وقفه معلق را به‌صورت یک مورد Responses نمایش می‌دهد، و کلاینت‌ها با یک مورد منطبق از سر می‌گیرند `function_call` / `mcp_approval_request` . `function_call_output` / `mcp_approval_response`.
- **استقرار در Foundry**: این `ResponsesHostServer` نمونه به‌تنهایی الگوی استقرار در Foundry نیست. برای استقرار واقعی، راهنمای شروع سریع عامل میزبانی‌شده فعلی را دنبال کنید، [راهنمای شروع سریع عامل میزبانی‌شده](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)مسیر LangChain آن را انتخاب کنید و از نمونه نگه‌داری‌شده/مسیر LangGraph [عامل میزبانی‌شده در Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)استفاده کنید. استقرار به نقش **مدیر پروژه Foundry** و پیش‌نیازهای دیگری برای پروژه نیاز دارد؛ پیش از فراهم‌سازی منابع، الگو را بررسی کنید.

نسخه‌ای قابل اجرا به‌صورت محلی از این نمونه در [نمونه‌های کد/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)قرار دارد. برای راهنمای کامل میزبانی LangGraph، از جمله پروتکل Invocations، طرح‌واره‌های درخواست سفارشی و عیب‌یابی، به این مطلب مراجعه کنید: [میزبانی عامل‌های LangGraph به‌عنوان عامل‌های میزبانی‌شده در Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## نمونه‌های کد 

نمونه‌های کد Microsoft Agent Framework را می‌توانید در این مخزن، در پوشه `xx-python-agent-framework` و فایل‌های `xx-dotnet-agent-framework` پیدا کنید.

## درباره Microsoft Agent Framework پرسش‌های بیشتری دارید؟

به [Discord مربوط به Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) بپیوندید تا با دیگران آشنا شوید، در ساعات پرسش‌وپاسخ شرکت کنید و پاسخ پرسش‌هایتان درباره عامل‌های هوش مصنوعی را بگیرید.
## درس قبلی

[حافظه برای عامل‌های هوش مصنوعی](../13-agent-memory/README.md)

## درس بعدی

[ساخت عامل‌های استفاده از رایانه (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->