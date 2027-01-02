# เอกสารสรุป Responses API (Python + Azure OpenAI)

> ข้อมูลโค้ดทั้งหมดด้านล่างสมมติว่า `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` และ `client` เริ่มต้นใช้งานแล้ว (ดูการตั้งค่าไคลเอ็นต์).

## คำขอพื้นฐาน
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## การตั้งค่าไคลเอ็นต์ — EntraID (แนะนำ)
```python
import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default"
)

client = OpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## การตั้งค่าไคลเอ็นต์ — คีย์ API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## การตั้งค่าไคลเอ็นต์แบบ async — EntraID
```python
import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import AsyncOpenAI

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default"
)

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## การตั้งค่าไคลเอ็นต์แบบ async — EntraID พร้อม tenant ที่ระบุชัดเจน (หลาย tenant)

ทรัพยากร Azure OpenAI อยู่ใน **tenant อื่น** จากค่าเริ่มต้น ให้ส่ง `tenant_id` อย่างชัดเจนไปยังข้อมูลประจำตัว ซึ่งพบได้บ่อยในสถานการณ์พัฒนาและ/ทดสอบที่ tenant หลักของนักพัฒนาแตกต่างจาก tenant ของทรัพยากร

```python
import os
from azure.identity.aio import (
    AzureDeveloperCliCredential,
    ChainedTokenCredential,
    ManagedIdentityCredential,
    get_bearer_token_provider,
)
from openai import AsyncOpenAI

# ManagedIdentityCredential for production (Azure Container Apps, App Service, etc.)
managed_identity_cred = ManagedIdentityCredential(
    client_id=os.getenv("AZURE_CLIENT_ID")  # user-assigned managed identity
)
# AzureDeveloperCliCredential for local dev — explicit tenant_id is critical
azd_cred = AzureDeveloperCliCredential(
    tenant_id=os.getenv("AZURE_TENANT_ID"),
    process_timeout=60,
)
# Chain: try managed identity first, fall back to azd CLI
azure_credential = ChainedTokenCredential(managed_identity_cred, azd_cred)

token_provider = get_bearer_token_provider(
    azure_credential, "https://cognitiveservices.azure.com/.default"
)

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## การย้ายไคลเอ็นต์ async — ก่อน/หลัง

ก่อน (เลิกใช้แล้ว):
```python
from openai import AsyncAzureOpenAI

client = AsyncAzureOpenAI(
    api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    azure_ad_token_provider=token_provider,
)

