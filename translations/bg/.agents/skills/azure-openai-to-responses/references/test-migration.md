# Миграция на тестовата инфраструктура

При мигриране на кодова база от Chat Completions към Responses API, **тестовете се повреждат по предвидим начин**. Този справочник описва какво да коригирате.

---

## Симулация на стрийминг отговори (Python pytest)

### Основни mock класове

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

### Насочване на mock отговорите според съдържанието на съобщението

Реалните приложения дават различни отговори в зависимост от подканата. Насочвайте според `input` (не `messages`):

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

### Пътища за monkeypatch

| Тип клиент | Път за monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (синхронен) | `openai.resources.responses.Responses.create` |

> **Преди** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **След** (Responses): `openai.resources.responses.AsyncResponses.create`

### Пълен пример за фикстура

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

## 1. Актуализирайте mock фикстурите

Заменете `ChatCompletionChunk`-базираните mock обекти с `MockResponseEvent` / `AsyncResponseIterator` модела по-горе. Основни промени:

| Преди (Chat Completions mock) | След (Responses mock) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` във фрагмента | `event.type == "response.completed"` |
| Специфичните за Azure `prompt_filter_results` фрагмент | Премахнете изцяло |
| Специфичните за Azure `content_filter_results` за всеки избор | Премахнете изцяло |
| `kwargs.get("messages")` в mock обекта | `kwargs.get("input")` в mock обекта |

---

## 2. Актуализирайте snapshot / еталонните файлове

Ако тестовият набор използва snapshot тестване (напр. `pytest-snapshot`, syrupy или ръчно създадени JSONL snapshot-и), очакваната структура на изхода се променя:

**Преди** (Chat Completions JSONL за стрийминг):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**След** (Responses API JSONL за стрийминг):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Новата структура е значително по-проста — без `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`или `content_filter_results` полета. Актуализирайте или генерирайте отново всички snapshot файлове.

> **Съвет**: Изпълнете тестовете с `--snapshot-update` (pytest-snapshot) или `--update-snapshots` (syrupy) след мигрирането, за да ги генерирате автоматично отново.

---

## 3. Актуализирайте проверките в тестовете

Често срещани проблеми с проверките:

| Стара проверка | Проблем | Нова проверка |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` няма `_azure_ad_token_provider` атрибут | `isinstance(client, AsyncOpenAI)` и `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Няма `api_version` в `OpenAI`/`AsyncOpenAI` | Премахнете изцяло |
| `isinstance(client, AsyncAzureOpenAI)` | Типът на клиента е променен | `isinstance(client, AsyncOpenAI)` |

---

## 4. Актуализирайте променливите на средата във фикстурите на тестовете

Тестовете често задават променливи на средата чрез `monkeypatch.setenv`. Актуализирайте следните:

| Стара променлива на средата | Нова променлива на средата | Бележки |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Стандартна конвенция на Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | Премахнете | Не `api_version` е необходима |
| `AZURE_OPENAI_API_VERSION` | Премахнете | Не `api_version` е необходима |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Запазете (все още е необходима за `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Запазете (име на внедряване за параметъра `model` параметър) |

---

## 5. Потърсете тестов код, който трябва да бъде мигриран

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
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->