# Responses API کی فوری رہنما شیٹ (Python + Azure OpenAI)

> ذیل کے تمام کوڈ کے نمونے فرض کرتے ہیں کہ `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` اور `client` پہلے ہی شروع کیا جا چکا ہے (کلائنٹ سیٹ اپ دیکھیں).

## بنیادی درخواست
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## کلائنٹ سیٹ اپ — EntraID (تجویز کردہ)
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

## کلائنٹ سیٹ اپ — API key
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## غیر ہم وقت کلائنٹ سیٹ اپ — EntraID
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

## واضح tenant کے ساتھ غیر ہم وقت کلائنٹ سیٹ اپ — EntraID (کثیر tenant)

جب Azure OpenAI کا resource **مختلف tenant** میں ہو، تو credential کو واضح طور پر `tenant_id` دینا ہوگا۔ یہ dev/اور test کے ان حالات میں عام ہے جہاں ڈیولپر کا home tenant، resource tenant سے مختلف ہو۔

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

## غیر ہم وقت کلائنٹ کی منتقلی — پہلے/بعد میں

پہلے (متروک):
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

بعد میں:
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

## مکمل ہم وقت منتقلی — پہلے/بعد میں

پہلے (پرانا — Azure OpenAI Chat Completions):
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

بعد میں (Responses API — Azure OpenAI v1 endpoint):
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

## اسٹریمنگ (ہم وقت)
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

## اسٹریمنگ (غیر ہم وقت)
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

## ویب ایپ اسٹریمنگ — بیک اینڈ سے فرنٹ اینڈ تک کا ڈھانچا

جب کسی ایسی ویب ایپ کی منتقلی کریں جو SSE/JSONL کو فرنٹ اینڈ تک بھیجتی ہو، تو **بیک اینڈ کی سیریلائزیشن کا فارمیٹ** بدل جاتا ہے۔ نیا بیک اینڈ آؤٹ پٹ اس طرح بنائیں کہ فرنٹ اینڈ کے موجودہ رسائی کے طریقے برقرار رہیں، تاکہ فرنٹ اینڈ میں کسی تبدیلی کی ضرورت نہ ہو۔

