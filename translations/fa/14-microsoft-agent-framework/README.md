# بررسی چارچوب Microsoft Agent

![Agent Framework](../../../translated_images/fa/lesson-14-thumbnail.90df0065b9d234ee.webp)

### مقدمه

این درس پوشش خواهد داد:

- درک چارچوب Microsoft Agent: ویژگی‌های کلیدی و ارزش  
- بررسی مفاهیم کلیدی چارچوب Microsoft Agent
- الگوهای پیشرفته MAF: جریان‌های کاری، میان‌افزار و حافظه

## اهداف یادگیری

پس از اتمام این درس، شما خواهید دانست چگونه:

- ساخت عوامل هوش مصنوعی آماده تولید با استفاده از چارچوب Microsoft Agent
- اعمال ویژگی‌های اصلی چارچوب Microsoft Agent به موارد استفاده عامل‌محور خود
- استفاده از الگوهای پیشرفته شامل جریان‌های کاری، میان‌افزار و قابلیت مشاهده

## نمونه‌های کد 

نمونه‌های کد برای [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) را می‌توان در این مخزن در فایل‌های `xx-python-agent-framework` و `xx-dotnet-agent-framework` یافت.

## درک چارچوب Microsoft Agent

![Framework Intro](../../../translated_images/fa/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) چارچوب یکپارچه مایکروسافت برای ساخت عوامل هوش مصنوعی است. این چارچوب انعطاف‌پذیری برای رسیدگی به طیف وسیعی از موارد استفاده عامل‌محور را که در محیط‌های تولید و تحقیق دیده می‌شود، ارائه می‌دهد از جمله:

- **هماهنگی عامل‌های ترتیبی** در موقعیت‌هایی که جریان‌های کاری گام‌به‌گام لازم است.
- **هماهنگی همزمان** در موقعیت‌هایی که عوامل باید وظایف را به صورت هم‌زمان انجام دهند.
- **هماهنگی گروه چت** در موقعیت‌هایی که عوامل می‌توانند با هم روی یک وظیفه همکاری کنند.
- **هماهنگی تحویل وظایف** در موقعیت‌هایی که عوامل وظایف را به یکدیگر پس از تکمیل زیروظایف منتقل می‌کنند.
- **هماهنگی مغناطیسی** در موقعیت‌هایی که یک عامل مدیر فهرست وظایف را ایجاد و اصلاح می‌کند و هماهنگی زیراعمال برای تکمیل وظیفه را بر عهده دارد.

برای ارائه عوامل هوش مصنوعی در تولید، MAF همچنین ویژگی‌هایی برای:

- **قابلیت مشاهده** از طریق استفاده از OpenTelemetry که هر عمل عامل هوش مصنوعی از جمله فراخوانی ابزار، مراحل هماهنگی، جریان‌های استدلال و نظارت بر عملکرد از طریق داشبوردهای Microsoft Foundry را شامل می‌شود.
- **امنیت** با میزبانی بومی عوامل روی Microsoft Foundry که شامل کنترل‌های امنیتی مانند دسترسی مبتنی بر نقش، مدیریت داده‌های خصوصی و ایمنی محتوای داخلی است.
- **دوام** زیرا رشته‌ها و جریان‌های کاری عامل می‌توانند متوقف، ادامه و از خطاها بازیابی شوند که امکان پردازش‌های طولانی‌تر را فراهم می‌کند.
- **کنترل** زیرا جریان‌های کاری با حضور انسان در حلقه پشتیبانی می‌شوند که وظایف به عنوان نیازمند تأیید انسان علامت‌گذاری می‌شوند.

چارچوب Microsoft Agent همچنین بر قابلیت همکاری تمرکز دارد با:

- **بی‌وابستگی به ابر** - عوامل می‌توانند در کانتینرها، در محل و در چندین ابر مختلف اجرا شوند.
- **بی‌وابستگی به ارائه‌دهنده** - عوامل می‌توانند از طریق SDK دلخواه شما شامل Azure OpenAI و OpenAI ساخته شوند.
- **ادغام استانداردهای باز** - عوامل می‌توانند از پروتکل‌هایی مانند Agent-to-Agent (A2A) و پروتکل مدل زمینه (MCP) برای کشف و استفاده از سایر عوامل و ابزارها استفاده کنند.
- **افزونه‌ها و کانکتورها** - اتصال به خدمات داده و حافظه مانند Microsoft Fabric، SharePoint، Pinecone و Qdrant امکان‌پذیر است.

بیایید ببینیم این ویژگی‌ها چگونه به برخی از مفاهیم اصلی چارچوب Microsoft Agent اعمال می‌شوند.

