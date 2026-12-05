# 🎯 การวางแผน & รูปแบบการออกแบบกับ Azure OpenAI (Responses API) (.NET)

## 📋 วัตถุประสงค์การเรียนรู้

โน้ตบุ๊คนี้แสดงตัวอย่างรูปแบบการวางแผนและออกแบบระดับองค์กรสำหรับการสร้างเอเยนต์อัจฉริยะโดยใช้ Microsoft Agent Framework ใน .NET กับ Azure OpenAI (Responses API) คุณจะได้เรียนรู้วิธีสร้างเอเยนต์ที่สามารถแยกปัญหาที่ซับซ้อน วางแผนวิธีแก้ไขแบบหลายขั้นตอน และดำเนินการเวิร์กโฟลว์ชั้นสูงด้วยคุณสมบัติระดับองค์กรของ .NET

## ⚙️ ข้อกำหนดเบื้องต้น & การตั้งค่า

**สภาพแวดล้อมการพัฒนา:**
- .NET 9.0 SDK หรือเวอร์ชันที่สูงกว่า
- Visual Studio 2022 หรือ VS Code พร้อมส่วนขยาย C#
- บัญชี Azure ที่มีทรัพยากร Azure OpenAI และการปรับใช้โมเดล
- Azure CLI — ลงชื่อเข้าใช้ด้วย `az login`

**ไลบรารีที่ต้องติดตั้ง:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**การกำหนดค่าสภาพแวดล้อม (.env ไฟล์):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## การรันโค้ด

บทเรียนนี้รวมตัวอย่างการใช้งาน .NET Single File App วิธีรัน:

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

## การเขียนโค้ด

รหัสโค้ดที่สมบูรณ์สามารถดูได้ที่ `07-dotnet-agent-framework.cs` ซึ่งแสดงตัวอย่าง:

- การโหลดการกำหนดค่าสภาพแวดล้อมด้วย DotNetEnv
- การกำหนดค่า Azure OpenAI client และการสร้างเอเยนต์ AI ด้วย `GetChatClient().AsAIAgent()`
- การกำหนดแบบจำลองข้อมูล (Plan และ TravelPlan) ด้วยการแปลงข้อมูล JSON
- การสร้างเอเยนต์ AI ที่มีผลลัพธ์แบบมีโครงสร้างโดยใช้ JSON schema
- การดำเนินการคำขอวางแผนที่มีการตอบกลับแบบ type-safe

## แนวคิดหลัก

### การวางแผนแบบมีโครงสร้างด้วยแบบจำลองแบบ type-safe

เอเยนต์ใช้คลาส C# เพื่อกำหนดโครงสร้างของผลลัพธ์การวางแผน:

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

### JSON Schema สำหรับผลลัพธ์แบบมีโครงสร้าง

เอเยนต์ถูกกำหนดค่าให้ส่งคืนคำตอบที่ตรงตาม schema TravelPlan:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan)),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### คำแนะนำสำหรับเอเยนต์วางแผน

ตัววางแผนได้รับคำแนะนำการทำงานผ่าน `ChatOptions.Instructions` และใช้คำแนะนำเหล่านั้นในการมอบหมายงานย่อยให้กับเอเยนต์ในรายการด้านล่าง

- FlightBooking: สำหรับจองเที่ยวบินและให้ข้อมูลเที่ยวบิน
- HotelBooking: สำหรับจองโรงแรมและให้ข้อมูลโรงแรม
- CarRental: สำหรับจองรถและให้ข้อมูลการเช่ารถ
- ActivitiesBooking: สำหรับจองกิจกรรมและให้ข้อมูลกิจกรรม
- DestinationInfo: สำหรับให้ข้อมูลเกี่ยวกับจุดหมายปลายทาง
- DefaultAgent: สำหรับจัดการคำขอทั่วไป

## ผลลัพธ์ที่คาดหวัง

เมื่อคุณรันเอเยนต์พร้อมคำขอวางแผนการเดินทาง มันจะวิเคราะห์คำขอและสร้างแผนแบบมีโครงสร้างพร้อมมอบหมายงานที่เหมาะสมให้กับเอเยนต์เฉพาะทาง ในรูปแบบ JSON ที่เป็นไปตาม schema TravelPlan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->