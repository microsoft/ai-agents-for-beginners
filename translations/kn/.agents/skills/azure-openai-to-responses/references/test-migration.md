# ಪರೀಕ್ಷಾ ಮೂಲಸೌಕರ್ಯ ವಲಸೆ

Chat Completions ನಿಂದ Responses API ಗೆ ಕೋಡ್‌ಬೇಸ್ ಅನ್ನು ವಲಸೆ ಮಾಡುವಾಗ, **ಪರೀಕ್ಷೆಗಳು ಊಹಿಸಬಹುದಾದ ರೀತಿಯಲ್ಲಿ ವಿಫಲವಾಗುತ್ತವೆ**. ಏನು ಸರಿಪಡಿಸಬೇಕು ಎಂಬುದನ್ನು ಈ ಉಲ್ಲೇಖ ಮಾರ್ಗದರ್ಶಿ ಒಳಗೊಂಡಿದೆ.

---

## ಸ್ಟ್ರೀಮಿಂಗ್ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಮಾಕ್ ಮಾಡುವುದು (Python pytest)

### ಮೂಲ ಮಾಕ್ ಕ್ಲಾಸ್‌ಗಳು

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

### ಸಂದೇಶದ ವಿಷಯದ ಆಧಾರದಲ್ಲಿ ಮಾಕ್ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ರೂಟ್ ಮಾಡುವುದು

ನಿಜವಾದ ಆ್ಯಪ್‌ಗಳು ಪ್ರಾಂಪ್ಟ್‌ಗೆ ಅನುಗುಣವಾಗಿ ವಿಭಿನ್ನ ಉತ್ತರಗಳನ್ನು ನೀಡುತ್ತವೆ. ಇದನ್ನು ಆಧರಿಸಿ ರೂಟ್ ಮಾಡಿ `input` (ಅಲ್ಲ `messages`):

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

### ಮಂಕಿಪ್ಯಾಚ್ ಪಥಗಳು

| ಕ್ಲೈಂಟ್ ಪ್ರಕಾರ | ಮಂಕಿಪ್ಯಾಚ್ ಪಥ |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (ಸಿಂಕ್) | `openai.resources.responses.Responses.create` |

> **ಮೊದಲು** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **ನಂತರ** (Responses): `openai.resources.responses.AsyncResponses.create`

### ಪೂರ್ಣ ಫಿಕ್ಸ್ಚರ್ ಉದಾಹರಣೆ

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

## 1. ಮಾಕ್ ಫಿಕ್ಸ್ಚರ್‌ಗಳನ್ನು ನವೀಕರಿಸಿ

ಬದಲಾಯಿಸಿ `ChatCompletionChunk`-ಆಧಾರಿತ ಮಾಕ್‌ಗಳನ್ನು ಮೇಲಿನ `MockResponseEvent` / `AsyncResponseIterator` ಮಾದರಿಯೊಂದಿಗೆ: ಪ್ರಮುಖ ಬದಲಾವಣೆಗಳು:

| ಮೊದಲು (Chat Completions ಮಾಕ್) | ನಂತರ (Responses ಮಾಕ್) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` ಚಂಕ್‌ನಲ್ಲಿ | `event.type == "response.completed"` |
| Azure-ನಿರ್ದಿಷ್ಟ `prompt_filter_results` ಚಂಕ್ | ಸಂಪೂರ್ಣವಾಗಿ ತೆಗೆದುಹಾಕಿ |
| Azure-ನಿರ್ದಿಷ್ಟ `content_filter_results` ಪ್ರತಿ ಆಯ್ಕೆಗೆ | ಸಂಪೂರ್ಣವಾಗಿ ತೆಗೆದುಹಾಕಿ |
| `kwargs.get("messages")` ಮಾಕ್‌ನಲ್ಲಿ | `kwargs.get("input")` ಮಾಕ್‌ನಲ್ಲಿ |

---

## 2. ಸ್ನ್ಯಾಪ್‌ಶಾಟ್ / ಗೋಲ್ಡನ್ ಫೈಲ್‌ಗಳನ್ನು ನವೀಕರಿಸಿ

ಪರೀಕ್ಷಾ ಸೂಟ್ ಸ್ನ್ಯಾಪ್‌ಶಾಟ್ ಪರೀಕ್ಷೆಯನ್ನು ಬಳಸುತ್ತಿದ್ದರೆ (ಉದಾ., `pytest-snapshot`syrupy, ಅಥವಾ ಕೈಯಾರೆ ರಚಿಸಿದ JSONL ಸ್ನ್ಯಾಪ್‌ಶಾಟ್‌ಗಳು)ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್‌ನ ಸ್ವರೂಪ ಬದಲಾಗುತ್ತದೆ:

**ಮೊದಲು** (Chat Completions ಸ್ಟ್ರೀಮಿಂಗ್ JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**ನಂತರ** (Responses API ಸ್ಟ್ರೀಮಿಂಗ್ JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

ಹೊಸ ಸ್ವರೂಪವು ಗಮನಾರ್ಹವಾಗಿ ಸರಳವಾಗಿದೆ — ಯಾವುದೇ `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, ಅಥವಾ `content_filter_results` ಫೀಲ್ಡ್‌ಗಳಿಲ್ಲ. ಎಲ್ಲಾ ಸ್ನ್ಯಾಪ್‌ಶಾಟ್ ಫೈಲ್‌ಗಳನ್ನು ನವೀಕರಿಸಿ ಅಥವಾ ಮರುಸೃಷ್ಟಿಸಿ.

