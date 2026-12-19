# 🎯 الگوهای برنامه‌ریزی و طراحی با Microsoft Foundry (Responses API) (.NET)

## 📋 اهداف یادگیری

این دفترچهٔ یادداشت، الگوهای برنامه‌ریزی و طراحی در سطح سازمانی را برای ساخت عامل‌های هوشمند با استفاده از Microsoft Agent Framework در .NET و Microsoft Foundry نشان می‌دهد (Responses API). در این درس یاد می‌گیرید عامل‌هایی بسازید که بتوانند مسائل پیچیده را به بخش‌های کوچک‌تر تقسیم کنند، راه‌حل‌های چندمرحله‌ای طراحی کنند و گردش‌کارهای پیشرفته را با قابلیت‌های سازمانی .NET اجرا کنند.

## ⚙️ پیش‌نیازها و راه‌اندازی

عامل‌های این نمونه درون فرایند اجرا می‌شوند. آن‌ها برای استنتاج مدل، Responses API پروژه را فراخوانی می‌کنند؛ این عامل‌ها نسخه‌های عامل ثبت‌شده در Foundry نیستند. برخی از انواع Responses و ابزارها در بسته‌های SDK مشخص‌شده آزمایشی هستند؛ در مثال‌ها، این هشدارها به‌صراحت پذیرفته می‌شوند.

**محیط توسعه:**
- .NET 10 SDK یا بالاتر
- Visual Studio با پشتیبانی از .NET 10 یا VS Code با افزونهٔ C# افزونه
- اشتراک Azure به‌همراه یک پروژهٔ Microsoft Foundry و استقرار مدلی که از Responses پشتیبانی کند
- Azure CLI — با استفاده از این دستور وارد شوید `az login`

**وابستگی‌های لازم:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**پیکربندی محیط (فایل .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## اجرای کد

این درس شامل پیاده‌سازی یک برنامهٔ تک‌فایلی .NET است. برای اجرای آن:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

یا از دستور dotnet run استفاده کنید:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## پیاده‌سازی کد

پیاده‌سازی کامل در `07-dotnet-agent-framework.cs`در دسترس است و موارد زیر را نشان می‌دهد:

- بارگذاری پیکربندی محیط با DotNetEnv
- پیکربندی کلاینت Microsoft Foundry و ایجاد یک عامل هوش مصنوعی با استفاده از `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- تعریف مدل‌های دادهٔ ساختاریافته (Plan و TravelPlan) همراه با سریال‌سازی JSON
- ایجاد یک عامل هوش مصنوعی با خروجی ساختاریافته و استفاده از طرح‌وارهٔ JSON
- اجرای درخواست‌های برنامه‌ریزی با پاسخ‌های دارای نوع ایستا

## مفاهیم کلیدی

### برنامه‌ریزی ساختاریافته با مدل‌های دارای نوع ایستا

عامل از کلاس‌های C# برای تعریف ساختار خروجی‌های برنامه‌ریزی استفاده می‌کند:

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

### طرح‌وارهٔ JSON برای خروجی‌های ساختاریافته

عامل طوری پیکربندی شده است که پاسخ‌هایی مطابق با طرح‌وارهٔ TravelPlan برگرداند:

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

### دستورالعمل‌های عامل برنامه‌ریز

برنامه‌ریز دستورالعمل‌های مسیریابی خود را از طریق `ChatOptions.Instructions` دریافت می‌کند و از آن‌ها برای واگذاری زیروظایف به عامل‌های فهرست‌شده در زیر استفاده می‌کند.

- FlightBooking: برای رزرو پرواز و ارائهٔ اطلاعات پرواز
- HotelBooking: برای رزرو هتل و ارائهٔ اطلاعات هتل
- CarRental: برای رزرو خودرو و ارائهٔ اطلاعات اجارهٔ خودرو
- ActivitiesBooking: برای رزرو فعالیت‌ها و ارائهٔ اطلاعات مربوط به آن‌ها
- DestinationInfo: برای ارائهٔ اطلاعات دربارهٔ مقصدها
- DefaultAgent: برای رسیدگی به درخواست‌های عمومی

## خروجی مورد انتظار

وقتی عامل را با یک درخواست برنامه‌ریزی سفر اجرا می‌کنید، درخواست را تحلیل می‌کند و طرحی ساختاریافته با واگذاری مناسب وظایف به عامل‌های تخصصی تولید می‌کند؛ قالب این طرح JSON منطبق با طرح‌وارهٔ TravelPlan است.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->