# Responses API အမြန်ကိုးကားစာရွက် (Python + Azure OpenAI)

> အောက်ပါ ကုဒ်အတိုများအားလုံးတွင် `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` နှင့် `client` ကို စတင်ပြင်ဆင်ထားပြီးဖြစ်သည်ဟု ယူဆထားသည် (client စတင်ပြင်ဆင်ပုံကို ကြည့်ပါ).

## အခြေခံတောင်းဆိုမှု
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Client စတင်ပြင်ဆင်ခြင်း — EntraID (အကြံပြုထားသည်)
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

## Client စတင်ပြင်ဆင်ခြင်း — API key
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Async client စတင်ပြင်ဆင်ခြင်း — EntraID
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

## Async client စတင်ပြင်ဆင်ခြင်း — သတ်မှတ်ထားသော tenant ဖြင့် EntraID (tenant အများအပြား)

Azure OpenAI resource သည် မူလသတ်မှတ်ထားသော **tenant နှင့် မတူသော** အခါ၊ credential သို့ `tenant_id` ကို အတိအလင်းပေးပါ။ ဤအခြေအနေသည် developer ၏ ကိုယ်ပိုင် tenant နှင့် resource ၏ tenant မတူသည့်/dev/test အခြေအနေများတွင် အဖြစ်များသည်။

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

## Async client ပြောင်းရွှေ့ခြင်း — ယခင်/နောက်ပိုင်း

ယခင် (အသုံးပြုရန် မထောက်ခံတော့သော):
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

နောက်ပိုင်း-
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

## Sync အပြည့်အစုံ ပြောင်းရွှေ့ခြင်း — ယခင်/နောက်ပိုင်း

ယခင် (ဟောင်း — Azure OpenAI Chat Completions):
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

နောက်ပိုင်း (Responses API — Azure OpenAI v1 endpoint):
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

## Streaming (sync)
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

## Streaming (async)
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

## Web app streaming — backend မှ frontend သို့ ပုံစံ

SSE ကို stream လုပ်သည့် web app တစ်ခုကို/frontend သို့ JSONL ပို့သည့်ပုံစံမှ ပြောင်းရွှေ့ရာတွင် **backend ၏ serialization ပုံစံ** ပြောင်းလဲသွားသည်။ Frontend ပြောင်းလဲစရာမလိုစေရန်၊ frontend ၏ လက်ရှိအသုံးပြုပုံများကို မပြောင်းလဲစေသော backend output အသစ်ကို ဒီဇိုင်းဆွဲပါ။

