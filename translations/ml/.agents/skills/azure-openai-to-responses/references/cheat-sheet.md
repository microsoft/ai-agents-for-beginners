# Responses API ചീറ്റ് ഷീറ്റ് (Python + Azure OpenAI)

> താഴെയുള്ള എല്ലാ കോഡ് സ്നിപ്പറ്റുകളും കരുതുന്നത് `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` യും `client` ഇതിനകം ആരംഭിച്ചിട്ടുണ്ടെന്നാണ് (ക്ലയന്റ് സജ്ജീകരണം കാണുക).

## അടിസ്ഥാന അഭ്യർത്ഥന
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## ക്ലയന്റ് സജ്ജീകരണം — EntraID (ശുപാർശ ചെയ്യുന്നത്)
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

## ക്ലയന്റ് സജ്ജീകരണം — API കീ
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## അസിൻക് ക്ലയന്റ് സജ്ജീകരണം — EntraID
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

## വ്യക്തമായി tenant നൽകിയുള്ള അസിൻക് ക്ലയന്റ് സജ്ജീകരണം — EntraID (മൾട്ടി-ടെനന്റ്)

Azure OpenAI റിസോഴ്‌സ് ഡിഫോൾട്ടിൽ നിന്ന് **വ്യത്യസ്തമായ ഒരു tenant-ൽ** ആണെങ്കിൽ, ക്രെഡൻഷ്യലിന് ഇത് വ്യക്തമായി നൽകുക. ഡെവ് `tenant_id` പരീക്ഷണ സാഹചര്യങ്ങളിൽ ഇത് സാധാരണമാണ്; ഡെവലപ്പറുടെ ഹോം tenant, റിസോഴ്‌സ് tenant-ൽ നിന്ന് വ്യത്യസ്തമായിരിക്കും./പരീക്ഷണ സാഹചര്യങ്ങളിൽ ഇത് സാധാരണമാണ്; ഡെവലപ്പറുടെ ഹോം tenant, റിസോഴ്‌സ് tenant-ൽ നിന്ന് വ്യത്യസ്തമായിരിക്കും.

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

## അസിൻക് ക്ലയന്റ് മൈഗ്രേഷൻ — മുമ്പ്/ശേഷം

മുമ്പ് (ഒഴിവാക്കേണ്ടത്):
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

ശേഷം:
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

## പൂർണ്ണ സിങ്ക് മൈഗ്രേഷൻ — മുമ്പ്/ശേഷം

മുമ്പ് (ലെഗസി — Azure OpenAI Chat Completions):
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

ശേഷം (Responses API — Azure OpenAI v1 എൻഡ്‌പോയിന്റ്):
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

## സ്ട്രീമിംഗ് (സിങ്ക്)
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

## സ്ട്രീമിംഗ് (അസിൻക്)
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

## വെബ് ആപ്പ് സ്ട്രീമിംഗ് — ബാക്കെൻഡിൽ നിന്ന് ഫ്രണ്ടെൻഡിലേക്കുള്ള ഘടന

ഒരു വെബ് ആപ്പ് SSE സ്ട്രീമിംഗ് ചെയ്യുന്ന/JSONL ഫ്രണ്ടെൻഡിലേക്ക് മൈഗ്രേറ്റ് ചെയ്യുമ്പോൾ, **ബാക്കെൻഡ് സീരിയലൈസേഷൻ ഫോർമാറ്റ്** മാറും. ഫ്രണ്ടെൻഡിന്റെ നിലവിലുള്ള ആക്‌സസ് രീതികൾ നിലനിർത്തുന്ന തരത്തിൽ പുതിയ ബാക്കെൻഡ് ഔട്ട്‌പുട്ട് രൂപകൽപ്പന ചെയ്യുക; അങ്ങനെ ഫ്രണ്ടെൻഡിൽ മാറ്റങ്ങളൊന്നും ആവശ്യമില്ല.

