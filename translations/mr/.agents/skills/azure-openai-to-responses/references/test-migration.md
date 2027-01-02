# चाचणी पायाभूत सुविधांचे स्थलांतर

Chat Completions मधून Responses API मध्ये कोडबेस स्थलांतरित करताना, **चाचण्या अपेक्षित पद्धतीने अयशस्वी होतात**. काय दुरुस्त करायचे याचा हा संदर्भ आहे.

---

## स्ट्रीमिंग प्रतिसादांचे मॉकिंग (Python pytest)

### मुख्य मॉक वर्ग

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

### संदेशातील मजकुरानुसार मॉक प्रतिसादांचे रूटिंग

वास्तविक अॅप्स प्रॉम्प्टनुसार वेगवेगळी उत्तरे देतात. यानुसार रूट करा `input` (नव्हे `messages`):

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

### मंकीपॅच पथ

| क्लायंटचा प्रकार | मंकीपॅच पथ |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (समकालिक) | `openai.resources.responses.Responses.create` |

> **आधी** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **नंतर** (Responses): `openai.resources.responses.AsyncResponses.create`

### पूर्ण फिक्स्चर उदाहरण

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

## 1. मॉक फिक्स्चर अद्यतनित करा

बदला `ChatCompletionChunk`-आधारित मॉकच्या जागी वरील `MockResponseEvent` / `AsyncResponseIterator` पॅटर्न वापरा. मुख्य बदल:

| आधी (Chat Completions मॉक) | नंतर (Responses मॉक) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` chunk मध्ये | `event.type == "response.completed"` |
| Azure-विशिष्ट `prompt_filter_results` chunk | पूर्णपणे काढून टाका |
| Azure-विशिष्ट `content_filter_results` प्रत्येक पर्यायासाठी | पूर्णपणे काढून टाका |
| `kwargs.get("messages")` मॉकमध्ये | `kwargs.get("input")` मॉकमध्ये |

---

## 2. स्नॅपशॉट / गोल्डन फाइल्स अद्यतनित करा

चाचणी संच स्नॅपशॉट चाचणी वापरत असल्यास (उदा., `pytest-snapshot`, syrupy किंवा स्वतः तयार केलेले JSONL स्नॅपशॉट), अपेक्षित आउटपुटचा आकार बदलतो:

**आधी** (Chat Completions स्ट्रीमिंग JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**नंतर** (Responses API स्ट्रीमिंग JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

नवीन रचना खूपच सोपी आहे — यात नाही `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, किंवा `content_filter_results` फील्ड्स. सर्व स्नॅपशॉट फाइल्स अद्यतनित करा किंवा पुन्हा तयार करा.

> **टीप**: चाचण्या चालवा `--snapshot-update` (pytest-snapshot) किंवा `--update-snapshots` (syrupy) स्थलांतरानंतर आपोआप पुन्हा तयार करण्यासाठी.

---

## 3. चाचणी assertions अद्यतनित करा

सामान्य assertion अयशस्वी होण्याची कारणे:

| जुना assertion | समस्या | नवीन assertion |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` यात नाही `_azure_ad_token_provider` गुणधर्म | `isinstance(client, AsyncOpenAI)` आणि `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | नाही `api_version` वर `OpenAI`/`AsyncOpenAI` | पूर्णपणे काढून टाका |
| `isinstance(client, AsyncAzureOpenAI)` | क्लायंटचा प्रकार बदलला | `isinstance(client, AsyncOpenAI)` |

---

## 4. चाचणी फिक्स्चरमधील पर्यावरणीय चल अद्यतनित करा

चाचण्या अनेकदा env vars यांच्याद्वारे सेट करतात `monkeypatch.setenv`. हे अद्यतनित करा:

| जुना env var | नवीन env var | टिपा |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Azure Identity SDK ची प्रमाणित पद्धत |
| `AZURE_OPENAI_VERSION` | काढून टाका | नाही `api_version` आवश्यक |
| `AZURE_OPENAI_API_VERSION` | काढून टाका | नाही `api_version` आवश्यक |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | ठेवा (साठी अजूनही आवश्यक `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | ठेवा (साठी डिप्लॉयमेंटचे नाव `model` पॅरामीटर) |

---

## 5. स्थलांतर आवश्यक असलेला चाचणी कोड शोधा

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
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->