**پہلے** — Chat Completions کا بیک اینڈ عموماً ہر chunk کی `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
فرنٹ اینڈ پڑھتا تھا: `response.delta.content` (choice آبجیکٹ کے اندر گہرا راستہ).

**بعد میں** — Responses API کا بیک اینڈ کم سے کم ایسا ڈھانچا بھیجتا ہے جو فرنٹ اینڈ کے اسی رسائی کے راستے کو برقرار رکھتا ہے:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
فرنٹ اینڈ اب بھی پڑھتا ہے `response.delta.content` — **فرنٹ اینڈ میں تبدیلی کی ضرورت نہیں**.

> **اہم نکتہ**: Responses API کی اسٹریمنگ کی ساخت (`event.type` + `event.delta`) بنیادی طور پر Chat Completions سے مختلف ہے (`chunk.choices[0].delta.content`). لیکن بیک اینڈ سے فرنٹ اینڈ تک کا معاہدہ آپ خود طے کرتے ہیں۔ بیک اینڈ آؤٹ پٹ کی ساخت فرنٹ اینڈ کی موجودہ توقعات کے مطابق بنائیں۔

## اسٹریمنگ ایونٹس کی ترتیب

جب `stream: true`، API اس ترتیب سے ایونٹس بھیجتی ہے:
1. `response.created` – response آبجیکٹ شروع ہوتا ہے
2. `response.in_progress` – جنریشن شروع ہوتی ہے
3. `response.output_item.added` – آؤٹ پٹ آئٹم بنایا جاتا ہے
4. `response.content_part.added` – مواد کا حصہ شروع ہوتا ہے
5. `response.output_text.delta` – متن کے ٹکڑے (متعدد، ہر ایک میں `delta: string`)
6. `response.output_text.done` – متن کی جنریشن مکمل ہوتی ہے
7. `response.content_part.done` – مواد کا حصہ مکمل ہوتا ہے
8. `response.output_item.done` – آؤٹ پٹ آئٹم مکمل ہوتا ہے
9. `response.completed` – مکمل response ختم ہوتا ہے

بنیادی متن کی اسٹریمنگ کے لیے، صرف `response.output_text.delta` (متن کے ٹکڑوں کے لیے) اور `response.completed` (اختتام کے لیے).

## ویب ایپس میں اسٹریمنگ کی خرابیوں کا انتظام

ویب ایپ میں اسٹریمنگ کرتے وقت، غیر ہم وقت تکرار کو `try/except` میں لپیٹیں اور خرابیوں کو JSON کے طور پر بھیجیں، تاکہ فرنٹ اینڈ انہیں مناسب طور پر دکھا سکے (مثلاً، شرح کی حدیں یا عارضی ناکامیاں):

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

> **یہ کیوں اہم ہے**: Azure OpenAI `429 Too Many Requests` شرح کی حد لگنے پر واپس کرتا ہے۔ اس کے بغیر `try/except`، اسٹریمنگ response خاموشی سے ختم ہو جاتا ہے۔ اس کے ساتھ، فرنٹ اینڈ کو `{"error": "Too Many Requests"}` موصول ہوتا ہے اور وہ دوبارہ کوشش کرنے کا اشارہ دکھا سکتا ہے۔

## اسٹریمنگ ایونٹ کی اقسام (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## گفتگو کی ساخت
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

## مواد کے فلٹر کی خرابیوں کا انتظام

خرابی کے متن کی ساخت Chat Completions سے Responses API میں تبدیل ہو گئی۔

پہلے (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

بعد میں (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

اہم فرق:
- `innererror` wrapper **ختم ہو گیا ہے** — مواد کے فلٹر کی تفصیلات اب `error.body`.
- `content_filter_result` (واحد) → `content_filters` (جمع ارے) میں موجود ہیں، جس میں `content_filter_results` (جمع) ہر اندراج کے اندر موجود ہے۔
- ہر اندراج میں `content_filters` شامل ہے `blocked`, `source_type`، اور `content_filter_results` ہر زمرے کی تفصیلات کے ساتھ (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Responses API کے مواد کے فلٹر کی خرابی کے متن کی مکمل ساخت:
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

## خام HTTP منتقلی (requests/httpx)

اگر ایپ SDK استعمال کرنے کے بجائے براہ راست Azure OpenAI REST کو کال کرتی ہے:

پہلے (Chat Completions):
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

بعد میں (Responses API):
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

> **نوٹ**: `output_text` Python SDK کے `Response` آبجیکٹ کی ایک سہولت بخش پراپرٹی ہے۔ خام REST JSON response میں اعلیٰ سطح پر `output_text` فیلڈ نہیں ہوتی — متن `output[0].content[0].text`.

## پر ہوتا ہے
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

مواد کی قسم کے ساتھ کثیر مرحلہ گفتگو (واضح `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### کے ذریعے کثیر مرحلہ گفتگو `previous_response_id` (متبادل)

گفتگو کے ارے کو خود سنبھالنے کے بجائے، آپ responses کو زنجیروار جوڑ سکتے ہیں
سرور کی جانب `previous_response_id`استعمال کرتے ہوئے۔ API ہر response محفوظ کرتی ہے اور
پچھلے مراحل کو خودکار طور پر ابتدا میں شامل کرتی ہے۔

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

**کون سا طریقہ کب استعمال کریں:**

