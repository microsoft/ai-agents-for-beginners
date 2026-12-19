# Migracija testne infrastrukture

Pri migraciji kodne zbirke iz Chat Completions v Responses API, **se testi predvidljivo pokvarijo**. Ta referenca opisuje, kaj je treba popraviti.

---

## Mockiranje pretočnih odgovorov (Python pytest)

### Osrednji razredi mockov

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

### Usmerjanje mock odgovorov glede na vsebino sporočila

Resnične aplikacije ponujajo različne odgovore glede na poziv. Usmerjajte glede na `input` (ne `messages`):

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

### Poti monkeypatch

| Vrsta odjemalca | Pot monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (sinhrono) | `openai.resources.responses.Responses.create` |

> **Pred** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Po** (Responses): `openai.resources.responses.AsyncResponses.create`

### Celoten primer fixture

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

## 1. Posodobite mock fixture

Zamenjajte `ChatCompletionChunk`mocke, ki temeljijo na, z vzorcem `MockResponseEvent` / `AsyncResponseIterator` zgoraj. Ključne spremembe:

| Pred (mock Chat Completions) | Po (mock Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` v kosu | `event.type == "response.completed"` |
| Specifično za Azure `prompt_filter_results` kos | V celoti odstranite |
| Specifično za Azure `content_filter_results` na izbiro | V celoti odstranite |
| `kwargs.get("messages")` v mocku | `kwargs.get("input")` v mocku |

---

## 2. Posodobite posnetke / in zlate datoteke

Če testna zbirka uporablja testiranje s posnetki (npr. `pytest-snapshot`, syrupy ali ročno izdelane posnetke JSONL), se pričakovana oblika izhoda spremeni:

**Pred** (pretočni JSONL Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Po** (pretočni JSONL za Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Nova oblika je precej preprostejša — brez `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`ali `content_filter_results` polj. Posodobite ali znova ustvarite vse datoteke s posnetki.

> **Namig**: Zaženite teste z `--snapshot-update` (pytest-snapshot) ali `--update-snapshots` (syrupy) po selitvi, da jih samodejno znova ustvarite.

---

## 3. Posodobite trditve v testih

Pogoste težave s trditvami:

| Stara trditev | Težava | Nova trditev |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` nima `_azure_ad_token_provider` atributa | `isinstance(client, AsyncOpenAI)` in `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Ni `api_version` na `OpenAI`/`AsyncOpenAI` | V celoti odstranite |
| `isinstance(client, AsyncAzureOpenAI)` | Vrsta odjemalca se je spremenila | `isinstance(client, AsyncOpenAI)` |

---

## 4. Posodobite spremenljivke okolja v testnih fixtureih

Testi pogosto nastavijo spremenljivke okolja prek `monkeypatch.setenv`. Posodobite jih:

| Stara spremenljivka okolja | Nova spremenljivka okolja | Opombe |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Standardna konvencija SDK-ja Azure Identity |
| `AZURE_OPENAI_VERSION` | Odstranite | Ni `api_version` potrebno |
| `AZURE_OPENAI_API_VERSION` | Odstranite | Ni `api_version` potrebno |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Ohranite (še vedno potrebna za `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Ohranite (ime uvedbe za `model` parameter) |

---

## 5. Poiščite testno kodo, ki jo je treba preseliti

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
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->