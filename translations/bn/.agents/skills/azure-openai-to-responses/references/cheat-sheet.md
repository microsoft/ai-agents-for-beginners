# Responses API চিট শিট (Python + Azure OpenAI)

> নিচের সব স্নিপেটে ধরে নেওয়া হয়েছে যে `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` এবং `client` আগেই ইনিশিয়ালাইজ করা হয়েছে (ক্লায়েন্ট সেটআপ দেখুন).

## মৌলিক অনুরোধ
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## ক্লায়েন্ট সেটআপ — EntraID (প্রস্তাবিত)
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

## ক্লায়েন্ট সেটআপ — API কী
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Async ক্লায়েন্ট সেটআপ — EntraID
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

## স্পষ্ট tenant-সহ Async ক্লায়েন্ট সেটআপ — EntraID (একাধিক tenant)

Azure OpenAI রিসোর্সটি যদি ডিফল্টের চেয়ে **ভিন্ন tenant-এ** হয়, তাহলে credential-এ স্পষ্টভাবে `tenant_id` পাস করুন। ডেভেলপমেন্ট/ও পরীক্ষার ক্ষেত্রে এটি সাধারণ, যেখানে ডেভেলপারের হোম tenant এবং রিসোর্সের tenant আলাদা।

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

## Async ক্লায়েন্ট মাইগ্রেশন — আগে/পরে

আগে (অপ্রচলিত):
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

পরে:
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

## সম্পূর্ণ Sync মাইগ্রেশন — আগে/পরে

আগে (লিগ্যাসি — Azure OpenAI Chat Completions):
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

পরে (Responses API — Azure OpenAI v1 endpoint):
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

## স্ট্রিমিং (Sync)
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

## স্ট্রিমিং (Async)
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

## ওয়েব অ্যাপে স্ট্রিমিং — ব্যাকএন্ড থেকে ফ্রন্টএন্ডের কাঠামো

SSE স্ট্রিম করে এমন কোনো ওয়েব অ্যাপ মাইগ্রেট করার সময়/ফ্রন্টএন্ডে JSONL পাঠালে **ব্যাকএন্ডের সিরিয়ালাইজেশন ফরম্যাট** পরিবর্তিত হয়। নতুন ব্যাকএন্ড আউটপুট এমনভাবে নকশা করুন, যাতে ফ্রন্টএন্ডের বিদ্যমান অ্যাক্সেস প্যাটার্ন বজায় থাকে এবং ফ্রন্টএন্ডে কোনো পরিবর্তনের প্রয়োজন না হয়।

**আগে** — Chat Completions ব্যাকএন্ডে সাধারণত প্রতিটি chunk-এর `choices[0]` dict সিরিয়ালাইজ করা হতো:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
ফ্রন্টএন্ড পড়ত: `response.delta.content` (choice অবজেক্টের ভেতরের গভীর path).

**পরে** — Responses API ব্যাকএন্ড একই ফ্রন্টএন্ড অ্যাক্সেস path বজায় রেখে ন্যূনতম কাঠামো পাঠায়:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
ফ্রন্টএন্ড এখনও পড়ে `response.delta.content` — **ফ্রন্টএন্ডে কোনো পরিবর্তনের প্রয়োজন নেই**.

> **মূল বিষয়**: Responses API-তে স্ট্রিমিংয়ের কাঠামো (`event.type` + `event.delta`) Chat Completions-এর থেকে মৌলিকভাবে আলাদা (`chunk.choices[0].delta.content`)। তবে ব্যাকএন্ড থেকে ফ্রন্টএন্ডে ডেটা পাঠানোর চুক্তিটি আপনি নির্ধারণ করবেন। ব্যাকএন্ডের আউটপুট এমনভাবে সাজান, যাতে ফ্রন্টএন্ডের বিদ্যমান প্রত্যাশার সঙ্গে মেলে।

## স্ট্রিমিং ইভেন্টের ক্রম

