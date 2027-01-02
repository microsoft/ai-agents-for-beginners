# Testinfrastruktur-Migration

Beim Migrieren einer Codebasis von Chat Completions zur Responses API, **schlagen Tests auf vorhersehbare Weise fehl**. Diese Referenz beschreibt, was angepasst werden muss.

---

## Mocking von Streaming-Antworten (Python pytest)

### Zentrale Mock-Klassen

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

### Mock-Antworten anhand des Nachrichteninhalts routen

Echte Apps liefern je nach Prompt unterschiedliche Antworten. Routen Sie anhand von `input` (nicht `messages`):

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

### Monkeypatch-Pfade

| Clienttyp | Monkeypatch-Pfad |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (synchron) | `openai.resources.responses.Responses.create` |

> **Vorher** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Nachher** (Responses): `openai.resources.responses.AsyncResponses.create`

### Vollständiges Fixture-Beispiel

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

## 1. Mock-Fixtures aktualisieren

Ersetzen Sie `ChatCompletionChunk`basierte Mocks durch das `MockResponseEvent` / `AsyncResponseIterator` Muster oben. Wichtige Änderungen:

| Vorher (Chat-Completions-Mock) | Nachher (Responses-Mock) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` im Chunk | `event.type == "response.completed"` |
| Azure-spezifische `prompt_filter_results` Chunk | Vollständig entfernen |
| Azure-spezifische `content_filter_results` pro Auswahl | Vollständig entfernen |
| `kwargs.get("messages")` im Mock | `kwargs.get("input")` im Mock |

---

## 2. Snapshot- / Golden-Dateien aktualisieren

Wenn die Testsuite Snapshot-Tests verwendet (z. B. `pytest-snapshot`, syrupy oder selbst entwickelte JSONL-Snapshots), ändert sich die erwartete Ausgabestruktur:

**Vorher** (Chat-Completions-Streaming-JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Nachher** (Responses-API-Streaming-JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Das neue Format ist deutlich einfacher – keine `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`oder `content_filter_results` Felder. Aktualisieren oder regenerieren Sie alle Snapshot-Dateien.

> **Tipp**: Führen Sie Tests mit `--snapshot-update` (pytest-snapshot) oder `--update-snapshots` (syrupy) nach der Migration aus, um sie automatisch neu zu generieren.

---

## 3. Test-Assertions aktualisieren

Häufige Fehler bei Assertions:

| Alte Assertion | Problem | Neue Assertion |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` hat kein `_azure_ad_token_provider` Attribut | `isinstance(client, AsyncOpenAI)` und `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Kein `api_version` bei `OpenAI`/`AsyncOpenAI` | Vollständig entfernen |
| `isinstance(client, AsyncAzureOpenAI)` | Clienttyp geändert | `isinstance(client, AsyncOpenAI)` |

---

## 4. Umgebungsvariablen in Test-Fixtures aktualisieren

Tests setzen Umgebungsvariablen häufig über `monkeypatch.setenv`. Aktualisieren Sie diese:

| Alte Umgebungsvariable | Neue Umgebungsvariable | Hinweise |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Standardkonvention des Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | Entfernen | Keine `api_version` erforderlich |
| `AZURE_OPENAI_API_VERSION` | Entfernen | Keine `api_version` erforderlich |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Beibehalten (weiterhin erforderlich für `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Beibehalten (Bereitstellungsname für `model` Parameter) |

---

## 5. Nach Testcode suchen, der migriert werden muss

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
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->