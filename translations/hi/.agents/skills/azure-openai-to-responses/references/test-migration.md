# परीक्षण अवसंरचना का माइग्रेशन

Chat Completions से Responses API पर कोडबेस माइग्रेट करते समय, **परीक्षण अनुमानित तरीकों से विफल होते हैं**. इस संदर्भ में बताया गया है कि क्या ठीक करना है।

---

## स्ट्रीमिंग प्रतिक्रियाओं का मॉकिंग (Python pytest)

### मुख्य मॉक क्लास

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

### संदेश की सामग्री के आधार पर मॉक प्रतिक्रियाओं को रूट करना

वास्तविक ऐप्स प्रॉम्प्ट के आधार पर अलग-अलग उत्तर देते हैं। इनके आधार पर रूट करें `input` (न कि `messages`):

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

### मंकीपैच पथ

| क्लाइंट का प्रकार | मंकीपैच पथ |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (सिंक) | `openai.resources.responses.Responses.create` |

> **पहले** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **बाद में** (Responses): `openai.resources.responses.AsyncResponses.create`

### पूरा फ़िक्स्चर उदाहरण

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

## 1. मॉक फ़िक्स्चर अपडेट करें

बदलें `ChatCompletionChunk`-आधारित मॉक को `MockResponseEvent` / `AsyncResponseIterator` ऊपर दिए गए पैटर्न से। मुख्य बदलाव:

| पहले (Chat Completions मॉक) | बाद में (Responses मॉक) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` चंक में | `event.type == "response.completed"` |
| Azure-विशिष्ट `prompt_filter_results` चंक | पूरी तरह हटाएँ |
| Azure-विशिष्ट `content_filter_results` प्रति विकल्प | पूरी तरह हटाएँ |
| `kwargs.get("messages")` मॉक में | `kwargs.get("input")` मॉक में |

---

## 2. स्नैपशॉट / गोल्डन फ़ाइलें अपडेट करें

यदि परीक्षण सूट में स्नैपशॉट परीक्षण का उपयोग होता है (उदाहरण के लिए, `pytest-snapshot`, syrupy या हाथ से बनाए गए JSONL स्नैपशॉट), तो अपेक्षित आउटपुट का स्वरूप बदल जाता है:

**पहले** (Chat Completions स्ट्रीमिंग JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**बाद में** (Responses API स्ट्रीमिंग JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

नया स्वरूप काफ़ी सरल है — इसमें `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`या `content_filter_results` फ़ील्ड नहीं हैं। सभी स्नैपशॉट फ़ाइलें अपडेट करें या फिर से जनरेट करें।

> **सुझाव**: इनके साथ परीक्षण चलाएँ `--snapshot-update` (pytest-snapshot) या `--update-snapshots` (syrupy) माइग्रेशन के बाद इन्हें अपने आप फिर से जनरेट करने के लिए।

---

## 3. परीक्षण अभिकथन अपडेट करें

अभिकथनों में आम समस्याएँ:

| पुराना अभिकथन | समस्या | नया अभिकथन |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` में नहीं है `_azure_ad_token_provider` विशेषता | `isinstance(client, AsyncOpenAI)` और `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | नहीं `api_version` पर `OpenAI`/`AsyncOpenAI` | पूरी तरह हटाएँ |
| `isinstance(client, AsyncAzureOpenAI)` | क्लाइंट का प्रकार बदल गया | `isinstance(client, AsyncOpenAI)` |

---

## 4. परीक्षण फ़िक्स्चर में पर्यावरण चर अपडेट करें

परीक्षण अक्सर env vars को `monkeypatch.setenv`के ज़रिए सेट करते हैं। इन्हें अपडेट करें:

| पुराना env var | नया env var | टिप्पणियाँ |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Azure Identity SDK का मानक तरीका |
| `AZURE_OPENAI_VERSION` | हटाएँ | की `api_version` ज़रूरत नहीं |
| `AZURE_OPENAI_API_VERSION` | हटाएँ | की `api_version` ज़रूरत नहीं |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | रखें (के लिए अब भी ज़रूरी है `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | रखें (के लिए डिप्लॉयमेंट का नाम `model` पैरामीटर) |

---

## ऐसा परीक्षण कोड खोजें जिसे माइग्रेट करने की ज़रूरत है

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
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->