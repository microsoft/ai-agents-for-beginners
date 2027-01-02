# ورقة مرجعية سريعة لواجهة Responses API (Python + Azure OpenAI)

> تفترض جميع المقاطع أدناه أن `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` وأن `client` تمت تهيئته بالفعل (راجع إعداد العميل).

## طلب أساسي
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## إعداد العميل — EntraID (موصى به)
```python
import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default"
)

client = OpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## إعداد العميل — مفتاح API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## إعداد العميل غير المتزامن — EntraID
```python
import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import AsyncOpenAI

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default"
)

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## إعداد العميل غير المتزامن — EntraID مع مستأجر محدد صراحةً (متعدد المستأجرين)

عندما يكون مورد Azure OpenAI في **مستأجر مختلف** عن المستأجر الافتراضي، مرّر `tenant_id` صراحةً إلى بيانات الاعتماد. هذا شائع في سيناريوهات التطوير/والاختبار التي يختلف فيها المستأجر الرئيسي للمطوّر عن مستأجر المورد.

```python
import os
from azure.identity.aio import (
    AzureDeveloperCliCredential,
    ChainedTokenCredential,
    ManagedIdentityCredential,
    get_bearer_token_provider,
)
from openai import AsyncOpenAI

# ManagedIdentityCredential for production (Azure Container Apps, App Service, etc.)
managed_identity_cred = ManagedIdentityCredential(
    client_id=os.getenv("AZURE_CLIENT_ID")  # user-assigned managed identity
)
# AzureDeveloperCliCredential for local dev — explicit tenant_id is critical
azd_cred = AzureDeveloperCliCredential(
    tenant_id=os.getenv("AZURE_TENANT_ID"),
    process_timeout=60,
)
# Chain: try managed identity first, fall back to azd CLI
azure_credential = ChainedTokenCredential(managed_identity_cred, azd_cred)

token_provider = get_bearer_token_provider(
    azure_credential, "https://cognitiveservices.azure.com/.default"
)

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## ترحيل العميل غير المتزامن — قبل/بعد

قبل (مهمل):
```python
from openai import AsyncAzureOpenAI

client = AsyncAzureOpenAI(
    api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    azure_ad_token_provider=token_provider,
)

