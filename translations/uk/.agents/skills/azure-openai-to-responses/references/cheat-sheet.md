# Шпаргалка з Responses API (Python + Azure OpenAI)

> Усі наведені нижче фрагменти передбачають, що `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` і `client` вже ініціалізовано (див. налаштування клієнта).

## Базовий запит
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Налаштування клієнта — EntraID (рекомендовано)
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

## Налаштування клієнта — ключ API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Налаштування асинхронного клієнта — EntraID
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

## Налаштування асинхронного клієнта — EntraID із явним указанням орендаря (багатоорендарний)

Якщо ресурс Azure OpenAI розташовано в **іншому орендарі** ніж типовий, передайте `tenant_id` явно обліковим даним. Це поширена ситуація в сценаріях розробки/й тестування, коли домашній орендар розробника відрізняється від орендаря ресурсу.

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

## Перехід асинхронного клієнта — до/після

До (застарілий):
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

Після:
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

## Повний перехід із синхронного клієнта — до/після

До (застарілий — Azure OpenAI Chat Completions):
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

Після (Responses API — кінцева точка Azure OpenAI v1):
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

## Потокове передавання (синхронне)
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

## Потокове передавання (асинхронне)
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

## Потокове передавання у вебзастосунку — формат від серверної частини до інтерфейсу

Під час переходу вебзастосунку, що передає потоком SSE/JSONL до інтерфейсу, **формат серіалізації серверної частини** змінюється. Створіть новий формат виводу серверної частини так, щоб зберегти наявні способи доступу інтерфейсу й не вносити до нього змін.

**До** — серверна частина Chat Completions зазвичай серіалізувала кожен фрагмент у вигляді `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Інтерфейс читав: `response.delta.content` (глибокий шлях до об’єкта choice).

**Після** — серверна частина Responses API формує мінімальну структуру, що зберігає той самий шлях доступу з інтерфейсу:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Інтерфейс і далі читає `response.delta.content` — **змінювати інтерфейс не потрібно**.

> **Ключовий висновок**: Формат потокових даних Responses API (`event.type` + `event.delta`) принципово відрізняється від Chat Completions (`chunk.choices[0].delta.content`). Але контракт між серверною частиною та інтерфейсом визначаєте ви. Налаштуйте вивід серверної частини відповідно до очікувань наявного інтерфейсу.

## Послідовність подій потокового передавання

Коли `stream: true`, API надсилає події в такому порядку:
1. `response.created` – ініціалізовано об’єкт відповіді
2. `response.in_progress` – розпочато генерування
3. `response.output_item.added` – створено елемент виводу
4. `response.content_part.added` – розпочато частину вмісту
5. `response.output_text.delta` – фрагменти тексту (кілька, у кожному є `delta: string`)
6. `response.output_text.done` – завершено генерування тексту
7. `response.content_part.done` – завершено частину вмісту
8. `response.output_item.done` – завершено елемент виводу
9. `response.completed` – повністю сформовано відповідь

Для базового потокового передавання тексту обробляйте лише `response.output_text.delta` (для фрагментів тексту) і `response.completed` (для завершення).

## Обробка помилок потокового передавання у вебзастосунках

Під час потокового передавання у вебзастосунку обгорніть асинхронний цикл у `try/except` і повертайте помилки у форматі JSON, щоб інтерфейс міг коректно їх відобразити (наприклад, обмеження частоти запитів і тимчасові збої):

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

> **Чому це важливо**: Azure OpenAI повертає `429 Too Many Requests` під час обмеження частоти запитів. Без `try/except`потокова відповідь непомітно обривається. З ним інтерфейс отримує `{"error": "Too Many Requests"}` і може показати пропозицію повторити спробу.

## Типи подій потокового передавання (SDK Python)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Формат розмови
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

## Обробка помилок фільтра вмісту

Структура тіла помилки змінилася під час переходу з Chat Completions на Responses API.

До (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Після (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Основні відмінності:
- `innererror` обгортки **більше немає** — подробиці фільтрації вмісту тепер містяться на верхньому рівні `error.body`.
- `content_filter_result` (однина) → `content_filters` (масив множини) що містить `content_filter_results` (множину) у кожному елементі.
- Кожен елемент у `content_filters` містить `blocked`, `source_type`, а також `content_filter_results` дані для кожної категорії (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Повна структура тіла помилки фільтра вмісту Responses API:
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

## Перехід із сирих HTTP-запитів (requests/httpx)

Якщо застосунок безпосередньо викликає REST API Azure OpenAI, а не використовує SDK:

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

Після (Responses API):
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

> **Примітка**: `output_text` — це зручна властивість об’єкта `Response` SDK Python. У необробленій відповіді REST JSON немає поля верхнього рівня `output_text` — текст міститься в `output[0].content[0].text`.

## Багатоетапна розмова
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

Багатоетапний діалог із типізованим вмістом (явний `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Багатоетапний діалог через `previous_response_id` (альтернативний варіант)

Замість того щоб самостійно керувати масивом розмови, можна об’єднувати відповіді в ланцюжок
на боці сервера за допомогою `previous_response_id`. API зберігає кожну відповідь і
автоматично додає попередні репліки на початок.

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

**Коли що використовувати:**

