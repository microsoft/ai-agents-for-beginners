# Responses API ಚೀಟ್ ಶೀಟ್ (Python + Azure OpenAI)

> ಕೆಳಗಿನ ಎಲ್ಲಾ ಕೋಡ್ ತುಣುಕುಗಳು `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` ಮತ್ತು `client` ಈಗಾಗಲೇ ಪ್ರಾರಂಭಿಸಲಾಗಿದೆ ಎಂದು ಊಹಿಸುತ್ತವೆ (ಕ್ಲೈಂಟ್ ಸೆಟಪ್ ನೋಡಿ).

## ಮೂಲ ವಿನಂತಿ
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## ಕ್ಲೈಂಟ್ ಸೆಟಪ್ — EntraID (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)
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

## ಕ್ಲೈಂಟ್ ಸೆಟಪ್ — API ಕೀ
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## ಅಸಿಂಕ್ ಕ್ಲೈಂಟ್ ಸೆಟಪ್ — EntraID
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

## ಸ್ಪಷ್ಟ tenant ಹೊಂದಿರುವ ಅಸಿಂಕ್ ಕ್ಲೈಂಟ್ ಸೆಟಪ್ — EntraID (ಬಹು-tenant)

Azure OpenAI ಸಂಪನ್ಮೂಲವು ಡೀಫಾಲ್ಟ್‌ಗಿಂತ **ಬೇರೆ tenant** ನಲ್ಲಿ ಇರುವಾಗ, credential‌ಗೆ `tenant_id` ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ರವಾನಿಸಿ. ಡೆವಲಪರ್‌ನ ಹೋಮ್ tenant ಸಂಪನ್ಮೂಲದ tenant‌ಗಿಂತ ಭಿನ್ನವಾಗಿರುವ dev/ಮತ್ತು test ಸಂದರ್ಭಗಳಲ್ಲಿ ಇದು ಸಾಮಾನ್ಯವಾಗಿದೆ.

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

## ಅಸಿಂಕ್ ಕ್ಲೈಂಟ್ ವಲಸೆ — ಮೊದಲು/ನಂತರ

ಮೊದಲು (ಹಳೆಯದಾಗಿದೆ):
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

ನಂತರ:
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

## ಪೂರ್ಣ sync ವಲಸೆ — ಮೊದಲು/ನಂತರ

ಮೊದಲು (ಹಳೆಯದು — Azure OpenAI Chat Completions):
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

ನಂತರ (Responses API — Azure OpenAI v1 ಎಂಡ್‌ಪಾಯಿಂಟ್):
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

## ಸ್ಟ್ರೀಮಿಂಗ್ (sync)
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

## ಸ್ಟ್ರೀಮಿಂಗ್ (async)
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

## ವೆಬ್ ಆ್ಯಪ್ ಸ್ಟ್ರೀಮಿಂಗ್ — ಬ್ಯಾಕೆಂಡ್‌ನಿಂದ ಫ್ರಂಟ್‌ಎಂಡ್‌ಗೆ ಡೇಟಾ ರೂಪ

SSE ಸ್ಟ್ರೀಮಿಂಗ್ ಮಾಡುವ ವೆಬ್ ಆ್ಯಪ್ ಅನ್ನು ವಲಸೆ ಮಾಡುವಾಗ/JSONL ಅನ್ನು ಫ್ರಂಟ್‌ಎಂಡ್‌ಗೆ ಕಳುಹಿಸಿದರೆ, **ಬ್ಯಾಕೆಂಡ್ ಸೀರಿಯಲೈಸೇಶನ್ ಸ್ವರೂಪ** ಬದಲಾಗುತ್ತದೆ. ಫ್ರಂಟ್‌ಎಂಡ್‌ನ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪ್ರವೇಶ ವಿಧಾನಗಳನ್ನು ಉಳಿಸುವಂತೆ ಹೊಸ ಬ್ಯಾಕೆಂಡ್ ಔಟ್‌ಪುಟ್ ವಿನ್ಯಾಸಗೊಳಿಸಿ; ಆಗ ಫ್ರಂಟ್‌ಎಂಡ್‌ನಲ್ಲಿ ಯಾವುದೇ ಬದಲಾವಣೆ ಅಗತ್ಯವಿರುವುದಿಲ್ಲ.

