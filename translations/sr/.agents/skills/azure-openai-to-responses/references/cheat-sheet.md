# Подсетник за Responses API (Python + Azure OpenAI)

> Сви исечци у наставку претпостављају да су `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` и `client` већ иницијализовани (погледајте подешавање клијента).

## Основни захтев
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Подешавање клијента — EntraID (препоручено)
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

## Подешавање клијента — API кључ
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Подешавање асинхроног клијента — EntraID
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

## Подешавање асинхроног клијента — EntraID са експлицитним закупцем (за више закупаца)

Када се Azure OpenAI ресурс налази у **другом закупцу** од подразумеваног, проследите `tenant_id` експлицитно акредитиву. Ово је уобичајено у развојним/и тестним сценаријима када се матични закупац програмера разликује од закупца ресурса.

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

## Миграција асинхроног клијента — пре/после

Пре (застарело):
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

После:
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

## Миграција целог синхроног клијента — пре/после

Пре (застарели — Azure OpenAI Chat Completions):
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

После (Responses API — крајња тачка Azure OpenAI v1):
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

## Стримовање (синхроно)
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

## Стримовање (асинхроно)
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

## Стримовање у веб-апликацији — облик од позадинског система до фронтенда

Приликом миграције веб-апликације која стримује SSE/JSONL ка фронтенду, мења се **формат серијализације позадинског система** Дизајнирајте нови излаз позадинског система тако да задржи постојеће обрасце приступа на фронтенду, како не би биле потребне измене фронтенда.

**Пре** — позадински систем за Chat Completions обично је серијализовао `choices[0]` речник сваког дела:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Фронтенд је читао: `response.delta.content` (дубоку путању унутар објекта избора).

**После** — позадински систем за Responses API емитује минимални облик који задржава исту путању приступа на фронтенду:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Фронтенд и даље чита `response.delta.content` — **измене фронтенда нису потребне**.

> **Кључни увид**: Облик стримовања у Responses API-ју (`event.type` + `event.delta`) суштински се разликује од облика у Chat Completions-у (`chunk.choices[0].delta.content`). Али уговор између позадинског система и фронтенда дефинишете сами. Обликујте излаз позадинског система тако да одговара ономе што фронтенд већ очекује.

## Редослед догађаја стримовања

Када се користи `stream: true`, API емитује догађаје овим редоследом:
1. `response.created` – иницијализује се објекат одговора
2. `response.in_progress` – почиње генерисање
3. `response.output_item.added` – креира се ставка излаза
4. `response.content_part.added` – почиње део садржаја
5. `response.output_text.delta` – текстуални делови (више њих, сваки има `delta: string`)
6. `response.output_text.done` – генерисање текста је завршено
7. `response.content_part.done` – део садржаја је завршен
8. `response.output_item.done` – ставка излаза је завршена
9. `response.completed` – цео одговор је завршен

За основно стримовање текста обрађујте само `response.output_text.delta` (за текстуалне делове) и `response.completed` (за завршетак).

## Обрада грешака при стримовању у веб-апликацијама

Приликом стримовања у веб-апликацији, обавијте асинхрону итерацију у `try/except` и испоручујте грешке као JSON како би фронтенд могао да их прикаже на разумљив начин (нпр. ограничења брзине захтева, привремени откази):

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

> **Зашто је ово важно**: Azure OpenAI враћа `429 Too Many Requests` при ограничењу брзине захтева. Без `try/except`, стримовани одговор се тихо прекида. Уз то, фронтенд прима `{"error": "Too Many Requests"}` и може да прикаже упит за поновни покушај.

## Типови догађаја стримовања (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Формат разговора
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

## Обрада грешака филтера садржаја

Структура тела грешке се променила преласком са Chat Completions на Responses API.

