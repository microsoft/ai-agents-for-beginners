# การแก้ไขปัญหา ตารางความเสี่ยง และข้อควรระวัง

## การแก้ไขข้อผิดพลาด 400

| ข้อผิดพลาด | วิธีแก้ไข |
|-------|-----|
| `missing_required_parameter: tools[0].name` | นิยามเครื่องมือใช้รูปแบบซ้อนแบบเก่าของ Chat Completions | ปรับให้อยู่ระดับบนสุดจาก `{"type": "function", "function": {"name": ...}}` เป็น `{"type": "function", "name": ..., "parameters": ...}` — name, description และ parameters ต้องอยู่ที่ระดับบนสุด |
| `unknown_parameter: input[N].tool_calls` | ผลลัพธ์เครื่องมือหลายรอบใช้รูปแบบเก่าของ Chat Completions | แทนที่ `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` ด้วย `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` ไม่มี tool `required` อาร์เรย์ | เมื่อ `strict: true`ต้องระบุพร็อพเพอร์ตีทั้งหมดใน `required` และ `additionalProperties: false` ต้องตั้งค่าเป็น |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` ไม่มี tool `additionalProperties: false` | เพิ่ม `"additionalProperties": false` ลงในออบเจ็กต์ parameters |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | ตัวอย่างแบบ few-shot function_call ID มี prefix ไม่ถูกต้อง | ID การเรียกใช้ฟังก์ชันต้องขึ้นต้นด้วย `fc_` (เช่น `fc_example1`)ไม่ใช่ `call_` |
| `missing_required_parameter: text.format.name` | เพิ่ม `"name"` คีย์ลงใน dict ของรูปแบบ (เช่น `"name": "Output"`) |
| `invalid_type: text.format` | ตรวจสอบให้แน่ใจว่า `text.format` เป็น dict ที่มี `type`, `name`, `strict`, `schema` คีย์ ไม่ใช่สตริง |
| `invalid input content type` | ใช้ `input_text`/`output_text` ประเภทเนื้อหาแทน Chat `text` |
| `invalid input content type` (รูปภาพ) | เนื้อหารูปภาพยังคงใช้ `"type": "image_url"` | เปลี่ยนเป็น `"type": "input_image"` |
| `Expected object, got string` บน `image_url` | `image_url` ยังคงเป็นออบเจ็กต์ซ้อน `{"url": "..."}` | ปรับเป็นสตริงธรรมดา: `"image_url": "https://..."` หรือ `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` สำหรับ `max_output_tokens` | ค่าต่ำสุดคือ **16** บน Azure OpenAI ใช้ 50+ สำหรับการทดสอบ และ 1000+ สำหรับใช้งานจริง |
| `429 Too Many Requests` ระหว่างการสตรีม | ถูกจำกัดอัตรา เรียกใช้การสตรีมภายใน `try/except`, ส่ง JSON ข้อผิดพลาดไปยังส่วนหน้า และใช้การหน่วงเวลาแบบ backoff/ลองใหม่ |
| `KeyError: 'innererror'` เมื่อเกิดข้อผิดพลาดตัวกรองเนื้อหา | โครงสร้างเนื้อหาข้อผิดพลาดของตัวกรองเนื้อหาเปลี่ยนไปใน Responses API | Chat Completions ใช้ `error.body["innererror"]["content_filter_result"]`ส่วน Responses API ใช้ `error.body["content_filters"][0]["content_filter_results"]` (รูปพหูพจน์ ซึ่งอยู่ภายในอาร์เรย์)เขียนการเข้าถึงทั้งหมดใหม่ `innererror` การเข้าถึง |

---

## ตารางความเสี่ยงในการย้ายระบบ

| อาการ | สาเหตุที่เป็นไปได้ | วิธีแก้ไข |
|---------|---------------|-----|
| ว่างเปล่า `output_text` / การตอบกลับถูกตัดทอน | `max_output_tokens` ต่ำเกินไปสำหรับโมเดลที่ใช้การให้เหตุผล | ตั้งค่า `max_output_tokens=1000` หรือสูงกว่า — โทเค็นสำหรับการให้เหตุผลจะถูกนับรวมในขีดจำกัด |
| `400 invalid_type: text.format` | ส่ง `response_format` สตริงแทน `text.format` dict | ใช้ `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` บน `/openai/v1/responses` | ไม่ถูกต้อง `base_url` — ไม่มีส่วนต่อท้าย `/openai/v1/` ต่อท้าย | ตรวจสอบให้แน่ใจว่า `base_url=f"{endpoint}/openai/v1/"` (ลงท้ายด้วยเครื่องหมายทับ) |
| `401 Unauthorized` หลังเปลี่ยนไปใช้ `OpenAI()` | `api_key` ไม่ได้ตั้งค่า หรือส่ง token provider ไม่ถูกต้อง | สำหรับ EntraID: `api_key=token_provider` (ตัวที่เรียกใช้งานได้). สำหรับ API key: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| โมเดลส่งกลับ `deployment not found` | `model` พารามิเตอร์ไม่ตรงกับชื่อการปรับใช้ Azure ของคุณ | ใช้ `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — นี่คือชื่อการปรับใช้ ไม่ใช่ชื่อโมเดล |
| `json.loads(resp.output_text)` เกิดข้อผิดพลาด `JSONDecodeError` | ไม่มีการบังคับใช้ schema หรือโมเดลไม่รองรับ JSON แบบ strict | ตรวจสอบให้แน่ใจว่า `"strict": True` อยู่ใน schema และตรวจสอบว่าโมเดลรองรับ structured output |
| การสตรีมไม่มี `delta` เหตุการณ์ | ตรวจสอบประเภทเหตุการณ์ผิด | กรองตาม `event.type == "response.output_text.delta"`ไม่ใช่ `chat.completion.chunk` |
| `400` เกิดข้อผิดพลาดเมื่อป้อนภาพหลังการย้ายระบบ | ไม่ได้อัปเดตประเภทเนื้อหาภาพ | เปลี่ยน `"type": "image_url"` → `"type": "input_image"` และปรับให้อยู่ระดับบนสุดเป็น `"image_url": {"url": "..."}` → `"image_url": "..."` (สตริงธรรมดา) |
| การเรียกใช้เครื่องมือวนซ้ำไม่รู้จบ | ไม่มีผลลัพธ์เครื่องมือในคำขอติดตามผล `input` | หลังเรียกใช้เครื่องมือแล้ว ให้เพิ่มรายการ `{"type": "function_call_output", "call_id": ..., "output": ...}` ลงใน `input` ในคำขอถัดไป |
| `temperature` เกิดข้อผิดพลาดกับ GPT-5 หรือซีรีส์ o | ค่า `temperature` ที่ไม่ใช่ 1 อย่างชัดเจน | ลบ `temperature` หรือตั้งค่าเป็น `1` สำหรับโมเดล GPT-5 และซีรีส์ o (o1, o3-mini, o3, o4-mini) |
| `top_p` เกิดข้อผิดพลาดกับซีรีส์ o | `top_p` ไม่รองรับ | ลบ `top_p` เมื่อใช้โมเดลซีรีส์ o |
| `max_completion_tokens` ไม่รู้จัก | ใช้พารามิเตอร์เฉพาะของ Azure | แทนที่ `max_completion_tokens` ด้วย `max_output_tokens`. ตั้งค่าเป็น 4096+ สำหรับซีรีส์ o (โทเค็นสำหรับการให้เหตุผลจะถูกนับรวมในขีดจำกัด). |
| ว่างเปล่า/เอาต์พุตจากซีรีส์ o ถูกตัดทอน | `max_output_tokens` ต่ำเกินไป | ซีรีส์ o ใช้โทเค็นสำหรับการให้เหตุผลภายใน ตั้งค่า `max_output_tokens=4096` หรือสูงกว่า ไม่ใช่ 500–1000 |
| `400 integer_below_min_value` สำหรับ `max_output_tokens` | ค่าต่ำกว่า 16 | Azure OpenAI กำหนดให้ใช้ค่า `max_output_tokens >= 16`. ใช้ 50+ สำหรับการทดสอบเบื้องต้น และ 1000+ สำหรับใช้งานจริง |
| `429 Too Many Requests` ระหว่างสตรีม | ถูก Azure OpenAI จำกัดอัตรา | สตรีมจะหยุดโดยไม่มีการแจ้งข้อผิดพลาด หากไม่มีการจัดการข้อผิดพลาด ให้ครอบ `async for event in await coroutine:` ไว้ใน `try/except` และส่ง `{"error": str(e)}` ไปยังส่วนหน้า |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | ผู้เช่าผิดรายหรือยังไม่ได้เข้าสู่ระบบ | ส่ง `tenant_id=os.getenv("AZURE_TENANT_ID")` อย่างชัดเจน เรียกใช้ `azd auth login --tenant <tenant-id>` ในเครื่อง |
| `404 Not Found` เมื่อใช้ GitHub Models (`models.github.ai`) | GitHub Models ไม่รองรับ Responses API | นำเส้นทางโค้ด GitHub Models ออกทั้งหมด ใช้ Azure OpenAI, OpenAI หรือปลายทางภายในเครื่องที่เข้ากันได้ (เช่น Ollama ที่รองรับ Responses). |
| MAF `OpenAIChatCompletionClient` ยังคงใช้ Chat Completions | ใช้ไคลเอ็นต์ MAF รุ่นเก่าในเวอร์ชัน 1.0.0 ขึ้นไป | ใน MAF 1.0.0 ขึ้นไป `OpenAIChatClient` ใช้ Responses API เป็นค่าเริ่มต้น แทนที่ `OpenAIChatCompletionClient` ด้วย `OpenAIChatClient`. หากใช้เวอร์ชันก่อน 1.0.0 ให้อัปเกรดเป็น `agent-framework-openai>=1.0.0`. |
| เอเจนต์ LangChain ส่งกลับค่าว่างหรือทำงานล้มเหลวเมื่อเรียกใช้เครื่องมือ | `ChatOpenAI` ไม่ได้ใช้ Responses API | เพิ่ม `use_responses_api=True` ลงใน `ChatOpenAI(...)`. เปลี่ยน `.content` → `.text` ในข้อความ response ด้วย |
| `KeyError: 'innererror'` ในตัวจัดการข้อผิดพลาดตัวกรองเนื้อหา | โครงสร้างเนื้อหาข้อผิดพลาดเปลี่ยนไปใน Responses API | เขียน `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`ใหม่ ตัว `innererror` wrapper ถูกนำออกแล้ว รายละเอียดตัวกรองเนื้อหาอยู่ในอาร์เรย์ระดับบนสุด `content_filters` อาร์เรย์ที่มี `content_filter_results` (รูปพหูพจน์) อยู่ในแต่ละรายการ |
| การเรียก HTTP โดยตรงไปยัง `/openai/deployments/.../chat/completions` ส่งกลับ 404 | ปลายทาง REST เก่าของ Chat Completions | เขียน URL ใหม่เป็น `/openai/v1/responses`. เปลี่ยนเนื้อหาคำขอ: `messages` → `input`, เพิ่ม `max_output_tokens` + `store: false`, ลบ `api-version` พารามิเตอร์ query เปลี่ยนการแยกวิเคราะห์ response: `choices[0].message.content` → `output[0].content[0].text` (หมายเหตุ: `output_text` เป็นพร็อพเพอร์ตีอำนวยความสะดวกของ SDK ไม่ได้อยู่ใน JSON ของ REST โดยตรง). |

