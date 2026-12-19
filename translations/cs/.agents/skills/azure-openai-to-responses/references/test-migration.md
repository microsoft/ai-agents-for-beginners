# Migrace testovací infrastruktury

Při migraci kódové základny z Chat Completions na Responses API, **se testy předvídatelně rozbíjejí**. Tento přehled uvádí, co je třeba opravit.

---

## Mockování streamovaných odpovědí (Python pytest)

### Základní třídy mocků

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

### Směrování mockovaných odpovědí podle obsahu zprávy

Skutečné aplikace poskytují různé odpovědi podle zadání. Směrujte podle `input` (nikoli `messages`):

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

### Cesty monkeypatch

| Typ klienta | Cesta monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (synchronní) | `openai.resources.responses.Responses.create` |

> **Před** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Po** (Responses): `openai.resources.responses.AsyncResponses.create`

### Úplný příklad fixture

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

## 1. Aktualizujte mock fixture

Nahraďte mocky založené na `ChatCompletionChunk`strukturou `MockResponseEvent` / `AsyncResponseIterator` uvedenou výše. Klíčové změny:

| Před (Mock Chat Completions) | Po (Mock Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` v chunku | `event.type == "response.completed"` |
| specifické pro Azure `prompt_filter_results` chunku | Úplně odstranit |
| specifické pro Azure `content_filter_results` na volbu | Úplně odstranit |
| `kwargs.get("messages")` v mocku | `kwargs.get("input")` v mocku |

---

## 2. Aktualizujte snapshoty / a golden soubory

Pokud testovací sada používá snapshot testing (např. `pytest-snapshot`, syrupy nebo ručně vytvořené snapshoty JSONL), očekávaný tvar výstupu se změní:

**Před** (Streamované JSONL Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Po** (Streamované JSONL Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Nový tvar je výrazně jednodušší — žádné `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, ani `content_filter_results` pole. Aktualizujte nebo znovu vygenerujte všechny soubory snapshotů.

> **Tip**: Spusťte testy pomocí `--snapshot-update` (pytest-snapshot) nebo `--update-snapshots` (syrupy) po migraci, aby se automaticky znovu vygenerovaly.

---

## 3. Aktualizujte testovací aserce

Běžné problémy s nefunkčními asercemi:

| Stará aserce | Problém | Nová aserce |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` nemá žádný `_azure_ad_token_provider` atribut | `isinstance(client, AsyncOpenAI)` a `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Žádné `api_version` na `OpenAI`/`AsyncOpenAI` | Úplně odstranit |
| `isinstance(client, AsyncAzureOpenAI)` | Typ klienta se změnil | `isinstance(client, AsyncOpenAI)` |

---

## 4. Aktualizujte proměnné prostředí v testovacích fixturech

Testy často nastavují proměnné prostředí pomocí `monkeypatch.setenv`. Aktualizujte tyto:

| Stará proměnná prostředí | Nová proměnná prostředí | Poznámky |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Standardní konvence Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | Odebrat | Žádné `api_version` není potřeba |
| `AZURE_OPENAI_API_VERSION` | Odebrat | Žádné `api_version` není potřeba |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Ponechat (stále potřebné pro `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Ponechat (název nasazení pro `model` parametr) |

---

## 5. Vyhledejte testovací kód, který je třeba migrovat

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
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->