# টেস্ট অবকাঠামো স্থানান্তর

কোনো কোডবেস Chat Completions থেকে Responses API-তে স্থানান্তর করার সময়, **পরীক্ষাগুলো অনুমেয়ভাবেই ভেঙে যায়**. কী কী ঠিক করতে হবে, এই নির্দেশিকায় তা তুলে ধরা হয়েছে।

---

## স্ট্রিমিং রেসপন্স মক করা (Python pytest)

### মূল মক ক্লাস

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

### মেসেজের বিষয়বস্তু অনুযায়ী মক রেসপন্স রাউট করা

বাস্তব অ্যাপগুলো প্রম্পট অনুযায়ী ভিন্ন উত্তর দেয়। রাউটিংয়ের জন্য `input` (নয়, বরং `messages`):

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

### Monkeypatch পাথ

| ক্লায়েন্টের ধরন | Monkeypatch পাথ |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (সিঙ্ক) | `openai.resources.responses.Responses.create` |

> **আগে** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **পরে** (Responses): `openai.resources.responses.AsyncResponses.create`

### সম্পূর্ণ ফিক্সচার উদাহরণ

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

## ১. মক ফিক্সচার হালনাগাদ করুন

প্রতিস্থাপন করুন `ChatCompletionChunk`-ভিত্তিক মকগুলোকে ওপরের `MockResponseEvent` / `AsyncResponseIterator` প্যাটার্ন দিয়ে। মূল পরিবর্তনগুলো হলো:

| আগে (Chat Completions মক) | পরে (Responses মক) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` চাঙ্কে | `event.type == "response.completed"` |
| Azure-নির্দিষ্ট `prompt_filter_results` চাঙ্ক | সম্পূর্ণ সরিয়ে ফেলুন |
| Azure-নির্দিষ্ট `content_filter_results` প্রতি চয়েসে | সম্পূর্ণ সরিয়ে ফেলুন |
| `kwargs.get("messages")` মকে | `kwargs.get("input")` মকে |

---

## ২. স্ন্যাপশট / গোল্ডেন ফাইল হালনাগাদ করুন

পরীক্ষার স্যুটে স্ন্যাপশট টেস্টিং ব্যবহার করা হলে (যেমন, `pytest-snapshot`, syrupy, অথবা হাতে তৈরি JSONL স্ন্যাপশট), প্রত্যাশিত আউটপুটের গঠন বদলে যায়:

**আগে** (Chat Completions স্ট্রিমিং JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**পরে** (Responses API স্ট্রিমিং JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

নতুন গঠনটি অনেক বেশি সরল—এতে `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, বা `content_filter_results` ফিল্ড নেই। সব স্ন্যাপশট ফাইল হালনাগাদ করুন বা নতুন করে তৈরি করুন।

> **পরামর্শ**: টেস্ট চালান `--snapshot-update` (pytest-snapshot) অথবা `--update-snapshots` (syrupy) স্থানান্তরের পর স্বয়ংক্রিয়ভাবে নতুন স্ন্যাপশট তৈরি করতে।

---

## ৩. টেস্টের অ্যাসারশন হালনাগাদ করুন

অ্যাসারশনে সাধারণত যেসব সমস্যা দেখা দেয়:

| পুরোনো অ্যাসারশন | সমস্যা | নতুন অ্যাসারশন |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` এতে নেই `_azure_ad_token_provider` অ্যাট্রিবিউট | `isinstance(client, AsyncOpenAI)` এবং `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | কোনো `api_version` এর ওপর `OpenAI`/`AsyncOpenAI` | সম্পূর্ণ সরিয়ে ফেলুন |
| `isinstance(client, AsyncAzureOpenAI)` | ক্লায়েন্টের ধরন বদলেছে | `isinstance(client, AsyncOpenAI)` |

---

## ৪. টেস্ট ফিক্সচারে পরিবেশ ভেরিয়েবল হালনাগাদ করুন

টেস্টে প্রায়ই পরিবেশ ভেরিয়েবল সেট করা হয় `monkeypatch.setenv`। এগুলো হালনাগাদ করুন:

| পুরোনো পরিবেশ ভেরিয়েবল | নতুন পরিবেশ ভেরিয়েবল | মন্তব্য |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Azure Identity SDK-এর প্রচলিত নিয়ম |
| `AZURE_OPENAI_VERSION` | সরিয়ে ফেলুন | কোনো `api_version` প্রয়োজন নেই |
| `AZURE_OPENAI_API_VERSION` | সরিয়ে ফেলুন | কোনো `api_version` প্রয়োজন নেই |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | রেখে দিন (এর জন্য এখনও প্রয়োজন `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | রেখে দিন (এর জন্য ডেপ্লয়মেন্টের নাম `model` প্যারামিটার) |

---

## ৫. যেসব টেস্ট কোড স্থানান্তর করা দরকার, সেগুলো খুঁজুন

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
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->