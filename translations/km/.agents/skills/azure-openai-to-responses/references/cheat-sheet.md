# សន្លឹកជំនួយ Responses API (Python + Azure OpenAI)

> កូដឧទាហរណ៍ខាងក្រោមទាំងអស់សន្មតថា `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` និង `client` ត្រូវបានចាប់ផ្តើមរួចហើយ (សូមមើលការរៀបចំ client).

## សំណើមូលដ្ឋាន
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## ការរៀបចំ Client — EntraID (បានណែនាំ)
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

## ការរៀបចំ Client — API key
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## ការរៀបចំ Async client — EntraID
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

## ការរៀបចំ Async client — EntraID ជាមួយ tenant ដែលបានកំណត់ជាក់លាក់ (ច្រើន tenant)

នៅពេល resource របស់ Azure OpenAI ស្ថិតនៅក្នុង **tenant ផ្សេង** ពី tenant លំនាំដើម សូមផ្ដល់ `tenant_id` ជាក់លាក់ទៅកាន់ credential។ វាជារឿងធម្មតាក្នុងសេណារីយ៉ូ dev/និង test ដែល tenant ដើមរបស់អ្នកអភិវឌ្ឍន៍ខុសពី tenant របស់ resource។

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

## ការផ្លាស់ប្ដូរ Async client — មុន/ក្រោយ

មុន (លែងប្រើហើយ):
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

ក្រោយ៖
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

## ការផ្លាស់ប្ដូរ Full sync — មុន/ក្រោយ

មុន (ចាស់ — Azure OpenAI Chat Completions):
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

ក្រោយ (Responses API — Azure OpenAI v1 endpoint):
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

## ការផ្សាយជាបន្តបន្ទាប់ (សមកាលកម្ម)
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

## ការផ្សាយជាបន្តបន្ទាប់ (អសមកាលកម្ម)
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

## ការផ្សាយទិន្នន័យក្នុង Web app — ទម្រង់ពី backend ទៅ frontend

នៅពេលផ្លាស់ប្ដូរ web app ដែលផ្សាយ SSE/JSONL ទៅ frontend នោះ **ទម្រង់ serialization របស់ backend** នឹងផ្លាស់ប្ដូរ។ រៀបចំលទ្ធផលថ្មីរបស់ backend ដើម្បីរក្សាលំនាំចូលប្រើដែល frontend មានស្រាប់ ដូច្នេះ frontend មិនចាំបាច់កែប្រែទេ។

**មុន** — ជាទូទៅ backend របស់ Chat Completions បាន serialize chunk នីមួយៗជា `choices[0]` dict៖
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
ការអានរបស់ Frontend៖ `response.delta.content` (ផ្លូវចូលប្រើជ្រៅក្នុង object របស់ choice).

**ក្រោយ** — backend របស់ Responses API បញ្ចេញទម្រង់សាមញ្ញបំផុតដែលរក្សាផ្លូវចូលប្រើដដែលរបស់ frontend៖
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Frontend នៅតែអាន `response.delta.content` — **មិនចាំបាច់កែប្រែ frontend ទេ**.

> **ចំណុចសំខាន់**: ទម្រង់ផ្សាយបន្តរបស់ Responses API (`event.type` + `event.delta`) ខុសគ្នាជាមូលដ្ឋានពី Chat Completions (`chunk.choices[0].delta.content`). ប៉ុន្តែកិច្ចសន្យារវាង backend និង frontend គឺជាអ្វីដែលអ្នកកំណត់បាន។ រៀបចំលទ្ធផល backend ឱ្យត្រូវនឹងអ្វីដែល frontend រំពឹងទុកស្រាប់។

## លំដាប់ព្រឹត្តិការណ៍នៃការផ្សាយបន្ត

នៅពេល `stream: true`API បញ្ចេញព្រឹត្តិការណ៍តាមលំដាប់នេះ៖
1. `response.created` – ចាប់ផ្ដើម object របស់ response
2. `response.in_progress` – ចាប់ផ្ដើមការបង្កើត
3. `response.output_item.added` – បង្កើត output item
4. `response.content_part.added` – ចាប់ផ្ដើម content part
5. `response.output_text.delta` – ផ្នែកអត្ថបទ (មានច្រើន ហើយមួយៗមាន `delta: string`)
6. `response.output_text.done` – បញ្ចប់ការបង្កើតអត្ថបទ
7. `response.content_part.done` – បញ្ចប់ content part
8. `response.output_item.done` – បញ្ចប់ output item
9. `response.completed` – បញ្ចប់ response ទាំងមូល

