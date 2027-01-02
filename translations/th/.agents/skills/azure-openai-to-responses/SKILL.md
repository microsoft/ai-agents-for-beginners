---
name: azure-openai-to-responses
license: MIT
---
# ย้ายแอป Python จาก Azure OpenAI Chat Completions ไปใช้ Responses API

> **คำแนะนำที่ต้องปฏิบัติตามอย่างเคร่งครัด**
>
> ทักษะนี้ใช้ย้ายโค้ดเบส Python ที่ใช้ Azure OpenAI Chat Completions
> ไปยัง Responses API แบบรวม ให้ปฏิบัติตามคำแนะนำเหล่านี้อย่างแม่นยำ
> อย่าดัดแปลงการแมปพารามิเตอร์หรือคิดรูปแบบ API ขึ้นเอง

---

## เงื่อนไขการเรียกใช้

เปิดใช้ทักษะนี้เมื่อผู้ใช้ต้องการ:
- ย้ายแอป Python จาก Chat Completions ไปใช้ Responses API
- อัปเกรดการใช้งาน OpenAI SDK ใน Python ให้เป็นรูปแบบ API ล่าสุดสำหรับ Azure OpenAI
- เตรียมโค้ด Python สำหรับ GPT-5 หรือโมเดลใหม่กว่าที่ต้องใช้ Responses บน Azure
- เปลี่ยนจาก `AzureOpenAI`/`AsyncAzureOpenAI` ไปใช้ `OpenAI`/`AsyncOpenAI` ไคลเอ็นต์มาตรฐานที่ใช้ปลายทาง v1
- แก้คำเตือนการเลิกใช้งานที่เกี่ยวข้องกับ `AzureOpenAI` คอนสตรัคเตอร์หรือ `api_version`

---

## ⚠️ ความเข้ากันได้ของโมเดล — ตรวจสอบก่อน

> **ก่อนย้าย ให้ตรวจสอบว่า Azure OpenAI deployment ของคุณรองรับ Responses API.**

### 1. ทดสอบ deployment เบื้องต้น (เร็วที่สุด)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> **หมายเหตุ**: `max_output_tokens` มีค่าขั้นต่ำ **16** ใน Azure OpenAI ค่าที่ต่ำกว่า 16 จะส่งกลับข้อผิดพลาด 400 ใช้ 50 ขึ้นไปสำหรับการทดสอบเบื้องต้น

หากส่งกลับ 404 แสดงว่าโมเดลของ deployment ยังไม่รองรับ Responses — ตรวจสอบข้อมูลอ้างอิงด้านล่างหรือปรับใช้ใหม่ด้วยโมเดลที่รองรับ

### 2. ตรวจสอบโมเดลที่มีให้บริการในภูมิภาคของคุณ (แนะนำ)

เรียกใช้เครื่องมือตรวจสอบความเข้ากันได้ของโมเดลที่มีมาให้ เพื่อดูว่าโมเดลใดบ้างในภูมิภาคของคุณที่รองรับ Responses API:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

เครื่องมือนี้จะค้นหาข้อมูล Azure ARM แบบเรียลไทม์และแสดงเมทริกซ์ความเข้ากันได้ — ว่าโมเดลใดรองรับ Responses, structured output, tools และอื่น ๆ ใช้ `--filter gpt-5.1,gpt-5.2` เพื่อกรองผลลัพธ์ให้แคบลง หรือ `--json` สำหรับการเขียนสคริปต์

### 3. ข้อมูลอ้างอิงการรองรับโมเดลฉบับเต็ม

