# บันทึกการเปลี่ยนแปลง

การเปลี่ยนแปลงสำคัญทั้งหมดของหลักสูตร **AI Agents for Beginners** ได้บันทึกไว้ในไฟล์นี้

## [เผยแพร่แล้ว] — 2026-12-07

### เพิ่ม

- **คำแนะนำการลงชื่อเข้าใช้ Azure ด้วยบัญชีส่วนบุคคล** ใน [การตั้งค่าหลักสูตร](./00-course-setup/README.md) ซึ่งครอบคลุมการเลือก tenant การปักหมุด tenant เพิ่มเติมตามต้องการ การเข้าถึงโปรเจกต์ Foundry การตรวจสอบการตั้งค่า และการแก้ไขปัญหาการยืนยันตัวตน
- **ตัวอย่าง prompt agent และ harness ของ Copilot สำหรับ Foundry ที่รันได้** ในบทเรียน 02 พร้อมคำแนะนำเปรียบเทียบ prompt agent, hosted agent และ agent ประเภทอื่นของ Microsoft
- **การขึ้นต่อกันของ A2A ระยะไกลที่เป็นตัวเลือก** ใน [บทเรียน 11](./11-agentic-protocols/README.md) โดยแยกจากการติดตั้งหลักสูตรเริ่มต้น เนื่องจากโน้ตบุ๊กเวิร์กโฟลว์สาธิตการทำงานร่วมกันภายในกระบวนการ
- **แก้ไขตัวอย่างการเดินทางแบบทำงานพร้อมกันในบทเรียน 08** เพื่อให้ planner ทำงานได้อย่างอิสระ คำตอบที่สตรีมแต่ละรายการระบุ ID ของ executor และคู่มือสอดคล้องกับกราฟ fan-out ในโน้ตบุ๊ก พร้อมอธิบายว่าควรใช้การพึ่งพาแบบลำดับเมื่อใด

### เปลี่ยนแปลง

- **ปรับปรุงภาพรวมหลักสูตรและคำแนะนำการเรียนรู้** ใน README หลักและ [คู่มือการเรียน](./STUDY_GUIDE.md) โดยชี้แจงแนวทางการใช้ Foundry, Azure OpenAI โดยตรง และผู้ให้บริการในเครื่อง พร้อมลิงก์ไปยังข้อกำหนดเบื้องต้นของแต่ละบทเรียน
- **กำหนดมาตรฐานการยืนยันตัวตนสำหรับโน้ตบุ๊ก Python Agent Framework ที่ใช้ Foundry** โดยใช้ข้อมูลรับรอง Azure CLI พร้อมการระบุ tenant เพิ่มเติมตามต้องการและการตรวจสอบก่อนเริ่มต้นที่นำไปดำเนินการได้จริง ไม่มีการใส่การตั้งค่า Azure ที่ใช้งานจริงหรือข้อมูลรับรองไว้
- **อัปเดตเวอร์ชัน SDK ที่ปักหมุดไว้เป็นค่าเริ่มต้น** และบันทึก adapter และ SDK ของ A2A ซึ่งเป็นตัวเลือกแยกไว้ใน `11-agentic-protocols/code_samples/requirements-a2a.txt`
- **ย้ายเซิร์ฟเวอร์ MCP ของบทเรียน 11 ไปใช้ API `MCPServer` ของ MCP SDK 2.x** ปรับปรุงไคลเอ็นต์โดยตรงสำหรับ `streamable_http_client` และแยกชุดการขึ้นต่อกันของ MCP 1.x สำหรับเดโม Chainlit ตัวอย่างโปรโตคอลสาธิตความคืบหน้าและการขอข้อมูลเพิ่มเติม โดยไม่ใช้การสุ่มตัวอย่างหรือการแจ้งเตือนการบันทึกที่เซิร์ฟเวอร์เริ่มต้นซึ่งเลิกใช้แล้ว
- **แก้ไขคำแนะนำการให้สิทธิ์สำหรับการทดสอบควัน** ให้ใช้บทบาท Foundry Agent Consumer สำหรับข้อมูลประจำตัวของเวิร์กโหลด แทนบทบาท Foundry User ของนักพัฒนา

### การตรวจสอบความถูกต้องและข้อจำกัด

