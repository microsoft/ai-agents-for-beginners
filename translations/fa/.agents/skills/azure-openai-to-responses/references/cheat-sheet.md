# راهنمای سریع Responses API (Python + Azure OpenAI)

> همهٔ قطعه‌کدهای زیر فرض می‌کنند `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` و `client` از پیش مقداردهی اولیه شده‌اند (به تنظیم کلاینت مراجعه کنید).

## درخواست پایه
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## تنظیم کلاینت — EntraID (توصیه‌شده)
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

## تنظیم کلاینت — کلید API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## تنظیم کلاینت ناهمگام — EntraID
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

## تنظیم کلاینت ناهمگام — EntraID با tenant صریح (چندمستاجری)

وقتی منبع Azure OpenAI در یک **مستأجر متفاوت** از مستأجر پیش‌فرض قرار دارد، این مقدار را `tenant_id` به‌صورت صریح به اعتبارنامه بدهید. این وضعیت در محیط‌های توسعه و/آزمایش رایج است؛ جایی که مستأجر خانگی توسعه‌دهنده با مستأجر منبع تفاوت دارد.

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

## مهاجرت کلاینت ناهمگام — قبل/بعد

قبل (منسوخ‌شده):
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

## مهاجرت کامل همگام — قبل/بعد

قبل (قدیمی — تکمیل‌های چت Azure OpenAI):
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

بعد (Responses API — نقطه پایانی Azure OpenAI v1):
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

## جریان‌سازی (همگام)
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

## جریان‌سازی (ناهمگام)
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

## جریان‌سازی در برنامهٔ وب — ساختار backend به frontend

هنگام مهاجرت برنامهٔ وبی که SSE را به‌صورت جریانی ارسال می‌کند،/JSONL به frontend، قالب سریال‌سازی **backend** تغییر می‌کند. خروجی جدید backend را طوری طراحی کنید که الگوهای دسترسی فعلی frontend حفظ شوند و نیازی به تغییر frontend نباشد.

**قبل** — backend مربوط به Chat Completions معمولاً هر قطعه را به شکل `choices[0]` dict سریال‌سازی می‌کرد:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
خواندن در frontend: `response.delta.content` (مسیر تو‌در‌توی شیء choice).

**بعد** — backend مربوط به Responses API ساختاری حداقلی می‌فرستد که همان مسیر دسترسی frontend را حفظ می‌کند:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
frontend همچنان می‌خواند `response.delta.content` — **نیازی به تغییر frontend نیست**.

> **نکتهٔ کلیدی**: ساختار جریان‌سازی Responses API (`event.type` + `event.delta`) اساساً با Chat Completions متفاوت است (`chunk.choices[0].delta.content`). اما قرارداد backend به frontend را خودتان تعیین می‌کنید. خروجی backend را با چیزی که frontend از قبل انتظار دارد هماهنگ کنید.

## توالی رویدادهای جریان‌سازی

هنگامی که `stream: true`، API رویدادها را به این ترتیب می‌فرستد:
1. `response.created` – شیء پاسخ مقداردهی اولیه شد
2. `response.in_progress` – تولید آغاز شد
3. `response.output_item.added` – مورد خروجی ایجاد شد
4. `response.content_part.added` – بخش محتوا آغاز شد
5. `response.output_text.delta` – قطعه‌های متن (چندتایی؛ هرکدام دارای `delta: string`)
6. `response.output_text.done` – تولید متن پایان یافت
7. `response.content_part.done` – بخش محتوا پایان یافت
8. `response.output_item.done` – مورد خروجی پایان یافت
9. `response.completed` – پاسخ کامل شد

برای جریان‌سازی متنی پایه، فقط این موارد را مدیریت کنید: `response.output_text.delta` (برای قطعه‌های متن) و `response.completed` (برای پایان).

## مدیریت خطاهای جریان‌سازی در برنامه‌های وب

هنگام جریان‌سازی در یک برنامهٔ وب، تکرار ناهمگام را درون `try/except` قرار دهید و خطاها را به شکل JSON برگردانید تا frontend بتواند آن‌ها را به‌درستی نمایش دهد (برای نمونه، محدودیت نرخ یا خطاهای گذرا):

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

> **اهمیت این موضوع**: Azure OpenAI در زمان محدودیت نرخ، `429 Too Many Requests` را برمی‌گرداند. اگر `try/except`نباشد، پاسخ جریان‌سازی بی‌صدا قطع می‌شود. با آن، frontend `{"error": "Too Many Requests"}` را دریافت می‌کند و می‌تواند پیام تلاش مجدد را نمایش دهد.