សម្រាប់ការផ្សាយអត្ថបទមូលដ្ឋាន សូមដោះស្រាយតែ `response.output_text.delta` (សម្រាប់ផ្នែកអត្ថបទ) និង `response.completed` (សម្រាប់ការបញ្ចប់).

## ការដោះស្រាយកំហុសនៃការផ្សាយបន្តក្នុង web app

នៅពេលផ្សាយបន្តក្នុង web app សូមរុំព័ទ្ធការធ្វើ iteration អសមកាលកម្មដោយ `try/except` ហើយបញ្ជូនកំហុសជាទម្រង់ JSON ដើម្បីឱ្យ frontend អាចបង្ហាញវាបានសមរម្យ (ឧ. ការកំណត់អត្រា កំហុសបណ្ដោះអាសន្ន):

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

> **ហេតុអ្វីបានជាវាសំខាន់**: Azure OpenAI ត្រឡប់ `429 Too Many Requests` នៅពេលមានការកំណត់អត្រា។ បើគ្មាន `try/except`ទេ response ដែលកំពុងផ្សាយនឹងឈប់ដោយស្ងាត់ៗ។ បើមានវា frontend នឹងទទួលបាន `{"error": "Too Many Requests"}` ហើយអាចបង្ហាញសំណើឱ្យសាកល្បងម្ដងទៀត។

## ប្រភេទព្រឹត្តិការណ៍នៃការផ្សាយបន្ត (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## ទម្រង់សន្ទនា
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

## ការដោះស្រាយកំហុសតម្រងមាតិកា

រចនាសម្ព័ន្ធតួកំហុសបានផ្លាស់ប្ដូរពី Chat Completions ទៅ Responses API។

