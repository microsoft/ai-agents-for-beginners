# העברת תשתית הבדיקות

בעת העברת בסיס קוד מ-Chat Completions ל-Responses API, **הבדיקות נכשלות בדרכים צפויות**. במדריך הזה מוסבר מה צריך לתקן.

---

## דימוי תגובות בזרימה (pytest של Python)

### מחלקות mock מרכזיות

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

### ניתוב תגובות mock לפי תוכן ההודעה

אפליקציות אמיתיות מחזירות תשובות שונות בהתאם להנחיה. נתקו לפי `input` (ולא `messages`):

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

### נתיבי monkeypatch

| סוג לקוח | נתיב monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (סינכרוני) | `openai.resources.responses.Responses.create` |

> **לפני** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **אחרי** (Responses): `openai.resources.responses.AsyncResponses.create`

### דוגמה מלאה ל-fixture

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

## 1. עדכון fixtures של mock

החליפו את `ChatCompletionChunk`מבוססי `MockResponseEvent` / `AsyncResponseIterator` בתבנית שלמעלה. השינויים העיקריים:

| לפני (mock של Chat Completions) | אחרי (mock של Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` במקטע | `event.type == "response.completed"` |
| ספציפי ל-Azure `prompt_filter_results` מקטע | להסיר לחלוטין |
| ספציפי ל-Azure `content_filter_results` לכל אפשרות | להסיר לחלוטין |
| `kwargs.get("messages")` ב-mock | `kwargs.get("input")` ב-mock |

---

## 2. עדכון קובצי / golden

אם חבילת הבדיקות משתמשת בבדיקות snapshot (למשל, `pytest-snapshot`, ב-syrupy או בקובצי snapshot JSONL שנוצרו ידנית), מבנה הפלט הצפוי משתנה:

**לפני** (JSONL של הזרמת Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**אחרי** (JSONL של הזרמת Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

המבנה החדש פשוט בהרבה — אין `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, או `content_filter_results` שדות. עדכנו או צרו מחדש את כל קובצי ה-snapshot.

> **טיפ**: הריצו בדיקות עם `--snapshot-update` (pytest-snapshot) או `--update-snapshots` (syrupy) לאחר ההעברה כדי ליצור אותם מחדש באופן אוטומטי.

---

## 3. עדכון assertions בבדיקות

כשלים נפוצים ב-assertions:

| ה-assertion הישן | הבעיה | ה-assertion החדש |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` אין לו `_azure_ad_token_provider` מאפיין | `isinstance(client, AsyncOpenAI)` וגם `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | אין `api_version` ב- `OpenAI`/`AsyncOpenAI` | להסיר לחלוטין |
| `isinstance(client, AsyncAzureOpenAI)` | סוג הלקוח השתנה | `isinstance(client, AsyncOpenAI)` |

---

## 4. עדכון משתני סביבה ב-fixtures של הבדיקות

בדיקות נוהגות להגדיר משתני סביבה באמצעות `monkeypatch.setenv`. עדכנו את אלה:

| משתנה סביבה ישן | משתנה סביבה חדש | הערות |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | מוסכמה סטנדרטית של Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | להסיר | אין `api_version` צורך |
| `AZURE_OPENAI_API_VERSION` | להסיר | אין `api_version` צורך |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | להשאיר (עדיין נדרש עבור `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | להשאיר (שם הפריסה עבור `model` פרמטר) |

---

## 5. חיפוש בקוד הבדיקות אחר קוד שדורש העברה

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
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->