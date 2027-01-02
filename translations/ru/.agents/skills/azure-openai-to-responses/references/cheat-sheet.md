# Памятка по Responses API (Python + Azure OpenAI)

> Во всех приведённых ниже фрагментах предполагается, что `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` и `client` уже инициализирован (см. настройку клиента).

## Базовый запрос
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Настройка клиента — EntraID (рекомендуется)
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

## Настройка клиента — ключ API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Настройка асинхронного клиента — EntraID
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

## Настройка асинхронного клиента — EntraID с указанием арендатора (с несколькими арендаторами)

Если ресурс Azure OpenAI находится в **другом арендаторе** отличном от арендатора по умолчанию, передайте `tenant_id` явно в учётные данные. Это часто встречается в сценариях разработки и/тестирования, когда домашний арендатор разработчика отличается от арендатора ресурса.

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

## Переход на асинхронный клиент — до/после

До (устаревший):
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

## Полный переход на синхронный клиент — до/после

До (устаревший — Azure OpenAI Chat Completions):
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

После (Responses API — конечная точка Azure OpenAI v1):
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

## Потоковая передача (синхронная)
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

## Потоковая передача (асинхронная)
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

## Потоковая передача в веб-приложении — формат от бэкенда до фронтенда

При переходе веб-приложения, передающего поток SSE/JSONL фронтенду, **формат сериализации бэкенда** меняется. Спроектируйте новый вывод бэкенда так, чтобы сохранить существующие способы доступа фронтенда и не менять его.

**До** — обычно бэкенд Chat Completions сериализовал `choices[0]` словарь каждого фрагмента:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Чтение на фронтенде: `response.delta.content` (глубокий путь к объекту choice).

**После** — бэкенд Responses API выдаёт минимальный формат, сохраняющий тот же путь доступа фронтенда:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Фронтенд по-прежнему читает `response.delta.content` — **изменения фронтенда не требуются**.

> **Главное**: Формат потоковой передачи Responses API (`event.type` + `event.delta`) принципиально отличается от Chat Completions (`chunk.choices[0].delta.content`). Но вы сами определяете контракт между бэкендом и фронтендом. Настройте формат вывода бэкенда так, чтобы он соответствовал ожиданиям фронтенда.

## Последовательность событий потока

При `stream: true`API выдаёт события в следующем порядке:
1. `response.created` — инициализация объекта ответа
2. `response.in_progress` — начало генерации
3. `response.output_item.added` — создание элемента вывода
4. `response.content_part.added` — начало части содержимого
5. `response.output_text.delta` — текстовые фрагменты (несколько; каждый содержит `delta: string`)
6. `response.output_text.done` — завершение генерации текста
7. `response.content_part.done` — завершение части содержимого
8. `response.output_item.done` — завершение элемента вывода
9. `response.completed` — завершение всего ответа

Для базовой потоковой передачи текста обрабатывайте только `response.output_text.delta` (для текстовых фрагментов) и `response.completed` (для завершения).

## Обработка ошибок потока в веб-приложениях

При потоковой передаче в веб-приложении оберните асинхронную итерацию в `try/except` и выдавайте ошибки в формате JSON, чтобы фронтенд мог корректно их отобразить (например, ограничения частоты запросов и временные сбои):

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

> **Почему это важно**: Azure OpenAI возвращает `429 Too Many Requests` при ограничении частоты запросов. Без `try/except`потоковый ответ незаметно прерывается. С ним фронтенд получает `{"error": "Too Many Requests"}` и может показать предложение повторить попытку.

## Типы событий потока (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Формат диалога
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

## Обработка ошибок фильтра содержимого

Структура тела ошибки изменилась при переходе с Chat Completions на Responses API.

До (Chat Completions):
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

