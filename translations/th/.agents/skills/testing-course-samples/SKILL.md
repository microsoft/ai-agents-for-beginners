---
name: testing-course-samples
---
# การทดสอบตัวอย่างหลักสูตร

ตรวจสอบว่าโน้ตบุ๊กบทเรียนและตัวอย่างโค้ดทำงานร่วมกับ
Microsoft Foundry / การตั้งค่า Azure OpenAI ที่ใช้งานจริง ที่เก็บนี้มีตัวรันอยู่ที่
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) ซึ่ง
เรียกใช้โน้ตบุ๊ก Python ทุกชุดโดยไม่แสดงหน้าจอ และพิมพ์ตาราง/ผ่าน/ไม่ผ่าน

## ควรใช้เมื่อใด
- “ตรวจสอบโน้ตบุ๊กและตัวอย่างทั้งหมด / เทียบกับการสมัครใช้งาน Azure ของฉัน”
- “ทดสอบหลักสูตรอย่างรวดเร็วหลังอัปเกรดแพ็กเกจหรือเปลี่ยนโมเดล”
- “บทเรียนใดบ้างที่ยังผ่าน / หรือไม่ผ่านเมื่อใช้งานจริง”

อย่า **ใช้** สิ่งนี้กับ GitHub Action สำหรับ AI Smoke Test (ซึ่งตรวจสอบ *เอเจนต์ที่*
ติดตั้งใช้งานและโฮสต์ไว้ — ดู [`tests/README.md`](../../../tests/README.md))ทักษะนี้
จะเรียกใช้โน้ตบุ๊กในเครื่อง

## ข้อกำหนดเบื้องต้น (ตรวจสอบก่อน)
ก่อนเริ่มใช้งาน Python หรือติดตั้งการขึ้นต่อกัน ให้ตรวจสอบตัวรันและ
เนื้อหาของโน้ตบุ๊กทุกชุดที่คุณวางแผนจะเรียกใช้ ใช้ `-List` เพื่อดูตัวอย่างการเลือก
โดยไม่เริ่ม Python อย่าเรียกใช้สาขา PR ที่ยังไม่ได้ตรวจสอบหรือสำเนาที่ถูกดัดแปลง
ในสภาพแวดล้อมที่มีข้อมูลรับรอง

1. **Python 3.12+** พร้อมการขึ้นต่อกันของหลักสูตร: `python -m pip install -r requirements.txt`
   รวมถึงตัวเรียกใช้: `python -m pip install nbconvert ipykernel`.