resp = await client.chat.completions.create(
    model="gpt-4.1",
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

بعد:
```python
from openai import AsyncOpenAI

deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)

resp = await client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## الترحيل الكامل المتزامن — قبل/بعد

قبل (قديم — Chat Completions في Azure OpenAI):
```python
from openai import AzureOpenAI
import os

client = AzureOpenAI(
    api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
)

resp = client.chat.completions.create(
    model="gpt-4.1",
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

بعد (Responses API — نقطة نهاية Azure OpenAI v1):
```python
from openai import OpenAI
import os

deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## البث (متزامن)
```python
stream = client.responses.create(
    model=deployment,
    input="Explain streaming in simple terms",
    max_output_tokens=1000,
    stream=True,
)
for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()  # newline at end
```

## البث (غير متزامن)
```python
stream = await client.responses.create(
    model=deployment,
    input="Explain streaming in simple terms",
    max_output_tokens=1000,
    stream=True,
)
async for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()
```

## بث تطبيق الويب — بنية الواجهة الخلفية إلى الواجهة الأمامية

عند ترحيل تطبيق ويب يبث SSE/وJSONL إلى واجهة أمامية، فإن **تنسيق التسلسل في الواجهة الخلفية** يتغير. صمّم مخرجات الواجهة الخلفية الجديدة للحفاظ على أنماط الوصول الحالية للواجهة الأمامية، بحيث لا تحتاج الواجهة الأمامية إلى أي تغييرات.

**قبل** — عادةً ما كانت الواجهة الخلفية لـ Chat Completions تسلسل `choices[0]` كل جزء في dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
قراءة الواجهة الأمامية: `response.delta.content` (مسار متداخل عميق إلى كائن choice).

**بعد** — تصدر الواجهة الخلفية لـ Responses API بنيةً مبسطةً تحافظ على مسار الوصول نفسه للواجهة الأمامية:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
تظل الواجهة الأمامية تقرأ `response.delta.content` — **لا حاجة إلى إجراء تغييرات على الواجهة الأمامية**.

> **الفكرة الأساسية**: تختلف بنية البث في Responses API (`event.type` + `event.delta`) اختلافًا جوهريًا عن Chat Completions (`chunk.choices[0].delta.content`). لكن عقد الواجهة الخلفية إلى الواجهة الأمامية من اختيارك. صمّم مخرجات الواجهة الخلفية لتطابق ما تتوقعه الواجهة الأمامية حاليًا.

## تسلسل أحداث البث

عند `stream: true`، تصدر واجهة API الأحداث بهذا الترتيب:
1. `response.created` — تهيئة كائن الاستجابة
2. `response.in_progress` — بدء التوليد
3. `response.output_item.added` — إنشاء عنصر المخرجات
4. `response.content_part.added` — بدء جزء المحتوى
5. `response.output_text.delta` — أجزاء النص (متعددة، يحتوي كل منها على `delta: string`)
6. `response.output_text.done` — انتهاء توليد النص
7. `response.content_part.done` — انتهاء جزء المحتوى
8. `response.output_item.done` — انتهاء عنصر المخرجات
9. `response.completed` — اكتمال الاستجابة بالكامل

للبث النصي الأساسي، تعامل فقط مع `response.output_text.delta` (لأجزاء النص) و `response.completed` (للانتهاء).

## معالجة أخطاء البث في تطبيقات الويب

عند البث في تطبيق ويب، أَحط التكرار غير المتزامن بـ `try/except` وأرسل الأخطاء بصيغة JSON كي تتمكن الواجهة الأمامية من عرضها بسلاسة (مثل حدود المعدل والإخفاقات المؤقتة):

```python
@stream_with_context
async def response_stream():
    chat_coroutine = client.responses.create(
        model=deployment,
        input=all_messages,
        max_output_tokens=1000,
        stream=True,
        store=False,
    )
    try:
        async for event in await chat_coroutine:
            if event.type == "response.output_text.delta":
                yield json.dumps({"delta": {"content": event.delta}}) + "\n"
            elif event.type == "response.completed":
                yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
    except Exception as e:
        current_app.logger.error(e)
        yield json.dumps({"error": str(e)}) + "\n"
```

> **لماذا يهم ذلك**: تعيد Azure OpenAI `429 Too Many Requests` عند تقييد المعدل. ومن دون `try/except`، يتوقف تدفق الاستجابة بصمت. ومعه، تتلقى الواجهة الأمامية `{"error": "Too Many Requests"}` ويمكنها عرض مطالبة بإعادة المحاولة.

## أنواع أحداث البث (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## تنسيق المحادثة
```python
# The Responses API supports conversation format via input array
response = client.responses.create(
    model=deployment,
    input=[
        {"role": "system", "content": "You are an Azure cloud architect."},
        {"role": "user", "content": "Design a scalable web application architecture."},
    ],
    max_output_tokens=1000,
)
print(response.output_text)
```

## معالجة أخطاء عامل تصفية المحتوى

تغيرت بنية نص الخطأ من Chat Completions إلى Responses API.

قبل (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

بعد (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

الاختلافات الأساسية:
- `innererror` أُزيلت **الطبقة المغلّفة** — أصبحت تفاصيل عامل تصفية المحتوى الآن في المستوى الأعلى من `error.body`.
- `content_filter_result` (مفردة) → `content_filters` (مصفوفة الجمع) تحتوي على `content_filter_results` (جمع) داخل كل إدخال.
- يتضمن كل إدخال في `content_filters` على `blocked`, `source_type`، و `content_filter_results` مع تفاصيل لكل فئة (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

البنية الكاملة لنص خطأ عامل تصفية المحتوى في Responses API:
```json
{
  "message": "The response was filtered...",
  "type": "invalid_request_error",
  "param": "prompt",
  "code": "content_filter",
  "content_filters": [
    {
      "blocked": true,
      "source_type": "prompt",
      "content_filter_results": {
        "jailbreak": { "detected": true, "filtered": true },
        "hate": { "filtered": false, "severity": "safe" },
        "sexual": { "filtered": false, "severity": "safe" },
        "violence": { "filtered": false, "severity": "safe" },
        "self_harm": { "filtered": false, "severity": "safe" }
      }
    }
  ]
}
```

## ترحيل HTTP الخام (requests/httpx)

إذا كان التطبيق يستدعي REST في Azure OpenAI مباشرةً بدلًا من استخدام SDK:

قبل (Chat Completions):
```python
endpoint = f"{azure_endpoint}/openai/deployments/{deployment}/chat/completions?api-version=2024-03-01-preview"
data = {
    "messages": [{"role": "user", "content": query}],
    "model": model_name,
    "temperature": 0,
}
response = requests.post(endpoint, headers=headers, json=data)
message = response.json()["choices"][0]["message"]["content"]
```

بعد (Responses API):
```python
endpoint = f"{azure_endpoint}/openai/v1/responses"
data = {
    "model": deployment,
    "input": [{"role": "user", "content": query}],
    "temperature": 0,
    "max_output_tokens": 1000,
    "store": False,
}
response = requests.post(endpoint, headers=headers, json=data)
output_text = response.json()["output"][0]["content"][0]["text"]
```

> **ملاحظة**: `output_text` خاصية ملائمة في كائن `Response` ضمن Python SDK. لا تحتوي استجابة JSON لـ REST الخام على حقل `output_text` في المستوى الأعلى — فالنص موجود في `output[0].content[0].text`.

## محادثة متعددة الأدوار
```python
# Build a conversation with Responses API
messages = [
    {"role": "system", "content": "You are a helpful coding assistant."},
    {"role": "user", "content": "Write a Python function to calculate factorial"},
]

response = client.responses.create(
    model=deployment,
    input=messages,
    max_output_tokens=400,
)

# Add assistant's response to conversation
messages.append({"role": "assistant", "content": response.output_text})

# Continue the conversation
messages.append({"role": "user", "content": "Now optimize it with memoization"})

response2 = client.responses.create(
    model=deployment,
    input=messages,
    max_output_tokens=400,
)
print(response2.output_text)
```

محادثة متعددة الأدوار ذات محتوى محدد النوع (صريح `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### متعدد الأدوار عبر `previous_response_id` (بديل)

بدلًا من إدارة مصفوفة المحادثة بنفسك، يمكنك ربط الاستجابات
على الخادم باستخدام `previous_response_id`. تخزّن واجهة API كل استجابة و
تضيف الأدوار السابقة تلقائيًا في البداية.

```python
# First turn
response = client.responses.create(
    model=deployment,
    input=[{"role": "user", "content": "Write a Python function to calculate factorial"}],
)
print(response.output_text)

# Subsequent turns — just pass the new user message + previous response ID
response2 = client.responses.create(
    model=deployment,
    input=[{"role": "user", "content": "Now optimize it with memoization"}],
    previous_response_id=response.id,
)
print(response2.output_text)
```

**متى تستخدم أيًّا منهما:**

| النهج | الإيجابيات | السلبيات |
|---|---|---|
| `input` مصفوفة (يدوي) | تحكم كامل في السجل؛ يمكن تقليصه/أو تلخيصه؛ لا حاجة إلى تخزين على الخادم (`store=False`) | مزيد من التعليمات البرمجية؛ عليك إدارة المصفوفة |
| `previous_response_id` | تعليمات برمجية أبسط؛ ربط تلقائي | يتطلب `store=True` (افتراضي)؛ تُخزّن المحادثة على الخادم؛ لا يمكن تعديل السجل بين الأدوار |

> **ملاحظة حول الترحيل:** تدير معظم تطبيقات Chat Completions مصفوفة الرسائل الخاصة بها بالفعل، لذا فإن التحويل إلى `input` مصفوفة هو ترحيل مباشر أكثر بنسبة 1:1. استخدم `previous_response_id` للشفرة الجديدة أو عندما لا تحتاج إلى معالجة سجل المحادثة.

## نماذج الاستدلال من سلسلة O (o1 وo3-mini وo3 وo4-mini)

لنماذج سلسلة O قيود فريدة على المعلمات عند الترحيل إلى Responses API.

### مطابقة المعلمات لنماذج سلسلة O

| Chat Completions (سلسلة O) | Responses API | ملاحظات |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | اضبط القيمة على مرتفع (4096+) — تُحتسب رموز الاستدلال ضمن الحد |
| `reasoning_effort` | `reasoning.effort` | أبقِها كما هي إن وُجدت (منخفض/متوسط/مرتفع) |
| `temperature` | أزِلها أو اضبطها على `1` | لا تقبل نماذج سلسلة O إلا `1` |
| `top_p` | أزِلها | غير مدعوم في نماذج سلسلة O |
| `seed` | أزِلها | غير مدعوم في Responses API |

### نماذج سلسلة O قبل/بعد

قبل (Chat Completions مع نماذج سلسلة O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

بعد (Responses API):
```python
resp = client.responses.create(
    model=deployment,
    input="Solve this step by step: 2x + 5 = 13",
    max_output_tokens=4096,
    reasoning={"effort": "medium"},
    store=False,
)
print(resp.output_text)
```

> **ملاحظة**: قد تخزّن نماذج سلسلة O المخرجات مؤقتًا أثناء الاستدلال قبل إصدار فروق النص. يظل البث يعمل، لكن أول `response.output_text.delta` حدث قد يصل بعد تأخير أطول مما هو عليه مع نماذج GPT.

## الوصول إلى رموز الاستدلال
```python
# Reasoning models use internal reasoning — you can see how many reasoning tokens were used
response = client.responses.create(
    model=deployment,
    input="Explain quantum computing in simple terms",
    max_output_tokens=1000,
)
print(response.output_text)
print(f"Status: {response.status}")
print(f"Reasoning tokens: {response.usage.output_tokens_details.reasoning_tokens}")
print(f"Output tokens: {response.usage.output_tokens}")
```

> **مهم**: استخدم `max_output_tokens=1000` (وليس 50–200) لأخذ عملية الاستدلال الداخلية لنماذج الاستدلال في الحسبان. يستخدم النموذج رموز الاستدلال داخليًا قبل توليد المخرجات النهائية.

## مخرجات منظمة — JSON Schema
```python
resp = client.responses.create(
    model=deployment,
    input="What is the capital of France?",
    max_output_tokens=500,
    text={
        "format": {
            "type": "json_schema",
            "name": "Output",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {"answer": {"type": "string"}},
                "required": ["answer"],
                "additionalProperties": False,
            },
        }
    },
    store=False,
)
import json
data = json.loads(resp.output_text)
print(data["answer"])
```

## استخدام الأدوات

- عرّف الدوال في `tools` باستخدام **التنسيق المسطح لـ Responses API** — `name`, `description`و `parameters` في المستوى الأعلى (وليس متداخلةً تحت `function`).
- عندما يطلب النموذج استدعاء أداة، نفّذها في تطبيقك وأدرج نتيجة الأداة في الطلب التالي باعتبارها عنصرًا `function_call_output` ضمن `input`.
- اجعل المخططات بسيطة؛ تحقّق من صحة المدخلات قبل التنفيذ.
- عند استخدام `strict: true`، يجب إدراج جميع الخصائص في `required` و `additionalProperties: false` إلزامي.

> **⚠️ `pydantic_function_tool()` غير متوافق**: إن `openai.pydantic_function_tool()` المساعد ما زال يُنشئ التنسيق المتداخل القديم لـ Chat Completions (`{"type": "function", "function": {"name": ...}}`). لا تستخدمه مع `responses.create()`. عرّف مخططات الأدوات يدويًا أو اكتب غلافًا لتسطيح المخرجات.

### تنسيق تعريف الأداة

تستخدم Responses API تنسيقًا **مسطحًا** للأدوات — `name`, `description`, `parameters` المفاتيح في المستوى الأعلى (وليست متداخلةً تحت `function`).

**قبل (Chat Completions — متداخل):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**بعد (Responses API — مسطح):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

مثال كامل:
```python
tools = [
    {
        "type": "function",
        "name": "lookup_weather",
        "description": "Lookup the weather for a given city name.",
        "parameters": {
            "type": "object",
            "properties": {
                "city_name": {"type": "string", "description": "The city name"},
            },
            "required": ["city_name"],
            "additionalProperties": False,
        },
    }
]

response = client.responses.create(
    model=deployment,
    input=[
        {"role": "system", "content": "You are a weather chatbot."},
        {"role": "user", "content": "What's the weather in Berkeley?"},
    ],
    tools=tools,
    tool_choice="auto",
    store=False,
)
```

مع `strict: true` (فرض المخطط):
```python
tools = [
    {
        "type": "function",
        "name": "lookup_weather",
        "description": "Lookup the weather for a given city name.",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "city_name": {"type": "string", "description": "The city name"},
            },
            "required": ["city_name"],       # All properties MUST be listed
            "additionalProperties": False,   # Required for strict mode
        },
    }
]
```

### دورة استدعاء الأداة وإرجاع النتيجة (تنفيذ النتائج وإرجاعها)

عندما يطلب النموذج استدعاء أداة، استخدم `response.output` عناصر + `function_call_output` — **وليس** نمط Chat Completions `role: assistant` + `role: tool` .

```python
import json

messages = [
    {"role": "system", "content": "You are a weather chatbot."},
    {"role": "user", "content": "Is it sunny in Berkeley?"},
]

response = client.responses.create(
    model=deployment, input=messages, tools=tools, store=False,
)

tool_calls = [item for item in response.output if item.type == "function_call"]
if tool_calls:
    # Add the model's function_call items to conversation
    messages.extend(response.output)

    # Execute each tool and add results
    for tc in tool_calls:
        result = execute_tool(tc.name, json.loads(tc.arguments))
        messages.append({
            "type": "function_call_output",
            "call_id": tc.call_id,
            "output": json.dumps(result),
        })

    # Get final response with tool results
    response = client.responses.create(
        model=deployment, input=messages, tools=tools, store=False,
    )
    print(response.output_text)
```

### أمثلة استدعاء الأدوات بالتعلّم من أمثلة قليلة

عند تقديم أمثلة قليلة لاستدعاءات الأدوات في `input`، استخدم `function_call` و `function_call_output` عناصر. يجب أن تبدأ المعرّفات بـ `fc_`.

```python
messages = [
    {"role": "system", "content": "You are a product search assistant."},
    {"role": "user", "content": "Find climbing gear for outdoors"},
    {
        "type": "function_call",
        "id": "fc_example1",
        "call_id": "call_example1",
        "name": "search_database",
        "arguments": '{"search_query": "climbing gear outdoor"}',
    },
    {
        "type": "function_call_output",
        "call_id": "call_example1",
        "output": "Results: ...",
    },
    {"role": "user", "content": "Now find shoes under $50"},
]
```

```python
# Built-in web search example
resp = client.responses.create(
    model=deployment,
    tools=[{"type": "web_search_preview"}],
    input="What was a positive news story from today?",
    store=False,
)
print(resp.output_text)
```

## إدخال الصور

يتغير نوع عناصر محتوى الصور من `image_url` إلى `input_image`، ويتغير عنوان URL من كائن متداخل إلى سلسلة مسطحة.

### إدخال الصور — قبل (Chat Completions)
```python
resp = client.chat.completions.create(
    model=deployment,
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {"url": "https://example.com/image.jpg"},
                },
            ],
        }
    ],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

### إدخال الصور — بعد (Responses API، عنوان URL)
```python
resp = client.responses.create(
    model=deployment,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What's in this image?"},
                {
                    "type": "input_image",
                    "image_url": "https://example.com/image.jpg",
                },
            ],
        }
    ],
    max_output_tokens=500,
    store=False,
)
print(resp.output_text)
```

### إدخال الصور — بعد (Responses API، base64)
```python
import base64

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