resp = await client.chat.completions.create(
    model="gpt-4.1",
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

หลัง:
```python
from openai import AsyncOpenAI

deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)

resp = await client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## การย้ายแบบซิงค์ทั้งหมด — ก่อน/หลัง

ก่อน (แบบเดิม — Azure OpenAI Chat Completions):
```python
from openai import AzureOpenAI
import os

client = AzureOpenAI(
    api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
)

resp = client.chat.completions.create(
    model="gpt-4.1",
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

หลัง (Responses API — จุดเชื่อมต่อ Azure OpenAI v1):
```python
from openai import OpenAI
import os

deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## การสตรีม (แบบซิงค์)
```python
stream = client.responses.create(
    model=deployment,
    input="Explain streaming in simple terms",
    max_output_tokens=1000,
    stream=True,
)
for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()  # newline at end
```

## การสตรีม (แบบ async)
```python
stream = await client.responses.create(
    model=deployment,
    input="Explain streaming in simple terms",
    max_output_tokens=1000,
    stream=True,
)
async for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()
```

## การสตรีมในเว็บแอป — รูปแบบจากแบ็กเอนด์ไปยังฟรอนต์เอนด์

เมื่อย้ายเว็บแอปที่สตรีม SSE/JSONL ไปยังฟรอนต์เอนด์ **รูปแบบการแปลงเป็นอนุกรมของแบ็กเอนด์** จะเปลี่ยนไป ออกแบบเอาต์พุตแบ็กเอนด์แบบใหม่ให้คงรูปแบบการเข้าถึงเดิมของฟรอนต์เอนด์ เพื่อให้ฟรอนต์เอนด์ไม่ต้องแก้ไข

**ก่อน** — โดยทั่วไปแบ็กเอนด์ Chat Completions จะแปลง `choices[0]` ของแต่ละส่วนย่อยเป็นอนุกรม:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
ฟรอนต์เอนด์อ่าน: `response.delta.content` (เส้นทางซ้อนลึกไปยังออบเจ็กต์ choice).

**หลัง** — แบ็กเอนด์ Responses API ส่งออกรูปแบบขั้นต่ำที่ยังคงเส้นทางการเข้าถึงเดิมของฟรอนต์เอนด์:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
ฟรอนต์เอนด์ยังคงอ่าน `response.delta.content` — **ไม่ต้องแก้ไขฟรอนต์เอนด์**.

> **ข้อสังเกตสำคัญ**: รูปแบบการสตรีมของ Responses API (`event.type` + `event.delta`) แตกต่างจาก Chat Completions อย่างสิ้นเชิง (`chunk.choices[0].delta.content`)แต่คุณเป็นผู้กำหนดสัญญาระหว่างแบ็กเอนด์กับฟรอนต์เอนด์ได้เอง จัดรูปแบบเอาต์พุตแบ็กเอนด์ให้ตรงกับสิ่งที่ฟรอนต์เอนด์คาดหวังอยู่แล้ว

## ลำดับเหตุการณ์การสตรีม

เมื่อใช้ `stream: true`API จะส่งเหตุการณ์ตามลำดับนี้:
1. `response.created` – เริ่มต้นออบเจ็กต์ response
2. `response.in_progress` – เริ่มการสร้าง
3. `response.output_item.added` – สร้างรายการเอาต์พุต
4. `response.content_part.added` – เริ่มส่วนเนื้อหา
5. `response.output_text.delta` – ส่วนข้อความ (มีหลายส่วน แต่ละส่วนมี `delta: string`)
6. `response.output_text.done` – สร้างข้อความเสร็จสิ้น
7. `response.content_part.done` – ส่วนเนื้อหาเสร็จสิ้น
8. `response.output_item.done` – รายการเอาต์พุตเสร็จสิ้น
9. `response.completed` – response ทั้งหมดเสร็จสมบูรณ์

สำหรับการสตรีมข้อความพื้นฐาน ให้จัดการเฉพาะ `response.output_text.delta` (สำหรับส่วนข้อความ) และ `response.completed` (สำหรับการสิ้นสุด).

## การจัดการข้อผิดพลาดจากการสตรีมในเว็บแอป

เมื่อสตรีมในเว็บแอป ให้ครอบการวนซ้ำแบบ async ด้วย `try/except` และส่งข้อผิดพลาดออกมาในรูปแบบ JSON เพื่อให้ฟรอนต์เอนด์แสดงข้อผิดพลาดได้อย่างเหมาะสม (เช่น การจำกัดอัตราคำขอ หรือความล้มเหลวชั่วคราว):

```python
@stream_with_context
async def response_stream():
    chat_coroutine = client.responses.create(
        model=deployment,
        input=all_messages,
        max_output_tokens=1000,
        stream=True,
        store=False,
    )
    try:
        async for event in await chat_coroutine:
            if event.type == "response.output_text.delta":
                yield json.dumps({"delta": {"content": event.delta}}) + "\n"
            elif event.type == "response.completed":
                yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
    except Exception as e:
        current_app.logger.error(e)
        yield json.dumps({"error": str(e)}) + "\n"
```

> **เหตุผลที่สำคัญ**: Azure OpenAI ส่งกลับ `429 Too Many Requests` เมื่อมีการจำกัดอัตราคำขอ หากไม่มี `try/except`response จากการสตรีมจะหยุดลงโดยไม่มีสัญญาณแจ้ง แต่หากมี ฟรอนต์เอนด์จะได้รับ `{"error": "Too Many Requests"}` และแสดงข้อความแจ้งให้ลองอีกครั้งได้

## ประเภทเหตุการณ์การสตรีม (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## รูปแบบการสนทนา
```python
# The Responses API supports conversation format via input array
response = client.responses.create(
    model=deployment,
    input=[
        {"role": "system", "content": "You are an Azure cloud architect."},
        {"role": "user", "content": "Design a scalable web application architecture."},
    ],
    max_output_tokens=1000,
)
print(response.output_text)
```

## การจัดการข้อผิดพลาดตัวกรองเนื้อหา

โครงสร้างเนื้อหาข้อผิดพลาดเปลี่ยนจาก Chat Completions เป็น Responses API

ก่อน (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

หลัง (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

ความแตกต่างที่สำคัญ:
- `innererror` ตัวครอบ **หายไป** — ตอนนี้รายละเอียดตัวกรองเนื้อหาอยู่ที่ระดับบนสุดของ `error.body`.
- `content_filter_result` (แบบเอกพจน์) → `content_filters` (อาร์เรย์แบบพหูพจน์) ซึ่งประกอบด้วย `content_filter_results` (รูปพหูพจน์) ภายในแต่ละรายการ
- แต่ละรายการใน `content_filters` ประกอบด้วย `blocked`, `source_type`และ `content_filter_results` พร้อมรายละเอียดแยกตามหมวดหมู่ (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

โครงสร้างเนื้อหาข้อผิดพลาดตัวกรองเนื้อหา Responses API ฉบับเต็ม:
```json
{
  "message": "The response was filtered...",
  "type": "invalid_request_error",
  "param": "prompt",
  "code": "content_filter",
  "content_filters": [
    {
      "blocked": true,
      "source_type": "prompt",
      "content_filter_results": {
        "jailbreak": { "detected": true, "filtered": true },
        "hate": { "filtered": false, "severity": "safe" },
        "sexual": { "filtered": false, "severity": "safe" },
        "violence": { "filtered": false, "severity": "safe" },
        "self_harm": { "filtered": false, "severity": "safe" }
      }
    }
  ]
}
```

## การย้าย HTTP ดิบ (requests/httpx)

หากแอปเรียกใช้ REST ของ Azure OpenAI โดยตรง แทนการใช้ SDK:

ก่อน (Chat Completions):
```python
endpoint = f"{azure_endpoint}/openai/deployments/{deployment}/chat/completions?api-version=2024-03-01-preview"
data = {
    "messages": [{"role": "user", "content": query}],
    "model": model_name,
    "temperature": 0,
}
response = requests.post(endpoint, headers=headers, json=data)
message = response.json()["choices"][0]["message"]["content"]
```

หลัง (Responses API):
```python
endpoint = f"{azure_endpoint}/openai/v1/responses"
data = {
    "model": deployment,
    "input": [{"role": "user", "content": query}],
    "temperature": 0,
    "max_output_tokens": 1000,
    "store": False,
}
response = requests.post(endpoint, headers=headers, json=data)
output_text = response.json()["output"][0]["content"][0]["text"]
```

> **หมายเหตุ**: `output_text` เป็นพร็อพเพอร์ตีอำนวยความสะดวกในออบเจ็กต์ `Response` ของ Python SDK ส่วน response JSON จาก REST ดิบไม่มีฟิลด์ระดับบนสุด `output_text` — ข้อความอยู่ที่ `output[0].content[0].text`.

## การสนทนาหลายรอบ
```python
# Build a conversation with Responses API
messages = [
    {"role": "system", "content": "You are a helpful coding assistant."},
    {"role": "user", "content": "Write a Python function to calculate factorial"},
]

response = client.responses.create(
    model=deployment,
    input=messages,
    max_output_tokens=400,
)

# Add assistant's response to conversation
messages.append({"role": "assistant", "content": response.output_text})

# Continue the conversation
messages.append({"role": "user", "content": "Now optimize it with memoization"})

response2 = client.responses.create(
    model=deployment,
    input=messages,
    max_output_tokens=400,
)
print(response2.output_text)
```

การสนทนาหลายรอบแบบระบุชนิดเนื้อหา (อย่างชัดเจน `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### การสนทนาหลายรอบผ่าน `previous_response_id` (ทางเลือก)

แทนที่จะจัดการอาร์เรย์บทสนทนาด้วยตนเอง คุณสามารถเชื่อมโยง response
ฝั่งเซิร์ฟเวอร์โดยใช้ `previous_response_id`ได้ API จะจัดเก็บแต่ละ response และ
เพิ่มรอบก่อนหน้าไว้ด้านหน้าโดยอัตโนมัติ

```python
# First turn
response = client.responses.create(
    model=deployment,
    input=[{"role": "user", "content": "Write a Python function to calculate factorial"}],
)
print(response.output_text)

# Subsequent turns — just pass the new user message + previous response ID
response2 = client.responses.create(
    model=deployment,
    input=[{"role": "user", "content": "Now optimize it with memoization"}],
    previous_response_id=response.id,
)
print(response2.output_text)
```

**ควรใช้แบบใด:**

| แนวทาง | ข้อดี | ข้อเสีย |
|---|---|---|
| `input` อาร์เรย์ (ด้วยตนเอง) | ควบคุมประวัติได้เต็มที่; ตัดทอนหรือ/สรุปได้; ไม่จำเป็นต้องจัดเก็บฝั่งเซิร์ฟเวอร์ (`store=False`) | ต้องเขียนโค้ดเพิ่ม; คุณต้องจัดการอาร์เรย์เอง |
| `previous_response_id` | โค้ดเรียบง่ายกว่า; เชื่อมโยงอัตโนมัติ | ต้องใช้ `store=True` (ค่าเริ่มต้น); จัดเก็บบทสนทนาฝั่งเซิร์ฟเวอร์; แก้ไขประวัติระหว่างรอบไม่ได้ |

> **หมายเหตุการย้าย:** แอป Chat Completions ส่วนใหญ่จัดการอาร์เรย์ข้อความของตนเองอยู่แล้ว ดังนั้นการแปลงเป็น `input` อาร์เรย์จึงเป็นการย้ายแบบหนึ่งต่อหนึ่งที่ตรงไปตรงมากว่า ใช้ `previous_response_id` สำหรับโค้ดใหม่ หรือเมื่อไม่จำเป็นต้องปรับเปลี่ยนประวัติบทสนทนา

## โมเดลการให้เหตุผลซีรีส์ O (o1, o3-mini, o3, o4-mini)

โมเดลซีรีส์ O มีข้อจำกัดเฉพาะด้านพารามิเตอร์เมื่อย้ายไปใช้ Responses API

### การจับคู่พารามิเตอร์สำหรับซีรีส์ O

| Chat Completions (ซีรีส์ O) | Responses API | หมายเหตุ |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | ตั้งค่าเป็นสูง (4096+) — โทเค็นการให้เหตุผลจะนับรวมในขีดจำกัด |
| `reasoning_effort` | `reasoning.effort` | คงค่าเดิมไว้หากมีการตั้งค่า (ต่ำ/ปานกลาง/สูง) |
| `temperature` | นำออกหรือตั้งค่าเป็น `1` | ซีรีส์ O รองรับเฉพาะ `1` |
| `top_p` | นำออก | ซีรีส์ O ไม่รองรับ |
| `seed` | นำออก | Responses API ไม่รองรับ |

### ซีรีส์ O ก่อน/หลัง

ก่อน (Chat Completions ที่ใช้ซีรีส์ O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

หลัง (Responses API):
```python
resp = client.responses.create(
    model=deployment,
    input="Solve this step by step: 2x + 5 = 13",
    max_output_tokens=4096,
    reasoning={"effort": "medium"},
    store=False,
)
print(resp.output_text)
```

> **หมายเหตุ**: โมเดลซีรีส์ O อาจบัฟเฟอร์เอาต์พุตระหว่างการให้เหตุผลก่อนส่งส่วนข้อความ การสตรีมยังทำงานได้ แต่เหตุการณ์แรก `response.output_text.delta` อาจมาถึงช้ากว่าเมื่อใช้โมเดล GPT

## การเข้าถึงโทเค็นการให้เหตุผล
```python
# Reasoning models use internal reasoning — you can see how many reasoning tokens were used
response = client.responses.create(
    model=deployment,
    input="Explain quantum computing in simple terms",
    max_output_tokens=1000,
)
print(response.output_text)
print(f"Status: {response.status}")
print(f"Reasoning tokens: {response.usage.output_tokens_details.reasoning_tokens}")
print(f"Output tokens: {response.usage.output_tokens}")
```

> **สำคัญ**: ใช้ `max_output_tokens=1000` (ไม่ใช่ 50–200) เพื่อรองรับกระบวนการให้เหตุผลภายในของโมเดลการให้เหตุผล โมเดลจะใช้โทเค็นการให้เหตุผลภายในก่อนสร้างเอาต์พุตสุดท้าย

## เอาต์พุตแบบมีโครงสร้าง — JSON Schema
```python
resp = client.responses.create(
    model=deployment,
    input="What is the capital of France?",
    max_output_tokens=500,
    text={
        "format": {
            "type": "json_schema",
            "name": "Output",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {"answer": {"type": "string"}},
                "required": ["answer"],
                "additionalProperties": False,
            },
        }
    },
    store=False,
)
import json
data = json.loads(resp.output_text)
print(data["answer"])
```

## การใช้เครื่องมือ

- กำหนดฟังก์ชันใน `tools` โดยใช้รูปแบบ **แบบแบนของ Responses API** — `name`, `description`และ `parameters` ที่ระดับบนสุด (ไม่ซ้อนอยู่ภายใต้ `function`).
- เมื่อโมเดลขอเรียกใช้เครื่องมือ ให้ดำเนินการในแอปของคุณ แล้วใส่ผลลัพธ์จากเครื่องมือในคำขอถัดไปเป็นรายการ `function_call_output` ภายใน `input`.
- กำหนด schema ให้เรียบง่าย; ตรวจสอบอินพุตก่อนดำเนินการ
- เมื่อใช้ `strict: true`คุณต้องระบุพร็อพเพอร์ตีทั้งหมดใน `required` และ `additionalProperties: false` เป็นสิ่งจำเป็น

> **⚠️ `pydantic_function_tool()` ใช้ร่วมกันไม่ได้**: ตัวช่วย `openai.pydantic_function_tool()` ยังคงสร้างรูปแบบซ้อนแบบเก่าของ Chat Completions (`{"type": "function", "function": {"name": ...}}`)อย่าใช้ร่วมกับ `responses.create()`ให้กำหนด schema ของเครื่องมือด้วยตนเอง หรือเขียนตัวครอบเพื่อปรับผลลัพธ์ให้เป็นรูปแบบแบน

### รูปแบบการกำหนดเครื่องมือ

Responses API ใช้รูปแบบเครื่องมือแบบ **แบน** — รูปแบบเครื่องมือ `name`, `description`, `parameters` เป็นคีย์ระดับบนสุด (ไม่ซ้อนอยู่ภายใต้ `function`).

**ก่อน (Chat Completions — แบบซ้อน):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**หลัง (Responses API — แบบแบน):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

ตัวอย่างฉบับเต็ม:
```python
tools = [
    {
        "type": "function",
        "name": "lookup_weather",
        "description": "Lookup the weather for a given city name.",
        "parameters": {
            "type": "object",
            "properties": {
                "city_name": {"type": "string", "description": "The city name"},
            },
            "required": ["city_name"],
            "additionalProperties": False,
        },
    }
]

response = client.responses.create(
    model=deployment,
    input=[
        {"role": "system", "content": "You are a weather chatbot."},
        {"role": "user", "content": "What's the weather in Berkeley?"},
    ],
    tools=tools,
    tool_choice="auto",
    store=False,
)
```

เมื่อใช้ `strict: true` (การบังคับใช้ schema):
```python
tools = [
    {
        "type": "function",
        "name": "lookup_weather",
        "description": "Lookup the weather for a given city name.",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "city_name": {"type": "string", "description": "The city name"},
            },
            "required": ["city_name"],       # All properties MUST be listed
            "additionalProperties": False,   # Required for strict mode
        },
    }
]
```

### การเรียกใช้เครื่องมือไปกลับ (ดำเนินการและส่งผลลัพธ์กลับ)

เมื่อโมเดลร้องขอให้เรียกใช้เครื่องมือ ให้ใช้ `response.output` รายการ + `function_call_output` — **ไม่ใช่** รูปแบบของ Chat Completions `role: assistant` + `role: tool` รูปแบบ

```python
import json

messages = [
    {"role": "system", "content": "You are a weather chatbot."},
    {"role": "user", "content": "Is it sunny in Berkeley?"},
]

response = client.responses.create(
    model=deployment, input=messages, tools=tools, store=False,
)

tool_calls = [item for item in response.output if item.type == "function_call"]
if tool_calls:
    # Add the model's function_call items to conversation
    messages.extend(response.output)

    # Execute each tool and add results
    for tc in tool_calls:
        result = execute_tool(tc.name, json.loads(tc.arguments))
        messages.append({
            "type": "function_call_output",
            "call_id": tc.call_id,
            "output": json.dumps(result),
        })

    # Get final response with tool results
    response = client.responses.create(
        model=deployment, input=messages, tools=tools, store=False,
    )
    print(response.output_text)
```

### ตัวอย่างการเรียกใช้เครื่องมือแบบ few-shot

เมื่อให้ตัวอย่างการเรียกใช้เครื่องมือแบบ few-shot ใน `input`ให้ใช้ `function_call` และ `function_call_output` รายการ โดย ID ต้องเริ่มต้นด้วย `fc_`.

```python
messages = [
    {"role": "system", "content": "You are a product search assistant."},
    {"role": "user", "content": "Find climbing gear for outdoors"},
    {
        "type": "function_call",
        "id": "fc_example1",
        "call_id": "call_example1",
        "name": "search_database",
        "arguments": '{"search_query": "climbing gear outdoor"}',
    },
    {
        "type": "function_call_output",
        "call_id": "call_example1",
        "output": "Results: ...",
    },
    {"role": "user", "content": "Now find shoes under $50"},
]
```

```python
# Built-in web search example
resp = client.responses.create(
    model=deployment,
    tools=[{"type": "web_search_preview"}],
    input="What was a positive news story from today?",
    store=False,
)
print(resp.output_text)
```

## อินพุตรูปภาพ

ชนิดของรายการเนื้อหารูปภาพเปลี่ยนจาก `image_url` เป็น `input_image`และ URL เปลี่ยนจากออบเจ็กต์ซ้อนเป็นสตริงแบบแบน

### อินพุตรูปภาพ — ก่อน (Chat Completions)
```python
resp = client.chat.completions.create(
    model=deployment,
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {"url": "https://example.com/image.jpg"},
                },
            ],
        }
    ],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

### อินพุตรูปภาพ — หลัง (Responses API, URL)
```python
resp = client.responses.create(
    model=deployment,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What's in this image?"},
                {
                    "type": "input_image",
                    "image_url": "https://example.com/image.jpg",
                },
            ],
        }
    ],
    max_output_tokens=500,
    store=False,
)
print(resp.output_text)
```

### อินพุตรูปภาพ — หลัง (Responses API, base64)
```python
import base64

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

