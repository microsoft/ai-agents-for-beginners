# Migracja infrastruktury testowej

Podczas migracji bazy kodu z Chat Completions do Responses API, **testy psują się w przewidywalny sposób**. Ten poradnik opisuje, co należy poprawić.

---

## Mockowanie odpowiedzi strumieniowych (Python, pytest)

### Podstawowe klasy mocków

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

### Kierowanie odpowiedzi mocków na podstawie treści wiadomości

Rzeczywiste aplikacje udzielają różnych odpowiedzi w zależności od promptu. Kieruj odpowiedzi na podstawie `input` (a nie `messages`):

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

### Ścieżki monkeypatchowania

| Typ klienta | Ścieżka monkeypatchowania |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (synchroniczny) | `openai.resources.responses.Responses.create` |

> **Przed** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Po** (Responses): `openai.resources.responses.AsyncResponses.create`

### Pełny przykład fixture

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

## 1. Zaktualizuj fixture'y mocków

Zastąp mocki `ChatCompletionChunk`—oparte na tym mechanizmie, używając wzorca `MockResponseEvent` / `AsyncResponseIterator` opisanego powyżej. Najważniejsze zmiany:

| Przed (Mock Chat Completions) | Po (Mock Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` w każdym fragmencie | `event.type == "response.completed"` |
| specyficzne dla Azure `prompt_filter_results` fragment | Usuń całkowicie |
| specyficzne dla Azure `content_filter_results` dla każdego wyboru | Usuń całkowicie |
| `kwargs.get("messages")` w mocku | `kwargs.get("input")` w mocku |

---

## 2. Zaktualizuj snapshot / pliki wzorcowe

Jeśli zestaw testów korzysta z testów snapshotowych (np., `pytest-snapshot`, syrupy lub ręcznie przygotowanych snapshotów JSONL), zmienia się oczekiwany kształt danych wyjściowych:

**Przed** (Strumieniowe JSONL Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Po** (Strumieniowe JSONL Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Nowy kształt jest znacznie prostszy — bez `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, ani `content_filter_results` pól. Zaktualizuj lub wygeneruj ponownie wszystkie pliki snapshotów.

> **Wskazówka**: Uruchom testy za pomocą `--snapshot-update` (pytest-snapshot) lub `--update-snapshots` (syrupy) po migracji, aby automatycznie wygenerować je ponownie.

---

## 3. Zaktualizuj asercje testów

Częste problemy z asercjami:

| Stara asercja | Problem | Nowa asercja |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` nie ma `_azure_ad_token_provider` atrybutu | `isinstance(client, AsyncOpenAI)` oraz `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Brak `api_version` w `OpenAI`/`AsyncOpenAI` | Usuń całkowicie |
| `isinstance(client, AsyncAzureOpenAI)` | Typ klienta uległ zmianie | `isinstance(client, AsyncOpenAI)` |

---

## 4. Zaktualizuj zmienne środowiskowe w fixture'ach testowych

Testy często ustawiają zmienne środowiskowe za pomocą `monkeypatch.setenv`. Zaktualizuj je:

| Stara zmienna środowiskowa | Nowa zmienna środowiskowa | Uwagi |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Standardowa konwencja Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | Usuń | Brak `api_version` wymagane |
| `AZURE_OPENAI_API_VERSION` | Usuń | Brak `api_version` wymagane |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Zachowaj (nadal wymagane dla `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Zachowaj (nazwa wdrożenia dla `model` parametru) |

---

## 5. Wyszukaj kod testowy wymagający migracji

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
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->