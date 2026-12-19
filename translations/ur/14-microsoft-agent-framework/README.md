# Microsoft Agent Framework کا جائزہ

![Agent Framework](../../../translated_images/ur/lesson-14-thumbnail.90df0065b9d234ee.webp)

### تعارف

اس سبق میں یہ موضوعات شامل ہوں گے:

- Microsoft Agent Framework کی تفہیم: اہم خصوصیات اور فوائد  
- Microsoft Agent Framework کے اہم تصورات کا جائزہ
- جدید MAF پیٹرنز: ورک فلو، مڈل ویئر، اور میموری

## سیکھنے کے اہداف

یہ سبق مکمل کرنے کے بعد، آپ جان سکیں گے کہ:

- Microsoft Agent Framework استعمال کرتے ہوئے پروڈکشن کے لیے تیار AI ایجنٹس کیسے بنائے جاتے ہیں
- اپنے ایجنٹک استعمال کے معاملات میں Microsoft Agent Framework کی بنیادی خصوصیات کیسے لاگو کی جاتی ہیں
- ورک فلو، مڈل ویئر، اور مشاہدہ پذیری سمیت جدید پیٹرنز کیسے استعمال کیے جاتے ہیں

## کوڈ کے نمونے 

کے کوڈ کے نمونے [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) اس ذخیرے میں یہاں دستیاب ہیں: `xx-python-agent-framework` اور `xx-dotnet-agent-framework` فائلیں۔

## Microsoft Agent Framework کو سمجھنا