**ಮೊದಲು** — Chat Completions ಬ್ಯಾಕೆಂಡ್ ಸಾಮಾನ್ಯವಾಗಿ ಪ್ರತಿ chunk‌ನ `choices[0]` dict ಅನ್ನು ಸೀರಿಯಲೈಸ್ ಮಾಡುತ್ತಿತ್ತು:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
ಫ್ರಂಟ್‌ಎಂಡ್ ಓದುವುದು: `response.delta.content` (choice ಆಬ್ಜೆಕ್ಟ್‌ನಲ್ಲಿರುವ ಆಳವಾದ ಪಥ).

**ನಂತರ** — Responses API ಬ್ಯಾಕೆಂಡ್ ಅದೇ ಫ್ರಂಟ್‌ಎಂಡ್ ಪ್ರವೇಶ ಪಥವನ್ನು ಉಳಿಸುವ ಕನಿಷ್ಠ ಸ್ವರೂಪವನ್ನು ಹೊರಹಾಕುತ್ತದೆ:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
ಫ್ರಂಟ್‌ಎಂಡ್ ಇನ್ನೂ ಓದುವುದು `response.delta.content` — **ಫ್ರಂಟ್‌ಎಂಡ್‌ನಲ್ಲಿ ಯಾವುದೇ ಬದಲಾವಣೆ ಅಗತ್ಯವಿಲ್ಲ**.

> **ಮುಖ್ಯ ಅಂಶ**: Responses API ಸ್ಟ್ರೀಮಿಂಗ್‌ನ ಸ್ವರೂಪ (`event.type` + `event.delta`) Chat Completions‌ನಿಂದ ಮೂಲಭೂತವಾಗಿ ಭಿನ್ನವಾಗಿದೆ (`chunk.choices[0].delta.content`). ಆದರೆ ಬ್ಯಾಕೆಂಡ್‌ನಿಂದ ಫ್ರಂಟ್‌ಎಂಡ್‌ಗೆ ಇರುವ ಒಪ್ಪಂದವನ್ನು ನೀವು ನಿರ್ಧರಿಸಬಹುದು. ಫ್ರಂಟ್‌ಎಂಡ್ ಈಗಾಗಲೇ ನಿರೀಕ್ಷಿಸುವ ರೀತಿಗೆ ಹೊಂದುವಂತೆ ಬ್ಯಾಕೆಂಡ್ ಔಟ್‌ಪುಟ್ ಅನ್ನು ರೂಪಿಸಿ.

## ಸ್ಟ್ರೀಮಿಂಗ್ ಈವೆಂಟ್‌ಗಳ ಕ್ರಮ

ಯಾವಾಗ `stream: true`ಆಗ, API ಈ ಕ್ರಮದಲ್ಲಿ ಈವೆಂಟ್‌ಗಳನ್ನು ಹೊರಹಾಕುತ್ತದೆ:
1. `response.created` – response ಆಬ್ಜೆಕ್ಟ್ ಪ್ರಾರಂಭಗೊಂಡಿತು
2. `response.in_progress` – generation ಪ್ರಾರಂಭವಾಯಿತು
3. `response.output_item.added` – output item ರಚಿಸಲಾಯಿತು
4. `response.content_part.added` – content ಭಾಗ ಪ್ರಾರಂಭವಾಯಿತು
5. `response.output_text.delta` – ಪಠ್ಯದ chunks (ಹಲವು; ಪ್ರತಿಯೊಂದರಲ್ಲಿ `delta: string`)
6. `response.output_text.done` – ಪಠ್ಯ generation ಮುಗಿಯಿತು
7. `response.content_part.done` – content ಭಾಗ ಮುಗಿಯಿತು
8. `response.output_item.done` – output item ಮುಗಿಯಿತು
9. `response.completed` – ಸಂಪೂರ್ಣ response ಮುಗಿದಿದೆ