کد چارچوب Microsoft Agent خود را به صورت محلی اجرا کنید، آن را به Microsoft Foundry به عنوان یک عامل میزبان مستقر کنید، یا آن را به یک عامل prompt در Foundry متصل کنید. استفاده از یک عامل prompt به این معناست که اورکستراسیون آن عامل توسط Foundry اجرا می‌شود؛ استقرار یک عامل میزبان به این معنی است که کد شما اورکستراسیون را کنترل می‌کند در حالی که Foundry میزبانی را مدیریت می‌کند. مرور کنید [انواع عوامل مایکروسافت در یک نگاه در درس ۰۲](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) تا انتخاب چارچوب خود را از گزینه‌های زمان اجرا و میزبانی جدا کنید.

## مفاهیم کلیدی چارچوب Microsoft Agent

### عوامل

![Agent Framework](../../../translated_images/fa/agent-components.410a06daf87b4fef.webp)

**ساخت عوامل**

ساخت عامل با تعریف سرویس استنتاج (ارائه‌دهنده LLM)،
مجموعه‌ای از دستورالعمل‌ها برای پیروی عامل هوش مصنوعی، و یک `name` اختصاص یافته انجام می‌شود.
وابستگی‌های دوره را نصب کرده و پروژه Microsoft Foundry خود را پیکربندی کنید
با استفاده از [راهنمای راه‌اندازی دوره](../00-course-setup/README.md) قبل از اجرای
این مثال‌ها.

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

برای یک نقطه پایانی Azure OpenAI مستقل، نمونه [درس ۲ Azure OpenAI](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) را ببینید.
اگر همچنین از OpenAI استفاده می‌کنید، `OPENAI_API_KEY` را در محیط خود تنظیم کنید. `OpenAIChatClient`
از API پاسخ‌ها استفاده می‌کند و `OpenAIChatCompletionClient` از API کامل‌سازی‌های چت استفاده می‌کند.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