## انواع رویدادهای جریان‌سازی (SDK پایتون)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## قالب مکالمه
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

## مدیریت خطای فیلتر محتوا

ساختار بدنهٔ خطا از Chat Completions به Responses API تغییر کرده است.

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

تفاوت‌های کلیدی:
- `innererror` پوشش‌دهندهٔ **حذف شده است** — جزئیات فیلتر محتوا اکنون در سطح بالای `error.body`.
- `content_filter_result` (مفرد) → `content_filters` (آرایهٔ جمع) شامل `content_filter_results` (جمع) درون هر ورودی هستند.
- هر ورودی در `content_filters` شامل `blocked`, `source_type`، و `content_filter_results` همراه با جزئیات هر دسته است (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

ساختار کامل بدنهٔ خطای فیلتر محتوای Responses API:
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

## مهاجرت HTTP خام (requests/httpx)

اگر برنامه به‌جای استفاده از SDK مستقیماً Azure OpenAI REST را فراخوانی می‌کند:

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

> **نکته**: `output_text` ویژگی convenience در شیء `Response` از SDK پایتون است. پاسخ JSON خام REST فیلد سطح‌بالای `output_text` ندارد — متن در `output[0].content[0].text`.

## مکالمهٔ چندنوبتی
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

مکالمهٔ چندنوبتی با نوع محتوا (صریح `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### چندنوبتی با استفاده از `previous_response_id` (جایگزین)

به‌جای آنکه خودتان آرایهٔ مکالمه را مدیریت کنید، می‌توانید پاسخ‌ها را در سمت سرور زنجیره کنید
با استفاده از `previous_response_id`. API هر پاسخ را ذخیره می‌کند و
نوبت‌های قبلی را به‌طور خودکار در ابتدای مکالمه قرار می‌دهد.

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

**چه زمانی از کدام استفاده کنیم:**

| روش | مزایا | معایب |
|---|---|---|
| `input` آرایه (دستی) | کنترل کامل بر سابقه؛ امکان کوتاه‌سازی یا/خلاصه‌سازی؛ نیازی به ذخیره‌سازی سمت سرور نیست (`store=False`) | کد بیشتر؛ مدیریت آرایه با خودتان است |
| `previous_response_id` | کد ساده‌تر؛ زنجیره‌سازی خودکار | نیازمند `store=True` (پیش‌فرض)؛ مکالمه در سمت سرور ذخیره می‌شود؛ نمی‌توان سابقه را بین نوبت‌ها تغییر داد |

> **نکتهٔ مهاجرت:** بیشتر برنامه‌های Chat Completions از قبل آرایهٔ پیام‌های خود را مدیریت می‌کنند؛ بنابراین تبدیل به `input` آرایه، مهاجرت مستقیم‌تری با نسبت ۱:۱ است. از `previous_response_id` برای کد جدید یا زمانی استفاده کنید که نیازی به دست‌کاری سابقهٔ مکالمه ندارید.

## مدل‌های استدلالی سری O (o1، o3-mini، o3، o4-mini)

مدل‌های سری O هنگام مهاجرت به Responses API محدودیت‌های خاصی برای پارامترها دارند.

### نگاشت پارامترها برای سری O

| Chat Completions (سری O) | Responses API | یادداشت‌ها |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | مقدار را بالا تنظیم کنید (4096+) — توکن‌های استدلال جزو محدودیت محاسبه می‌شوند |
| `reasoning_effort` | `reasoning.effort` | اگر وجود دارد، بدون تغییر نگه دارید (کم/متوسط/زیاد) |
| `temperature` | حذف کنید یا روی `1` | بگذارید؛ سری O فقط `1` |
| `top_p` | حذف کنید | در سری O پشتیبانی نمی‌شود |
| `seed` | حذف کنید | در Responses API پشتیبانی نمی‌شود |

### سری O قبل/بعد

قبل (Chat Completions با سری O):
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

> **نکته**: مدل‌های سری O ممکن است هنگام استدلال، پیش از ارسال قطعه‌های متن، خروجی را بافر کنند. جریان‌سازی همچنان کار می‌کند، اما نخستین `response.output_text.delta` رویداد ممکن است با تأخیری بیشتر از مدل‌های GPT برسد.

## دسترسی به توکن‌های استدلال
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

> **مهم**: از `max_output_tokens=1000` (نه ۵۰ تا ۲۰۰) استفاده کنید تا فرایند استدلال داخلی مدل‌های استدلالی را در نظر بگیرید. مدل پیش از تولید خروجی نهایی، در داخل از توکن‌های استدلال استفاده می‌کند.

## خروجی ساخت‌یافته — JSON Schema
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

## استفاده از ابزار

- توابع را در `tools` با قالب **تخت Responses API** — `name`, `description`تعریف کنید و `parameters` در سطح بالای (نه تو‌در‌تو زیر `function`).
- وقتی مدل درخواست فراخوانی ابزار می‌دهد، آن را در برنامهٔ خود اجرا کنید و نتیجهٔ ابزار را در درخواست بعدی به‌صورت یک `function_call_output` مورد درون `input`.
- طرح‌واره‌ها را حداقلی نگه دارید؛ پیش از اجرا، ورودی‌ها را اعتبارسنجی کنید.
- هنگام استفاده از `strict: true`، همهٔ ویژگی‌ها باید در `required` فهرست شوند و `additionalProperties: false` الزامی است.

> **⚠️ `pydantic_function_tool()` ناسازگار است**: این `openai.pydantic_function_tool()` helper همچنان قالب تو‌در‌توی قدیمی Chat Completions را تولید می‌کند (`{"type": "function", "function": {"name": ...}}`). از آن با `responses.create()`استفاده نکنید. طرح‌واره‌های ابزار را دستی تعریف کنید یا wrapperی بنویسید که خروجی را تخت کند.

### قالب تعریف ابزار

Responses API از قالب ابزار **تخت** استفاده می‌کند — `name`, `description`, `parameters` کلیدهای سطح بالا هستند (نه تو‌در‌تو زیر `function`).

**قبل (Chat Completions — تو‌در‌تو):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**بعد (Responses API — تخت):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

نمونهٔ کامل:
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

با `strict: true` (اعمال طرح‌واره):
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

### چرخهٔ رفت‌وبرگشت فراخوانی ابزار (اجرا و بازگرداندن نتایج)

وقتی مدل درخواست فراخوانی ابزار می‌دهد، از `response.output` items + `function_call_output` — **استفاده کنید، نه** الگوی `role: assistant` + `role: tool` Chat Completions.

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

### نمونه‌های فراخوانی ابزار با چند مثال

هنگام ارائهٔ نمونه‌های فراخوانی ابزار با چند مثال در `input`، از `function_call` و `function_call_output` items استفاده کنید. شناسه‌ها باید با `fc_`.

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

## ورودی تصویر

نوع مورد محتوای تصویر از `image_url` به `input_image`تغییر می‌کند و URL از یک شیء تو‌در‌تو به رشته‌ای تخت تغییر می‌کند.

### ورودی تصویر — قبل (Chat Completions)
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

### ورودی تصویر — بعد (Responses API، URL)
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

### ورودی تصویر — بعد (Responses API، base64)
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

> **تغییرات کلیدی**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (شیء تو‌در‌تو) → `"image_url": "..."` (رشتهٔ تخت — یا URL از نوع HTTPS یا `data:image/...;base64,...` URI داده), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) مهاجرت

**ابتدا نسخهٔ MAF خود را بررسی کنید** — مهاجرت به این بستگی دارد که از MAF 1.0.0+ استفاده می‌کنید یا نسخهٔ بتای پیش از 1.0.0/یا نسخهٔ rc.

برای بررسی: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

در MAF 1.0.0+، `OpenAIChatClient` **از قبل از Responses API استفاده می‌کند** — نیازی به مهاجرت نیست.

اگر پایگاه کد از نسخهٔ قدیمی `OpenAIChatCompletionClient` (استفاده می‌کند که از `chat.completions.create`)استفاده می‌کند، آن را با `OpenAIChatClient`:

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

### نسخه‌های پیش از 1.0.0 در MAF (بتا/نسخه‌های rc)

در نسخه‌های پیش از 1.0.0 در MAF، `OpenAIChatClient` از Chat Completions استفاده می‌شد. به `agent-framework-openai>=1.0.0` ارتقا دهید؛ جایی که `OpenAIChatClient` به‌طور پیش‌فرض از Responses API استفاده می‌کند.

> **نکته**: مقدار `Agent`, `MCPStreamableHTTPTool`و سایر APIهای MAF بدون تغییر می‌مانند — فقط import و نمونه‌سازی کلاس کلاینت تغییر می‌کند.

## LangChain (`langchain-openai`) مهاجرت

اضافه کنید `use_responses_api=True` به `ChatOpenAI()`. همچنین دسترسی به محتوای پیام را از `.content` به `.text`.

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

> **تغییرات کلیدی**: (1) `use_responses_api=True` در سازنده، (2) `.content` → `.text` در پیام‌های پاسخ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->