base64_image = encode_image("path_to_your_image.jpg")

resp = client.responses.create(
    model=deployment,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What's in this image?"},
                {
                    "type": "input_image",
                    "image_url": f"data:image/jpeg;base64,{base64_image}",
                },
            ],
        }
    ],
    max_output_tokens=500,
    store=False,
)
print(resp.output_text)
```

> **التغييرات الأساسية**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (كائن متداخل) → `"image_url": "..."` (سلسلة مسطحة — إما عنوان URL عبر HTTPS أو `data:image/...;base64,...` معرّف URI للبيانات), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) الترحيل

**تحقق من إصدار MAF أولًا** — يعتمد الترحيل على استخدامك MAF 1.0.0+ أو إصدار تجريبي أقدم من 1.0.0/أو إصدار مرشح.

للتحقق: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

في MAF 1.0.0+، `OpenAIChatClient` **يستخدم Responses API بالفعل** — لا حاجة إلى الترحيل.

إذا كانت قاعدة الشفرة تستخدم `OpenAIChatCompletionClient` (القديم الذي يستخدم `chat.completions.create`)، فاستبدله بـ `OpenAIChatClient`:

قبل:
```python
from agent_framework.openai import OpenAIChatCompletionClient
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider

async_credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(async_credential, "https://cognitiveservices.azure.com/.default")

