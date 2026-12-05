# 🎯 الگوهای برنامه‌ریزی و طراحی با Azure OpenAI (API پاسخ‌ها) (.NET)

## 📋 اهداف یادگیری

این دفترچه یادداشت الگوهای برنامه‌ریزی و طراحی در سطح سازمانی برای ساخت عوامل هوشمند با استفاده از چارچوب Agent مایکروسافت در .NET با Azure OpenAI (API پاسخ‌ها) را نشان می‌دهد. شما یاد خواهید گرفت چگونه عواملی بسازید که بتوانند مسائل پیچیده را تجزیه‌ و تحلیل کنند، راه‌حل‌های چندمرحله‌ای برنامه‌ریزی کنند و گردش‌کارهای پیشرفته را با ویژگی‌های سازمانی .NET اجرا کنند.

## ⚙️ پیش‌نیازها و تنظیمات

**محیط توسعه:**
- SDK نسخه 9.0 یا بالاتر برای .NET
- Visual Studio 2022 یا VS Code با افزونه C#
- یک اشتراک Azure با یک منبع Azure OpenAI و یک استقرار مدل
- Azure CLI — وارد شوید با `az login`

**وابستگی‌های موردنیاز:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**تنظیمات محیط (.env):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## اجرای کد

این درس شامل پیاده‌سازی برنامه تک فایلی .NET است. برای اجرای آن:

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

پیاده‌سازی کامل در `07-dotnet-agent-framework.cs` موجود است که نشان می‌دهد:

- بارگذاری تنظیمات محیطی با DotNetEnv
- پیکربندی کلاینت Azure OpenAI و ساخت یک عامل هوش مصنوعی با `GetChatClient().AsAIAgent()`
- تعریف مدل‌های داده ساختاریافته (Plan و TravelPlan) با سریال‌سازی JSON
- ساخت عامل هوش مصنوعی با خروجی ساختاریافته با استفاده از طرح JSON
- اجرای درخواست‌های برنامه‌ریزی با پاسخ‌های نوع‌امن

## مفاهیم کلیدی

### برنامه‌ریزی ساختاریافته با مدل‌های نوع‌امن

عامل از کلاس‌های C# برای تعریف ساختار خروجی برنامه‌ریزی استفاده می‌کند:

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

### طرح JSON برای خروجی‌های ساختاریافته

عامل برای بازگشت پاسخ‌هایی مطابق با طرح TravelPlan پیکربندی شده است:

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

### دستورالعمل‌های عامل برنامه‌ریز

برنامه‌ریز دستورالعمل‌های تعیین مسیر خود را از طریق `ChatOptions.Instructions` دریافت می‌کند و از آنها برای تخصیص زیرکارها به عوامل فهرست‌شده زیر استفاده می‌کند.

- FlightBooking: برای رزرو پروازها و ارائه اطلاعات پرواز
- HotelBooking: برای رزرو هتل‌ها و ارائه اطلاعات هتل
- CarRental: برای رزرو خودرو و ارائه اطلاعات اجاره خودرو
- ActivitiesBooking: برای رزرو فعالیت‌ها و ارائه اطلاعات فعالیت‌ها
- DestinationInfo: برای ارائه اطلاعات درباره مقاصد
- DefaultAgent: برای رسیدگی به درخواست‌های عمومی

## خروجی مورد انتظار

وقتی عامل را با درخواست برنامه‌ریزی سفر اجرا کنید، درخواست را تحلیل می‌کند و یک برنامه ساختاریافته با تخصیص وظایف مناسب به عوامل تخصصی تولید می‌کند، که به فرمت JSON مطابق با طرح TravelPlan است.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->