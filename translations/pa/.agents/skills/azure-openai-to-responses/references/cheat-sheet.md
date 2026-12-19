# Responses API ਦੀ ਚੀਟ ਸ਼ੀਟ (Python + Azure OpenAI)

> ਹੇਠਾਂ ਦਿੱਤੇ ਸਾਰੇ ਸਨਿੱਪਟ ਇਹ ਮੰਨਦੇ ਹਨ ਕਿ `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` ਅਤੇ `client` ਪਹਿਲਾਂ ਹੀ ਸ਼ੁਰੂ ਕੀਤਾ ਹੋਇਆ ਹੈ (ਕਲਾਇੰਟ ਸੈੱਟਅੱਪ ਵੇਖੋ).

## ਮੁੱਢਲੀ ਬੇਨਤੀ
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## ਕਲਾਇੰਟ ਸੈੱਟਅੱਪ — EntraID (ਸਿਫ਼ਾਰਸ਼ੀ)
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

## ਕਲਾਇੰਟ ਸੈੱਟਅੱਪ — API key
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Async ਕਲਾਇੰਟ ਸੈੱਟਅੱਪ — EntraID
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

## ਸਪਸ਼ਟ tenant ਨਾਲ Async ਕਲਾਇੰਟ ਸੈੱਟਅੱਪ — EntraID (ਬਹੁ-tenant)

ਜਦੋਂ Azure OpenAI ਸਰੋਤ **ਵੱਖਰੇ tenant** ਵਿੱਚ ਹੋਵੇ, ਤਾਂ credential ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ `tenant_id` ਦਿਓ। ਇਹ ਵਿਕਾਸ ਅਤੇ/ਟੈਸਟ ਦੇ ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਆਮ ਹੈ ਜਿੱਥੇ ਡਿਵੈਲਪਰ ਦਾ ਹੋਮ tenant ਸਰੋਤ ਵਾਲੇ tenant ਤੋਂ ਵੱਖਰਾ ਹੁੰਦਾ ਹੈ।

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

## Async ਕਲਾਇੰਟ ਮਾਈਗ੍ਰੇਸ਼ਨ — ਪਹਿਲਾਂ/ਬਾਅਦ

ਪਹਿਲਾਂ (ਬਰਤਰਫ਼ ਕੀਤਾ ਗਿਆ):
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

ਬਾਅਦ:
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

## ਪੂਰੀ sync ਮਾਈਗ੍ਰੇਸ਼ਨ — ਪਹਿਲਾਂ/ਬਾਅਦ

ਪਹਿਲਾਂ (ਪੁਰਾਣਾ — Azure OpenAI Chat Completions):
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

ਬਾਅਦ (Responses API — Azure OpenAI v1 ਐਂਡਪੌਇੰਟ):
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

## ਸਟ੍ਰੀਮਿੰਗ (sync)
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

## ਸਟ੍ਰੀਮਿੰਗ (async)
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

## ਵੈੱਬ ਐਪ ਸਟ੍ਰੀਮਿੰਗ — ਬੈਕਐਂਡ ਤੋਂ ਫਰੰਟਐਂਡ ਤੱਕ ਦਾ ਰੂਪ

ਜਦੋਂ SSE ਸਟ੍ਰੀਮ ਕਰਨ ਵਾਲੀ ਵੈੱਬ ਐਪ ਨੂੰ ਮਾਈਗ੍ਰੇਟ ਕਰਦੇ ਹੋ/JSONL ਨੂੰ ਫਰੰਟਐਂਡ ਤੱਕ ਭੇਜਣ ਲਈ, **ਬੈਕਐਂਡ ਸੀਰੀਅਲਾਈਜ਼ੇਸ਼ਨ ਦਾ ਫਾਰਮੈਟ** ਬਦਲ ਜਾਂਦਾ ਹੈ। ਨਵੇਂ ਬੈਕਐਂਡ ਆਉਟਪੁੱਟ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਬਣਾਓ ਕਿ ਫਰੰਟਐਂਡ ਦੇ ਮੌਜੂਦਾ ਪਹੁੰਚਣ ਦੇ ਤਰੀਕੇ ਕਾਇਮ ਰਹਿਣ, ਤਾਂ ਜੋ ਫਰੰਟਐਂਡ ਵਿੱਚ ਕੋਈ ਬਦਲਾਅ ਨਾ ਕਰਨਾ ਪਵੇ।

