# کاوش در Microsoft Agent Framework

![Agent Framework](../../../translated_images/fa/lesson-14-thumbnail.90df0065b9d234ee.webp)

### مقدمه

در این درس با موارد زیر آشنا می‌شوید:

- آشنایی با Microsoft Agent Framework: ویژگی‌های کلیدی و ارزش آن  
- کاوش در مفاهیم کلیدی Microsoft Agent Framework
- الگوهای پیشرفته MAF: گردش‌کارها، میان‌افزار و حافظه

## اهداف یادگیری

پس از پایان این درس، می‌دانید چگونه:

- عامل‌های هوش مصنوعی آمادهٔ تولید را با Microsoft Agent Framework بسازید
- ویژگی‌های اصلی Microsoft Agent Framework را در موارد کاربرد عامل‌محور خود به‌کار بگیرید
- از الگوهای پیشرفته، ازجمله گردش‌کارها، میان‌افزار و مشاهده‌پذیری استفاده کنید

## نمونه‌های کد 

نمونه‌های کد مربوط به [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) در این مخزن و در مسیر `xx-python-agent-framework` و `xx-dotnet-agent-framework` می‌توانید پیدا کنید.

## آشنایی با Microsoft Agent Framework

![معرفی چارچوب](../../../translated_images/fa/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) چارچوب یکپارچهٔ مایکروسافت برای ساخت عامل‌های هوش مصنوعی است. این چارچوب انعطاف‌پذیری لازم را برای پرداختن به طیف گستردهٔ موارد کاربرد عامل‌محور در محیط‌های تولیدی و پژوهشی فراهم می‌کند، ازجمله:

- **هماهنگ‌سازی ترتیبی عامل‌ها** در سناریوهایی که به گردش‌کارهای گام‌به‌گام نیاز است.
- **هماهنگ‌سازی هم‌زمان** در سناریوهایی که عامل‌ها باید هم‌زمان کارها را انجام دهند.
- **هماهنگ‌سازی گفت‌وگوی گروهی** در سناریوهایی که عامل‌ها می‌توانند برای انجام یک کار با هم همکاری کنند.
- **هماهنگ‌سازی واگذاری** در سناریوهایی که عامل‌ها با تکمیل زیروظایف، کار را به یکدیگر واگذار می‌کنند.
- **هماهنگ‌سازی مغناطیسی** در سناریوهایی که یک عاملِ مدیر فهرست کارها را ایجاد و اصلاح می‌کند و هماهنگی عامل‌های فرعی را برای تکمیل کار بر عهده دارد.

برای ارائهٔ عامل‌های هوش مصنوعی در محیط تولید، MAF همچنین این قابلیت‌ها را دربر دارد:

- **مشاهده‌پذیری** ازطریق OpenTelemetry؛ به‌طوری‌که هر اقدام عامل هوش مصنوعی، ازجمله فراخوانی ابزار، مراحل هماهنگ‌سازی، جریان‌های استدلال و پایش عملکرد، ازطریق داشبوردهای Microsoft Foundry قابل ردیابی است.
- **امنیت** با میزبانی بومی عامل‌ها در Microsoft Foundry که کنترل‌های امنیتی‌ای مانند دسترسی مبتنی بر نقش، رسیدگی خصوصی به داده‌ها و ایمنی محتوای تعبیه‌شده را دربر دارد.
- **پایداری** زیرا رشته‌های عامل و گردش‌کارها می‌توانند متوقف شوند، از سر گرفته شوند و از خطاها بازیابی شوند؛ این قابلیت اجرای فرایندهای طولانی‌تر را ممکن می‌کند.
- **کنترل** زیرا از گردش‌کارهای دارای حضور انسان در حلقه پشتیبانی می‌شود و می‌توان کارها را نیازمند تأیید انسانی علامت‌گذاری کرد.

تمرکز دیگر Microsoft Agent Framework بر تعامل‌پذیری است که از راه‌های زیر فراهم می‌شود:

- **استقلال از ابر** - عامل‌ها می‌توانند در کانتینرها، در محل و در چندین ابر مختلف اجرا شوند.
- **استقلال از ارائه‌دهنده** - عامل‌ها را می‌توان با SDK دلخواهتان، ازجمله Azure OpenAI و OpenAI، ساخت
- **یکپارچه‌سازی استانداردهای باز** - عامل‌ها می‌توانند از پروتکل‌هایی مانند Agent-to-Agent(A2A) و Model Context Protocol (MCP) برای کشف و استفاده از عامل‌ها و ابزارهای دیگر بهره ببرند.
- **افزونه‌ها و اتصال‌دهنده‌ها** - می‌توان به داده‌ها و سرویس‌های حافظه‌ای مانند Microsoft Fabric، SharePoint، Pinecone و Qdrant متصل شد.

بیایید ببینیم این قابلیت‌ها چگونه در برخی از مفاهیم اصلی Microsoft Agent Framework به‌کار می‌روند.

کد Microsoft Agent Framework خود را به‌صورت محلی اجرا کنید، آن را به‌عنوان عامل میزبانی‌شده در Microsoft Foundry مستقر کنید یا آن را به یک عاملِ اعلانِ Foundry متصل کنید. استفاده از عاملِ اعلان یعنی Foundry هماهنگ‌سازی آن عامل را اجرا می‌کند؛ استقرار عامل میزبانی‌شده یعنی کد شما مالک هماهنگ‌سازی است و Foundry میزبانی را مدیریت می‌کند. برای تمایز میان انتخاب چارچوب و انتخاب محیط اجرا و میزبانی، به [نمای کلی انواع عامل‌های Microsoft در درس ۰۲](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) مراجعه کنید.

## مفاهیم کلیدی Microsoft Agent Framework

### عامل‌ها

![Agent Framework](../../../translated_images/fa/agent-components.410a06daf87b4fef.webp)

**ساخت عامل‌ها**

ساخت عامل با تعریف سرویس استنتاج (ارائه‌دهندهٔ LLM)، یک
مجموعه دستورالعمل برای پیروی عامل هوش مصنوعی و یک `name`.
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

