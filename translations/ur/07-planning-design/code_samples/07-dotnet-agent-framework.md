# 🎯 ایزور اوپن اے آئی (Responses API) کے ساتھ پلاننگ اور ڈیزائن پیٹرنز (.NET)

## 📋 سیکھنے کے مقاصد

یہ نوٹ بک مائیکروسافٹ ایجنٹ فریم ورک کو .NET میں ایزور اوپن اے آئی (Responses API) کے ساتھ استعمال کرتے ہوئے ذہین ایجنٹس بنانے کے لیے انٹرپرائز گریڈ پلاننگ اور ڈیزائن پیٹرنز کا مظاہرہ کرتی ہے۔ آپ ایسے ایجنٹس بنانے میں مہارت حاصل کریں گے جو پیچیدہ مسائل کو توڑ سکیں، کثیر مراحل کے حل کی منصوبہ بندی کرسکیں، اور .NET کی انٹرپرائز خصوصیات کے ساتھ پیچیدہ ورک فلو چلا سکیں۔

## ⚙️ ضروریات اور سیٹ اپ

**ڈیولپمنٹ ماحول:**
- .NET 9.0 SDK یا اس سے زیادہ
- Visual Studio 2022 یا VS Code جس میں C# ایکسٹینشن ہو
- ایک ایزور سبسکرپشن جس میں ایزور اوپن اے آئی ریسورس اور ماڈل ڈیپلائمنٹ ہو
- ایزور CLI — میں لاگ ان کریں `az login` کے ساتھ

**ضروری Dependencies:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**ماحول کی ترتیب (.env فائل):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## کوڈ چلانا

یہ سبق .NET سنگل فائل ایپ کی امپلیمنٹیشن شامل کرتا ہے۔ اسے چلانے کے لیے:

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

## کوڈ امپلیمنٹیشن

مکمل امپلیمنٹیشن `07-dotnet-agent-framework.cs` میں دستیاب ہے، جو درج ذیل کو ظاہر کرتی ہے:

- ڈاٹ نیٹ این وی کے ساتھ ماحول کی ترتیب لوڈ کرنا
- ایزور اوپن اے آئی کلائنٹ کو ترتیب دینا اور `GetChatClient().AsAIAgent()` کے ذریعے AI ایجنٹ بنانا
- JSON سیریلائزیشن کے ساتھ منظم ڈیٹا ماڈلز (Plan اور TravelPlan) کی تعریف کرنا
- JSON سکیمہ کے ذریعے ساختہ آؤٹ پٹ کے ساتھ AI ایجنٹ بنانا
- ٹائپ-سیف جوابات کے ساتھ پلاننگ درخواستیں چلانا

## کلیدی تصورات

### ٹائپ-سیف ماڈلز کے ساتھ منظم منصوبہ بندی

ایجنٹ C# کلاسز استعمال کرتا ہے تاکہ منصوبہ بندی کے آؤٹ پٹ کی ساخت کی تعریف کرے:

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

### ساختہ آؤٹ پٹس کے لیے JSON سکیمہ

ایجنٹ کو اس طرح ترتیب دیا گیا ہے کہ وہ TravelPlan سکیمہ سے میل کھانے والے جوابات دے:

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

### پلاننگ ایجنٹ کے ہدایات

پلانر اپنے روٹنگ ہدایات `ChatOptions.Instructions` کے ذریعے وصول کرتا ہے اور انہیں نیچے دیے گئے ایجنٹس کو ذیلی کام تفویض کرنے کے لیے استعمال کرتا ہے۔

- FlightBooking: پروازیں بک کرنے اور پرواز کی معلومات فراہم کرنے کے لیے
- HotelBooking: ہوٹل بک کرنے اور ہوٹل کی معلومات فراہم کرنے کے لیے
- CarRental: گاڑیاں کرائے پر لینے اور کار رینٹل معلومات فراہم کرنے کے لیے
- ActivitiesBooking: سرگرمیاں بک کرنے اور سرگرمی کی معلومات فراہم کرنے کے لیے
- DestinationInfo: مقامات کی معلومات فراہم کرنے کے لیے
- DefaultAgent: عمومی درخواستوں کو سنبھالنے کے لیے

## متوقع نتیجہ

جب آپ ایجنٹ کو سفر کی منصوبہ بندی کی درخواست کے ساتھ چلائیں گے، تو یہ درخواست کا تجزیہ کرے گا اور ایک ساختہ منصوبہ بنائے گا جس میں مخصوص ایجنٹس کو مناسب کام تفویض کیے جائیں گے، جو TravelPlan سکیمہ کے مطابق JSON فارمیٹ میں ہو گا۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->