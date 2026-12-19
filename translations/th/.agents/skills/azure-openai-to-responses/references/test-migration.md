# การย้ายโครงสร้างพื้นฐานการทดสอบ

เมื่อนำฐานโค้ดจาก Chat Completions ไปยัง Responses API **การทดสอบจะล้มเหลวในรูปแบบที่คาดเดาได้**. เอกสารอ้างอิงนี้ครอบคลุมสิ่งที่ต้องแก้ไข

---

## การจำลอง Responses แบบสตรีม (Python pytest)

### คลาส mock หลัก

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

### กำหนดเส้นทาง mock responses ตามเนื้อหาข้อความ

แอปจริงให้คำตอบต่างกันตามพรอมต์ ให้กำหนดเส้นทางตาม `input` (ไม่ใช่ `messages`):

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

### เส้นทาง monkeypatch

| ประเภทไคลเอ็นต์ | เส้นทาง monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (แบบซิงโครนัส) | `openai.resources.responses.Responses.create` |

> **ก่อน** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **หลัง** (Responses): `openai.resources.responses.AsyncResponses.create`

### ตัวอย่าง fixture แบบเต็ม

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

## 1. อัปเดต mock fixtures

แทนที่ `ChatCompletionChunk`ที่อิงกับ ... ด้วย `MockResponseEvent` / `AsyncResponseIterator` รูปแบบด้านบน การเปลี่ยนแปลงสำคัญมีดังนี้:

| ก่อน (ม็อกของ Chat Completions) | หลัง (ม็อกของ Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` ใน chunk | `event.type == "response.completed"` |
| เฉพาะ Azure `prompt_filter_results` chunk | ลบออกทั้งหมด |
| เฉพาะ Azure `content_filter_results` ต่อ choice | ลบออกทั้งหมด |
| `kwargs.get("messages")` ในม็อก | `kwargs.get("input")` ในม็อก |

---

## 2. อัปเดต snapshot / ไฟล์ golden

หากชุดทดสอบใช้การทดสอบแบบ snapshot (เช่น `pytest-snapshot`, syrupy หรือ snapshot JSONL ที่สร้างขึ้นเอง), รูปร่างผลลัพธ์ที่คาดหวังจะเปลี่ยนไป:

**ก่อน** (JSONL แบบสตรีมของ Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**หลัง** (JSONL แบบสตรีมของ Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

รูปแบบใหม่เรียบง่ายลงอย่างมาก — ไม่มี `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, หรือ `content_filter_results` ฟิลด์ อัปเดตหรือสร้างไฟล์ snapshot ทั้งหมดใหม่

> **เคล็ดลับ**: เรียกใช้การทดสอบด้วย `--snapshot-update` (pytest-snapshot) หรือ `--update-snapshots` (syrupy) หลังย้ายข้อมูลเพื่อสร้างใหม่โดยอัตโนมัติ

---

## 3. อัปเดต assertions ของการทดสอบ

ปัญหาที่พบบ่อยกับ assertions:

| assertion แบบเก่า | ปัญหา | assertion ใหม่ |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` ไม่มี `_azure_ad_token_provider` แอตทริบิวต์ | `isinstance(client, AsyncOpenAI)` และ `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | ไม่มี `api_version` บน `OpenAI`/`AsyncOpenAI` | ลบออกทั้งหมด |
| `isinstance(client, AsyncAzureOpenAI)` | ประเภทไคลเอ็นต์เปลี่ยนไป | `isinstance(client, AsyncOpenAI)` |

---

## 4. อัปเดตตัวแปรสภาพแวดล้อมใน test fixtures

การทดสอบมักกำหนดตัวแปรสภาพแวดล้อมผ่าน `monkeypatch.setenv`. อัปเดตตัวแปรเหล่านี้:

| ตัวแปรสภาพแวดล้อมเดิม | ตัวแปรสภาพแวดล้อมใหม่ | หมายเหตุ |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | แนวทางมาตรฐานของ Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | ลบออก | ไม่มี `api_version` จำเป็น |
| `AZURE_OPENAI_API_VERSION` | ลบออก | ไม่มี `api_version` จำเป็น |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | เก็บไว้ (ยังจำเป็นสำหรับ `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | เก็บไว้ (ชื่อการปรับใช้สำหรับ `model` พารามิเตอร์) |

---

## 5. ค้นหาโค้ดทดสอบที่ต้องย้ายข้อมูล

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
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->