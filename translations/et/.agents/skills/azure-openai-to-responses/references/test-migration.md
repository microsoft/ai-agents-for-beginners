# Testitaristu migreerimine

Koodibaasi Chat Completionsilt Responses API-le migreerimisel **tekivad testides ettearvatavad tõrked**. See juhend annab ülevaate parandamist vajavast.

---

## Voogedastusega vastuste matkimine (Python pytest)

### Peamised matkimisklassid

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

### Matkitud vastuste suunamine sõnumi sisu järgi

Päris rakendused annavad viiba põhjal erinevaid vastuseid. Suuna vastused `input` (mitte `messages`):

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

### Monkeypatchi teed

| Kliendi tüüp | Monkeypatchi tee |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (sünkroonne) | `openai.resources.responses.Responses.create` |

> **Enne** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Pärast** (Responses): `openai.resources.responses.AsyncResponses.create`

### Täielik fixture’i näide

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

## 1. Uuenda matkimisfixture’e

Asenda `ChatCompletionChunk`põhised matkingud ülaltoodud `MockResponseEvent` / `AsyncResponseIterator` mustriga. Peamised muudatused:

| Enne (Chat Completionsi matking) | Pärast (Responsesi matking) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` tüki kohta | `event.type == "response.completed"` |
| Azure’i-spetsiifiline `prompt_filter_results` tükk | Eemalda täielikult |
| Azure’i-spetsiifiline `content_filter_results` valiku kohta | Eemalda täielikult |
| `kwargs.get("messages")` matkingus | `kwargs.get("input")` matkingus |

---

## 2. Uuenda snapshot- / golden-faile

Kui testikomplekt kasutab snapshot-testimist (nt `pytest-snapshot`, syrupy’t või käsitsi koostatud JSONL-snapshot’e), muutub oodatava väljundi kuju:

**Enne** (Chat Completionsi voogedastusega JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Pärast** (Responses API voogedastusega JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Uus kuju on märksa lihtsam — puuduvad `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, ega `content_filter_results` väljad. Uuenda või loo uuesti kõik snapshot-failid.

> **Nõuanne**: Käivita testid käsuga `--snapshot-update` (pytest-snapshot) või `--update-snapshots` (syrupy) pärast migreerimist, et need automaatselt uuesti luua.

---

## 3. Uuenda testiväiteid

Levinud testiväidete tõrked:

| Vana testiväide | Probleem | Uus testiväide |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` puudub `_azure_ad_token_provider` atribuut | `isinstance(client, AsyncOpenAI)` ja `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Puudub `api_version` jaotises `OpenAI`/`AsyncOpenAI` | Eemalda täielikult |
| `isinstance(client, AsyncAzureOpenAI)` | Kliendi tüüp muutus | `isinstance(client, AsyncOpenAI)` |

---

## 4. Uuenda testifixture’ite keskkonnamuutujaid

Testides määratakse keskkonnamuutujaid sageli käsuga `monkeypatch.setenv`. Uuenda neid:

| Vana keskkonnamuutuja | Uus keskkonnamuutuja | Märkused |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Azure Identity SDK standardne tava |
| `AZURE_OPENAI_VERSION` | Eemalda | Pole `api_version` vajalik |
| `AZURE_OPENAI_API_VERSION` | Eemalda | Pole `api_version` vajalik |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Jäta alles (on endiselt vajalik `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Jäta alles (juurutuse nimi `model` parameetri jaoks) |

---

## 5. Otsi testikoodist migreerimist vajavaid kohti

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
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->