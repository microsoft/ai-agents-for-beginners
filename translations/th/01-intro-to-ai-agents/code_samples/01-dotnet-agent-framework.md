# 🌍 เอเจนต์วางแผนการเดินทางด้วย AI และ Microsoft Agent Framework (.NET)

## 📋 ภาพรวมสถานการณ์

ตัวอย่างนี้สาธิตวิธีสร้างเอเจนต์วางแผนการเดินทางอัจฉริยะโดยใช้ Microsoft Agent Framework สำหรับ .NET เอเจนต์สามารถสร้างกำหนดการเดินทางแบบไปเช้าเย็นกลับที่ปรับให้เหมาะกับแต่ละบุคคล สำหรับจุดหมายปลายทางแบบสุ่มทั่วโลกได้โดยอัตโนมัติ

### ความสามารถหลัก:

- 🎲 **การเลือกจุดหมายปลายทางแบบสุ่ม**: ใช้เครื่องมือแบบกำหนดเองเพื่อเลือกสถานที่พักผ่อน
- 🗺️ **การวางแผนการเดินทางอัจฉริยะ**: สร้างกำหนดการเดินทางรายวันโดยละเอียด
- 🔄 **การสตรีมแบบเรียลไทม์**: รองรับทั้งการตอบกลับทันทีและการตอบกลับแบบสตรีมมิง
- 🛠️ **การผสานรวมเครื่องมือแบบกำหนดเอง**: สาธิตวิธีเพิ่มขีดความสามารถของเอเจนต์

## 🔧 สถาปัตยกรรมทางเทคนิค

### เทคโนโลยีหลัก

- **Microsoft Agent Framework**: การใช้งาน .NET ล่าสุดสำหรับการพัฒนาเอเจนต์ AI
- **Microsoft Foundry (Responses API)**: ใช้ Microsoft Foundry Responses API สำหรับการอนุมานโมเดล
- **Azure Identity**: ลงชื่อเข้าใช้อย่างปลอดภัยผ่าน `AzureCliCredential` (`az login`)
- **การกำหนดค่าอย่างปลอดภัย**: การจัดการปลายทางโดยอิงตามสภาพแวดล้อม

### องค์ประกอบหลัก

1. **AIAgent**: ตัวจัดการเอเจนต์หลักที่ควบคุมลำดับการสนทนา
2. **เครื่องมือแบบกำหนดเอง**: `GetRandomDestination()` ฟังก์ชันที่เอเจนต์เรียกใช้ได้
3. **ไคลเอ็นต์ Responses**: อินเทอร์เฟซการสนทนาที่อิงตาม Microsoft Foundry Responses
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

เอเจนต์ในตัวอย่างนี้ทำงานภายในโปรเซส โดยเรียกใช้ Responses API ของโปรเจ็กต์เพื่ออนุมานโมเดล ไม่ได้ลงทะเบียนเป็นเวอร์ชันเอเจนต์ใน Foundry แพ็กเกจ SDK ที่ตรึงเวอร์ชันไว้ระบุว่าประเภท Responses และเครื่องมือบางประเภทเป็นแบบทดลอง ตัวอย่างเหล่านี้จึงเลือกยอมรับการวินิจฉัยดังกล่าวอย่างชัดเจน

### ข้อกำหนดเบื้องต้น

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ขึ้นไป
- การสมัครใช้งาน [Azure](https://azure.microsoft.com/free/) ที่มีโปรเจ็กต์ Microsoft Foundry และการปรับใช้โมเดลที่รองรับ Responses
- ใช้ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ลงชื่อเข้าใช้ด้วย `az login`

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

1. **สถาปัตยกรรมเอเจนต์**: Microsoft Agent Framework มอบแนวทางที่ชัดเจนและปลอดภัยด้านชนิดข้อมูลสำหรับการสร้างเอเจนต์ AI ใน .NET
2. **การผสานรวมเครื่องมือ**: ฟังก์ชันที่กำกับด้วย `[Description]` แอตทริบิวต์จะกลายเป็นเครื่องมือที่เอเจนต์เรียกใช้ได้
3. **การจัดการการกำหนดค่า**: ตัวแปรสภาพแวดล้อมและการจัดการข้อมูลประจำตัวอย่างปลอดภัยเป็นไปตามแนวทางปฏิบัติที่ดีที่สุดของ .NET
4. **Microsoft Foundry Responses API**: เอเจนต์ใช้ Microsoft Foundry Responses API ผ่าน SDK ของ Azure.AI.Projects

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