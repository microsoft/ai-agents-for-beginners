# ٹیسٹ انفراسٹرکچر کی منتقلی

جب کسی کوڈ بیس کو Chat Completions سے Responses API پر منتقل کیا جاتا ہے، **تو ٹیسٹ متوقع طریقوں سے ناکام ہوتے ہیں**. اس حوالہ جاتی دستاویز میں بتایا گیا ہے کہ کیا درست کرنا ہے۔

---

## اسٹریمنگ Responses کی موکنگ (Python pytest)

### بنیادی موک کلاسز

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

### پیغام کے مواد کے مطابق موک جوابات کی روٹنگ

حقیقی ایپس پرامپٹ کی بنیاد پر مختلف جوابات دیتی ہیں۔ روٹ کریں `input` (نہ کہ `messages`):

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

### Monkeypatch کے راستے

| کلائنٹ کی قسم | Monkeypatch کا راستہ |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (ہم وقت) | `openai.resources.responses.Responses.create` |

> **پہلے** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **بعد میں** (Responses): `openai.resources.responses.AsyncResponses.create`

### مکمل fixture کی مثال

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

## 1۔ موک fixtures اپ ڈیٹ کریں

کی جگہ استعمال کریں `ChatCompletionChunk`- پر مبنی موکس کو اوپر دیے گئے `MockResponseEvent` / `AsyncResponseIterator` پیٹرن سے۔ اہم تبدیلیاں:

| پہلے (Chat Completions موک) | بعد میں (Responses موک) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` چنک میں | `event.type == "response.completed"` |
| Azure سے متعلق `prompt_filter_results` چنک | مکمل طور پر ہٹا دیں |
| Azure سے متعلق `content_filter_results` ہر انتخاب کے لیے | مکمل طور پر ہٹا دیں |
| `kwargs.get("messages")` موک میں | `kwargs.get("input")` موک میں |

---

## 2۔ اسنیپ شاٹ / گولڈن فائلیں اپ ڈیٹ کریں

اگر ٹیسٹ سوئٹ اسنیپ شاٹ ٹیسٹنگ استعمال کرتا ہے (مثلاً، `pytest-snapshot`، syrupy، یا ہاتھ سے تیار کردہ JSONL اسنیپ شاٹس)، تو متوقع آؤٹ پٹ کی ساخت بدل جاتی ہے:

**پہلے** (Chat Completions کی اسٹریمنگ JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**بعد میں** (Responses API کی اسٹریمنگ JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

نئی ساخت بہت زیادہ سادہ ہے—اس میں نہ `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`، نہ ہی `content_filter_results` فیلڈز شامل ہیں۔ تمام اسنیپ شاٹ فائلوں کو اپ ڈیٹ یا دوبارہ تیار کریں۔

> **مشورہ**: ٹیسٹ چلائیں `--snapshot-update` (pytest-snapshot) یا `--update-snapshots` (syrupy) منتقلی کے بعد خودکار طور پر دوبارہ تیار کرنے کے لیے۔

---

## 3۔ ٹیسٹ assertions اپ ڈیٹ کریں

assertions میں عام خرابیاں:

| پرانا assertion | مسئلہ | نیا assertion |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` میں نہیں ہے `_azure_ad_token_provider` ایٹریبیوٹ | `isinstance(client, AsyncOpenAI)` اور `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | نہیں `api_version` پر `OpenAI`/`AsyncOpenAI` | مکمل طور پر ہٹا دیں |
| `isinstance(client, AsyncAzureOpenAI)` | کلائنٹ کی قسم بدل گئی | `isinstance(client, AsyncOpenAI)` |

---

## 4۔ ٹیسٹ fixtures میں ماحول کے متغیرات اپ ڈیٹ کریں

ٹیسٹ اکثر ماحول کے متغیرات اس طرح متعین کرتے ہیں `monkeypatch.setenv`۔ انہیں اپ ڈیٹ کریں:

| پرانا ماحول کا متغیر | نیا ماحول کا متغیر | نوٹس |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Azure Identity SDK کا معیاری طریقۂ کار |
| `AZURE_OPENAI_VERSION` | ہٹا دیں | نہیں `api_version` درکار |
| `AZURE_OPENAI_API_VERSION` | ہٹا دیں | نہیں `api_version` درکار |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | برقرار رکھیں (اب بھی درکار ہے `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | برقرار رکھیں (کے لیے deployment کا نام `model` پیرامیٹر) |

---

## 5۔ ایسے ٹیسٹ کوڈ کو تلاش کریں جسے منتقلی کی ضرورت ہے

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
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->