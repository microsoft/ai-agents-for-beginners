# Migration af testinfrastruktur

Når en kodebase migreres fra Chat Completions til Responses API, **går tests i stykker på forudsigelige måder**. Denne reference beskriver, hvad der skal rettes.

---

## Mocking af streamede svar (Python pytest)

### Centrale mockklasser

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

### Routing af mock-svar efter meddelelsesindhold

Rigtige apps giver forskellige svar afhængigt af prompten. Routér efter `input` (ikke `messages`):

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

### Monkeypatch-stier

| Klienttype | Monkeypatch-sti |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (synkron) | `openai.resources.responses.Responses.create` |

> **Før** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Efter** (Responses): `openai.resources.responses.AsyncResponses.create`

### Komplet fixture-eksempel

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

## 1. Opdater mock-fixtures

Erstat `ChatCompletionChunk`-baserede mocks med det `MockResponseEvent` / `AsyncResponseIterator` mønster ovenfor. Vigtige ændringer:

| Før (Chat Completions-mock) | Efter (Responses-mock) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` i chunk | `event.type == "response.completed"` |
| Azure-specifikke `prompt_filter_results` chunk | Fjern helt |
| Azure-specifikke `content_filter_results` pr. valg | Fjern helt |
| `kwargs.get("messages")` i mocken | `kwargs.get("input")` i mocken |

---

## 2. Opdater snapshots / og golden-filer

Hvis testpakken bruger snapshot-test (f.eks. `pytest-snapshot`, syrupy eller håndlavede JSONL-snapshots), ændres formen på det forventede output:

**Før** (Chat Completions-streaming-JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Efter** (Responses API-streaming-JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Den nye form er markant enklere — ingen `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, eller `content_filter_results` felter. Opdatér eller generér alle snapshot-filer igen.

> **Tip**: Kør tests med `--snapshot-update` (pytest-snapshot) eller `--update-snapshots` (syrupy) efter migreringen for automatisk at generere dem igen.

---

## 3. Opdater testpåstande

Almindelige problemer med testpåstande:

| Gammel testpåstand | Problem | Ny testpåstand |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` har ikke `_azure_ad_token_provider` attribut | `isinstance(client, AsyncOpenAI)` og `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Ingen `api_version` på `OpenAI`/`AsyncOpenAI` | Fjern helt |
| `isinstance(client, AsyncAzureOpenAI)` | Klienttypen er ændret | `isinstance(client, AsyncOpenAI)` |

---

## 4. Opdater miljøvariabler i test-fixtures

Tests angiver ofte miljøvariabler via `monkeypatch.setenv`. Opdatér disse:

| Gammel miljøvariabel | Ny miljøvariabel | Bemærkninger |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Standardkonvention for Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | Fjern | Ingen `api_version` nødvendig |
| `AZURE_OPENAI_API_VERSION` | Fjern | Ingen `api_version` nødvendig |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Behold (stadig nødvendig for `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Behold (implementeringsnavn for `model` parameter) |

---

## 5. Søg efter testkode, der skal migreres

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
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->