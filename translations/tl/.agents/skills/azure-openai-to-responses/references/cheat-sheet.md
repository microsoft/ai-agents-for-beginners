# Gabay sa Responses API (Python + Azure OpenAI)

> Ipinapalagay ng lahat ng snippet sa ibaba na naka-initialize na ang `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` at `client` na (tingnan ang pag-setup ng client).

## Pangunahing request
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Pag-setup ng client — EntraID (inirerekomenda)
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

## Pag-setup ng client — API key
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Pag-setup ng async client — EntraID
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

## Pag-setup ng async client — EntraID na may tahasang tenant (para sa maraming tenant)

Kapag ang Azure OpenAI resource ay nasa **ibang tenant** sa default, ipasa ang `tenant_id` nang tahasan sa credential. Karaniwan ito sa mga sitwasyon ng dev/at test kung saan naiiba ang home tenant ng developer sa tenant ng resource.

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

## Paglipat ng async client — bago/pagkatapos

Bago (hindi na ginagamit):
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

Pagkatapos:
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

## Kumpletong paglipat ng sync — bago/pagkatapos

Bago (legacy — Azure OpenAI Chat Completions):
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

Pagkatapos (Responses API — Azure OpenAI v1 endpoint):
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

## Streaming ng web app — anyo ng backend papuntang frontend

Kapag inililipat ang isang web app na nag-i-stream ng SSE/JSONL papunta sa frontend, nagbabago ang **format ng serialization ng backend** Idisenyo ang bagong output ng backend upang mapanatili ang mga kasalukuyang paraan ng pag-access ng frontend, nang hindi na kailangang baguhin ang frontend.

**Bago** — karaniwang sina-serialize ng backend ng Chat Completions ang bawat chunk bilang `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Binabasa ng frontend ang: `response.delta.content` (malalim na path papunta sa choice object).

**Pagkatapos** — naglalabas ang backend ng Responses API ng payak na anyo na nagpapanatili sa parehong access path ng frontend:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Binabasa pa rin ng frontend ang `response.delta.content` — **hindi kailangang baguhin ang frontend**.

> **Pangunahing punto**: Ang anyo ng streaming ng Responses API (`event.type` + `event.delta`) ay lubhang naiiba sa Chat Completions (`chunk.choices[0].delta.content`). Ngunit ikaw ang nagtatakda ng kontrata sa pagitan ng backend at frontend. Iayon ang output ng backend sa inaasahan na ng frontend.

## Pagkakasunod-sunod ng mga streaming event

Kapag `stream: true`, inilalabas ng API ang mga event sa ganitong pagkakasunod-sunod:
1. `response.created` – nagsisimula ang response object
2. `response.in_progress` – nagsisimula ang pagbuo
3. `response.output_item.added` – nalilikha ang output item
4. `response.content_part.added` – nagsisimula ang bahagi ng content
5. `response.output_text.delta` – mga text chunk (maramihan, at bawat isa ay may `delta: string`)
6. `response.output_text.done` – natatapos ang pagbuo ng text
7. `response.content_part.done` – natatapos ang bahagi ng content
8. `response.output_item.done` – natatapos ang output item
9. `response.completed` – kumpleto na ang buong response

Para sa simpleng text streaming, pangasiwaan lamang ang `response.output_text.delta` (para sa mga text chunk) at `response.completed` (para sa pagtatapos).

## Pangangasiwa sa mga error ng streaming sa mga web app

Kapag nag-i-stream sa web app, balutin ang async iteration sa `try/except` at mag-yield ng mga error bilang JSON upang maipakita ng frontend ang mga ito nang maayos (hal., mga limitasyon sa rate, pansamantalang pagkabigo):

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

> **Bakit ito mahalaga**: Ibinabalik ng Azure OpenAI ang `429 Too Many Requests` kapag nililimitahan ang rate. Kung wala ang `try/except`, biglang matatapos ang streaming response nang walang abiso. Kapag mayroon nito, matatanggap ng frontend ang `{"error": "Too Many Requests"}` at maipapakita ang prompt na subukang muli.

## Mga uri ng streaming event (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Format ng pag-uusap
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

## Pangangasiwa sa error ng content filter

Nagbago ang estruktura ng katawan ng error mula Chat Completions tungo sa Responses API.

Bago (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Pagkatapos (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Mga pangunahing pagkakaiba:
- `innererror` wala na ang wrapper **wala** — nasa pinakamataas na antas na ngayon ng `error.body`.
- `content_filter_result` (isahan) → `content_filters` (array na maramihan) na naglalaman ng `content_filter_results` (maramihan) sa loob ng bawat entry.
- Bawat entry sa `content_filters` ay may kasamang `blocked`, `source_type`, at `content_filter_results` na may mga detalye para sa bawat kategorya (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Buong anyo ng katawan ng error sa content filter ng Responses API:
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

## Paglipat ng raw HTTP (requests/httpx)

Kung direktang tinatawag ng app ang Azure OpenAI REST sa halip na gamitin ang SDK:

Bago (Chat Completions):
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

Pagkatapos (Responses API):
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

> **Tandaan**: `output_text` ay isang convenience property sa `Response` object ng Python SDK. Walang top-level na `output_text` field ang raw REST JSON response — nasa `output[0].content[0].text`.

## Pag-uusap na maraming turn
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

Pag-uusap na maraming turn na may uri ng content (tahasang `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Maraming turn gamit ang `previous_response_id` (alternatibo)

