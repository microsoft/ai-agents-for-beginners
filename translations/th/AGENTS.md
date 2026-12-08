# AGENTS.md

## ภาพรวมโครงการ

ที่เก็บนี้มี “AI Agents for Beginners” ซึ่งเป็นหลักสูตรการศึกษาที่ครอบคลุมทุกสิ่งที่จำเป็นสำหรับการสร้าง AI Agent หลักสูตรประกอบด้วยบทเรียน 18 บท (หมายเลข 00-18) ครอบคลุมพื้นฐาน รูปแบบการออกแบบ เฟรมเวิร์ก การนำขึ้นใช้งานจริง เอเจนต์ภายในเครื่อง/บนอุปกรณ์ และความปลอดภัยของ AI agent

**เทคโนโลยีหลัก:**
- Python 3.12 ขึ้นไป
- Jupyter Notebook สำหรับการเรียนรู้แบบโต้ตอบ
- เฟรมเวิร์ก AI: Microsoft Agent Framework (MAF)
- แพลตฟอร์มคลาวด์: Microsoft Foundry และ Microsoft Foundry Agent Service

**สถาปัตยกรรม:**
- โครงสร้างตามบทเรียน (ไดเรกทอรี 00-18)
- แต่ละบทเรียนประกอบด้วย: เอกสาร README ตัวอย่างโค้ด (Jupyter Notebook)และรูปภาพ
- รองรับหลายภาษาผ่านระบบแปลภาษาอัตโนมัติ
- Notebook ของ Python ในบทเรียนต่าง ๆ ซึ่งส่วนใหญ่ใช้ Microsoft Agent Framework สำหรับตัวอย่างคลาวด์ โดยมีข้อยกเว้นสำหรับผู้ให้บริการและรันไทม์ภายในเครื่องบางรายการ

## คำสั่งการตั้งค่า

### ข้อกำหนดเบื้องต้น
- Python 3.12 ขึ้นไป
- การสมัครใช้งาน Azure (สำหรับ Microsoft Foundry)
- ติดตั้งและยืนยันตัวตน Azure CLI แล้ว (`az login`)

### การตั้งค่าเริ่มต้น

1. **โคลนหรือแยกที่เก็บนี้:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **สร้างและเปิดใช้งานสภาพแวดล้อมเสมือนของ Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **ติดตั้งการพึ่งพา:**
   ```bash
   pip install -r requirements.txt
   ```

4. **ตั้งค่าตัวแปรสภาพแวดล้อม:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### ตัวแปรสภาพแวดล้อมที่จำเป็น

สำหรับ **Microsoft Foundry** (จำเป็น):
- `AZURE_AI_PROJECT_ENDPOINT` - ปลายทางโครงการ Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - ชื่อการปรับใช้โมเดล (เช่น gpt-5-mini)

สำหรับ **การผสานการค้นหาแบบไม่บังคับในบทเรียน 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) ปลายทางบริการ
- `AZURE_SEARCH_API_KEY` - คีย์สำหรับคิวรีดัชนีที่มีอยู่ Notebook ของ Python ในบทเรียน 05 ใช้ข้อมูลในหน่วยความจำ

การยืนยันตัวตน: เรียกใช้ `az login` ก่อนเรียกใช้ Notebook (ใช้ `AzureCliCredential`).

## เวิร์กโฟลว์การพัฒนา

### การเรียกใช้ Jupyter Notebook

แต่ละบทเรียนมี Jupyter Notebook หลายรายการสำหรับเฟรมเวิร์กที่แตกต่างกัน:

1. **เริ่ม Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **ไปยังไดเรกทอรีของบทเรียน** (เช่น `01-intro-to-ai-agents/code_samples/`)

3. **เปิดและเรียกใช้ Notebook:**
   - `*-python-agent-framework.ipynb` - ใช้ Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - ใช้ Microsoft Agent Framework (.NET)

### การทำงานกับ Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- ต้องมีการสมัครใช้งาน Azure
- ใช้ `FoundryChatClient` สำหรับ Responses API ของโครงการ; `as_agent()` สร้าง agent ที่ทำงานในโพรเซส ไม่ใช่ทรัพยากรในพอร์ทัล
- พร้อมใช้งานจริง พร้อมระบบสังเกตการณ์ในตัว
- รูปแบบไฟล์: `*-python-agent-framework.ipynb`

## คำแนะนำในการทดสอบ