- ชุดการขึ้นต่อกันปัจจุบันของ root และ Chainlit ที่แยกไว้แก้ไขการขึ้นต่อกันได้สำเร็จด้วย `pip install --dry-run`; ดัชนีแพ็กเกจที่เผยแพร่ยืนยันว่าเวอร์ชัน Agent Framework, Azure และ MCP ที่ปักหมุดไว้เป็นเวอร์ชันปัจจุบัน
- การทดสอบ MCP event-store ทั้งหกรายการผ่าน การทดสอบการทำงานร่วมกันผ่าน loopback บน MCP SDK 2.3.0 แสดงรายการเครื่องมือ ยอมรับการขอข้อมูลเพิ่มเติม เรียกใช้เครื่องมือทั้งสามของเซิร์ฟเวอร์ และได้รับ callback แจ้งความคืบหน้า; กราฟการเดินทางแบบทำงานพร้อมกันก็ผ่านการทดสอบบน Agent Framework Core 1.26.0 โดยใช้ agent สำหรับทดสอบในเครื่อง
- การตรวจสอบการทำงานจริงก่อนหน้านี้ครอบคลุมโน้ตบุ๊ก Python Agent Framework หลักสิบรายการ และตัวอย่าง prompt agent กับ harness ในบทเรียน 02 โดยการทดสอบการยืนยันตัวตนแบบเจาะจงห้ารายการผ่าน การตรวจสอบนี้เกิดขึ้นก่อนการปรับปรุงการขึ้นต่อกันในปัจจุบัน และไม่ได้ยืนยันว่าโน้ตบุ๊กทุกรายการจะผ่านการทดสอบด้วยเวอร์ชันที่ปักหมุดไว้ในปัจจุบัน
- แพ็กเกจ A2A ซึ่งเป็นตัวเลือกทั้งคู่ผ่านการตรวจสอบการขึ้นต่อกันและการสร้างไคลเอ็นต์ในเครื่องแล้ว ยังไม่ได้ทดสอบการทำงานร่วมกันของ A2A ระยะไกล
- ยังไม่ได้ทดสอบการลงชื่อเข้าใช้ด้วยบัญชีส่วนบุคคล การทำงานของ Foundry ที่โฮสต์ไว้ การรันโน้ตบุ๊กที่เชื่อมต่อกับ Azure เวิร์กโฟลว์การเชื่อมต่อ Bing ในบทเรียน 08 และการปรับใช้ agent ที่โฮสต์ไว้; ทดสอบเวิร์กโฟลว์ของบทเรียน 08 ด้วย agent สำหรับทดสอบในเครื่องแล้ว
- ไม่มีการเพิ่มการตั้งค่าโปรเจกต์ที่ใช้งานจริงหรือข้อมูลรับรอง และไม่มีการเปลี่ยนแปลงไฟล์คำแปล

## [เผยแพร่แล้ว] — 2026-12-02

### เพิ่ม

- **ภาพรวมประเภท agent ของ Microsoft** ใน [บทเรียน 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): ตารางเปรียบเทียบ agent แบบ declarative/custom engine ของ Microsoft 365 Copilot และ prompt agent, voice-based prompt agent และ hosted agent ของ Microsoft Foundry; คำแนะนำรันไทม์ของ Microsoft Copilot harness (พรีวิว); คู่มือการเลือก และคำถามตรวจสอบความรู้สามข้อ
- **ลิงก์เชื่อมโยงระหว่างบทเรียน** จาก [บทเรียน 01](./01-intro-to-ai-agents/README.md), [บทเรียน 14](./14-microsoft-agent-framework/README.md) และ [บทเรียน 16](./16-deploying-scalable-agents/README.md) รวมถึงลิงก์ไปยัง context engineering และ memory ในบทเรียน 12 และ 13

### เปลี่ยนแปลง