**ਪਹਿਲਾਂ** — Chat Completions ਬੈਕਐਂਡ ਆਮ ਤੌਰ 'ਤੇ ਹਰੇਕ chunk ਦੀ `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
ਫਰੰਟਐਂਡ ਪੜ੍ਹਦਾ ਸੀ: `response.delta.content` (choice ਆਬਜੈਕਟ ਦੇ ਅੰਦਰਲਾ ਡੂੰਘਾ ਪਾਥ).

**ਬਾਅਦ** — Responses API ਬੈਕਐਂਡ ਉਹੀ ਫਰੰਟਐਂਡ ਪਹੁੰਚ ਕਾਇਮ ਰੱਖਣ ਵਾਲਾ ਘੱਟੋ-ਘੱਟ ਰੂਪ ਭੇਜਦਾ ਹੈ:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
ਫਰੰਟਐਂਡ ਅਜੇ ਵੀ ਪੜ੍ਹਦਾ ਹੈ `response.delta.content` — **ਫਰੰਟਐਂਡ ਵਿੱਚ ਕੋਈ ਬਦਲਾਅ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ**.

> **ਮੁੱਖ ਗੱਲ**: Responses API ਦਾ ਸਟ੍ਰੀਮਿੰਗ ਰੂਪ (`event.type` + `event.delta`) Chat Completions ਤੋਂ ਬੁਨਿਆਦੀ ਤੌਰ 'ਤੇ ਵੱਖਰਾ ਹੈ (`chunk.choices[0].delta.content`). ਪਰ ਬੈਕਐਂਡ ਤੋਂ ਫਰੰਟਐਂਡ ਤੱਕ ਦਾ ਇਕਰਾਰਨਾਮਾ ਤੁਸੀਂ ਖੁਦ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੇ ਹੋ। ਬੈਕਐਂਡ ਆਉਟਪੁੱਟ ਨੂੰ ਫਰੰਟਐਂਡ ਦੀਆਂ ਮੌਜੂਦਾ ਉਮੀਦਾਂ ਮੁਤਾਬਕ ਬਣਾਓ।

## ਸਟ੍ਰੀਮਿੰਗ ਇਵੈਂਟਾਂ ਦਾ ਕ੍ਰਮ

ਜਦੋਂ `stream: true`ਹੁੰਦਾ ਹੈ, ਤਾਂ API ਇਸ ਕ੍ਰਮ ਵਿੱਚ ਇਵੈਂਟ ਭੇਜਦੀ ਹੈ:
1. `response.created` – response ਆਬਜੈਕਟ ਸ਼ੁਰੂ ਕੀਤਾ ਗਿਆ
2. `response.in_progress` – ਜਨਰੇਸ਼ਨ ਸ਼ੁਰੂ ਹੋਈ
3. `response.output_item.added` – ਆਉਟਪੁੱਟ ਆਈਟਮ ਬਣਾਈ ਗਈ
4. `response.content_part.added` – ਸਮੱਗਰੀ ਦਾ ਭਾਗ ਸ਼ੁਰੂ ਹੋਇਆ
5. `response.output_text.delta` – ਟੈਕਸਟ ਦੇ chunks (ਕਈ; ਹਰ ਇੱਕ ਵਿੱਚ `delta: string`)
6. `response.output_text.done` – ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਮੁਕੰਮਲ ਹੋਈ
7. `response.content_part.done` – ਸਮੱਗਰੀ ਦਾ ਭਾਗ ਮੁਕੰਮਲ ਹੋਇਆ
8. `response.output_item.done` – ਆਉਟਪੁੱਟ ਆਈਟਮ ਮੁਕੰਮਲ ਹੋਈ
9. `response.completed` – ਪੂਰਾ response ਮੁਕੰਮਲ ਹੋਇਆ

ਸਧਾਰਨ ਟੈਕਸਟ ਸਟ੍ਰੀਮਿੰਗ ਲਈ, ਸਿਰਫ਼ `response.output_text.delta` (ਟੈਕਸਟ chunks ਲਈ) ਅਤੇ `response.completed` (ਮੁਕੰਮਲ ਹੋਣ ਲਈ).

## ਵੈੱਬ ਐਪਾਂ ਵਿੱਚ ਸਟ੍ਰੀਮਿੰਗ ਦੀਆਂ ਗਲਤੀਆਂ ਸੰਭਾਲਣਾ