برای یک نقطه پایانی چت سازگار با OpenAI، آدرس پایه و مدل آن را مشخص کنید.
این مثال [MiniMax](https://platform.minimaxi.com/) همچنین نیاز به `MINIMAX_API_KEY` دارد.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

برای عوامل از راه دور با استفاده از پروتکل A2A، نمونه [درس ۱۱ A2A](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb) را ببینید.

**اجرای عوامل**

برای دریافت پاسخ کامل از `agent.run()` استفاده کنید. برای دریافت به‌روزرسانی‌ها هنگام رسیدن،
روی `agent.run(..., stream=True)` تکرار کنید.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

هر اجرای عامل همچنین می‌تواند گزینه‌هایی برای سفارشی کردن پارامترهایی مانند `max_tokens` استفاده شده توسط عامل، `tools` که عامل قادر به فراخوانی آن است، و حتی خود `model` مورد استفاده عامل داشته باشد.

این در مواردی که مدل‌ها یا ابزارهای خاص برای تکمیل کار کاربر لازم هستند، مفید است.

**ابزارها**

ابزارها می‌توانند هم هنگام تعریف عامل تعریف شوند:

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

**جلسات عامل**

از `agent.create_session()` استفاده کنید و همان جلسه را به هر اجرا منتقل کنید تا
وضعیت گفتگو را در بین چرخش‌ها حفظ کنید. اجرای بدون جلسه زمینه را
با اجرای بعدی به اشتراک نمی‌گذارد.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

سپس می‌توانید جلسه را سریال‌سازی کنید تا برای استفاده بعدی ذخیره شود:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**میان‌افزار عامل**

عوامل برای تکمیل وظایف کاربر با ابزارها و LLMها تعامل دارند. در برخی موارد، می‌خواهیم بین این تعاملات اجرا یا پیگیری کنیم. میان‌افزار عامل به ما اجازه می‌دهد این کار را با:

*میان‌افزار تابع*

این میان‌افزار به ما اجازه می‌دهد کاری بین عامل و تابع/ابزاری که فراخوانی می‌کند انجام دهیم. مثالی از کاربرد آن وقتی است که بخواهید ثبت لاگ در فراخوانی تابع انجام شود.

در کد زیر `next` تعیین می‌کند که آیا باید میان‌افزار بعدی یا تابع واقعی فراخوانی شود.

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

این میان‌افزار به ما اجازه می‌دهد عملی بین عامل و درخواست‌ها بین LLM اجرا یا ثبت کنیم.

این شامل اطلاعات مهمی مانند `messages` است که به سرویس هوش مصنوعی ارسال می‌شود.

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

**حافظه عامل**

همان‌طور که در درس `Agentic Memory` پوشش داده شده است، حافظه عنصری مهم برای قادر ساختن عامل به کار در زمینه‌های مختلف است. MAF چند نوع حافظه مختلف ارائه می‌دهد:

*ذخیره‌سازی در حافظه*

این حافظه در جلسات در زمان اجرای برنامه ذخیره می‌شود.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*پیام‌های پایدار*

این حافظه برای ذخیره سابقه مکالمه در جلسات مختلف استفاده می‌شود. با استفاده از `chat_message_store_factory` تعریف می‌شود:

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*حافظه پویا*

این حافظه قبل از اجرای عوامل به زمینه اضافه می‌شود. این حافظه‌ها می‌توانند در خدمات خارجی مانند mem0 ذخیره شوند:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**قابلیت مشاهده عامل**

قابلیت مشاهده برای ساخت سیستم‌های عامل قابل اطمینان و قابل نگهداری مهم است. MAF با OpenTelemetry برای ارائه ردیابی و اندازه‌گیری‌های بهتر برای قابلیت مشاهده یکپارچه شده است.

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

### جریان‌های کاری

MAF جریان‌های کاری ارائه می‌دهد که گام‌های از پیش تعریف‌شده برای تکمیل یک وظیفه است و عوامل هوش مصنوعی را به عنوان مؤلفه‌هایی در این گام‌ها شامل می‌شود.

جریان‌های کاری از مؤلفه‌های مختلفی تشکیل شده‌اند که امکان کنترل بهتر جریان را فراهم می‌کنند. جریان‌های کاری همچنین امکان **هماهنگی چندعاملی** و **نقطه‌بازگشت** برای ذخیره حالت‌های جریان کاری را فراهم می‌سازند.

مؤلفه‌های اصلی یک جریان کاری عبارتند از:

**اجراکنندگان**

اجراکنندگان پیام‌های ورودی را دریافت کرده، وظایف اختصاص یافته خود را انجام می‌دهند و سپس پیام خروجی تولید می‌کنند. این باعث پیشرفت جریان کاری به سمت تکمیل وظیفه بزرگتر می‌شود. اجراکنندگان می‌توانند عامل هوش مصنوعی یا منطق سفارشی باشند.

**لبه‌ها**

لبه‌ها برای تعریف جریان پیام‌ها در جریان کاری استفاده می‌شوند. این‌ها می‌توانند باشند:

*لبه‌های مستقیم* - اتصال‌های ساده یک‌به‌یک بین اجراکنندگان:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*لبه‌های شرطی* - پس از برآورده شدن یک شرط فعال می‌شوند. به عنوان مثال، وقتی اتاق‌های هتل در دسترس نیست، اجراکننده می‌تواند گزینه‌های دیگر را پیشنهاد دهد.

*لبه‌های سوئیچ-کیس* - پیام‌ها را بر اساس شرایط تعریف شده به اجراکنندگان مختلف هدایت می‌کنند. به عنوان مثال، اگر مشتری سفر دارای دسترسی اولویت دار باشد و وظایف آنها از طریق جریان کاری دیگری مدیریت شود.

*لبه‌های توزیع* - ارسال یک پیام به چندین مقصد.

*لبه‌های جمع‌آوری* - جمع‌آوری چندین پیام از اجراکنندگان مختلف و ارسال به یک مقصد.

**رویدادها**

برای ارائه قابلیت مشاهده بهتر در جریان‌های کاری، MAF رویدادهای ساخت‌یافته برای اجرای آن ارائه می‌دهد از جمله:

- `WorkflowStartedEvent`  - اجرای جریان کاری آغاز می‌شود
- `WorkflowOutputEvent` - جریان کاری خروجی تولید می‌کند
- `WorkflowErrorEvent` - جریان کاری با خطا مواجه می‌شود
- `ExecutorInvokeEvent`  - اجراکننده شروع به پردازش می‌کند
- `ExecutorCompleteEvent`  - اجراکننده پردازش را تمام می‌کند
- `RequestInfoEvent` - یک درخواست صادر می‌شود

## الگوهای پیشرفته MAF

بخش‌های بالا مفاهیم کلیدی چارچوب Microsoft Agent را پوشش می‌دهند. هنگام ساخت عوامل پیچیده‌تر، این‌ها برخی از الگوهای پیشرفته‌ای هستند که باید در نظر گرفته شوند:

- **ترکیب میان‌افزار**: زنجیره‌ای از چندین میان‌افزار (ثبت رخداد، احراز هویت، محدودیت سرعت) با استفاده از میان‌افزار تابع و چت برای کنترل دقیق رفتار عامل.
- **نقطه‌بازگشت جریان کاری**: استفاده از رویدادهای جریان کاری و سریال‌سازی برای ذخیره و ادامه پردازش‌های طولانی مدت عامل.
- **انتخاب ابزار پویا**: ترکیب RAG روی توصیفات ابزار همراه با ثبت ابزار در MAF برای ارائه تنها ابزارهای مرتبط با هر پرس‌وجو.
- **تحویل چندعاملی**: استفاده از لبه‌های جریان کاری و مسیر دهی شرطی برای هماهنگی تحویل بین عوامل تخصصی.

## میزبانی عوامل LangChain / LangGraph روی Microsoft Foundry

چارچوب Microsoft Agent **قابل همکاری با چارچوب‌های دیگر** است — شما محدود به عوامل نوشته شده با MAF نیستید. اگر قبلاً عاملی با **LangChain** یا **LangGraph** دارید، می‌توانید آن را به عنوان **عامل میزبانی شده در Microsoft Foundry** اجرا کنید تا Foundry زمان اجرا، جلسات، مقیاس‌بندی، هویت و نقاط پایان پروتکل را برای شما مدیریت کند و منطق عامل شما در LangGraph باقی بماند.

این کار با بسته `langchain_azure_ai.agents.hosting` انجام می‌شود که یک گراف کامپایل‌شده LangGraph را روی همان پروتکل‌هایی که عوامل میزبانی شده Foundry استفاده می‌کنند، عرضه می‌کند.

**۱. نصب اکسترا میزبانی:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

اکسترا `hosting` کتابخانه‌های پروتکل Foundry را نصب می‌کند: `azure-ai-agentserver-responses` (نقطه پایانی سازگار با OpenAI `/responses`) و `azure-ai-agentserver-invocations` (نقطه پایانی عمومی `/invocations`).

**۲. انتخاب پروتکل میزبانی:**

| پروتکل | کلاس میزبان | نقطه پایان | زمانی استفاده شود |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | شما به چت سازگار با OpenAI، استریمینگ، تاریخچه پاسخ و رشته‌بندی مکالمه نیاز دارید — گزینه پیش‌فرض پیشنهادی برای عوامل محاوره‌ای. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | شما به شکل JSON سفارشی، نقطه پایان به سبک webhook یا پردازش غیرمحاوره‌ای نیاز دارید. |

چون **API پاسخ‌ها API اصلی برای توسعه سبک عامل در Foundry است**، بیشتر عوامل را با `ResponsesHostServer` شروع کنید.

**۳. پیکربندی متغیرهای محیطی** (`az login` اول تا `DefaultAzureCredential` بتواند احراز هویت کند):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

وقتی عامل بعداً به عنوان عامل میزبانی شده در Foundry اجرا شود، پلتفرم به صورت خودکار `FOUNDRY_PROJECT_ENDPOINT` را تزریق می‌کند.

**۴. ارائه عامل LangGraph روی پروتکل Responses:**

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

آن را به صورت محلی با `python main.py` اجرا کنید، سپس یک درخواست Responses به `http://localhost:8088/responses` ارسال کنید.

**رفتارهای کلیدی:**

- **مکالمات**: کلاینت‌ها یک مکالمه را با ارسال `previous_response_id` یا شناسه `conversation` ادامه می‌دهند. اگر گراف شما با چک‌پوینتر LangGraph کامپایل شده باشد، Foundry حالت مکالمه را به آن نقطه بازگشت کلید می‌کند (برای تولید از چک‌پوینتر پایدار استفاده کنید؛ `MemorySaver` برای تست محلی کافی است).
- **انسان در حلقه**: اگر گراف شما از `interrupt()` LangGraph استفاده کند، `ResponsesHostServer` اخلال در انتظار را به عنوان یک مورد `function_call` / `mcp_approval_request` در Responses نشان می‌دهد و کلاینت‌ها با یک `function_call_output` / `mcp_approval_response` مطابقت یافته ادامه می‌دهند.
- **استقرار در Foundry**: از Azure Developer CLI — `azd ext install azure.ai.agents`، `azd ai agent init -m <manifest>`، `azd ai agent run` (محلی، نیاز به داکر دارد) سپس `azd provision` و `azd deploy` استفاده کنید. استقرار عامل میزبانی شده نیازمند نقش **Foundry Project Manager** است.

نسخه اجرایی این مثال در [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) موجود است. برای آموزش کامل (پروتکل Invocations، طرح های درخواست سفارشی و رفع اشکال) به [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) مراجعه کنید.

## نمونه‌های کد 

نمونه‌های کدی برای Microsoft Agent Framework در این مخزن زیر فایل‌های `xx-python-agent-framework` و `xx-dotnet-agent-framework` یافت می‌شود.

## سوالات بیشتری درباره Microsoft Agent Framework دارید؟

به [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) بپیوندید تا با سایر یادگیرندگان ملاقات کنید، در ساعات اداری شرکت کنید و سوالات خود درباره AI Agents را مطرح کنید.
## درس قبلی

[حافظه برای AI Agents](../13-agent-memory/README.md)

## درس بعدی

[ساخت عوامل استفاده از کامپیوتر (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->