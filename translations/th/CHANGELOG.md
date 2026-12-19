# บันทึกการเปลี่ยนแปลง

การเปลี่ยนแปลงที่สำคัญทั้งหมดของ **AI Agents for Beginners** หลักสูตรนี้บันทึกไว้ในไฟล์นี้

## [Released] — 2026-12-07

### เพิ่ม

- **คำแนะนำการลงชื่อเข้าใช้ Azure ด้วยบัญชีส่วนบุคคล** ใน [การตั้งค่าหลักสูตร](./00-course-setup/README.md)ซึ่งครอบคลุมการเลือก tenant การกำหนด tenant ที่ต้องการ (ไม่บังคับ) การเข้าถึงโปรเจกต์ Foundry การตรวจสอบการตั้งค่า และการแก้ไขปัญหาการยืนยันตัวตน
- **ตัวอย่าง Foundry prompt-agent และ Copilot harness ที่เรียกใช้งานได้** ใน Lesson 02 พร้อมคำแนะนำเปรียบเทียบ agent ประเภท prompt, hosted และประเภทอื่นๆ ของ Microsoft
- **dependencies ของ A2A ระยะไกลแบบไม่บังคับ** ใน [Lesson 11](./11-agentic-protocols/README.md)โดยแยกออกจากการติดตั้งหลักของหลักสูตร เนื่องจากโน้ตบุ๊กเวิร์กโฟลว์นี้สาธิตการทำงานร่วมกันภายในโปรเซส
- **แก้ไขตัวอย่างการเดินทางแบบทำงานพร้อมกันใน Lesson 08** เพื่อให้ planner ทำงานได้โดยอิสระ คำตอบที่สตรีมแต่ละรายการมีป้ายระบุ executor ID และคู่มือสอดคล้องกับกราฟ fan-out ในโน้ตบุ๊ก พร้อมอธิบายว่าเมื่อใดควรใช้ dependency แบบลำดับ

### เปลี่ยนแปลง