นี่คือที่เก็บเพื่อการศึกษา ซึ่งมีโค้ดตัวอย่างแทนที่จะเป็นโค้ดสำหรับใช้งานจริงที่มีการทดสอบอัตโนมัติ วิธีตรวจสอบการตั้งค่าและการเปลี่ยนแปลงของคุณมีดังนี้:

### การทดสอบด้วยตนเอง

1. **ทดสอบสภาพแวดล้อม Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **ทดสอบการเรียกใช้ Notebook:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **ตรวจสอบตัวแปรสภาพแวดล้อม:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### การเรียกใช้ Notebook แต่ละรายการ

เปิด Notebook ใน Jupyter แล้วเรียกใช้เซลล์ตามลำดับ แต่ละ Notebook ทำงานได้ด้วยตัวเองและประกอบด้วย:
- คำสั่งนำเข้า
- การโหลดการกำหนดค่า
- ตัวอย่างการใช้งาน agent
- ผลลัพธ์ที่คาดหวังในเซลล์ Markdown

### การทดสอบเบื้องต้นของ Agent ที่นำไปใช้งาน

สำหรับบทเรียนที่นำ agent ไปใช้งานเป็น agent ที่โฮสต์บน Microsoft Foundry (01, 04, 05, 16)ที่เก็บนี้มีแค็ตตาล็อกการทดสอบเบื้องต้นอยู่ใน `tests/` ซึ่งเรียกใช้โดยเวิร์กโฟลว์ `.github/workflows/smoke-test.yml` ผ่านแอ็กชัน [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) นี่คือการตรวจสอบแบบเบื้องต้นหลังนำไปใช้งาน (ว่า agent เข้าถึงได้และทำตามข้อกำหนดพื้นฐานของพรอมป์ต์หรือไม่)ซึ่งทำงานเสริมกับไปป์ไลน์การประเมินในบทเรียน 10 และ 16 ดูที่ [tests/README.md](./tests/README.md) สำหรับการจับคู่แค็ตตาล็อกกับบทเรียนและ agent บทเรียน 17 ทำงานในเครื่องด้วย Foundry Local และไม่มีปลายทางที่โฮสต์ไว้ จึงตรวจสอบได้โดยเรียกใช้ Notebook โดยตรง

## รูปแบบโค้ด

### แนวทางการเขียน Python

- **เวอร์ชัน Python**: 3.12+
- **รูปแบบโค้ด**: ปฏิบัติตามแนวทางมาตรฐาน Python PEP 8
- **Notebook**: ใช้เซลล์ Markdown ที่ชัดเจนเพื่ออธิบายแนวคิด
- **คำสั่งนำเข้า**: จัดกลุ่มตามไลบรารีมาตรฐาน ไลบรารีจากภายนอก และการนำเข้าภายในเครื่อง

### แนวทางการเขียน Jupyter Notebook

- ใส่เซลล์ Markdown ที่อธิบายเนื้อหาก่อนเซลล์โค้ด
- เพิ่มตัวอย่างผลลัพธ์ใน Notebook เพื่อใช้อ้างอิง
- ใช้ชื่อตัวแปรที่ชัดเจนและสอดคล้องกับแนวคิดของบทเรียน
- เรียงลำดับการเรียกใช้ Notebook ให้เป็นเส้นตรง (เซลล์ 1 → 2 → 3...)

### การจัดระเบียบไฟล์

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## การสร้างและการนำไปใช้งาน

### การสร้างเอกสาร

ที่เก็บนี้ใช้ Markdown สำหรับเอกสารประกอบ:
- ไฟล์ README.md ในแต่ละโฟลเดอร์บทเรียน
- README.md หลักที่รูทของที่เก็บ
- ระบบแปลภาษาอัตโนมัติผ่าน GitHub Actions

### CI/ไปป์ไลน์ CD

อยู่ใน `.github/workflows/`:

1. **co-op-translator.yml** - แปลเป็นภาษาต่าง ๆ มากกว่า 50 ภาษาโดยอัตโนมัติ
2. **welcome-issue.yml** - ต้อนรับผู้สร้าง issue รายใหม่
3. **welcome-pr.yml** - ต้อนรับผู้ร่วมส่ง pull request รายใหม่

### การนำไปใช้งาน

นี่คือที่เก็บเพื่อการศึกษา จึงไม่มีกระบวนการนำไปใช้งาน ผู้ใช้สามารถ:
1. แยกหรือโคลนที่เก็บนี้
2. เรียกใช้ Notebook ในเครื่องหรือใน GitHub Codespaces
3. เรียนรู้ด้วยการแก้ไขและทดลองตัวอย่าง

