# Microsoft Agent Framework کا جائزہ

![Agent Framework](../../../translated_images/ur/lesson-14-thumbnail.90df0065b9d234ee.webp)

### تعارف

اس سبق میں یہ موضوعات شامل ہوں گے:

- Microsoft Agent Framework کو سمجھنا: اہم خصوصیات اور افادیت  
- Microsoft Agent Framework کے اہم تصورات کا جائزہ
- MAF کے جدید پیٹرنز: ورک فلو، مڈل ویئر، اور میموری

## سیکھنے کے اہداف

اس سبق کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:

- Microsoft Agent Framework استعمال کرتے ہوئے پروڈکشن کے لیے تیار AI ایجنٹس بنانا
- اپنے ایجنٹک استعمال کے معاملات پر Microsoft Agent Framework کی بنیادی خصوصیات لاگو کرنا
- ورک فلو، مڈل ویئر، اور آبزرویبلٹی سمیت جدید پیٹرنز استعمال کرنا

## کوڈ کے نمونے 

کے کوڈ نمونے [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) اس ریپوزٹری میں ان مقامات پر مل سکتے ہیں: `xx-python-agent-framework` اور `xx-dotnet-agent-framework` فائلیں۔

## Microsoft Agent Framework کو سمجھنا

![فریم ورک کا تعارف](../../../translated_images/ur/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI ایجنٹس بنانے کے لیے Microsoft کا یکجا فریم ورک ہے۔ یہ پروڈکشن اور تحقیقی ماحول، دونوں میں نظر آنے والے مختلف ایجنٹک استعمال کے معاملات کو پورا کرنے کی لچک فراہم کرتا ہے، بشمول:

- **تسلسلی ایجنٹ آرکیسٹریشن** ایسے حالات میں جہاں مرحلہ وار ورک فلو درکار ہوں۔
- **بیک وقت آرکیسٹریشن** ایسے حالات میں جہاں ایجنٹس کو کام ایک ہی وقت میں مکمل کرنے ہوں۔
- **گروپ چیٹ آرکیسٹریشن** ایسے حالات میں جہاں ایجنٹس ایک کام پر مل کر کام کر سکتے ہوں۔
- **ذمہ داری کی منتقلی کی آرکیسٹریشن** ایسے حالات میں جہاں ذیلی کام مکمل ہوتے ہی ایجنٹس کام ایک دوسرے کے سپرد کرتے ہیں۔
- **میگنیٹک آرکیسٹریشن** ایسے حالات میں جہاں ایک مینیجر ایجنٹ کاموں کی فہرست بناتا اور اس میں ترمیم کرتا ہے، اور کام مکمل کرنے کے لیے ذیلی ایجنٹس کے درمیان رابطہ کاری کرتا ہے۔

پروڈکشن میں AI ایجنٹس فراہم کرنے کے لیے، MAF میں یہ خصوصیات بھی شامل ہیں:

- **آبزرویبلٹی** OpenTelemetry کے ذریعے، جہاں AI ایجنٹ کے ہر عمل کی نگرانی کی جا سکتی ہے، بشمول ٹول کی طلبی، آرکیسٹریشن کے مراحل، استدلال کے بہاؤ، اور Microsoft Foundry ڈیش بورڈز کے ذریعے کارکردگی کی نگرانی۔
- **سیکیورٹی** ایجنٹس کو براہِ راست Microsoft Foundry پر میزبانی دے کر، جس میں کردار پر مبنی رسائی، نجی ڈیٹا کی ہینڈلنگ، اور مواد کی بلٹ اِن حفاظت جیسے سیکیورٹی کنٹرولز شامل ہیں۔
- **پائیداری** چونکہ ایجنٹ تھریڈز اور ورک فلو توقف کر سکتے ہیں، دوبارہ شروع ہو سکتے ہیں اور خرابیوں سے بحال ہو سکتے ہیں، جس سے طویل عرصے تک چلنے والے عمل ممکن ہوتے ہیں۔
- **کنٹرول** چونکہ انسان کی شمولیت والے ورک فلو معاون ہیں، جن میں کاموں کو انسانی منظوری کے لیے نشان زد کیا جا سکتا ہے۔

Microsoft Agent Framework کی توجہ باہمی عمل پذیری پر بھی ہے، جس کے لیے یہ:

- **کلاؤڈ سے غیر وابستہ ہے** - ایجنٹس کنٹینرز میں، آن پریمائز، اور مختلف کلاؤڈز میں چل سکتے ہیں۔
- **فراہم کنندہ سے غیر وابستہ ہے** - ایجنٹس آپ کے پسندیدہ SDK کے ذریعے بنائے جا سکتے ہیں، بشمول Azure OpenAI اور OpenAI
- **اوپن معیارات کو مربوط کرتا ہے** - ایجنٹس Agent-to-Agent جیسے پروٹوکول استعمال کر سکتے ہیں(A2A) اور Model Context Protocol (MCP) تاکہ دوسرے ایجنٹس اور ٹولز کو دریافت اور استعمال کیا جا سکے۔
- **پلگ اِنز اور کنیکٹرز** - Microsoft Fabric، SharePoint، Pinecone، اور Qdrant جیسی ڈیٹا اور میموری سروسز سے کنکشن قائم کیے جا سکتے ہیں۔

آئیے دیکھتے ہیں کہ Microsoft Agent Framework کے ان تصورات کی کچھ بنیادی خصوصیات میں کیسے اطلاق ہوتا ہے۔

اپنا Microsoft Agent Framework کوڈ مقامی طور پر چلائیں، اسے Microsoft Foundry پر ہوسٹڈ ایجنٹ کے طور پر تعینات کریں، یا اسے Foundry پرامپٹ ایجنٹ سے منسلک کریں۔ پرامپٹ ایجنٹ استعمال کرنے کا مطلب ہے کہ Foundry اس ایجنٹ کی آرکیسٹریشن چلاتا ہے؛ ہوسٹڈ ایجنٹ تعینات کرنے کا مطلب ہے کہ آپ کا کوڈ آرکیسٹریشن کا ذمہ دار ہوتا ہے، جبکہ Foundry میزبانی سنبھالتا ہے۔ جائزہ لیں [سبق 02 میں Microsoft ایجنٹ کی اقسام کا ایک نظر میں جائزہ](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) تاکہ اپنے فریم ورک کے انتخاب کو رن ٹائم اور میزبانی کے انتخاب سے الگ رکھ سکیں۔

## Microsoft Agent Framework کے اہم تصورات

### ایجنٹس

![Agent Framework](../../../translated_images/ur/agent-components.410a06daf87b4fef.webp)

**ایجنٹس بنانا**

ایجنٹ بنانے کے لیے استنباطی سروس کی وضاحت کی جاتی ہے (LLM فراہم کنندہ)،
AI ایجنٹ کے لیے ہدایات کا مجموعہ، اور تفویض کردہ `name`.
کورس کے انحصارات انسٹال کریں اور اپنے Microsoft Foundry پروجیکٹ کو ترتیب دیں
استعمال کرتے ہوئے [کورس کی سیٹ اپ گائیڈ](../00-course-setup/README.md) چلانے سے پہلے
یہ مثالیں۔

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

اسٹینڈ الون Azure OpenAI اینڈ پوائنٹ کے لیے، دیکھیں [سبق 2 کا Azure OpenAI نمونہ](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework میں دو OpenAI کلائنٹس بھی شامل ہیں۔ ان میں فرق اس بات کا ہے کہ وہ کون سا
API استعمال کرتے ہیں:

• **`OpenAIChatClient`**: Responses API استعمال کرتا ہے، جو نسبتاً نیا API ہے اور یہ کورس اسے ایجنٹس اور ٹولز کے لیے استعمال کرتا ہے۔

• **`OpenAIChatCompletionClient`**: Chat Completions API استعمال کرتا ہے، جو پرانا API ہے: پیغامات بھیجیں، جواب میں ایک پیغام حاصل کریں۔ بہت سی موجودہ ایپس اب بھی یہی استعمال کرتی ہیں۔

اس کورس میں، دونوں کلائنٹس Microsoft Foundry میں ایک ماڈل ڈیپلائمنٹ سے منسلک ہوتے ہیں۔ آپ انہیں دیتے ہیں
یہ `azure_endpoint` اور `credential`، ان کا استعمال کرتے ہوئے `AZURE_OPENAI_ENDPOINT` اور
`AZURE_OPENAI_DEPLOYMENT` سیٹ اپ گائیڈ سے حاصل کردہ قدریں [کورس کی سیٹ اپ گائیڈ](../00-course-setup/README.md):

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

اگر آپ کو یقین نہ ہو کہ کون سا منتخب کریں، تو منتخب کریں `OpenAIChatClient`۔ `model` قدر
آپ کی Foundry ڈیپلائمنٹ کا نام ہے، اس لیے یہ اس کے مطابق ہے
[Foundry کے ماڈل کی ریٹائرمنٹ کا شیڈول](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
نہ کہ OpenAI کے شیڈول کے۔

OpenAI کے ساتھ مطابقت رکھنے والے Chat Completions اینڈ پوائنٹ کے لیے، اس کا بنیادی URL اور ماڈل بتائیں۔
اس [MiniMax](https://platform.minimaxi.com/) مثال کے لیے یہ بھی درکار ہے `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A پروٹوکول استعمال کرنے والے ریموٹ ایجنٹس کے لیے، دیکھیں [سبق 11 کا A2A نمونہ](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**ایجنٹس چلانا**

استعمال کریں `agent.run()` مکمل جواب حاصل کرنے کے لیے۔ جوابات موصول ہوتے ہی اپ ڈیٹس پانے کے لیے،
پر تکرار کریں `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ہر ایجنٹ رن میں پیرامیٹرز حسبِ ضرورت بنانے کے اختیارات بھی ہو سکتے ہیں، مثلاً `max_tokens` ایجنٹ کے زیرِ استعمال `tools` وہ ٹول جسے ایجنٹ کال کر سکتا ہے، اور حتیٰ کہ `model` خود، جسے ایجنٹ کے لیے استعمال کیا جاتا ہے

یہ ان صورتوں میں مفید ہے جہاں صارف کا کام مکمل کرنے کے لیے مخصوص ماڈلز یا ٹولز درکار ہوں۔

**ٹولز**

ایجنٹ کی وضاحت کرتے وقت بھی ٹولز متعین کیے جا سکتے ہیں:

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

استعمال کریں `agent.create_session()` اور ہر رن میں وہی سیشن فراہم کریں تاکہ
مکالمے کی حالت مختلف مراحل میں برقرار رہے۔ سیشن کے بغیر چلایا گیا رن سیاق و سباق کا اشتراک نہیں کرتا
بعد کے رن کے ساتھ۔

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

اس کے بعد آپ سیشن کو سیریلائز کر کے بعد میں استعمال کے لیے محفوظ کر سکتے ہیں:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**ایجنٹ مڈل ویئر**

ایجنٹس صارف کے کام مکمل کرنے کے لیے ٹولز اور LLMs کے ساتھ تعامل کرتے ہیں۔ بعض حالات میں، ہم ان تعاملات کے درمیان عمل انجام دینا یا ان کا سراغ رکھنا چاہتے ہیں۔ ایجنٹ مڈل ویئر ہمیں یہ کام کرنے دیتا ہے، ان طریقوں سے:

*فنکشن مڈل ویئر*

یہ مڈل ویئر ہمیں ایجنٹ اور اس فنکشن کے درمیان کوئی عمل انجام دینے دیتا ہے/ٹول جسے ایجنٹ کال کرنے والا ہے۔ مثال کے طور پر، فنکشن کال کی لاگنگ کے لیے اسے استعمال کیا جا سکتا ہے۔

نیچے دیا گیا کوڈ `next` طے کرتا ہے کہ اگلا مڈل ویئر یا اصل فنکشن کال کیا جائے۔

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

*چیٹ مڈل ویئر*

یہ مڈل ویئر ہمیں ایجنٹ اور LLM کو بھیجی جانے والی درخواستوں کے درمیان کوئی عمل انجام دینے یا اسے لاگ کرنے دیتا ہے۔

اس میں اہم معلومات شامل ہوتی ہیں، مثلاً `messages` وہ معلومات جو AI سروس کو بھیجی جا رہی ہیں۔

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

**ایجنٹ میموری**

میں [ایجنٹ میموری کے سبق](../13-agent-memory/README.md)آپ نے دیکھا کہ میموری کیوں اہم ہے:
یہ ایجنٹ کو آپ کی بتائی ہوئی باتیں یاد رکھنے دیتی ہے، تاکہ آپ کو بار بار دہرانا نہ پڑے۔
Microsoft Agent Framework میموری کے لیے تین بنیادی اجزا فراہم کرتا ہے، اور ہر ایک
پچھلے جز پر قائم ہوتا ہے۔ ضروری نہیں کہ آپ تینوں ایک ساتھ استعمال کریں۔ سیشنز سے آغاز کریں اور
دوسرے اجزا تب شامل کریں جب آپ کے ایجنٹ کو ان کی ضرورت ہو۔

*سیشنز کے ساتھ قلیل مدتی میموری*

ایک **سیشن** ایک گفتگو کی تاریخ محفوظ رکھتا ہے۔ اسے ایک ایسی نوٹ بک سمجھیں جسے ایجنٹ
گفتگو کے دوران اپنے پاس رکھتا ہے۔ آپ اوپر ایجنٹ سیشنز کے حصے میں سیشنز سے واقف ہو چکے ہیں:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

اس کے لیے کسی اضافی سیٹ اپ کی ضرورت نہیں۔ Agent Framework سیشن میں پیغامات آپ کے لیے
خود محفوظ رکھتا ہے، جس کے لیے ایک بلٹ اِن **ہسٹری فراہم کنندہ** (ایک ایسا جزو جو پیغامات لوڈ اور محفوظ کرتا ہے،)
جسے کہتے ہیں `InMemoryHistoryProvider`۔ یہ نوٹ بک صرف اس وقت تک رہتی ہے جب تک آپ کا پروگرام چلتا ہے۔

*گفتگو کو بعد کے لیے محفوظ کرنا*

اپنی ایپ دوبارہ شروع ہونے کے بعد گفتگو جاری رکھنے کے لیے، سیشن محفوظ کریں اور اسے دوبارہ لوڈ کریں۔
`to_dict()` سیشن، بشمول اس کی تاریخ، کو سادہ ڈیٹا میں بدل دیتا ہے جسے آپ JSON کے طور پر محفوظ کر سکتے ہیں:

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

ایجنٹ “لزبن” جواب دے سکتا ہے، کیونکہ بحال کیے گئے سیشن میں پہلے کے
پیغامات اب بھی موجود ہیں۔ حقیقی ایپ میں عموماً ہر صارف کا ایک محفوظ شدہ سیشن ڈیٹا بیس میں رکھا جائے گا،
مقامی فائل میں نہیں۔

*کانٹیکسٹ فراہم کنندگان کے ساتھ طویل مدتی میموری*

بعض اوقات ایجنٹ کو کسی حقیقت کو مختلف *مختلف* گفتگوؤں میں یاد رکھنا چاہیے، مثلاً
مسافر کی پسندیدہ سیٹ۔ ایک **کانٹیکسٹ فراہم کنندہ** یہ کام کرتا ہے۔ یہ ایک چھوٹی سی کلاس ہوتی ہے جس میں
دو ہُکس ہوتے ہیں جنہیں Agent Framework ہر رن پر کال کرتا ہے:

• **`before_run`**: ماڈل کو کال کرنے سے پہلے چلتا ہے۔ اسے اس بات کا اضافہ کرنے کے لیے استعمال کریں جو ایجنٹ کو یاد رکھنی چاہیے، مثلاً “یہ مسافر کھڑکی والی سیٹ پسند کرتا ہے”۔

• **`after_run`**: ماڈل کے جواب کے بعد چلتا ہے۔ اسے ایسی نئی باتیں تلاش کرنے کے لیے استعمال کریں جنہیں یاد رکھنا مفید ہو۔

یہاں ایک سادہ فراہم کنندہ ہے جو ایک قسم کی ترجیح یاد رکھتا ہے:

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

اسے استعمال کرنے کے لیے، فراہم کنندہ کو دیں `as_agent()` اسی کے ساتھ `client` جسے آپ نے اس سبق کے
آغاز میں بنایا تھا:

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

دوسرا رن ایک نیا سیشن شروع کرتا ہے، اس لیے اسے پہلی گفتگو نظر نہیں آ سکتی۔
اس کے باوجود ایجنٹ کھڑکی والی سیٹ تجویز کرتا ہے، کیونکہ `before_run` نے محفوظ شدہ ترجیح شامل کر دی
اپنی ہدایات میں۔ سیشنز پہلے کی طرح کام کرتے رہتے ہیں: Agent Framework خودکار طور پر اپنا
بلٹ اِن ہسٹری فراہم کنندہ شامل کرتا ہے، جب تک آپ اپنا فراہم کنندہ نہ دیں۔

یہ مثال ہر صارف کی ترجیحات میموری میں رکھتی ہے، جو سیکھنے کے لیے ٹھیک ہے۔
حقیقی ایپ میں، آپ انہیں ڈیٹا بیس میں ہر صارف کے لیے الگ محفوظ کریں گے۔ پہلے سے تیار میموری سروسز بھی
اسی طرح منسلک ہوتی ہیں۔ مثال کے طور پر، اختیاری `agent-framework-mem0` پیکیج (تحریر کے وقت
پری ریلیز تھا) فراہم کرتا ہے `Mem0ContextProvider`، جو میموریز کو اس میں محفوظ کرتا ہے
[Mem0](../13-agent-memory/README.md#mem0).

**ایجنٹ آبزرویبلٹی**

قابلِ اعتماد اور قابلِ نگہداشت ایجنٹک سسٹم بنانے کے لیے آبزرویبلٹی اہم ہے۔ بہتر آبزرویبلٹی کے لیے MAF، ٹریسنگ اور میٹرکس فراہم کرنے کی خاطر OpenTelemetry کے ساتھ مربوط ہوتا ہے۔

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

MAF ایسے پہلے سے متعین مراحل والے ورک فلو فراہم کرتا ہے جو کسی کام کو مکمل کرتے ہیں اور ان مراحل میں AI ایجنٹس کو اجزا کے طور پر شامل کرتے ہیں۔

ورک فلو مختلف اجزا پر مشتمل ہوتے ہیں جو کنٹرول کے بہاؤ کو بہتر بناتے ہیں۔ ورک فلو یہ بھی ممکن بناتے ہیں کہ **کئی ایجنٹس کی آرکیسٹریشن** اور **چیک پوائنٹنگ** کے ذریعے ورک فلو کی حالتیں محفوظ کی جائیں۔

ورک فلو کے بنیادی اجزا یہ ہیں:

**ایگزیکیوٹرز**

ایگزیکیوٹرز ان پٹ پیغامات وصول کرتے ہیں، انہیں تفویض کردہ کام انجام دیتے ہیں، اور پھر آؤٹ پٹ پیغام تیار کرتے ہیں۔ اس سے بڑے کام کی تکمیل کی سمت ورک فلو آگے بڑھتا ہے۔ ایگزیکیوٹرز AI ایجنٹ یا حسبِ ضرورت منطق، دونوں میں سے کوئی بھی ہو سکتے ہیں۔

**ایجز**

ورک فلو میں پیغامات کے بہاؤ کی وضاحت کے لیے ایجز استعمال ہوتے ہیں۔ یہ درج ذیل اقسام کے ہو سکتے ہیں:

*براہِ راست ایجز* - ایگزیکیوٹرز کے درمیان سادہ، ایک سے ایک کنکشن:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*مشروط ایجز* - کسی مخصوص شرط کے پورا ہونے کے بعد فعال ہوتے ہیں۔ مثال کے طور پر، اگر ہوٹل کے کمرے دستیاب نہ ہوں تو ایک ایگزیکیوٹر دوسرے اختیارات تجویز کر سکتا ہے۔

*سوئچ کیس ایجز* - متعین شرائط کی بنیاد پر پیغامات کو مختلف ایگزیکیوٹرز کی طرف بھیجتے ہیں۔ مثال کے طور پر، اگر سفر کرنے والے صارف کو ترجیحی رسائی حاصل ہو تو اس کے کام کسی دوسرے ورک فلو کے ذریعے سنبھالے جائیں گے۔

*فین آؤٹ ایجز* - ایک پیغام متعدد اہداف کو بھیجتے ہیں۔

*فین اِن ایجز* - مختلف ایگزیکیوٹرز سے متعدد پیغامات جمع کر کے ایک ہدف کو بھیجتے ہیں۔

**ایونٹس**

چیک کریں `event.type` ہر `WorkflowEvent` پر تاکہ معلوم ہو کہ کیا ہوا:

- `started` - ورک فلو کا اجرا شروع ہوتا ہے
- `output` - ورک فلو ایک آؤٹ پٹ تیار کرتا ہے `event.data`
- `failed` - ورک فلو خرابی کے ساتھ ختم ہوتا ہے
- `executor_invoked` - ایک ایگزیکیوٹر پراسیسنگ شروع کرتا ہے
- `executor_completed` - ایک ایگزیکیوٹر پراسیسنگ مکمل کرتا ہے
- `request_info` - ایک ایگزیکیوٹر ان پٹ طلب کرتا ہے۔ جواب بھیجنے کے لیے استعمال کریں `event.request_id` ۔

## MAF کے جدید پیٹرنز

اوپر کے حصوں میں Microsoft Agent Framework کے اہم تصورات بیان کیے گئے ہیں۔ زیادہ پیچیدہ ایجنٹس بناتے وقت، ان جدید پیٹرنز پر غور کریں:

- **مڈل ویئر کی ترکیب**: متعدد مڈل ویئر ہینڈلرز کو زنجیر میں جوڑیں (لاگنگ، توثیق، شرح کی حد بندی) فنکشن اور چیٹ مڈل ویئر کے ذریعے ایجنٹ کے رویے پر باریک بینی سے کنٹرول حاصل کریں۔
- **ورک فلو چیک پوائنٹنگ**: طویل عرصے تک چلنے والے ایجنٹ پراسیسز کو محفوظ اور دوبارہ شروع کرنے کے لیے ورک فلو ایونٹس اور سیریلائزیشن استعمال کریں۔
- **متحرک ٹول کا انتخاب**: RAG کو ٹول کی وضاحتوں کے ساتھ MAF کی ٹول رجسٹریشن میں ملا کر، ہر سوال کے لیے صرف متعلقہ ٹولز پیش کریں۔
- **کئی ایجنٹس کے درمیان ذمہ داری کی منتقلی**: خصوصی ایجنٹس کے درمیان ذمہ داری کی منتقلی کی آرکیسٹریشن کے لیے ورک فلو ایجز اور مشروط روٹنگ استعمال کریں۔

## LangChain کی میزبانی / Microsoft Foundry پر LangGraph ایجنٹس

Microsoft Agent Framework **فریم ورک کے ساتھ باہمی طور پر کام کرنے والا** ہے — آپ صرف MAF کے ساتھ لکھے گئے ایجنٹس تک محدود نہیں ہیں۔ اگر آپ کے پاس پہلے سے **LangChain** یا **LangGraph** کے ساتھ بنایا گیا کوئی ایجنٹ ہے، تو آپ اسے **Microsoft Foundry کے ہوسٹ کردہ ایجنٹ** کے طور پر چلا سکتے ہیں، تاکہ Foundry آپ کے لیے رن ٹائم، سیشنز، اسکیلنگ، شناخت اور پروٹوکول اینڈپوائنٹس کا انتظام کرے، جبکہ آپ کے ایجنٹ کی منطق LangGraph میں برقرار رہے۔

یہ کام `langchain_azure_ai.agents.hosting` پیکیج کے ذریعے کیا جاتا ہے، جو ایک مرتب کردہ LangGraph گراف کو انہی پروٹوکولز پر فراہم کرتا ہے جنہیں Foundry کے ہوسٹ کردہ ایجنٹس استعمال کرتے ہیں۔

**1. ہوسٹنگ ایکسٹرا انسٹال کریں:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` ایکسٹرا، Foundry کے پروٹوکول کی لائبریریاں انسٹال کرتا ہے: `azure-ai-agentserver-responses` (OpenAI سے مطابقت رکھنے والا `/responses` اینڈپوائنٹ) اور `azure-ai-agentserver-invocations` (عمومی `/invocations` اینڈپوائنٹ)۔

**2. ہوسٹنگ پروٹوکول منتخب کریں:**

| پروٹوکول | ہوسٹ کلاس | اینڈپوائنٹ | کب استعمال کریں |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | جب آپ کو OpenAI سے مطابقت رکھنے والی چیٹ، اسٹریمنگ، جوابات کی ہسٹری اور گفتگو کو منسلک رکھنے کی سہولت درکار ہو — گفتگو پر مبنی ایجنٹس کے لیے تجویز کردہ ڈیفالٹ۔ |
| **Invocations** | `InvocationsHostServer` | `/invocations` | جب آپ کو حسبِ ضرورت JSON ساخت، ویب ہُک طرز کا اینڈپوائنٹ، یا غیر گفتگوئی پروسیسنگ درکار ہو۔ |

چونکہ **Foundry میں ایجنٹ طرز کی ڈیولپمنٹ کے لیے Responses API بنیادی API ہے**، اس لیے زیادہ تر ایجنٹس کے لیے `ResponsesHostServer` سے آغاز کریں۔

**3. ماحول کے متغیرات ترتیب دیں** (تصدیق کے لیے پہلے `az login` تاکہ `DefaultAzureCredential` تصدیق کر سکے):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

بعد میں جب ایجنٹ Foundry میں ہوسٹ کردہ ایجنٹ کے طور پر چلے گا، تو پلیٹ فارم خودکار طور پر `FOUNDRY_PROJECT_ENDPOINT` فراہم کرے گا۔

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

اسے `python main.py` کے ساتھ مقامی طور پر چلائیں، پھر `http://localhost:8088/responses` کو Responses کی درخواست بھیجیں۔

**اہم رویے:**

- **گفتگوئیں**: کلائنٹس `previous_response_id` یا `conversation` ID فراہم کرکے گفتگو جاری رکھتے ہیں۔ اگر آپ کا گراف LangGraph چیک پوائنٹر کے ساتھ مرتب کیا گیا ہو، تو Foundry گفتگو کی حالت کو چیک پوائنٹ سے منسلک کرتا ہے (پروڈکشن میں پائیدار چیک پوائنٹر استعمال کریں؛ مقامی جانچ کے لیے `MemorySaver` کافی ہے)۔
- **انسان کی شمولیت والا عمل**: اگر آپ کا گراف LangGraph `interrupt()` استعمال کرتا ہے، تو `ResponsesHostServer` زیرِ التوا انٹرپٹ کو Responses کے `function_call` / `mcp_approval_request` آئٹم کے طور پر دکھاتا ہے، اور کلائنٹس اس سے مماثل `function_call_output` / `mcp_approval_response` کے ساتھ عمل جاری رکھتے ہیں۔
- **Foundry پر تعینات کریں**: یہ مقامی `ResponsesHostServer` مثال بذاتِ خود Foundry کی تعیناتی کا ٹیمپلیٹ نہیں ہے۔ حقیقی تعیناتی کے لیے موجودہ [ہوسٹ کردہ ایجنٹ کی فوری شروعات](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) کی ہدایات پر عمل کریں، اس کا LangChain/LangGraph راستہ منتخب کریں، اور برقرار رکھے گئے [Foundry کے ہوسٹ کردہ ایجنٹ کے نمونے](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) کو استعمال کریں۔ تعیناتی کے لیے **Foundry Project Manager** کا کردار اور پروجیکٹ سے متعلق اضافی شرائط درکار ہیں؛ وسائل فراہم کرنے سے پہلے ٹیمپلیٹ کا جائزہ لیں۔

اس مثال کا قابلِ عمل مقامی ورژن [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) میں موجود ہے۔ LangGraph ہوسٹنگ کی مکمل مرحلہ وار رہنمائی، بشمول Invocations پروٹوکول، حسبِ ضرورت درخواست کے اسکیما اور مسائل کے حل کے لیے، [LangGraph ایجنٹس کو Foundry کے ہوسٹ کردہ ایجنٹس کے طور پر ہوسٹ کریں](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) دیکھیں۔

## کوڈ کے نمونے 

Microsoft Agent Framework کے کوڈ کے نمونے اس ریپوزٹری میں `xx-python-agent-framework` اور `xx-dotnet-agent-framework` فائلوں کے تحت مل سکتے ہیں۔

## Microsoft Agent Framework کے بارے میں مزید سوالات ہیں؟

دیگر سیکھنے والوں سے ملنے، دفتری اوقات میں شرکت کرنے اور اپنے AI ایجنٹس سے متعلق سوالات کے جوابات حاصل کرنے کے لیے [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) میں شامل ہوں۔
## پچھلا سبق

[AI ایجنٹس کے لیے میموری](../13-agent-memory/README.md)

## اگلا سبق

[کمپیوٹر استعمال کرنے والے ایجنٹس (CUA) بنانا](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->