# Tesztinfrastruktúra migrációja

Amikor egy kódbázist a Chat Completionsről a Responses API-ra migrálsz, **a tesztek előre látható módon elromlanak**. Ez az útmutató összefoglalja, mit kell javítani.

---

## Streaming válaszok mockolása (Python pytest)

### Alapvető mock osztályok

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

### Mock válaszok irányítása az üzenet tartalma alapján

A valódi alkalmazások a prompttól függően különböző válaszokat adnak. Az útválasztás alapja legyen `input` (ne `messages`):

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

### Monkeypatch útvonalak

| Kliens típusa | Monkeypatch útvonal |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (szinkron) | `openai.resources.responses.Responses.create` |

> **Előtte** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Utána** (Responses): `openai.resources.responses.AsyncResponses.create`

### Teljes fixture-példa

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

## 1. A mock fixture-ök frissítése

Cseréld le a `ChatCompletionChunk`alapú mockokat a fenti `MockResponseEvent` / `AsyncResponseIterator` mintára. Főbb változások:

| Előtte (Chat Completions mock) | Utána (Responses mock) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` a chunkban | `event.type == "response.completed"` |
| Azure-specifikus `prompt_filter_results` chunk | Teljesen eltávolítandó |
| Azure-specifikus `content_filter_results` választásonként | Teljesen eltávolítandó |
| `kwargs.get("messages")` a mockban | `kwargs.get("input")` a mockban |

---

## 2. A snapshot / golden fájlok frissítése

Ha a tesztcsomag snapshottesztelést használ (például `pytest-snapshot`, syrupy-t vagy kézzel készített JSONL snapshotokat), akkor a várt kimeneti forma megváltozik:

**Előtte** (Chat Completions streaming JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Utána** (Responses API streaming JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Az új forma sokkal egyszerűbb — nincs benne `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`vagy `content_filter_results` mező. Frissítsd vagy generáld újra az összes snapshotfájlt.

> **Tipp**: Futtasd a teszteket a `--snapshot-update` (pytest-snapshot) vagy a `--update-snapshots` (syrupy) használatával a migráció után, hogy automatikusan újrageneráld őket.

---

## 3. A tesztállítások frissítése

Gyakori problémák a tesztállításoknál:

| Régi tesztállítás | Probléma | Új tesztállítás |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` nem rendelkezik `_azure_ad_token_provider` attribútummal | `isinstance(client, AsyncOpenAI)` és `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Nincs `api_version` a következőn: `OpenAI`/`AsyncOpenAI` | Teljesen eltávolítandó |
| `isinstance(client, AsyncAzureOpenAI)` | A kliens típusa megváltozott | `isinstance(client, AsyncOpenAI)` |

---

## 4. A környezeti változók frissítése a teszt-fixture-ökben

A tesztek gyakran környezeti változókat állítanak be a következővel: `monkeypatch.setenv`. Ezeket frissítsd:

| Régi környezeti változó | Új környezeti változó | Megjegyzések |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Az Azure Identity SDK szokásos konvenciója |
| `AZURE_OPENAI_VERSION` | Eltávolítandó | Nincs `api_version` szükség |
| `AZURE_OPENAI_API_VERSION` | Eltávolítandó | Nincs `api_version` szükség |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Megtartandó (továbbra is szükséges a következőhöz: `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Megtartandó (a következőhöz tartozó deployment name `model` paraméter) |

---

## 5. Keresd meg a migrálandó tesztkódokat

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
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->