যখন `stream: true`ব্যবহার করা হয়, API এই ক্রমে ইভেন্ট পাঠায়:
1. `response.created` – response অবজেক্ট ইনিশিয়ালাইজ করা হয়েছে
2. `response.in_progress` – জেনারেশন শুরু হয়েছে
3. `response.output_item.added` – আউটপুট আইটেম তৈরি হয়েছে
4. `response.content_part.added` – কনটেন্টের অংশ শুরু হয়েছে
5. `response.output_text.delta` – টেক্সট chunk (– একাধিক; প্রতিটিতে আছে `delta: string`)
6. `response.output_text.done` – টেক্সট জেনারেশন শেষ হয়েছে
7. `response.content_part.done` – কনটেন্টের অংশ শেষ হয়েছে
8. `response.output_item.done` – আউটপুট আইটেম শেষ হয়েছে
9. `response.completed` – সম্পূর্ণ response শেষ হয়েছে

মৌলিক টেক্সট স্ট্রিমিংয়ের জন্য, শুধু পরিচালনা করুন `response.output_text.delta` (টেক্সট chunk-এর জন্য) এবং `response.completed` (সমাপ্তির জন্য).

## ওয়েব অ্যাপে স্ট্রিমিং ত্রুটি সামলানো

ওয়েব অ্যাপে স্ট্রিম করার সময়, async iteration-কে মোড়ানো রাখুন `try/except` এবং ত্রুটিগুলো JSON হিসেবে পাঠান, যাতে ফ্রন্টএন্ড সেগুলো সুন্দরভাবে দেখাতে পারে (যেমন, rate limit বা সাময়িক ত্রুটি):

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

> **এটি গুরুত্বপূর্ণ কেন**: Azure OpenAI ফেরত দেয় `429 Too Many Requests` rate limit চলাকালে। `try/except`না থাকলে স্ট্রিমিং response নীরবে বন্ধ হয়ে যায়। এটি থাকলে, ফ্রন্টএন্ড পায় `{"error": "Too Many Requests"}` এবং পুনরায় চেষ্টা করার অনুরোধ দেখাতে পারে।

## স্ট্রিমিং ইভেন্টের ধরন (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## কথোপকথনের বিন্যাস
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

## কনটেন্ট ফিল্টার ত্রুটি সামলানো

Chat Completions থেকে Responses API-তে মাইগ্রেট করার সময় ত্রুটির বডির কাঠামো বদলেছে।

