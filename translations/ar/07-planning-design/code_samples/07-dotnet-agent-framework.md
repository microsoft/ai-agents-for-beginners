# 🎯 التخطيط وأنماط التصميم مع Azure OpenAI (Responses API) (.NET)

## 📋 أهداف التعلم

يعرض هذا الدفتر أنماط تخطيط وتصميم على مستوى المؤسسات لبناء وكلاء أذكياء باستخدام إطار عمل Microsoft Agent في .NET مع Azure OpenAI (Responses API). ستتعلم كيفية إنشاء وكلاء قادرين على تفكيك المشكلات المعقدة، تخطيط حلول متعددة الخطوات، وتنفيذ سير عمل متقدم مع ميزات المؤسسات في .NET.

## ⚙️ المتطلبات الأساسية والإعداد

**بيئة التطوير:**
- .NET 9.0 SDK أو أعلى
- Visual Studio 2022 أو VS Code مع امتداد C#
- اشتراك Azure مع مورد Azure OpenAI ونشر نموذج
- Azure CLI — تسجيل الدخول باستخدام `az login`

**المكتبات المطلوبة:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**تكوين البيئة (ملف .env):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## تشغيل الكود

تتضمن هذه الدرس تنفيذ تطبيق ملف واحد لـ .NET. لتشغيله:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

أو استخدم أمر dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## تنفيذ الكود

التنفيذ الكامل متاح في `07-dotnet-agent-framework.cs`، والذي يوضح:

- تحميل تكوين البيئة مع DotNetEnv
- تكوين عميل Azure OpenAI وإنشاء وكيل ذكي باستخدام `GetChatClient().AsAIAgent()`
- تعريف نماذج بيانات مهيكلة (Plan و TravelPlan) مع تسلسل JSON
- إنشاء وكيل ذكي بمخرجات مهيكلة باستخدام مخطط JSON
- تنفيذ طلبات التخطيط باستجابات آمنة النوع

## المفاهيم الأساسية

### التخطيط المهيكل مع نماذج آمنة النوع

يستخدم الوكيل فئات C# لتحديد هيكل مخرجات التخطيط:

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

### مخطط JSON للمخرجات المهيكلة

تم تكوين الوكيل لإرجاع استجابات تطابق مخطط TravelPlan:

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

### تعليمات وكيل التخطيط

يستلم المخطط تعليمات التوجيه الخاصة به من `ChatOptions.Instructions` ويستخدمها لتعيين المهام الفرعية للوكلاء المدرجين أدناه.

- FlightBooking: لحجز الرحلات الجوية وتقديم معلومات الرحلات
- HotelBooking: لحجز الفنادق وتقديم معلومات الفنادق
- CarRental: لحجز السيارات وتقديم معلومات تأجير السيارات
- ActivitiesBooking: لحجز الأنشطة وتقديم معلومات الأنشطة
- DestinationInfo: لتقديم معلومات عن الوجهات
- DefaultAgent: للتعامل مع الطلبات العامة

## المخرجات المتوقعة

عند تشغيل الوكيل مع طلب تخطيط السفر، سيقوم بتحليل الطلب وتوليد خطة مهيكلة مع تعيين المهام المناسبة لوكلاء متخصصين، بتنسيق JSON يتوافق مع مخطط TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->