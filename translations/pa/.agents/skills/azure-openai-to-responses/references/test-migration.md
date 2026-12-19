# ਟੈਸਟ ਇਨਫ੍ਰਾਸਟ੍ਰਕਚਰ ਮਾਈਗ੍ਰੇਸ਼ਨ

ਜਦੋਂ Chat Completions ਤੋਂ Responses API ਵੱਲ ਕੋਡਬੇਸ ਮਾਈਗ੍ਰੇਟ ਕਰਦੇ ਹੋ, **ਤਾਂ ਟੈਸਟਾਂ ਵਿੱਚ ਅਨੁਮਾਨਯੋਗ ਤਰੀਕਿਆਂ ਨਾਲ ਤਬਦੀਲੀਆਂ ਆਉਂਦੀਆਂ ਹਨ**. ਇਸ ਹਵਾਲਾ-ਗਾਈਡ ਵਿੱਚ ਦੱਸਿਆ ਗਿਆ ਹੈ ਕਿ ਕੀ ਠੀਕ ਕਰਨਾ ਹੈ।

---

## ਸਟ੍ਰੀਮਿੰਗ ਜਵਾਬਾਂ ਦੀ ਮੌਕਿੰਗ (Python pytest)

### ਮੁੱਖ ਮੌਕ ਕਲਾਸਾਂ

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

### ਸੁਨੇਹੇ ਦੀ ਸਮੱਗਰੀ ਦੇ ਆਧਾਰ ’ਤੇ ਮੌਕ ਜਵਾਬਾਂ ਨੂੰ ਰੂਟ ਕਰਨਾ

ਅਸਲੀ ਐਪਾਂ ਪ੍ਰੌਂਪਟ ਦੇ ਆਧਾਰ ’ਤੇ ਵੱਖਰੇ ਜਵਾਬ ਦਿੰਦੀਆਂ ਹਨ। ਇਸ ਦੇ ਆਧਾਰ ’ਤੇ ਰੂਟ ਕਰੋ `input` (ਦੀ ਬਜਾਏ `messages`):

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

### ਮੌਂਕੀਪੈਚ ਪਾਥ

| ਕਲਾਇੰਟ ਦੀ ਕਿਸਮ | ਮੌਂਕੀਪੈਚ ਪਾਥ |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (ਸਿੰਕ) | `openai.resources.responses.Responses.create` |

> **ਪਹਿਲਾਂ** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **ਬਾਅਦ** (Responses): `openai.resources.responses.AsyncResponses.create`

### ਪੂਰੀ ਫਿਕਸਚਰ ਉਦਾਹਰਨ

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

## 1. ਮੌਕ ਫਿਕਸਚਰ ਅੱਪਡੇਟ ਕਰੋ

ਨੂੰ ਬਦਲੋ `ChatCompletionChunk`-ਆਧਾਰਿਤ ਮੌਕਾਂ ਨਾਲ `MockResponseEvent` / `AsyncResponseIterator` ਉੱਪਰ ਦਿੱਤੇ ਪੈਟਰਨ ਨਾਲ। ਮੁੱਖ ਤਬਦੀਲੀਆਂ:

