# Міграція інфраструктури тестування

Під час міграції кодової бази з Chat Completions на Responses API, **тести ламаються передбачуваним чином**. У цьому довіднику описано, що потрібно виправити.

---

## Мокування потокових відповідей (pytest для Python)

### Основні класи моків

```python
class MockResponseEvent:
    """Simulates a Responses API streaming event."""
    def __init__(self, event_type: str, delta: str | None = None):
        self.type = event_type
        self.delta = delta

class AsyncResponseIterator:
    """Async iterator that yields Responses API streaming events from a string answer."""
    def __init__(self, answer: str):
        self.event_index = 0
        self.events = []
        for i, word in enumerate(answer.split(" ")):
            # Preserve whitespace: prepend space to all words except the first
            if i > 0:
                word = " " + word
            self.events.append(MockResponseEvent("response.output_text.delta", delta=word))
        self.events.append(MockResponseEvent("response.completed"))

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.event_index < len(self.events):
            event = self.events[self.event_index]
            self.event_index += 1
            return event
        raise StopAsyncIteration
```

### Маршрутизація мок-відповідей за вмістом повідомлення

У реальних застосунках відповіді відрізняються залежно від запиту. Маршрутизуйте за `input` (а не `messages`):

```python
async def mock_acreate(*args, **kwargs):
    # Responses API uses 'input' not 'messages'
    last_message = kwargs.get("input", [])[-1]["content"]
    if last_message == "What is the capital of France?":
        return AsyncResponseIterator("The capital of France is Paris.")
    elif last_message == "What is the capital of Germany?":
        return AsyncResponseIterator("The capital of Germany is Berlin.")
    else:
        raise ValueError(f"Unexpected message: {last_message}")
```

### Шляхи monkeypatch

| Тип клієнта | Шлях monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (синхронний) | `openai.resources.responses.Responses.create` |

> **До** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Після** (Responses): `openai.resources.responses.AsyncResponses.create`

### Повний приклад фікстури

```python
@pytest.fixture
def mock_openai_responses(monkeypatch):
    # ... MockResponseEvent and AsyncResponseIterator classes here ...

    async def mock_acreate(*args, **kwargs):
        last_message = kwargs.get("input", [])[-1]["content"]
        if last_message == "What is the capital of France?":
            return AsyncResponseIterator("The capital of France is Paris.")
        else:
            raise ValueError(f"Unexpected message: {last_message}")

    monkeypatch.setattr("openai.resources.responses.AsyncResponses.create", mock_acreate)
```

---

## 1. Оновіть мок-фікстури

Замініть `ChatCompletionChunk`-моки на основі ... на `MockResponseEvent` / `AsyncResponseIterator` шаблон вище. Основні зміни:

| До (Мок Chat Completions) | Після (Мок Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` у фрагменті | `event.type == "response.completed"` |
| Специфічне для Azure `prompt_filter_results` фрагмент | Видалити повністю |
| Специфічне для Azure `content_filter_results` на кожен варіант | Видалити повністю |
| `kwargs.get("messages")` у мокі | `kwargs.get("input")` у мокі |

---

## 2. Оновіть snapshot- / файли еталонних результатів

Якщо в наборі тестів використовується тестування зі знімками стану (наприклад, `pytest-snapshot`, syrupy або власні знімки JSONL), форма очікуваних даних змінюється:

**До** (Потоковий JSONL Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Після** (Потоковий JSONL Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Новий формат значно простіший — без `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, або `content_filter_results` полів. Оновіть або повторно згенеруйте всі файли знімків.

> **Порада**: Запустіть тести за допомогою `--snapshot-update` (pytest-snapshot) або `--update-snapshots` (syrupy) після міграції, щоб автоматично їх повторно згенерувати.

---

## 3. Оновіть перевірки тестів

Типові проблеми з перевірками:

| Стара перевірка | Проблема | Нова перевірка |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` не має `_azure_ad_token_provider` атрибута | `isinstance(client, AsyncOpenAI)` і `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Немає `api_version` для `OpenAI`/`AsyncOpenAI` | Видалити повністю |
| `isinstance(client, AsyncAzureOpenAI)` | Тип клієнта змінено | `isinstance(client, AsyncOpenAI)` |

---

## 4. Оновіть змінні середовища у тестових фікстурах

У тестах змінні середовища часто задають за допомогою `monkeypatch.setenv`. Оновіть їх:

| Стара змінна середовища | Нова змінна середовища | Примітки |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Стандартна домовленість Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | Видалити | Не `api_version` потрібна |
| `AZURE_OPENAI_API_VERSION` | Видалити | Не `api_version` потрібна |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Залишити (досі потрібна для `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Залишити (назва розгортання для `model` параметра) |

---

## 5. Знайдіть тестовий код, який потрібно мігрувати

```bash
# Test-specific legacy patterns
rg "ChatCompletionChunk" tests/
rg "AsyncCompletions\.create" tests/
rg "chat\.completions" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results" tests/
rg "content_filter_results" tests/
rg "AZURE_OPENAI_VERSION|AZURE_OPENAI_API_VERSION" tests/
rg "AZURE_OPENAI_CLIENT_ID" tests/
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->