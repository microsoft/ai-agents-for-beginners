# ตัวอย่าง Github MCP Server

## คำอธิบาย

นี่คือตัวอย่างสาธิตที่สร้างขึ้นสำหรับงาน AI Agents Hackathon ซึ่งจัดโดย Microsoft Reactor

เครื่องมือนี้ใช้แนะนำโปรเจกต์สำหรับแฮกกาธอนโดยอิงจาก repos ของ Github ของผู้ใช้
ดำเนินการดังนี้:

1. **เอเจนต์ Github** - ใช้ Github MCP Server เพื่อดึง repos และข้อมูลเกี่ยวกับ repos เหล่านั้น
2. **เอเจนต์ Hackathon** - นำข้อมูลจากเอเจนต์ Github มาสร้างสรรค์ไอเดียโปรเจกต์สำหรับแฮกกาธอน โดยอิงจากโปรเจกต์ ภาษาที่ผู้ใช้ใช้ และแทร็กของโปรเจกต์สำหรับงาน AI Agents Hackathon
3. **เอเจนต์ Events** - อิงตามคำแนะนำของเอเจนต์ Hackathon เอเจนต์ Events จะแนะนำกิจกรรมที่เกี่ยวข้องจากซีรีส์ AI Agent Hackathon
## การเรียกใช้โค้ด 

### ติดตั้ง dependencies

UI ของ Chainlit นี้เป็นตัวเลือกเสริมและใช้การผสานรวม MCP ในตัวของ Chainlit โดย
เวอร์ชัน 2.12.0 ในปัจจุบันต้องใช้ `mcp<2`, ในขณะที่ตัวอย่าง MCP อื่น ๆ ของหลักสูตรใช้
MCP SDK 2.3.0 ควรเก็บตัวอย่างสาธิตนี้ไว้ในสภาพแวดล้อมเสมือนของตัวเอง:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### ตัวแปรสภาพแวดล้อม

ตัวอย่างสาธิตนี้ใช้ Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server และ Azure AI Search

ตรวจสอบให้แน่ใจว่าคุณตั้งค่าตัวแปรสภาพแวดล้อมที่ถูกต้องเพื่อใช้เครื่องมือเหล่านี้:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## การเรียกใช้ Chainlit Server

ตัวอย่างสาธิตนี้ใช้ Chainlit เป็นอินเทอร์เฟซแชตเพื่อเชื่อมต่อกับ MCP server 

เรียกใช้คำสั่งต่อไปนี้ในเทอร์มินัลเพื่อเปิดเซิร์ฟเวอร์:

```bash
chainlit run app.py -w
```

คำสั่งนี้จะเริ่ม Chainlit server ของคุณที่ `localhost:8000` และเติมข้อมูลลงใน Azure AI Search Index ของคุณด้วย `event-descriptions.md` เนื้อหา 

## การเชื่อมต่อกับ MCP Server

หากต้องการเชื่อมต่อกับ Github MCP Server ให้เลือกไอคอน "ปลั๊ก" ใต้กล่องแชต "พิมพ์ข้อความของคุณที่นี่..":

![เชื่อมต่อ MCP](../../../../../translated_images/th/mcp-chainlit-1.7ed66d648e3cfb28.webp)

จากนั้นคุณสามารถคลิก "Connect an MCP" เพื่อเพิ่มคำสั่งสำหรับเชื่อมต่อกับ Github MCP Server:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

แทนที่ "[YOUR PERSONAL ACCESS TOKEN]" ด้วย Personal Access Token จริงของคุณ 

หลังจากเชื่อมต่อแล้ว คุณควรเห็น (1) อยู่ถัดจากไอคอนปลั๊กเพื่อยืนยันว่าเชื่อมต่อแล้ว หากไม่เห็น ให้ลองเริ่ม Chainlit server ใหม่โดยใช้ `chainlit run app.py -w`.

## การใช้ตัวอย่างสาธิต 

หากต้องการเริ่มเวิร์กโฟลว์เอเจนต์เพื่อแนะนำโปรเจกต์สำหรับแฮกกาธอน คุณสามารถพิมพ์ข้อความลักษณะนี้: 

"แนะนำโปรเจกต์สำหรับแฮกกาธอนให้กับผู้ใช้ Github ชื่อ koreyspace"

Router Agent จะวิเคราะห์คำขอของคุณและพิจารณาว่าควรใช้เอเจนต์ชุดใด (GitHub, Hackathon และ Events) จึงจะเหมาะที่สุดสำหรับจัดการคำถามของคุณ เอเจนต์จะทำงานร่วมกันเพื่อให้คำแนะนำอย่างครอบคลุม โดยอิงจากการวิเคราะห์ repository ของ GitHub การคิดไอเดียโปรเจกต์ และกิจกรรมด้านเทคโนโลยีที่เกี่ยวข้อง

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->