## แนวทางสำหรับ Pull Request

### ก่อนส่ง

1. **ทดสอบการเปลี่ยนแปลงของคุณ:**
   - เรียกใช้ Notebook ที่ได้รับผลกระทบให้ครบถ้วน
   - ตรวจสอบว่าเซลล์ทั้งหมดทำงานได้โดยไม่มีข้อผิดพลาด
   - ตรวจสอบว่าผลลัพธ์เหมาะสม

2. **การอัปเดตเอกสาร:**
   - อัปเดต README.md หากเพิ่มแนวคิดใหม่
   - เพิ่มความคิดเห็นใน Notebook สำหรับโค้ดที่ซับซ้อน
   - ตรวจสอบว่าเซลล์ Markdown อธิบายจุดประสงค์

3. **การเปลี่ยนแปลงไฟล์:**
   - หลีกเลี่ยงการคอมมิตไฟล์ `.env` ไฟล์ (ให้ใช้ `.env.example`)
   - อย่าคอมมิต `venv/` หรือ `__pycache__/` ไดเรกทอรี
   - เก็บผลลัพธ์ของ Notebook ไว้เมื่อช่วยสาธิตแนวคิด
   - ลบไฟล์ชั่วคราวและ Notebook สำรอง (`*-backup.ipynb`)

### รูปแบบชื่อ PR

ใช้ชื่อที่สื่อความหมายชัดเจน:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### การตรวจสอบที่จำเป็น

- Notebook ควรทำงานได้โดยไม่มีข้อผิดพลาด
- ไฟล์ README ควรชัดเจนและถูกต้อง
- ปฏิบัติตามรูปแบบโค้ดที่มีอยู่ในที่เก็บ
- รักษาความสอดคล้องกับบทเรียนอื่น ๆ

## หมายเหตุเพิ่มเติม

### ข้อผิดพลาดที่พบบ่อย

1. **เวอร์ชัน Python ไม่ตรงกัน:**
   - ตรวจสอบว่าใช้ Python 3.12 ขึ้นไป
   - แพ็กเกจบางรายการอาจใช้กับเวอร์ชันเก่าไม่ได้
   - ใช้ `python3 -m venv` เพื่อระบุเวอร์ชัน Python อย่างชัดเจน

2. **ตัวแปรสภาพแวดล้อม:**
   - สร้าง `.env` จาก `.env.example`
   - อย่าคอมมิต `.env` ไฟล์ (ไฟล์นี้อยู่ใน `.gitignore`)
   - ลงชื่อเข้าใช้ด้วย `az login` เพื่อยืนยันตัวตน Entra ID โดยไม่ใช้คีย์

3. **แพ็กเกจขัดแย้งกัน:**
   - ใช้สภาพแวดล้อมเสมือนใหม่
   - ติดตั้งจาก `requirements.txt` แทนการติดตั้งแพ็กเกจทีละรายการ
   - Notebook บางรายการอาจต้องใช้แพ็กเกจเพิ่มเติมตามที่ระบุในเซลล์ Markdown

4. **บริการ Azure:**
   - บริการ Azure AI ต้องมีการสมัครใช้งานที่ยังใช้งานอยู่
   - ฟีเจอร์บางอย่างมีให้บริการเฉพาะบางภูมิภาค
   - ตรวจสอบว่าการปรับใช้โมเดล Azure OpenAI รองรับ Responses API

### เส้นทางการเรียนรู้

ลำดับการเรียนบทเรียนที่แนะนำ:
1. **00-course-setup** - เริ่มที่นี่เพื่อตั้งค่าสภาพแวดล้อม
2. **01-intro-to-ai-agents** - ทำความเข้าใจพื้นฐานของ AI agent
3. **02-explore-agentic-frameworks** - เรียนรู้เกี่ยวกับเฟรมเวิร์กต่าง ๆ
4. **03-agentic-design-patterns** - รูปแบบการออกแบบหลัก
5. เรียนบทเรียนที่มีหมายเลขเรียงตามลำดับต่อไป

### การเลือกเฟรมเวิร์ก

