# بررسی Microsoft Agent Framework

![Agent Framework](../../../translated_images/fa/lesson-14-thumbnail.90df0065b9d234ee.webp)

### مقدمه

در این درس با موارد زیر آشنا می‌شوید:

- آشنایی با Microsoft Agent Framework: ویژگی‌های کلیدی و ارزش آن  
- بررسی مفاهیم کلیدی Microsoft Agent Framework
- الگوهای پیشرفته MAF: گردش‌کارها، میان‌افزار و حافظه

## اهداف یادگیری

پس از تکمیل این درس، می‌توانید:

- عامل‌های هوش مصنوعی آمادهٔ تولید را با استفاده از Microsoft Agent Framework بسازید
- ویژگی‌های اصلی Microsoft Agent Framework را در موارد کاربرد عامل‌محور خود به کار بگیرید
- از الگوهای پیشرفته، از جمله گردش‌کارها، میان‌افزار و مشاهده‌پذیری استفاده کنید

## نمونه‌های کد 

نمونه‌های کد مربوط به [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) در این مخزن و در مسیر `xx-python-agent-framework` و `xx-dotnet-agent-framework` فایل‌ها پیدا می‌شوند.

## آشنایی با Microsoft Agent Framework

![معرفی چارچوب](../../../translated_images/fa/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) چارچوب یکپارچهٔ مایکروسافت برای ساخت عامل‌های هوش مصنوعی است. این چارچوب انعطاف‌پذیری لازم برای پاسخ‌گویی به طیف گسترده‌ای از موارد کاربرد عامل‌محور در محیط‌های تولیدی و پژوهشی را فراهم می‌کند، از جمله:

- **هماهنگ‌سازی ترتیبی عامل‌ها** در سناریوهایی که به گردش‌کارهای گام‌به‌گام نیاز است.
- **هماهنگ‌سازی هم‌زمان** در سناریوهایی که عامل‌ها باید هم‌زمان کارها را انجام دهند.
- **هماهنگ‌سازی گفت‌وگوی گروهی** در سناریوهایی که عامل‌ها می‌توانند برای انجام یک کار با هم همکاری کنند.
- **هماهنگ‌سازی واگذاری** در سناریوهایی که عامل‌ها با تکمیل زیروظایف، کار را به یکدیگر واگذار می‌کنند.
- **هماهنگ‌سازی مغناطیسی** در سناریوهایی که یک عامل مدیر، فهرست وظایف را ایجاد و تغییر می‌دهد و هماهنگی عامل‌های فرعی را برای انجام کار بر عهده می‌گیرد.

برای ارائهٔ عامل‌های هوش مصنوعی در محیط تولید، MAF قابلیت‌های زیر را نیز در نظر گرفته است:

- **مشاهده‌پذیری** از طریق OpenTelemetry، که امکان پایش هر کنش عامل هوش مصنوعی، از جمله فراخوانی ابزار، مراحل هماهنگ‌سازی، جریان‌های استدلال و عملکرد را از طریق داشبوردهای Microsoft Foundry فراهم می‌کند.
- **امنیت** با میزبانی بومی عامل‌ها در Microsoft Foundry که شامل کنترل‌های امنیتی مانند دسترسی مبتنی بر نقش، مدیریت داده‌های خصوصی و ایمنی محتوای داخلی است.
- **پایداری** زیرا رشته‌ها و گردش‌کارهای عامل می‌توانند متوقف شوند، از سر گرفته شوند و پس از خطا بازیابی شوند؛ این قابلیت فرایندهای طولانی‌مدت را ممکن می‌سازد.
- **کنترل** زیرا گردش‌کارهای دارای دخالت انسان پشتیبانی می‌شوند و می‌توان وظایف را نیازمند تأیید انسانی علامت‌گذاری کرد.

Microsoft Agent Framework همچنین بر تعامل‌پذیری تمرکز دارد و این کار را از طریق موارد زیر انجام می‌دهد:

- **مستقل بودن از ابر** - عامل‌ها می‌توانند در کانتینرها، به‌صورت محلی و در چندین ابر مختلف اجرا شوند.
- **مستقل بودن از ارائه‌دهنده** - عامل‌ها را می‌توان با SDK دلخواه شما، از جمله Azure OpenAI و OpenAI، ایجاد کرد.
- **یکپارچه‌سازی استانداردهای باز** - عامل‌ها می‌توانند از پروتکل‌هایی مانند Agent-to-Agent(A2A) و Model Context Protocol (MCP) برای یافتن و استفاده از عامل‌ها و ابزارهای دیگر بهره ببرند.
- **افزونه‌ها و اتصال‌دهنده‌ها** - می‌توان به داده‌ها و سرویس‌های حافظه‌ای مانند Microsoft Fabric، SharePoint، Pinecone و Qdrant متصل شد.

بیایید ببینیم این قابلیت‌ها چگونه در برخی از مفاهیم اصلی Microsoft Agent Framework به کار گرفته می‌شوند.

کد Microsoft Agent Framework را به‌صورت محلی اجرا کنید، آن را به‌عنوان یک عامل میزبانی‌شده در Microsoft Foundry مستقر کنید، یا آن را به یک عامل پرامپتی Foundry متصل کنید. استفاده از عامل پرامپتی یعنی Foundry هماهنگ‌سازی آن عامل را اجرا می‌کند؛ استقرار یک عامل میزبانی‌شده یعنی کد شما کنترل هماهنگ‌سازی را در دست دارد و Foundry میزبانی را مدیریت می‌کند. برای تمایز [انواع عامل‌های Microsoft در یک نگاه، در درس ۰۲](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) انتخاب چارچوب از انتخاب محیط اجرا و میزبانی، این مطلب را مرور کنید.

## مفاهیم کلیدی Microsoft Agent Framework

### عامل‌ها

![Agent Framework](../../../translated_images/fa/agent-components.410a06daf87b4fef.webp)

**ایجاد عامل‌ها**

ایجاد عامل با تعریف سرویس استنتاج (ارائه‌دهندهٔ LLM)، مجموعه‌ای از
دستورالعمل‌هایی برای پیروی عامل هوش مصنوعی و یک مورد اختصاص‌یافته `name`.
وابستگی‌های دوره را نصب و پروژهٔ Microsoft Foundry خود را پیکربندی کنید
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