Sa halip na ikaw mismo ang mamahala sa array ng pag-uusap, maaari mong pagdugtungin ang mga response
sa server gamit ang `previous_response_id`. Iniimbak ng API ang bawat response at
awtomatikong idinadagdag sa unahan ang mga naunang turn.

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

**Kailan gagamitin ang alin:**

| Paraan | Mga bentahe | Mga kahinaan |
|---|---|---|
| `input` array (mano-mano) | Ganap na kontrol sa history; maaaring paikliin o/ibuod; hindi kailangan ng imbakan sa server (`store=False`) | Mas maraming code; ikaw ang mamamahala sa array |
| `previous_response_id` | Mas payak na code; awtomatikong pagdugtong | Nangangailangan ng `store=True` (default); iniimbak ang pag-uusap sa server; hindi mababago ang history sa pagitan ng mga turn |

> **Tala sa paglipat:** Karamihan sa mga Chat Completions app ay namamahala na ng sarili nilang message array, kaya mas tuwirang 1:1 na paglipat ang pag-convert sa `input` array. Gamitin ang `previous_response_id` para sa bagong code o kapag hindi mo kailangang baguhin ang history ng pag-uusap.

## Mga reasoning model ng O-series (o1, o3-mini, o3, o4-mini)

May mga natatanging limitasyon sa parameter ang mga O-series model kapag inililipat sa Responses API.

### Pagmamapa ng parameter para sa O-series

| Chat Completions (o-series) | Responses API | Mga tala |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Itakda sa mataas (4096+) — ibinibilang ang mga reasoning token sa limitasyon |
| `reasoning_effort` | `reasoning.effort` | Panatilihin kung mayroon na (mababa/katamtaman/mataas) |
| `temperature` | Alisin o itakda sa `1` | Tumatanggap lamang ang O-series ng `1` |
| `top_p` | Alisin | Hindi sinusuportahan sa O-series |
| `seed` | Alisin | Hindi sinusuportahan sa Responses API |

### O-series bago/pagkatapos

Bago (Chat Completions gamit ang O-series):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Pagkatapos (Responses API):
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

> **Tandaan**: Maaaring mag-buffer muna ng output ang mga O-series model habang nangangatuwiran bago maglabas ng mga text delta. Gumagana pa rin ang streaming, ngunit maaaring mas matagal bago dumating ang unang `response.output_text.delta` event kaysa sa mga GPT model.

## Pag-access sa mga reasoning token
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

> **Mahalaga**: Gumamit ng `max_output_tokens=1000` (hindi 50–200) upang maisaalang-alang ang panloob na proseso ng pangangatwiran ng mga reasoning model. Gumagamit ang model ng mga reasoning token sa loob bago buuin ang pinal na output.

