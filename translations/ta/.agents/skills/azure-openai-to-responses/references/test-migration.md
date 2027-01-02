# சோதனை உள்கட்டமைப்பு இடமாற்றம்

ஒரு codebase-ஐ Chat Completions-இலிருந்து Responses API-க்கு இடமாற்றும்போது, **சோதனைகள் கணிக்கக்கூடிய வகையில் தோல்வியடையும்**. எதைச் சரிசெய்ய வேண்டும் என்பதை இந்தக் குறிப்பு விளக்குகிறது.

---

## ஸ்ட்ரீமிங் பதில்களைப் போலியாக்குதல் (Python pytest)

### முக்கிய mock வகுப்புகள்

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

### செய்தி உள்ளடக்கத்தின் அடிப்படையில் mock பதில்களை வழிமாற்றுதல்

உண்மையான பயன்பாடுகள் prompt-ஐப் பொறுத்து வெவ்வேறு பதில்களை வழங்கும். இதன் அடிப்படையில் வழிமாற்றுங்கள் `input` (அல்ல `messages`):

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

### Monkeypatch பாதைகள்

| கிளையன்ட் வகை | Monkeypatch பாதை |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (ஒத்திசைவு) | `openai.resources.responses.Responses.create` |

> **முன்பு** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **பிறகு** (Responses): `openai.resources.responses.AsyncResponses.create`

### முழு fixture எடுத்துக்காட்டு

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

## 1. mock fixture-களைப் புதுப்பிக்கவும்

இதற்குப் பதிலாக `ChatCompletionChunk`-அடிப்படையிலான mock-களை மேலே உள்ள `MockResponseEvent` / `AsyncResponseIterator` வடிவத்தைப் பயன்படுத்தவும். முக்கிய மாற்றங்கள்:

| முன்பு (Chat Completions mock) | பிறகு (Responses mock) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` துண்டில் | `event.type == "response.completed"` |
| Azure-க்கே உரிய `prompt_filter_results` துண்டு | முற்றிலும் நீக்கவும் |
| Azure-க்கே உரிய `content_filter_results` ஒவ்வொரு தேர்வுக்கும் | முற்றிலும் நீக்கவும் |
| `kwargs.get("messages")` mock-இல் | `kwargs.get("input")` mock-இல் |

---

## 2. snapshot / golden கோப்புகளைப் புதுப்பிக்கவும்

சோதனைத் தொகுப்பு snapshot சோதனையைப் பயன்படுத்தினால் (எ.கா., `pytest-snapshot`, syrupy அல்லது கைமுறையாக உருவாக்கிய JSONL snapshot-கள்), எதிர்பார்க்கப்படும் வெளியீட்டு வடிவம் மாறுகிறது:

**முன்பு** (Chat Completions ஸ்ட்ரீமிங் JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**பிறகு** (Responses API ஸ்ட்ரீமிங் JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

புதிய வடிவம் மிகவும் எளிமையானது — இதில் `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`அல்லது `content_filter_results` புலங்கள் எதுவும் இல்லை. அனைத்து snapshot கோப்புகளையும் புதுப்பிக்கவும் அல்லது மீண்டும் உருவாக்கவும்.

> **குறிப்பு**: சோதனைகளை இயக்கவும்: `--snapshot-update` (pytest-snapshot) அல்லது `--update-snapshots` (syrupy) இடமாற்றிய பிறகு தானாக மீண்டும் உருவாக்க.

---

## 3. சோதனை உறுதிப்படுத்தல்களைப் புதுப்பிக்கவும்

பொதுவாக உறுதிப்படுத்தல்கள் தோல்வியடையும் விதங்கள்:

| பழைய உறுதிப்படுத்தல் | சிக்கல் | புதிய உறுதிப்படுத்தல் |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` இல்லை `_azure_ad_token_provider` பண்புக்கூறு | `isinstance(client, AsyncOpenAI)` மற்றும் `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | இல்லை `api_version` இல் `OpenAI`/`AsyncOpenAI` | முற்றிலும் நீக்கவும் |
| `isinstance(client, AsyncAzureOpenAI)` | கிளையன்ட் வகை மாறிவிட்டது | `isinstance(client, AsyncOpenAI)` |

---

## 4. சோதனை fixture-களில் சூழல் மாறிகளைப் புதுப்பிக்கவும்

சோதனைகள் பெரும்பாலும் சூழல் மாறிகளை இதன் மூலம் அமைக்கும் `monkeypatch.setenv`. இவற்றைப் புதுப்பிக்கவும்:

| பழைய சூழல் மாறி | புதிய சூழல் மாறி | குறிப்புகள் |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Azure Identity SDK-இன் வழக்கமான நடைமுறை |
| `AZURE_OPENAI_VERSION` | நீக்கவும் | இல்லை `api_version` தேவை |
| `AZURE_OPENAI_API_VERSION` | நீக்கவும் | இல்லை `api_version` தேவை |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | வைத்திருக்கவும் (இதற்கு இன்னும் தேவை `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | வைத்திருக்கவும் (இதற்கான deployment பெயர் `model` அளவுரு) |

---

## 5. இடமாற்றம் தேவைப்படும் சோதனைக் குறியீட்டைத் தேடுங்கள்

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
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->