Пре (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

После (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Кључне разлике:
- `innererror` омотач је **уклоњен** — детаљи филтера садржаја сада су на највишем нивоу у `error.body`.
- `content_filter_result` (једнини) → `content_filters` (множинском низу) који садржи `content_filter_results` (у множини) унутар сваког уноса.
- Сваки унос у `content_filters` садржи `blocked`, `source_type`, као и `content_filter_results` детаље за сваку категорију (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Цео облик тела грешке филтера садржаја Responses API-ја:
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

## Миграција сирових HTTP захтева (requests/httpx)

Ако апликација директно позива Azure OpenAI REST API уместо да користи SDK:

Пре (Chat Completions):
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

После (Responses API):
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

> **Напомена**: `output_text` је помоћно својство објекта `Response` у Python SDK-ју. Сирови REST JSON одговор нема поље `output_text` на највишем нивоу — текст се налази у `output[0].content[0].text`.

## Разговор са више порука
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

Разговор са више порука и типизованим садржајем (експлицитан `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Разговор са више порука преко `previous_response_id` (алтернатива)

Уместо да сами управљате низом разговора, можете да повезујете одговоре
на страни сервера помоћу `previous_response_id`. API чува сваки одговор и
аутоматски додаје претходне поруке.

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

**Када шта користити:**

| Приступ | Предности | Недостаци |
|---|---|---|
| `input` низ (ручни) | Потпуна контрола над историјом; можете је скраћивати/и сажимати; није потребно чување на страни сервера (`store=False`) | Више кода; сами управљате низом |
| `previous_response_id` | Једноставнији код; аутоматско повезивање | Захтева `store=True` (подразумевано); разговор се чува на страни сервера; историја се не може мењати између порука |

> **Напомена о миграцији:** Већина апликација заснованих на Chat Completions-у већ управља сопственим низом порука, па је прелазак на низ `input` директнија миграција у односу 1:1. Користите `previous_response_id` за нови код или када не морате да мењате историју разговора.

## Модели за расуђивање O-серије (o1, o3-mini, o3, o4-mini)

Модели O-серије имају посебна ограничења параметара при миграцији на Responses API.

### Мапирање параметара за O-серију

| Chat Completions (O-серија) | Responses API | Напомене |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Поставите на високу вредност (4096+) — токени за расуђивање урачунавају се у ограничење |
| `reasoning_effort` | `reasoning.effort` | Оставите непромењено ако је наведено (ниска/средња/висока) |
| `temperature` | Уклоните или поставите на `1` | O-серија прихвата само `1` |
| `top_p` | Уклоните | Није подржано у O-серији |
| `seed` | Уклоните | Није подржано у Responses API-ју |

### O-серија — пре/после

Пре (Chat Completions са моделима O-серије):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

После (Responses API):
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

> **Напомена**: Модели O-серије могу да задрже излаз током расуђивања пре него што емитују текстуалне делте. Стримовање и даље ради, али први `response.output_text.delta` догађај може стићи са већим закашњењем него код GPT модела.

## Приступ токенима за расуђивање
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

> **Важно**: Користите `max_output_tokens=1000` (а не 50–200) да бисте узели у обзир интерни процес расуђивања модела. Модел интерно користи токене за расуђивање пре генерисања коначног излаза.

## Структурисани излаз — JSON Schema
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

## Коришћење алата

- Дефинишите функције у `tools` са **равним форматом Responses API-ја** — `name`, `description`, а `parameters` на највишем нивоу (не угнежђене унутар `function`).
- Када модел затражи позив алата, извршите га у својој апликацији и укључите резултат алата у следећи захтев као ставку `function_call_output` унутар `input`.
- Нека шеме буду минималне; проверите улазне податке пре извршавања.
- Када користите `strict: true`, сва својства морају бити наведена у `required` и `additionalProperties: false` је обавезан.

> **⚠️ `pydantic_function_tool()` није компатибилан**: Помоћни алат `openai.pydantic_function_tool()` и даље генерише стари угнежђени формат Chat Completions-а (`{"type": "function", "function": {"name": ...}}`). Немојте га користити са `responses.create()`. Дефинишите шеме алата ручно или напишите омотач који ће изравнати излаз.

### Формат дефиниције алата

Responses API користи **раван** формат алата — `name`, `description`, `parameters` су кључеви на највишем нивоу (нису угнежђени унутар `function`).

**Пре (Chat Completions — угнежђено):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**После (Responses API — раван формат):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Цео пример:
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

Уз `strict: true` (примену шеме):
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

### Повратни циклус позива алата (извршавање и враћање резултата)

Када модел затражи позив алата, користите `response.output` ставке + `function_call_output` — **а не** образац Chat Completions-а `role: assistant` + `role: tool` .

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

### Примери позива алата са неколико примера

Приликом навођења примера позива алата са неколико примера у `input`, користите `function_call` и `function_call_output` ставке. ИД-ови морају почињати са `fc_`.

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

## Унос слике

Тип ставки са садржајем слике мења се из `image_url` у `input_image`, а URL се мења из угнежђеног објекта у раван стринг.

### Унос слике — пре (Chat Completions)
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

### Унос слике — после (Responses API, URL)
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

### Унос слике — после (Responses API, base64)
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

> **Кључне промене**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (угнежђени објекат) → `"image_url": "..."` (раван стринг — HTTPS URL или `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) миграција

**Најпре проверите верзију MAF-а** — миграција зависи од тога да ли користите MAF 1.0.0+ или бета верзију пре 1.0.0/rc.

Да бисте проверили: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

У MAF 1.0.0+, `OpenAIChatClient` **већ користи Responses API** — миграција није потребна.

Ако кодна база користи застарели `OpenAIChatCompletionClient` (који користи `chat.completions.create`), замените га са `OpenAIChatClient`:

Пре:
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

После:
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

### MAF пре 1.0.0 (бета/rc издања)

У MAF-у пре 1.0.0, `OpenAIChatClient` користио је Chat Completions. Надоградите на `agent-framework-openai>=1.0.0` где `OpenAIChatClient` подразумевано користи Responses API.

> **Напомена**: Класа `Agent`, `MCPStreamableHTTPTool`, као и други MAF API-ји, остаје непромењена — мењају се само увоз и инстанцирање класе клијента.

## LangChain (`langchain-openai`) миграција

Додајте `use_responses_api=True` у `ChatOpenAI()`. Такође промените приступ садржају поруке са `.content` на `.text`.

Пре:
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

После:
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

> **Кључне промене**: (1) `use_responses_api=True` у конструктору, (2) `.content` → `.text` у порукама одговора.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->