- **ปรับปรุงภาพรวมหลักสูตรและคำแนะนำการเรียนรู้** ใน README หลักและ [คู่มือการเรียน](./STUDY_GUIDE.md)เพื่อชี้แจงแนวทางของ Foundry, Azure OpenAI โดยตรง และผู้ให้บริการในเครื่อง พร้อมลิงก์ไปยังข้อกำหนดเบื้องต้นของบทเรียน
- **ปรับมาตรฐานการยืนยันตัวตนสำหรับโน้ตบุ๊ก Python Agent Framework ที่ใช้ Foundry** ให้ใช้ข้อมูลรับรอง Azure CLI โดยเลือก tenant เพิ่มเติมได้ พร้อมการตรวจสอบก่อนเริ่มต้นที่นำไปดำเนินการแก้ไขได้ ไม่มีการใส่การตั้งค่า Azure หรือข้อมูลรับรองที่ใช้งานจริง
- **ปรับปรุงการกำหนดเวอร์ชัน dependencies ของ SDK เริ่มต้น** และบันทึก adapter และ SDK ของ A2A ซึ่งเป็นตัวเลือกแยกไว้ใน `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **ย้ายเซิร์ฟเวอร์ MCP ของ Lesson 11 ไปใช้ MCP SDK 2.x `MCPServer` API**, ปรับปรุงไคลเอนต์โดยตรงสำหรับ `streamable_http_client`และแยกชุด dependencies ของ MCP 1.x สำหรับเดโม Chainlit ออกมาต่างหาก ตัวอย่างโปรโตคอลสาธิตความคืบหน้าและการขอข้อมูลเพิ่มเติม โดยไม่ใช้การสุ่มตัวอย่างที่เริ่มจากเซิร์ฟเวอร์หรือการแจ้งเตือนบันทึกเหตุการณ์ที่เลิกใช้แล้ว
- **แก้ไขคำแนะนำการให้สิทธิ์สำหรับ smoke test** ให้ใช้ Foundry Agent Consumer กับ workload identity แทนบทบาท Foundry User ของนักพัฒนา

### การตรวจสอบและข้อจำกัด

- ชุด dependencies ปัจจุบันของ root และ Chainlit ที่แยกไว้แก้ไข dependency ได้สำเร็จด้วย `pip install --dry-run`; ดัชนีแพ็กเกจที่เผยแพร่ยืนยันว่าเวอร์ชัน Agent Framework, Azure และ MCP ที่กำหนดไว้ยังเป็นเวอร์ชันปัจจุบัน
- การทดสอบ MCP event-store ทั้งหกรายการผ่าน การทดสอบการทำงานร่วมกันผ่าน loopback บน MCP SDK 2.3.0 แสดงรายการเครื่องมือ รับคำขอข้อมูลเพิ่มเติม เรียกใช้เครื่องมือเซิร์ฟเวอร์ทั้งสามรายการ และได้รับ callback แจ้งความคืบหน้า กราฟการเดินทางแบบทำงานพร้อมกันยังผ่านการทดสอบบน Agent Framework Core 1.26.0 โดยใช้ agent สำหรับทดสอบในเครื่อง
- การตรวจสอบการทำงานจริงก่อนหน้านี้ครอบคลุมโน้ตบุ๊ก Python Agent Framework หลักสิบรายการ และตัวอย่าง prompt-agent กับ harness ใน Lesson 02 โดยมีการทดสอบการยืนยันตัวตนเฉพาะด้านห้ารายการผ่าน การตรวจสอบนี้เกิดขึ้นก่อนการปรับปรุง dependencies ปัจจุบัน และไม่ได้ยืนยันว่าโน้ตบุ๊กทุกรายการจะผ่านเมื่อใช้เวอร์ชันที่กำหนดไว้ในปัจจุบัน
- แพ็กเกจ A2A ซึ่งเป็นตัวเลือกทั้งสองแพ็กเกจผ่านการตรวจสอบ dependencies และการสร้างไคลเอนต์ในเครื่องแล้ว แต่ยังไม่ได้ทดสอบการทำงานร่วมกันของ A2A ระยะไกล
- ยังไม่ได้ทดสอบการลงชื่อเข้าใช้ด้วยบัญชีส่วนบุคคล การเรียกใช้ Foundry แบบ hosted การรันโน้ตบุ๊กที่เชื่อมต่อ Azure เวิร์กโฟลว์การเชื่อมต่อ Bing ใน Lesson 08 และการปรับใช้ hosted-agent แบบใช้งานจริง ส่วนเวิร์กโฟลว์ของ Lesson 08 ได้ทดสอบโดยใช้ agent สำหรับทดสอบในเครื่อง
- ไม่มีการเพิ่มการตั้งค่าโปรเจกต์หรือข้อมูลรับรองที่ใช้งานจริง และไม่มีการเปลี่ยนแปลงไฟล์แปลภาษา

## [Released] — 2026-12-02

### เพิ่ม

- **ภาพรวมประเภท agent ของ Microsoft** ใน [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): ตารางเปรียบเทียบ declarative agent ของ Microsoft 365 Copilot/custom engine agent และ agent แบบ prompt, voice-based prompt และ hosted ของ Microsoft Foundry; harness ของ Microsoft Copilot (ตัวอย่าง) คำแนะนำเกี่ยวกับ runtime; คู่มือการเลือกและคำถามตรวจสอบความเข้าใจสามข้อ
- **ลิงก์เชื่อมโยงข้ามบทเรียน** จาก [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md), และ [Lesson 16](./16-deploying-scalable-agents/README.md), พร้อมลิงก์ไปยังการออกแบบบริบทและหน่วยความจำใน Lessons 12 และ 13

### เปลี่ยนแปลง

- **คำแนะนำเกี่ยวกับบริการใน Lesson 02** ใช้ Microsoft Foundry Agent Service (เดิมชื่อ Azure AI Agent Service)แล้ว โดยนำข้อความที่เหมารวมว่าทั้งหมดเป็น public preview ออก แยกสแตก V2 ของหลักสูตรออกจากตัวอย่าง SDK ของ thread/และ run แบบเก่า พร้อมลิงก์ไปยังเอกสารปัจจุบัน
- **คำแนะนำการโฮสต์ใน Lesson 16** แยกความแตกต่างระหว่างการเป็นผู้ควบคุม orchestration เองใน hosted agent กับการให้ Foundry จัดการ orchestration ใน prompt agent ไม่แนะนำให้ใช้ตัวอย่าง Microsoft Copilot harness สำหรับเวิร์กโหลดใช้งานจริง
- **การแก้ไขให้สอดคล้องกับแหล่งข้อมูลปัจจุบัน** รวมถึงการแนะนำ Work IQ Dev Tools เป็นแนวทาง pro-code สำหรับสถานการณ์ declarative agent ของ Microsoft 365 ที่รองรับ และตัวเลือกของ Copilot Studio ในการสร้าง agent ที่ขับเคลื่อนด้วย harness จาก agent ที่ใช้ standard harness

### หมายเหตุและข้อจำกัดที่ทราบ

- เวิร์กโฟลว์ declarative ของ Foundry (ตัวอย่าง) เลิกให้บริการเมื่อ **1 ธันวาคม 2026**; ภาพรวมจะแนะนำการควบคุม orchestration แบบอิงโค้ดด้วย Microsoft Agent Framework และแนวทางการย้ายระบบ
- ตรวจสอบแหล่งข้อมูลเมื่อวันที่ **2 ธันวาคม 2026**. ไม่มีการเปลี่ยนแปลงตัวอย่างโค้ด โน้ตบุ๊ก dependencies และ CI ส่วนการแปลและรูปภาพที่แปลแล้วจะให้ Co-op Translator ดำเนินการหลัง merge

## [Released] — 2026-07-14

รุ่นนี้ย้ายหลักสูตรออกจากโมเดลสองรายการที่เพิ่งประกาศเลิกใช้ ย้ายโน้ตบุ๊ก Lesson ที่เหลือไปใช้ API เสถียรของ Microsoft Agent Framework และตรวจสอบโน้ตบุ๊ก Python กับการปรับใช้ Microsoft Foundry ที่ใช้งานจริง

### เปลี่ยนแปลง

- **เลิกใช้โมเดลที่ประกาศเลิกใช้แล้ว (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** ทั้ง `gpt-4.1` และ `gpt-4.1-mini` ต่างก็ถูกประกาศเลิกใช้แล้ว (วันที่ประกาศยุติการให้บริการ **14 ตุลาคม 2026**)แทนที่การอ้างอิงทั้งหมดในหลักสูตร (เอกสาร, `.env.example`โน้ตบุ๊ก Python/และตัวอย่าง .NET) ด้วยโมเดลที่ไม่ถูกประกาศเลิกใช้ `gpt-5-mini`ตัวอย่างการกำหนดเส้นทางโมเดลของ Lesson 16 ยังคงมี/ตัวอย่างเปรียบเทียบขนาดเล็กกับขนาดใหญ่โดยใช้ `gpt-5-nano` (ขนาดเล็ก) และ `gpt-5-mini` (ขนาดใหญ่)ไฟล์ของบุคคลที่สามที่นำมาไว้ในคลัง ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), ข้อความ GitHub Models ในอดีต และ `azure-openai-to-responses` บันทึกความสามารถของ skill ยังคงเดิมโดยตั้งใจ
- **ย้ายโน้ตบุ๊ก handoff ของ Lesson 14 ไปใช้ API เสถียร.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ตอนนี้ใช้ `agent_framework.orchestrations.HandoffBuilder` พร้อมการสตรีมที่ใช้ `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`และ `FoundryChatClient` (โดยแทนที่สัญลักษณ์ก่อนเวอร์ชัน 1.0 ที่ถูกนำออก ได้แก่ `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` สัญลักษณ์).
- **ย้ายโน้ตบุ๊ก human-in-the-loop ของ Lesson 14 ไปใช้ API เสถียร.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) ตอนนี้หยุดรอผ่าน `ctx.request_info(...)` + `@response_handler` (แทนที่ `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)และสร้างด้วย `WorkflowBuilder(start_executor=..., output_executors=[...])`ส่งผลลัพธ์แบบมีโครงสร้างผ่าน `default_options={"response_format": ...}`และใช้คำตอบที่กำหนดไว้ล่วงหน้าเพื่อให้โน้ตบุ๊กทำงานได้โดยไม่ต้องมีผู้ควบคุม (โดยไม่ต้องรอการตอบกลับ `input()`).
- **การกำหนดค่าสภาพแวดล้อม** ([.env.example](../../.env.example))เปลี่ยนชื่อการปรับใช้โมเดลเป็น `gpt-5-mini`เพิ่ม `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (การกำหนดเส้นทางของ Lesson 16) และรายการที่ก่อนหน้านี้ขาดหายไปสำหรับ `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (การใช้เบราว์เซอร์ใน Lesson 15).
- **Dependencies** ([requirements.txt](../../requirements.txt))กำหนดเวอร์ชันของ `agent-framework`, `agent-framework-foundry`และ `agent-framework-openai` เป็น `~=1.10.0` เพื่อให้ได้ชุดเวอร์ชันที่สอดคล้องกันและผ่านการตรวจสอบ (1.11.0 มาพร้อมการเปลี่ยนแปลงที่ยังอยู่ในขั้นทดลองและทำให้ส่วนที่บทเรียนเหล่านี้ใช้เกิดการเปลี่ยนแปลงที่เข้ากันไม่ได้).