## Structured output — JSON Schema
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

## Paggamit ng tool

- Tukuyin ang mga function sa `tools` gamit ang **patag na format ng Responses API** — `name`, `description`, at `parameters` sa pinakamataas na antas (hindi nakapaloob sa `function`).
- Kapag humiling ang model na tumawag ng tool, isagawa ito sa app mo at isama ang resulta ng tool sa susunod na request bilang `function_call_output` item sa loob ng `input`.
- Panatilihing payak ang mga schema; patunayan ang mga input bago isagawa.
- Kapag gumagamit ng `strict: true`, kailangang ilista ang lahat ng property sa `required` at `additionalProperties: false` ay kinakailangan.

> **⚠️ `pydantic_function_tool()` ay hindi tugma**: Ang `openai.pydantic_function_tool()` helper ay gumagawa pa rin ng lumang nested na format ng Chat Completions (`{"type": "function", "function": {"name": ...}}`). Huwag itong gamitin kasama ng `responses.create()`. Mano-manong tukuyin ang mga tool schema o gumawa ng wrapper upang patagin ang output.

### Format ng depinisyon ng tool

Gumagamit ang Responses API ng **patag na** format ng tool — `name`, `description`, `parameters` mga key sa pinakamataas na antas (hindi nakapaloob sa `function`).

**Bago (Chat Completions — nested):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Pagkatapos (Responses API — patag):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Buong halimbawa:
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

Gamit ang `strict: true` (pagpapatupad ng schema):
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

### Round-trip ng pagtawag sa tool (isagawa at ibalik ang mga resulta)

Kapag humiling ang model ng pagtawag sa tool, gumamit ng `response.output` mga item + `function_call_output` — **hindi ng** pattern ng Chat Completions `role: assistant` + `role: tool` .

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

### Mga halimbawa ng tool call na few-shot

Kapag nagbibigay ng mga few-shot na halimbawa ng pagtawag sa tool sa `input`, gumamit ng `function_call` at `function_call_output` mga item. Kailangang magsimula sa `fc_`.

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

## Input ng larawan

Nagbabago ang uri ng mga item ng content ng larawan mula `image_url` patungong `input_image`, at nagiging payak na string ang URL sa halip na nested object.

### Input ng larawan — bago (Chat Completions)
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

### Input ng larawan — pagkatapos (Responses API, URL)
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

### Input ng larawan — pagkatapos (Responses API, base64)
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

> **Mga pangunahing pagbabago**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (nested object) → `"image_url": "..."` (payak na string — HTTPS URL o `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) paglipat

**Tingnan muna ang bersyon ng MAF mo** — nakadepende ang paglipat kung MAF 1.0.0+ o beta na mas luma sa 1.0.0 ang gamit mo/rc.

Para tingnan: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

Sa MAF 1.0.0+, `OpenAIChatClient` **ginagamit na nito ang Responses API** — hindi na kailangan ng paglipat.

Kung ginagamit ng codebase ang legacy na `OpenAIChatCompletionClient` (na gumagamit ng `chat.completions.create`), palitan ito ng `OpenAIChatClient`:

Bago:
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

Pagkatapos:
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

### MAF bago ang 1.0.0 (beta/mga release ng rc)

Sa MAF bago ang 1.0.0, `OpenAIChatClient` ginamit ang Chat Completions. Mag-upgrade sa `agent-framework-openai>=1.0.0` kung saan `OpenAIChatClient` ginagamit ang Responses API bilang default.

> **Tandaan**: Ang `Agent`, `MCPStreamableHTTPTool`, at iba pang MAF API ay hindi nagbabago — import at instantiation lang ng client class ang babaguhin.

## LangChain (`langchain-openai`) paglipat

Idagdag ang `use_responses_api=True` sa `ChatOpenAI()`. I-update rin ang pag-access sa content ng mensahe mula `.content` patungong `.text`.

Bago:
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

Pagkatapos:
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

> **Mga pangunahing pagbabago**: (1) `use_responses_api=True` sa constructor, (2) `.content` → `.text` sa mga response message.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->