**ယခင်** — Chat Completions backend သည် ပုံမှန်အားဖြင့် အပိုင်းတစ်ခုစီ၏ `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Frontend က ဖတ်သည့်ပုံစံ- `response.delta.content` (choice object အတွင်းရှိ နက်ရှိုင်းသော path).

**နောက်ပိုင်း** — Responses API backend သည် frontend က အရင်အသုံးပြုနေသော path အတိုင်း ဆက်လက်ဖတ်ရှုနိုင်စေမည့် အနည်းဆုံးပုံစံကို ထုတ်ပေးသည်-
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Frontend သည် ဆက်လက်ဖတ်ရှုသည် `response.delta.content` — **frontend ကို ပြောင်းလဲစရာမလိုပါ**.

> **အဓိကအချက်**: Responses API streaming ပုံစံသည် (`event.type` + `event.delta`) Chat Completions ပုံစံနှင့် အခြေခံအားဖြင့် လုံးဝကွဲပြားသည် (`chunk.choices[0].delta.content`). သို့သော် backend မှ frontend သို့ ချိတ်ဆက်သည့် စာချုပ်ပုံစံကို သင်ကိုယ်တိုင် သတ်မှတ်နိုင်သည်။ Frontend က လက်ရှိမျှော်လင့်ထားသည့်ပုံစံနှင့် ကိုက်ညီအောင် backend output ကို ပုံဖော်ပါ။

## Streaming event အစီအစဉ်

အခါ `stream: true`, API သည် event များကို အောက်ပါအစီအစဉ်အတိုင်း ထုတ်ပေးသည်-
1. `response.created` – response object ကို စတင်ဖန်တီးသည်
2. `response.in_progress` – generation စတင်သည်
3. `response.output_item.added` – output item ကို ဖန်တီးသည်
4. `response.content_part.added` – content အပိုင်းကို စတင်သည်
5. `response.output_text.delta` – text အပိုင်းများ (အများအပြားရှိပြီး တစ်ခုစီတွင် `delta: string`)
6. `response.output_text.done` – text generation ပြီးဆုံးသည်
7. `response.content_part.done` – content အပိုင်း ပြီးဆုံးသည်
8. `response.output_item.done` – output item ပြီးဆုံးသည်
9. `response.completed` – response တစ်ခုလုံး ပြီးဆုံးသည်

အခြေခံ text streaming အတွက်၊ `response.output_text.delta` (text အပိုင်းများအတွက်) နှင့် `response.completed` (ပြီးဆုံးမှုအတွက်).

## Web app များတွင် streaming အမှားများကို ကိုင်တွယ်ခြင်း

Web app တစ်ခုတွင် stream လုပ်သည့်အခါ async iteration ကို `try/except` အတွင်း ထည့်ပတ်ပြီး frontend က အမှားများကို အဆင်ပြေစွာ ပြသနိုင်ရန် ၎င်းတို့ကို JSON အဖြစ် ထုတ်ပေးပါ (ဥပမာ rate limit များ၊ ယာယီချို့ယွင်းမှုများ):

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

> **ဤအချက်က အဘယ်ကြောင့် အရေးကြီးသနည်း**: Azure OpenAI သည် rate limit ဖြစ်နေစဉ် `429 Too Many Requests` ကို ပြန်ပေးသည်။ `try/except`မပါလျှင် streaming response သည် အသံတိတ် ရပ်သွားမည်။ ၎င်းပါရှိလျှင် frontend သည် `{"error": "Too Many Requests"}` ကို လက်ခံရရှိပြီး ထပ်မံကြိုးစားရန် အကြောင်းကြားချက်ကို ပြသနိုင်သည်။

## Streaming event အမျိုးအစားများ (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## စကားဝိုင်းပုံစံ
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

## Content filter အမှားကို ကိုင်တွယ်ခြင်း

အမှား၏ body ဖွဲ့စည်းပုံသည် Chat Completions မှ Responses API သို့ ပြောင်းလဲသွားသည်။

ယခင် (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

နောက်ပိုင်း (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

အဓိကကွာခြားချက်များ-
- `innererror` wrapper သည် **မရှိတော့ပါ** — content filter အသေးစိတ်များသည် ယခု `error.body`.
- `content_filter_result` (အနည်းကိန်း) → `content_filters` (အများကိန်း array) ပါဝင်သော `content_filter_results` (အများကိန်း) တစ်ခုစီအတွင်းတွင် ရှိသည်။
- အတွင်းရှိ entry တစ်ခုစီတွင် `content_filters` ပါဝင်သည် `blocked`, `source_type`, နှင့် `content_filter_results` အမျိုးအစားတစ်ခုစီအလိုက် အသေးစိတ်အချက်များ ပါဝင်သည် (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Responses API content filter အမှား body ၏ ပုံစံအပြည့်အစုံ-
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

## Raw HTTP ပြောင်းရွှေ့ခြင်း (requests/httpx)

အကယ်၍ app သည် SDK ကို အသုံးမပြုဘဲ Azure OpenAI REST ကို တိုက်ရိုက်ခေါ်ဆိုပါက-

ယခင် (Chat Completions):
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

နောက်ပိုင်း (Responses API):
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

> **မှတ်ချက်**: `output_text` သည် Python SDK ၏ `Response` object ပေါ်ရှိ အဆင်ပြေစေရန် ထည့်ပေးထားသော property ဖြစ်သည်။ Raw REST JSON response တွင် အပေါ်ဆုံးအဆင့် `output_text` field မပါဝင်ပါ — စာသားသည် `output[0].content[0].text`.

## အလှည့်များစွာပါသော စကားဝိုင်း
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

Content အမျိုးအစားသတ်မှတ်ထားသော အလှည့်များစွာပါ စကားဝိုင်း (အတိအကျ `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### မှတစ်ဆင့် အလှည့်များစွာ `previous_response_id` (အခြားရွေးချယ်စရာ)