- **คำแนะนำบริการในบทเรียน 02** ใช้ Microsoft Foundry Agent Service (เดิมชื่อ Azure AI Agent Service) แล้ว ตัดข้อความเหมารวมที่ระบุว่าเป็นพรีวิวสาธารณะ แยกสแต็ก V2 ของหลักสูตรออกจากตัวอย่าง SDK แบบ thread/run รุ่นเก่า และเชื่อมโยงไปยังเอกสารปัจจุบัน
- **คำแนะนำการโฮสต์ในบทเรียน 16** แยกความแตกต่างระหว่างการเป็นเจ้าของ orchestration ใน hosted agent กับ orchestration ที่ Foundry จัดการใน prompt agent ไม่แนะนำ Microsoft Copilot harness พรีวิวสำหรับเวิร์กโหลดใช้งานจริง
- **การแก้ไขให้ตรงกับแหล่งข้อมูลปัจจุบัน** ได้แก่ Work IQ Dev Tools ในฐานะแนวทาง pro-code ที่แนะนำสำหรับสถานการณ์ agent แบบ declarative ของ Microsoft 365 ที่รองรับ และตัวเลือกของ Copilot Studio ในการสร้าง agent ที่ขับเคลื่อนด้วย harness จาก agent แบบ standard-harness

### หมายเหตุและข้อจำกัดที่ทราบ

- เวิร์กโฟลว์ declarative ของ Foundry (พรีวิว) ยุติให้บริการเมื่อ **1 ธันวาคม 2026**; ภาพรวมชี้ไปยัง Microsoft Agent Framework สำหรับ orchestration แบบใช้โค้ดและคำแนะนำการย้ายระบบ
- ตรวจสอบแหล่งข้อมูลเมื่อ **2 ธันวาคม 2026** ตัวอย่างโค้ด โน้ตบุ๊ก การขึ้นต่อกัน และ CI ไม่มีการเปลี่ยนแปลง ปล่อยให้ Co-op Translator จัดการคำแปลและภาพที่แปลแล้วหลังการ merge

## [เผยแพร่แล้ว] — 2026-07-14

รุ่นเผยแพร่นี้นำหลักสูตรออกจากโมเดลสองรายการที่เพิ่งถูกเลิกใช้ ย้ายโน้ตบุ๊กบทเรียนที่เหลือไปใช้ Microsoft Agent Framework API ที่เสถียร และตรวจสอบความถูกต้องของโน้ตบุ๊ก Python กับการปรับใช้ Microsoft Foundry ที่ใช้งานจริง

### เปลี่ยนแปลง