برای یک نقطهٔ پایانی مستقل Azure OpenAI، به نمونهٔ [Azure OpenAI درس ۲](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
مراجعه کنید. اگر از OpenAI هم استفاده می‌کنید، در محیط خود `OPENAI_API_KEY` را تنظیم کنید. `OpenAIChatClient`
از Responses API استفاده می‌کند و `OpenAIChatCompletionClient` از Chat Completions API استفاده می‌کند.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

برای یک نقطهٔ پایانی Chat Completions سازگار با OpenAI، نشانی پایه و مدل آن را مشخص کنید.
این [MiniMax](https://platform.minimaxi.com/) نمونه همچنین به `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

برای عامل‌های راه دوری که از پروتکل A2A استفاده می‌کنند، به نمونهٔ [A2A درس ۱۱](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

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

هر بار اجرای عامل می‌تواند گزینه‌هایی برای سفارشی‌سازی پارامترهایی مانند `max_tokens` مورد استفادهٔ عامل، `tools` ابزارهایی که آن عامل می‌تواند فراخوانی کند و حتی `model` خودِ مورد استفاده برای عامل داشته باشد.

این قابلیت در مواردی مفید است که برای انجام کار کاربر به مدل‌ها یا ابزارهای مشخصی نیاز باشد.

**ابزارها**

ابزارها را می‌توان هم هنگام تعریف عامل مشخص کرد:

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

و هم هنگام اجرای عامل:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**نشست‌های عامل**

از `agent.create_session()` استفاده کنید و همان نشست را به هر بار اجرا بدهید تا
وضعیت گفت‌وگو میان نوبت‌ها حفظ شود. اجرایی که نشست نداشته باشد، زمینه را با اجرای بعدی به‌اشتراک نمی‌گذارد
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

عامل‌ها برای انجام کارهای کاربر با ابزارها و LLMها تعامل می‌کنند. در برخی سناریوها می‌خواهیم در میانهٔ این تعامل‌ها کاری انجام دهیم یا آن‌ها را ردیابی کنیم. میان‌افزار عامل این امکان را از راه‌های زیر فراهم می‌کند:

*میان‌افزار تابع*

این میان‌افزار به ما امکان می‌دهد اقدامی را میان عامل و یک ابزار تابع/که قرار است فراخوانی کند، اجرا کنیم. برای نمونه، می‌توان از آن برای ثبت گزارش فراخوانی تابع استفاده کرد.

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

این میان‌افزار به ما امکان می‌دهد اقدامی را میان عامل و درخواست‌هایی که به LLM فرستاده می‌شوند اجرا یا ثبت کنیم.

این میان‌افزار اطلاعات مهمی مانند `messages` ارسال‌شده به سرویس هوش مصنوعی را دربر دارد.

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

همان‌طور که در `Agentic Memory` درس مطرح شد، حافظه برای کارکرد عامل در زمینه‌های مختلف اهمیت دارد. MAF چندین نوع حافظه ارائه می‌دهد:

*ذخیره‌سازی درون‌حافظه‌ای*

این حافظه در طول اجرای برنامه و در نشست‌ها ذخیره می‌شود.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*پیام‌های پایدار*

این حافظه برای ذخیرهٔ تاریخچهٔ گفت‌وگو در نشست‌های مختلف به‌کار می‌رود. با استفاده از `chat_message_store_factory` :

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

*حافظهٔ پویا*

این حافظه پیش از اجرای عامل‌ها به زمینه افزوده می‌شود. این حافظه‌ها را می‌توان در سرویس‌های بیرونی مانند mem0 ذخیره کرد:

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

**مشاهده‌پذیری عامل**

مشاهده‌پذیری برای ساخت سیستم‌های عامل‌محورِ قابل‌اعتماد و نگهداشت‌پذیر اهمیت دارد. MAF با OpenTelemetry یکپارچه می‌شود تا ردیابی‌ها و سنجه‌هایی برای مشاهده‌پذیری بهتر فراهم کند.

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

MAF گردش‌کارهایی با مراحل ازپیش‌تعریف‌شده برای تکمیل یک کار ارائه می‌دهد که عامل‌های هوش مصنوعی را نیز به‌عنوان مؤلفه‌هایی در آن مراحل دربر می‌گیرند.

گردش‌کارها از مؤلفه‌های گوناگونی تشکیل شده‌اند که کنترل جریان را بهبود می‌دهند. گردش‌کارها همچنین امکان **هماهنگ‌سازی چندعاملی** و **نقطه‌وارسازی** را برای ذخیرهٔ وضعیت گردش‌کار فراهم می‌کنند.

اجزای اصلی گردش‌کار عبارت‌اند از:

**اجراکننده‌ها**

اجراکننده‌ها پیام‌های ورودی را دریافت می‌کنند، وظایف محول‌شده را انجام می‌دهند و سپس پیام خروجی تولید می‌کنند. این کار گردش‌کار را به‌سوی تکمیل کار بزرگ‌تر پیش می‌برد. اجراکننده می‌تواند عامل هوش مصنوعی یا منطق سفارشی باشد.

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

*یال‌های شرطی* - پس از برقرارشدن شرطی مشخص فعال می‌شوند. برای نمونه، اگر اتاق‌های هتل موجود نباشند، یک اجراکننده می‌تواند گزینه‌های دیگری پیشنهاد دهد.

*یال‌های چندشاخه‌ای* - پیام‌ها را بر اساس شرایط تعریف‌شده به اجراکننده‌های مختلف هدایت می‌کنند. برای نمونه، اگر مشتریِ سفر دسترسی ویژه داشته باشد، کارهای او از مسیر گردش‌کار دیگری انجام می‌شود.

*یال‌های انشعابی* - یک پیام را به چند مقصد می‌فرستند.

*یال‌های ادغامی* - چند پیام را از اجراکننده‌های مختلف جمع‌آوری می‌کنند و به یک مقصد می‌فرستند.

**رویدادها**

برای مشاهده‌پذیری بهتر گردش‌کارها، MAF رویدادهای اجراییِ تعبیه‌شده‌ای ارائه می‌دهد، ازجمله:

- `WorkflowStartedEvent`  - اجرای گردش‌کار آغاز می‌شود
- `WorkflowOutputEvent` - گردش‌کار خروجی تولید می‌کند
- `WorkflowErrorEvent` - گردش‌کار با خطا روبه‌رو می‌شود
- `ExecutorInvokeEvent`  - اجراکننده پردازش را آغاز می‌کند
- `ExecutorCompleteEvent`  - اجراکننده پردازش را به پایان می‌رساند
- `RequestInfoEvent` - درخواستی صادر می‌شود

## الگوهای پیشرفتهٔ MAF

بخش‌های بالا مفاهیم کلیدی Microsoft Agent Framework را پوشش می‌دهند. هنگام ساخت عامل‌های پیچیده‌تر، الگوهای پیشرفتهٔ زیر را در نظر بگیرید:

- **ترکیب میان‌افزارها**: چندین گردانندهٔ میان‌افزار را به‌هم زنجیر کنید (ثبت گزارش، احراز هویت، محدودسازی نرخ) با استفاده از میان‌افزار تابع و چت، کنترل دقیقی بر رفتار عامل داشته باشید.
- **نقطه‌وارسازی گردش‌کار**: برای ذخیره و ازسرگیری فرایندهای طولانی‌مدت عامل، از رویدادهای گردش‌کار و سریال‌سازی استفاده کنید.
- **انتخاب پویای ابزار**: بازیابی اطلاعات از توصیف ابزارها را با ثبت ابزارهای MAF ترکیب کنید تا برای هر پرس‌وجو فقط ابزارهای مرتبط ارائه شوند.
- **واگذاری میان چند عامل**: برای هماهنگ‌سازی واگذاری کار میان عامل‌های تخصصی، از یال‌های گردش‌کار و مسیریابی شرطی استفاده کنید.

## میزبانی عامل‌های LangChain / و LangGraph در Microsoft Foundry

Microsoft Agent Framework **با چارچوب‌های دیگر تعامل‌پذیر است** — محدود به عامل‌هایی نیستید که با MAF نوشته شده‌اند. اگر از پیش عاملی با **LangChain** یا **LangGraph**, ساخته‌اید، می‌توانید آن را به‌عنوان یک **عامل میزبانی‌شده در Microsoft Foundry** اجرا کنید تا Foundry محیط اجرا، نشست‌ها، مقیاس‌پذیری، هویت و نقاط پایانی پروتکل را برایتان مدیریت کند و منطق عامل شما در LangGraph باقی بماند.

این کار با `langchain_azure_ai.agents.hosting` انجام می‌شود؛ این بسته یک گراف کامپایل‌شدهٔ LangGraph را با همان پروتکل‌هایی ارائه می‌کند که عامل‌های میزبانی‌شدهٔ Foundry به‌کار می‌برند.

**۱. افزونهٔ میزبانی را نصب کنید:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

افزونهٔ `hosting` کتابخانه‌های پروتکل Foundry را نصب می‌کند: `azure-ai-agentserver-responses` (نقطهٔ پایانی سازگار با OpenAI برای `/responses` و نقطهٔ پایانی) و `azure-ai-agentserver-invocations` (عمومی برای `/invocations` .).

**۲. پروتکل میزبانی را انتخاب کنید:**

| پروتکل | کلاس میزبان | نقطهٔ پایانی | مناسب برای |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | وقتی به گفت‌وگوی سازگار با OpenAI، پخش جریانی، تاریخچهٔ پاسخ‌ها و رشته‌بندی گفت‌وگو نیاز دارید — گزینهٔ پیش‌فرض پیشنهادی برای عامل‌های گفت‌وگومحور. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | وقتی به قالب JSON سفارشی، نقطهٔ پایانی شبیه وب‌هوک یا پردازش غیرگفت‌وگومحور نیاز دارید. |

ازآنجاکه **Responses API، API اصلی برای توسعهٔ عامل‌ها در Foundry است**, برای بیشتر عامل‌ها با `ResponsesHostServer` شروع کنید.

**۳. متغیرهای محیطی را پیکربندی کنید** (`az login` را ابتدا تنظیم کنید تا `DefaultAzureCredential` بتواند احراز هویت کند):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

وقتی عامل بعداً به‌عنوان عامل میزبانی‌شده در Foundry اجرا شود، پلتفرم به‌طور خودکار `FOUNDRY_PROJECT_ENDPOINT` را تزریق می‌کند.

**۴. عامل LangGraph را ازطریق پروتکل Responses ارائه کنید:**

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

- **گفت‌وگوها**: کلاینت‌ها با ارسال `previous_response_id` یا یک `conversation` ادامهٔ گفت‌وگو را انجام می‌دهند. اگر گراف شما با یک نقطه‌وارساز LangGraph کامپایل شده باشد، Foundry وضعیت گفت‌وگو را به نقطهٔ وارسی پیوند می‌دهد (در محیط تولید از نقطه‌وارساز پایدار استفاده کنید؛ `MemorySaver` برای آزمایش محلی مناسب است).
- **حضور انسان در حلقه**: اگر گراف شما از LangGraph استفاده کند، `interrupt()`, `ResponsesHostServer` وقفهٔ درانتظار را به‌صورت یک آیتم Responses ارائه می‌دهد و کلاینت‌ها با یک `function_call` / `mcp_approval_request` هماهنگ، اجرا را از سر می‌گیرند. `function_call_output` / `mcp_approval_response`.
- **استقرار در Foundry**: این نمونهٔ محلی `ResponsesHostServer` به‌تنهایی الگوی استقرار در Foundry نیست. برای استقرار واقعی، از راهنمای فعلی [شروع سریع عامل میزبانی‌شده](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)پیروی کنید، مسیر LangChain/و مسیر LangGraph آن را انتخاب کنید و از نمونهٔ نگهداشت‌شدهٔ [عامل میزبانی‌شدهٔ Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)استفاده کنید. استقرار به نقش **مدیر پروژهٔ Foundry** و پیش‌نیازهای دیگری برای پروژه نیاز دارد؛ پیش از فراهم‌سازی منابع، الگو را بررسی کنید.

نسخه‌ای محلی و قابل اجرا از این مثال در [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) موجود است. برای راهنمای کامل میزبانی LangGraph، شامل پروتکل Invocations، طرح‌واره‌های سفارشی درخواست و عیب‌یابی، به [میزبانی عامل‌های LangGraph به‌عنوان عامل‌های میزبانی‌شده در Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) مراجعه کنید.

## نمونه‌های کد 

نمونه‌های کد Microsoft Agent Framework در این مخزن، در فایل‌های `xx-python-agent-framework` و `xx-dotnet-agent-framework` یافت می‌شوند.

## پرسش‌های بیشتری درباره Microsoft Agent Framework دارید؟

برای آشنایی با دیگر یادگیرندگان، شرکت در ساعات مشاوره و دریافت پاسخ پرسش‌هایتان درباره عامل‌های هوش مصنوعی، به [دیسکورد Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) بپیوندید.
## درس قبلی

[حافظه برای عامل‌های هوش مصنوعی](../13-agent-memory/README.md)

## درس بعدی

[ساخت عامل‌های استفاده از رایانه (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->