![فریم ورک کا تعارف](../../../translated_images/ur/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI ایجنٹس بنانے کے لیے Microsoft کا متحدہ فریم ورک ہے۔ یہ پروڈکشن اور تحقیقی ماحول، دونوں میں نظر آنے والے ایجنٹک استعمال کے مختلف معاملات سے نمٹنے کی لچک فراہم کرتا ہے، جن میں شامل ہیں:

- **ترتیبی ایجنٹ آرکیسٹریشن** ایسے حالات میں جہاں مرحلہ وار ورک فلو درکار ہوں۔
- **متوازی آرکیسٹریشن** ایسے حالات میں جہاں ایجنٹس کو بیک وقت کام مکمل کرنے ہوں۔
- **گروپ چیٹ آرکیسٹریشن** ایسے حالات میں جہاں ایجنٹس کسی ایک کام پر مل کر تعاون کر سکیں۔
- **ہینڈ آف آرکیسٹریشن** ایسے حالات میں جہاں ذیلی کام مکمل ہونے کے ساتھ ایجنٹس کام ایک دوسرے کے حوالے کریں۔
- **میگنیٹک آرکیسٹریشن** ایسے حالات میں جہاں ایک مینیجر ایجنٹ کاموں کی فہرست بنائے اور اس میں ترمیم کرے، اور کام مکمل کرنے کے لیے ذیلی ایجنٹس کے درمیان ہم آہنگی پیدا کرے۔

پروڈکشن میں AI ایجنٹس فراہم کرنے کے لیے، MAF میں یہ خصوصیات بھی شامل ہیں:

- **مشاہدہ پذیری** OpenTelemetry کے ذریعے، جہاں AI ایجنٹ کی ہر کارروائی—بشمول ٹول کی طلبی، آرکیسٹریشن کے مراحل، استدلال کے بہاؤ، اور Microsoft Foundry ڈیش بورڈز کے ذریعے کارکردگی کی نگرانی—دیکھی جا سکتی ہے۔
- **سکیورٹی** ایجنٹس کو Microsoft Foundry پر مقامی طور پر ہوسٹ کرنے کے ذریعے، جس میں کردار پر مبنی رسائی، نجی ڈیٹا کی حفاظت، اور مواد کی اندرونی حفاظتی جانچ جیسے سکیورٹی کنٹرول شامل ہیں۔
- **پائیداری** چونکہ ایجنٹ تھریڈز اور ورک فلو رک سکتے ہیں، دوبارہ شروع ہو سکتے ہیں اور خرابیوں سے بحال ہو سکتے ہیں، جس سے طویل دورانیے کے عمل ممکن ہوتے ہیں۔
- **کنٹرول** چونکہ انسانی مداخلت والے ورک فلو معاون ہیں، جن میں کاموں پر انسانی منظوری درکار ہونے کا نشان لگایا جا سکتا ہے۔

Microsoft Agent Framework کی توجہ باہمی عمل پذیری پر بھی ہے، جس کے لیے یہ:

- **کلاؤڈ سے غیر وابستہ ہے** - ایجنٹس کنٹینرز، مقامی سرورز، اور متعدد مختلف کلاؤڈز پر چل سکتے ہیں۔
- **فراہم کنندہ سے غیر وابستہ ہے** - ایجنٹس آپ کے پسندیدہ SDK کے ذریعے بنائے جا سکتے ہیں، بشمول Azure OpenAI اور OpenAI۔
- **کھلے معیارات کو یکجا کرتا ہے** - ایجنٹس Agent-to-Agent جیسے پروٹوکول استعمال کر سکتے ہیں(A2A) اور Model Context Protocol (MCP) کے ذریعے دوسرے ایجنٹس اور ٹولز کو تلاش کرنے اور استعمال کرنے کے لیے۔
- **پلگ اِنز اور کنیکٹرز** - Microsoft Fabric، SharePoint، Pinecone اور Qdrant جیسی ڈیٹا اور میموری سروسز سے کنکشن قائم کیے جا سکتے ہیں۔

آئیے دیکھتے ہیں کہ Microsoft Agent Framework کے چند بنیادی تصورات میں یہ خصوصیات کیسے لاگو ہوتی ہیں۔

اپنا Microsoft Agent Framework کوڈ مقامی طور پر چلائیں، اسے Microsoft Foundry پر ہوسٹ کردہ ایجنٹ کے طور پر تعینات کریں، یا اسے Foundry کے پرامپٹ ایجنٹ سے منسلک کریں۔ پرامپٹ ایجنٹ استعمال کرنے کا مطلب ہے کہ Foundry اس ایجنٹ کی آرکیسٹریشن چلاتا ہے؛ ہوسٹ کردہ ایجنٹ کی تعیناتی کا مطلب ہے کہ آرکیسٹریشن آپ کا کوڈ سنبھالتا ہے، جبکہ Foundry ہوسٹنگ کا انتظام کرتا ہے۔ جائزہ لیں [سبق 02 میں Microsoft ایجنٹ کی اقسام کا ایک نظر میں جائزہ](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) تاکہ اپنے فریم ورک کے انتخاب کو رن ٹائم اور ہوسٹنگ کے انتخاب سے الگ رکھ سکیں۔

## Microsoft Agent Framework کے اہم تصورات

### ایجنٹس

![Agent Framework](../../../translated_images/ur/agent-components.410a06daf87b4fef.webp)

**ایجنٹس بنانا**

ایجنٹ بنانے کے لیے انفرنس سروس متعین کریں (LLM فراہم کنندہ)، ایک
AI ایجنٹ کے لیے ہدایات کا مجموعہ، اور ایک مختص کردہ `name`.
کورس کی انحصاریاں انسٹال کریں اور اپنا Microsoft Foundry پروجیکٹ ترتیب دیں
کا استعمال کرتے ہوئے [کورس کی سیٹ اپ گائیڈ](../00-course-setup/README.md) چلانے سے پہلے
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

ایک خودمختار Azure OpenAI اینڈپوائنٹ کے لیے، دیکھیں [سبق 2 کا Azure OpenAI نمونہ](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework میں دو OpenAI کلائنٹس بھی شامل ہیں۔ ان میں فرق اس بات کا ہے کہ وہ کون سی
API استعمال کرتے ہیں:

• **`OpenAIChatClient`**: Responses API استعمال کرتا ہے، جو جدید تر API ہے اور اس کورس میں ایجنٹس اور ٹولز کے لیے استعمال ہوتی ہے۔

• **`OpenAIChatCompletionClient`**: Chat Completions API استعمال کرتا ہے، جو پرانی "پیغامات بھیجیں، جواب میں پیغام پائیں" API ہے اور اب بھی بہت سی موجودہ ایپس میں استعمال ہوتی ہے۔

اس کورس میں، دونوں کلائنٹس Microsoft Foundry میں ماڈل ڈیپلائمنٹ سے منسلک ہوتے ہیں۔ آپ انہیں یہ قدریں دیتے ہیں:
انہیں `azure_endpoint` اور `credential`، استعمال کرتے ہوئے `AZURE_OPENAI_ENDPOINT` اور
`AZURE_OPENAI_DEPLOYMENT` کی قدریں [کورس کی سیٹ اپ گائیڈ](../00-course-setup/README.md):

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

اگر آپ کو یقین نہ ہو کہ کون سا منتخب کریں، تو `OpenAIChatClient`منتخب کریں۔ `model` قدر آپ کے Foundry ڈیپلائمنٹ کا
نام ہے، اس لیے یہ اس کے مطابق ہوتا ہے
[Foundry ماڈل کی ریٹائرمنٹ کے شیڈول](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
نہ کہ OpenAI کے شیڈول کے۔

OpenAI سے مطابقت رکھنے والے Chat Completions اینڈپوائنٹ کے لیے، اس کا بنیادی URL اور ماڈل متعین کریں۔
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

مکمل جواب حاصل کرنے کے لیے استعمال کریں `agent.run()` ۔ اپ ڈیٹس موصول ہوتے ہی حاصل کرنے کے لیے،
پر اعادہ کریں `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ہر ایجنٹ رَن میں پیرامیٹرز حسب ضرورت بنانے کے اختیارات بھی ہو سکتے ہیں، مثلاً `max_tokens` جو ایجنٹ استعمال کرتا ہے، `tools` وہ ایجنٹ جنہیں کال کر سکتا ہے، اور حتیٰ کہ خود `model` جو ایجنٹ کے لیے استعمال ہوتا ہے۔

یہ ان صورتوں میں مفید ہے جب صارف کا کام مکمل کرنے کے لیے مخصوص ماڈلز یا ٹولز درکار ہوں۔

**ٹولز**

ایجنٹ کی تعریف کرتے وقت بھی ٹولز متعین کیے جا سکتے ہیں:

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

استعمال کریں `agent.create_session()` اور ہر رَن میں وہی سیشن دیں تاکہ
بات چیت کی حالت مختلف ادوار میں برقرار رہے۔ سیشن کے بغیر رَن سیاق و سباق کا اشتراک نہیں کرتا
کسی بعد کے رَن کے ساتھ۔

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

اس کے بعد آپ سیشن کو بعد میں استعمال کے لیے محفوظ کرنے کی خاطر سیریلائز کر سکتے ہیں:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**ایجنٹ مڈل ویئر**

ایجنٹس صارف کے کام مکمل کرنے کے لیے ٹولز اور LLMs سے تعامل کرتے ہیں۔ بعض حالات میں، ہم ان تعاملات کے درمیان کارروائی کرنا یا ان کا سراغ رکھنا چاہتے ہیں۔ ایجنٹ مڈل ویئر ہمیں یہ کام کرنے کے قابل بناتا ہے، مثلاً:

*فنکشن مڈل ویئر*

یہ مڈل ویئر ایجنٹ اور اس فنکشن کے درمیان کارروائی کرنے کی سہولت دیتا ہے/ٹول جسے وہ کال کرنے والا ہے۔ اس کا ایک استعمال یہ ہو سکتا ہے کہ آپ فنکشن کال کی لاگنگ کرنا چاہیں۔

نیچے دیے گئے کوڈ میں `next` متعین کرتا ہے کہ اگلا مڈل ویئر چلایا جائے یا اصل فنکشن۔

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

یہ مڈل ویئر ایجنٹ اور LLM کو بھیجی جانے والی درخواستوں کے درمیان کارروائی کرنے یا لاگ درج کرنے کی سہولت دیتا ہے۔

اس میں اہم معلومات شامل ہوتی ہیں، مثلاً `messages` جو AI سروس کو بھیجی جا رہی ہیں۔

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

میں [ایجنٹ میموری کا سبق](../13-agent-memory/README.md)آپ نے دیکھا کہ میموری کیوں اہم ہے:
یہ ایجنٹ کو آپ کی بتائی ہوئی باتیں یاد رکھنے دیتی ہے، تاکہ آپ کو انہیں بار بار دہرانا نہ پڑے۔
Microsoft Agent Framework میموری کے لیے تین بنیادی اجزا فراہم کرتا ہے، اور ہر ایک
پچھلے جز پر قائم ہوتا ہے۔ آپ کو تینوں ایک ساتھ درکار نہیں۔ سیشنز سے شروع کریں اور
جب آپ کے ایجنٹ کو ضرورت ہو تو باقی اجزا شامل کریں۔

*سیشنز کے ساتھ قلیل مدتی میموری*

ایک **سیشن** ایک گفتگو کی تاریخ محفوظ رکھتا ہے۔ اسے ایک ایسی نوٹ بک سمجھیں جسے ایجنٹ
بات کرتے ہوئے اپنے پاس رکھتا ہے۔ آپ اوپر ایجنٹ سیشنز کے حصے میں سیشنز سے واقف ہو چکے ہیں:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

اس کے لیے کچھ اضافی ترتیب دینے کی ضرورت نہیں۔ Agent Framework سیشن میں پیغامات آپ کے لیے محفوظ رکھتا ہے،
ایک بلٹ اِن **تاریخ فراہم کنندہ** (یعنی ایسا جزو جو پیغامات لوڈ اور محفوظ کرتا ہے،)
جسے `InMemoryHistoryProvider`کہتے ہیں۔ یہ نوٹ بک صرف اس وقت تک رہتی ہے جب تک آپ کا پروگرام چلتا ہے۔

*گفتگو کو بعد کے لیے محفوظ کرنا*

اپنی ایپ دوبارہ شروع ہونے کے بعد گفتگو جاری رکھنے کے لیے، سیشن محفوظ کریں اور اسے دوبارہ لوڈ کریں۔
`to_dict()` سیشن کو، اس کی تاریخ سمیت، سادہ ڈیٹا میں بدلتا ہے جسے آپ JSON کے طور پر محفوظ کر سکتے ہیں:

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

ایجنٹ "لزبن" کا جواب دے سکتا ہے کیونکہ بحال کیے گئے سیشن میں پہلے کے پیغامات اب بھی موجود ہیں۔
حقیقی ایپ میں عموماً ہر صارف کا ایک محفوظ کردہ سیشن ڈیٹا بیس میں رکھا جائے گا،
مقامی فائل میں نہیں۔

*سیاق و سباق فراہم کنندگان کے ساتھ طویل مدتی میموری*

کبھی کبھی ایجنٹ کو کوئی حقیقت مختلف *الگ الگ* گفتگوؤں میں یاد رکھنی چاہیے، مثلاً کسی
مسافر کی پسندیدہ نشست۔ ایک **سیاق و سباق فراہم کنندہ** یہ کام کرتا ہے۔ یہ ایک چھوٹی سی کلاس ہے جس میں
دو ہُکس ہوتے ہیں جنہیں Agent Framework ہر رَن پر کال کرتا ہے:

• **`before_run`**: ماڈل کو کال کرنے سے پہلے چلتا ہے۔ اسے وہ بات شامل کرنے کے لیے استعمال کریں جو ایجنٹ کو یاد رکھنی چاہیے، مثلاً "یہ مسافر کھڑکی والی نشست پسند کرتا ہے"۔

• **`after_run`**: ماڈل کے جواب کے بعد چلتا ہے۔ اسے ایسی نئی باتیں تلاش کرنے کے لیے استعمال کریں جنہیں محفوظ رکھنا مفید ہو۔

یہاں ایک چھوٹا سا فراہم کنندہ ہے جو ایک قسم کی ترجیح یاد رکھتا ہے:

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

اسے استعمال کرنے کے لیے، فراہم کنندہ کو دیں `as_agent()` اسی `client` کے ساتھ جسے آپ نے اس سبق کے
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

دوسرا رَن ایک نیا سیشن شروع کرتا ہے، اس لیے اسے پہلی گفتگو نظر نہیں آ سکتی۔ پھر بھی
ایجنٹ کھڑکی والی نشست تجویز کرتا ہے، کیونکہ `before_run` نے محفوظ کردہ ترجیح
اس کی ہدایات میں شامل کر دی۔ سیشنز پہلے کی طرح کام کرتے رہتے ہیں: Agent Framework اپنا
بلٹ اِن تاریخ فراہم کنندہ خودکار طور پر شامل کرتا ہے، الا یہ کہ آپ اپنا فراہم کنندہ دیں۔

اس مثال میں ہر صارف کی ترجیحات میموری میں رکھی جاتی ہیں، جو سیکھنے کے لیے ٹھیک ہے۔
حقیقی ایپ میں آپ انہیں فی صارف ڈیٹا بیس میں محفوظ کریں گے۔ پہلے سے تیار میموری سروسز بھی
اسی طرح منسلک ہوتی ہیں۔ مثال کے طور پر، اختیاری `agent-framework-mem0` پیکیج (ایک پری ریلیز
تحریر کے وقت) فراہم کرتا ہے `Mem0ContextProvider`، جو میموریز کو اس میں محفوظ کرتا ہے
[Mem0](../13-agent-memory/README.md#mem0).

**ایجنٹ کی مشاہدہ پذیری**

قابلِ اعتماد اور قابلِ دیکھ بھال ایجنٹک نظام بنانے کے لیے مشاہدہ پذیری اہم ہے۔ بہتر مشاہدہ پذیری کے لیے MAF، ٹریسنگ اور میٹرکس فراہم کرنے کی غرض سے OpenTelemetry کے ساتھ مربوط ہوتا ہے۔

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

ورک فلو مختلف اجزا سے بنتے ہیں جو کنٹرول کے بہاؤ کو بہتر بناتے ہیں۔ ورک فلو یہ بھی ممکن بناتے ہیں کہ **کثیر ایجنٹ آرکیسٹریشن** اور **چیک پوائنٹنگ** کے ذریعے ورک فلو کی حالتیں محفوظ کی جائیں۔

ورک فلو کے بنیادی اجزا یہ ہیں:

**ایگزیکیوٹرز**

ایگزیکیوٹرز اِن پٹ پیغامات وصول کرتے ہیں، انہیں سونپے گئے کام انجام دیتے ہیں، اور پھر ایک آؤٹ پٹ پیغام تیار کرتے ہیں۔ اس طرح ورک فلو بڑے کام کی تکمیل کی جانب آگے بڑھتا ہے۔ ایگزیکیوٹرز AI ایجنٹ یا حسبِ ضرورت منطق ہو سکتے ہیں۔

**ایجز**

ورک فلو میں پیغامات کے بہاؤ کی وضاحت کے لیے ایجز استعمال ہوتے ہیں۔ یہ کئی اقسام کے ہو سکتے ہیں:

*براہِ راست ایجز* - ایگزیکیوٹرز کے درمیان سادہ، ایک سے ایک کنکشنز:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*مشروط ایجز* - کسی مخصوص شرط کے پورا ہونے کے بعد فعال ہوتے ہیں۔ مثال کے طور پر، اگر ہوٹل کے کمرے دستیاب نہ ہوں تو ایک ایگزیکیوٹر دوسرے اختیارات تجویز کر سکتا ہے۔

*سوئچ کیس ایجز* - طے شدہ شرائط کی بنیاد پر پیغامات کو مختلف ایگزیکیوٹرز تک پہنچاتے ہیں۔ مثال کے طور پر، اگر کسی مسافر صارف کو ترجیحی رسائی حاصل ہو تو اس کے کام کسی دوسرے ورک فلو کے ذریعے سنبھالے جائیں۔

*فین آؤٹ ایجز* - ایک پیغام متعدد اہداف کو بھیجتے ہیں۔

*فین اِن ایجز* - مختلف ایگزیکیوٹرز سے متعدد پیغامات جمع کرکے ایک ہدف کو بھیجتے ہیں۔

**ایونٹس**

ورک فلو کی بہتر مشاہدہ پذیری کے لیے، MAF عمل درآمد کے دوران یہ بلٹ اِن ایونٹس فراہم کرتا ہے:

- `WorkflowStartedEvent`  - ورک فلو کا عمل درآمد شروع ہوتا ہے
- `WorkflowOutputEvent` - ورک فلو آؤٹ پٹ تیار کرتا ہے
- `WorkflowErrorEvent` - ورک فلو میں خرابی پیش آتی ہے
- `ExecutorInvokeEvent`  - ایگزیکیوٹر کارروائی شروع کرتا ہے
- `ExecutorCompleteEvent`  - ایگزیکیوٹر کارروائی مکمل کرتا ہے
- `RequestInfoEvent` - ایک درخواست جاری کی جاتی ہے

## جدید MAF پیٹرنز

اوپر کے حصوں میں Microsoft Agent Framework کے اہم تصورات کا احاطہ کیا گیا ہے۔ زیادہ پیچیدہ ایجنٹس بناتے وقت، ان جدید پیٹرنز پر غور کریں:

- **مڈل ویئر کی ترکیب**: متعدد مڈل ویئر ہینڈلرز کو سلسلہ وار جوڑیں (لاگنگ، توثیق، شرح کی حد بندی) ایجنٹ کے رویے پر باریک بینی سے کنٹرول کے لیے فنکشن اور چیٹ مڈل ویئر استعمال کریں۔
- **ورک فلو چیک پوائنٹنگ**: طویل دورانیے کے ایجنٹ عمل کو محفوظ کرنے اور دوبارہ شروع کرنے کے لیے ورک فلو ایونٹس اور سیریلائزیشن استعمال کریں۔
- **متحرک ٹول انتخاب**: ہر سوال کے لیے صرف متعلقہ ٹولز پیش کرنے کی خاطر ٹول کی تفصیلات پر RAG کو MAF کی ٹول رجسٹریشن کے ساتھ یکجا کریں۔
- **کثیر ایجنٹ ہینڈ آف**: خصوصی ایجنٹس کے درمیان ہینڈ آف کو منظم کرنے کے لیے ورک فلو ایجز اور مشروط روٹنگ استعمال کریں۔

## LangChain ایجنٹس کی ہوسٹنگ / Microsoft Foundry پر LangGraph ایجنٹس

Microsoft Agent Framework ایسا ہے جو **فریم ورکس کے درمیان باہمی طور پر قابلِ تعامل** — آپ صرف MAF کے ساتھ لکھے گئے ایجنٹس تک محدود نہیں ہیں۔ اگر آپ نے پہلے ہی کوئی ایجنٹ بنایا ہے **LangChain** یا **LangGraph**, تو آپ اسے بطور **Microsoft Foundry hosted agent** چلا سکتے ہیں، تاکہ Foundry آپ کے لیے رن ٹائم، سیشنز، اسکیلنگ، شناخت اور پروٹوکول اینڈ پوائنٹس کا انتظام کرے، جبکہ آپ کے ایجنٹ کی منطق LangGraph میں برقرار رہے۔

یہ کام `langchain_azure_ai.agents.hosting` پیکیج کے ذریعے ہوتا ہے، جو ایک compiled LangGraph گراف کو انہی پروٹوکولز پر دستیاب کرتا ہے جنہیں Foundry کے hosted agents استعمال کرتے ہیں۔

**1. ہوسٹنگ کے لیے اضافی پیکیج انسٹال کریں:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

یہ `hosting` اضافی پیکیج Foundry کی پروٹوکول لائبریریاں انسٹال کرتا ہے: `azure-ai-agentserver-responses` (OpenAI سے مطابقت رکھنے والا `/responses` اینڈ پوائنٹ) اور `azure-ai-agentserver-invocations` (عمومی `/invocations` اینڈ پوائنٹ).

**2. ہوسٹنگ پروٹوکول منتخب کریں:**

| پروٹوکول | ہوسٹ کلاس | اینڈ پوائنٹ | استعمال کریں جب |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | آپ کو OpenAI سے مطابقت رکھنے والی چیٹ، اسٹریمنگ، جوابات کی سرگزشت اور گفتگو کو آگے بڑھانے کی سہولت درکار ہو — گفتگو پر مبنی ایجنٹس کے لیے تجویز کردہ طے شدہ انتخاب۔ |
| **Invocations** | `InvocationsHostServer` | `/invocations` | آپ کو حسبِ ضرورت JSON ساخت، webhook طرز کے اینڈ پوائنٹ یا غیر گفتگویی پروسیسنگ درکار ہو۔ |

چونکہ **Foundry میں ایجنٹ طرز کی تیاری کے لیے بنیادی API، Responses API ہے**, اس لیے زیادہ تر ایجنٹس کے لیے `ResponsesHostServer` سے آغاز کریں۔

**3. ماحول کے متغیرات ترتیب دیں** (`az login` پہلے `DefaultAzureCredential` تاکہ تصدیق ہو سکے):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

جب ایجنٹ بعد میں Foundry میں hosted agent کے طور پر چلے گا، تو پلیٹ فارم خودکار طور پر `FOUNDRY_PROJECT_ENDPOINT` داخل کرے گا۔

**4. Responses پروٹوکول کے ذریعے LangGraph ایجنٹ دستیاب کریں:**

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

اسے مقامی طور پر چلائیں `python main.py`، پھر ایک Responses درخواست بھیجیں `http://localhost:8088/responses`.

**اہم رویّے:**

- **گفتگوئیں**: کلائنٹس یہ فراہم کرکے گفتگو جاری رکھتے ہیں `previous_response_id` یا `conversation` ID۔ اگر آپ کا گراف LangGraph checkpointer کے ساتھ مرتب کیا گیا ہے، تو Foundry گفتگو کی حالت کو checkpoint سے منسلک کرتا ہے (پروڈکشن میں پائیدار checkpointer استعمال کریں؛ `MemorySaver` مقامی جانچ کے لیے کافی ہے).
- **انسانی مداخلت**: اگر آپ کا گراف LangGraph استعمال کرتا ہے `interrupt()`, `ResponsesHostServer` زیرِ التوا interrupt کو Responses کے ایک `function_call` / `mcp_approval_request` آئٹم کے طور پر ظاہر کرتا ہے، اور کلائنٹس اس سے مطابقت رکھنے والا فراہم کرکے دوبارہ شروع کرتے ہیں `function_call_output` / `mcp_approval_response`.
- **Foundry پر تعینات کریں**: یہ مقامی `ResponsesHostServer` مثال بذاتِ خود Foundry پر تعیناتی کا ٹیمپلیٹ نہیں ہے۔ حقیقی تعیناتی کے لیے، موجودہ [hosted-agent فوری آغاز گائیڈ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)منتخب کریں، اس کا LangChain/LangGraph راستہ اختیار کریں اور برقرار رکھا جانے والا [Foundry hosted-agent نمونہ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)استعمال کریں۔ تعیناتی کے لیے **Foundry Project Manager** کا کردار اور پروجیکٹ کی اضافی شرائط درکار ہیں؛ وسائل فراہم کرنے سے پہلے ٹیمپلیٹ کا جائزہ لیں۔

اس مثال کا قابلِ عمل مقامی ورژن یہاں موجود ہے: [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)۔ Invocations پروٹوکول، حسبِ ضرورت درخواست اسکیماؤں اور مسائل کے حل سمیت، LangGraph ہوسٹنگ کی مکمل رہنمائی کے لیے دیکھیں [LangGraph ایجنٹس کو Foundry کے hosted agents کے طور پر ہوسٹ کریں](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## کوڈ کے نمونے 

Microsoft Agent Framework کے کوڈ نمونے اس ریپوزٹری میں یہاں مل سکتے ہیں: `xx-python-agent-framework` اور `xx-dotnet-agent-framework` فائلیں۔

## Microsoft Agent Framework کے بارے میں مزید سوالات ہیں؟

شامل ہوں [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) تاکہ دوسرے سیکھنے والوں سے ملیں، دفتری اوقات میں شرکت کریں اور اپنے AI ایجنٹس سے متعلق سوالات کے جواب حاصل کریں۔
## پچھلا سبق

[AI ایجنٹس کے لیے یادداشت](../13-agent-memory/README.md)

## اگلا سبق

[کمپیوٹر استعمال کرنے والے ایجنٹس بنانا (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->