| Підхід | Переваги | Недоліки |
|---|---|---|
| `input` масив (вручну) | Повний контроль над історією; її можна скорочувати/або узагальнювати; зберігання на сервері не потрібне (`store=False`) | Більше коду; масивом керуєте ви |
| `previous_response_id` | Простіший код; автоматичне створення ланцюжка | Потрібен `store=True` (типовий); розмову збережено на сервері; історію не можна змінювати між репліками |

> **Примітка щодо переходу:** Більшість застосунків Chat Completions уже керують власним масивом повідомлень, тому перехід на `input` масив — пряміший перехід 1:1. Використовуйте `previous_response_id` у новому коді або якщо історію розмови не потрібно змінювати.

## Моделі міркування серії O (o1, o3-mini, o3, o4-mini)

Під час переходу на Responses API для моделей серії O діють особливі обмеження параметрів.

### Відповідність параметрів для моделей серії O

| Chat Completions (серія O) | Responses API | Примітки |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Установіть велике значення (4096+) — токени міркування враховуються в ліміті |
| `reasoning_effort` | `reasoning.effort` | Залиште без змін, якщо задано (низький/середній/високий) |
| `temperature` | Вилучіть або встановіть значення `1` | Моделі серії O підтримують лише `1` |
| `top_p` | Вилучіть | Не підтримується моделями серії O |
| `seed` | Вилучіть | Не підтримується в Responses API |

### Моделі серії O — до переходу/після

До (Chat Completions із моделями серії O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Після (Responses API):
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

> **Примітка**: Моделі серії O можуть буферизувати вивід під час міркування, перш ніж надсилати фрагменти тексту. Потокове передавання працює, але перша `response.output_text.delta` подія може надійти із більшою затримкою, ніж для моделей GPT.

## Доступ до токенів міркування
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

> **Важливо**: Використовуйте `max_output_tokens=1000` (а не 50–200) щоб урахувати внутрішній процес міркування моделей. Перш ніж сформувати остаточний результат, модель внутрішньо використовує токени міркування.

## Структурований вивід — JSON Schema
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

## Використання інструментів

- Визначайте функції в `tools` у **пласкому форматі Responses API** — `name`, `description`, а `parameters` на верхньому рівні (не вкладеними в `function`).
- Коли модель просить викликати інструмент, виконайте його у своєму застосунку й додайте результат інструмента до наступного запиту як елемент `function_call_output` у межах `input`.
- Зводьте схеми до мінімуму; перевіряйте вхідні дані перед виконанням.
- Під час використання `strict: true`, усі властивості потрібно перелічити в `required` і `additionalProperties: false` є обов’язковим.

> **⚠️ `pydantic_function_tool()` несумісний**: Помічник `openai.pydantic_function_tool()` і далі створює старий вкладений формат Chat Completions (`{"type": "function", "function": {"name": ...}}`). Не використовуйте його з `responses.create()`. Визначайте схеми інструментів вручну або створіть обгортку, що перетворює їх на плаский формат.

### Формат визначення інструментів

Responses API використовує **плаский** формат інструментів — `name`, `description`, `parameters` є ключами верхнього рівня (а не вкладеними в `function`).

**До (Chat Completions — вкладений формат):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Після (Responses API — плаский формат):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Повний приклад:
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

З `strict: true` (примусовою перевіркою схеми):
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

### Повний цикл виклику інструмента (виконайте й поверніть результати)

Коли модель запитує виклик інструмента, використовуйте `response.output` елементи + `function_call_output` — **а не** підхід Chat Completions `role: assistant` + `role: tool` .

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

### Приклади викликів інструментів для few-shot

Надаючи приклади викликів інструментів для few-shot у `input`, використовуйте `function_call` і `function_call_output` елементи. Ідентифікатори мають починатися з `fc_`.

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

## Введення зображень

Тип елементів вмісту зображення змінюється з `image_url` на `input_image`, а URL перетворюється з вкладеного об’єкта на плаский рядок.

### Введення зображення — до (Chat Completions)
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

### Введення зображення — після (Responses API, URL)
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

### Введення зображення — після (Responses API, base64)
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

> **Основні зміни**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (вкладений об’єкт) → `"image_url": "..."` (плаский рядок — HTTPS URL або `data:image/...;base64,...` URI даних), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) перехід

**Спочатку перевірте версію MAF** — спосіб переходу залежить від того, чи використовуєте ви MAF 1.0.0+ або бета-версію до 1.0.0/rc.

Щоб перевірити: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

У MAF 1.0.0+ `OpenAIChatClient` **уже використовує Responses API** — перехід не потрібен.

Якщо в кодовій базі використовується застарілий `OpenAIChatCompletionClient` (який використовує `chat.completions.create`), замініть його на `OpenAIChatClient`:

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

Після:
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

### MAF до 1.0.0 (бета-версії/випуски rc)

У MAF до 1.0.0 `OpenAIChatClient` використовував Chat Completions. Оновіть до `agent-framework-openai>=1.0.0` де `OpenAIChatClient` типово використовує Responses API.

> **Примітка**: Об’єкт `Agent`, `MCPStreamableHTTPTool`, а також інші API MAF залишаються без змін — змінюються лише імпорт і створення екземпляра класу клієнта.

## LangChain (`langchain-openai`) перехід

Додайте `use_responses_api=True` до `ChatOpenAI()`. Також змініть спосіб доступу до вмісту повідомлення з `.content` на `.text`.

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

Після:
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

> **Основні зміни**: (1) `use_responses_api=True` у конструкторі, (2) `.content` → `.text` у повідомленнях відповіді.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->