---

## ข้อควรระวัง

1. หากก่อนหน้านี้คุณใช้ Chat Completions เพื่อจัดการสถานะการสนทนา ให้จัดการสถานะด้วยตนเองอย่างชัดเจนโดยใช้ Responses
2. ควรใช้ `max_output_tokens` แทนของเดิม `max_tokens`.
3. เมื่อย้ายไปใช้ `gpt-5`ตรวจสอบให้แน่ใจว่า `temperature` ไม่ได้ระบุ หรือกำหนดเป็น `1`.
4. แทนที่ Chat `content[].type: "text"` ด้วย Responses `content[].type: "input_text"` สำหรับอินพุตของผู้ใช้/และระบบ
5. สำหรับ `text.format`ให้ระบุ dict ที่ถูกต้อง (เช่น `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`)ไม่ใช่สตริงธรรมดา
6. พารามิเตอร์ `seed` ไม่รองรับใน Responses ให้ลบออกจากคำขอ
7. **การให้เหตุผล**: ใส่เฉพาะ `reasoning` หากโค้ดเดิมใช้สิ่งนี้อยู่แล้ว อย่าเพิ่ม `reasoning` ลงในการเรียก API ที่เดิมไม่มีพารามิเตอร์นี้ — โมเดลจำนวนมากที่ไม่ได้ใช้การให้เหตุผลไม่รองรับพารามิเตอร์นี้
8. **`max_output_tokens` การกำหนดขนาด**: สำหรับโมเดลที่ใช้การให้เหตุผล (GPT-5-mini, GPT-5, ซีรีส์ o)ให้ใช้ `max_output_tokens=4096` หรือสูงกว่า ไม่ใช่ 50–1000 โมเดลจะใช้โทเค็นสำหรับการให้เหตุผลภายในก่อนสร้างเอาต์พุตที่มองเห็นได้ ขีดจำกัดที่ต่ำเกินไปทำให้การตอบกลับถูกตัดทอนหรือว่างเปล่า
9. **ซีรีส์ o `max_completion_tokens`**: หากโค้ดเดิมใช้ `max_completion_tokens` (ค่าที่กำหนดเฉพาะของ Azure สำหรับซีรีส์ o)ให้แทนที่ด้วย `max_output_tokens`. Responses API ไม่รับ `max_completion_tokens`.
10. **ซีรีส์ o `reasoning_effort`**: หากโค้ดเดิมใช้ `reasoning_effort` (ต่ำ/ปานกลาง/สูง)ให้ย้ายไปใช้ `reasoning={"effort": "<value>"}` ในการเรียก Responses API
11. **ความล่าช้าในการสตรีมของซีรีส์ o**: โมเดลซีรีส์ o ให้เหตุผลภายในก่อนสร้างเอาต์พุต ขณะสตรีม คาดว่าจะเกิดความล่าช้านานขึ้นก่อนเหตุการณ์ `response.output_text.delta` ครั้งแรก ซึ่งเป็นเรื่องปกติ — โมเดลกำลังให้เหตุผล ไม่ได้ค้าง
9. **`_azure_ad_token_provider` ถูกนำออกแล้ว**: `AsyncOpenAI` / `OpenAI` ไม่มีแอตทริบิวต์ `_azure_ad_token_provider` การทดสอบหรือโค้ดที่เข้าถึงแอตทริบิวต์นี้จะล้มเหลวโดยมีข้อผิดพลาด `AttributeError`. token provider จะถูกส่งเป็น `api_key` และไม่สามารถตรวจสอบได้จากออบเจ็กต์ client
10. **สแนปช็อต / ไฟล์ golden**: หากชุดทดสอบใช้การทดสอบแบบ snapshot **ไฟล์ snapshot ทั้งหมด** ที่มีรูปแบบการสตรีมของ Chat Completions (`choices[0]`, `content_filter_results`, `function_call`และอื่น ๆ) ต้องอัปเดตให้เป็นรูปแบบ Responses ใหม่ จุดนี้มองข้ามได้ง่ายและทำให้การตรวจสอบ snapshot ล้มเหลว
11. **เส้นทาง monkeypatch ของ mock**: เป้าหมายของ monkeypatch เปลี่ยนจาก `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (หรือ `Responses.create` สำหรับแบบ synchronous). การใช้เส้นทางเก่าจะไม่มีผลโดยไม่แจ้งเตือน — mock จะไม่ดักคำขอ และการทดสอบจะเรียก API จริงหรือทำงานล้มเหลว
12. **`input` ไม่ใช่ `messages`**: ฟังก์ชัน mock ต้องอ่าน `kwargs.get("input")` ไม่ใช่ `kwargs.get("messages")`. Responses API ใช้ `input` สำหรับประวัติการสนทนา
13. **การตั้งชื่อตัวแปรสภาพแวดล้อม**: Azure Identity SDK ใช้ `AZURE_CLIENT_ID` (ไม่ใช่ `AZURE_OPENAI_CLIENT_ID`) สำหรับ `ManagedIdentityCredential(client_id=...)`. เปลี่ยนชื่อในการทดสอบ `.env` ไฟล์ การตั้งค่าแอป และ Bicep/โครงสร้างพื้นฐาน
14. **`max_output_tokens` ค่าต่ำสุดคือ 16**: Azure OpenAI ปฏิเสธค่าที่ต่ำกว่า 16 โดยมีข้อผิดพลาด `400 integer_below_min_value`. ใช้ `50` สำหรับการทดสอบเบื้องต้น `1000`+ สำหรับใช้งานจริง ค่าเก่า `max_tokens` ไม่มีค่าต่ำสุดดังกล่าว
15. **`tenant_id` สำหรับ `AzureDeveloperCliCredential`**: เมื่อทรัพยากร Azure OpenAI อยู่ในผู้เช่ารายอื่น คุณ **ต้อง** ส่ง `tenant_id` อย่างชัดเจน — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. หากไม่ทำเช่นนั้น ข้อมูลรับรองจะใช้ผู้เช่าผิดรายโดยไม่มีการแจ้งเตือนและส่งกลับ `401`.
16. **ข้อจำกัดอัตราจะแสดงแตกต่างกันระหว่างการสตรีม**: ใน Chat Completions โดยทั่วไปข้อผิดพลาด 429 จะป้องกันไม่ให้เริ่มสตรีม แต่ในการสตรีมของ Responses API ข้อผิดพลาด 429 อาจเกิดขึ้น **ระหว่างสตรีม** — async iterator จะส่งข้อยกเว้น ครอบลูปการสตรีมไว้ใน `try/except` และส่งบรรทัด JSON ข้อผิดพลาด เพื่อให้ส่วนหน้าจัดการได้อย่างเหมาะสม
17. **การจัดการข้อผิดพลาดจากการสตรีมเป็นสิ่งจำเป็นสำหรับเว็บแอป**: รูปแบบ `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` มีความสำคัญอย่างยิ่ง หากไม่มีรูปแบบนี้ สตรีม SSE/JSONL จะหยุดทำงานอย่างเงียบ ๆ เมื่อเกิดข้อผิดพลาดฝั่งเซิร์ฟเวอร์ และส่วนหน้าจะค้าง
18. **นิยามเครื่องมือต้องใช้รูปแบบแบน**: Responses API ต้องการรูปแบบ `{"type": "function", "name": ..., "parameters": ...}` ไม่ใช่รูปแบบซ้อนของ Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. นี่เป็นข้อผิดพลาดในการย้ายระบบที่พบบ่อยที่สุดสำหรับโค้ดเรียกใช้ฟังก์ชัน
19. **`pydantic_function_tool()` ใช้ร่วมกันไม่ได้**: ตัวช่วย `openai.pydantic_function_tool()` ยังคงสร้างรูปแบบซ้อนแบบเก่า อย่าใช้ร่วมกับ `responses.create()`. กำหนด schema ของเครื่องมือด้วยตนเอง หรือปรับเอาต์พุตให้อยู่ในรูปแบบแบน
20. **ผลลัพธ์จากเครื่องมือใช้ `function_call_output`ไม่ใช่ `role: tool`**: หลังจากเรียกใช้เครื่องมือแล้ว ให้ต่อท้ายด้วย `{"type": "function_call_output", "call_id": ..., "output": ...}` — ไม่ใช่ `{"role": "tool", "tool_call_id": ..., "content": ...}`สำหรับคำขอใช้เครื่องมือของ assistant ให้ใช้ `messages.extend(response.output)` — ไม่ใช่ `{"role": "assistant", "tool_calls": [...]}` dict
21. **`strict: true` ต้องใช้ `required` + `additionalProperties: false`**: เมื่อใช้ `strict: true` กับเครื่องมือ ต้องระบุพร็อพเพอร์ตีทุกตัวไว้ใน `required` อาร์เรย์ และ `additionalProperties` ต้องเป็น `false`ขาดอย่างใดอย่างหนึ่งจะทำให้เกิดข้อผิดพลาด 400
22. **ID ของการเรียกใช้ฟังก์ชันมี prefix เฉพาะ**: เมื่อระบุรายการ `function_call` ตัวอย่าง few-shot ใน `input`ฟิลด์ `id` ต้องขึ้นต้นด้วย `fc_` และฟิลด์ `call_id` ต้องขึ้นต้นด้วย `call_` (เช่น `"id": "fc_example1", "call_id": "call_example1"`)การใช้ prefix ของ Chat Completions แบบเก่าสำหรับ `call_` จะถูกปฏิเสธ `id` GitHub Models ไม่รองรับ Responses API
23. **หากแอปมีเส้นทางโค้ดของ GitHub Models**: ที่ชี้ไปยัง (`base_url` หรือ `models.github.ai` ให้ลบออกทั้งหมด ไม่มีเส้นทางสำหรับการย้ายระบบ — ให้เปลี่ยนไปใช้ Azure OpenAI, OpenAI หรือ endpoint ในเครื่องที่เข้ากันได้ `models.inference.ai.azure.com`)โครงสร้างเนื้อหาของข้อผิดพลาดตัวกรองเนื้อหาเปลี่ยนไป
24. **ข้อผิดพลาดของ Chat Completions ใช้**: รูปเอกพจน์ `error.body["innererror"]["content_filter_result"]` (ข้อผิดพลาดของ Responses API ใช้)รูปพหูพจน์ภายในอาร์เรย์ `error.body["content_filters"][0]["content_filter_results"]` (คีย์)ไม่มีอยู่อีกต่อไป โค้ดที่เข้าถึง `innererror` โดยตรงจะทำให้เกิด `innererror` ขณะรันไทม์ — เรื่องนี้พลาดได้ง่ายระหว่างการย้ายระบบ เพราะจะแสดงขึ้นเมื่อมีการเรียกใช้ตัวกรองเนื้อหาเท่านั้น ค้นหา `KeyError` ด้วย grep เสมอระหว่างการย้ายระบบ `innererror` การเรียก HTTP ดิบต้องเขียน URL และเนื้อหาคำขอใหม่
25. **แอปที่เรียก REST ของ Azure OpenAI โดยตรง**: ผ่าน (โดยใช้ `requests`, `httpx`, `aiohttp`) ต้องเปลี่ยนไปใช้ `/openai/deployments/{name}/chat/completions?api-version=...` เนื้อหาคำขอใช้ `/openai/v1/responses`แทน `input` ต้องระบุ `messages`และ `max_output_tokens` และพารามิเตอร์ `store`ของ query จะถูกตัดออก ข้อความในเนื้อหาการตอบกลับอยู่ที่ `api-version` ไม่ใช่ `output[0].content[0].text` — **ซึ่งเป็นพร็อพเพอร์ตีอำนวยความสะดวกของ SDK ที่ไม่มีอยู่ใน JSON ของ REST ดิบ** `output_text`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->