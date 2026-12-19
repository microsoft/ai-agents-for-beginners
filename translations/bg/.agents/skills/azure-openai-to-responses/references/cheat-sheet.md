# Кратък справочник за Responses API (Python + Azure OpenAI)

> Всички откъси по-долу предполагат, че `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` и `client` вече са инициализирани (вижте настройката на клиента).

## Основна заявка
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Настройка на клиента — EntraID (препоръчителна)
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

## Настройка на клиента — API ключ
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Настройка на асинхронен клиент — EntraID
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

## Настройка на асинхронен клиент — EntraID с изрично зададен клиент (многонаемателен)

Когато ресурсът на Azure OpenAI е в **различен наемател** от този по подразбиране, подайте `tenant_id` изрично към удостоверението. Това е често срещано в среди за разработка и/тестване, когато домашният наемател на разработчика се различава от наемателя на ресурса.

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

## Миграция на асинхронен клиент — преди/след

Преди (остарял):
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

След:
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

## Пълна синхронна миграция — преди/след

Преди (наследен — Azure OpenAI Chat Completions):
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

След (Responses API — крайна точка Azure OpenAI v1):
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

## Поточно предаване (синхронно)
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

## Поточно предаване (асинхронно)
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

## Поточно предаване в уеб приложение — формат от бекенда към фронтенда

При мигриране на уеб приложение, което предава SSE/JSONL към фронтенд, форматът за сериализация на **бекенда** се променя. Проектирайте новия изход на бекенда така, че да запази съществуващите начини за достъп на фронтенда, за да не се налагат промени във фронтенда.

**Преди** — бекендът на Chat Completions обикновено сериализираше `choices[0]` dict на всеки фрагмент:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Фронтендът чете: `response.delta.content` (дълбок път до обекта choice).

**След** — бекендът на Responses API генерира минимална структура, запазваща същия път за достъп на фронтенда:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Фронтендът продължава да чете `response.delta.content` — **не са нужни промени във фронтенда**.

> **Основен извод**: Форматът на поточното предаване на Responses API (`event.type` + `event.delta`) е коренно различен от този на Chat Completions (`chunk.choices[0].delta.content`). Но вие определяте договора между бекенда и фронтенда. Оформете изхода на бекенда така, че да съответства на очакванията на съществуващия фронтенд.

## Последователност на събитията при поточно предаване

Когато `stream: true`, API излъчва събитията в следния ред:
1. `response.created` – инициализира се обектът на отговора
2. `response.in_progress` – започва генерирането
3. `response.output_item.added` – създава се елементът на изхода
4. `response.content_part.added` – започва частта със съдържанието
5. `response.output_text.delta` – фрагменти от текст (няколко, като всеки съдържа `delta: string`)
6. `response.output_text.done` – завършва генерирането на текста
7. `response.content_part.done` – завършва частта със съдържанието
8. `response.output_item.done` – завършва елементът на изхода
9. `response.completed` – завършва целият отговор

За поточно предаване на обикновен текст обработвайте само `response.output_text.delta` (за фрагментите от текст) и `response.completed` (за завършването).

## Обработка на грешки при поточно предаване в уеб приложения

При поточно предаване в уеб приложение обвийте асинхронната итерация в `try/except` и предавайте грешките като JSON, за да може фронтендът да ги показва по подходящ начин (например ограничения на честотата на заявките, временни неизправности):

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

> **Защо това е важно**: Azure OpenAI връща `429 Too Many Requests` при ограничаване на честотата на заявките. Без `try/except`, поточният отговор просто прекъсва. С него фронтендът получава `{"error": "Too Many Requests"}` и може да покаже подкана за повторен опит.

## Типове събития при поточно предаване (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Формат на разговора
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

## Обработка на грешки във филтъра за съдържание

Структурата на тялото на грешката се промени от Chat Completions към Responses API.

