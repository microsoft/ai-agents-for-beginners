# Миграция тестовой инфраструктуры

При миграции кодовой базы с Chat Completions на Responses API **тесты ломаются предсказуемым образом**. В этой справке описано, что нужно исправить.

---

## Мокирование потоковых ответов (Python pytest)

### Основные классы моков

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

### Маршрутизация мок-ответов по содержимому сообщения

Реальные приложения выдают разные ответы в зависимости от запроса. Маршрутизируйте по `input` (а не `messages`):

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

### Пути monkeypatch

| Тип клиента | Путь monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (синхронный) | `openai.resources.responses.Responses.create` |

> **До** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **После** (Responses): `openai.resources.responses.AsyncResponses.create`

### Полный пример фикстуры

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

## 1. Обновите фикстуры моков

Замените `ChatCompletionChunk`-моки на основе на шаблон `MockResponseEvent` / `AsyncResponseIterator` описанный выше. Основные изменения:

| До (Мок Chat Completions) | После (Мок Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` в чанке | `event.type == "response.completed"` |
| Специфичный для Azure `prompt_filter_results` чанк | Полностью удалить |
| Специфичный для Azure `content_filter_results` для каждого варианта | Полностью удалить |
| `kwargs.get("messages")` в моке | `kwargs.get("input")` в моке |

---

## 2. Обновите снапшоты / и эталонные файлы

Если в наборе тестов используются снапшоты (например, `pytest-snapshot`, syrupy или самописные снапшоты JSONL), ожидаемая структура выходных данных изменится:

**До** (Потоковый JSONL Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**После** (Потоковый JSONL Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Новая структура значительно проще — в ней нет `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, или `content_filter_results` полей. Обновите или пересоздайте все файлы снапшотов.

> **Совет**: Запустите тесты с помощью `--snapshot-update` (pytest-snapshot) или `--update-snapshots` (syrupy) после миграции, чтобы автоматически пересоздать снапшоты.

---

## 3. Обновите проверки в тестах

Типичные проблемы с проверками:

| Старая проверка | Проблема | Новая проверка |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` не имеет `_azure_ad_token_provider` атрибута | `isinstance(client, AsyncOpenAI)` и `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Нет `api_version` у `OpenAI`/`AsyncOpenAI` | Полностью удалить |
| `isinstance(client, AsyncAzureOpenAI)` | Тип клиента изменился | `isinstance(client, AsyncOpenAI)` |

---

## 4. Обновите переменные окружения в фикстурах тестов

В тестах часто задают переменные окружения с помощью `monkeypatch.setenv`. Обновите их:

| Старая переменная окружения | Новая переменная окружения | Примечания |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Стандартное соглашение Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | Удалить | Не `api_version` требуется |
| `AZURE_OPENAI_API_VERSION` | Удалить | Не `api_version` требуется |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Оставить (по-прежнему требуется для `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Оставить (имя развертывания для `model` параметра) |

---

## 5. Найдите тестовый код, который нужно мигрировать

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
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->