စကားဝိုင်း array ကို ကိုယ်တိုင်စီမံမည့်အစား၊ response များကို ချိတ်ဆက်နိုင်သည်
ဆာဗာဘက်တွင် `previous_response_id`. API သည် response တစ်ခုစီကို သိမ်းဆည်းပြီး
ယခင်အလှည့်များကို အလိုအလျောက် ရှေ့တွင် ထည့်ပေးသည်။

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

**မည်သည့်အရာကို ဘယ်အချိန်သုံးမည်:**

| နည်းလမ်း | အားသာချက်များ | အားနည်းချက်များ |
|---|---|---|
| `input` array (ကိုယ်တိုင်) | မှတ်တမ်းကို အပြည့်အဝ ထိန်းချုပ်နိုင်သည်၊ ဖြတ်တောက်နိုင်သည်/အကျဉ်းချုပ်နိုင်သည်၊ ဆာဗာဘက်တွင် သိမ်းဆည်းရန် မလိုပါ (`store=False`) | ကုဒ်ပိုများသည်၊ array ကို ကိုယ်တိုင်စီမံရသည် |
| `previous_response_id` | ကုဒ်ပိုရိုးရှင်းသည်၊ အလိုအလျောက် ချိတ်ဆက်သည် | လိုအပ်သည် `store=True` (မူလသတ်မှတ်ထားသော)၊ စကားဝိုင်းကို ဆာဗာဘက်တွင် သိမ်းဆည်းထားသည်၊ အလှည့်များကြားတွင် မှတ်တမ်းကို ပြင်ဆင်၍မရပါ |

> **ပြောင်းရွှေ့မှု မှတ်ချက်:** Chat Completions app အများစုသည် ကိုယ်ပိုင် message array ကို စီမံပြီးသားဖြစ်သောကြောင့်၊ `input` array သို့ ပြောင်းခြင်းသည် တိုက်ရိုက် 1:1 ပြောင်းရွှေ့မှုဖြစ်သည်။ `previous_response_id` ကုဒ်အသစ်အတွက် သို့မဟုတ် စကားဝိုင်းမှတ်တမ်းကို ပြင်ဆင်ရန် မလိုသည့်အခါ အသုံးပြုပါ။

## O-series reasoning မော်ဒယ်များ (o1, o3-mini, o3, o4-mini)

O-series မော်ဒယ်များကို Responses API သို့ ပြောင်းရွှေ့ရာတွင် သီးခြား parameter ကန့်သတ်ချက်များရှိသည်။

### o-series အတွက် parameter ချိတ်ဆက်ပုံ

| Chat Completions (o-series) | Responses API | မှတ်ချက်များ |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | မြင့်မားသောတန်ဖိုး သတ်မှတ်ပါ (4096+) — reasoning token များကို ကန့်သတ်ချက်ထဲတွင် ထည့်တွက်သည် |
| `reasoning_effort` | `reasoning.effort` | ရှိပါက မပြောင်းဘဲထားပါ (low/medium/high) |
| `temperature` | ဖယ်ရှားပါ သို့မဟုတ် အောက်ပါအတိုင်း သတ်မှတ်ပါ `1` | O-series သည် အောက်ပါတို့ကိုသာ လက်ခံသည် `1` |
| `top_p` | ဖယ်ရှားပါ | O-series တွင် မပံ့ပိုးပါ |
| `seed` | ဖယ်ရှားပါ | Responses API တွင် မပံ့ပိုးပါ |

### O-series — ယခင်/နောက်ပိုင်း

