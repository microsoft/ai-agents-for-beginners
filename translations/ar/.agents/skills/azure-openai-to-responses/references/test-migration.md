# ترحيل البنية التحتية للاختبارات

عند ترحيل قاعدة برمجية من Chat Completions إلى Responses API، **تتعطل الاختبارات بطرق متوقعة**. يوضح هذا المرجع ما ينبغي إصلاحه.

---

## محاكاة استجابات البث (Python pytest)

### فئات المحاكاة الأساسية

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

### توجيه استجابات المحاكاة حسب محتوى الرسالة

تقدّم التطبيقات الحقيقية إجابات مختلفة حسب المطالبة. وجّه الاستجابة حسب `input` (وليس `messages`):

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

### مسارات monkeypatch

| نوع العميل | مسار monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (المتزامن) | `openai.resources.responses.Responses.create` |

> **قبل** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **بعد** (Responses): `openai.resources.responses.AsyncResponses.create`

### مثال كامل على تجهيزات الاختبار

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

## 1. تحديث تجهيزات المحاكاة

استبدل المحاكاة القائمة على `ChatCompletionChunk`بنمط `MockResponseEvent` / `AsyncResponseIterator` المذكور أعلاه. التغييرات الأساسية:

| قبل (محاكاة Chat Completions) | بعد (محاكاة Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` في كل مقطع | `event.type == "response.completed"` |
| خاص بـ Azure `prompt_filter_results` مقطع | أزل بالكامل |
| خاص بـ Azure `content_filter_results` لكل خيار | أزل بالكامل |
| `kwargs.get("messages")` في المحاكاة | `kwargs.get("input")` في المحاكاة |

---

## 2. تحديث ملفات / اللقطات المرجعية

إذا كانت مجموعة الاختبارات تستخدم اختبار اللقطات (مثلًا، `pytest-snapshot`أو syrupy أو لقطات JSONL مُعدّة يدويًا)، فسيتغير شكل المخرجات المتوقعة:

**قبل** (JSONL لبث Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**بعد** (JSONL لبث Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

البنية الجديدة أبسط بكثير — لا توجد `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`، أو `content_filter_results` حقول. حدّث جميع ملفات اللقطات أو أعد إنشاءها.

> **نصيحة**: شغّل الاختبارات باستخدام `--snapshot-update` (pytest-snapshot) أو `--update-snapshots` (syrupy) بعد الترحيل لإعادة إنشائها تلقائيًا.

---

## 3. تحديث تأكيدات الاختبارات

حالات إخفاق التأكيدات الشائعة:

| التأكيد القديم | المشكلة | التأكيد الجديد |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` لا يحتوي على `_azure_ad_token_provider` السمة | `isinstance(client, AsyncOpenAI)` و `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | لا `api_version` على `OpenAI`/`AsyncOpenAI` | أزل بالكامل |
| `isinstance(client, AsyncAzureOpenAI)` | تغيّر نوع العميل | `isinstance(client, AsyncOpenAI)` |

---

## 4. تحديث متغيرات البيئة في تجهيزات الاختبار

غالبًا ما تعيّن الاختبارات متغيرات البيئة عبر `monkeypatch.setenv`. حدّث ما يلي:

| متغير البيئة القديم | متغير البيئة الجديد | ملاحظات |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | اصطلاح قياسي في Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | أزل | لا `api_version` يلزم |
| `AZURE_OPENAI_API_VERSION` | أزل | لا `api_version` يلزم |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | أبقِ (ما يزال مطلوبًا لـ `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | أبقِ (اسم النشر لـ `model` المعامل) |

---

## 5. ابحث عن شيفرة الاختبارات التي تحتاج إلى ترحيل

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
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->