### หมายเหตุและข้อจำกัดที่ทราบ

- **ตรวจสอบกับ Microsoft Foundry ที่ใช้งานจริงแล้ว.** โน้ตบุ๊ก Python ถูกรันแบบ headless ด้วย `nbconvert` กับโปรเจกต์ Microsoft Foundry โดยใช้ `gpt-5-mini` (และ `gpt-5-nano` สำหรับการกำหนดเส้นทางใน Lesson 16)ปรับใช้โมเดลที่เทียบเท่ากันและไม่ถูกประกาศเลิกใช้ในโปรเจกต์ของคุณเอง โน้ตบุ๊กจะอ่านชื่อการปรับใช้จาก `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **บางบทเรียนยังต้องใช้ทรัพยากรเพิ่มเติม.** Lesson 05 ต้องใช้ Azure AI Search; เวิร์กโฟลว์ Bing-grounding ของ Lesson 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) ต้องใช้การเชื่อมต่อ Bing และเครื่องมือ hosted ของ Microsoft Foundry Agent Service; ส่วน Lesson 13 (Cognee) และ Lesson 17 (Foundry Local) ต้องใช้ runtime ของตนเอง

## [Released] — 2026-07-13

รุ่นนี้เพิ่มบทเรียนใหม่สองบทเพื่อให้เส้นทางการปรับใช้สมบูรณ์ — ขยายขนาด agent ไปยัง Microsoft Foundry และย่อขนาดลงมาเหลือเวิร์กสเตชันเดียว — พร้อม pipeline สำหรับ smoke test การนำทางหลักสูตรที่ปรับปรุงใหม่ ทักษะใหม่สำหรับผู้เรียน และการปรับแบรนด์

### เพิ่ม

- **Lesson 16 — การปรับใช้ Agent ที่ปรับขนาดได้ด้วย Microsoft Foundry.** บทเรียนใหม่ [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) และโน้ตบุ๊กที่เรียกใช้งานได้ [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) สำหรับสร้าง agent ฝ่ายสนับสนุนลูกค้าสำหรับใช้งานจริง (เครื่องมือ, RAG, หน่วยความจำ, การกำหนดเส้นทางโมเดล, การแคชคำตอบ, การอนุมัติโดยมนุษย์, ด่านประเมินผล และการติดตามด้วย OpenTelemetry)พร้อมไดอะแกรม Mermaid สำหรับ/การปรับใช้/และ runtime แบบทดสอบตรวจสอบความเข้าใจ งานที่มอบหมาย และโจทย์ท้าทาย
- **Lesson 17 — สร้าง AI Agent ในเครื่องด้วย Foundry Local และ Qwen.** บทเรียนใหม่ [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) และโน้ตบุ๊ก [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) สำหรับสร้างผู้ช่วยด้านวิศวกรรมที่ทำงานบนอุปกรณ์ทั้งหมด (การเรียกใช้ฟังก์ชันของ Qwen ผ่าน Foundry Local เครื่องมือไฟล์แบบ sandboxed, RAG ในเครื่องด้วย Chroma และ MCP ในเครื่องซึ่งเป็นตัวเลือก)พร้อมไดอะแกรมที่ทำงานในเครื่องเท่านั้นสำหรับ / RAG ในเครื่อง / และการเรียกใช้เครื่องมือ
- **Pipeline สำหรับ smoke test.** ใหม่ [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) เวิร์กโฟลว์ [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) พร้อมแค็ตตาล็อกแยกตามบทเรียนภายใต้ [tests/](./tests/README.md) สำหรับ agent ที่ปรับใช้ได้ใน Lessons 01, 04, 05 และ 16 พร้อม README ดัชนีที่ระบุว่าแต่ละแค็ตตาล็อกเชื่อมโยงกับบทเรียนและชื่อ hosted-agent ใด โดย Lesson 16 เพิ่มหัวข้อ "การตรวจสอบ Agent ที่ปรับใช้แล้วด้วย Smoke Test"; Lessons 01/04/และ 05 เพิ่มลิงก์ไปยัง smoke test ซึ่งเป็นตัวเลือก
- **ทักษะสำหรับผู้เรียน.** Agent Skills ใหม่ภายใต้ `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (เพื่อรวบรวมคำแนะนำของ Lesson 16 และ 17)และ [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (สำหรับวิธีตรวจสอบตัวอย่างโน้ตบุ๊กกับ Microsoft Foundry ที่ใช้งานจริง / การตั้งค่า Azure OpenAI).
- **ตัวรันสำหรับตรวจสอบโน้ตบุ๊ก.** ใหม่ [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) ซึ่งรันโน้ตบุ๊ก Python ทุกเล่มแบบ headless ด้วย `nbconvert` และแสดงตาราง PASS/และ FAIL (พร้อม `results.json`)โดยตรวจหา root ของ repo และ Python โดยอัตโนมัติ ไม่นำโน้ตบุ๊กที่ไม่ใช่ของหลักสูตรมารวม (`.venv`, `site-packages`, `translations`ไฟล์ทรัพยากรเทมเพลตของ skill) และ `.NET` โน้ตบุ๊กตามค่าเริ่มต้น และรองรับ `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`และ `-Python`.
- **การนำทางหลักสูตร.** เพิ่มลิงก์บทเรียนก่อนหน้า/และบทเรียนถัดไปสำหรับ Lessons 11–15 (ซึ่งก่อนหน้านี้ไม่มี) เพื่อให้เชื่อมโยงหลักสูตรทั้งหมดตั้งแต่ 00 → 18 ได้ทั้งสองทิศทาง
- **ภาพขนาดย่อใหม่.** ภาพขนาดย่อของบทเรียนสำหรับ Lessons 16 และ 17 พร้อมภาพโซเชียลของ repository ที่ปรับปรุงใหม่ [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (ซึ่งตอนนี้โปรโมตบทเรียนใหม่ทั้งสองบทและ `aka.ms/ai-agents-beginners` URL).
- **Dependencies** ([requirements.txt](../../requirements.txt))เพิ่ม `foundry-local-sdk` และ `chromadb` สำหรับ Lesson 17

### เปลี่ยนแปลง

- **หลัก [README.md](./README.md)** ตารางบทเรียน: ตอนนี้ Lessons 16 และ 17 ลิงก์ไปยังเนื้อหาของบทเรียนแล้ว (ก่อนหน้านี้ระบุว่า "เร็วๆ นี้"); อัปเดตภาพ repository เป็น `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: เพิ่ม Lessons 16 และ 17 ลงในคู่มือแยกตามบทเรียนและเส้นทางการเรียนรู้ พร้อมเพิ่มหัวข้อ "การตรวจสอบ Agent ที่ปรับใช้แล้วด้วย Smoke Test"
- **[AGENTS.md](./AGENTS.md)**: อัปเดตจำนวนบทเรียน/คำอธิบาย (00–18)เพิ่มหัวข้อการตรวจสอบด้วย smoke test และเพิ่ม Lesson 16/ตัวอย่างการตั้งชื่อสำหรับตัวอย่างของ Lesson 17
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: ""Previous Lesson" ตอนนี้ชี้ไปยัง Lesson 17 (เดิมชี้ไปยัง Lesson 15)จึงทำให้ลำดับบทเรียนเชื่อมต่อกันครบถ้วน
- **ปรับการอ้างอิงโมเดลให้เป็นมาตรฐานโดยใช้โมเดลที่ยังไม่เลิกใช้งาน.** แทนที่การอ้างอิงทั้งหมด `gpt-4o` / `gpt-4o-mini` ทั่วทั้งหลักสูตร (เอกสาร `.env.example`โน้ตบุ๊ก Python/และตัวอย่าง .NET) ด้วย `gpt-4.1-mini` — `gpt-4o` (ทุกรุ่น) จะเลิกใช้งานในปี 2026 ตัวอย่างการกำหนดเส้นทางโมเดลในบทเรียนที่ 16 ยังคงเปรียบเทียบ/รุ่นใหญ่โดยใช้ `gpt-4.1-mini` (รุ่นเล็ก) และ `gpt-4.1` (รุ่นใหญ่)ขณะนี้โน้ตบุ๊ก Python จะเลือกโมเดลจากตัวแปรสภาพแวดล้อม (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) แทนการกำหนดชื่อโมเดลไว้ตายตัว

### หมายเหตุและข้อจำกัดที่ทราบ

- **ทดสอบการให้สิทธิ์.** กำหนดค่า secrets ของ Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) และกำหนด workload identity ให้มีบทบาท **Foundry Agent Consumer** กับเอเจนต์เป้าหมายแต่ละตัว หรือกำหนดในระดับโปรเจกต์เมื่อต้องทดสอบหลายเอเจนต์ ตัวตนของเวิร์กโฟลว์ไม่จำเป็นต้องมีบทบาท **Foundry User** ของนักพัฒนา ดู [การทดสอบ/README.md](./tests/README.md).
- **บทเรียนที่ 17 ใช้งานได้เฉพาะในเครื่อง.** ไม่มี endpoint ของ Foundry Responses ดังนั้นจึงใช้การทดสอบนี้ไม่ได้ ให้ตรวจสอบโดยเรียกใช้โน้ตบุ๊กบนเวิร์กสเตชันของคุณ

## [Released] — 2026-07-06

รุ่นเผยแพร่นี้ปรับหลักสูตรให้ย้ายมาใช้ **Azure OpenAI Responses API**, ปรับชื่อผลิตภัณฑ์ให้เป็นมาตรฐานตาม **Microsoft Foundry** และ **Microsoft Agent Framework (MAF)**, เลิกใช้ GitHub Models อัปเดตเวอร์ชัน SDK และเพิ่มเนื้อหาใหม่เกี่ยวกับโมเดลในเครื่องและการโฮสต์เฟรมเวิร์กอื่นบน Foundry

### เพิ่ม

- **ทักษะการย้ายระบบ** — ติดตั้ง [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (จาก [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) ไว้ใน `.agents/skills/`รวมถึงเอกสารอ้างอิงและสคริปต์สแกนเนอร์
- **Foundry Local (เรียกใช้โมเดลบนอุปกรณ์)** — เพิ่มส่วนใหม่ “ผู้ให้บริการทางเลือก: Foundry Local” ใน [00-course-setup/README.md](./00-course-setup/README.md) ครอบคลุมการติดตั้ง (`winget` / `brew`), `foundry model run`และ `foundry-local-sdk`รวมถึงการเชื่อมต่อ `FoundryLocalManager` กับ Microsoft Agent Framework ผ่าน `OpenAIChatClient`.
- **การโฮสต์เอเจนต์ LangChain / และ LangGraph บน Microsoft Foundry** — เพิ่มส่วนใหม่ใน [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) พร้อมตัวอย่างที่เรียกใช้ได้ [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) โดยใช้ `langchain-azure-ai[hosting]` และ `ResponsesHostServer` (โปรโตคอล `/responses` ตาม)อ้างอิงจาก [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — เพิ่มส่วนใหม่ “ตัวอย่างในโลกจริง: Microsoft Project Opal” ใน [15-browser-use/README.md](./15-browser-use/README.md) อธิบาย Opal ในฐานะเอเจนต์สำหรับใช้งานคอมพิวเตอร์ในองค์กร และเชื่อมโยงกับแนวคิดในหลักสูตร (การมีมนุษย์ร่วมตรวจสอบ ความไว้วางใจ/ความปลอดภัย การวางแผน และ Skills).
- **ตัวอย่าง Python เพิ่มเติมสำหรับบทเรียนที่ 02** — เพิ่ม [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (ดูหัวข้อ “เปลี่ยนแปลงแล้ว” — ย้ายมาจากโน้ตบุ๊ก Semantic Kernel เดิม) และเพิ่มลิงก์ไว้ใน README ของบทเรียน
- **โมเดลและผู้ให้บริการ** เพิ่มส่วนนี้ใน [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### เปลี่ยนแปลงแล้ว

- **Chat Completions → Responses API (Python).** ตัวอย่างที่เรียกใช้โมเดลโดยตรงย้ายจาก Chat Completions มาใช้ Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)โดยใช้ `OpenAI` ไคลเอนต์กับ Azure OpenAI `/openai/v1/` endpoint (โดยไม่มี `api_version`)ตัวอย่างที่ได้รับผลกระทบ ได้แก่:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — คู่มือแนะนำการเรียกใช้ฟังก์ชันฉบับเต็ม (สคีมาของเครื่องมือปรับเป็นรูปแบบ Responses และผลลัพธ์ของเครื่องมือส่งกลับเป็น `function_call_output`, `max_output_tokens`และอื่น ๆ).
- **GitHub Models → Azure OpenAI.** GitHub Models เลิกใช้งานแล้ว (โดยจะเลิกให้บริการใน **กรกฎาคม 2026**) และไม่รองรับ Responses API เส้นทางโค้ดทั้งหมดที่ใช้ GitHub Models เปลี่ยนไปใช้ Azure OpenAI / และ Microsoft Foundry ในตัวอย่าง Python และ .NET:
  - Python: โน้ตบุ๊กเวิร์กโฟลว์บทเรียนที่ 08 (`01`–`03`)และบทเรียนที่ 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` พร้อม `.md` เอกสารประกอบ และโน้ตบุ๊กเวิร์กโฟลว์ dotNET ของบทเรียนที่ 08/`.md` (`01`–`03`) ขณะนี้ใช้ `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` ร่วมกับ `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** เดิม `02-semantic-kernel.ipynb` ได้รับการเขียนใหม่ให้ใช้ Microsoft Agent Framework กับ Azure OpenAI (Responses API) และเปลี่ยนชื่อเป็น `02-python-agent-framework-azure-openai.ipynb`.
- **ปรับให้เป็นมาตรฐานโดยใช้ `FoundryChatClient` + `as_agent`.** โค้ดใน README และโน้ตบุ๊กที่อ้างอิงถึง `AzureAIProjectAgentProvider` ให้เป็นรูปแบบมาตรฐานตามแนวทางในบทเรียนที่ 01 และตัวอย่างของเฟรมเวิร์กเอง: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` โดยใช้ `provider.as_agent(...)`อัปเดตทั่วทั้ง README และโน้ตบุ๊กของบทเรียนที่ 02–14 (เช่น หน่วยความจำในบทเรียนที่ 13 และโน้ตบุ๊กทั้งหมดของบทเรียนที่ 14 `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **ชื่อผลิตภัณฑ์.** เปลี่ยนชื่อในเนื้อหาภาษาอังกฤษทั้งหมด:
  - “Azure AI Foundry” / “Azure AI Studio” → **Microsoft Foundry**
  - “Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (คงเดิม: “Azure OpenAI”, “Azure AI Search”, “Azure AI Inference” และชื่อตัวแปรสภาพแวดล้อม)
- **การพึ่งพาแพ็กเกจ** ([requirements.txt](../../requirements.txt)):
  - กำหนดเวอร์ชัน `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - กำหนดเวอร์ชัน `openai>=1.108.1` (ขั้นต่ำสำหรับ Responses API).
  - นำออก `azure-ai-inference` (ใช้เฉพาะกับตัวอย่าง GitHub Models ที่ย้ายระบบแล้วเท่านั้น).
- **การกำหนดค่าสภาพแวดล้อม** ([.env.example](../../.env.example)): นำตัวแปรของ GitHub Models ออก (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)เพิ่ม `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`และตัวเลือก `AZURE_OPENAI_API_KEY`ปรับชื่อให้เป็น Microsoft Foundry
- **เอกสาร** — อัปเดต [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)และ [STUDY_GUIDE.md](./STUDY_GUIDE.md) เพื่อให้สอดคล้องกับรายการข้างต้น (ตัวแปรสภาพแวดล้อมสำหรับการตั้งค่า ข้อมูลโค้ดสำหรับการตรวจสอบ คำแนะนำผู้ให้บริการ และการตั้งชื่อ).

### นำออก

- ขั้นตอนเริ่มต้นใช้งาน GitHub Models และตัวแปรสภาพแวดล้อมจากเอกสารการตั้งค่า (ซึ่งถูกแทนที่ด้วย Azure OpenAI / และ Microsoft Foundry).

### ความปลอดภัย / ความเป็นส่วนตัว (การล้างข้อมูลที่เปิดเผยต่อสาธารณะ)

- ล้างผลลัพธ์การเรียกใช้ในโน้ตบุ๊ก Jupyter ที่เปิดเผย **ID การสมัครใช้งาน Azure จริง**, ชื่อกลุ่มทรัพยากร / ชื่อทรัพยากรและ ID การเชื่อมต่อ Bing รวมถึง **เส้นทางไฟล์ในเครื่องและชื่อผู้ใช้ของนักพัฒนา**, ใน:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- ตรวจสอบแล้วว่าไม่มีคีย์ API โทเค็น ID การสมัครใช้งาน หรือเส้นทางส่วนบุคคลเหลืออยู่ในเนื้อหาภาษาอังกฤษที่ติดตามอยู่ (โดย `GITHUB_TOKEN` รายการอ้างอิงที่ยังคงอยู่คือโทเค็น GitHub Actions ในเวิร์กโฟลว์และ PAT ของเซิร์ฟเวอร์ GitHub MCP ในการตั้งค่าบทเรียนที่ 11 ซึ่งทั้งสองรายการเป็นสิ่งที่ถูกต้องและไม่เกี่ยวข้องกับ GitHub Models).

### หมายเหตุและข้อจำกัดที่ทราบ

- **ไม่ได้เรียกใช้/หรือคอมไพล์.** ตัวอย่างเหล่านี้จัดทำขึ้นเพื่อการเรียนรู้และปรับปรุงให้ถูกต้องตาม API/และการตั้งชื่อเท่านั้น ไม่ได้เรียกใช้กับทรัพยากร Azure จริง และไม่ได้คอมไพล์ตัวอย่าง .NET ในสภาพแวดล้อมนี้ โปรดตรวจสอบกับการติดตั้งใช้งาน Microsoft Foundry / หรือ Azure OpenAI ของคุณเอง
- **การติดตั้งใช้งานโมเดลต้องรองรับ Responses API.** ใช้การติดตั้งใช้งาน เช่น `gpt-4.1-mini`, `gpt-4.1`หรือ `gpt-5.x` โมเดล รุ่นเก่ารองรับฟังก์ชันหลักของ Responses แต่ไม่รองรับทุกฟีเจอร์
- **เวอร์ชันของ agent framework.** ตัวอย่างกำหนดเป้าหมายไปยัง MAF เวอร์ชันล่าสุด (`>=1.10.0`)การเรียกสร้างเอเจนต์ตามรูปแบบมาตรฐานคือ `client.as_agent(...)`ตรวจสอบ API กับเอกสารที่เผยแพร่ของเฟรมเวิร์กและบิลด์ที่ติดตั้งแล้ว หากกำหนดเวอร์ชันอื่นไว้ ให้ตรวจสอบว่ามีเมธอดที่ต้องการหรือไม่ (`as_agent` เทียบกับ `create_agent`).
- **โน้ตบุ๊กเวิร์กโฟลว์ 04 ของบทเรียนที่ 08** ยังคงใช้ `AzureAIAgentClient` (โดยตั้งใจ `agent-framework-azure-ai`) เนื่องจากใช้เครื่องมือที่โฮสต์โดย Microsoft Foundry Agent Service (เช่น Bing grounding และ code interpreter)และใช้ Responses อยู่แล้ว
- **.การติดตั้งใช้งานเริ่มต้นของ .NET.** ตัวอย่างเวิร์กโฟลว์ dotNET สองรายการในบทเรียนที่ 08 ซึ่งเคยกำหนดโมเดลเฉพาะไว้ตายตัว ตอนนี้จะตั้งค่าเริ่มต้นเป็น `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)หากตัวอย่างใช้ข้อมูลนำเข้าแบบหลายโมดัล/สำหรับภาพ ให้ตั้งค่า `AZURE_OPENAI_DEPLOYMENT` เป็นโมเดลที่เหมาะสม
- **Foundry Local** มี endpoint ที่เข้ากันได้กับ OpenAI **Chat Completions** และออกแบบมาสำหรับการพัฒนาในเครื่อง หากต้องการใช้ฟีเจอร์ทั้งหมดของ Responses API ให้ใช้ Azure OpenAI / และ Microsoft Foundry

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->