| ਪਹਿਲਾਂ (Chat Completions ਮੌਕ) | ਬਾਅਦ (Responses ਮੌਕ) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` ਚੰਕ ਵਿੱਚ | `event.type == "response.completed"` |
| Azure-ਵਿਸ਼ੇਸ਼ `prompt_filter_results` ਚੰਕ | ਪੂਰੀ ਤਰ੍ਹਾਂ ਹਟਾਓ |
| Azure-ਵਿਸ਼ੇਸ਼ `content_filter_results` ਹਰੇਕ ਚੋਣ ਲਈ | ਪੂਰੀ ਤਰ੍ਹਾਂ ਹਟਾਓ |
| `kwargs.get("messages")` ਮੌਕ ਵਿੱਚ | `kwargs.get("input")` ਮੌਕ ਵਿੱਚ |

---

## 2. ਸਨੈਪਸ਼ਾਟ ਅੱਪਡੇਟ ਕਰੋ / ਗੋਲਡਨ ਫ਼ਾਈਲਾਂ

ਜੇ ਟੈਸਟ ਸੂਟ ਸਨੈਪਸ਼ਾਟ ਟੈਸਟਿੰਗ ਵਰਤਦਾ ਹੈ (ਜਿਵੇਂ ਕਿ `pytest-snapshot`, syrupy, ਜਾਂ ਹੱਥ ਨਾਲ ਬਣਾਏ JSONL ਸਨੈਪਸ਼ਾਟ), ਤਾਂ ਉਮੀਦ ਕੀਤੇ ਆਉਟਪੁੱਟ ਦੀ ਬਣਤਰ ਬਦਲ ਜਾਂਦੀ ਹੈ:

**ਪਹਿਲਾਂ** (Chat Completions ਸਟ੍ਰੀਮਿੰਗ JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**ਬਾਅਦ** (Responses API ਸਟ੍ਰੀਮਿੰਗ JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

ਨਵੀਂ ਬਣਤਰ ਕਾਫ਼ੀ ਸਰਲ ਹੈ — ਇਸ ਵਿੱਚ ਨਹੀਂ ਹਨ `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, ਜਾਂ `content_filter_results` ਫ਼ੀਲਡ। ਸਾਰੀਆਂ ਸਨੈਪਸ਼ਾਟ ਫ਼ਾਈਲਾਂ ਅੱਪਡੇਟ ਕਰੋ ਜਾਂ ਮੁੜ ਬਣਾਓ।

> **ਸੁਝਾਅ**: ਟੈਸਟ ਚਲਾਓ `--snapshot-update` (pytest-snapshot) ਜਾਂ `--update-snapshots` (syrupy) ਮਾਈਗ੍ਰੇਸ਼ਨ ਤੋਂ ਬਾਅਦ ਆਪਣੇ ਆਪ ਮੁੜ ਬਣਾਉਣ ਲਈ।

---

## 3. ਟੈਸਟ ਅਸਰਸ਼ਨ ਅੱਪਡੇਟ ਕਰੋ

ਅਸਰਸ਼ਨਾਂ ਵਿੱਚ ਆਮ ਤੌਰ ’ਤੇ ਆਉਣ ਵਾਲੀਆਂ ਸਮੱਸਿਆਵਾਂ:

| ਪੁਰਾਣਾ ਅਸਰਸ਼ਨ | ਸਮੱਸਿਆ | ਨਵਾਂ ਅਸਰਸ਼ਨ |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` ਵਿੱਚ ਨਹੀਂ ਹੈ `_azure_ad_token_provider` ਐਟ੍ਰਿਬਿਊਟ | `isinstance(client, AsyncOpenAI)` ਅਤੇ `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | ਨਹੀਂ `api_version` ’ਤੇ `OpenAI`/`AsyncOpenAI` | ਪੂਰੀ ਤਰ੍ਹਾਂ ਹਟਾਓ |
| `isinstance(client, AsyncAzureOpenAI)` | ਕਲਾਇੰਟ ਦੀ ਕਿਸਮ ਬਦਲ ਗਈ | `isinstance(client, AsyncOpenAI)` |

---

## 4. ਟੈਸਟ ਫਿਕਸਚਰਾਂ ਵਿੱਚ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਅੱਪਡੇਟ ਕਰੋ

ਟੈਸਟ ਅਕਸਰ env vars ਸੈੱਟ ਕਰਦੇ ਹਨ `monkeypatch.setenv`। ਇਹਨਾਂ ਨੂੰ ਅੱਪਡੇਟ ਕਰੋ:

| ਪੁਰਾਣਾ env var | ਨਵਾਂ env var | ਨੋਟਸ |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Azure Identity SDK ਦਾ ਮਿਆਰੀ ਰਿਵਾਜ |
| `AZURE_OPENAI_VERSION` | ਹਟਾਓ | ਨਹੀਂ `api_version` ਲੋੜੀਂਦਾ |
| `AZURE_OPENAI_API_VERSION` | ਹਟਾਓ | ਨਹੀਂ `api_version` ਲੋੜੀਂਦਾ |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | ਰੱਖੋ (ਹਾਲੇ ਵੀ ਲੋੜੀਂਦਾ ਹੈ `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | ਰੱਖੋ (ਲਈ ਡਿਪਲੌਇਮੈਂਟ ਨਾਮ `model` ਪੈਰਾਮੀਟਰ) |

---

## 5. ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੀ ਲੋੜ ਵਾਲੇ ਟੈਸਟ ਕੋਡ ਦੀ ਖੋਜ ਕਰੋ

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
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->