base64_image = encode_image("path_to_your_image.jpg")

resp = client.responses.create(
    model=deployment,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What's in this image?"},
                {
                    "type": "input_image",
                    "image_url": f"data:image/jpeg;base64,{base64_image}",
                },
            ],
        }
    ],
    max_output_tokens=500,
    store=False,
)
print(resp.output_text)
```

> **การเปลี่ยนแปลงสำคัญ**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (ออบเจ็กต์ซ้อน) → `"image_url": "..."` (สตริงแบบแบน — จะเป็น URL HTTPS หรือ `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) การย้าย

**ตรวจสอบเวอร์ชัน MAF ก่อน** — ขั้นตอนการย้ายขึ้นอยู่กับว่าคุณใช้ MAF 1.0.0+ หรือรุ่นเบต้าก่อน 1.0.0/รุ่น rc

วิธีตรวจสอบ: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

ใน MAF 1.0.0+ `OpenAIChatClient` **ใช้ Responses API อยู่แล้ว** — ไม่จำเป็นต้องย้าย

หากฐานโค้ดใช้ `OpenAIChatCompletionClient` (แบบเดิม ซึ่งใช้ `chat.completions.create`)ให้แทนที่ด้วย `OpenAIChatClient`:

ก่อน:
```python
from agent_framework.openai import OpenAIChatCompletionClient
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider

async_credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(async_credential, "https://cognitiveservices.azure.com/.default")

client = OpenAIChatCompletionClient(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT']}/openai/v1/",
    api_key=token_provider,
    model=os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
)
```