ယခင် (o-series ပါသော Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

နောက်ပိုင်း (Responses API):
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

> **မှတ်ချက်**: O-series မော်ဒယ်များသည် text delta များ မထုတ်ပေးမီ reasoning လုပ်နေစဉ် output ကို ကြားခံသိမ်းဆည်းထားနိုင်သည်။ Streaming သည် ဆက်လက်အလုပ်လုပ်သော်လည်း ပထမ `response.output_text.delta` event သည် GPT မော်ဒယ်များထက် ပိုကြာပြီးမှ ရောက်လာနိုင်သည်။

## Reasoning token များကို ရယူခြင်း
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

> **အရေးကြီးသည်**: အသုံးပြုပါ `max_output_tokens=1000` (50–200 မဟုတ်ပါ) reasoning မော်ဒယ်များ၏ အတွင်းပိုင်း reasoning လုပ်ငန်းစဉ်ကို ထည့်တွက်ရန် ဖြစ်သည်။ နောက်ဆုံး output ကို ထုတ်ပေးမီ မော်ဒယ်သည် reasoning token များကို အတွင်းပိုင်းတွင် အသုံးပြုသည်။

## ဖွဲ့စည်းထားသော output — JSON Schema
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

## Tool အသုံးပြုခြင်း

- function များကို `tools` အတွင်း သတ်မှတ်ပြီး **Responses API ၏ အဆင့်ပြားပုံစံကို အသုံးပြုပါ** — `name`, `description`, ထို့အပြင် `parameters` အပေါ်ဆုံးအဆင့်တွင် (အောက်တွင် အဆင့်ထပ်မံ ထည့်သွင်းထားခြင်း မဟုတ်ဘဲ `function`).
- မော်ဒယ်က tool ကို ခေါ်ရန် တောင်းဆိုသောအခါ၊ သင့် app တွင် ၎င်းကို လုပ်ဆောင်ပြီး နောက်တောင်းဆိုမှုတွင် tool ရလဒ်ကို `function_call_output` အတွင်းရှိ item တစ်ခုအဖြစ် ထည့်သွင်းပါ `input`.
- Schema များကို အနည်းဆုံးထားပါ၊ မလုပ်ဆောင်မီ input များကို စစ်ဆေးပါ။
- ကို အသုံးပြုသည့်အခါ `strict: true`, property အားလုံးကို `required` အတွင်း စာရင်းပြုစုထားရမည်ဖြစ်ပြီး `additionalProperties: false` သည် မဖြစ်မနေလိုအပ်သည်။

> **⚠️ `pydantic_function_tool()` နှင့် ကိုက်ညီမှုမရှိပါ**: သည် `openai.pydantic_function_tool()` helper သည် Chat Completions ၏ အဆင့်ထပ်ထားသော ပုံစံဟောင်းကို ထုတ်ပေးနေဆဲဖြစ်သည် (`{"type": "function", "function": {"name": ...}}`). ၎င်းကို `responses.create()`နှင့် မသုံးပါနှင့်။ Tool schema များကို ကိုယ်တိုင်သတ်မှတ်ပါ၊ သို့မဟုတ် output ကို အဆင့်ပြားပုံစံဖြစ်အောင် wrapper တစ်ခုရေးပါ။

### Tool သတ်မှတ်ပုံစံ

Responses API သည် **အဆင့်ပြားသော** tool ပုံစံကို အသုံးပြုသည် — `name`, `description`, `parameters` သည် အပေါ်ဆုံးအဆင့် key များဖြစ်သည် (အောက်တွင် အဆင့်ထပ်မံ ထည့်သွင်းထားခြင်း မဟုတ်ဘဲ `function`).

**ယခင် (Chat Completions — အဆင့်ထပ်ထားသောပုံစံ):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**နောက်ပိုင်း (Responses API — အဆင့်ပြားပုံစံ):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

ဥပမာအပြည့်အစုံ-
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

ကို အသုံးပြု၍ `strict: true` (schema ကို မဖြစ်မနေလိုက်နာစေခြင်း):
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

### Tool ခေါ်ဆိုမှု အသွားအပြန် (ရလဒ်များကို လုပ်ဆောင်ပြီး ပြန်ပေးရန်)

မော်ဒယ်က tool ခေါ်ဆိုရန် တောင်းဆိုသည့်အခါ၊ `response.output` item များ + `function_call_output` — **မဟုတ်ဘဲ** Chat Completions ၏ `role: assistant` + `role: tool` ပုံစံကို အသုံးပြုပါ။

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

### Few-shot tool ခေါ်ဆိုမှု ဥပမာများ

tool ခေါ်ဆိုမှုများ၏ few-shot ဥပမာများကို `input`တွင် ပေးသည့်အခါ၊ `function_call` နှင့် `function_call_output` item များကို အသုံးပြုပါ။ ID များသည် အောက်ပါတို့ဖြင့် စတင်ရမည် `fc_`.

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

## ပုံထည့်သွင်းမှု

ပုံ content item များ၏ type သည် `image_url` သို့ ပြောင်းလဲသွားပြီး `input_image`, URL သည် အဆင့်ထပ်ထားသော object မှ အဆင့်ပြား string သို့ ပြောင်းလဲသွားသည်။

### ပုံထည့်သွင်းမှု — ယခင် (Chat Completions)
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

### ပုံထည့်သွင်းမှု — နောက်ပိုင်း (Responses API, URL)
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

### ပုံထည့်သွင်းမှု — နောက်ပိုင်း (Responses API, base64)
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

> **အဓိကပြောင်းလဲမှုများ**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (အဆင့်ထပ်ထားသော object) → `"image_url": "..."` (အဆင့်ပြား string — HTTPS URL သို့မဟုတ် `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) ပြောင်းရွှေ့မှု

**အရင်ဆုံး သင့် MAF ဗားရှင်းကို စစ်ဆေးပါ** — သင်အသုံးပြုနေသည့် MAF သည် 1.0.0+ ဖြစ်မဖြစ်၊ သို့မဟုတ် 1.0.0 မတိုင်မီ beta/rc ဖြစ်မဖြစ်ပေါ် မူတည်၍ ပြောင်းရွှေ့မှု ကွဲပြားသည်။

စစ်ဆေးရန်- `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

MAF 1.0.0+ တွင်၊ `OpenAIChatClient` **သည် Responses API ကို အသုံးပြုပြီးဖြစ်သည်** — ပြောင်းရွှေ့ရန် မလိုပါ။

codebase တွင် ဟောင်းနေသော `OpenAIChatCompletionClient` (ကို အသုံးပြုထားပြီး၊ ၎င်းသည် `chat.completions.create`)ကို အသုံးပြုပါက၊ ၎င်းကို `OpenAIChatClient`:

ယခင်-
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

နောက်ပိုင်း-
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

### MAF 1.0.0 မတိုင်မီ (beta/rc ထုတ်ဝေမှုများ)

MAF 1.0.0 မတိုင်မီတွင်၊ `OpenAIChatClient` သည် Chat Completions ကို အသုံးပြုခဲ့သည်။ `agent-framework-openai>=1.0.0` သို့ အဆင့်မြှင့်ပါ၊ ၎င်းတွင် `OpenAIChatClient` သည် မူလအတိုင်း Responses API ကို အသုံးပြုသည်။

> **မှတ်ချက်**: သည် `Agent`, `MCPStreamableHTTPTool`, အခြား MAF API များလည်း မပြောင်းလဲပါ — client class ကို import လုပ်ခြင်းနှင့် instance ဖန်တီးခြင်းသာ ပြောင်းလဲသည်။

## LangChain (`langchain-openai`) ပြောင်းရွှေ့မှု

ကို `use_responses_api=True` သို့ ထည့်ပါ `ChatOpenAI()`. ထို့အပြင် message content ရယူပုံကို `.content` မှ `.text`.

ယခင်-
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

နောက်ပိုင်း-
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

> **အဓိကပြောင်းလဲမှုများ**: (1) `use_responses_api=True` constructor တွင်၊ (2) `.content` → `.text` response message များပေါ်တွင်

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->