**മുമ്പ്** — Chat Completions ബാക്കെൻഡ് സാധാരണയായി ഓരോ ചങ്കിന്റെയും `choices[0]` dict ഇങ്ങനെ സീരിയലൈസ് ചെയ്തിരുന്നു:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
ഫ്രണ്ടെൻഡ് വായിക്കുന്നത്: `response.delta.content` (choice ഒബ്‌ജക്റ്റിനുള്ളിലെ ആഴത്തിലുള്ള പാത).

**ശേഷം** — Responses API ബാക്കെൻഡ്, അതേ ഫ്രണ്ടെൻഡ് ആക്‌സസ് പാത നിലനിർത്തുന്ന ഏറ്റവും കുറഞ്ഞ ഘടന നൽകുന്നു:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
ഫ്രണ്ടെൻഡ് തുടർന്നും വായിക്കുന്നത് `response.delta.content` — **ഫ്രണ്ടെൻഡിൽ മാറ്റങ്ങളൊന്നും ആവശ്യമില്ല**.

> **പ്രധാന കാര്യം**: Responses API സ്ട്രീമിംഗ് ഘടന (`event.type` + `event.delta`) Chat Completions-ൽ നിന്ന് അടിസ്ഥാനപരമായി വ്യത്യസ്തമാണ് (`chunk.choices[0].delta.content`). എന്നാൽ ബാക്കെൻഡിൽ നിന്ന് ഫ്രണ്ടെൻഡിലേക്കുള്ള കരാർ നിങ്ങൾക്ക് നിർവചിക്കാം. ഫ്രണ്ടെൻഡ് ഇതിനകം പ്രതീക്ഷിക്കുന്ന രീതിയോട് പൊരുത്തപ്പെടുന്ന തരത്തിൽ ബാക്കെൻഡ് ഔട്ട്‌പുട്ട് രൂപപ്പെടുത്തുക.

## സ്ട്രീമിംഗ് ഇവന്റ് ക്രമം

എപ്പോൾ `stream: true`, API ഇവന്റുകൾ ഈ ക്രമത്തിൽ പുറപ്പെടുവിക്കുന്നു:
1. `response.created` – response ഒബ്‌ജക്റ്റ് ആരംഭിക്കുന്നു
2. `response.in_progress` – ജനറേഷൻ ആരംഭിച്ചു
3. `response.output_item.added` – ഔട്ട്‌പുട്ട് ഇനം സൃഷ്ടിച്ചു
4. `response.content_part.added` – ഉള്ളടക്ക ഭാഗം ആരംഭിച്ചു
5. `response.output_text.delta` – ടെക്സ്റ്റ് ചങ്കുകൾ (ഒന്നിലധികം; ഓരോന്നിലും `delta: string`)
6. `response.output_text.done` – ടെക്സ്റ്റ് ജനറേഷൻ പൂർത്തിയായി
7. `response.content_part.done` – ഉള്ളടക്ക ഭാഗം പൂർത്തിയായി
8. `response.output_item.done` – ഔട്ട്‌പുട്ട് ഇനം പൂർത്തിയായി
9. `response.completed` – പൂർണ്ണ response പൂർത്തിയായി

അടിസ്ഥാന ടെക്സ്റ്റ് സ്ട്രീമിംഗിന്, ഇവ മാത്രം കൈകാര്യം ചെയ്യുക `response.output_text.delta` (ടെക്സ്റ്റ് ചങ്കുകൾക്കായി) യും `response.completed` (പൂർത്തിയാകുമ്പോൾ).

## വെബ് ആപ്പുകളിലെ സ്ട്രീമിംഗ് പിശക് കൈകാര്യം ചെയ്യൽ

വെബ് ആപ്പിൽ സ്ട്രീം ചെയ്യുമ്പോൾ, അസിൻക് ആവർത്തനം ഇതിൽ പൊതിഞ്ഞ് `try/except` പിശകുകൾ JSON ആയി നൽകുക; അങ്ങനെ ഫ്രണ്ടെൻഡിന് അവ ഭംഗിയായി കാണിക്കാനാകും (ഉദാ., നിരക്ക് പരിധികൾ, താൽക്കാലിക പരാജയങ്ങൾ):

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

