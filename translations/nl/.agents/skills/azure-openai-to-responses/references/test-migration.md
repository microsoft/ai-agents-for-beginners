# Migratie van testinfrastructuur

Bij het migreren van een codebase van Chat Completions naar de Responses API **gaan tests op voorspelbare manieren stuk**. In deze referentie lees je wat je moet aanpassen.

---

## Streamingresponses mocken (Python pytest)

### Kernklassen voor mocks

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

### Mockresponses routeren op basis van berichtinhoud

Echte apps geven verschillende antwoorden afhankelijk van de prompt. Routeer op `input` (niet `messages`):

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

### Paden monkeypatchen

| Clienttype | Monkeypatchpad |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (synchroon) | `openai.resources.responses.Responses.create` |

> **Voor** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Na** (Responses): `openai.resources.responses.AsyncResponses.create`

### Volledig fixturevoorbeeld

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

## 1. Mockfixtures bijwerken

Vervang `ChatCompletionChunk`gebaseerde mocks door het `MockResponseEvent` / `AsyncResponseIterator` patroon hierboven. Belangrijke wijzigingen:

| Voor (Chat Completions-mock) | Na (Responses-mock) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` in chunk | `event.type == "response.completed"` |
| Azure-specifieke `prompt_filter_results` chunk | Volledig verwijderen |
| Azure-specifieke `content_filter_results` per keuze | Volledig verwijderen |
| `kwargs.get("messages")` in mock | `kwargs.get("input")` in mock |

---

## 2. Snapshotbestanden / bijwerken

Als de testsuite snapshot-testing gebruikt (bijv. `pytest-snapshot`, syrupy of handmatig gemaakte JSONL-snapshots), verandert de vorm van de verwachte uitvoer:

**Voor** (Chat Completions-streaming-JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Na** (Responses API-streaming-JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

De nieuwe vorm is aanzienlijk eenvoudiger — geen `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, of `content_filter_results` velden. Werk alle snapshotbestanden bij of genereer ze opnieuw.

> **Tip**: Voer tests uit met `--snapshot-update` (pytest-snapshot) of `--update-snapshots` (syrupy) na de migratie om ze automatisch opnieuw te genereren.

---

## 3. Testasserties bijwerken

Veelvoorkomende problemen met asserties:

| Oude assertie | Probleem | Nieuwe assertie |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` heeft geen `_azure_ad_token_provider` attribuut | `isinstance(client, AsyncOpenAI)` en `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Geen `api_version` op `OpenAI`/`AsyncOpenAI` | Volledig verwijderen |
| `isinstance(client, AsyncAzureOpenAI)` | Clienttype gewijzigd | `isinstance(client, AsyncOpenAI)` |

---

## 4. Omgevingsvariabelen in testfixtures bijwerken

Tests stellen omgevingsvariabelen vaak in via `monkeypatch.setenv`. Werk deze bij:

| Oude omgevingsvariabele | Nieuwe omgevingsvariabele | Opmerkingen |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Standaardconventie van de Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | Verwijderen | Niet `api_version` nodig |
| `AZURE_OPENAI_API_VERSION` | Verwijderen | Niet `api_version` nodig |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Behouden (nog steeds nodig voor `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Behouden (implementatienaam voor `model` parameter) |

---

## 5. Zoek naar testcode die moet worden gemigreerd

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
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->