មុន (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

ក្រោយ (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

ភាពខុសគ្នាសំខាន់ៗ៖
- `innererror` wrapper ត្រូវបាន **ដកចេញ** — ព័ត៌មានលម្អិតអំពីតម្រងមាតិកាឥឡូវនេះស្ថិតនៅកម្រិតកំពូលនៃ `error.body`.
- `content_filter_result` (ឯកវចនៈ) → `content_filters` (អារេច្រើន) ដែលមាន `content_filter_results` (ច្រើន) នៅក្នុងធាតុនីមួយៗ។
- ធាតុនីមួយៗក្នុង `content_filters` រួមមាន `blocked`, `source_type`និង `content_filter_results` ជាមួយព័ត៌មានលម្អិតតាមប្រភេទនីមួយៗ (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

ទម្រង់ពេញលេញនៃតួកំហុសតម្រងមាតិកា Responses API៖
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

## ការផ្លាស់ប្ដូរ HTTP ផ្ទាល់ (requests/httpx)

ប្រសិនបើកម្មវិធីហៅ Azure OpenAI REST ដោយផ្ទាល់ ជំនួសឱ្យការប្រើ SDK៖

មុន (Chat Completions):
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

ក្រោយ (Responses API):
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

> **ចំណាំ**: `output_text` ជា property ងាយស្រួលប្រើរបស់ object `Response` របស់ Python SDK។ response JSON ពី REST ផ្ទាល់មិនមាន field កម្រិតកំពូល `output_text` ទេ — អត្ថបទស្ថិតនៅក្នុង `output[0].content[0].text`.

## សន្ទនាច្រើនវេន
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

សន្ទនាច្រើនវេនតាមប្រភេទមាតិកា (ជាក់លាក់ `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### សន្ទនាច្រើនវេនតាមរយៈ `previous_response_id` (ជម្រើសផ្សេង)

ជំនួសឱ្យការគ្រប់គ្រងអារេសន្ទនាដោយខ្លួនឯង អ្នកអាចភ្ជាប់ response បន្តគ្នា
នៅផ្នែក server ដោយប្រើ `previous_response_id`. API រក្សាទុក response នីមួយៗ ហើយ
បញ្ចូលវេនមុនៗដោយស្វ័យប្រវត្តិ។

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

**តើគួរប្រើមួយណា:**

| វិធីសាស្ត្រ | គុណសម្បត្តិ | គុណវិបត្តិ |
|---|---|---|
| `input` អារេ (ដោយដៃ) | គ្រប់គ្រងប្រវត្តិបានពេញលេញ; អាចកាត់បន្ថយ/ឬសង្ខេបបាន; មិនត្រូវការការផ្ទុកនៅផ្នែក server (`store=False`) | ត្រូវសរសេរកូដច្រើនជាង; អ្នកគ្រប់គ្រងអារេដោយខ្លួនឯង |
| `previous_response_id` | កូដសាមញ្ញជាង; ភ្ជាប់បន្តដោយស្វ័យប្រវត្តិ | ទាមទារ `store=True` (លំនាំដើម); សន្ទនាត្រូវបានរក្សាទុកនៅផ្នែក server; មិនអាចកែប្រែប្រវត្តិរវាងវេនបាន |

> **ចំណាំអំពីការផ្លាស់ប្ដូរ:** កម្មវិធី Chat Completions ភាគច្រើនគ្រប់គ្រងអារេសាររបស់ខ្លួនរួចហើយ ដូច្នេះការបម្លែងទៅជា `input` អារេ គឺជាការផ្លាស់ប្ដូរដោយផ្ទាល់បែប 1:1 ជាង។ ប្រើ `previous_response_id` សម្រាប់កូដថ្មី ឬនៅពេលដែលអ្នកមិនចាំបាច់កែច្នៃប្រវត្តិសន្ទនា។

## ម៉ូដែលហេតុផលស៊េរី O (o1, o3-mini, o3, o4-mini)

ម៉ូដែលស៊េរី O មានកម្រិតកំណត់ប៉ារ៉ាម៉ែត្រពិសេស នៅពេលផ្លាស់ប្ដូរទៅ Responses API។

### ការផ្គូផ្គងប៉ារ៉ាម៉ែត្រសម្រាប់ស៊េរី O

| Chat Completions (ស៊េរី O) | Responses API | ចំណាំ |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | កំណត់តម្លៃខ្ពស់ (4096+) — token ហេតុផលត្រូវបានរាប់ក្នុងដែនកំណត់ |
| `reasoning_effort` | `reasoning.effort` | ទុកដដែល ប្រសិនបើមាន (ទាប/មធ្យម/ខ្ពស់) |
| `temperature` | ដកចេញ ឬកំណត់ជា `1` | ស៊េរី O ទទួលយកតែ `1` |
| `top_p` | ដកចេញ | មិនគាំទ្រលើស៊េរី O |
| `seed` | ដកចេញ | មិនគាំទ្រក្នុង Responses API |

### ស៊េរី O មុន/ក្រោយ

មុន (Chat Completions ជាមួយស៊េរី O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

ក្រោយ (Responses API):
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

> **ចំណាំ**: ម៉ូដែលស៊េរី O អាចស្តុកលទ្ធផលទុកក្នុងអំឡុងពេលធ្វើហេតុផល មុនពេលបញ្ចេញ text delta។ ការផ្សាយបន្តនៅតែដំណើរការ ប៉ុន្តែ `response.output_text.delta` ព្រឹត្តិការណ៍អាចមកដល់យឺតជាងម៉ូដែល GPT។

## ការចូលប្រើ token ហេតុផល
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

> **សំខាន់**: ប្រើ `max_output_tokens=1000` (មិនមែន 50–200 ទេ) ដើម្បីគិតគូរពីដំណើរការធ្វើហេតុផលខាងក្នុងរបស់ម៉ូដែលហេតុផល។ ម៉ូដែលប្រើ token ហេតុផលនៅខាងក្នុង មុនបង្កើតលទ្ធផលចុងក្រោយ។

## លទ្ធផលមានរចនាសម្ព័ន្ធ — JSON Schema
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

## ការប្រើឧបករណ៍

- កំណត់មុខងារក្នុង `tools` ដោយប្រើទម្រង់ **Responses API រាបស្មើ** — `name`, `description`ហើយ `parameters` នៅកម្រិតកំពូល (មិនមែនដាក់ក្នុង `function`).
- នៅពេលម៉ូដែលស្នើឱ្យហៅឧបករណ៍ សូមប្រតិបត្តិវាក្នុងកម្មវិធីរបស់អ្នក ហើយបញ្ចូលលទ្ធផលឧបករណ៍ក្នុងសំណើបន្ទាប់ជា `function_call_output` item នៅក្នុង `input`.
- រក្សា schema ឱ្យតូចបំផុត; ផ្ទៀងផ្ទាត់ធាតុបញ្ចូលមុនពេលប្រតិបត្តិ។
- នៅពេលប្រើ `strict: true`លក្ខណៈសម្បត្តិទាំងអស់ត្រូវតែមានក្នុង `required` ហើយ `additionalProperties: false` ជាកាតព្វកិច្ច។

> **⚠️ `pydantic_function_tool()` មិនឆបគ្នា**: ឧបករណ៍ `openai.pydantic_function_tool()` helper នៅតែបង្កើតទម្រង់ចាស់ដែលដាក់ជាន់គ្នារបស់ Chat Completions (`{"type": "function", "function": {"name": ...}}`). កុំប្រើវាជាមួយ `responses.create()`។ កំណត់ tool schema ដោយដៃ ឬសរសេរ wrapper ដើម្បីបម្លែងលទ្ធផលឱ្យរាបស្មើ។

### ទម្រង់កំណត់និយមន័យឧបករណ៍

Responses API ប្រើទម្រង់ឧបករណ៍ **រាបស្មើ** — `name`, `description`, `parameters` ជាសោនៅកម្រិតកំពូល (មិនមែនដាក់ជាន់គ្នាក្នុង `function`).

**មុន (Chat Completions — ដាក់ជាន់គ្នា):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**ក្រោយ (Responses API — រាបស្មើ):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

ឧទាហរណ៍ពេញលេញ៖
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

ជាមួយ `strict: true` (ការបង្ខំឱ្យប្រើ schema):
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

### វដ្តទៅមកនៃការហៅឧបករណ៍ (ប្រតិបត្តិ ហើយត្រឡប់លទ្ធផល)

នៅពេលម៉ូដែលស្នើសុំការហៅឧបករណ៍ សូមប្រើ `response.output` items + `function_call_output` — **មិនមែន** លំនាំរបស់ Chat Completions `role: assistant` + `role: tool` ទេ។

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

### ឧទាហរណ៍ few-shot នៃការហៅឧបករណ៍

នៅពេលផ្ដល់ឧទាហរណ៍ few-shot នៃការហៅឧបករណ៍ក្នុង `input`សូមប្រើ `function_call` និង `function_call_output` items។ ID ត្រូវចាប់ផ្ដើមដោយ `fc_`.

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

## ការបញ្ចូលរូបភាព

ធាតុមាតិការូបភាពប្ដូរប្រភេទពី `image_url` ទៅជា `input_image`ហើយ URL ប្ដូរពី object ដែលដាក់ជាន់គ្នាទៅជាខ្សែអក្សររាបស្មើ។

### ការបញ្ចូលរូបភាព — មុន (Chat Completions)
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

### ការបញ្ចូលរូបភាព — ក្រោយ (Responses API, URL)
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

### ការបញ្ចូលរូបភាព — ក្រោយ (Responses API, base64)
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

> **ការផ្លាស់ប្ដូរសំខាន់ៗ**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (object ដែលដាក់ជាន់គ្នា) → `"image_url": "..."` (ខ្សែអក្សររាបស្មើ — ជា URL HTTPS ឬ `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) ការផ្លាស់ប្ដូរ

**ពិនិត្យកំណែ MAF របស់អ្នកជាមុន** — ការផ្លាស់ប្ដូរអាស្រ័យលើថាតើអ្នកប្រើ MAF 1.0.0+ ឬ beta មុន 1.0.0/ឬ rc។

ដើម្បីពិនិត្យ៖ `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

ក្នុង MAF 1.0.0+ `OpenAIChatClient` **ប្រើ Responses API រួចហើយ** — មិនចាំបាច់ផ្លាស់ប្ដូរទេ។

ប្រសិនបើ codebase ប្រើ `OpenAIChatCompletionClient` (ចាស់ ដែលប្រើ `chat.completions.create`)នោះ សូមជំនួសវាដោយ `OpenAIChatClient`:

មុន៖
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

ក្រោយ៖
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

### MAF មុន 1.0.0 (beta/និង rc releases)

ក្នុង MAF មុន 1.0.0 `OpenAIChatClient` ប្រើ Chat Completions។ ធ្វើបច្ចុប្បន្នភាពទៅ `agent-framework-openai>=1.0.0` ដែល `OpenAIChatClient` ប្រើ Responses API តាមលំនាំដើម។

> **ចំណាំ**: ចំណុច `Agent`, `MCPStreamableHTTPTool`និង API ផ្សេងទៀតរបស់ MAF នៅដដែល — មានតែការនាំចូល និងការបង្កើត instance របស់ client class ប៉ុណ្ណោះដែលផ្លាស់ប្ដូរ។

## LangChain (`langchain-openai`) ការផ្លាស់ប្ដូរ

បន្ថែម `use_responses_api=True` ទៅ `ChatOpenAI()`។ ក៏ធ្វើបច្ចុប្បន្នភាពការចូលប្រើមាតិកាសារពី `.content` ទៅជា `.text`.

មុន៖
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

ក្រោយ៖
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

> **ការផ្លាស់ប្ដូរសំខាន់ៗ**: (1) `use_responses_api=True` ក្នុង constructor, (2) `.content` → `.text` លើសារឆ្លើយតប។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->