> **ഇത് എന്തുകൊണ്ട് പ്രധാനമാണ്**: Azure OpenAI നൽകുന്നത് `429 Too Many Requests` നിരക്ക് നിയന്ത്രണ സമയത്ത്. ഇത് ഇല്ലെങ്കിൽ, `try/except`സ്ട്രീമിംഗ് പ്രതികരണം അറിയിപ്പില്ലാതെ നിലയ്ക്കും. ഇതുണ്ടെങ്കിൽ, ഫ്രണ്ടെൻഡിന് ലഭിക്കുന്നത് `{"error": "Too Many Requests"}` ആണ്; റീട്രൈ ചെയ്യാനുള്ള നിർദ്ദേശം കാണിക്കാനാകും.

## സ്ട്രീമിംഗ് ഇവന്റ് തരങ്ങൾ (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## സംഭാഷണ ഫോർമാറ്റ്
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

## ഉള്ളടക്ക ഫിൽട്ടർ പിശക് കൈകാര്യം ചെയ്യൽ

പിശക് ബോഡിയുടെ ഘടന Chat Completions-ൽ നിന്ന് Responses API-യിലേക്ക് മാറിയിട്ടുണ്ട്.

മുമ്പ് (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

ശേഷം (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

പ്രധാന വ്യത്യാസങ്ങൾ:
- `innererror` റാപ്പർ **ഇല്ലാതായി** — ഉള്ളടക്ക ഫിൽട്ടർ വിശദാംശങ്ങൾ ഇപ്പോൾ `error.body`.
- `content_filter_result` (ഏകവചനമായ) → `content_filters` (ബഹുവചന അറേയിൽ) ഉൾപ്പെടുന്നു; അതിൽ `content_filter_results` (ബഹുവചനമായ) ഓരോ എൻട്രിക്കുള്ളിലുമുണ്ട്.
- ഇതിലെ ഓരോ എൻട്രിയിലും `content_filters` ഉൾപ്പെടുന്നത് `blocked`, `source_type`യും `content_filter_results` വിഭാഗം തിരിച്ചുള്ള വിശദാംശങ്ങളോടെയുമാണ് (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Responses API ഉള്ളടക്ക ഫിൽട്ടർ പിശക് ബോഡിയുടെ പൂർണ്ണ ഘടന:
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

## റോ HTTP മൈഗ്രേഷൻ (requests/httpx)

SDK ഉപയോഗിക്കുന്നതിന് പകരം ആപ്പ് Azure OpenAI REST-നെ നേരിട്ട് വിളിക്കുന്നുവെങ്കിൽ:

മുമ്പ് (Chat Completions):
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

ശേഷം (Responses API):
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

> **കുറിപ്പ്**: `output_text` Python SDK-യിലെ `Response` ഒബ്‌ജക്റ്റിന്റെ ഒരു സൗകര്യപ്രദമായ പ്രോപ്പർട്ടിയാണ്. റോ REST JSON പ്രതികരണത്തിൽ മുകളിൽ തലത്തിലുള്ള `output_text` ഫീൽഡ് ഇല്ല — ടെക്സ്റ്റ് ഉള്ളത് `output[0].content[0].text`.

## ബഹുതവണകളുള്ള സംഭാഷണം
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

ഉള്ളടക്ക-തരമുള്ള ബഹുതവണ സംഭാഷണം (വ്യക്തമായ `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### ഉപയോഗിച്ചുള്ള ബഹുതവണ സംഭാഷണം `previous_response_id` (മറ്റൊരു മാർഗം)

സംഭാഷണ അറേ സ്വയം കൈകാര്യം ചെയ്യുന്നതിന് പകരം, പ്രതികരണങ്ങൾ പരസ്പരം ചെയിൻ ചെയ്യാം
സെർവർ വശത്ത് `previous_response_id`. API ഓരോ പ്രതികരണവും സംഭരിക്കുകയും
മുമ്പത്തെ സംഭാഷണ ഘട്ടങ്ങൾ സ്വയമേവ മുന്നിൽ ചേർക്കുകയും ചെയ്യുന്നു.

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

**ഏത് ഉപയോഗിക്കണം:**

| രീതി | ഗുണങ്ങൾ | ദോഷങ്ങൾ |
|---|---|---|
| `input` അറേ (സ്വമേധയാ) | ചരിത്രത്തിൽ പൂർണ്ണ നിയന്ത്രണം; ചുരുക്കുകയോ/സംഗ്രഹിക്കുകയോ ചെയ്യാം; സെർവർ വശത്ത് സംഭരണം ആവശ്യമില്ല (`store=False`) | കൂടുതൽ കോഡ്; അറേ നിങ്ങൾ തന്നെ കൈകാര്യം ചെയ്യണം |
| `previous_response_id` | ലളിതമായ കോഡ്; സ്വയമേവ ചെയിനിംഗ് | ആവശ്യമാണ് `store=True` (ഡിഫോൾട്ട്); സംഭാഷണം സെർവർ വശത്ത് സംഭരിക്കും; സംഭാഷണ ഘട്ടങ്ങൾക്കിടയിൽ ചരിത്രം മാറ്റാനാവില്ല |

> **മൈഗ്രേഷൻ കുറിപ്പ്:** മിക്ക Chat Completions ആപ്പുകളും സ്വന്തം സന്ദേശ അറേ ഇതിനകം കൈകാര്യം ചെയ്യുന്നുണ്ട്; അതിനാൽ `input` അറേയിലേക്ക് മാറ്റുന്നത് കൂടുതൽ നേരിട്ടുള്ള 1:1 മൈഗ്രേഷനാണ്. പുതിയ കോഡിനോ സംഭാഷണ ചരിത്രം കൈകാര്യം ചെയ്യേണ്ടതില്ലാത്തപ്പോഴോ `previous_response_id` ഉപയോഗിക്കുക.

## O-സീരീസ് റീസണിംഗ് മോഡലുകൾ (o1, o3-mini, o3, o4-mini)

Responses API-യിലേക്ക് മൈഗ്രേറ്റ് ചെയ്യുമ്പോൾ O-സീരീസ് മോഡലുകൾക്ക് തനതായ പാരാമീറ്റർ നിയന്ത്രണങ്ങളുണ്ട്.

### O-സീരീസിനുള്ള പാരാമീറ്റർ മാപ്പിംഗ്

| Chat Completions (O-സീരീസ്) | Responses API | കുറിപ്പുകൾ |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | ഉയർന്ന മൂല്യം സജ്ജമാക്കുക (4096+) — റീസണിംഗ് ടോക്കണുകളും പരിധിയിൽ ഉൾപ്പെടും |
| `reasoning_effort` | `reasoning.effort` | ഉണ്ടെങ്കിൽ അതേപടി നിലനിർത്തുക (കുറവ്/മധ്യം/ഉയരം) |
| `temperature` | നീക്കം ചെയ്യുക അല്ലെങ്കിൽ ഇതായി സജ്ജമാക്കുക `1` | O-സീരീസ് സ്വീകരിക്കുന്നത് `1` |
| `top_p` | നീക്കം ചെയ്യുക | O-സീരീസിൽ പിന്തുണയ്ക്കുന്നില്ല |
| `seed` | നീക്കം ചെയ്യുക | Responses API-യിൽ പിന്തുണയ്ക്കുന്നില്ല |

### O-സീരീസ് മുമ്പ്/ശേഷം

മുമ്പ് (O-സീരീസോടുകൂടിയ Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

ശേഷം (Responses API):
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

> **കുറിപ്പ്**: ടെക്സ്റ്റ് ഡെൽറ്റകൾ നൽകുന്നതിന് മുമ്പ് O-സീരീസ് മോഡലുകൾ റീസണിംഗ് സമയത്ത് ഔട്ട്‌പുട്ട് ബഫർ ചെയ്തേക്കാം. സ്ട്രീമിംഗ് പ്രവർത്തിക്കുമെങ്കിലും ആദ്യ `response.output_text.delta` ഇവന്റ് GPT മോഡലുകളേക്കാൾ കൂടുതൽ വൈകി എത്തിയേക്കാം.

## റീസണിംഗ് ടോക്കണുകൾ ആക്‌സസ് ചെയ്യൽ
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

> **പ്രധാനം**: ഉപയോഗിക്കുക `max_output_tokens=1000` (50–200 അല്ല) റീസണിംഗ് മോഡലുകളുടെ ആന്തരിക റീസണിംഗ് പ്രക്രിയ കണക്കിലെടുക്കാൻ. അന്തിമ ഔട്ട്‌പുട്ട് സൃഷ്ടിക്കുന്നതിന് മുമ്പ് മോഡൽ ആന്തരികമായി റീസണിംഗ് ടോക്കണുകൾ ഉപയോഗിക്കുന്നു.

## ഘടനാപരമായ ഔട്ട്‌പുട്ട് — JSON Schema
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

## ടൂൾ ഉപയോഗം

- ഫംഗ്ഷനുകൾ നിർവചിക്കുക `tools` ൽ **ഫ്ലാറ്റ് Responses API ഫോർമാറ്റ്** — `name`, `description`ൽ, കൂടാതെ `parameters` മുകളിൽ തലത്തിൽ (ന്റെ കീഴിൽ നെസ്റ്റുചെയ്യാതെ `function`).
- മോഡൽ ഒരു ടൂൾ വിളിക്കാൻ ആവശ്യപ്പെടുമ്പോൾ, അത് നിങ്ങളുടെ ആപ്പിൽ പ്രവർത്തിപ്പിച്ച് അടുത്ത അഭ്യർത്ഥനയിൽ ടൂൾ ഫലം `function_call_output` ഇനമായി `input`.
- സ്കീമകൾ ലളിതമായി സൂക്ഷിക്കുക; പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് ഇൻപുട്ടുകൾ സാധൂകരിക്കുക.
- ഉപയോഗിക്കുമ്പോൾ `strict: true`, എല്ലാ പ്രോപ്പർട്ടികളും `required` ൽ പട്ടികപ്പെടുത്തിയിരിക്കണം; കൂടാതെ `additionalProperties: false` നിർബന്ധമാണ്.

> **⚠️ `pydantic_function_tool()` പൊരുത്തപ്പെടുന്നില്ല**: ഈ `openai.pydantic_function_tool()` ഹെൽപ്പർ പഴയ Chat Completions നെസ്റ്റഡ് ഫോർമാറ്റ് തന്നെയാണ് സൃഷ്ടിക്കുന്നത് (`{"type": "function", "function": {"name": ...}}`). ഇത് `responses.create()`നോടൊപ്പം ഉപയോഗിക്കരുത്. ടൂൾ സ്കീമകൾ സ്വമേധയാ നിർവചിക്കുക, അല്ലെങ്കിൽ ഔട്ട്‌പുട്ട് ഫ്ലാറ്റ് ആക്കുന്ന ഒരു റാപ്പർ എഴുതുക.

### ടൂൾ നിർവചന ഫോർമാറ്റ്

Responses API ഉപയോഗിക്കുന്നത് **ഫ്ലാറ്റായ** ടൂൾ ഫോർമാറ്റാണ് — `name`, `description`, `parameters` മുകളിൽ തലത്തിലുള്ള കീകളാണ് (ന്റെ കീഴിൽ നെസ്റ്റുചെയ്തതല്ല `function`).

**മുമ്പ് (Chat Completions — നെസ്റ്റഡ്):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**ശേഷം (Responses API — ഫ്ലാറ്റ്):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

പൂർണ്ണ ഉദാഹരണം:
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

ഇതോടൊപ്പം `strict: true` (സ്കീമ നിർബന്ധമാക്കൽ):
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

### ടൂൾ കോൾ റൗണ്ട് ട്രിപ്പ് (ഫലങ്ങൾ പ്രവർത്തിപ്പിച്ച് തിരികെ നൽകുക)

മോഡൽ ഒരു ടൂൾ കോൾ ആവശ്യപ്പെടുമ്പോൾ, ഉപയോഗിക്കുക `response.output` ഇനങ്ങൾ + `function_call_output` — **ഇല്ല** Chat Completions-ന്റെ `role: assistant` + `role: tool` രീതി.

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

### ഫ്യൂ-ഷോട്ട് ടൂൾ കോൾ ഉദാഹരണങ്ങൾ

യിൽ ടൂൾ കോളുകളുടെ ഫ്യൂ-ഷോട്ട് ഉദാഹരണങ്ങൾ നൽകുമ്പോൾ, `input`ഉപയോഗിക്കുക `function_call` യും `function_call_output` ഇനങ്ങളും. ID-കൾ തുടങ്ങേണ്ടത് `fc_`.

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

## ഇമേജ് ഇൻപുട്ട്

ഇമേജ് ഉള്ളടക്ക ഇനങ്ങളുടെ തരം മാറുന്നത് `image_url` ൽ നിന്ന് `input_image`ലേക്കാണ്; URL-വും നെസ്റ്റുചെയ്ത ഒബ്‌ജക്റ്റിൽ നിന്ന് ഫ്ലാറ്റ് സ്ട്രിങ്ങായി മാറുന്നു.

### ഇമേജ് ഇൻപുട്ട് — മുമ്പ് (Chat Completions)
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

### ഇമേജ് ഇൻപുട്ട് — ശേഷം (Responses API, URL)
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

### ഇമേജ് ഇൻപുട്ട് — ശേഷം (Responses API, base64)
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

> **പ്രധാന മാറ്റങ്ങൾ**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (നെസ്റ്റുചെയ്ത ഒബ്‌ജക്റ്റ്) → `"image_url": "..."` (ഫ്ലാറ്റ് സ്ട്രിംഗ് — HTTPS URL അല്ലെങ്കിൽ `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) മൈഗ്രേഷൻ

**ആദ്യം നിങ്ങളുടെ MAF പതിപ്പ് പരിശോധിക്കുക** — നിങ്ങൾ MAF 1.0.0+ ആണോ 1.0.0-ന് മുമ്പുള്ള ബീറ്റയിലാണോ എന്നതിനെ ആശ്രയിച്ചാണ് മൈഗ്രേഷൻ/rc.

പരിശോധിക്കാൻ: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

MAF 1.0.0+-ൽ, `OpenAIChatClient` **ഇതിനകം Responses API ഉപയോഗിക്കുന്നു** — മൈഗ്രേഷൻ ആവശ്യമില്ല.

കോഡ്‌ബേസ് ലെഗസി `OpenAIChatCompletionClient` (ഉപയോഗിക്കുന്നുവെങ്കിൽ, അത് `chat.completions.create`)ഉപയോഗിക്കുന്നതിനാൽ, അതിന് പകരം `OpenAIChatClient`:

മുമ്പ്:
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

ശേഷം:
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

### MAF 1.0.0-ന് മുമ്പുള്ള പതിപ്പ് (ബീറ്റ/rc റിലീസുകൾ)

1.0.0-ന് മുമ്പുള്ള MAF-ൽ, `OpenAIChatClient` Chat Completions ഉപയോഗിച്ചിരുന്നു. ഇതിലേക്ക് അപ്‌ഗ്രേഡ് ചെയ്യുക `agent-framework-openai>=1.0.0` അവിടെ `OpenAIChatClient` ഡിഫോൾട്ടായി Responses API ഉപയോഗിക്കുന്നു.

> **കുറിപ്പ്**: ഈ `Agent`, `MCPStreamableHTTPTool`യും മറ്റ് MAF API-കളും മാറ്റമില്ലാതെ തുടരും — ക്ലയന്റ് ക്ലാസ് ഇംപോർട്ടും ഇൻസ്റ്റൻഷ്യേഷനും മാത്രമാണ് മാറുന്നത്.

## LangChain (`langchain-openai`) മൈഗ്രേഷൻ

ചേർക്കുക `use_responses_api=True` ലേക്ക് `ChatOpenAI()`ലേക്ക്. സന്ദേശ ഉള്ളടക്ക ആക്‌സസും `.content` ൽ നിന്ന് `.text`.

മുമ്പ്:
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

ശേഷം:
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

> **പ്രധാന മാറ്റങ്ങൾ**: (1) `use_responses_api=True` കൺസ്ട്രക്ടറിൽ, (2) `.content` → `.text` പ്രതികരണ സന്ദേശങ്ങളിൽ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->