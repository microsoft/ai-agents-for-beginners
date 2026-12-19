---
name: microsoft-docs
description: ค้นหาแนวคิด บทช่วยสอน และตัวอย่างโค้ดจากเอกสารอย่างเป็นทางการของ Microsoft
  ครอบคลุม Azure, .NET, Agent Framework, Aspire, VS Code, GitHub และอื่น ๆ ใช้ Microsoft
  Learn MCP เป็นค่าเริ่มต้น พร้อม Context7 และ Aspire MCP สำหรับเนื้อหาที่อยู่นอก
  learn.microsoft.com
---
# Microsoft Docs

ทักษะการค้นคว้าสำหรับระบบนิเวศเทคโนโลยีของ Microsoft ครอบคลุม learn.microsoft.com และเอกสารที่อยู่นอกเว็บไซต์ดังกล่าว (รีโพสิตอรี VS Code, GitHub, Aspire และ Agent Framework).

---

## ค่าเริ่มต้น: Microsoft Learn MCP

ใช้เครื่องมือเหล่านี้สำหรับ **ทุกอย่างบน learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows และอื่น ๆ นี่คือเครื่องมือหลักสำหรับคำถามเกี่ยวกับเอกสารของ Microsoft ส่วนใหญ่

| เครื่องมือ | วัตถุประสงค์ |
|------|---------|
| `microsoft_docs_search` | ค้นหา learn.microsoft.com — แนวคิด คู่มือ บทแนะนำ และการกำหนดค่า |
| `microsoft_code_sample_search` | ค้นหาข้อมูลโค้ดที่ใช้งานได้จากเอกสาร Learn ส่ง `language` (`python`, `csharp`, เป็นต้น) เพื่อให้ได้ผลลัพธ์ที่ดีที่สุด |
| `microsoft_docs_fetch` | รับเนื้อหาทั้งหมดของหน้าจาก URL ที่ระบุ (เมื่อข้อความที่ตัดตอนมาจากการค้นหาไม่เพียงพอ) |

ใช้ `microsoft_docs_fetch` หลังการค้นหาเมื่อต้องการบทแนะนำฉบับเต็ม ตัวเลือกการกำหนดค่าทั้งหมด หรือเมื่อข้อความที่ตัดตอนมาจากการค้นหาถูกตัด

---

## ข้อยกเว้น: เมื่อใดควรใช้เครื่องมืออื่น

หมวดหมู่ต่อไปนี้อยู่ **นอก** learn.microsoft.com ให้ใช้เครื่องมือที่ระบุแทน

### Aspire — ใช้ Aspire MCP Server (ที่แนะนำ) หรือ Context7

เอกสาร Aspire อยู่บน **aspire.dev**, ไม่ใช่ Learn เครื่องมือที่ดีที่สุดขึ้นอยู่กับเวอร์ชัน Aspire CLI ของคุณ:

**CLI 13.2+** (แนะนำ) — เซิร์ฟเวอร์ Aspire MCP มีเครื่องมือค้นหาเอกสารในตัว:

| เครื่องมือ MCP | คำอธิบาย |
|----------|-------------|
| `list_docs` | แสดงรายการเอกสารทั้งหมดที่มีจาก aspire.dev |
| `search_docs` | ค้นหาเนื้อหาบน aspire.dev ด้วยการจับคู่คำศัพท์แบบถ่วงน้ำหนัก |
| `get_doc` | ดึงเอกสารที่ระบุด้วย slug |

เครื่องมือเหล่านี้มาพร้อมกับ Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). วิธีอัปเดต: `aspire update --self --channel daily`.

**CLI 13.1** — เซิร์ฟเวอร์ MCP มีการค้นหาการผสานรวม (`list_integrations`, `get_integration_docs`) แต่ **ไม่มี** การค้นหาเอกสาร ให้ใช้ Context7 แทน:

| รหัสไลบรารี | ใช้สำหรับ |
|---|---|
| `/microsoft/aspire.dev` | หลัก — คู่มือ การผสานรวม ข้อมูลอ้างอิง CLI และการปรับใช้ |
| `/microsoft/aspire` | ซอร์สรันไทม์ — รายละเอียดภายใน API และรายละเอียดการนำไปใช้งาน |
| `/communitytoolkit/aspire` | การผสานรวมจากชุมชน — Go, Java, Node.js, Ollama |

### VS Code — ใช้ Context7

เอกสาร VS Code อยู่บน **code.visualstudio.com**, ไม่ใช่ Learn

| รหัสไลบรารี | ใช้สำหรับ |
|---|---|
| `/websites/code_visualstudio` | เอกสารสำหรับผู้ใช้ — การตั้งค่า ฟีเจอร์ การดีบัก และการพัฒนาระยะไกล |
| `/websites/code_visualstudio_api` | Extension API — webview, TreeView, คำสั่ง และจุดสำหรับการมีส่วนร่วม |

### GitHub — ใช้ Context7

เอกสาร GitHub อยู่บน **docs.github.com** และ **cli.github.com**.

| รหัสไลบรารี | ใช้สำหรับ |
|---|---|
| `/websites/github_en` | Actions, API, รีโพสิตอรี, ความปลอดภัย, การดูแลระบบ และ Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) คำสั่งและแฟล็ก |

### Agent Framework — ใช้ Learn MCP + Context7

บทแนะนำ Agent Framework อยู่บน learn.microsoft.com (ใช้ `microsoft_docs_search`)แต่ **รีโพสิตอรี GitHub** มีรายละเอียดระดับ API ซึ่งมักจะใหม่กว่าเอกสารที่เผยแพร่แล้ว โดยเฉพาะข้อมูลอ้างอิง REST API ของ DevUI, ตัวเลือก CLI และการผสานรวม .NET

| รหัสไลบรารี | ใช้สำหรับ |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | บทแนะนำ — คู่มือ DevUI, การติดตาม และการประสานงานเวิร์กโฟลว์ |
| `/microsoft/agent-framework` | รายละเอียด API — ปลายทาง REST ของ DevUI, แฟล็ก CLI, การยืนยันตัวตน และ .NET `AddDevUI`/`MapDevUI` |

**เคล็ดลับ DevUI:** ค้นหาแหล่งที่มาของเว็บไซต์ Learn สำหรับคู่มือวิธีทำ จากนั้นค้นหาแหล่งที่มาของรีโพสิตอรีสำหรับข้อมูลเฉพาะระดับ API (สคีมาปลายทาง การกำหนดค่าพร็อกซี โทเค็นการยืนยันตัวตน).

---

## การตั้งค่า Context7

สำหรับการค้นหา Context7 ทุกครั้ง ให้แก้ไขรหัสไลบรารีก่อน (ทำครั้งเดียวต่อเซสชัน):

1. เรียก `mcp_context7_resolve-library-id` พร้อมชื่อเทคโนโลยี
2. เรียก `mcp_context7_query-docs` พร้อมรหัสไลบรารีที่ได้และคำค้นที่เจาะจง

---

## การเขียนคำค้นที่มีประสิทธิภาพ

ระบุให้เจาะจง — ใส่เวอร์ชัน จุดประสงค์ และภาษา:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

ใส่บริบท:
- **เวอร์ชัน** เมื่อเกี่ยวข้อง (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **จุดประสงค์ของงาน** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **ภาษา** สำหรับเอกสารหลายภาษา (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->