| طریقہ | فوائد | نقصانات |
|---|---|---|
| `input` ارے (دستی) | تاریخ پر مکمل اختیار؛ اسے مختصر کر سکتے ہیں/یا خلاصہ بنا سکتے ہیں؛ سرور پر ذخیرہ کرنے کی ضرورت نہیں (`store=False`) | زیادہ کوڈ؛ ارے آپ کو خود سنبھالنا ہوگا |
| `previous_response_id` | سادہ کوڈ؛ خودکار زنجیروار ربط | درکار ہے `store=True` (ڈیفالٹ)؛ گفتگو سرور پر محفوظ ہوتی ہے؛ مراحل کے درمیان تاریخ میں ترمیم نہیں کر سکتے |

> **منتقلی کا نوٹ:** Chat Completions کی زیادہ تر ایپس پہلے ہی اپنے پیغامات کا ارے سنبھالتی ہیں، اس لیے `input` ارے میں تبدیل کرنا زیادہ براہ راست 1:1 منتقلی ہے۔ `previous_response_id` نئے کوڈ کے لیے یا جب گفتگو کی تاریخ میں ردوبدل کی ضرورت نہ ہو تو استعمال کریں۔

## O-series استدلالی ماڈلز (o1, o3-mini, o3, o4-mini)

Responses API پر منتقل ہوتے وقت O-series ماڈلز کے پیرامیٹرز پر منفرد پابندیاں ہوتی ہیں۔

### O-series کے لیے پیرامیٹرز کی مطابقت

| Chat Completions (O-series) | Responses API | نوٹس |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | زیادہ مقرر کریں (4096+) — استدلالی ٹوکن حد میں شمار ہوتے ہیں |
| `reasoning_effort` | `reasoning.effort` | موجود ہو تو جوں کا توں رکھیں (کم/درمیانہ/زیادہ) |
| `temperature` | ہٹا دیں یا مقرر کریں `1` | صرف O-series قبول کرتا ہے `1` |
| `top_p` | ہٹا دیں | O-series پر معاون نہیں |
| `seed` | ہٹا دیں | Responses API میں معاون نہیں |

### O-series پہلے/بعد میں

