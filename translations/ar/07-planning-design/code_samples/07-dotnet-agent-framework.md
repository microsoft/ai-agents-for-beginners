# 🎯 أنماط التخطيط والتصميم باستخدام Microsoft Foundry (Responses API) (.NET)

## 📋 أهداف التعلّم

يوضح هذا الدفتر أنماط التخطيط والتصميم بمستوى المؤسسات لبناء وكلاء أذكياء باستخدام Microsoft Agent Framework في .NET مع Microsoft Foundry (Responses API). ستتعلّم إنشاء وكلاء قادرين على تحليل المشكلات المعقدة، والتخطيط لحلول متعددة الخطوات، وتنفيذ مهام سير عمل متطورة باستخدام ميزات .NET المخصصة للمؤسسات.

## ⚙️ المتطلبات الأساسية والإعداد

تعمل الوكلاء في هذا المثال ضمن العملية نفسها. وهي تستدعي Responses API الخاصة بالمشروع لاستدلال النموذج؛ ولا تُسجّل بوصفها إصدارات وكلاء في Foundry. تشير حزم SDK المثبّتة إلى أن بعض أنواع Responses والأدوات تجريبية؛ وتفعّل الأمثلة هذه التشخيصات صراحةً.

**بيئة التطوير:**
- .NET 10 SDK أو إصدار أحدث
- Visual Studio مع دعم .NET 10 أو VS Code مع C# إضافة
- اشتراك Azure يتضمن مشروع Microsoft Foundry ونشر نموذج يدعم Responses
- Azure CLI — سجّل الدخول باستخدام `az login`

**التبعيات المطلوبة:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**إعداد البيئة (ملف .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## تشغيل التعليمات البرمجية

يتضمن هذا الدرس تطبيق .NET أحادي الملف. لتشغيله:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

أو استخدم الأمر dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## تنفيذ التعليمات البرمجية

يتوفر التنفيذ الكامل في `07-dotnet-agent-framework.cs`، ويوضح ما يلي:

- تحميل إعدادات البيئة باستخدام DotNetEnv
- تهيئة عميل Microsoft Foundry وإنشاء وكيل ذكاء اصطناعي باستخدام `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- تعريف نماذج بيانات منظّمة (Plan وTravelPlan) باستخدام تسلسل JSON
- إنشاء وكيل ذكاء اصطناعي بمخرجات منظّمة باستخدام مخطط JSON
- تنفيذ طلبات التخطيط باستجابات آمنة الأنواع

## المفاهيم الأساسية

### التخطيط المنظّم باستخدام نماذج آمنة الأنواع

يستخدم الوكيل C# لإنشاء بنية مخرجات التخطيط:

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

### مخطط JSON للمخرجات المنظّمة

تم إعداد الوكيل لإرجاع استجابات مطابقة لمخطط TravelPlan:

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

### تعليمات وكيل التخطيط

يتلقى المخطِّط تعليمات التوجيه عبر `ChatOptions.Instructions` ويستخدمها لتوزيع المهام الفرعية على الوكلاء المذكورين أدناه.

- FlightBooking: لحجز الرحلات وتقديم معلومات عنها
- HotelBooking: لحجز الفنادق وتقديم معلومات عنها
- CarRental: لحجز السيارات وتقديم معلومات عن تأجيرها
- ActivitiesBooking: لحجز الأنشطة وتقديم معلومات عنها
- DestinationInfo: لتقديم معلومات عن الوجهات
- DefaultAgent: للتعامل مع الطلبات العامة

## المخرجات المتوقعة

عند تشغيل الوكيل مع طلب لتخطيط رحلة، سيحلّل الطلب وينشئ خطة منظّمة توزّع المهام المناسبة على وكلاء متخصصين، بتنسيق JSON المتوافق مع مخطط TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->