# مهاجرت زیرساخت آزمون

هنگام مهاجرت یک پایگاه کد از Chat Completions به Responses API، **آزمون‌ها به شکل‌های قابل‌پیش‌بینی‌ای خراب می‌شوند**. این مرجع مواردی را که باید اصلاح کنید پوشش می‌دهد.

---

## شبیه‌سازی پاسخ‌های جریانی (pytest در Python)

### کلاس‌های اصلی شبیه‌سازی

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

### مسیریابی پاسخ‌های شبیه‌سازی بر اساس محتوای پیام

برنامه‌های واقعی بر اساس متن درخواست، پاسخ‌های متفاوتی ارائه می‌دهند. مسیریابی را بر اساس `input` (نه `messages`):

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

### مسیرهای monkeypatch

| نوع کلاینت | مسیر monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (همگام) | `openai.resources.responses.Responses.create` |

> **قبل** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **بعد** (Responses): `openai.resources.responses.AsyncResponses.create`

### نمونهٔ کامل fixture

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

## ۱. به‌روزرسانی fixtureهای شبیه‌سازی

جایگزین کنید `ChatCompletionChunk`شبیه‌سازی‌های مبتنی بر را با الگوی `MockResponseEvent` / `AsyncResponseIterator` بالا جایگزین کنید. تغییرات اصلی:

| قبل (شبیه‌سازی Chat Completions) | بعد (شبیه‌سازی Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` در قطعه | `event.type == "response.completed"` |
| ویژهٔ Azure `prompt_filter_results` قطعه | کاملاً حذف شود |
| ویژهٔ Azure `content_filter_results` به‌ازای هر انتخاب | کاملاً حذف شود |
| `kwargs.get("messages")` در شبیه‌سازی | `kwargs.get("input")` در شبیه‌سازی |

---

## ۲. به‌روزرسانی snapshot / فایل‌های مرجع

اگر مجموعه‌آزمون از آزمون‌گیری مبتنی بر snapshot استفاده می‌کند (برای مثال، `pytest-snapshot`، syrupy یا snapshotهای JSONL دست‌ساز)، شکل خروجی مورد انتظار تغییر می‌کند:

**قبل** (JSONL جریانی Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**بعد** (JSONL جریانی Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

ساختار جدید بسیار ساده‌تر است — بدون `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`، یا `content_filter_results` فیلد. همهٔ فایل‌های snapshot را به‌روزرسانی یا دوباره تولید کنید.

> **نکته**: آزمون‌ها را با `--snapshot-update` (pytest-snapshot) یا `--update-snapshots` (syrupy) پس از مهاجرت اجرا کنید تا فایل‌ها به‌طور خودکار دوباره تولید شوند.

---

## ۳. به‌روزرسانی assertionهای آزمون

خرابی‌های رایج assertionها:

| assertion قدیمی | مشکل | assertion جدید |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` فاقد `_azure_ad_token_provider` ویژگی است | `isinstance(client, AsyncOpenAI)` و `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | هیچ `api_version` روی `OpenAI`/`AsyncOpenAI` | کاملاً حذف شود |
| `isinstance(client, AsyncAzureOpenAI)` | نوع کلاینت تغییر کرده است | `isinstance(client, AsyncOpenAI)` |

---

## ۴. به‌روزرسانی متغیرهای محیطی در fixtureهای آزمون

آزمون‌ها اغلب متغیرهای محیطی را با استفاده از `monkeypatch.setenv`تنظیم می‌کنند. این موارد را به‌روزرسانی کنید:

| متغیر محیطی قدیمی | متغیر محیطی جدید | توضیحات |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | رویهٔ استاندارد SDK مربوط به Azure Identity |
| `AZURE_OPENAI_VERSION` | حذف شود | نیازی `api_version` نیست |
| `AZURE_OPENAI_API_VERSION` | حذف شود | نیازی `api_version` نیست |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | نگه‌داری شود (هنوز برای مورد زیر لازم است `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | نگه‌داری شود (نام استقرار برای `model` پارامتر) |

---

## ۵. جست‌وجو برای یافتن کد آزمونی که نیاز به مهاجرت دارد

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
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->