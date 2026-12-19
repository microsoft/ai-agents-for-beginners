# परीक्षण पूर्वाधारको स्थानान्तरण

Chat Completions बाट Responses API मा कोडबेस स्थानान्तरण गर्दा, **परीक्षणहरूमा अनुमान गर्न सकिने किसिमका समस्या आउँछन्**. यस सन्दर्भमा के-कस्ता कुरा सुधार्ने भन्ने समेटिएको छ।

---

## स्ट्रिमिङ प्रतिक्रियाहरूको मोक बनाउने (Python pytest)

### मुख्य मोक क्लासहरू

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

### सन्देशको सामग्रीअनुसार मोक प्रतिक्रियाहरू रुट गर्ने

वास्तविक एपहरूले प्रॉम्प्टका आधारमा फरक उत्तरहरू दिन्छन्। यसका आधारमा रुट गर्नुहोस् `input` (होइन `messages`):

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

### Monkeypatch मार्गहरू

| क्लाइन्टको प्रकार | Monkeypatch मार्ग |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (सिङ्क्रोनस) | `openai.resources.responses.Responses.create` |

> **अघि** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **पछि** (Responses): `openai.resources.responses.AsyncResponses.create`

### पूर्ण फिक्स्चरको उदाहरण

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

## १. मोक फिक्स्चरहरू अद्यावधिक गर्नुहोस्

यसलाई बदल्नुहोस् `ChatCompletionChunk`-आधारित मोकहरूलाई माथिको `MockResponseEvent` / `AsyncResponseIterator` ढाँचाले बदल्नुहोस्। मुख्य परिवर्तनहरू:

| अघि (Chat Completions मोक) | पछि (Responses मोक) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` चङ्कमा | `event.type == "response.completed"` |
| Azure-विशिष्ट `prompt_filter_results` चङ्क | पूर्ण रूपमा हटाउनुहोस् |
| Azure-विशिष्ट `content_filter_results` प्रति विकल्प | पूर्ण रूपमा हटाउनुहोस् |
| `kwargs.get("messages")` मोकमा | `kwargs.get("input")` मोकमा |

---

## २. स्न्यापसट / गोल्डन फाइलहरू अद्यावधिक गर्नुहोस्

यदि परीक्षण सुइटले स्न्यापसट परीक्षण प्रयोग गर्छ भने (जस्तै, `pytest-snapshot`, syrupy, वा आफैँ बनाइएका JSONL स्न्यापसटहरू), अपेक्षित आउटपुटको ढाँचा परिवर्तन हुन्छ:

**अघि** (Chat Completions स्ट्रिमिङ JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**पछि** (Responses API स्ट्रिमिङ JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

नयाँ ढाँचा निकै सरल छ — यसमा `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, वा `content_filter_results` फिल्डहरू छैनन्। सबै स्न्यापसट फाइलहरू अद्यावधिक गर्नुहोस् वा फेरि बनाउनुहोस्।

> **सुझाव**: स्थानान्तरणपछि परीक्षणहरू चलाउन `--snapshot-update` (pytest-snapshot) वा `--update-snapshots` (syrupy) प्रयोग गरी स्वतः फेरि बनाउन सक्नुहुन्छ।

---

## ३. परीक्षणका दाबीहरू अद्यावधिक गर्नुहोस्

दाबीहरूमा प्रायः देखिने समस्याहरू:

| पुरानो दाबी | समस्या | नयाँ दाबी |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` मा छैन `_azure_ad_token_provider` विशेषता | `isinstance(client, AsyncOpenAI)` र `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | कुनै `api_version` मा `OpenAI`/`AsyncOpenAI` | पूर्ण रूपमा हटाउनुहोस् |
| `isinstance(client, AsyncAzureOpenAI)` | क्लाइन्टको प्रकार परिवर्तन भयो | `isinstance(client, AsyncOpenAI)` |

---

## ४. परीक्षण फिक्स्चरहरूमा वातावरणीय चरहरू अद्यावधिक गर्नुहोस्

परीक्षणहरूले प्रायः `monkeypatch.setenv`मार्फत वातावरणीय चरहरू सेट गर्छन्। यी अद्यावधिक गर्नुहोस्:

| पुरानो वातावरणीय चर | नयाँ वातावरणीय चर | टिप्पणीहरू |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Azure Identity SDK को मानक परिपाटी |
| `AZURE_OPENAI_VERSION` | हटाउनुहोस् | कुनै `api_version` आवश्यक छैन |
| `AZURE_OPENAI_API_VERSION` | हटाउनुहोस् | कुनै `api_version` आवश्यक छैन |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | राख्नुहोस् (का लागि अझै आवश्यक छ `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | राख्नुहोस् (का लागि डिप्लोयमेन्ट नाम `model` प्यारामिटर) |

---

## ५. स्थानान्तरण गर्नुपर्ने परीक्षण कोड खोज्नुहोस्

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
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->