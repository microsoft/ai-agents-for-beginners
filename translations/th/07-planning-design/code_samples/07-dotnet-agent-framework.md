# 🎯 รูปแบบการวางแผนและการออกแบบด้วย Microsoft Foundry (Responses API) (.NET)

## 📋 วัตถุประสงค์การเรียนรู้

โน้ตบุ๊กนี้สาธิตรูปแบบการวางแผนและการออกแบบระดับองค์กรสำหรับการสร้างเอเจนต์อัจฉริยะโดยใช้ Microsoft Agent Framework ใน .NET ร่วมกับ Microsoft Foundry (Responses API)คุณจะได้เรียนรู้วิธีสร้างเอเจนต์ที่สามารถแยกปัญหาซับซ้อน วางแผนวิธีแก้ปัญหาหลายขั้นตอน และดำเนินเวิร์กโฟลว์ที่ซับซ้อนด้วยความสามารถระดับองค์กรของ .NET

## ⚙️ ข้อกำหนดเบื้องต้นและการตั้งค่า

เอเจนต์ในตัวอย่างนี้ทำงานภายในโปรเซส โดยเรียกใช้ Responses API ของโปรเจ็กต์เพื่ออนุมานผลลัพธ์จากโมเดล ไม่ได้ลงทะเบียนเป็นเวอร์ชันเอเจนต์ใน Foundry แพ็กเกจ SDK ที่ตรึงเวอร์ชันไว้ระบุว่าประเภท Responses และเครื่องมือบางประเภทเป็นแบบทดลอง ตัวอย่างจึงเลือกเปิดใช้การวินิจฉัยเหล่านั้นอย่างชัดเจน

**สภาพแวดล้อมการพัฒนา:**
- .NET 10 SDK หรือเวอร์ชันที่สูงกว่า
- Visual Studio ที่รองรับ .NET 10 หรือ VS Code พร้อม C# ส่วนขยาย
- การสมัครใช้งาน Azure ที่มีโปรเจ็กต์ Microsoft Foundry และการปรับใช้โมเดลที่รองรับ Responses
- Azure CLI — ลงชื่อเข้าใช้ด้วย `az login`

**การขึ้นต่อกันที่จำเป็น:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**การกำหนดค่าสภาพแวดล้อม (ไฟล์ .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## การเรียกใช้โค้ด

บทเรียนนี้ประกอบด้วยการใช้งาน .NET Single File App วิธีเรียกใช้มีดังนี้:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

หรือใช้คำสั่ง dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## การใช้งานโค้ด

การใช้งานฉบับสมบูรณ์มีอยู่ใน `07-dotnet-agent-framework.cs`ซึ่งสาธิตสิ่งต่อไปนี้:

- การโหลดการกำหนดค่าสภาพแวดล้อมด้วย DotNetEnv
- การกำหนดค่าไคลเอ็นต์ Microsoft Foundry และการสร้างเอเจนต์ AI โดยใช้ `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- การกำหนดโมเดลข้อมูลแบบมีโครงสร้าง (Plan และ TravelPlan) พร้อมการแปลงเป็น JSON
- การสร้างเอเจนต์ AI ที่มีเอาต์พุตแบบมีโครงสร้างโดยใช้ JSON schema
- การดำเนินคำขอวางแผนพร้อมการตอบกลับที่ตรวจสอบชนิดข้อมูลได้

## แนวคิดสำคัญ

### การวางแผนแบบมีโครงสร้างด้วยโมเดลที่ตรวจสอบชนิดข้อมูลได้

เอเจนต์ใช้คลาส C# # เพื่อกำหนดโครงสร้างของเอาต์พุตการวางแผน:

```csharp
public class Plan
{
    [JsonPropertyName("assigned_agent")]
    public string? Assigned_agent { get; set; }

    [JsonPropertyName("task_details")]
    public string? Task_details { get; set; }
}

public class TravelPlan
{
    [JsonPropertyName("main_task")]
    public string? Main_task { get; set; }

    [JsonPropertyName("subtasks")]
    public IList<Plan> Subtasks { get; set; }
}
```

### JSON Schema สำหรับเอาต์พุตแบบมีโครงสร้าง

เอเจนต์ได้รับการกำหนดค่าให้ส่งคืนคำตอบที่ตรงกับสคีมา TravelPlan:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan), inferenceOptions: new()
            {
                TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
            }),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### คำสั่งสำหรับเอเจนต์วางแผน

ตัววางแผนรับคำสั่งสำหรับกำหนดเส้นทางผ่าน `ChatOptions.Instructions` และใช้คำสั่งดังกล่าวเพื่อมอบหมายงานย่อยให้เอเจนต์ที่ระบุไว้ด้านล่าง

- FlightBooking: สำหรับจองเที่ยวบินและให้ข้อมูลเกี่ยวกับเที่ยวบิน
- HotelBooking: สำหรับจองโรงแรมและให้ข้อมูลเกี่ยวกับโรงแรม
- CarRental: สำหรับจองรถยนต์และให้ข้อมูลเกี่ยวกับการเช่ารถ
- ActivitiesBooking: สำหรับจองกิจกรรมและให้ข้อมูลเกี่ยวกับกิจกรรม
- DestinationInfo: สำหรับให้ข้อมูลเกี่ยวกับจุดหมายปลายทาง
- DefaultAgent: สำหรับจัดการคำขอทั่วไป

## เอาต์พุตที่คาดหวัง

เมื่อเรียกใช้เอเจนต์ด้วยคำขอวางแผนการเดินทาง เอเจนต์จะวิเคราะห์คำขอและสร้างแผนแบบมีโครงสร้าง พร้อมมอบหมายงานให้เอเจนต์เฉพาะทางที่เหมาะสม โดยจัดรูปแบบเป็น JSON ที่สอดคล้องกับสคีมา TravelPlan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->