برای یک نقطهٔ پایانی مستقل Azure OpenAI، به [نمونهٔ Azure OpenAI درس ۲](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

مراجعه کنید. Agent Framework همچنین دو کلاینت OpenAI دارد. تفاوت آن‌ها در این است که کدام
API را فراخوانی می‌کنند:

• **`OpenAIChatClient`**: از Responses API استفاده می‌کند؛ API جدیدتری که این دوره برای عامل‌ها و ابزارها به کار می‌برد.

• **`OpenAIChatCompletionClient`**: از Chat Completions API استفاده می‌کند؛ API قدیمی‌ترِ «پیام بفرست، یک پیام دریافت کن» که هنوز در بسیاری از برنامه‌های موجود استفاده می‌شود.

در این دوره، هر دو کلاینت به یک استقرار مدل در Microsoft Foundry متصل می‌شوند. مقادیر
را به آن‌ها `azure_endpoint` و `credential`می‌دهید؛ با استفاده از `AZURE_OPENAI_ENDPOINT` و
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

اگر مطمئن نیستید کدام را انتخاب کنید، `OpenAIChatClient`را انتخاب کنید. مقدار `model` همان
نام استقرار Foundry شماست؛ بنابراین از
[برنامهٔ زمان‌بندی بازنشستگی مدل‌های Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
پیروی می‌کند، نه برنامهٔ OpenAI.

برای یک نقطهٔ پایانی Chat Completions سازگار با OpenAI، نشانی اینترنتی پایه و مدل آن را مشخص کنید.
این نمونهٔ [MiniMax](https://platform.minimaxi.com/) همچنین به `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

نیاز دارد. برای عامل‌های راه دوری که از پروتکل A2A استفاده می‌کنند، به [نمونهٔ A2A درس ۱۱](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**مراجعه کنید.**

اجرای عامل‌ها `agent.run()` را برای دریافت یک پاسخ کامل به کار ببرید. برای دریافت به‌روزرسانی‌ها هنگام رسیدن،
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

هر بار اجرای عامل می‌تواند گزینه‌هایی برای سفارشی‌سازی پارامترها داشته باشد؛ برای نمونه، `max_tokens` مدل مورد استفادهٔ عامل، `tools` ابزارهایی که عامل مجاز به فراخوانی آن‌هاست و حتی `model` خودِ عامل.

این قابلیت در مواردی مفید است که برای انجام کار کاربر، مدل‌ها یا ابزارهای مشخصی لازم باشند.

**ابزارها**

ابزارها را می‌توان هنگام تعریف عامل نیز تعریف کرد:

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

از `agent.create_session()` استفاده کنید و همان نشست را به هر اجرا بدهید تا
وضعیت گفت‌وگو در طول نوبت‌ها حفظ شود. اجرایی که نشست ندارد، زمینه را با اجرای بعدی به اشتراک نمی‌گذارد
با اجرای بعدی.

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

عامل‌ها برای انجام وظایف کاربران با ابزارها و LLMها تعامل می‌کنند. در برخی سناریوها، می‌خواهیم در خلال این تعامل‌ها کاری انجام دهیم یا آن‌ها را ردیابی کنیم. میان‌افزار عامل این امکان را از راه موارد زیر فراهم می‌کند:

*میان‌افزار تابع*

این میان‌افزار امکان می‌دهد میان عامل و یک ابزار تابعی که قرار است فراخوانی کند، کاری انجام دهیم/یا ثبت کنیم. برای نمونه، می‌توانید فراخوانی تابع را ثبت کنید.

در کد زیر، `next` تعیین می‌کند که میان‌افزار بعدی فراخوانی شود یا خود تابع.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*میان‌افزار چت*

این میان‌افزار امکان می‌دهد میان عامل و درخواست‌هایی که به LLM فرستاده می‌شوند، کاری انجام دهیم یا آن را ثبت کنیم.

این مورد اطلاعات مهمی مانند `messages` را در بر دارد که به سرویس هوش مصنوعی فرستاده می‌شوند.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**حافظهٔ عامل**

در درس [حافظهٔ عامل](../13-agent-memory/README.md)دیدید که چرا حافظه اهمیت دارد:
حافظه به عامل امکان می‌دهد چیزهایی را که به آن گفته‌اید به خاطر بسپارد؛ بنابراین لازم نیست گفته‌های خود را تکرار کنید.
Microsoft Agent Framework سه سازهٔ اصلی برای حافظه در اختیارتان می‌گذارد و هرکدام
بر پایهٔ مورد قبلی ساخته شده‌اند. لازم نیست هر سه را هم‌زمان به کار ببرید. با نشست‌ها شروع کنید و
وقتی عاملتان به موارد دیگر نیاز پیدا کرد، آن‌ها را اضافه کنید.

*حافظهٔ کوتاه‌مدت با نشست‌ها*

یک **نشست** تاریخچهٔ یک گفت‌وگو را نگه می‌دارد. آن را مانند یادداشتی در نظر بگیرید که عامل
در حین گفت‌وگو با شما نگه می‌دارد. در بخش نشست‌های عامل در بالا با نشست‌ها آشنا شدید:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

نیازی به تنظیمات اضافی نیست. Agent Framework پیام‌ها را در نشست برایتان نگه می‌دارد،
با استفاده از یک **ارائه‌دهندهٔ تاریخچهٔ داخلی** (که مؤلفه‌ای برای بارگیری و ذخیرهٔ پیام‌هاست)
به نام `InMemoryHistoryProvider`. این یادداشت فقط تا زمانی باقی می‌ماند که برنامه‌تان در حال اجرا باشد.

*ذخیرهٔ گفت‌وگو برای استفادهٔ بعدی*

برای ادامهٔ گفت‌وگو پس از راه‌اندازی دوبارهٔ برنامه، نشست را ذخیره و دوباره بارگیری کنید.
`to_dict()` نشست و تاریخچهٔ آن را به داده‌های ساده‌ای تبدیل می‌کند که می‌توانید به‌صورت JSON ذخیره کنید:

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

عامل می‌تواند «لیسبون» پاسخ دهد، چون نشست بازیابی‌شده هنوز پیام‌های قبلی را در خود دارد.
در یک برنامهٔ واقعی، معمولاً برای هر کاربر یک نشست ذخیره‌شده را در پایگاه داده نگه می‌دارند، نه
در یک فایل محلی.

*حافظهٔ بلندمدت با ارائه‌دهندگان زمینه*

گاهی عامل باید واقعیتی را در میان *چند* گفت‌وگو به خاطر بسپارد؛ برای نمونه،
صندلی دلخواه یک مسافر. یک **ارائه‌دهندهٔ زمینه** این کار را انجام می‌دهد. این کلاسی کوچک با
دو قلاب است که Agent Framework در هر اجرا فراخوانی می‌کند:

• **`before_run`**: پیش از فراخوانی مدل اجرا می‌شود. از آن برای افزودن چیزهایی که عامل باید به خاطر بسپارد استفاده کنید؛ مانند «این مسافر صندلی کنار پنجره را ترجیح می‌دهد».

• **`after_run`**: پس از پاسخ مدل اجرا می‌شود. از آن برای یافتن واقعیت‌های تازه‌ای استفاده کنید که ارزش نگه‌داشتن دارند.

در اینجا یک ارائه‌دهندهٔ ساده آمده که یک نوع ترجیح را به خاطر می‌سپارد:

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

برای استفاده از آن، ارائه‌دهنده را به `as_agent()` بدهید، همراه با همان `client` که در
آغاز این درس ایجاد کردید:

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

اجرای دوم با یک نشست تازه آغاز می‌شود و بنابراین به گفت‌وگوی اول دسترسی ندارد. بااین‌حال،
عامل همچنان صندلی کنار پنجره را پیشنهاد می‌دهد، چون `before_run` ترجیح ذخیره‌شده را به دستورالعمل‌هایش اضافه کرده است
. نشست‌ها نیز مانند قبل کار می‌کنند: Agent Framework به‌طور خودکار ارائه‌دهندهٔ تاریخچهٔ داخلی خود را اضافه می‌کند،
مگر اینکه ارائه‌دهندهٔ خودتان را مشخص کنید.

این مثال ترجیحات همهٔ کاربران را در حافظه نگه می‌دارد که برای یادگیری مناسب است.
در یک برنامهٔ واقعی، آن‌ها را برای هر کاربر در پایگاه داده ذخیره می‌کنید. سرویس‌های آمادهٔ حافظه نیز به همین شکل متصل می‌شوند.
برای نمونه، بستهٔ اختیاری `agent-framework-mem0` بسته (که در زمان نگارش این متن
پیش‌انتشار بود،) قابلیت `Mem0ContextProvider`را فراهم می‌کند؛ این قابلیت خاطرات را در
[Mem0](../13-agent-memory/README.md#mem0).

**ذخیره می‌کند.**

مشاهده‌پذیری برای ساخت سامانه‌های عامل‌محور قابل‌اعتماد و نگهداشت‌پذیر اهمیت دارد. MAF برای بهبود مشاهده‌پذیری، با OpenTelemetry یکپارچه می‌شود و ردیابی و سنجه‌ها را فراهم می‌کند.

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

MAF گردش‌کارهایی با گام‌های ازپیش‌تعریف‌شده برای انجام یک کار ارائه می‌دهد که عامل‌های هوش مصنوعی را نیز به‌عنوان مؤلفه‌هایی در این گام‌ها در بر می‌گیرند.

گردش‌کارها از مؤلفه‌های گوناگونی تشکیل شده‌اند که کنترل بهتر جریان را ممکن می‌کنند. گردش‌کارها همچنین امکان **هماهنگ‌سازی چندعاملی** و **نقطهٔ وارسی** را برای ذخیرهٔ وضعیت گردش‌کار فراهم می‌کنند.

مؤلفه‌های اصلی یک گردش‌کار عبارت‌اند از:

**اجراکننده‌ها**

اجراکننده‌ها پیام‌های ورودی را دریافت می‌کنند، وظایف محول‌شده را انجام می‌دهند و سپس یک پیام خروجی تولید می‌کنند. این کار گردش‌کار را به‌سمت تکمیل وظیفهٔ بزرگ‌تر پیش می‌برد. اجراکننده‌ها می‌توانند عامل هوش مصنوعی یا منطق سفارشی باشند.

**یال‌ها**

یال‌ها برای تعریف جریان پیام‌ها در گردش‌کار به کار می‌روند. انواع آن‌ها عبارت‌اند از:

*یال‌های مستقیم* - اتصال‌های سادهٔ یک‌به‌یک میان اجراکننده‌ها:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*یال‌های شرطی* - پس از برآورده‌شدن شرطی مشخص فعال می‌شوند. برای مثال، اگر اتاق‌های هتل موجود نباشند، یک اجراکننده می‌تواند گزینه‌های دیگری پیشنهاد کند.

*یال‌های چندشاخه‌ای* - پیام‌ها را بر اساس شرایط تعریف‌شده به اجراکننده‌های مختلف هدایت می‌کنند. برای مثال، اگر مشتریِ مسافر دسترسی ویژه داشته باشد، وظایف او از طریق گردش‌کار دیگری انجام می‌شوند.

*یال‌های انشعابی* - یک پیام را به چند مقصد می‌فرستند.

*یال‌های ادغامی* - چند پیام را از اجراکننده‌های مختلف جمع‌آوری و به یک مقصد می‌فرستند.

**رویدادها**

هر `event.type` را بررسی کنید `WorkflowEvent` تا ببینید چه اتفاقی افتاده است:

- `started` - اجرای گردش‌کار آغاز می‌شود
- `output` - گردش‌کار در `event.data`
- `failed` خروجی تولید می‌کند
- `executor_invoked` - گردش‌کار با خطا پایان می‌یابد
- `executor_completed` - یک اجراکننده پردازش را آغاز می‌کند
- `request_info` - یک اجراکننده پردازش را تمام می‌کند `event.request_id` - یک اجراکننده ورودی درخواست می‌کند. برای فرستادن پاسخ از

## استفاده کنید.

الگوهای پیشرفتهٔ MAF

- **بخش‌های بالا مفاهیم کلیدی Microsoft Agent Framework را پوشش می‌دهند. هنگام ساخت عامل‌های پیچیده‌تر، الگوهای پیشرفتهٔ زیر را در نظر بگیرید:**: ترکیب میان‌افزار (چند میان‌افزار را زنجیره کنید) مانند ثبت گزارش، احراز هویت و محدودسازی نرخ
- **و با استفاده از میان‌افزار تابع و چت، کنترل دقیق‌تری بر رفتار عامل داشته باشید.**: نقطهٔ وارسی گردش‌کار
- **برای ذخیره و ازسرگیری فرایندهای عاملِ طولانی‌مدت، از رویدادهای گردش‌کار و سریال‌سازی استفاده کنید.**: انتخاب پویای ابزار
- **بازیابی تقویت‌شده با تولید (RAG) را روی توضیحات ابزارها با ثبت ابزار MAF ترکیب کنید تا در هر پرس‌وجو فقط ابزارهای مرتبط ارائه شوند.**: واگذاری میان چند عامل

## برای هماهنگ‌سازی واگذاری کار میان عامل‌های تخصصی، از یال‌های گردش‌کار و مسیریابی شرطی استفاده کنید. / میزبانی عامل‌های LangChain / LangGraph در Microsoft Foundry

Microsoft Agent Framework **با فریم‌ورک‌های دیگر سازگار است** — شما به عامل‌هایی که با MAF نوشته شده‌اند محدود نیستید. اگر از قبل عاملی ساخته‌شده با **LangChain** یا **LangGraph** دارید، می‌توانید آن را به‌عنوان یک **عامل میزبانی‌شده در Microsoft Foundry** اجرا کنید تا Foundry زمان اجرا، نشست‌ها، مقیاس‌پذیری، هویت و نقاط پایانی پروتکل را برایتان مدیریت کند، درحالی‌که منطق عامل شما در LangGraph باقی می‌ماند.

این کار با بسته `langchain_azure_ai.agents.hosting` انجام می‌شود که یک گراف کامپایل‌شده LangGraph را از طریق همان پروتکل‌هایی ارائه می‌کند که عامل‌های میزبانی‌شده Foundry استفاده می‌کنند.

**۱. نصب افزونه میزبانی:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

افزونه `hosting` کتابخانه‌های پروتکل Foundry را نصب می‌کند: `azure-ai-agentserver-responses` (نقطه پایانی سازگار با OpenAI یعنی `/responses`) و `azure-ai-agentserver-invocations` (نقطه پایانی عمومی `/invocations`).

**۲. انتخاب پروتکل میزبانی:**

| پروتکل | کلاس میزبان | نقطه پایانی | زمان استفاده |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | وقتی به گفت‌وگوی سازگار با OpenAI، پخش جریانی، تاریخچه پاسخ‌ها و رشته‌بندی مکالمه نیاز دارید — گزینه پیش‌فرض پیشنهادی برای عامل‌های مکالمه‌ای. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | وقتی به قالب JSON سفارشی، نقطه پایانی به سبک وب‌هوک یا پردازش غیرمکالمه‌ای نیاز دارید. |

ازآنجاکه **Responses API، API اصلی برای توسعه عامل‌محور در Foundry است**، برای بیشتر عامل‌ها با `ResponsesHostServer` شروع کنید.

**۳. پیکربندی متغیرهای محیطی** (ابتدا `az login` تا `DefaultAzureCredential` بتواند احراز هویت کند):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

وقتی عامل بعداً به‌عنوان عامل میزبانی‌شده در Foundry اجرا شود، پلتفرم `FOUNDRY_PROJECT_ENDPOINT` را به‌طور خودکار تزریق می‌کند.

**۴. ارائه یک عامل LangGraph از طریق پروتکل Responses:**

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

آن را به‌صورت محلی با `python main.py` اجرا کنید، سپس یک درخواست Responses به `http://localhost:8088/responses` ارسال کنید.

**رفتارهای کلیدی:**

- **مکالمه‌ها**: کلاینت‌ها با ارسال `previous_response_id` یا شناسه `conversation`، مکالمه را ادامه می‌دهند. اگر گراف شما با یک نقطه‌بررسی LangGraph کامپایل شده باشد، Foundry وضعیت مکالمه را به نقطه‌بررسی پیوند می‌دهد (در محیط عملیاتی از یک نقطه‌بررسی پایدار استفاده کنید؛ `MemorySaver` برای آزمایش محلی مناسب است).
- **انسان در چرخه**: اگر گراف شما از LangGraph `interrupt()` استفاده کند، `ResponsesHostServer` وقفه معلق را به‌شکل یک مورد Responses `function_call` / `mcp_approval_request` نمایش می‌دهد و کلاینت‌ها با یک `function_call_output` / `mcp_approval_response` متناظر از سر می‌گیرند.
- **استقرار در Foundry**: این نمونه محلی `ResponsesHostServer` به‌تنهایی قالبی برای استقرار در Foundry نیست. برای استقرار واقعی، از [راهنمای شروع سریع عامل‌های میزبانی‌شده](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) فعلی پیروی کنید، مسیر LangChain/LangGraph آن را انتخاب کنید و از [نمونه نگهداری‌شده عامل میزبانی‌شده Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) استفاده کنید. استقرار به نقش **مدیر پروژه Foundry** و پیش‌نیازهای اضافی پروژه نیاز دارد؛ پیش از فراهم‌سازی منابع، قالب را بررسی کنید.

نسخه‌ای از این نمونه که به‌صورت محلی قابل اجراست، در [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) قرار دارد. برای راهنمای کامل میزبانی LangGraph، ازجمله پروتکل Invocations، طرح‌واره‌های درخواست سفارشی و عیب‌یابی، به [میزبانی عامل‌های LangGraph به‌عنوان عامل‌های میزبانی‌شده Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) مراجعه کنید.

## نمونه‌های کد 

نمونه‌های کد Microsoft Agent Framework را می‌توانید در این مخزن و در فایل‌های `xx-python-agent-framework` و `xx-dotnet-agent-framework` پیدا کنید.

## پرسش‌های بیشتری درباره Microsoft Agent Framework دارید؟

به [Discord مربوط به Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) بپیوندید تا با دیگر یادگیرندگان آشنا شوید، در ساعات مشاوره شرکت کنید و پاسخ پرسش‌هایتان درباره عامل‌های هوش مصنوعی را دریافت کنید.
## درس قبلی

[حافظه برای عامل‌های هوش مصنوعی](../13-agent-memory/README.md)

## درس بعدی

[ساخت عامل‌های استفاده از رایانه (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->