ਵੈੱਬ ਐਪ ਵਿੱਚ ਸਟ੍ਰੀਮਿੰਗ ਕਰਦੇ ਸਮੇਂ, async iteration ਨੂੰ `try/except` ਵਿੱਚ ਲਪੇਟੋ ਅਤੇ ਗਲਤੀਆਂ ਨੂੰ JSON ਵਜੋਂ ਭੇਜੋ, ਤਾਂ ਜੋ ਫਰੰਟਐਂਡ ਉਹਨਾਂ ਨੂੰ ਸੁਚੱਜੇ ਢੰਗ ਨਾਲ ਦਿਖਾ ਸਕੇ (ਜਿਵੇਂ ਕਿ ਰੇਟ ਸੀਮਾਵਾਂ, ਅਸਥਾਈ ਨਾਕਾਮੀਆਂ):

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

> **ਇਹ ਕਿਉਂ ਮਹੱਤਵਪੂਰਨ ਹੈ**: Azure OpenAI ਇਹ ਵਾਪਸ ਕਰਦਾ ਹੈ `429 Too Many Requests` ਰੇਟ ਸੀਮਿਤ ਹੋਣ ਵੇਲੇ। `try/except`ਤੋਂ ਬਿਨਾਂ, ਸਟ੍ਰੀਮਿੰਗ response ਚੁੱਪਚਾਪ ਬੰਦ ਹੋ ਜਾਂਦਾ ਹੈ। ਇਸ ਨਾਲ ਫਰੰਟਐਂਡ ਨੂੰ `{"error": "Too Many Requests"}` ਮਿਲਦਾ ਹੈ ਅਤੇ ਉਹ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰਨ ਦਾ ਸੁਨੇਹਾ ਦਿਖਾ ਸਕਦਾ ਹੈ।

## ਸਟ੍ਰੀਮਿੰਗ ਇਵੈਂਟ ਕਿਸਮਾਂ (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## ਗੱਲਬਾਤ ਦਾ ਫਾਰਮੈਟ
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

## ਸਮੱਗਰੀ ਫਿਲਟਰ ਦੀਆਂ ਗਲਤੀਆਂ ਸੰਭਾਲਣਾ

ਗਲਤੀ ਦੇ ਬਾਡੀ ਦਾ ਢਾਂਚਾ Chat Completions ਤੋਂ Responses API ਵਿੱਚ ਬਦਲ ਗਿਆ ਹੈ।