> **ಸಲಹೆ**: ಪರೀಕ್ಷೆಗಳನ್ನು ಚಲಾಯಿಸಿ `--snapshot-update` (pytest-snapshot) ಅಥವಾ `--update-snapshots` (syrupy) ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಮರುಸೃಷ್ಟಿಸಲು ವಲಸೆ ಮಾಡಿದ ನಂತರ.

---

## 3. ಪರೀಕ್ಷಾ ಅಸರ್ಷನ್‌ಗಳನ್ನು ನವೀಕರಿಸಿ

ಸಾಮಾನ್ಯವಾಗಿ ಮುರಿಯುವ ಅಸರ್ಷನ್‌ಗಳು:

| ಹಳೆಯ ಅಸರ್ಷನ್ | ಸಮಸ್ಯೆ | ಹೊಸ ಅಸರ್ಷನ್ |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` ಇಲ್ಲ `_azure_ad_token_provider` ಗುಣಲಕ್ಷಣ | `isinstance(client, AsyncOpenAI)` ಮತ್ತು `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | ಇಲ್ಲ `api_version` ನಲ್ಲಿ `OpenAI`/`AsyncOpenAI` | ಸಂಪೂರ್ಣವಾಗಿ ತೆಗೆದುಹಾಕಿ |
| `isinstance(client, AsyncAzureOpenAI)` | ಕ್ಲೈಂಟ್ ಪ್ರಕಾರ ಬದಲಾಗಿದೆ | `isinstance(client, AsyncOpenAI)` |

---

## 4. ಪರೀಕ್ಷಾ ಫಿಕ್ಸ್ಚರ್‌ಗಳಲ್ಲಿನ ಪರಿಸರ ಚರಗಳನ್ನು ನವೀಕರಿಸಿ

ಪರೀಕ್ಷೆಗಳು ಸಾಮಾನ್ಯವಾಗಿ ಪರಿಸರ ಚರಗಳನ್ನು ಹೀಗೆ ಹೊಂದಿಸುತ್ತವೆ `monkeypatch.setenv`. ಇವುಗಳನ್ನು ನವೀಕರಿಸಿ:

| ಹಳೆಯ ಪರಿಸರ ಚರ | ಹೊಸ ಪರಿಸರ ಚರ | ಟಿಪ್ಪಣಿಗಳು |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | ಪ್ರಮಾಣಿತ Azure Identity SDK ಸಂಪ್ರದಾಯ |
| `AZURE_OPENAI_VERSION` | ತೆಗೆದುಹಾಕಿ | ಅಗತ್ಯವಿಲ್ಲ `api_version` ಅಗತ್ಯವಿದೆ |
| `AZURE_OPENAI_API_VERSION` | ತೆಗೆದುಹಾಕಿ | ಅಗತ್ಯವಿಲ್ಲ `api_version` ಅಗತ್ಯವಿದೆ |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | ಉಳಿಸಿಕೊಳ್ಳಿ (ಇದಕ್ಕೆ ಇನ್ನೂ ಅಗತ್ಯವಿದೆ `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | ಉಳಿಸಿಕೊಳ್ಳಿ (ಇದಕ್ಕಾಗಿ ನಿಯೋಜನೆಯ ಹೆಸರು `model` ಪ್ಯಾರಾಮೀಟರ್) |

---

## 5. ವಲಸೆ ಅಗತ್ಯವಿರುವ ಪರೀಕ್ಷಾ ಕೋಡ್‌ಗಾಗಿ ಹುಡುಕಿ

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
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->