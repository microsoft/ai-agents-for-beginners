# مائیکروسافٹ ایجنٹ فریم ورک کا جائزہ

![ایجنٹ فریم ورک](../../../translated_images/ur/lesson-14-thumbnail.90df0065b9d234ee.webp)

### تعارف

اس سبق میں یہ موضوعات شامل ہوں گے:

- مائیکروسافٹ ایجنٹ فریم ورک کو سمجھنا: اہم خصوصیات اور افادیت  
- مائیکروسافٹ ایجنٹ فریم ورک کے اہم تصورات کا جائزہ
- جدید MAF پیٹرنز: ورک فلو، مڈل ویئر، اور میموری

## سیکھنے کے اہداف

اس سبق کو مکمل کرنے کے بعد، آپ جان سکیں گے کہ:

- مائیکروسافٹ ایجنٹ فریم ورک کا استعمال کرتے ہوئے پروڈکشن کے لیے تیار AI ایجنٹس بنانا
- اپنے ایجنٹ پر مبنی استعمال کے معاملات میں مائیکروسافٹ ایجنٹ فریم ورک کی بنیادی خصوصیات لاگو کرنا
- ورک فلو، مڈل ویئر، اور مشاہدہ پذیری سمیت جدید پیٹرنز استعمال کرنا

## کوڈ کے نمونے 

