# 🌍 ตัวแทนท่องเที่ยว AI ด้วย Microsoft Agent Framework (.NET)

## 📋 ภาพรวมสถานการณ์

ตัวอย่างนี้สาธิตวิธีสร้างตัวแทนวางแผนการท่องเที่ยวอัจฉริยะโดยใช้ Microsoft Agent Framework สำหรับ .NET ตัวแทนสามารถสร้างแผนการเดินทางแบบไปเช้าเย็นกลับที่ปรับให้เหมาะกับแต่ละบุคคล สำหรับจุดหมายปลายทางแบบสุ่มทั่วโลกได้โดยอัตโนมัติ

### ความสามารถหลัก:

- 🎲 **การเลือกจุดหมายปลายทางแบบสุ่ม**: ใช้เครื่องมือแบบกำหนดเองเพื่อเลือกสถานที่พักผ่อน
- 🗺️ **การวางแผนการเดินทางอัจฉริยะ**: สร้างแผนการเดินทางรายวันที่มีรายละเอียด
- 🔄 **การสตรีมแบบเรียลไทม์**: รองรับทั้งการตอบกลับทันทีและการสตรีม
- 🛠️ **การผสานรวมเครื่องมือแบบกำหนดเอง**: สาธิตวิธีขยายความสามารถของตัวแทน

## 🔧 สถาปัตยกรรมทางเทคนิค

### เทคโนโลยีหลัก

- **Microsoft Agent Framework**: การนำไปใช้กับ .NET รุ่นล่าสุดสำหรับการพัฒนาตัวแทน AI
- **Microsoft Foundry (Responses API)**: ใช้ Microsoft Foundry Responses API สำหรับการอนุมานโมเดล
- **Azure Identity**: ลงชื่อเข้าใช้อย่างปลอดภัยผ่าน `AzureCliCredential` (`az login`)
- **การกำหนดค่าอย่างปลอดภัย**: การจัดการปลายทางโดยอิงตามสภาพแวดล้อม

### องค์ประกอบหลัก

1. **AIAgent**: ตัวประสานงานหลักของตัวแทนที่จัดการลำดับการสนทนา
2. **เครื่องมือแบบกำหนดเอง**: ฟังก์ชัน `GetRandomDestination()` ที่พร้อมใช้งานสำหรับตัวแทน
3. **ไคลเอ็นต์ Responses**: อินเทอร์เฟซการสนทนาที่ทำงานบน Microsoft Foundry Responses
4. **การรองรับการสตรีม**: ความสามารถในการสร้างการตอบกลับแบบเรียลไทม์

### รูปแบบการผสานรวม

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 เริ่มต้นใช้งาน

ตัวแทนในตัวอย่างนี้ทำงานภายในโพรเซส โดยเรียกใช้ Responses API ของโปรเจ็กต์เพื่ออนุมานโมเดล แต่ไม่ได้ลงทะเบียนเป็นเวอร์ชันตัวแทนใน Foundry แพ็กเกจ SDK ที่ปักหมุดไว้ระบุว่าประเภท Responses และเครื่องมือบางประเภทเป็นแบบทดลอง ตัวอย่างจึงเลือกเปิดใช้การวินิจฉัยเหล่านั้นอย่างชัดเจน

### ข้อกำหนดเบื้องต้น

- [ .NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) หรือสูงกว่า
- [การสมัครใช้งาน Azure](https://azure.microsoft.com/free/) ที่มีโปรเจ็กต์ Microsoft Foundry และการปรับใช้โมเดลที่รองรับ Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ลงชื่อเข้าด้วย `az login`

### ตัวแปรสภาพแวดล้อมที่จำเป็น

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### โค้ดตัวอย่าง

หากต้องการเรียกใช้ตัวอย่างโค้ด

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

หรือใช้ dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

ดู [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) เพื่อดูโค้ดฉบับสมบูรณ์

## 🎓 ประเด็นสำคัญ

1. **สถาปัตยกรรมตัวแทน**: Microsoft Agent Framework มอบแนวทางที่ชัดเจนและปลอดภัยด้านชนิดข้อมูลสำหรับการสร้างตัวแทน AI ใน .NET
2. **การผสานรวมเครื่องมือ**: ฟังก์ชันที่ตกแต่งด้วยแอตทริบิวต์ `[Description]` จะกลายเป็นเครื่องมือที่ตัวแทนใช้งานได้
3. **การจัดการการกำหนดค่า**: ตัวแปรสภาพแวดล้อมและการจัดการข้อมูลประจำตัวอย่างปลอดภัยเป็นไปตามแนวทางปฏิบัติที่ดีที่สุดของ .NET
4. **Microsoft Foundry Responses API**: ตัวแทนใช้ Microsoft Foundry Responses API ผ่าน Azure.AI.Projects SDK

## 🔗 แหล่งข้อมูลเพิ่มเติม

- [เอกสารประกอบ Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK ของ Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->