ಮೂಲ ಪಠ್ಯ ಸ್ಟ್ರೀಮಿಂಗ್‌ಗಾಗಿ, ಇವುಗಳನ್ನು ಮಾತ್ರ ನಿರ್ವಹಿಸಿ `response.output_text.delta` (ಪಠ್ಯದ chunks‌ಗಾಗಿ) ಮತ್ತು `response.completed` (ಮುಗಿದಾಗ).

## ವೆಬ್ ಆ್ಯಪ್‌ಗಳಲ್ಲಿ ಸ್ಟ್ರೀಮಿಂಗ್ ದೋಷ ನಿರ್ವಹಣೆ

ವೆಬ್ ಆ್ಯಪ್‌ನಲ್ಲಿ ಸ್ಟ್ರೀಮಿಂಗ್ ಮಾಡುವಾಗ, async ಪುನರಾವರ್ತನೆಯನ್ನು `try/except` ನಲ್ಲಿ ಸುತ್ತಿ, ದೋಷಗಳನ್ನು JSON ಆಗಿ yield ಮಾಡಿ; ಇದರಿಂದ ಫ್ರಂಟ್‌ಎಂಡ್ ಅವುಗಳನ್ನು ಸರಿಯಾಗಿ ತೋರಿಸಬಹುದು (ಉದಾ., rate limit‌ಗಳು, ತಾತ್ಕಾಲಿಕ ವೈಫಲ್ಯಗಳು):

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

> **ಇದು ಏಕೆ ಮುಖ್ಯ**: Azure OpenAI `429 Too Many Requests` rate limit ಆಗುವಾಗ ಹಿಂತಿರುಗಿಸುತ್ತದೆ. `try/except`ಇಲ್ಲದಿದ್ದರೆ, ಸ್ಟ್ರೀಮಿಂಗ್ ಪ್ರತಿಕ್ರಿಯೆ ಮೌನವಾಗಿ ನಿಂತುಹೋಗುತ್ತದೆ. ಇದಿದ್ದರೆ, ಫ್ರಂಟ್‌ಎಂಡ್‌ಗೆ `{"error": "Too Many Requests"}` ತಲುಪುತ್ತದೆ ಮತ್ತು ಮರುಪ್ರಯತ್ನಿಸಲು ಸೂಚನೆಯನ್ನು ತೋರಿಸಬಹುದು.

## ಸ್ಟ್ರೀಮಿಂಗ್ ಈವೆಂಟ್ ಪ್ರಕಾರಗಳು (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## ಸಂಭಾಷಣೆಯ ಸ್ವರೂಪ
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

## ವಿಷಯ ಫಿಲ್ಟರ್ ದೋಷ ನಿರ್ವಹಣೆ

Chat Completions‌ನಿಂದ Responses APIಗೆ ಬದಲಾಯಿಸಿದಾಗ ದೋಷದ body ರಚನೆ ಬದಲಾಗಿದೆ.