[مائیکروسافٹ ایجنٹ فریم ورک (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) کے کوڈ کے نمونے اس ریپوزٹری میں `xx-python-agent-framework` اور `xx-dotnet-agent-framework` فائلوں کے تحت مل سکتے ہیں۔

## مائیکروسافٹ ایجنٹ فریم ورک کو سمجھنا

![فریم ورک کا تعارف](../../../translated_images/ur/framework-intro.077af16617cf130c.webp)

[مائیکروسافٹ ایجنٹ فریم ورک (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI ایجنٹس بنانے کے لیے مائیکروسافٹ کا متحد فریم ورک ہے۔ یہ پروڈکشن اور تحقیقی ماحول دونوں میں پائے جانے والے مختلف ایجنٹ پر مبنی استعمال کے معاملات کو پورا کرنے کی لچک فراہم کرتا ہے، جن میں شامل ہیں:

- **ترتیبی ایجنٹ آرکیسٹریشن** ایسے حالات میں جہاں مرحلہ وار ورک فلو درکار ہوں۔
- **متوازی آرکیسٹریشن** ایسے حالات میں جہاں ایجنٹس کو بیک وقت کام مکمل کرنے ہوں۔
- **گروپ چیٹ آرکیسٹریشن** ایسے حالات میں جہاں ایجنٹس ایک کام پر مل کر تعاون کر سکتے ہوں۔
- **ہینڈ آف آرکیسٹریشن** ایسے حالات میں جہاں ذیلی کام مکمل ہونے پر ایجنٹس کام ایک دوسرے کے حوالے کرتے ہوں۔
- **میگنیٹک آرکیسٹریشن** ایسے حالات میں جہاں ایک مینیجر ایجنٹ کاموں کی فہرست بناتا اور اس میں ترمیم کرتا ہے، اور کام مکمل کرنے کے لیے ذیلی ایجنٹس کے درمیان ہم آہنگی سنبھالتا ہے۔

پروڈکشن میں AI ایجنٹس فراہم کرنے کے لیے، MAF میں یہ خصوصیات بھی شامل ہیں:

- **مشاہدہ پذیری** OpenTelemetry کے ذریعے، جس میں AI ایجنٹ کا ہر عمل شامل ہے، مثلاً ٹول کا استعمال، آرکیسٹریشن کے مراحل، استدلال کے سلسلے، اور Microsoft Foundry ڈیش بورڈز کے ذریعے کارکردگی کی نگرانی۔
- **سیکیورٹی** Microsoft Foundry پر ایجنٹس کو مقامی طور پر میزبانی کر کے، جس میں کردار پر مبنی رسائی، نجی ڈیٹا کی ہینڈلنگ، اور بلٹ اِن مواد کی حفاظت جیسے سیکیورٹی کنٹرول شامل ہیں۔
- **پائیداری** کیونکہ ایجنٹ تھریڈز اور ورک فلو کو روکا، دوبارہ شروع کیا، اور خرابیوں سے بحال کیا جا سکتا ہے، جس سے طویل عرصے تک چلنے والے عمل ممکن ہوتے ہیں۔
- **کنٹرول** کیونکہ ہیومن اِن دی لوپ ورک فلو معاونت یافتہ ہیں، جہاں کاموں کو انسانی منظوری کے متقاضی کے طور پر نشان زد کیا جاتا ہے۔

مائیکروسافٹ ایجنٹ فریم ورک درج ذیل طریقوں سے باہمی عمل پذیری پر بھی توجہ دیتا ہے:

- **کلاؤڈ سے غیر وابستہ ہونا** - ایجنٹس کنٹینرز میں، آن پریمیسس، اور مختلف کلاؤڈز پر چل سکتے ہیں۔
- **فراہم کنندہ سے غیر وابستہ ہونا** - ایجنٹس آپ کے پسندیدہ SDK کے ذریعے بنائے جا سکتے ہیں، بشمول Azure OpenAI اور OpenAI
- **اوپن اسٹینڈرڈز کا انضمام** - ایجنٹس دوسرے ایجنٹس اور ٹولز کو دریافت کرنے اور استعمال کرنے کے لیے Agent-to-Agent(A2A) اور Model Context Protocol (MCP) جیسے پروٹوکول استعمال کر سکتے ہیں۔
- **پلگ اِنز اور کنیکٹرز** - Microsoft Fabric، SharePoint، Pinecone، اور Qdrant جیسی ڈیٹا اور میموری سروسز سے کنکشن قائم کیے جا سکتے ہیں۔

آئیے دیکھتے ہیں کہ ان خصوصیات کو مائیکروسافٹ ایجنٹ فریم ورک کے کچھ بنیادی تصورات پر کیسے لاگو کیا جاتا ہے۔

اپنا مائیکروسافٹ ایجنٹ فریم ورک کوڈ مقامی طور پر چلائیں، اسے Microsoft Foundry پر میزبان ایجنٹ کے طور پر تعینات کریں، یا اسے Foundry پرامپٹ ایجنٹ سے منسلک کریں۔ پرامپٹ ایجنٹ استعمال کرنے کا مطلب ہے کہ Foundry اس ایجنٹ کی آرکیسٹریشن چلاتا ہے؛ میزبان ایجنٹ تعینات کرنے کا مطلب ہے کہ آپ کا کوڈ آرکیسٹریشن کا مالک ہوتا ہے جبکہ Foundry میزبانی سنبھالتا ہے۔ اپنے فریم ورک کے انتخاب کو رن ٹائم اور میزبانی کے انتخاب سے الگ رکھنے کے لیے [سبق 02 میں مائیکروسافٹ ایجنٹ کی اقسام کا مختصر جائزہ](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) دیکھیں۔

## مائیکروسافٹ ایجنٹ فریم ورک کے اہم تصورات

### ایجنٹس

![ایجنٹ فریم ورک](../../../translated_images/ur/agent-components.410a06daf87b4fef.webp)

**ایجنٹس بنانا**

ایجنٹ بنانے کے لیے استنباطی سروس (LLM فراہم کنندہ) متعین کی جاتی ہے،
AI ایجنٹ کے لیے ہدایات کا ایک مجموعہ مقرر کیا جاتا ہے، اور ایک `name` تفویض کیا جاتا ہے۔
یہ مثالیں چلانے سے پہلے کورس کے انحصارات انسٹال کریں اور اپنے Microsoft Foundry پروجیکٹ کو
[کورس سیٹ اپ گائیڈ](../00-course-setup/README.md) استعمال کرتے ہوئے ترتیب دیں۔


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

الگ Azure OpenAI اینڈ پوائنٹ کے لیے، [سبق 2 کا Azure OpenAI نمونہ](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) دیکھیں۔
اگر آپ OpenAI بھی استعمال کرتے ہیں تو اپنے ماحول میں `OPENAI_API_KEY` سیٹ کریں۔ `OpenAIChatClient`
Responses API استعمال کرتا ہے اور `OpenAIChatCompletionClient` Chat Completions API استعمال کرتا ہے۔

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI سے مطابقت رکھنے والے Chat Completions اینڈ پوائنٹ کے لیے، اس کا بنیادی URL اور ماڈل بتائیں۔
اس [MiniMax](https://platform.minimaxi.com/) نمونے کے لیے `MINIMAX_API_KEY` بھی درکار ہے۔

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A پروٹوکول استعمال کرنے والے ریموٹ ایجنٹس کے لیے، [سبق 11 کا A2A نمونہ](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb) دیکھیں۔

**ایجنٹس چلانا**

مکمل جواب کے لیے `agent.run()` استعمال کریں۔ اپ ڈیٹس موصول ہونے کے ساتھ دیکھنے کے لیے،
`agent.run(..., stream=True)` پر تکرار کریں۔

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ایجنٹ کے ہر رن میں پیرامیٹرز کو حسب ضرورت بنانے کے اختیارات بھی ہو سکتے ہیں، مثلاً ایجنٹ کے ذریعے استعمال ہونے والا `max_tokens`، وہ `tools` جسے ایجنٹ کال کر سکتا ہے، اور حتیٰ کہ ایجنٹ کے لیے استعمال ہونے والا خود `model` بھی۔

یہ ان صورتوں میں مفید ہے جہاں صارف کا کام مکمل کرنے کے لیے مخصوص ماڈلز یا ٹولز درکار ہوں۔

**ٹولز**

ٹولز ایجنٹ کی تعریف کرتے وقت بھی متعین کیے جا سکتے ہیں:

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

اور ایجنٹ چلاتے وقت بھی:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**ایجنٹ سیشنز**

`agent.create_session()` استعمال کریں اور ہر رن میں وہی سیشن دیں تاکہ
مختلف ٹرنز کے دوران گفتگو کی حالت برقرار رہے۔ بغیر سیشن کے چلایا گیا رن بعد کے رن
کے ساتھ سیاق و سباق شیئر نہیں کرتا۔

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

اس کے بعد آپ سیشن کو بعد میں استعمال کرنے کے لیے سیریلائز کر کے محفوظ کر سکتے ہیں:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**ایجنٹ مڈل ویئر**

ایجنٹس صارف کے کام مکمل کرنے کے لیے ٹولز اور LLMs کے ساتھ تعامل کرتے ہیں۔ بعض حالات میں، ہم ان تعاملات کے درمیان کوئی عمل انجام دینا یا ان کا سراغ رکھنا چاہتے ہیں۔ ایجنٹ مڈل ویئر ہمیں یہ کام کرنے کے قابل بناتا ہے:

*فنکشن مڈل ویئر*

یہ مڈل ویئر ہمیں ایجنٹ اور اس فنکشن/ٹول کے درمیان کوئی عمل انجام دینے دیتا ہے جسے ایجنٹ کال کرے گا۔ مثال کے طور پر، اسے فنکشن کال پر لاگنگ کرنے کے لیے استعمال کیا جا سکتا ہے۔

نیچے دیے گئے کوڈ میں `next` یہ متعین کرتا ہے کہ اگلا مڈل ویئر کال کیا جائے یا اصل فنکشن۔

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

*چیٹ مڈل ویئر*

یہ مڈل ویئر ہمیں ایجنٹ اور LLM کو بھیجی جانے والی درخواستوں کے درمیان کوئی عمل انجام دینے یا اسے لاگ کرنے دیتا ہے۔

اس میں اہم معلومات شامل ہوتی ہیں، مثلاً `messages` جو AI سروس کو بھیجے جا رہے ہیں۔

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

**ایجنٹ میموری**

`Agentic Memory` سبق میں بتایا گیا ہے کہ میموری ایجنٹ کو مختلف سیاق و سباق میں کام کرنے کے قابل بنانے کا ایک اہم جزو ہے۔ MAF میں میموری کی کئی مختلف اقسام موجود ہیں:

*اِن میموری اسٹوریج*

یہ وہ میموری ہے جو ایپلیکیشن کے رن ٹائم کے دوران سیشنز میں محفوظ ہوتی ہے۔

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*مستقل پیغامات*

یہ میموری مختلف سیشنز کے دوران گفتگو کی تاریخ محفوظ کرنے کے لیے استعمال ہوتی ہے۔ اسے `chat_message_store_factory` کے ذریعے متعین کیا جاتا ہے:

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

*متحرک میموری*

یہ میموری ایجنٹس چلانے سے پہلے سیاق و سباق میں شامل کی جاتی ہے۔ ان میموریوں کو mem0 جیسی بیرونی سروسز میں محفوظ کیا جا سکتا ہے:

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

**ایجنٹ کی مشاہدہ پذیری**

قابلِ اعتماد اور قابلِ نگہداشت ایجنٹ پر مبنی نظام بنانے کے لیے مشاہدہ پذیری اہم ہے۔ بہتر مشاہدہ پذیری کے لیے MAF، ٹریسنگ اور میٹرکس فراہم کرنے کی خاطر OpenTelemetry کے ساتھ مربوط ہے۔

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

### ورک فلو

MAF پہلے سے متعین مراحل پر مشتمل ورک فلو فراہم کرتا ہے جو کوئی کام مکمل کرتے ہیں، اور ان مراحل میں AI ایجنٹس کو اجزا کے طور پر شامل کرتے ہیں۔

ورک فلو مختلف اجزا سے بنائے جاتے ہیں جو کنٹرول فلو کو بہتر بناتے ہیں۔ ورک فلو **کثیر ایجنٹ آرکیسٹریشن** اور ورک فلو کی حالتیں محفوظ کرنے کے لیے **چیک پوائنٹنگ** کو بھی ممکن بناتے ہیں۔

ورک فلو کے بنیادی اجزا یہ ہیں:

**ایگزیکیوٹرز**

ایگزیکیوٹرز اِن پٹ پیغامات وصول کرتے ہیں، اپنے تفویض کردہ کام انجام دیتے ہیں، اور پھر ایک آؤٹ پٹ پیغام تیار کرتے ہیں۔ اس سے بڑے کام کی تکمیل کی جانب ورک فلو آگے بڑھتا ہے۔ ایگزیکیوٹرز AI ایجنٹ یا حسبِ ضرورت منطق پر مشتمل ہو سکتے ہیں۔

**ایجز**

ورک فلو میں پیغامات کے بہاؤ کی تعریف کے لیے ایجز استعمال کیے جاتے ہیں۔ یہ درج ذیل ہو سکتے ہیں:

*براہِ راست ایجز* - ایگزیکیوٹرز کے درمیان سادہ ون ٹو ون کنکشنز:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*مشروط ایجز* - کسی مخصوص شرط پوری ہونے کے بعد فعال ہوتے ہیں۔ مثال کے طور پر، جب ہوٹل کے کمرے دستیاب نہ ہوں تو ایک ایگزیکیوٹر دوسرے اختیارات تجویز کر سکتا ہے۔

*سوئچ کیس ایجز* - متعین شرائط کی بنیاد پر پیغامات کو مختلف ایگزیکیوٹرز تک پہنچاتے ہیں۔ مثال کے طور پر، اگر سفر کرنے والے صارف کو ترجیحی رسائی حاصل ہو تو اس کے کام کسی دوسرے ورک فلو کے ذریعے سنبھالے جائیں گے۔

*فین آؤٹ ایجز* - ایک پیغام متعدد اہداف کو بھیجتے ہیں۔

*فین اِن ایجز* - مختلف ایگزیکیوٹرز سے متعدد پیغامات جمع کر کے ایک ہدف کو بھیجتے ہیں۔

**ایونٹس**

ورک فلو کی بہتر مشاہدہ پذیری کے لیے، MAF عمل درآمد کے لیے بلٹ اِن ایونٹس فراہم کرتا ہے، جن میں شامل ہیں:

- `WorkflowStartedEvent`  - ورک فلو کا عمل درآمد شروع ہوتا ہے
- `WorkflowOutputEvent` - ورک فلو آؤٹ پٹ تیار کرتا ہے
- `WorkflowErrorEvent` - ورک فلو میں خرابی پیش آتی ہے
- `ExecutorInvokeEvent`  - ایگزیکیوٹر پراسیسنگ شروع کرتا ہے
- `ExecutorCompleteEvent`  -  ایگزیکیوٹر پراسیسنگ مکمل کرتا ہے
- `RequestInfoEvent` - ایک درخواست جاری کی جاتی ہے

## جدید MAF پیٹرنز

اوپر کے حصوں میں مائیکروسافٹ ایجنٹ فریم ورک کے اہم تصورات کا احاطہ کیا گیا ہے۔ زیادہ پیچیدہ ایجنٹس بناتے وقت، ان جدید پیٹرنز پر غور کریں:

- **مڈل ویئر کی ترکیب**: ایجنٹ کے رویے پر باریک بینی سے کنٹرول کے لیے فنکشن اور چیٹ مڈل ویئر استعمال کرتے ہوئے متعدد مڈل ویئر ہینڈلرز (لاگنگ، تصدیق، شرح کی حد بندی) کو جوڑیں۔
- **ورک فلو چیک پوائنٹنگ**: طویل عرصے تک چلنے والے ایجنٹ کے عمل محفوظ کرنے اور دوبارہ شروع کرنے کے لیے ورک فلو ایونٹس اور سیریلائزیشن استعمال کریں۔
- **متحرک ٹول کا انتخاب**: ہر سوال کے لیے صرف متعلقہ ٹولز پیش کرنے کی خاطر ٹول کی تفصیلات پر RAG کو MAF کی ٹول رجسٹریشن کے ساتھ یکجا کریں۔
- **کثیر ایجنٹ ہینڈ آف**: مخصوص ایجنٹس کے درمیان ہینڈ آف کی آرکیسٹریشن کے لیے ورک فلو ایجز اور مشروط روٹنگ استعمال کریں۔

## Microsoft Foundry پر LangChain / LangGraph ایجنٹس کی میزبانی

مائیکروسافٹ ایجنٹ فریم ورک **فریم ورک کے ساتھ باہمی عمل پذیری** فراہم کرتا ہے — آپ صرف MAF سے بنائے گئے ایجنٹس تک محدود نہیں ہیں۔ اگر آپ کے پاس پہلے سے **LangChain** یا **LangGraph** کے ساتھ بنایا گیا ایجنٹ ہے، تو آپ اسے **Microsoft Foundry میزبان ایجنٹ** کے طور پر چلا سکتے ہیں، تاکہ Foundry آپ کے لیے رن ٹائم، سیشنز، اسکیلنگ، شناخت، اور پروٹوکول اینڈ پوائنٹس سنبھالے، جبکہ آپ کے ایجنٹ کی منطق LangGraph میں برقرار رہے۔

یہ کام `langchain_azure_ai.agents.hosting` پیکیج کے ذریعے کیا جاتا ہے، جو ایک کمپائل شدہ LangGraph گراف کو انہی پروٹوکولز پر فراہم کرتا ہے جو Foundry کے میزبان ایجنٹس استعمال کرتے ہیں۔

**1. میزبانی کا اضافی پیکیج انسٹال کریں:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` اضافی پیکیج Foundry کے پروٹوکول کی لائبریریاں انسٹال کرتا ہے: `azure-ai-agentserver-responses` (OpenAI سے مطابقت رکھنے والا `/responses` اینڈ پوائنٹ) اور `azure-ai-agentserver-invocations` (عمومی `/invocations` اینڈ پوائنٹ)۔

**2. میزبانی کا پروٹوکول منتخب کریں:**

| پروٹوکول | ہوسٹ کلاس | اینڈ پوائنٹ | کب استعمال کریں |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | جب آپ OpenAI سے مطابقت رکھنے والی چیٹ، اسٹریمنگ، جوابی تاریخ، اور گفتگو کے تھریڈز چاہتے ہوں — گفتگو کرنے والے ایجنٹس کے لیے تجویز کردہ ڈیفالٹ۔ |
| **Invocations** | `InvocationsHostServer` | `/invocations` | جب آپ کو حسبِ ضرورت JSON ساخت، ویب ہُک طرز کا اینڈ پوائنٹ، یا غیر گفتگویی پراسیسنگ درکار ہو۔ |

چونکہ **Responses API، Foundry میں ایجنٹ طرز کی ڈیولپمنٹ کے لیے بنیادی API ہے**، اس لیے زیادہ تر ایجنٹس کے لیے `ResponsesHostServer` سے آغاز کریں۔

**3. ماحول کے متغیرات ترتیب دیں** (`az login` پہلے تاکہ `DefaultAzureCredential` تصدیق کر سکے):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

بعد میں جب ایجنٹ Foundry میں میزبان ایجنٹ کے طور پر چلے گا، تو پلیٹ فارم خودکار طور پر `FOUNDRY_PROJECT_ENDPOINT` فراہم کرے گا۔

**4. Responses پروٹوکول کے ذریعے LangGraph ایجنٹ فراہم کریں:**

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

اسے `python main.py` کے ساتھ مقامی طور پر چلائیں، پھر `http://localhost:8088/responses` کو Responses درخواست بھیجیں۔

**اہم رویے:**

- **گفتگوئیں**: کلائنٹس `previous_response_id` یا `conversation` ID فراہم کر کے گفتگو جاری رکھتے ہیں۔ اگر آپ کا گراف LangGraph چیک پوائنٹر کے ساتھ کمپائل کیا گیا ہو، تو Foundry گفتگو کی حالت کو چیک پوائنٹ سے منسلک کرتا ہے (پروڈکشن میں پائیدار چیک پوائنٹر استعمال کریں؛ مقامی جانچ کے لیے `MemorySaver` کافی ہے)۔
- **ہیومن اِن دی لوپ**: اگر آپ کا گراف LangGraph `interrupt()` استعمال کرتا ہے، تو `ResponsesHostServer` زیرِ التوا مداخلت کو Responses `function_call` / `mcp_approval_request` آئٹم کے طور پر ظاہر کرتا ہے، اور کلائنٹس مماثل `function_call_output` / `mcp_approval_response` کے ساتھ دوبارہ شروع کرتے ہیں۔
- **Foundry پر تعینات کریں**: یہ مقامی `ResponsesHostServer` مثال بذاتِ خود Foundry تعیناتی کا ٹیمپلیٹ نہیں ہے۔ حقیقی تعیناتی کے لیے موجودہ [میزبان ایجنٹ کی فوری شروعات کی رہنمائی](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) پر عمل کریں، اس کا LangChain/LangGraph راستہ منتخب کریں، اور برقرار رکھے گئے [Foundry میزبان ایجنٹ کے نمونے](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) کو استعمال کریں۔ تعیناتی کے لیے **Foundry Project Manager** کا کردار اور پروجیکٹ کی اضافی شرائط درکار ہیں؛ وسائل فراہم کرنے سے پہلے ٹیمپلیٹ کا جائزہ لیں۔

اس مثال کا مقامی طور پر چلنے کے قابل ورژن [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) میں موجود ہے۔ Invocations پروٹوکول، حسبِ ضرورت درخواست کے اسکیما، اور خرابیوں کا سراغ لگانے سمیت LangGraph کی میزبانی کے مکمل رہنما کے لیے، [LangGraph ایجنٹس کو Foundry کے میزبان ایجنٹس کے طور پر میزبانی کرنا](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) دیکھیں۔

## کوڈ کے نمونے 

Microsoft Agent Framework کے کوڈ کے نمونے اس ریپوزٹری میں `xx-python-agent-framework` اور `xx-dotnet-agent-framework` فائلوں کے تحت مل سکتے ہیں۔

## Microsoft Agent Framework کے بارے میں مزید سوالات ہیں؟

دوسرے سیکھنے والوں سے ملنے، دفتری اوقات میں شرکت کرنے اور اپنے AI ایجنٹس کے سوالات کے جواب پانے کے لیے [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) میں شامل ہوں۔
## پچھلا سبق

[AI ایجنٹس کے لیے میموری](../13-agent-memory/README.md)

## اگلا سبق

[کمپیوٹر استعمال کرنے والے ایجنٹس بنانا (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->