Основные отличия:
- `innererror` обёртка **отсутствует** — сведения о фильтре содержимого теперь находятся на верхнем уровне `error.body`.
- `content_filter_result` (в единственном числе) → `content_filters` (в массиве во множественном числе) содержащем `content_filter_results` (во множественном числе) в каждой записи.
- Каждая запись в `content_filters` содержит `blocked`, `source_type`, а также `content_filter_results` с подробной информацией по каждой категории (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Полная структура тела ошибки фильтра содержимого Responses API:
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

## Переход при работе с HTTP напрямую (requests/httpx)

Если приложение обращается напрямую к REST API Azure OpenAI, а не использует SDK:

До (Chat Completions):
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

> **Примечание**: `output_text` — это свойство-обёртка объекта `Response` Python SDK. В необработанном ответе REST JSON нет поля верхнего уровня `output_text` — текст находится в `output[0].content[0].text`.

## Многоходовый диалог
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

Многоходовый диалог с типизированным содержимым (явный `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Многоходовый диалог через `previous_response_id` (альтернативный вариант)

Вместо самостоятельного управления массивом диалога можно связывать ответы
на стороне сервера с помощью `previous_response_id`. API сохраняет каждый ответ и
автоматически добавляет предыдущие ходы в начало.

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

**Какой вариант выбрать:**

| Подход | Преимущества | Недостатки |
|---|---|---|
| `input` массив (вручную) | Полный контроль над историей; можно сокращать и/суммировать; хранение на сервере не требуется (`store=False`) | Больше кода; массивом нужно управлять самостоятельно |
| `previous_response_id` | Меньше кода; автоматическая цепочка ответов | Требуется `store=True` (по умолчанию); диалог хранится на сервере; историю нельзя изменять между ходами |

> **Примечание о переходе:** Большинство приложений Chat Completions уже управляют собственным массивом сообщений, поэтому переход на `input` массив — более прямой путь с соответствием 1:1. Используйте `previous_response_id` в новом коде или когда нет необходимости изменять историю диалога.

## Модели рассуждений серии O (o1, o3-mini, o3, o4-mini)

Для моделей серии O при переходе на Responses API действуют особые ограничения параметров.

### Соответствие параметров для серии O

| Chat Completions (серия O) | Responses API | Примечания |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Задайте большое значение (4096+) — токены рассуждения учитываются в лимите |
| `reasoning_effort` | `reasoning.effort` | Оставьте без изменений, если параметр задан (низкий/средний/высокий) |
| `temperature` | Удалите или задайте значение `1` | Для серии O поддерживается только `1` |
| `top_p` | Удалите | Не поддерживается в серии O |
| `seed` | Удалите | Не поддерживается в Responses API |

### Серия O — до/после

До (Chat Completions с моделями серии O):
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

> **Примечание**: Модели серии O могут накапливать вывод во время рассуждения, прежде чем выдавать текстовые фрагменты. Потоковая передача работает, но первое `response.output_text.delta` событие может прийти с большей задержкой, чем у моделей GPT.

## Доступ к токенам рассуждения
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

> **Важно**: Используйте `max_output_tokens=1000` (а не 50–200) чтобы учесть внутренний процесс рассуждения моделей. Перед формированием итогового вывода модель использует токены рассуждения.

## Структурированный вывод — JSON Schema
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

## Использование инструментов

- Определяйте функции в `tools` с помощью **плоского формата Responses API** — `name`, `description`, а `parameters` на верхнем уровне (а не вложенными в `function`).
- Когда модель запрашивает вызов инструмента, выполните его в приложении и включите результат в следующий запрос как `function_call_output` элемент в составе `input`.
- Делайте схемы минимальными; проверяйте входные данные перед выполнением.
- При использовании `strict: true`все свойства должны быть перечислены в `required` и `additionalProperties: false` обязательно.

> **⚠️ `pydantic_function_tool()` несовместим**: Помощник `openai.pydantic_function_tool()` по-прежнему формирует старый вложенный формат Chat Completions (`{"type": "function", "function": {"name": ...}}`). Не используйте его с `responses.create()`. Определяйте схемы инструментов вручную или напишите обёртку для преобразования формата в плоский.

### Формат определения инструмента

В Responses API используется **плоский** формат инструментов — `name`, `description`, `parameters` ключи верхнего уровня (а не вложенные в `function`).

**До (Chat Completions — вложенный формат):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**После (Responses API — плоский формат):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Полный пример:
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

При использовании `strict: true` (проверки схемы):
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

### Полный цикл вызова инструмента (выполнение и возврат результатов)

Когда модель запрашивает вызов инструмента, используйте `response.output` элементы + `function_call_output` — **а не** формат Chat Completions `role: assistant` + `role: tool` .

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

### Примеры вызовов инструментов для few-shot

При добавлении примеров вызовов инструментов для few-shot в `input`используйте `function_call` и `function_call_output` элементы. Идентификаторы должны начинаться с `fc_`.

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

## Ввод изображений

Тип элементов содержимого изображения меняется с `image_url` на `input_image`, а URL преобразуется из вложенного объекта в плоскую строку.

### Ввод изображения — до (Chat Completions)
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

### Ввод изображения — после (Responses API, URL)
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

### Ввод изображения — после (Responses API, base64)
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

> **Основные изменения**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (вложенный объект) → `"image_url": "..."` (плоская строка — URL HTTPS или `data:image/...;base64,...` URI данных), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) переход

**Сначала проверьте версию MAF** — порядок перехода зависит от того, используете ли вы MAF 1.0.0+ или бета-версию до 1.0.0/rc.

Чтобы проверить: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

В MAF 1.0.0+ `OpenAIChatClient` **уже используется Responses API** — переход не требуется.

Если в кодовой базе используется устаревший `OpenAIChatCompletionClient` (который использует `chat.completions.create`), замените его на `OpenAIChatClient`:

До:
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

### MAF до 1.0.0 (бета-версии/выпуски rc)

В MAF до версии 1.0.0 `OpenAIChatClient` использовался Chat Completions. Обновитесь до `agent-framework-openai>=1.0.0` где `OpenAIChatClient` по умолчанию используется Responses API.

> **Примечание**: Класс `Agent`, `MCPStreamableHTTPTool`и другие API MAF остаются без изменений — меняются только импорт и создание экземпляра класса клиента.

## LangChain (`langchain-openai`) переход

Добавьте `use_responses_api=True` в `ChatOpenAI()`. Также обновите способ доступа к содержимому сообщений: вместо `.content` используйте `.text`.

До:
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

> **Основные изменения**: (1) `use_responses_api=True` в конструкторе, (2) `.content` → `.text` в сообщениях ответа.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->