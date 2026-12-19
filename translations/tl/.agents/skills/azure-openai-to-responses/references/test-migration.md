# Paglipat ng Imprastraktura ng Pagsubok

Kapag inililipat ang isang codebase mula sa Chat Completions patungo sa Responses API, **pumapalya ang mga pagsubok sa mga paraang mahuhulaan**. Sinasaklaw ng sangguniang ito kung ano ang dapat ayusin.

---

## Pag-mock ng mga Streaming Response (Python pytest)

### Mga pangunahing mock class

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

### Pag-route ng mga mock response batay sa nilalaman ng mensahe

Naghahatid ng iba't ibang sagot ang mga totoong app batay sa prompt. Mag-route batay sa `input` (hindi `messages`):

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

### Mga path ng monkeypatch

| Uri ng client | Path ng monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (synchronous) | `openai.resources.responses.Responses.create` |

> **Bago** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Pagkatapos** (Responses): `openai.resources.responses.AsyncResponses.create`

### Halimbawa ng kumpletong fixture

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

## 1. I-update ang mga mock fixture

Palitan ang `ChatCompletionChunk`-based na mga mock gamit ang `MockResponseEvent` / `AsyncResponseIterator` pattern sa itaas. Mga pangunahing pagbabago:

| Bago (Chat Completions mock) | Pagkatapos (Responses mock) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` sa bawat chunk | `event.type == "response.completed"` |
| Partikular sa Azure `prompt_filter_results` chunk | Alisin nang buo |
| Partikular sa Azure `content_filter_results` sa bawat choice | Alisin nang buo |
| `kwargs.get("messages")` sa mock | `kwargs.get("input")` sa mock |

---

## 2. I-update ang mga snapshot / mga golden file

Kung gumagamit ang test suite ng snapshot testing (hal., `pytest-snapshot`, syrupy, o mga JSONL snapshot na sariling ginawa), nagbabago ang hugis ng inaasahang output:

**Bago** (Chat Completions streaming JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Pagkatapos** (Responses API streaming JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Mas simple nang husto ang bagong format — walang `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, o `content_filter_results` field. I-update o buuing muli ang lahat ng snapshot file.

> **Tip**: Patakbuhin ang mga test gamit ang `--snapshot-update` (pytest-snapshot) o `--update-snapshots` (syrupy) pagkatapos mag-migrate upang awtomatikong buuing muli.

---

## 3. I-update ang mga assertion sa test

Mga karaniwang pagkasira ng assertion:

| Lumang assertion | Problema | Bagong assertion |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` walang `_azure_ad_token_provider` attribute | `isinstance(client, AsyncOpenAI)` at `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Wala `api_version` sa `OpenAI`/`AsyncOpenAI` | Alisin nang buo |
| `isinstance(client, AsyncAzureOpenAI)` | Nagbago ang uri ng client | `isinstance(client, AsyncOpenAI)` |

---

## 4. I-update ang mga environment variable sa mga test fixture

Madalas magtakda ang mga test ng mga env var gamit ang `monkeypatch.setenv`. I-update ang mga ito:

| Lumang env var | Bagong env var | Mga tala |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Karaniwang kombensiyon ng Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | Alisin | Hindi `api_version` kailangan |
| `AZURE_OPENAI_API_VERSION` | Alisin | Hindi `api_version` kailangan |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Panatilihin (kailangan pa rin para sa `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Panatilihin (pangalan ng deployment para sa `model` param) |

---

## 5. Hanapin ang test code na kailangang i-migrate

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
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->