หลัง:
```python
from agent_framework.openai import OpenAIChatClient
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider

async_credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(async_credential, "https://cognitiveservices.azure.com/.default")

client = OpenAIChatClient(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT']}/openai/v1/",
    api_key=token_provider,
    model=os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
)
```

### MAF ก่อน 1.0.0 (รุ่นเบต้า/รุ่น rc)

ใน MAF รุ่นก่อน 1.0.0 `OpenAIChatClient` ใช้ Chat Completions ให้อัปเกรดเป็น `agent-framework-openai>=1.0.0` ซึ่ง `OpenAIChatClient` ใช้ Responses API เป็นค่าเริ่มต้น

> **หมายเหตุ**: ส่วน `Agent`, `MCPStreamableHTTPTool`และ API อื่น ๆ ของ MAF ยังคงเหมือนเดิม — เปลี่ยนเฉพาะการนำเข้าคลาสไคลเอ็นต์และการสร้างอินสแตนซ์

## LangChain (`langchain-openai`) การย้าย

เพิ่ม `use_responses_api=True` ไปยัง `ChatOpenAI()`นอกจากนี้ ให้อัปเดตการเข้าถึงเนื้อหาข้อความจาก `.content` เป็น `.text`.

ก่อน:
```python
import azure.identity
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

token_provider = azure.identity.get_bearer_token_provider(
    azure.identity.DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default",
)
model = ChatOpenAI(
    model=os.environ.get("AZURE_OPENAI_CHAT_DEPLOYMENT"),
    base_url=os.environ["AZURE_OPENAI_ENDPOINT"] + "/openai/v1/",
    api_key=token_provider,
)

# ... agent invocation ...
result = await agent.ainvoke({"messages": [HumanMessage(content=query)]})
print(result['messages'][-1].content)
```

หลัง:
```python
import azure.identity
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

token_provider = azure.identity.get_bearer_token_provider(
    azure.identity.DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default",
)
model = ChatOpenAI(
    model=os.environ.get("AZURE_OPENAI_CHAT_DEPLOYMENT"),
    base_url=os.environ["AZURE_OPENAI_ENDPOINT"] + "/openai/v1/",
    api_key=token_provider,
    use_responses_api=True,
)

# ... agent invocation ...
result = await agent.ainvoke({"messages": [HumanMessage(content=query)]})
print(result['messages'][-1].text)
```

> **การเปลี่ยนแปลงสำคัญ**: (1) `use_responses_api=True` ในตัวสร้าง (2) `.content` → `.text` บนข้อความ response

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->