client = OpenAIChatCompletionClient(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT']}/openai/v1/",
    api_key=token_provider,
    model=os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
)
```

بعد:
```python
from agent_framework.openai import OpenAIChatClient
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider

async_credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(async_credential, "https://cognitiveservices.azure.com/.default")

client = OpenAIChatClient(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT']}/openai/v1/",
    api_key=token_provider,
    model=os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
)
```

### إصدارات MAF الأقدم من 1.0.0 (التجريبية/والمرشحة للإصدار)

في إصدارات MAF الأقدم من 1.0.0، كان `OpenAIChatClient` يستخدم Chat Completions. قم بالترقية إلى `agent-framework-openai>=1.0.0` حيث `OpenAIChatClient` يستخدم Responses API افتراضيًا.

> **ملاحظة**: إن `Agent`, `MCPStreamableHTTPTool`، وواجهات MAF API الأخرى، تظل دون تغيير — الذي يتغير فقط هو استيراد فئة العميل وإنشاؤها.

## LangChain (`langchain-openai`) الترحيل

أضف `use_responses_api=True` إلى `ChatOpenAI()`. حدّث أيضًا طريقة الوصول إلى محتوى الرسائل من `.content` إلى `.text`.

قبل:
```python
import azure.identity
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

token_provider = azure.identity.get_bearer_token_provider(
    azure.identity.DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default",
)
model = ChatOpenAI(
    model=os.environ.get("AZURE_OPENAI_CHAT_DEPLOYMENT"),
    base_url=os.environ["AZURE_OPENAI_ENDPOINT"] + "/openai/v1/",
    api_key=token_provider,
)

# ... agent invocation ...
result = await agent.ainvoke({"messages": [HumanMessage(content=query)]})
print(result['messages'][-1].content)
```

بعد:
```python
import azure.identity
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

token_provider = azure.identity.get_bearer_token_provider(
    azure.identity.DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default",
)
model = ChatOpenAI(
    model=os.environ.get("AZURE_OPENAI_CHAT_DEPLOYMENT"),
    base_url=os.environ["AZURE_OPENAI_ENDPOINT"] + "/openai/v1/",
    api_key=token_provider,
    use_responses_api=True,
)

# ... agent invocation ...
result = await agent.ainvoke({"messages": [HumanMessage(content=query)]})
print(result['messages'][-1].text)
```

> **التغييرات الأساسية**: (1) `use_responses_api=True` في المُنشئ، (2) `.content` → `.text` في رسائل الاستجابة.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->