پہلے (O-series کے ساتھ Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

بعد میں (Responses API):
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

> **نوٹ**: O-series ماڈلز متن کے فرق والے حصے بھیجنے سے پہلے، استدلال کے دوران آؤٹ پٹ کو عارضی طور پر روک سکتے ہیں۔ اسٹریمنگ پھر بھی کام کرتی ہے، لیکن پہلا `response.output_text.delta` ایونٹ، GPT ماڈلز کے مقابلے میں زیادہ تاخیر سے آ سکتا ہے۔

## استدلالی ٹوکن تک رسائی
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

> **اہم**: استعمال کریں `max_output_tokens=1000` (50–200 نہیں) تاکہ استدلالی ماڈلز کے اندرونی عمل کا حساب رکھا جا سکے۔ حتمی آؤٹ پٹ بنانے سے پہلے ماڈل اندرونی طور پر استدلالی ٹوکن استعمال کرتا ہے۔

## منظم آؤٹ پٹ — JSON Schema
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

## ٹول کا استعمال

- فنکشنز کی تعریف کریں `tools` میں، **Responses API کے فلیٹ فارمیٹ** — `name`, `description`میں، اور `parameters` اعلیٰ سطح پر (کے اندر اندر نہیں `function`).
- جب ماڈل کسی ٹول کو کال کرنے کا کہے، تو اپنی ایپ میں اسے چلائیں اور اگلی درخواست میں ٹول کا نتیجہ بطور `function_call_output` آئٹم شامل کریں `input`.
- اسکیما سادہ رکھیں؛ عمل درآمد سے پہلے ان پٹس کی توثیق کریں۔
- استعمال کرتے وقت `strict: true`تمام پراپرٹیز کو `required` میں درج کرنا ضروری ہے، اور `additionalProperties: false` لازمی ہے۔

> **⚠️ `pydantic_function_tool()` مطابقت نہیں رکھتا**: یہ `openai.pydantic_function_tool()` مددگار اب بھی Chat Completions کا پرانا اندرونی فارمیٹ بناتا ہے (`{"type": "function", "function": {"name": ...}}`). اسے `responses.create()`کے ساتھ استعمال نہ کریں۔ ٹول کی اسکیمائیں دستی طور پر بنائیں یا آؤٹ پٹ کو فلیٹ کرنے کے لیے wrapper لکھیں۔

### ٹول کی تعریف کا فارمیٹ

Responses API ایک **فلیٹ** ٹول فارمیٹ استعمال کرتی ہے — `name`, `description`, `parameters` اعلیٰ سطح کی کلیدیں ہیں (کے اندر نہیں `function`).

**پہلے (Chat Completions — اندرونی ساخت):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**بعد میں (Responses API — فلیٹ):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

مکمل مثال:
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

کے ساتھ `strict: true` (اسکیما کا نفاذ):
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

### ٹول کال کا مکمل دور (نتائج چلائیں اور واپس کریں)

جب ماڈل ٹول کال کی درخواست کرے، تو استعمال کریں `response.output` آئٹمز + `function_call_output` — **نہ کہ** Chat Completions کا `role: assistant` + `role: tool` طریقہ۔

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

### چند مثالوں والی ٹول کال کی مثالیں

میں ٹول کالز کی چند مثالیں دیتے وقت `input`استعمال کریں `function_call` اور `function_call_output` آئٹمز۔ IDs کا آغاز اس سے ہونا چاہیے `fc_`.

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

## تصویری ان پٹ

تصویری مواد کے آئٹمز کی قسم `image_url` سے `input_image`میں بدلتی ہے، اور URL اندرونی آبجیکٹ کے بجائے ایک سادہ سٹرنگ بن جاتا ہے۔

### تصویری ان پٹ — پہلے (Chat Completions)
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

### تصویری ان پٹ — بعد میں (Responses API، URL)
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

### تصویری ان پٹ — بعد میں (Responses API، base64)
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

> **اہم تبدیلیاں**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (اندرونی آبجیکٹ) → `"image_url": "..."` (سادہ سٹرنگ — یا HTTPS URL یا `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) منتقلی

**پہلے اپنا MAF ورژن دیکھیں** — منتقلی اس بات پر منحصر ہے کہ آپ MAF 1.0.0+ استعمال کر رہے ہیں یا 1.0.0 سے پہلے کا بیٹا/rc۔

جانچنے کے لیے: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

MAF 1.0.0+ میں، `OpenAIChatClient` **پہلے ہی Responses API استعمال کرتا ہے** — منتقلی کی ضرورت نہیں۔

اگر کوڈ بیس پرانا `OpenAIChatCompletionClient` (استعمال کرتا ہے، جو `chat.completions.create`)استعمال کرتا ہے `OpenAIChatClient`:

، تو اسے اس سے بدلیں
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

پہلے:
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

### بعد میں: (MAF، 1.0.0 سے پہلے/بیٹا)

rc ریلیزز `OpenAIChatClient` MAF کے 1.0.0 سے پہلے کے ورژن میں، `agent-framework-openai>=1.0.0` Chat Completions استعمال کرتا تھا۔ `OpenAIChatClient` پر اپ گریڈ کریں، جہاں

> **پہلے سے Responses API استعمال کرتا ہے۔**: نوٹ `Agent`, `MCPStreamableHTTPTool`دیگر MAF APIs میں کوئی تبدیلی نہیں — صرف کلائنٹ کلاس کا import اور اسے شروع کرنے کا طریقہ بدلتا ہے۔

## LangChain (`langchain-openai`) منتقلی

شامل کریں `use_responses_api=True` کو `ChatOpenAI()`۔ پیغام کے مواد تک رسائی کو بھی `.content` سے بدل کر `.text`.

پہلے:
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

بعد میں:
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

> **اہم تبدیلیاں**: (1) `use_responses_api=True` constructor میں، (2) `.content` → `.text` response پیغامات پر۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->