Преди (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

След (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Основни разлики:
- `innererror` обвивката **премахната** — подробностите за филтъра за съдържание вече са на най-горното ниво на `error.body`.
- `content_filter_result` (единствено число) → `content_filters` (масив в множествено число) съдържащ `content_filter_results` (множествено число) във всеки елемент.
- Всеки елемент в `content_filters` включва `blocked`, `source_type`, както и `content_filter_results` подробности по категории (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Пълна структура на тялото на грешка от филтъра за съдържание на Responses API:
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

## Миграция на сурови HTTP заявки (requests/httpx)

Ако приложението изпраща директно REST заявки към Azure OpenAI, вместо да използва SDK:

Преди (Chat Completions):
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

След (Responses API):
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

> **Забележка**: `output_text` е удобен атрибут на обекта `Response` в Python SDK. Суровият JSON от REST отговора няма поле `output_text` най-горно ниво — текстът се намира в `output[0].content[0].text`.

## Разговор с няколко хода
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

Разговор с няколко хода и типизирано съдържание (изрично зададен `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Разговор с няколко хода чрез `previous_response_id` (алтернатива)

Вместо сами да управлявате масива на разговора, можете да свързвате отговорите
от страната на сървъра чрез `previous_response_id`. API съхранява всеки отговор и
автоматично добавя предходните ходове отпред.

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

**Кой подход да използвате:**

| Подход | Предимства | Недостатъци |
|---|---|---|
| `input` масив (ръчно) | Пълен контрол над историята; можете да я съкращавате или/обобщавате; не е необходимо съхранение от страната на сървъра (`store=False`) | Повече код; вие управлявате масива |
| `previous_response_id` | По-прост код; автоматично свързване | Изисква `store=True` (по подразбиране); разговорът се съхранява от страната на сървъра; историята не може да се променя между ходовете |

> **Бележка за миграцията:** Повечето приложения Chat Completions вече управляват собствен масив от съобщения, затова преобразуването към `input` масив е по-пряка миграция 1:1. Използвайте `previous_response_id` за нов код или когато не е нужно да обработвате историята на разговора.

## Модели за разсъждение от серия O (o1, o3-mini, o3, o4-mini)

Моделите от серия O имат уникални ограничения за параметрите при мигриране към Responses API.

### Съответствие на параметрите за серия O

| Chat Completions (серия O) | Responses API | Бележки |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Задайте висока стойност (4096+) — токените за разсъждение се броят към ограничението |
| `reasoning_effort` | `reasoning.effort` | Оставете без промяна, ако присъства (ниско/средно/високо) |
| `temperature` | Премахнете или задайте стойност `1` | Серия O приема само `1` |
| `top_p` | Премахнете | Не се поддържа в серия O |
| `seed` | Премахнете | Не се поддържа в Responses API |

### Серия O — преди/след

Преди (Chat Completions със серия O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

След (Responses API):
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

> **Забележка**: Моделите от серия O може да буферират изхода по време на разсъждение, преди да излъчат текстови делти. Поточното предаване продължава да работи, но първото `response.output_text.delta` събитие може да пристигне със значително по-голямо закъснение, отколкото при моделите GPT.

## Достъп до токените за разсъждение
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

> **Важно**: Използвайте `max_output_tokens=1000` (а не 50–200) за да отчетете вътрешния процес на разсъждение на моделите. Моделът използва токени за разсъждение вътрешно, преди да генерира крайния изход.

## Структуриран изход — JSON Schema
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

## Използване на инструменти

- Дефинирайте функциите в `tools` със **плоския формат на Responses API** — `name`, `description`, а `parameters` на най-горното ниво (не вложени под `function`).
- Когато моделът поиска извикване на инструмент, изпълнете го в приложението си и включете резултата от инструмента в следващата заявка като `function_call_output` елемент в рамките на `input`.
- Сведете схемите до минимум; проверявайте входните данни преди изпълнение.
- Когато използвате `strict: true`, всички свойства трябва да бъдат изброени в `required` и `additionalProperties: false` е задължително.

> **⚠️ `pydantic_function_tool()` е несъвместим**: Помощният метод `openai.pydantic_function_tool()` все още генерира стария вложен формат на Chat Completions (`{"type": "function", "function": {"name": ...}}`). Не го използвайте с `responses.create()`. Дефинирайте схемите на инструментите ръчно или напишете обвивка, която преобразува изхода в плосък формат.

### Формат на дефиницията на инструмент

Responses API използва **плосък** формат на инструментите — `name`, `description`, `parameters` са ключове от най-горно ниво (не вложени под `function`).

**Преди (Chat Completions — вложен):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**След (Responses API — плосък):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Пълен пример:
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

При използване на `strict: true` (проверка на съответствието със схемата):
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

### Цикъл на извикване на инструмент (изпълнение и връщане на резултати)

Когато моделът поиска извикване на инструмент, използвайте `response.output` елементи + `function_call_output` — **а не** подхода на Chat Completions `role: assistant` + `role: tool` .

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

### Примери за извикване на инструмент с few-shot

Когато предоставяте few-shot примери за извиквания на инструменти в `input`, използвайте `function_call` и `function_call_output` елементи. ИД трябва да започват с `fc_`.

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

## Входно изображение

Типът на елементите със съдържание на изображение се променя от `image_url` на `input_image`, а URL адресът се променя от вложен обект в обикновен низ.

### Входно изображение — преди (Chat Completions)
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

### Входно изображение — след (Responses API, URL адрес)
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

### Входно изображение — след (Responses API, base64)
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

> **Основни промени**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (вложен обект) → `"image_url": "..."` (обикновен низ — HTTPS URL адрес или `data:image/...;base64,...` URI с данни), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) миграция

**Първо проверете версията на MAF** — миграцията зависи от това дали използвате MAF 1.0.0+ или бета версия преди 1.0.0/rc.

За проверка: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

В MAF 1.0.0+, `OpenAIChatClient` **вече използва Responses API** — не е необходима миграция.

Ако кодовата база използва наследения `OpenAIChatCompletionClient` (който използва `chat.completions.create`), заменете го с `OpenAIChatClient`:

Преди:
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

След:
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

### MAF преди 1.0.0 (бета/rc версии)

В MAF преди 1.0.0, `OpenAIChatClient` използваше Chat Completions. Надстройте до `agent-framework-openai>=1.0.0` където `OpenAIChatClient` използва Responses API по подразбиране.

> **Забележка**: Класът `Agent`, `MCPStreamableHTTPTool`, както и другите API на MAF, остава непроменен — променят се само импортирането и създаването на екземпляр на клиентския клас.

## LangChain (`langchain-openai`) миграция

Добавете `use_responses_api=True` към `ChatOpenAI()`. Също така актуализирайте достъпа до съдържанието на съобщението от `.content` на `.text`.

Преди:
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

След:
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

> **Основни промени**: (1) `use_responses_api=True` в конструктора, (2) `.content` → `.text` в съобщенията с отговор.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->