- **เลิกใช้โมเดลที่ถูกเลิกใช้งานแล้ว (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** ทั้ง `gpt-4.1` และ `gpt-4.1-mini` เลิกใช้งานแล้วในขณะนี้ (กำหนดวันยุติการใช้งานที่ประกาศไว้คือ **14 ตุลาคม 2026**) แทนที่การอ้างอิงทั้งหมดในหลักสูตร (เอกสาร, `.env.example`, โน้ตบุ๊กและตัวอย่าง Python/.NET) ด้วย `gpt-5-mini` ที่ยังไม่ถูกเลิกใช้งาน ตัวอย่างการกำหนดเส้นทางโมเดลในบทเรียน 16 ยังคงแสดงความแตกต่างระหว่างโมเดลขนาดเล็ก/ใหญ่ โดยใช้ `gpt-5-nano` (ขนาดเล็ก) และ `gpt-5-mini` (ขนาดใหญ่) ตั้งใจคงไฟล์จากบุคคลที่สามที่นำมาใช้ ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), ข้อความ GitHub Models ในอดีต และบันทึกความสามารถของสกิล `azure-openai-to-responses` ไว้ตามเดิม
- **ย้ายโน้ตบุ๊ก handoff ในบทเรียน 14 ไปใช้ API ที่เสถียรแล้ว** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ใช้ `agent_framework.orchestrations.HandoffBuilder` กับ `.with_start_agent(...)`, การสตรีมโดยใช้ `HandoffAgentUserRequest.create_response(...)`, `event.type` และ `FoundryChatClient` (แทนสัญลักษณ์ `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` ก่อนเวอร์ชัน 1.0 ที่ถูกนำออกแล้ว)
- **ย้ายโน้ตบุ๊ก human-in-the-loop ในบทเรียน 14 ไปใช้ API ที่เสถียรแล้ว** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) หยุดรอผ่าน `ctx.request_info(...)` + `@response_handler` (แทน `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse` ที่ถูกนำออกแล้ว) สร้างด้วย `WorkflowBuilder(start_executor=..., output_executors=[...])` ควบคุม structured output ผ่าน `default_options={"response_format": ...}` และใช้คำตอบที่กำหนดสคริปต์ไว้เพื่อให้โน้ตบุ๊กรันได้โดยไม่ต้องมีผู้ดูแล (ไม่มี `input()` ที่ทำให้บล็อกการทำงาน)
- **การกำหนดค่าสภาพแวดล้อม** ([.env.example](../../.env.example)): เปลี่ยนชื่อการปรับใช้โมเดลเป็น `gpt-5-mini`; เพิ่ม `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (การกำหนดเส้นทางในบทเรียน 16) และ `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` ที่ก่อนหน้านี้ขาดไป (การใช้เบราว์เซอร์ในบทเรียน 15)
- **การขึ้นต่อกัน** ([requirements.txt](../../requirements.txt)): ปักหมุด `agent-framework`, `agent-framework-foundry` และ `agent-framework-openai` เป็น `~=1.10.0` เพื่อให้ได้ชุดเวอร์ชันที่สอดคล้องกันและผ่านการตรวจสอบ (เวอร์ชัน 1.11.0 มาพร้อมการเปลี่ยนแปลงที่ไม่เข้ากันแบบทดลองในส่วนที่บทเรียนเหล่านี้ใช้)

### หมายเหตุและข้อจำกัดที่ทราบ

- **ตรวจสอบความถูกต้องกับ Microsoft Foundry ที่ใช้งานจริงแล้ว** โน้ตบุ๊ก Python รันโดยไม่มีส่วนติดต่อผู้ใช้ด้วย `nbconvert` กับโปรเจกต์ Microsoft Foundry โดยใช้ `gpt-5-mini` (และ `gpt-5-nano` สำหรับการกำหนดเส้นทางในบทเรียน 16) ปรับใช้โมเดลที่เทียบเท่ากันและไม่ถูกเลิกใช้งานในโปรเจกต์ของคุณเอง; โน้ตบุ๊กอ่านชื่อการปรับใช้จาก `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`
- **บางบทเรียนยังต้องใช้ทรัพยากรเพิ่มเติม** บทเรียน 05 ต้องใช้ Azure AI Search; เวิร์กโฟลว์ Bing grounding ในบทเรียน 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) ต้องมีการเชื่อมต่อ Bing และเครื่องมือที่โฮสต์บน Microsoft Foundry Agent Service; บทเรียน 13 (Cognee) และบทเรียน 17 (Foundry Local) ต้องใช้รันไทม์ของตนเอง

## [เผยแพร่แล้ว] — 2026-07-13

รุ่นเผยแพร่นี้เพิ่มบทเรียนใหม่สองบทที่เติมเต็มเส้นทางการปรับใช้ — ขยาย agent ไปสู่ Microsoft Foundry และย่อขนาดลงมาให้ทำงานบนเวิร์กสเตชันเครื่องเดียว — พร้อมไปป์ไลน์ทดสอบควัน การนำทางหลักสูตรที่ปรับปรุงใหม่ ทักษะใหม่สำหรับผู้เรียน และการปรับปรุงแบรนด์

### เพิ่ม

- **บทเรียน 16 — การปรับใช้ Agent ที่ปรับขนาดได้ด้วย Microsoft Foundry** บทเรียนใหม่ [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) และโน้ตบุ๊กที่รันได้ [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) สำหรับสร้าง agent ฝ่ายสนับสนุนลูกค้าระดับ production (เครื่องมือ, RAG, memory, การกำหนดเส้นทางโมเดล, การแคชคำตอบ, การอนุมัติโดยมนุษย์, จุดตรวจประเมินผล และการติดตามด้วย OpenTelemetry) พร้อมไดอะแกรม Mermaid สำหรับการพัฒนา/การปรับใช้/รันไทม์ แบบทดสอบความรู้ งานที่มอบหมาย และโจทย์ท้าทาย
- **บทเรียน 17 — การสร้าง AI Agent ในเครื่องด้วย Foundry Local และ Qwen** บทเรียนใหม่ [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) และโน้ตบุ๊ก [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) สำหรับสร้างผู้ช่วยด้านวิศวกรรมที่ทำงานบนอุปกรณ์ทั้งหมด (การเรียกใช้ฟังก์ชันของ Qwen ผ่าน Foundry Local เครื่องมือจัดการไฟล์แบบ sandboxed, RAG ในเครื่องด้วย Chroma และ MCP ในเครื่องที่เลือกใช้ได้) พร้อมไดอะแกรมแบบใช้เฉพาะในเครื่อง / local-RAG / การเรียกใช้เครื่องมือ แบบทดสอบความรู้ งานที่มอบหมาย และโจทย์ท้าทาย
- **ไปป์ไลน์ทดสอบควัน** เวิร์กโฟลว์ [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) ใหม่ [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) พร้อมแค็ตตาล็อกรายบทเรียนใน [tests/](./tests/README.md) สำหรับ agent ที่ปรับใช้ได้ในบทเรียน 01, 04, 05 และ 16 พร้อม README ดัชนีที่จับคู่แต่ละแค็ตตาล็อกกับบทเรียนและชื่อ agent ที่โฮสต์ไว้ บทเรียน 16 เพิ่มหัวข้อ "การตรวจสอบความถูกต้องของ Agent ที่ปรับใช้แล้วด้วยการทดสอบควัน"; บทเรียน 01/04/05 เพิ่มลิงก์อ้างอิงการทดสอบควันซึ่งเป็นตัวเลือก
- **ทักษะสำหรับผู้เรียน** เพิ่ม Agent Skills ใน `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (รวบรวมคำแนะนำของบทเรียน 16 และ 17) และ [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (วิธีตรวจสอบตัวอย่างโน้ตบุ๊กกับการตั้งค่า Microsoft Foundry / Azure OpenAI ที่ใช้งานจริง)
- **ตัวรันตรวจสอบความถูกต้องของโน้ตบุ๊ก** เพิ่ม [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) เพื่อรันโน้ตบุ๊ก Python ทุกรายการโดยไม่มีส่วนติดต่อผู้ใช้ด้วย `nbconvert` และพิมพ์ตาราง PASS/FAIL (พร้อม `results.json`) โดยตรวจหารูทของ repo และ Python โดยอัตโนมัติ ยกเว้นโน้ตบุ๊กที่ไม่ใช่ของหลักสูตร (`.venv`, `site-packages`, `translations`, ไฟล์ assets ของเทมเพลตสกิล) และโน้ตบุ๊ก `.NET` เป็นค่าเริ่มต้น และรองรับ `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` และ `-Python`
- **การนำทางหลักสูตร** เพิ่มลิงก์บทเรียนก่อนหน้า/ถัดไปให้บทเรียน 11–15 (ซึ่งก่อนหน้านี้ไม่มี) เพื่อให้บทเรียนทั้งหลักสูตรเชื่อมต่อกันตั้งแต่ 00 → 18 ได้ทั้งสองทิศทาง
- **ภาพขนาดย่อใหม่** ภาพขนาดย่อของบทเรียน 16 และ 17 พร้อมภาพโซเชียลของ repository ที่ปรับปรุงใหม่ [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (ขณะนี้โปรโมตบทเรียนใหม่สองบทและ URL `aka.ms/ai-agents-beginners`)
- **การขึ้นต่อกัน** ([requirements.txt](../../requirements.txt)): เพิ่ม `foundry-local-sdk` และ `chromadb` สำหรับบทเรียน 17

### เปลี่ยนแปลง

- **ตารางบทเรียนใน [README.md](./README.md) หลัก**: ขณะนี้บทเรียน 16 และ 17 เชื่อมโยงไปยังเนื้อหาของตนแล้ว (ก่อนหน้านี้ระบุว่า "Coming Soon"); อัปเดตรูปภาพ repository เป็น `repo-thumbnailv3.png`
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: เพิ่มบทเรียน 16 และ 17 ในคู่มือแยกตามบทเรียนและเส้นทางการเรียนรู้ พร้อมหัวข้อ "การตรวจสอบความถูกต้องของ Agent ที่ปรับใช้แล้วด้วยการทดสอบควัน"
- **[AGENTS.md](./AGENTS.md)**: อัปเดตจำนวน/คำอธิบายบทเรียน (00–18) เพิ่มหัวข้อการตรวจสอบด้วยการทดสอบควัน และเพิ่มตัวอย่างการตั้งชื่อ sample สำหรับบทเรียน 16/17
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "บทเรียนก่อนหน้า" ชี้ไปยังบทเรียน 17 แล้ว (เดิมคือบทเรียน 15) ทำให้การเชื่อมต่อครบวงจร
- **ปรับการอ้างอิงโมเดลให้ใช้โมเดลที่ยังไม่เลิกใช้งาน.** แทนที่การอ้างอิง `gpt-4o` / `gpt-4o-mini` ทั้งหมดตลอดทั้งหลักสูตร (เอกสาร, `.env.example`, โน้ตบุ๊ก Python/โน้ตบุ๊กและตัวอย่าง .NET) ด้วย `gpt-4.1-mini` — `gpt-4o` (ทุกเวอร์ชัน) จะยุติการให้บริการในปี 2026 ตัวอย่างการกำหนดเส้นทางไปยังโมเดลในบทที่ 16 ยังคงเปรียบเทียบโมเดลขนาดเล็ก/ขนาดใหญ่โดยใช้ `gpt-4.1-mini` (ขนาดเล็ก) และ `gpt-4.1` (ขนาดใหญ่). ขณะนี้โน้ตบุ๊ก Python เลือกโมเดลจากตัวแปรสภาพแวดล้อม (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) แทนการระบุชื่อโมเดลตายตัวในโค้ด

### หมายเหตุและข้อจำกัดที่ทราบ

- **การกำหนดสิทธิ์สำหรับ smoke test.** กำหนดค่า Azure OIDC secrets (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) และมอบบทบาทให้ workload identity **Foundry Agent Consumer** ในแต่ละเอเจนต์เป้าหมาย หรือที่ขอบเขตโปรเจกต์เมื่อทดสอบหลายเอเจนต์ identity ของเวิร์กโฟลว์ไม่จำเป็นต้องมีบทบาท **Foundry User** ของนักพัฒนา ดู [tests/README.md](./tests/README.md).
- **บทที่ 17 ใช้งานได้เฉพาะในเครื่อง.** บทนี้ไม่มี endpoint ของ Foundry Responses จึงใช้ action สำหรับ smoke test ไม่ได้ ให้ตรวจสอบโดยเรียกใช้โน้ตบุ๊กบนเวิร์กสเตชันของคุณ

## [Released] — 2026-07-06

รุ่นนี้ย้ายหลักสูตรไปใช้ **Azure OpenAI Responses API**, ปรับชื่อผลิตภัณฑ์ให้เป็น **Microsoft Foundry** และ **Microsoft Agent Framework (MAF)**, ยุติการใช้ GitHub Models อัปเดตเวอร์ชัน SDK และเพิ่มเนื้อหาใหม่เกี่ยวกับโมเดลในเครื่องและการโฮสต์เฟรมเวิร์กอื่นบน Foundry

### เพิ่ม

- **ทักษะสำหรับการย้ายระบบ** — ติดตั้ง [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (จาก [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) ไว้ใต้ `.agents/skills/`รวมถึงเอกสารอ้างอิงและสคริปต์สแกน
- **Foundry Local (เรียกใช้โมเดลบนอุปกรณ์)** — เพิ่มส่วน "ผู้ให้บริการทางเลือก: Foundry Local" ใน [00-course-setup/README.md](./00-course-setup/README.md) ครอบคลุมการติดตั้ง (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`และการเชื่อมต่อ `FoundryLocalManager` เข้ากับ Microsoft Agent Framework ผ่าน `OpenAIChatClient`.
- **การโฮสต์เอเจนต์ LangChain / LangGraph บน Microsoft Foundry** — เพิ่มส่วนใหม่ใน [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) พร้อมตัวอย่างที่เรียกใช้ได้ [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) โดยใช้ `langchain-azure-ai[hosting]` และ `ResponsesHostServer` (โปรโตคอล `/responses` โปรโตคอล)โดยอ้างอิงจาก [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — เพิ่มส่วน "ตัวอย่างจากการใช้งานจริง: Microsoft Project Opal" ใน [15-browser-use/README.md](./15-browser-use/README.md) ซึ่งนำเสนอ Opal ในฐานะเอเจนต์ใช้งานคอมพิวเตอร์สำหรับองค์กร และเชื่อมโยงกับแนวคิดในหลักสูตร (การมีมนุษย์ร่วมในกระบวนการ, ความไว้วางใจ/ความปลอดภัย, การวางแผน, Skills).
- **ตัวอย่าง Python ที่สองของบทที่ 02** — เพิ่ม [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (ดู "เปลี่ยนแปลง" — ย้ายมาจากโน้ตบุ๊ก Semantic Kernel เดิม) และเพิ่มลิงก์ไว้ใน README ของบทเรียน
- **โมเดลและผู้ให้บริการ** เพิ่มส่วนนี้ใน [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### เปลี่ยนแปลง

- **Chat Completions → Responses API (Python).** ย้ายตัวอย่างที่เรียกใช้โมเดลโดยตรงจาก Chat Completions ไปยัง Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)โดยใช้ไคลเอนต์ `OpenAI` กับ `/openai/v1/` endpoint ที่เสถียรของ Azure OpenAI (ไม่มี `api_version`). ตัวอย่างที่ได้รับผลกระทบ ได้แก่:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — คำแนะนำการเรียกใช้ฟังก์ชันฉบับสมบูรณ์ (ปรับ schema ของเครื่องมือให้เป็นแบบแบนตามรูปแบบ Responses และส่งผลลัพธ์ของเครื่องมือกลับเป็น `function_call_output`, `max_output_tokens`เป็นต้น).
- **GitHub Models → Azure OpenAI.** GitHub Models เลิกใช้งานแล้ว (ยุติการให้บริการใน **กรกฎาคม 2026**) และไม่รองรับ Responses API เส้นทางโค้ดทั้งหมดของ GitHub Models ถูกแปลงไปใช้ Azure OpenAI / Microsoft Foundry ในตัวอย่าง Python และ .NET ดังนี้:
  - Python: โน้ตบุ๊กเวิร์กโฟลว์บทที่ 08 (`01`–`03`)บทที่ 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` และเอกสารประกอบ `.md` และโน้ตบุ๊กเวิร์กโฟลว์ dotNET ของบทที่ 08/`.md` (`01`–`03`) ขณะนี้ใช้ `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` ร่วมกับ `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** ไฟล์เดิม `02-semantic-kernel.ipynb` ถูกเขียนใหม่ให้ใช้ Microsoft Agent Framework กับ Azure OpenAI (Responses API) และเปลี่ยนชื่อเป็น `02-python-agent-framework-azure-openai.ipynb`.
- **ปรับให้ใช้มาตรฐาน `FoundryChatClient` + `as_agent`.** โค้ดใน README และโน้ตบุ๊กที่อ้างอิง `AzureAIProjectAgentProvider` ถูกปรับให้ใช้รูปแบบมาตรฐานเดียวกับบทที่ 01 และตัวอย่างของเฟรมเวิร์กเอง: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` ร่วมกับ `provider.as_agent(...)`. อัปเดตทั่วทั้ง README และโน้ตบุ๊กของบทที่ 02–14 (เช่น หน่วยความจำในบทที่ 13 และโน้ตบุ๊กทั้งหมดในบทที่ 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **ชื่อผลิตภัณฑ์.** เปลี่ยนชื่อทั่วทั้งเนื้อหาภาษาอังกฤษ:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (ไม่เปลี่ยนแปลง: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" และชื่อตัวแปรสภาพแวดล้อม)
- **Dependency** ([requirements.txt](../../requirements.txt)):
  - ตรึงเวอร์ชัน `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - ตรึงเวอร์ชัน `openai>=1.108.1` (เวอร์ชันขั้นต่ำสำหรับ Responses API).
  - นำออก `azure-ai-inference` (ใช้เฉพาะในตัวอย่าง GitHub Models ที่ย้ายแล้วเท่านั้น).
- **การกำหนดค่าสภาพแวดล้อม** ([.env.example](../../.env.example)): นำตัวแปร GitHub Models ออก (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); เพิ่ม `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`และตัวเลือกเพิ่มเติม `AZURE_OPENAI_API_KEY`; อัปเดตชื่อเป็น Microsoft Foundry
- **เอกสาร** — อัปเดต [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)และ [STUDY_GUIDE.md](./STUDY_GUIDE.md) ให้สอดคล้องกับการเปลี่ยนแปลงข้างต้น (ตัวแปรสภาพแวดล้อมสำหรับการตั้งค่า, โค้ดตัวอย่างสำหรับตรวจสอบ, คำแนะนำเกี่ยวกับผู้ให้บริการ, การตั้งชื่อ).

### นำออก

- ขั้นตอนเริ่มต้นใช้งานและตัวแปรสภาพแวดล้อมของ GitHub Models จากเอกสารการตั้งค่า (แทนที่ด้วย Azure OpenAI / Microsoft Foundry).

### ความปลอดภัย / ความเป็นส่วนตัว (การปรับปรุงก่อนเผยแพร่ต่อสาธารณะ)

- ล้างผลลัพธ์การเรียกใช้โน้ตบุ๊ก Jupyter ที่เปิดเผย **Azure subscription ID**, ชื่อ resource group / ชื่อ resource และ Bing connection ID จริง รวมถึง **เส้นทางไฟล์ในเครื่องและชื่อผู้ใช้ของนักพัฒนา**, ใน:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- ตรวจสอบแล้วว่าไม่มี API key, token, subscription ID หรือเส้นทางส่วนบุคคลหลงเหลืออยู่ในเนื้อหาภาษาอังกฤษที่ติดตามในที่เก็บ (การอ้างอิง `GITHUB_TOKEN` ที่ยังเหลืออยู่คือ token ของ GitHub Actions ในเวิร์กโฟลว์และ PAT ของเซิร์ฟเวอร์ GitHub MCP ในการตั้งค่าบทที่ 11 ซึ่งทั้งสองรายการใช้งานได้โดยชอบและไม่เกี่ยวข้องกับ GitHub Models).

### หมายเหตุและข้อจำกัดที่ทราบ

- **ไม่ได้เรียกใช้/คอมไพล์.** ตัวอย่างเหล่านี้จัดทำขึ้นเพื่อการศึกษาและอัปเดตเพื่อให้ API/ชื่อถูกต้องเท่านั้น โดยไม่ได้เรียกใช้กับทรัพยากร Azure จริง และไม่ได้คอมไพล์ตัวอย่าง .NET ในสภาพแวดล้อมนี้ โปรดตรวจสอบกับ deployment ของ Microsoft Foundry / Azure OpenAI ของคุณเอง
- **deployment ของโมเดลต้องรองรับ Responses API.** ใช้ deployment เช่น `gpt-4.1-mini`, `gpt-4.1`หรือโมเดล `gpt-5.x` . โมเดลรุ่นเก่ารองรับฟังก์ชันหลักของ Responses แต่ไม่รองรับทุกฟีเจอร์
- **เวอร์ชันของ Agent Framework.** ตัวอย่างเหล่านี้รองรับ MAF เวอร์ชันล่าสุด (`>=1.10.0`). การเรียกสร้างเอเจนต์ตามรูปแบบมาตรฐานคือ `client.as_agent(...)`; ตรวจสอบ API กับเอกสารที่เผยแพร่ของเฟรมเวิร์กและ build ที่ติดตั้งแล้ว หากตรึงเวอร์ชันอื่น โปรดยืนยันว่ามีเมธอดให้ใช้งาน (`as_agent` เทียบกับ `create_agent`).
- **โน้ตบุ๊กเวิร์กโฟลว์ 04 ของบทที่ 08** จงใจคง `AzureAIAgentClient` (จาก `agent-framework-azure-ai`) ไว้เพราะใช้เครื่องมือที่โฮสต์โดย Microsoft Foundry Agent Service (Bing grounding, code interpreter); โดยใช้ Responses อยู่แล้ว
- **.deployment เริ่มต้นของ NET.** ก่อนหน้านี้ตัวอย่างเวิร์กโฟลว์ dotNET สองรายการในบทที่ 08 ระบุโมเดลตายตัวในโค้ด ปัจจุบันใช้ค่าเริ่มต้นเป็น `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). หากตัวอย่างต้องใช้อินพุตแบบหลายสื่อ/ภาพ ให้ตั้งค่า `AZURE_OPENAI_DEPLOYMENT` เป็นโมเดลที่เหมาะสม
- **Foundry Local** เปิดให้ใช้งาน endpoint **Chat Completions** ที่เข้ากันได้กับ OpenAI และมีไว้สำหรับการพัฒนาในเครื่อง ให้ใช้ Azure OpenAI / Microsoft Foundry เพื่อใช้งานฟีเจอร์ Responses API ได้ครบถ้วน

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->