- **ค้นหาข้อมูลสด**: `python migrate.py models` (ดูด้านบน — เฉพาะภูมิภาคและเป็นข้อมูลล่าสุดเสมอ)
- **ดูความพร้อมให้บริการ**: [ตารางสรุปโมเดลและความพร้อมให้บริการในภูมิภาคต่าง ๆ](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **คู่มือเริ่มต้นฉบับย่อและคำแนะนำ**: **https://aka.ms/openai/start**

### ⚠️ ข้อจำกัดของโมเดลรุ่นเก่า

> **คำเตือน**: โมเดลรุ่นเก่า (ที่ออกมาก่อน `gpt-4.1`) อาจรองรับฟีเจอร์ของ Responses API ได้ไม่ครบถ้วน
>
> ข้อจำกัดที่ทราบของโมเดลรุ่นเก่า:
> - **`reasoning` พารามิเตอร์**: โมเดลจำนวนมากที่ไม่ใช่โมเดล reasoning ไม่รองรับ ให้ย้าย `reasoning` เฉพาะในกรณีที่มีพารามิเตอร์นี้อยู่ในโค้ดเดิมแล้ว
> - **`seed` พารามิเตอร์**: Responses API ไม่รองรับเลย — ให้นำออกจากคำขอทั้งหมด
> - **structured output ผ่าน `text.format`**: โมเดลรุ่นเก่าอาจบังคับใช้ `strict: true` JSON schemas ได้ไม่สม่ำเสมอ
> - **การประสานงานเครื่องมือ**: GPT-5 ขึ้นไปจะประสานการเรียกใช้เครื่องมือเป็นส่วนหนึ่งของการให้เหตุผลภายใน โมเดลรุ่นเก่าที่ใช้ Responses ยังทำงานได้ แต่ไม่มีการผสานการทำงานเชิงลึกนี้
> - **ข้อกำหนดของ Temperature**: เมื่อย้ายไปใช้ `gpt-5`ต้องละเว้น temperature หรือตั้งเป็น `1`โมเดลรุ่นเก่าไม่มีข้อจำกัดนี้

### โมเดล reasoning ซีรีส์ O (o1, o3-mini, o3, o4-mini)

โมเดลซีรีส์ O มีข้อกำหนดเฉพาะสำหรับพารามิเตอร์ เมื่อย้ายแอปที่กำหนดเป้าหมายเป็นโมเดลซีรีส์ O:

- **`temperature`**: ต้องเป็น `1` (หรือละเว้น)โมเดลซีรีส์ O ไม่รับค่าอื่น
- **`max_completion_tokens` → `max_output_tokens`**: แอปที่ใช้ `max_completion_tokens` เฉพาะของ Azure ต้องเปลี่ยนไปใช้ `max_output_tokens`กำหนดค่าให้สูง (4096+) เพราะโทเค็นสำหรับ reasoning จะนับรวมในขีดจำกัด
- **`reasoning_effort`**: หากแอปใช้ `reasoning_effort` (ต่ำ/ปานกลาง/สูง)ให้คงไว้ — Responses API รองรับพารามิเตอร์นี้สำหรับโมเดลซีรีส์ O
- **ลักษณะการทำงานของการสตรีม**: โมเดลซีรีส์ O อาจบัฟเฟอร์เอาต์พุตจนกว่าการให้เหตุผลจะเสร็จสิ้นก่อนส่งเหตุการณ์ text delta การสตรีมยังคงทำงานได้ แต่ `response.output_text.delta` รายการแรกอาจมาถึงช้ากว่าโมเดล GPT มาก
- **`top_p`**: ซีรีส์ O ไม่รองรับ — ให้นำออกหากมีอยู่
- **การใช้เครื่องมือ**: โมเดลซีรีส์ O รองรับเครื่องมือผ่าน Responses API เช่นเดียวกับโมเดล GPT แต่คุณภาพการประสานงานการเรียกใช้เครื่องมือแตกต่างกันไปตามโมเดล

**การดำเนินการ — แจ้งคำแนะนำเกี่ยวกับโมเดลเชิงรุก**: ระหว่างขั้นตอนสแกน ให้ตรวจสอบว่าแอปกำหนดเป้าหมายไปที่โมเดลใด (ชื่อ deployment, ตัวแปร env, การกำหนดค่า)หากโมเดลเก่ากว่า `gpt-4.1` (ไม่ใช่ gpt-4.1 ขึ้นไป)ให้แจ้งผู้ใช้ล่วงหน้า:
- การย้ายจะยังใช้ได้กับข้อความพื้นฐาน แชต การสตรีม และเครื่องมือบนโมเดลปัจจุบัน
- โมเดลรุ่นใหม่ (`gpt-5.1`, `gpt-5.2`) มีการประสานงานเครื่องมือที่ดีขึ้น การบังคับใช้ structured output การให้เหตุผล และความพร้อมใช้งานข้ามภูมิภาค
- ควรพิจารณาอัปเกรด deployment เมื่อพร้อม — แต่การอัปเกรดไม่ใช่เงื่อนไขจำเป็นสำหรับการย้าย

อย่าขัดขวางหรือปฏิเสธการย้ายโดยอิงจากเวอร์ชันโมเดล คำแนะนำนี้มีไว้เพื่อแจ้งข้อมูลเท่านั้น

### GitHub Models ไม่รองรับ Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) ไม่รองรับ Responses API.**

หากโค้ดเบสมีเส้นทางโค้ดสำหรับ GitHub Models (ให้ค้นหา `base_url` ที่ชี้ไปยัง `models.github.ai` หรือ `models.inference.ai.azure.com`), **ให้นำออกทั้งหมด** ระหว่างการย้าย Responses API ต้องใช้ Azure OpenAI, OpenAI หรือปลายทางภายในเครื่องที่เข้ากันได้ (เช่น Ollama ที่รองรับ Responses).

การดำเนินการระหว่างการสแกน:
- ทำเครื่องหมายเส้นทางโค้ด GitHub Models ทั้งหมดเพื่อนำออก

---

## การย้ายเฟรมเวิร์ก

หลายแอปใช้เฟรมเวิร์กระดับสูงที่ครอบ OpenAI อยู่ เมื่อต้องย้ายแอปเหล่านี้ API ของเฟรมเวิร์กเองก็เปลี่ยนด้วย ไม่ใช่แค่การเรียก OpenAI ที่อยู่เบื้องหลัง

### Microsoft Agent Framework (MAF)

**ตรวจสอบเวอร์ชัน MAF ก่อน** — การย้ายขึ้นอยู่กับว่าคุณใช้ MAF 1.0.0 ขึ้นไป หรือรุ่นเบต้าก่อน 1.0.0/rc

#### MAF 1.0.0 ขึ้นไป (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **ใช้ Responses API อยู่แล้ว** — ไม่ต้องย้าย หากโค้ดเบสใช้ `OpenAIChatCompletionClient` (รุ่นเดิม ซึ่งใช้ `chat.completions.create`)ให้แทนที่ด้วย `OpenAIChatClient`.

| ก่อน | หลัง |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

วิธีตรวจสอบเวอร์ชัน: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF ก่อน 1.0.0 (รุ่นเบต้า/รุ่น rc)

ใน MAF รุ่นก่อน 1.0.0 `OpenAIChatClient` ใช้ Chat Completions ให้อัปเกรดเป็น `agent-framework-openai>=1.0.0` ซึ่ง `OpenAIChatClient` ใช้ Responses API เป็นค่าเริ่มต้น

ไม่ต้องเปลี่ยนแปลงอย่างอื่น — API ของ `Agent` และเครื่องมือยังคงเหมือนเดิม

### LangChain (`langchain-openai`)

เพิ่ม `use_responses_api=True` ไปยัง `ChatOpenAI()`และอัปเดตการเข้าถึง response จาก `.content` เป็น `.text`.

| ก่อน | หลัง |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

สำหรับตัวอย่างโค้ดก่อน/และหลังฉบับเต็ม ดูที่ [cheat-sheet.md](./references/cheat-sheet.md).

---

## คำแนะนำการย้ายส่วน Frontend

> **Responses API เป็นเรื่องที่จัดการฝั่งเซิร์ฟเวอร์.** ย้ายแบ็กเอนด์ Python ของคุณ ส่วนสัญญา HTTP ของ frontend ควรคงเดิม เว้นแต่แบ็กเอนด์ของคุณจะเป็นเพียง pass-through บาง ๆ — ในกรณีนั้น ให้พิจารณาใช้รูปแบบคำขอของ Responses เพื่อกำจัดชั้นการแปลง หาก frontend เรียก OpenAI โดยตรงด้วยคีย์ฝั่งไคลเอ็นต์ ให้ย้ายการเรียกเหล่านั้นไปยังแบ็กเอนด์ก่อน

### `@microsoft/ai-chat-protocol` การเลิกใช้งาน

แพ็กเกจ `@microsoft/ai-chat-protocol` ของ npm ถูกเลิกใช้งานแล้ว และควรแทนที่ด้วย [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)หากพบใน frontend:

1. แทนที่แท็กสคริปต์ CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
นำ `AIChatProtocolClient` การสร้างอินสแตนซ์ (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. แทนที่ `client.getStreamedCompletion(messages)` ด้วยการเรียก `fetch()` ไปยังปลายทางสตรีมมิงของแบ็กเอนด์โดยตรง
4. แทนที่ `for await (const response of result)` ด้วย `for await (const chunk of readNDJSONStream(response.body))`.
5. อัปเดตการเข้าถึง property จาก `response.delta.content` / `response.error` เป็น `chunk.delta.content` / `chunk.error`.

---

## เป้าหมาย

- ระบุตำแหน่งการเรียกใช้ทั้งหมดใน Python ที่ใช้ Chat Completions หรือ Completions รุ่นเก่ากับ Azure OpenAI
- เสนอแผนการย้ายและลำดับการดำเนินการสำหรับโค้ดเบส Python
- แก้ไขอย่างปลอดภัยและให้น้อยที่สุดเพื่อเปลี่ยนไปใช้ Responses API
- อัปเดตผู้เรียกใช้ให้รองรับสคีมาเอาต์พุตของ Responses โดยไม่ใช้ wrapper เพื่อความเข้ากันได้ย้อนหลัง
- เรียกใช้การทดสอบ/และ lints; แก้ปัญหาเล็กน้อยที่เกิดจากการย้าย
- เตรียมชุดการเปลี่ยนแปลงขนาดเล็กที่ตรวจทานได้ และสรุปผลพร้อม diff (อย่าคอมมิต).

---

## ข้อควรปฏิบัติ

- แก้ไขเฉพาะไฟล์ภายใน git workspace ห้ามเขียนนอกพื้นที่นี้
- อย่าคง shim เพื่อความเข้ากันได้ย้อนหลังไว้ ให้ย้ายโค้ดไปใช้รูปแบบ API ใหม่
- อย่าทิ้ง/ความคิดเห็นเกี่ยวกับการเปลี่ยนผ่านหรือไฟล์สำรองไว้
- คงลักษณะการทำงานของการสตรีมไว้ หากมีการใช้อยู่ก่อนหน้า มิฉะนั้นให้ใช้แบบไม่สตรีม
- ขออนุมัติก่อนเรียกใช้คำสั่งหรือเรียกเครือข่าย หากอยู่ในโหมดอนุมัติ
- อย่าเรียกใช้ `git add`/`git commit`/`git push`; ให้แก้ไขเฉพาะ working tree

---

## ขั้นตอนที่ 0: การย้าย Azure OpenAI Client (ข้อกำหนดเบื้องต้น)

หากโค้ดเบสใช้ `AzureOpenAI` หรือ `AsyncAzureOpenAI` คอนสตรัคเตอร์ ให้ย้ายไปใช้ `OpenAI` / `AsyncOpenAI` คอนสตรัคเตอร์มาตรฐานก่อน คอนสตรัคเตอร์เฉพาะของ Azure เลิกใช้งานแล้วใน `openai>=1.108.1`.

### เหตุใดจึงใช้เส้นทาง API v1

ปลายทางใหม่ `/openai/v1` ใช้ไคลเอ็นต์มาตรฐาน `OpenAI()` แทน `AzureOpenAI()`โดยไม่ต้องใช้พารามิเตอร์ `api_version` และทำงานเหมือนกันทั้งกับ OpenAI และ Azure OpenAI โค้ดไคลเอ็นต์เดียวกันนี้รองรับอนาคต — ไม่จำเป็นต้องจัดการเวอร์ชัน

### การเปลี่ยนแปลงสำคัญ

| ก่อน | หลัง |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | นำออกทั้งหมด |

### รายการตรวจสอบการล้างข้อมูล

- นำ `api_version` อาร์กิวเมนต์ออกจากการสร้างไคลเอ็นต์
- นำ `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` ตัวแปร environment ออกจาก `.env`การตั้งค่าแอป และไฟล์ Bicep/ของโครงสร้างพื้นฐาน
- เปลี่ยนชื่อ `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` ใน `.env`การตั้งค่าแอป, Bicep/โครงสร้างพื้นฐาน และ test fixtures (ตามรูปแบบมาตรฐานของ Azure Identity SDK).
- ตรวจสอบให้แน่ใจว่า `openai>=1.108.1` ใน `requirements.txt` หรือ `pyproject.toml`.

### การย้ายตัวแปรสภาพแวดล้อม

| ตัวแปร env เดิม | การดำเนินการ | หมายเหตุ |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **นำออก** | ไม่ต้อง `api_version` เมื่อใช้ปลายทาง v1 |
| `AZURE_OPENAI_API_VERSION` | **นำออก** | เหมือนด้านบน |
| `AZURE_OPENAI_CLIENT_ID` | **เปลี่ยนชื่อ** → `AZURE_CLIENT_ID` | ตามรูปแบบมาตรฐานของ Azure Identity SDK สำหรับ `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **คงไว้** | ยังจำเป็นสำหรับการสร้าง `base_url` construction |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **คงไว้** | ใช้เป็นพารามิเตอร์ `model` ใน `responses.create` |
| `AZURE_OPENAI_API_KEY` | **คงไว้** | ใช้เป็น `api_key` สำหรับการยืนยันตัวตนด้วยคีย์ |

สำหรับตัวอย่างโค้ดการตั้งค่าไคลเอ็นต์ (แบบ sync, async, EntraID, API key และหลายผู้เช่า)ดูที่ [cheat-sheet.md](./references/cheat-sheet.md).

---

## ขั้นตอนที่ 1: ตรวจหาจุดเรียกใช้แบบเดิม

เรียกใช้สคริปต์ [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) เพื่อค้นหาจุดเรียกใช้ทั้งหมดที่ต้องย้าย:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

หรือเรียกใช้การค้นหาเหล่านี้ด้วยตนเอง — ผลลัพธ์ทุกจุดเป็นเป้าหมายในการย้าย:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### หลักเกณฑ์โดยประมาณ (ตรวจหาและเขียนใหม่)

- **ไคลเอ็นต์ Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **คอนสตรัคเตอร์ไคลเอ็นต์ Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **เครื่องมือ**: แปลงนิยามเครื่องมือ function-calling จากรูปแบบซ้อน (`{"type": "function", "function": {"name": ...}}`) เป็นรูปแบบ Responses แบบแบน (`{"type": "function", "name": ...}`)ใช้ `tool_choice`และส่งคืนผลลัพธ์ของเครื่องมือเป็น `{"type": "function_call_output", "call_id": ..., "output": ...}` รายการ (ไม่ใช่ `{"role": "tool", ...}`).
- **การโต้ตอบไป-กลับกับเครื่องมือ**: เมื่อโมเดลส่งคืนการเรียกใช้ฟังก์ชัน ให้ต่อท้าย `response.output` items ในบทสนทนา (ไม่ใช่ `{"role": "assistant", "tool_calls": [...]}` dict)จากนั้นต่อท้าย `function_call_output` items สำหรับผลลัพธ์แต่ละรายการ
- **ตัวอย่างการเรียกใช้เครื่องมือแบบ few-shot**: หากบทสนทนามีตัวอย่างการเรียกใช้เครื่องมือที่กำหนดไว้ตายตัว ให้แปลงเป็น `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` items โดย ID ต้องขึ้นต้นด้วย `fc_`.
- **`pydantic_function_tool()`**: ตัวช่วยนี้ยังคงสร้างรูปแบบซ้อนแบบเก่า และ **ไม่เข้ากัน** กับ `responses.create()`ให้แทนที่ด้วยการกำหนดเครื่องมือด้วยตนเองหรือ wrapper สำหรับแปลงเป็นรูปแบบแบน
- **หลายรอบ**: ดูแลประวัติการสนทนาในแอป และส่งรอบก่อนหน้าผ่าน `input` items
- **การจัดรูปแบบ**: แทนที่ `response_format` ด้วย `text.format` ใน Responses รูปแบบมาตรฐานคือ: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **รายการเนื้อหา**: แทนที่ Chat `content[].type: "text"` ด้วย Responses `content[].type: "input_text"` สำหรับรอบของผู้ใช้/และระบบ
- **รายการเนื้อหารูปภาพ**: แทนที่ Chat `content[].type: "image_url"` ด้วย Responses `content[].type: "input_image"`ค่า `image_url` จะเปลี่ยนจากออบเจ็กต์ที่ซ้อนกัน `{"url": "..."}` เป็นสตริงแบบแบน ดูตัวอย่างก่อน/และหลังการเปลี่ยนแปลงได้ในเอกสารสรุป
- **ระดับความพยายามในการให้เหตุผล**: **ย้ายข้อมูลเฉพาะ `reasoning` หากมีอยู่แล้วในโค้ดเดิม**.
- **การจัดการข้อผิดพลาดตัวกรองเนื้อหา**: โครงสร้างเนื้อหาข้อผิดพลาดเปลี่ยนไป โดย Chat Completions ใช้ `error.body["innererror"]["content_filter_result"]` (รูปเอกพจน์)ส่วน Responses API ใช้ `error.body["content_filters"][0]["content_filter_results"]` (รูปพหูพจน์ภายในอาร์เรย์)โค้ดที่เข้าถึง `innererror` จะทำให้เกิด `KeyError`ให้เขียนใหม่เพื่อใช้เส้นทางใหม่
- **การเรียก HTTP โดยตรง**: หากแอปเรียกใช้ Azure OpenAI REST API โดยตรง (ผ่าน `requests`, `httpx`และอื่น ๆ) โดยใช้ `/openai/deployments/{name}/chat/completions?api-version=...`ให้เขียนใหม่เป็น `/openai/v1/responses`เนื้อหาคำขอเปลี่ยนแปลงดังนี้: `messages` → `input`เพิ่ม `max_output_tokens` และ `store: false`นำออก `api-version` พารามิเตอร์ query เนื้อหาการตอบกลับเปลี่ยนแปลงดังนี้: `choices[0].message.content` → `output[0].content[0].text` (หมายเหตุ: `output_text` เป็นพร็อพเพอร์ตีอำนวยความสะดวกของ SDK ซึ่งไม่มีอยู่ใน JSON ของ REST แบบดิบ).

---

## ขั้นตอนที่ 2: ดำเนินการย้ายข้อมูล

### หมายเหตุเกี่ยวกับการย้ายข้อมูล (Chat Completions → Responses)

- **เหตุผลในการย้ายข้อมูล**: Responses คือ API แบบรวมสำหรับข้อความ เครื่องมือ และการสตรีม ส่วน Chat Completions เป็น API รุ่นเก่า สำหรับ GPT-5 จำเป็นต้องใช้ Responses เพื่อให้ได้ประสิทธิภาพสูงสุด
- **HTTP**: ปลายทาง Azure เปลี่ยนจาก `/openai/deployments/{name}/chat/completions` เป็น `/openai/v1/responses`.
- **ฟิลด์**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` ยังคงเหมือนเดิม
- **การจัดรูปแบบ**: `response_format` → `text.format` ให้เป็นออบเจ็กต์ที่ถูกต้อง
- **รายการเนื้อหา**: แทนที่ Chat `content[].type: "text"` ด้วย Responses `content[].type: "input_text"` สำหรับรอบของระบบ/และผู้ใช้
- **รายการเนื้อหารูปภาพ**: แทนที่ Chat `content[].type: "image_url"` ด้วย Responses `content[].type: "input_image"`จากนั้นแปลง `image_url` ฟิลด์จาก `{"image_url": {"url": "..."}}` เป็น `{"image_url": "..."}` (สตริงธรรมดา ไม่ว่าจะเป็น URL แบบ HTTPS หรือ `data:image/...;base64,...` data URI).

### ข้อมูลอ้างอิงการจับคู่พารามิเตอร์

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (อาร์เรย์ของรายการ) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (ออบเจ็กต์) |
| `temperature` | `temperature` (ไม่เปลี่ยนแปลง) |
| `stop` | `stop` (ไม่เปลี่ยนแปลง) |
| `frequency_penalty` | `frequency_penalty` (ไม่เปลี่ยนแปลง) |
| `presence_penalty` | `presence_penalty` (ไม่เปลี่ยนแปลง) |
| `tools` / การเรียกใช้ฟังก์ชัน | `tools` (ไม่เปลี่ยนแปลง) |
| `seed` | **นำออก** (ไม่รองรับ) |
| `store` | `store` (ตั้งค่าเป็น `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (สตริงแบบแบน) |

สำหรับตัวอย่างโค้ดก่อน/และหลังการเปลี่ยนแปลงทั้งหมด โปรดดู [cheat-sheet.md](./references/cheat-sheet.md).

สำหรับการย้ายโครงสร้างพื้นฐานการทดสอบ (ม็อก สแนปช็อต และการยืนยันผล)โปรดดู [test-migration.md](./references/test-migration.md).

สำหรับวิธีแก้ปัญหาข้อผิดพลาดและประเด็นที่ควรระวัง โปรดดู [troubleshooting.md](./references/troubleshooting.md).

---

## การเก็บรักษาข้อมูลและสถานะ

- ตั้งค่า `store: false` ในคำขอ Responses ทั้งหมด
- อย่าพึ่งพา ID ข้อความก่อนหน้าหรือบริบทที่จัดเก็บไว้บนเซิร์ฟเวอร์ ให้จัดการสถานะที่ฝั่งไคลเอ็นต์และลดข้อมูลเมตาให้น้อยที่สุด

---

## เกณฑ์การยอมรับ

### เกณฑ์ระดับโค้ด (ทั้งหมดต้องผ่าน)

- [ ] ไม่พบรายการที่ตรงกันเลยสำหรับ `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` ในไฟล์ที่ย้ายข้อมูลแล้ว
- [ ] ไม่พบรายการที่ตรงกันเลยสำหรับ `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — ตัวสร้างทั้งหมดใช้ `OpenAI`/`AsyncOpenAI` กับปลายทาง v1
- [ ] ไม่พบรายการที่ตรงกันเลยสำหรับ `rg "models\.github\.ai|models\.inference\.ai\.azure"` — นำเส้นทางโค้ด GitHub Models ออกแล้ว
- [ ] ไม่พบรายการที่ตรงกันเลยสำหรับ `rg "OpenAIChatCompletionClient"` — โค้ด MAF 1.0.0+ ใช้ `OpenAIChatClient` (ซึ่งใช้ Responses API)ในเวอร์ชันก่อน 1.0.0 ให้อัปเกรดเป็น `agent-framework-openai>=1.0.0`.
- [ ] การเรียกใช้ทั้งหมด `ChatOpenAI(...)` ต้องมี `use_responses_api=True`.
- [ ] ไม่พบรายการที่ตรงกันเลยสำหรับ `rg "choices\[0\]"` — การเข้าถึงการตอบกลับทั้งหมดใช้ `resp.output_text` หรือสคีมาผลลัพธ์ของ Responses
- [ ] ไม่มี `response_format` ที่ระดับบนสุด โดยเอาต์พุตแบบมีโครงสร้างทั้งหมดใช้ `text={"format": {...}}`.
- [ ] `openai>=1.108.1` และ `azure-identity` ใน `requirements.txt` หรือ `pyproject.toml`; ติดตั้ง dependency ใหม่แล้ว
- [ ] `store=False` ตั้งค่าในการเรียกใช้ทุกครั้ง `responses.create` ครั้ง
- [ ] ไม่มี `api_version` ในการสร้างไคลเอ็นต์ `AZURE_OPENAI_API_VERSION` นำออกจากไฟล์ env และโครงสร้างพื้นฐานแล้ว

### เกณฑ์โครงสร้างพื้นฐานการทดสอบ (ทั้งหมดต้องผ่าน)

- [ ] ไม่พบรายการที่ตรงกันเลยสำหรับ `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] ไม่พบรายการที่ตรงกันเลยสำหรับ `rg "_azure_ad_token_provider" tests/` — อัปเดตการยืนยันผลให้ตรวจสอบ `isinstance(client, AsyncOpenAI)` หรือ `base_url`.
- [ ] ไม่พบรายการที่ตรงกันเลยสำหรับ `rg "prompt_filter_results|content_filter_results" tests/` — นำม็อกตัวกรองเฉพาะ Azure ออกแล้ว
- [ ] ฟิกซ์เจอร์ม็อกใช้ `kwargs.get("input")` ไม่ใช่ `kwargs.get("messages")`.
- [ ] ไฟล์สแนปช็อต / อัปเดตไฟล์ golden ให้เป็นรูปแบบการสตรีมของ Responses (ไม่มี `choices[0]`, `function_call`, `logprobs`และอื่น ๆ).
- [ ] `pytest` ทำงานผ่านโดยไม่มีข้อผิดพลาดหลังอัปเดตการทดสอบทั้งหมด

### เกณฑ์ด้านพฤติกรรม (ตรวจสอบด้วยตนเองหรือผ่านชุดทดสอบ)

- [ ] **การทำงานพื้นฐาน**: แบบไม่สตรีม `responses.create` ส่งคืนผลลัพธ์ที่ไม่ว่างเปล่า `output_text`.
- [ ] **ความเท่าเทียมของการสตรีม**: หากโค้ดเดิมใช้การสตรีม โค้ดที่ย้ายแล้วจะสตรีมและส่ง `response.output_text.delta` อีเวนต์ที่มีเดลตาไม่ว่างเปล่า
- [ ] **เอาต์พุตแบบมีโครงสร้าง**: หากใช้ `text.format` ร่วมกับ `json_schema`, `json.loads(resp.output_text)` จะทำงานสำเร็จและตรงตามสคีมา
- [ ] **ลูปการเรียกใช้เครื่องมือ**: หากใช้เครื่องมือ โมเดลจะเรียกใช้เครื่องมือ แอปจะดำเนินการตามนั้น และคำขอติดตามผลจะส่งคืนการตอบกลับสุดท้าย `output_text` (ไม่มีลูปไม่รู้จบ).
- [ ] **ความเท่าเทียมของการทำงานแบบอะซิงโครนัส**: หากใช้ `AsyncAzureOpenAI` การทำงานแบบเดียวกันจะ `AsyncOpenAI` ทำงานเทียบเท่ากับ `await`.
- [ ] **อัตราข้อผิดพลาด**: ไม่มีข้อผิดพลาด 400 ใหม่/401/หรือ 404 เมื่อเทียบกับค่าพื้นฐานก่อนการย้ายข้อมูล

### สิ่งที่ต้องส่งมอบ

- สรุปไฟล์ที่แก้ไข จำนวนจุดเรียกใช้แบบเก่าก่อน/และหลังการเปลี่ยนแปลง รวมถึงขั้นตอนถัดไป
- การเปลี่ยนแปลงเป็นเพียงการแก้ไขใน working tree (ไม่มีการ commit).

---

## ข้อกำหนดเวอร์ชัน SDK

| แพ็กเกจ | เวอร์ชันขั้นต่ำ |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | ล่าสุด (สำหรับการยืนยันตัวตน EntraID) |

---

## เอกสารอ้างอิง

- [เอกสารสรุป — โค้ดตัวอย่างทั้งหมด](./references/cheat-sheet.md)
- [การย้ายการทดสอบ — ม็อก สแนปช็อต และการยืนยันผล](./references/test-migration.md)
- [การแก้ไขปัญหา — ข้อผิดพลาด ตารางความเสี่ยง และประเด็นที่ควรระวัง](./references/troubleshooting.md)
- [detect_legacy.py — เครื่องมือสแกนอัตโนมัติ](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [ชุดเริ่มต้นใช้งาน Azure OpenAI](https://aka.ms/openai/start)
- [เอกสาร Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [วงจรการใช้งานเวอร์ชัน API ของ Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [ข้อมูลอ้างอิง OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->