আগে (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

পরে (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

মূল পার্থক্যগুলো:
- `innererror` wrapper **বাদ গেছে** — কনটেন্ট ফিল্টারের বিবরণ এখন `error.body`.
- `content_filter_result` (একবচন) → `content_filters` (বহুবচন অ্যারে) ধারণকারী `content_filter_results` (বহুবচন) প্রতিটি এন্ট্রির ভেতরে।
- প্রতিটি এন্ট্রি `content_filters` অন্তর্ভুক্ত করে `blocked`, `source_type`এবং `content_filter_results` প্রতিটি বিভাগের বিস্তারিত তথ্যসহ (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Responses API কনটেন্ট ফিল্টার ত্রুটির বডির সম্পূর্ণ কাঠামো:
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

## কাঁচা HTTP মাইগ্রেশন (requests/httpx)

SDK ব্যবহার না করে অ্যাপটি সরাসরি Azure OpenAI REST API কল করলে:

আগে (Chat Completions):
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

পরে (Responses API):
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

> **দ্রষ্টব্য**: `output_text` Python SDK-এর `Response` অবজেক্টে একটি সুবিধাজনক property। কাঁচা REST JSON response-এ শীর্ষ-স্তরে `output_text` field থাকে না — টেক্সট থাকে `output[0].content[0].text`.

## একাধিক পালার কথোপকথন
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

কনটেন্ট-টাইপসহ একাধিক পালা (স্পষ্ট `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### ব্যবহার করে একাধিক পালার কথোপকথন `previous_response_id` (বিকল্প)

কথোপকথনের অ্যারে নিজে পরিচালনার বদলে, আপনি response-গুলোকে চেইন করতে পারেন
সার্ভার-সাইডে `previous_response_id`। API প্রতিটি response সংরক্ষণ করে এবং
আগের পালাগুলো স্বয়ংক্রিয়ভাবে সামনে যোগ করে।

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

**কোনটি কখন ব্যবহার করবেন:**

| পদ্ধতি | সুবিধা | অসুবিধা |
|---|---|---|
| `input` অ্যারে (ম্যানুয়াল) | ইতিহাসের ওপর পূর্ণ নিয়ন্ত্রণ; ছাঁটাই করা যায়/সারাংশ তৈরি করা যায়; সার্ভার-সাইড স্টোরেজ প্রয়োজন নেই (`store=False`) | কোড বেশি; অ্যারেটি আপনাকে পরিচালনা করতে হবে |
| `previous_response_id` | কোড সহজ; স্বয়ংক্রিয় চেইনিং | প্রয়োজন `store=True` (ডিফল্ট); কথোপকথন সার্ভার-সাইডে সংরক্ষিত হয়; পালাগুলোর মধ্যে ইতিহাস পরিবর্তন করা যায় না |

> **মাইগ্রেশন নোট:** বেশিরভাগ Chat Completions অ্যাপ ইতিমধ্যে নিজেদের message array পরিচালনা করে, তাই `input` অ্যারেতে রূপান্তর করাই 1:1 মাইগ্রেশনের সহজ উপায়। ব্যবহার করুন `previous_response_id` নতুন কোডের জন্য, অথবা কথোপকথনের ইতিহাস বদলানোর দরকার না হলে।

## O-series reasoning মডেল (o1, o3-mini, o3, o4-mini)

Responses API-তে মাইগ্রেট করার সময় O-series মডেলের প্যারামিটারে কিছু অনন্য সীমাবদ্ধতা রয়েছে।

### O-series-এর জন্য প্যারামিটার ম্যাপিং

| Chat Completions (o-series) | Responses API | নোট |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | উচ্চ মান সেট করুন (4096+) — reasoning token সীমার মধ্যে গণনা করা হয় |
| `reasoning_effort` | `reasoning.effort` | থাকলে অপরিবর্তিত রাখুন (low/medium/high) |
| `temperature` | বাদ দিন অথবা সেট করুন `1` | O-series-এ শুধু গ্রহণযোগ্য `1` |
| `top_p` | বাদ দিন | O-series-এ সমর্থিত নয় |
| `seed` | বাদ দিন | Responses API-তে সমর্থিত নয় |

### O-series — আগে/পরে

আগে (O-series-সহ Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

পরে (Responses API):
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

> **দ্রষ্টব্য**: টেক্সট ডেল্টা পাঠানোর আগে O-series মডেল reasoning চলাকালে আউটপুট বাফার করতে পারে। স্ট্রিমিং কাজ করলেও প্রথম `response.output_text.delta` ইভেন্ট GPT মডেলের তুলনায় বেশি দেরিতে আসতে পারে।

## reasoning token অ্যাক্সেস করা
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

> **গুরুত্বপূর্ণ**: ব্যবহার করুন `max_output_tokens=1000` (৫০–২০০ নয়) যাতে reasoning মডেলের অভ্যন্তরীণ reasoning প্রক্রিয়ার জন্য যথেষ্ট থাকে। চূড়ান্ত আউটপুট তৈরির আগে মডেলটি অভ্যন্তরীণভাবে reasoning token ব্যবহার করে।

## স্ট্রাকচার্ড আউটপুট — JSON Schema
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

## টুল ব্যবহার

- ফাংশন সংজ্ঞায়িত করুন `tools` এবং **Responses API-এর ফ্ল্যাট ফরম্যাটে** — `name`, `description`এবং `parameters` শীর্ষ-স্তরে (এর অধীনে নেস্ট করা নয় `function`).
- মডেল কোনো টুল কল করতে বললে, আপনার অ্যাপে সেটি চালান এবং পরবর্তী অনুরোধে টুলের ফলাফল একটি `function_call_output` আইটেম হিসেবে অন্তর্ভুক্ত করুন `input`.
- স্কিমা ন্যূনতম রাখুন; চালানোর আগে ইনপুট যাচাই করুন।
- ব্যবহার করার সময় `strict: true`সব property-কে অবশ্যই `required` তালিকাভুক্ত করতে হবে এবং `additionalProperties: false` বাধ্যতামূলক।

> **⚠️ `pydantic_function_tool()` সামঞ্জস্যপূর্ণ নয়**: টি `openai.pydantic_function_tool()` helper এখনও পুরোনো Chat Completions-এর নেস্টেড ফরম্যাট তৈরি করে (`{"type": "function", "function": {"name": ...}}`)। এটি ব্যবহার করবেন না `responses.create()`এর সঙ্গে। টুলের স্কিমা হাতে সংজ্ঞায়িত করুন অথবা আউটপুট ফ্ল্যাট করার জন্য wrapper লিখুন।

### টুল সংজ্ঞার ফরম্যাট

Responses API ব্যবহার করে **ফ্ল্যাট** টুল ফরম্যাট — `name`, `description`, `parameters` শীর্ষ-স্তরের key (এর অধীনে নেস্ট করা নয় `function`).

**আগে (Chat Completions — নেস্টেড):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**পরে (Responses API — ফ্ল্যাট):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

সম্পূর্ণ উদাহরণ:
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

ব্যবহার করে `strict: true` (স্কিমা প্রয়োগ):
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

### টুল কলের আদান-প্রদান (ফলাফল চালানো ও ফেরত দেওয়া)

মডেল যখন টুল কলের অনুরোধ করে, ব্যবহার করুন `response.output` আইটেম + `function_call_output` — **নয়** Chat Completions-এর `role: assistant` + `role: tool` প্যাটার্ন।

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

### Few-shot টুল কলের উদাহরণ

টুল কলের few-shot উদাহরণ দেওয়ার সময় `input`ব্যবহার করুন `function_call` এবং `function_call_output` আইটেম। ID অবশ্যই শুরু হতে হবে `fc_`.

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

## ছবির ইনপুট

ছবির কনটেন্ট আইটেমের ধরন বদলে যায় `image_url` এবং `input_image`URL-ও নেস্টেড অবজেক্ট থেকে ফ্ল্যাট স্ট্রিংয়ে বদলে যায়।

### ছবির ইনপুট — আগে (Chat Completions)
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

### ছবির ইনপুট — পরে (Responses API, URL)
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

### ছবির ইনপুট — পরে (Responses API, base64)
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

> **মূল পরিবর্তনগুলো**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (নেস্টেড অবজেক্ট) → `"image_url": "..."` (ফ্ল্যাট স্ট্রিং — HTTPS URL অথবা `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) মাইগ্রেশন

**আগে আপনার MAF সংস্করণ যাচাই করুন** — আপনি MAF 1.0.0+ ব্যবহার করছেন, নাকি 1.0.0-এর আগের beta/rc সংস্করণ, তার ওপর মাইগ্রেশন নির্ভর করে।

যাচাই করতে: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

MAF 1.0.0+-এ, `OpenAIChatClient` **ইতিমধ্যেই Responses API ব্যবহার করে** — মাইগ্রেশনের প্রয়োজন নেই।

কোডবেসে লিগ্যাসি `OpenAIChatCompletionClient` (ব্যবহার করা হলে, যা ব্যবহার করে `chat.completions.create`); সেটি বদলে ব্যবহার করুন `OpenAIChatClient`:

আগে:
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

পরে:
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

### MAF 1.0.0-এর আগের (beta/rc রিলিজ)

1.0.0-এর আগের MAF-এ, `OpenAIChatClient` Chat Completions ব্যবহার করত। আপগ্রেড করুন `agent-framework-openai>=1.0.0` যেখানে `OpenAIChatClient` ডিফল্টভাবে Responses API ব্যবহার করে।

> **দ্রষ্টব্য**: টি `Agent`, `MCPStreamableHTTPTool`এবং অন্যান্য MAF API অপরিবর্তিত থাকে — শুধু ক্লায়েন্ট ক্লাসের import ও instantiation বদলায়।

## LangChain (`langchain-openai`) মাইগ্রেশন

যোগ করুন `use_responses_api=True` থেকে `ChatOpenAI()`এছাড়াও message content অ্যাক্সেস পরিবর্তন করুন `.content` থেকে `.text`.

আগে:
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

পরে:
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

> **মূল পরিবর্তনগুলো**: (1) `use_responses_api=True` কনস্ট্রাক্টরে, (2) `.content` → `.text` response message-এ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->