ಮೊದಲು (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

ನಂತರ (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

ಪ್ರಮುಖ ವ್ಯತ್ಯಾಸಗಳು:
- `innererror` wrapper **ಇಲ್ಲ** — ವಿಷಯ ಫಿಲ್ಟರ್ ವಿವರಗಳು ಈಗ `error.body`.
- `content_filter_result` (ಏಕವಚನ) → `content_filters` (ಬಹುವಚನದ array) ಒಳಗೊಂಡಿರುವ `content_filter_results` (ಬಹುವಚನದ) ಪ್ರತಿ ನಮೂದಿನೊಳಗೆ.
- ಪ್ರತಿಯೊಂದು ನಮೂದಿನಲ್ಲಿ `content_filters` ಇವುಗಳನ್ನು ಒಳಗೊಂಡಿದೆ `blocked`, `source_type`, ಮತ್ತು `content_filter_results` ಪ್ರತಿ ವರ್ಗದ ವಿವರಗಳೊಂದಿಗೆ (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Responses API ವಿಷಯ ಫಿಲ್ಟರ್ ದೋಷದ ಸಂಪೂರ್ಣ body ಸ್ವರೂಪ:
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

## ಕಚ್ಚಾ HTTP ವಲಸೆ (requests/httpx)

SDK ಬಳಸುವ ಬದಲು ಆ್ಯಪ್ ನೇರವಾಗಿ Azure OpenAI REST ಅನ್ನು ಕರೆದರೆ:

ಮೊದಲು (Chat Completions):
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

ನಂತರ (Responses API):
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

> **ಗಮನಿಸಿ**: `output_text` ಎಂಬುದು Python SDKಯ `Response` ಆಬ್ಜೆಕ್ಟ್‌ನಲ್ಲಿರುವ ಅನುಕೂಲಕರ property. ಕಚ್ಚಾ REST JSON ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಮೇಲ್ಮಟ್ಟದ `output_text` field ಇರುವುದಿಲ್ಲ — ಪಠ್ಯವು `output[0].content[0].text`.

## ಬಹು-ತಿರುವಿನ ಸಂಭಾಷಣೆ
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

ವಿಷಯ-ಪ್ರಕಾರದ ಬಹು-ತಿರುವಿನ ಸಂಭಾಷಣೆ (ಸ್ಪಷ್ಟ `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### ಮೂಲಕ ಬಹು-ತಿರುವಿನ ಸಂಭಾಷಣೆ `previous_response_id` (ಪರ್ಯಾಯ)

ಸಂಭಾಷಣೆಯ array ಅನ್ನು ನೀವೇ ನಿರ್ವಹಿಸುವ ಬದಲು, ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಸರಪಳಿಯಾಗಿ ಜೋಡಿಸಬಹುದು
ಬಳಸಿ ಸರ್ವರ್-ಬದಿಯಲ್ಲಿ `previous_response_id`. API ಪ್ರತಿ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಸಂಗ್ರಹಿಸುತ್ತದೆ ಮತ್ತು
ಹಿಂದಿನ ತಿರುವುಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಮುಂಚೆ ಸೇರಿಸುತ್ತದೆ.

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

**ಯಾವುದನ್ನು ಯಾವಾಗ ಬಳಸಬೇಕು:**

| ವಿಧಾನ | ಅನುಕೂಲಗಳು | ಅನಾನುಕೂಲಗಳು |
|---|---|---|
| `input` array (ಕೈಯಾರೆ) | ಇತಿಹಾಸದ ಮೇಲೆ ಸಂಪೂರ್ಣ ನಿಯಂತ್ರಣ; ಅದನ್ನು ಕಡಿತಗೊಳಿಸಬಹುದು ಅಥವಾ/ಸಾರಾಂಶಗೊಳಿಸಬಹುದು; ಸರ್ವರ್-ಬದಿಯ ಸಂಗ್ರಹಣೆ ಅಗತ್ಯವಿಲ್ಲ (`store=False`) | ಹೆಚ್ಚು ಕೋಡ್; array ಅನ್ನು ನೀವೇ ನಿರ್ವಹಿಸಬೇಕು |
| `previous_response_id` | ಸರಳವಾದ ಕೋಡ್; ಸ್ವಯಂಚಾಲಿತ ಸರಪಳೀಕರಣ | ಅಗತ್ಯವಿದೆ `store=True` (ಡೀಫಾಲ್ಟ್); ಸಂಭಾಷಣೆ ಸರ್ವರ್‌ನಲ್ಲಿ ಸಂಗ್ರಹವಾಗುತ್ತದೆ; ತಿರುವುಗಳ ನಡುವೆ ಇತಿಹಾಸವನ್ನು ಬದಲಾಯಿಸಲಾಗುವುದಿಲ್ಲ |

> **ವಲಸೆ ಸೂಚನೆ:** ಹೆಚ್ಚಿನ Chat Completions ಆ್ಯಪ್‌ಗಳು ತಮ್ಮದೇ message array ಅನ್ನು ಈಗಾಗಲೇ ನಿರ್ವಹಿಸುತ್ತವೆ; ಆದ್ದರಿಂದ `input` arrayಗೆ ಪರಿವರ್ತಿಸುವುದು ಹೆಚ್ಚು ನೇರವಾದ 1:1 ವಲಸೆಯಾಗಿದೆ. ಹೊಸ ಕೋಡ್‌ಗಾಗಿ ಅಥವಾ ಸಂಭಾಷಣೆಯ ಇತಿಹಾಸವನ್ನು ಬದಲಾಯಿಸುವ ಅಗತ್ಯವಿಲ್ಲದಿದ್ದಾಗ `previous_response_id` ಬಳಸಿ.

## O-series reasoning ಮಾದರಿಗಳು (o1, o3-mini, o3, o4-mini)

Responses APIಗೆ ವಲಸೆ ಮಾಡುವಾಗ O-series ಮಾದರಿಗಳಿಗೆ ವಿಶಿಷ್ಟವಾದ parameter ಮಿತಿಗಳಿವೆ.

### O-series‌ಗಾಗಿ parameter ಮ್ಯಾಪಿಂಗ್

| Chat Completions (o-series) | Responses API | ಟಿಪ್ಪಣಿಗಳು |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | ಹೆಚ್ಚಿನ (4096+) ಮೌಲ್ಯವನ್ನು ಹೊಂದಿಸಿ — reasoning token‌ಗಳು ಮಿತಿಯೊಳಗೆ ಎಣಿಕೆಯಾಗುತ್ತವೆ |
| `reasoning_effort` | `reasoning.effort` | ಇದ್ದರೆ ಹಾಗೆಯೇ ಉಳಿಸಿ (ಕಡಿಮೆ/ಮಧ್ಯಮ/ಹೆಚ್ಚು) |
| `temperature` | ತೆಗೆದುಹಾಕಿ ಅಥವಾ ಇದಕ್ಕೆ ಹೊಂದಿಸಿ `1` | O-series ಸ್ವೀಕರಿಸುವುದು `1` |
| `top_p` | ತೆಗೆದುಹಾಕಿ | O-series‌ನಲ್ಲಿ ಬೆಂಬಲಿತವಲ್ಲ |
| `seed` | ತೆಗೆದುಹಾಕಿ | Responses APIಯಲ್ಲಿ ಬೆಂಬಲಿತವಲ್ಲ |

### O-series — ಮೊದಲು/ನಂತರ

ಮೊದಲು (O-series ಹೊಂದಿರುವ Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

ನಂತರ (Responses API):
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

> **ಗಮನಿಸಿ**: O-series ಮಾದರಿಗಳು ಪಠ್ಯ deltaಗಳನ್ನು ಹೊರಹಾಕುವ ಮೊದಲು reasoning ನಡೆಯುವಾಗ ಔಟ್‌ಪುಟ್ ಅನ್ನು ತಡೆಹಿಡಿಯಬಹುದು. ಸ್ಟ್ರೀಮಿಂಗ್ ಕೆಲಸ ಮಾಡುತ್ತದೆ, ಆದರೆ ಮೊದಲ `response.output_text.delta` ಈವೆಂಟ್ GPT ಮಾದರಿಗಳಿಗಿಂತ ಹೆಚ್ಚು ವಿಳಂಬವಾಗಿ ಬರಬಹುದು.

## reasoning token‌ಗಳನ್ನು ಪ್ರವೇಶಿಸುವುದು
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

> **ಮುಖ್ಯ**: ಬಳಸಿ `max_output_tokens=1000` (50–200 ಅಲ್ಲ) reasoning ಮಾದರಿಗಳ ಆಂತರಿಕ reasoning ಪ್ರಕ್ರಿಯೆಯನ್ನು ಪರಿಗಣಿಸಲು. ಅಂತಿಮ ಔಟ್‌ಪುಟ್ ರಚಿಸುವ ಮೊದಲು ಮಾದರಿ ಆಂತರಿಕವಾಗಿ reasoning token‌ಗಳನ್ನು ಬಳಸುತ್ತದೆ.

## ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್ — JSON Schema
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

## ಟೂಲ್ ಬಳಕೆ

- ನಲ್ಲಿ ಫಂಕ್ಷನ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ `tools` ಜೊತೆಗೆ **ಸರಳೀಕೃತ Responses API ಸ್ವರೂಪ** — `name`, `description`ಮತ್ತು `parameters` ಮೇಲ್ಮಟ್ಟದಲ್ಲಿ (ಅಡಿಯಲ್ಲಿ ಗೂಡುಗೊಳಿಸದೆ `function`).
- ಮಾದರಿ ಟೂಲ್ ಕರೆಯಲು ಕೇಳಿದಾಗ, ಅದನ್ನು ನಿಮ್ಮ ಆ್ಯಪ್‌ನಲ್ಲಿ ಕಾರ್ಯಗತಗೊಳಿಸಿ ಮತ್ತು ಮುಂದಿನ ವಿನಂತಿಯಲ್ಲಿ ಟೂಲ್ ಫಲಿತಾಂಶವನ್ನು `function_call_output` ಒಳಗಿನ item ಆಗಿ ಸೇರಿಸಿ `input`.
- schemaಗಳನ್ನು ಸರಳವಾಗಿಡಿ; ಕಾರ್ಯಗತಗೊಳಿಸುವ ಮೊದಲು ಇನ್‌ಪುಟ್‌ಗಳನ್ನು ಮೌಲ್ಯೀಕರಿಸಿ.
- ಬಳಸುವಾಗ `strict: true`, ಎಲ್ಲಾ properties‌ಗಳನ್ನು `required` ನಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಬೇಕು ಮತ್ತು `additionalProperties: false` ಕಡ್ಡಾಯವಾಗಿದೆ.

> **⚠️ `pydantic_function_tool()` ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ**: ಈ `openai.pydantic_function_tool()` ಸಹಾಯಕವು ಹಳೆಯ Chat Completions ಗೂಡುಗೊಳಿಸಿದ ಸ್ವರೂಪವನ್ನೇ ರಚಿಸುತ್ತದೆ (`{"type": "function", "function": {"name": ...}}`). ಇದನ್ನು `responses.create()`ಜೊತೆ ಬಳಸಬೇಡಿ. ಟೂಲ್ schemaಗಳನ್ನು ಕೈಯಾರೆ ವ್ಯಾಖ್ಯಾನಿಸಿ ಅಥವಾ ಔಟ್‌ಪುಟ್ ಅನ್ನು ಸಮತಟ್ಟುಗೊಳಿಸಲು wrapper ಬರೆಯಿರಿ.

### ಟೂಲ್ ವ್ಯಾಖ್ಯಾನದ ಸ್ವರೂಪ

Responses API ಬಳಸುವುದು **ಸರಳೀಕೃತ** ಟೂಲ್ ಸ್ವರೂಪ — `name`, `description`, `parameters` ಮೇಲ್ಮಟ್ಟದ ಕೀಗಳಾಗಿವೆ (ಅಡಿಯಲ್ಲಿ ಗೂಡುಗೊಳಿಸದೆ `function`).

**ಮೊದಲು (Chat Completions — ಗೂಡುಗೊಳಿಸಿದ):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**ನಂತರ (Responses API — ಸರಳೀಕೃತ):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

ಪೂರ್ಣ ಉದಾಹರಣೆ:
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

ಬಳಸಿ `strict: true` (schema ಜಾರಿಗೊಳಿಸುವಿಕೆ):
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

### ಟೂಲ್ ಕರೆಯುವಿಕೆ-ಪ್ರತಿಕ್ರಿಯೆ ಸುತ್ತು (ಫಲಿತಾಂಶಗಳನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಿ ಹಿಂತಿರುಗಿಸಿ)

ಮಾದರಿ ಟೂಲ್ ಕರೆಯನ್ನು ಕೇಳಿದಾಗ, ಬಳಸಿ `response.output` items + `function_call_output` — **ಇಲ್ಲ** Chat Completions‌ನ `role: assistant` + `role: tool` ವಿಧಾನ.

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

### Few-shot ಟೂಲ್ ಕರೆ ಉದಾಹರಣೆಗಳು

ನಲ್ಲಿ ಟೂಲ್ ಕರೆಗಳ few-shot ಉದಾಹರಣೆಗಳನ್ನು ಒದಗಿಸುವಾಗ `input`, ಬಳಸಿ `function_call` ಮತ್ತು `function_call_output` items. IDಗಳು ಇದರಿಂದ ಪ್ರಾರಂಭವಾಗಬೇಕು `fc_`.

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

## ಚಿತ್ರ ಇನ್‌ಪುಟ್

ಚಿತ್ರದ content item‌ಗಳ ಪ್ರಕಾರವು `image_url` ಇಂದ `input_image`ಗೆ ಬದಲಾಗುತ್ತದೆ; URL ಕೂಡ ಗೂಡುಗೊಳಿಸಿದ ಆಬ್ಜೆಕ್ಟ್‌ನಿಂದ ಸರಳ string ಆಗಿ ಬದಲಾಗುತ್ತದೆ.

### ಚಿತ್ರ ಇನ್‌ಪುಟ್ — ಮೊದಲು (Chat Completions)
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

### ಚಿತ್ರ ಇನ್‌ಪುಟ್ — ನಂತರ (Responses API, URL)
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

### ಚಿತ್ರ ಇನ್‌ಪುಟ್ — ನಂತರ (Responses API, base64)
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

> **ಪ್ರಮುಖ ಬದಲಾವಣೆಗಳು**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (ಗೂಡುಗೊಳಿಸಿದ ಆಬ್ಜೆಕ್ಟ್) → `"image_url": "..."` (ಸರಳ string — HTTPS URL ಅಥವಾ `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) ವಲಸೆ

**ಮೊದಲು ನಿಮ್ಮ MAF ಆವೃತ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ** — ನೀವು MAF 1.0.0+ ಬಳಸುತ್ತಿದ್ದೀರಾ ಅಥವಾ 1.0.0ಕ್ಕಿಂತ ಹಿಂದಿನ beta/rc ಆವೃತ್ತಿಯಲ್ಲಿದ್ದೀರಾ ಎಂಬುದರ ಮೇಲೆ ವಲಸೆ ಅವಲಂಬಿತವಾಗಿದೆ.

ಪರಿಶೀಲಿಸಲು: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

MAF 1.0.0+ನಲ್ಲಿ, `OpenAIChatClient` **ಈಗಾಗಲೇ Responses API ಬಳಸುತ್ತದೆ** — ವಲಸೆ ಅಗತ್ಯವಿಲ್ಲ.

ಕೋಡ್‌ಬೇಸ್ ಹಳೆಯ `OpenAIChatCompletionClient` (ಅನ್ನು ಬಳಸಿದರೆ, ಅದು `chat.completions.create`)ಬಳಸುವುದರಿಂದ ಅದನ್ನು ಇದರಿಂದ ಬದಲಾಯಿಸಿ `OpenAIChatClient`:

ಮೊದಲು:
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

ನಂತರ:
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

### MAF 1.0.0ಕ್ಕಿಂತ ಹಿಂದಿನದು (beta/rc ಬಿಡುಗಡೆಗಳು)

1.0.0ಕ್ಕಿಂತ ಹಿಂದಿನ MAFನಲ್ಲಿ, `OpenAIChatClient` Chat Completions ಬಳಸುತ್ತಿತ್ತು. ಇದಕ್ಕೆ ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿ `agent-framework-openai>=1.0.0` ಇಲ್ಲಿ `OpenAIChatClient` ಡೀಫಾಲ್ಟ್ ಆಗಿ Responses API ಬಳಸುತ್ತದೆ.

> **ಗಮನಿಸಿ**: ಈ `Agent`, `MCPStreamableHTTPTool`, ಮತ್ತು ಇತರ MAF APIಗಳು ಬದಲಾಗದೆ ಉಳಿಯುತ್ತವೆ — ಕ್ಲೈಂಟ್ ವರ್ಗದ import ಮತ್ತು instantiation ಮಾತ್ರ ಬದಲಾಗುತ್ತದೆ.

## LangChain (`langchain-openai`) ವಲಸೆ

ಸೇರಿಸಿ `use_responses_api=True` ಇದನ್ನು `ChatOpenAI()`ಗೆ. ಜೊತೆಗೆ, message content ಪ್ರವೇಶವನ್ನು ಇದರಿಂದ ನವೀಕರಿಸಿ `.content` ಇದಕ್ಕೆ `.text`.

ಮೊದಲು:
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

ನಂತರ:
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

> **ಪ್ರಮುಖ ಬದಲಾವಣೆಗಳು**: (1) `use_responses_api=True` constructor‌ನಲ್ಲಿ, (2) `.content` → `.text` ಪ್ರತಿಕ್ರಿಯೆಯ message‌ಗಳಲ್ಲಿ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->