เลือกเฟรมเวิร์กและรันไทม์ตามเป้าหมายของคุณ:
- **ตัวอย่าง Python บนคลาวด์ส่วนใหญ่**: Microsoft Agent Framework (MAF) ร่วมกับ `FoundryChatClient`; `as_agent()` จะสร้าง agent ที่ทำงานในโพรเซส
- **ข้อยกเว้น**: ตัวอย่างบางรายการเรียกใช้ Azure OpenAI โดยตรง และบทเรียน 17 ใช้ Foundry Local โปรดดูข้อกำหนดเบื้องต้นใน README ของบทเรียนนั้น
- **agent พรอมป์ต์ฝั่งเซิร์ฟเวอร์** ต้องเรียกใช้การสร้างเวอร์ชัน agent อย่างชัดเจน การโฮสต์โค้ดเฟรมเวิร์กเป็นขั้นตอนการนำไปใช้งานแยกต่างหาก ดูบทเรียน 02 และ 16

### ขอความช่วยเหลือ

- เข้าร่วม [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- ดูคำแนะนำเฉพาะในไฟล์ README ของแต่ละบทเรียน
- ดู [README.md](./README.md) หลักสำหรับภาพรวมหลักสูตร
- ดูที่ [การตั้งค่าหลักสูตร](./00-course-setup/README.md) สำหรับคำแนะนำการตั้งค่าโดยละเอียด

### การมีส่วนร่วม

นี่คือโครงการเพื่อการศึกษาแบบเปิด ยินดีรับการมีส่วนร่วม:
- ปรับปรุงตัวอย่างโค้ด
- แก้คำผิดหรือข้อผิดพลาด
- เพิ่มความคิดเห็นเพื่ออธิบายให้ชัดเจนขึ้น
- เสนอหัวข้อบทเรียนใหม่
- แปลเป็นภาษาอื่นเพิ่มเติม

ดูที่ [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) สำหรับสิ่งที่ต้องการในขณะนี้

## บริบทเฉพาะของโครงการ

### การรองรับหลายภาษา

ที่เก็บนี้ใช้ระบบแปลภาษาอัตโนมัติ:
- รองรับมากกว่า 50 ภาษา
- คำแปลอยู่ในไดเรกทอรี `/translations/<lang-code>/` ไดเรกทอรี
- เวิร์กโฟลว์ GitHub Actions จัดการการอัปเดตคำแปล
- ไฟล์ต้นฉบับภาษาอังกฤษอยู่ที่รูทของที่เก็บ

### โครงสร้างบทเรียน

แต่ละบทเรียนมีรูปแบบที่สอดคล้องกัน:
1. ภาพขนาดย่อของวิดีโอพร้อมลิงก์
2. เนื้อหาบทเรียนในรูปแบบข้อความ (README.md)
3. ตัวอย่างโค้ดในหลายเฟรมเวิร์ก
4. วัตถุประสงค์การเรียนรู้และข้อกำหนดเบื้องต้น
5. ลิงก์ไปยังแหล่งข้อมูลการเรียนรู้เพิ่มเติม

### การตั้งชื่อตัวอย่างโค้ด

รูปแบบ: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - บทเรียน 1, MAF Python
- `14-sequential.ipynb` - บทเรียน 14, รูปแบบขั้นสูงของ MAF
- `16-python-agent-framework.ipynb` - บทเรียน 16, agent ฝ่ายบริการลูกค้าสำหรับใช้งานจริง
- `17-local-agent-foundry-local.ipynb` - บทเรียน 17, agent ภายในเครื่องที่ใช้ Foundry Local + Qwen

### ไดเรกทอรีพิเศษ

- `translated_images/` - รูปภาพที่ปรับให้เหมาะกับคำแปล
- `images/` - รูปภาพต้นฉบับสำหรับเนื้อหาภาษาอังกฤษ
- `.devcontainer/` - การกำหนดค่าคอนเทนเนอร์สำหรับพัฒนาใน VS Code
- `.github/` - เวิร์กโฟลว์และเทมเพลต GitHub Actions

### การพึ่งพา

แพ็กเกจหลักจาก `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework และส่วนผสานการทำงานของหลักสูตร
- `azure-ai-projects` - โครงการ Microsoft Foundry และเวอร์ชัน agent
- `azure-identity` - การยืนยันตัวตน Azure (AzureCliCredential)
- `azure-search-documents` - การผสานการทำงานกับ Azure AI Search
- `mcp[cli]` - การรองรับ Model Context Protocol

ไคลเอ็นต์ A2A ระยะไกลแบบไม่บังคับใช้ `agent-framework-a2a` และ `a2a-sdk`ซึ่งปักหมุดเวอร์ชันแยกต่างหากใน `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->