ਪਹਿਲਾਂ (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

ਬਾਅਦ (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

ਮੁੱਖ ਫ਼ਰਕ:
- `innererror` ਰੈਪਰ **ਹਟਾ ਦਿੱਤਾ ਗਿਆ ਹੈ** — ਸਮੱਗਰੀ ਫਿਲਟਰ ਦੇ ਵੇਰਵੇ ਹੁਣ `error.body`.
- `content_filter_result` (ਇਕਵਚਨ) → `content_filters` (ਬਹੁਵਚਨ ਐਰੇ) ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ `content_filter_results` (ਬਹੁਵਚਨ) ਹਰੇਕ ਐਂਟਰੀ ਦੇ ਅੰਦਰ।
- ਵਿੱਚ ਹਰੇਕ ਐਂਟਰੀ `content_filters` ਸ਼ਾਮਲ ਹੈ `blocked`, `source_type`, ਅਤੇ `content_filter_results` ਹਰੇਕ ਸ਼੍ਰੇਣੀ ਦੇ ਵੇਰਵਿਆਂ ਨਾਲ (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Responses API ਦੀ ਗਲਤੀ ਦੇ ਬਾਡੀ ਦਾ ਪੂਰਾ ਰੂਪ:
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

## Raw HTTP ਮਾਈਗ੍ਰੇਸ਼ਨ (requests/httpx)

ਜੇ ਐਪ SDK ਵਰਤਣ ਦੀ ਬਜਾਏ Azure OpenAI REST ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰਦੀ ਹੈ:

ਪਹਿਲਾਂ (Chat Completions):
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

ਬਾਅਦ (Responses API):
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

> **ਨੋਟ**: `output_text` Python SDK ਦੇ `Response` ਆਬਜੈਕਟ ਦੀ ਸੁਵਿਧਾਜਨਕ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ। Raw REST JSON response ਵਿੱਚ ਸਿਖਰ-ਪੱਧਰ ਦਾ `output_text` ਫੀਲਡ ਨਹੀਂ ਹੁੰਦਾ — ਟੈਕਸਟ ਇੱਥੇ ਹੁੰਦਾ ਹੈ `output[0].content[0].text`.

## ਬਹੁ-ਵਾਰੀ ਗੱਲਬਾਤ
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

ਸਮੱਗਰੀ-ਕਿਸਮ ਵਾਲੀ ਬਹੁ-ਵਾਰੀ ਗੱਲਬਾਤ (ਸਪਸ਼ਟ `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### ਰਾਹੀਂ ਬਹੁ-ਵਾਰੀ ਗੱਲਬਾਤ `previous_response_id` (ਵਿਕਲਪ)

ਗੱਲਬਾਤ ਦੀ ਐਰੇ ਨੂੰ ਖੁਦ ਸੰਭਾਲਣ ਦੀ ਬਜਾਏ, ਤੁਸੀਂ responses ਨੂੰ ਲੜੀਵਾਰ ਜੋੜ ਸਕਦੇ ਹੋ
ਸਰਵਰ-ਸਾਈਡ ਉੱਤੇ `previous_response_id`. API ਹਰੇਕ response ਸੰਭਾਲਦੀ ਹੈ ਅਤੇ
ਪਿਛਲੀਆਂ ਵਾਰੀਆਂ ਨੂੰ ਆਪਣੇ ਆਪ ਅੱਗੇ ਜੋੜਦੀ ਹੈ।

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

**ਕਿਹੜਾ ਕਦੋਂ ਵਰਤਣਾ ਹੈ:**

| ਤਰੀਕਾ | ਫ਼ਾਇਦੇ | ਨੁਕਸਾਨ |
|---|---|---|
| `input` ਐਰੇ (ਹੱਥੀਂ) | ਇਤਿਹਾਸ 'ਤੇ ਪੂਰਾ ਕਾਬੂ; ਇਸਨੂੰ ਛੋਟਾ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ/ਸਾਰ ਬਣਾਇਆ ਜਾ ਸਕਦਾ ਹੈ; ਸਰਵਰ-ਸਾਈਡ ਸਟੋਰੇਜ ਦੀ ਲੋੜ ਨਹੀਂ (`store=False`) | ਵਧੇਰੇ ਕੋਡ; ਐਰੇ ਤੁਹਾਨੂੰ ਖੁਦ ਸੰਭਾਲਣੀ ਪੈਂਦੀ ਹੈ |
| `previous_response_id` | ਸਰਲ ਕੋਡ; ਆਪਣੇ ਆਪ ਲੜੀਵਾਰ ਜੋੜਨਾ | ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ `store=True` (ਮੂਲ); ਗੱਲਬਾਤ ਸਰਵਰ-ਸਾਈਡ ਸੰਭਾਲੀ ਜਾਂਦੀ ਹੈ; ਵਾਰੀਆਂ ਦਰਮਿਆਨ ਇਤਿਹਾਸ ਬਦਲਿਆ ਨਹੀਂ ਜਾ ਸਕਦਾ |

> **ਮਾਈਗ੍ਰੇਸ਼ਨ ਨੋਟ:** ਜ਼ਿਆਦਾਤਰ Chat Completions ਐਪਾਂ ਪਹਿਲਾਂ ਹੀ ਆਪਣੀ ਸੁਨੇਹਾ ਐਰੇ ਸੰਭਾਲਦੀਆਂ ਹਨ, ਇਸ ਲਈ `input` ਐਰੇ ਵਿੱਚ ਬਦਲਣਾ 1:1 ਮਾਈਗ੍ਰੇਸ਼ਨ ਦਾ ਹੋਰ ਸਿੱਧਾ ਤਰੀਕਾ ਹੈ। ਵਰਤੋ `previous_response_id` ਨਵੇਂ ਕੋਡ ਲਈ ਜਾਂ ਜਦੋਂ ਗੱਲਬਾਤ ਦਾ ਇਤਿਹਾਸ ਬਦਲਣ ਦੀ ਲੋੜ ਨਾ ਹੋਵੇ।

## O-ਸੀਰੀਜ਼ ਦੇ ਤਰਕ ਮਾਡਲ (o1, o3-mini, o3, o4-mini)

Responses API ਵਿੱਚ ਮਾਈਗ੍ਰੇਟ ਕਰਦੇ ਸਮੇਂ O-ਸੀਰੀਜ਼ ਮਾਡਲਾਂ ਲਈ ਪੈਰਾਮੀਟਰਾਂ ਦੀਆਂ ਖ਼ਾਸ ਪਾਬੰਦੀਆਂ ਹਨ।

### O-ਸੀਰੀਜ਼ ਲਈ ਪੈਰਾਮੀਟਰ ਮੈਪਿੰਗ

| Chat Completions (o-ਸੀਰੀਜ਼) | Responses API | ਨੋਟਸ |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | ਵੱਧ ਸੈੱਟ ਕਰੋ (4096+) — ਤਰਕ ਟੋਕਨ ਸੀਮਾ ਵਿੱਚ ਗਿਣੇ ਜਾਂਦੇ ਹਨ |
| `reasoning_effort` | `reasoning.effort` | ਮੌਜੂਦ ਹੋਣ 'ਤੇ ਜਿਵੇਂ ਦਾ ਤਿਵੇਂ ਰੱਖੋ (ਘੱਟ/ਦਰਮਿਆਨਾ/ਵੱਧ) |
| `temperature` | ਹਟਾਓ ਜਾਂ ਇਸ 'ਤੇ ਸੈੱਟ ਕਰੋ `1` | O-ਸੀਰੀਜ਼ ਸਿਰਫ਼ ਇਹੀ ਸਵੀਕਾਰ ਕਰਦੀ ਹੈ `1` |
| `top_p` | ਹਟਾਓ | O-ਸੀਰੀਜ਼ 'ਤੇ ਸਮਰਥਿਤ ਨਹੀਂ |
| `seed` | ਹਟਾਓ | Responses API ਵਿੱਚ ਸਮਰਥਿਤ ਨਹੀਂ |

### O-ਸੀਰੀਜ਼ — ਪਹਿਲਾਂ/ਬਾਅਦ

ਪਹਿਲਾਂ (o-ਸੀਰੀਜ਼ ਨਾਲ Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

ਬਾਅਦ (Responses API):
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

> **ਨੋਟ**: ਟੈਕਸਟ ਡੈਲਟਾ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ O-ਸੀਰੀਜ਼ ਮਾਡਲ ਤਰਕ ਕਰਦੇ ਸਮੇਂ ਆਉਟਪੁੱਟ ਨੂੰ ਬਫ਼ਰ ਕਰ ਸਕਦੇ ਹਨ। ਸਟ੍ਰੀਮਿੰਗ ਫਿਰ ਵੀ ਕੰਮ ਕਰਦੀ ਹੈ, ਪਰ ਪਹਿਲਾ `response.output_text.delta` ਇਵੈਂਟ GPT ਮਾਡਲਾਂ ਨਾਲੋਂ ਵੱਧ ਦੇਰ ਨਾਲ ਆ ਸਕਦਾ ਹੈ।

## ਤਰਕ ਟੋਕਨਾਂ ਤੱਕ ਪਹੁੰਚ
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

> **ਮਹੱਤਵਪੂਰਨ**: ਵਰਤੋ `max_output_tokens=1000` (50–200 ਨਹੀਂ) ਤਾਂ ਜੋ ਤਰਕ ਮਾਡਲਾਂ ਦੀ ਅੰਦਰੂਨੀ ਤਰਕ ਪ੍ਰਕਿਰਿਆ ਲਈ ਥਾਂ ਰਹੇ। ਅੰਤਿਮ ਆਉਟਪੁੱਟ ਬਣਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਮਾਡਲ ਅੰਦਰੂਨੀ ਤੌਰ 'ਤੇ ਤਰਕ ਟੋਕਨ ਵਰਤਦਾ ਹੈ।

## ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ — JSON Schema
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

## ਟੂਲ ਦੀ ਵਰਤੋਂ

- ਫੰਕਸ਼ਨਾਂ ਨੂੰ `tools` ਵਿੱਚ **ਫਲੈਟ Responses API ਫਾਰਮੈਟ** — `name`, `description`ਵਿੱਚ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ, ਅਤੇ `parameters` ਸਿਖਰਲੇ ਪੱਧਰ 'ਤੇ (ਦੇ ਅੰਦਰ ਨੈਸਟ ਕਰਨ ਦੀ ਬਜਾਏ `function`).
- ਜਦੋਂ ਮਾਡਲ ਕਿਸੇ ਟੂਲ ਨੂੰ ਕਾਲ ਕਰਨ ਲਈ ਕਹੇ, ਤਾਂ ਇਸਨੂੰ ਆਪਣੀ ਐਪ ਵਿੱਚ ਚਲਾਓ ਅਤੇ ਅਗਲੀ ਬੇਨਤੀ ਵਿੱਚ ਟੂਲ ਦਾ ਨਤੀਜਾ ਇੱਕ `function_call_output` ਆਈਟਮ ਵਜੋਂ ਸ਼ਾਮਲ ਕਰੋ `input`.
- ਸਕੀਮਾਵਾਂ ਘੱਟੋ-ਘੱਟ ਰੱਖੋ; ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਇਨਪੁੱਟਾਂ ਦੀ ਜਾਂਚ ਕਰੋ।
- ਵਰਤਦੇ ਸਮੇਂ `strict: true`, ਸਾਰੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਨੂੰ `required` ਵਿੱਚ ਦਰਜ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ ਅਤੇ `additionalProperties: false` ਲਾਜ਼ਮੀ ਹੈ।

> **⚠️ `pydantic_function_tool()` ਅਨੁਕੂਲ ਨਹੀਂ ਹੈ**: ਇਹ `openai.pydantic_function_tool()` ਹੈਲਪਰ ਅਜੇ ਵੀ ਪੁਰਾਣਾ, ਨੈਸਟ ਕੀਤਾ Chat Completions ਫਾਰਮੈਟ ਬਣਾਉਂਦਾ ਹੈ (`{"type": "function", "function": {"name": ...}}`). ਇਸਨੂੰ `responses.create()`ਨਾਲ ਨਾ ਵਰਤੋ। ਟੂਲ ਸਕੀਮਾਵਾਂ ਖੁਦ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ ਜਾਂ ਆਉਟਪੁੱਟ ਨੂੰ ਫਲੈਟ ਕਰਨ ਲਈ ਰੈਪਰ ਲਿਖੋ।

### ਟੂਲ ਪਰਿਭਾਸ਼ਾ ਦਾ ਫਾਰਮੈਟ

Responses API ਇੱਕ **ਫਲੈਟ** ਟੂਲ ਫਾਰਮੈਟ ਵਰਤਦੀ ਹੈ — `name`, `description`, `parameters` ਸਿਖਰਲੇ ਪੱਧਰ ਦੀਆਂ ਕੁੰਜੀਆਂ ਹਨ (ਦੇ ਅੰਦਰ ਨੈਸਟ ਨਹੀਂ ਹਨ `function`).

**ਪਹਿਲਾਂ (Chat Completions — ਨੈਸਟ ਕੀਤਾ):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**ਬਾਅਦ (Responses API — ਫਲੈਟ):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

ਪੂਰੀ ਉਦਾਹਰਨ:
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

ਨਾਲ `strict: true` (ਸਕੀਮਾ ਲਾਗੂ ਕਰਨਾ):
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

### ਟੂਲ ਕਾਲ ਦਾ ਆਉਣਾ-ਜਾਣਾ (ਨਤੀਜੇ ਚਲਾਓ ਅਤੇ ਵਾਪਸ ਕਰੋ)

ਜਦੋਂ ਮਾਡਲ ਟੂਲ ਕਾਲ ਦੀ ਬੇਨਤੀ ਕਰੇ, ਤਾਂ ਵਰਤੋ `response.output` ਆਈਟਮਾਂ + `function_call_output` — **ਨਹੀਂ** Chat Completions ਵਾਲਾ `role: assistant` + `role: tool` ਤਰੀਕਾ।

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

### Few-shot ਟੂਲ ਕਾਲ ਉਦਾਹਰਨਾਂ

ਜਦੋਂ `input`ਵਿੱਚ ਟੂਲ ਕਾਲਾਂ ਦੀਆਂ few-shot ਉਦਾਹਰਨਾਂ ਦਿੰਦੇ ਹੋ, ਤਾਂ `function_call` ਅਤੇ `function_call_output` ਆਈਟਮਾਂ ਵਰਤੋ। IDs ਦੀ ਸ਼ੁਰੂਆਤ ਇਸ ਨਾਲ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ `fc_`.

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

## ਚਿੱਤਰ ਇਨਪੁੱਟ

ਚਿੱਤਰ ਸਮੱਗਰੀ ਆਈਟਮਾਂ ਦੀ ਕਿਸਮ `image_url` ਤੋਂ `input_image`ਵਿੱਚ ਬਦਲ ਜਾਂਦੀ ਹੈ, ਅਤੇ URL ਨੈਸਟ ਕੀਤੇ ਆਬਜੈਕਟ ਤੋਂ ਫਲੈਟ ਸਤਰ ਬਣ ਜਾਂਦਾ ਹੈ।

### ਚਿੱਤਰ ਇਨਪੁੱਟ — ਪਹਿਲਾਂ (Chat Completions)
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

### ਚਿੱਤਰ ਇਨਪੁੱਟ — ਬਾਅਦ (Responses API, URL)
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

### ਚਿੱਤਰ ਇਨਪੁੱਟ — ਬਾਅਦ (Responses API, base64)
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

> **ਮੁੱਖ ਬਦਲਾਅ**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (ਨੈਸਟ ਕੀਤਾ ਆਬਜੈਕਟ) → `"image_url": "..."` (ਫਲੈਟ ਸਤਰ — HTTPS URL ਜਾਂ `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) ਮਾਈਗ੍ਰੇਸ਼ਨ

**ਪਹਿਲਾਂ ਆਪਣਾ MAF ਵਰਜਨ ਜਾਂਚੋ** — ਮਾਈਗ੍ਰੇਸ਼ਨ ਇਸ ਗੱਲ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ ਕਿ ਤੁਸੀਂ MAF 1.0.0+ ਵਰਤ ਰਹੇ ਹੋ ਜਾਂ 1.0.0 ਤੋਂ ਪਹਿਲਾਂ ਵਾਲਾ ਬੀਟਾ/rc.

ਜਾਂਚਣ ਲਈ: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

MAF 1.0.0+ ਵਿੱਚ, `OpenAIChatClient` **ਪਹਿਲਾਂ ਹੀ Responses API ਵਰਤਦਾ ਹੈ** — ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੀ ਲੋੜ ਨਹੀਂ।

ਜੇ ਕੋਡਬੇਸ ਪੁਰਾਣਾ `OpenAIChatCompletionClient` (ਵਰਤਦਾ ਹੈ, ਜੋ `chat.completions.create`)ਵਰਤਦਾ ਹੈ, ਤਾਂ ਇਸਨੂੰ `OpenAIChatClient`:

ਪਹਿਲਾਂ:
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

ਬਾਅਦ:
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

### MAF 1.0.0 ਤੋਂ ਪਹਿਲਾਂ (ਬੀਟਾ/rc ਰਿਲੀਜ਼ਾਂ)

1.0.0 ਤੋਂ ਪਹਿਲਾਂ ਵਾਲੇ MAF ਵਿੱਚ, `OpenAIChatClient` Chat Completions ਵਰਤਦਾ ਸੀ। ਅੱਪਗ੍ਰੇਡ ਕਰੋ `agent-framework-openai>=1.0.0` ਜਿੱਥੇ `OpenAIChatClient` ਮੂਲ ਰੂਪ ਵਿੱਚ Responses API ਵਰਤਦਾ ਹੈ।

> **ਨੋਟ**: ਇਹ `Agent`, `MCPStreamableHTTPTool`, ਅਤੇ ਹੋਰ MAF API ਬਦਲੇ ਨਹੀਂ ਹਨ — ਸਿਰਫ਼ ਕਲਾਇੰਟ ਕਲਾਸ ਦਾ ਆਯਾਤ ਅਤੇ ਉਸਦੀ ਇੰਸਟੈਂਸ਼ੀਏਸ਼ਨ ਬਦਲਦੇ ਹਨ।

## LangChain (`langchain-openai`) ਮਾਈਗ੍ਰੇਸ਼ਨ

ਜੋੜੋ `use_responses_api=True` ਨੂੰ `ChatOpenAI()`ਨੂੰ ਵੀ ਅੱਪਡੇਟ ਕਰੋ। ਸੁਨੇਹੇ ਦੀ ਸਮੱਗਰੀ ਤੱਕ ਪਹੁੰਚ `.content` ਤੋਂ `.text`.

ਪਹਿਲਾਂ:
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

ਬਾਅਦ:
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

> **ਮੁੱਖ ਬਦਲਾਅ**: (1) `use_responses_api=True` ਕੰਸਟਰਕਟਰ ਵਿੱਚ, (2) `.content` → `.text` response ਸੁਨੇਹਿਆਂ 'ਤੇ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->