2. **`.env` ที่ไดเรกทอรีรากของที่เก็บ** (คัดลอกจาก [`.env.example`](../../../../../.env.example)) โดยต้องมีอย่างน้อย:
   - `AZURE_AI_PROJECT_ENDPOINT` — ปลายทางโปรเจกต์ Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — การติดตั้งใช้งานที่ไม่เลิกใช้แล้ว (เช่น `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) และ `AZURE_OPENAI_DEPLOYMENT`
     สำหรับบทเรียนที่เรียกใช้ Azure OpenAI โดยตรง (Lesson 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** เสร็จสมบูรณ์ — ตัวอย่างจะยืนยันตัวตนด้วย `AzureCliCredential` (Entra ID โดยไม่ใช้คีย์).
4. ตรวจสอบว่ามีการติดตั้งใช้งานโมเดลอยู่:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## การเรียกใช้การตรวจสอบ
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
จะหยุดทำงานหากไม่มี `-TrustSelectedNotebooks` และการเลือก
(`-Filter`, `-Only`หรือ `-All`). `-All` ไม่สามารถใช้ร่วมกับตัวกรองการเลือกได้
ตัวกรองเป็นเพียงตัวช่วยเลือก ไม่ใช่ขอบเขตด้านความปลอดภัย; wildcard แบบกว้างอาจ
ครอบคลุมโน้ตบุ๊กที่เพิ่มเข้ามาใหม่ ให้ตรวจสอบเนื้อหาที่เลือก ไม่ใช่แค่ชื่อไฟล์

การยืนยันการรับทราบความเสี่ยง **ไม่ใช่แซนด์บ็อกซ์**, การตรวจสอบลายเซ็น หรือการรับประกันว่า
โน้ตบุ๊กปลอดภัย โค้ดในโน้ตบุ๊กจะทำงานด้วยสิทธิ์ของผู้ใช้และเข้าถึงได้
ไฟล์ที่อ่านได้ (ซึ่งรวมถึง `.env`)ตัวแปรสภาพแวดล้อมที่สืบทอดมา ทรัพยากรเครือข่าย
และข้อมูลรับรอง Azure ที่พร้อมใช้งาน การมีโน้ตบุ๊กอยู่ในที่เก็บหรือมี Git tree ที่สะอาด
ไม่ได้ยืนยันว่าเชื่อถือได้ ตัวรันที่ถูกแก้ไขโดยประสงค์ร้ายอาจถอดกลไกป้องกันของตัวเองออก
ใช้ตัวรันที่เชื่อถือได้และการแยกสภาพแวดล้อมที่บังคับใช้อย่างเป็นอิสระ โดยไม่มีข้อมูลรับรองหรือ
จุดเชื่อมต่อข้อมูลสำคัญ หากต้องตรวจสอบหรือเรียกใช้โค้ดที่ไม่น่าเชื่อถือจริง ๆ

สคริปต์จะเขียนสำเนาที่เรียกใช้แล้ว บันทึกแยกตามโน้ตบุ๊ก และ `results.json` ไปยัง
`$env:TEMP\aiab-nbval` จากนั้นจบการทำงานพร้อมจำนวนครั้งที่ล้มเหลว

ความล้มเหลวชั่วคราว (การจำกัดอัตรา HTTP 429 ของการสมัครใช้งานร่วมกัน ปัญหา
`AzureCliCredential` โทเค็นขัดข้องเป็นครั้งคราว หรือหมดเวลา) จะลองใหม่โดยอัตโนมัติ
(`-Retries`ค่าเริ่มต้นคือ 2 ครั้ง พร้อม `-RetryDelaySeconds` การหน่วงเวลาแบบทวีคูณ ค่าเริ่มต้นคือ 20)หาก
การติดตั้งใช้งานโมเดลตอบกลับ 429 เป็นประจำ ให้ตรวจสอบโควตา GlobalStandard
TPM (`az cognitiveservices usage list -l <region>`) — การเพิ่มความจุของ
การติดตั้งใช้งานรายการเดียวไม่ได้ช่วยเมื่อ *โควตา* ของการสมัครใช้งานเต็มแล้ว

## การแปลผลลัพธ์
- `PASS` — โน้ตบุ๊กทำงานตั้งแต่ต้นจนจบโดยไม่มีเซลล์ใดเกิดข้อผิดพลาด
- `FAIL` — บรรทัด `*Error` / `*Exception` แรกจะแสดงขึ้นมา; เปิด
  `log_*.txt` ในไดเรกทอรีผลลัพธ์เพื่อดู traceback ฉบับเต็ม
- ความล้มเหลวของโน้ตบุ๊กแต่ละชุดจะถูกจำกัดด้วย `-Timeout` (ต่อเซลล์)ดังนั้นเซลล์ที่ค้าง
  ซึ่งมีการโต้ตอบระหว่างมนุษย์กับระบบจะแสดงเป็น `StdinNotImplementedError` แทนที่จะค้างไปเรื่อย ๆ

## บทเรียนที่ต้องใช้ทรัพยากรเพิ่มเติม (คาดว่าจะล้มเหลวหากไม่มีทรัพยากรเหล่านั้น)
| บทเรียน | ข้อกำหนดเพิ่มเติม |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`คีย์) — มีเส้นทางสำรองที่ใช้หน่วยความจำในเครื่อง |
| 11 MCP / GitHub | เซิร์ฟเวอร์ GitHub MCP + PAT |
| 13 memory (cognee) | `cognee` กำหนดค่าด้วยผู้ให้บริการโมเดล |
| 15 browser-use | ติดตั้งเบราว์เซอร์ Playwright แล้ว (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | รันไทม์ Foundry Local + โมเดล Qwen ที่ดาวน์โหลดไว้ (ทำงานบนอุปกรณ์ ไม่ใช้คลาวด์) |
| `*-dotnet-*` โน้ตบุ๊ก | เคอร์เนล .NET Interactive (ไม่รวมไว้โดยค่าเริ่มต้น; ใช้ `-IncludeDotnet`) |

## การรายงานผล
สรุปเป็นตารางผ่าน//ไม่ผ่าน โดยจัดกลุ่มตามบทเรียน แยกปัญหาถดถอยที่แท้จริง
(ของโค้ด/และข้อบกพร่องในการกำหนดค่าที่ต้องแก้ไข) ออกจากช่องว่างด้านสภาพแวดล้อม (Search ที่ขาดหายไป/Foundry Local/PAT),
และระบุ `log_*.txt` ที่ล้มเหลวสำหรับความล้มเหลวจริงแต่ละรายการ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->