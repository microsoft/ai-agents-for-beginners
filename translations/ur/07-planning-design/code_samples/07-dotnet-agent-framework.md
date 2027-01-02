# 🎯 Microsoft Foundry کے ساتھ منصوبہ بندی اور ڈیزائن کے نمونے (Responses API) (.NET)

## 📋 سیکھنے کے مقاصد

یہ نوٹ بک .NET میں Microsoft Agent Framework کے ذریعے Microsoft Foundry استعمال کرتے ہوئے ذہین ایجنٹس بنانے کے لیے ادارہ جاتی معیار کے منصوبہ بندی اور ڈیزائن کے نمونوں کا مظاہرہ کرتی ہے (Responses API). آپ سیکھیں گے کہ ایسے ایجنٹس کیسے بنائیں جو پیچیدہ مسائل کو حصوں میں تقسیم کر سکیں، کئی مراحل پر مشتمل حلوں کی منصوبہ بندی کر سکیں، اور .NET کی ادارہ جاتی خصوصیات کے ساتھ پیچیدہ ورک فلو انجام دے سکیں۔

## ⚙️ پیشگی تقاضے اور سیٹ اپ

اس نمونے کے ایجنٹس عمل کے اندر چلتے ہیں۔ وہ ماڈل سے استنباط کے لیے پروجیکٹ کی Responses API کو کال کرتے ہیں؛ وہ Foundry میں رجسٹر شدہ ایجنٹ ورژنز نہیں ہیں۔ SDK پیکیجز کے پن شدہ ورژن کچھ Responses اور ٹول اقسام کو تجرباتی قرار دیتے ہیں؛ مثالیں ان تشخیصی پیغامات کے لیے واضح طور پر رضامندی ظاہر کرتی ہیں۔

**ترقیاتی ماحول:**
- .NET 10 SDK یا اس سے جدید تر
- .NET 10 کی معاونت کے ساتھ Visual Studio یا C کے ساتھ VS Code# ایکسٹینشن
- Microsoft Foundry پروجیکٹ اور Responses کی معاونت کرنے والی ماڈل تعیناتی کے ساتھ Azure سبسکرپشن
- Azure CLI — اس کے ساتھ سائن ان کریں `az login`

**درکار انحصارات:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**ماحولیاتی تشکیل (.env فائل):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## کوڈ چلانا

اس سبق میں .NET Single File App کا نفاذ شامل ہے۔ اسے چلانے کے لیے:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

یا dotnet run کمانڈ استعمال کریں:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## کوڈ کا نفاذ

مکمل نفاذ یہاں دستیاب ہے `07-dotnet-agent-framework.cs`، جو یہ چیزیں دکھاتا ہے:

- DotNetEnv کے ذریعے ماحولیاتی تشکیل لوڈ کرنا
- Microsoft Foundry کلائنٹ کی تشکیل اور اس کے ذریعے AI ایجنٹ بنانا `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- ساختہ ڈیٹا ماڈلز کی تعریف کرنا (Plan اور TravelPlan) JSON سیریلائزیشن کے ساتھ
- JSON schema استعمال کرتے ہوئے ساختہ آؤٹ پٹ کے ساتھ AI ایجنٹ بنانا
- قسم سے محفوظ جوابات کے ساتھ منصوبہ بندی کی درخواستیں انجام دینا

## اہم تصورات

### قسم سے محفوظ ماڈلز کے ساتھ ساختہ منصوبہ بندی

ایجنٹ C# کلاسز استعمال کرتا ہے تاکہ منصوبہ بندی کے آؤٹ پٹس کی ساخت متعین کرے:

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

### ساختہ آؤٹ پٹس کے لیے JSON Schema

ایجنٹ کو اس طرح تشکیل دیا گیا ہے کہ وہ TravelPlan اسکیما سے مطابقت رکھنے والے جوابات واپس کرے:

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

### منصوبہ بندی کے ایجنٹ کی ہدایات

منصوبہ ساز کو اپنی روٹنگ کی ہدایات اس کے ذریعے ملتی ہیں `ChatOptions.Instructions` اور وہ انہیں ذیل میں درج ایجنٹس کو ذیلی کام سونپنے کے لیے استعمال کرتا ہے۔

- FlightBooking: پروازیں بک کرنے اور پروازوں کی معلومات فراہم کرنے کے لیے
- HotelBooking: ہوٹل بک کرنے اور ہوٹلوں کی معلومات فراہم کرنے کے لیے
- CarRental: گاڑیاں بک کرنے اور کار کرائے پر لینے کی معلومات فراہم کرنے کے لیے
- ActivitiesBooking: سرگرمیاں بک کرنے اور ان کی معلومات فراہم کرنے کے لیے
- DestinationInfo: مقامات کے بارے میں معلومات فراہم کرنے کے لیے
- DefaultAgent: عمومی درخواستوں سے نمٹنے کے لیے

## متوقع آؤٹ پٹ

جب آپ سفر کی منصوبہ بندی کی درخواست کے ساتھ ایجنٹ چلاتے ہیں، تو یہ درخواست کا تجزیہ کرے گا اور مخصوص ایجنٹس کو موزوں کام سونپتے ہوئے ایک ساختہ منصوبہ تیار کرے گا، جو TravelPlan اسکیما کے مطابق JSON میں فارمیٹ ہوگا۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->