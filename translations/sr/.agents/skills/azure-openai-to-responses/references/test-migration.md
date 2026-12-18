# Миграција тестне инфраструктуре

Приликом миграције базе кода са Chat Completions на Responses API, **тестови отказују на предвидљиве начине**. Овај приручник описује шта треба поправити.

---

## Мокирање стримованих одговора (Python pytest)

### Основне мок класе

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

### Усмеравање мок одговора према садржају поруке

Стварне апликације дају различите одговоре у зависности од упита. Усмеравајте према `input` (а не према `messages`):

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

### Путање за monkeypatch

| Тип клијента | Путања за monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (синхроно) | `openai.resources.responses.Responses.create` |

> **Пре** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **После** (Responses): `openai.resources.responses.AsyncResponses.create`

### Пример комплетне фикстуре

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

## 1. Ажурирајте мок фикстуре

Замените `ChatCompletionChunk`-засноване моке шаблоном наведеним изнад. Кључне промене: `MockResponseEvent` / `AsyncResponseIterator` Кључне промене:

| Пре (мок за Chat Completions) | После (мок за Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` у сегменту | `event.type == "response.completed"` |
| Специфично за Azure `prompt_filter_results` сегмент | Потпуно уклонити |
| Специфично за Azure `content_filter_results` по избору | Потпуно уклонити |
| `kwargs.get("messages")` у моку | `kwargs.get("input")` у моку |

---

## 2. Ажурирајте snapshot / golden фајлове

Ако тестни скуп користи тестирање помоћу snapshot-ова (нпр. `pytest-snapshot`, syrupy или ручно направљене JSONL snapshot-ове), очекивани облик излаза се мења:

**Пре** (JSONL за стримовање Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**После** (JSONL за стримовање Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Нови облик је знатно једноставнији — нема `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`нити `content_filter_results` поља. Ажурирајте или поново генеришите све snapshot фајлове.

> **Савет**: Покрените тестове помоћу `--snapshot-update` (pytest-snapshot) или `--update-snapshots` (syrupy) након миграције да бисте их аутоматски поново генерисали.

---

## 3. Ажурирајте провере у тестовима

Уобичајени проблеми са проверама:

| Стара провера | Проблем | Нова провера |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` нема `_azure_ad_token_provider` атрибут | `isinstance(client, AsyncOpenAI)` и `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Нема `api_version` на `OpenAI`/`AsyncOpenAI` | Потпуно уклонити |
| `isinstance(client, AsyncAzureOpenAI)` | Тип клијента је промењен | `isinstance(client, AsyncOpenAI)` |

---

## 4. Ажурирајте променљиве окружења у тестним фикстурама

Тестови често постављају променљиве окружења помоћу `monkeypatch.setenv`. Ажурирајте следеће:

| Стара променљива окружења | Нова променљива окружења | Напомене |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Стандардна конвенција за Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | Уклонити | Није `api_version` потребно |
| `AZURE_OPENAI_API_VERSION` | Уклонити | Није `api_version` потребно |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Задржати (и даље је потребно за `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Задржати (назив примене за параметар `model` параметар) |

---

## 5. Потражите тестни код који треба мигрирати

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
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->