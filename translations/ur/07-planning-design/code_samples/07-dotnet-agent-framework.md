# 🎯 Microsoft Foundry (Responses API) کے ساتھ منصوبہ بندی اور ڈیزائن کے نمونے (.NET)

## 📋 سیکھنے کے مقاصد

یہ نوٹ بک .NET میں Microsoft Foundry (Responses API) کے ساتھ Microsoft Agent Framework استعمال کرتے ہوئے ذہین ایجنٹس بنانے کے لیے، انٹرپرائز درجے کی منصوبہ بندی اور ڈیزائن کے نمونے دکھاتی ہے۔ آپ سیکھیں گے کہ ایسے ایجنٹس کیسے بنائے جاتے ہیں جو پیچیدہ مسائل کو حصوں میں تقسیم کر سکیں، متعدد مراحل پر مشتمل حل کی منصوبہ بندی کر سکیں، اور .NET کی انٹرپرائز خصوصیات کے ساتھ پیچیدہ ورک فلو انجام دے سکیں۔

## ⚙️ ضروریات اور سیٹ اپ

اس نمونے کے ایجنٹس عمل کے اندر چلتے ہیں۔ وہ ماڈل انفرنس کے لیے پروجیکٹ Responses API کو کال کرتے ہیں؛ یہ Foundry میں رجسٹرڈ ایجنٹ ورژنز نہیں ہیں۔ پن کردہ SDK پیکیجز میں Responses اور ٹول کی کچھ اقسام کو تجرباتی نشان زد کیا گیا ہے؛ مثالیں ان تشخیصی پیغامات کے لیے واضح طور پر آپٹ اِن کرتی ہیں۔

**ترقیاتی ماحول:**
- .NET 10 SDK یا اس سے نیا
- .NET 10 سپورٹ کے ساتھ Visual Studio یا C# ایکسٹینشن کے ساتھ VS Code
- Microsoft Foundry پروجیکٹ اور Responses کو سپورٹ کرنے والی ماڈل ڈیپلائمنٹ کے ساتھ Azure سبسکرپشن
- Azure CLI — `az login` کے ساتھ سائن ان کریں

**مطلوبہ انحصارات:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**ماحول کی تشکیل (.env فائل):**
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

مکمل نفاذ `07-dotnet-agent-framework.cs` میں دستیاب ہے، جو یہ دکھاتا ہے:

- DotNetEnv کے ساتھ ماحول کی تشکیل لوڈ کرنا
- Microsoft Foundry کلائنٹ کی تشکیل اور `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()` استعمال کرتے ہوئے AI ایجنٹ بنانا
- JSON سیریلائزیشن کے ساتھ منظم ڈیٹا ماڈلز (Plan اور TravelPlan) متعین کرنا
- JSON اسکیما استعمال کرتے ہوئے منظم آؤٹ پٹ کے ساتھ AI ایجنٹ بنانا
- قسم سے محفوظ جوابات کے ساتھ منصوبہ بندی کی درخواستیں انجام دینا

## اہم تصورات

### قسم سے محفوظ ماڈلز کے ساتھ منظم منصوبہ بندی

ایجنٹ منصوبہ بندی کے آؤٹ پٹس کی ساخت متعین کرنے کے لیے C# کلاسز استعمال کرتا ہے:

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

### منظم آؤٹ پٹس کے لیے JSON اسکیما

ایجنٹ کو TravelPlan اسکیما سے مطابقت رکھنے والے جوابات واپس کرنے کے لیے تشکیل دیا گیا ہے:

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

### منصوبہ بندی کرنے والے ایجنٹ کی ہدایات

منصوبہ ساز کو اپنی روٹنگ کی ہدایات `ChatOptions.Instructions` کے ذریعے ملتی ہیں اور وہ انہیں نیچے درج ایجنٹس کو ذیلی کام سونپنے کے لیے استعمال کرتا ہے۔

- FlightBooking: پروازیں بک کرنے اور پروازوں کی معلومات فراہم کرنے کے لیے
- HotelBooking: ہوٹل بک کرنے اور ہوٹل کی معلومات فراہم کرنے کے لیے
- CarRental: گاڑیاں بک کرنے اور کار کرائے پر لینے کی معلومات فراہم کرنے کے لیے
- ActivitiesBooking: سرگرمیاں بک کرنے اور سرگرمیوں کی معلومات فراہم کرنے کے لیے
- DestinationInfo: مقامات کے بارے میں معلومات فراہم کرنے کے لیے
- DefaultAgent: عمومی درخواستیں سنبھالنے کے لیے

## متوقع آؤٹ پٹ

جب آپ سفری منصوبہ بندی کی درخواست کے ساتھ ایجنٹ چلاتے ہیں، تو یہ درخواست کا تجزیہ کرے گا اور مخصوص ایجنٹس کو مناسب کام سونپتے ہوئے ایک منظم منصوبہ تیار کرے گا، جو TravelPlan اسکیما کے مطابق JSON کی صورت میں فارمیٹ ہوگا۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->