# 🌍 Microsoft Agent Framework کے ساتھ AI ٹریول ایجنٹ (.NET)

## 📋 منظرنامے کا جائزہ

یہ مثال دکھاتی ہے کہ .NET کے لیے Microsoft Agent Framework استعمال کرتے ہوئے ایک ذہین سفری منصوبہ بندی کرنے والا ایجنٹ کیسے بنایا جائے۔ یہ ایجنٹ دنیا بھر میں بے ترتیب مقامات کے لیے ذاتی نوعیت کے ایک روزہ سفری پروگرام خودکار طور پر تیار کر سکتا ہے۔

### اہم صلاحیتیں:

- 🎲 **بے ترتیب منزل کا انتخاب**: چھٹیاں گزارنے کی جگہیں منتخب کرنے کے لیے حسب ضرورت ٹول استعمال کرتا ہے
- 🗺️ **ذہین سفری منصوبہ بندی**: ہر دن کے لیے تفصیلی سفری پروگرام تیار کرتا ہے
- 🔄 **حقیقی وقت میں اسٹریمنگ**: فوری اور اسٹریمنگ، دونوں طرح کے جوابات کی معاونت کرتا ہے
- 🛠️ **حسب ضرورت ٹولز کا انضمام**: دکھاتا ہے کہ ایجنٹ کی صلاحیتوں کو کیسے وسعت دی جائے

## 🔧 تکنیکی ساخت

### بنیادی ٹیکنالوجیز

- **Microsoft Agent Framework**: .NET میں AI ایجنٹ تیار کرنے کے لیے جدید ترین نفاذ
- **Microsoft Foundry (Responses API)**: ماڈل انفرنس کے لیے Microsoft Foundry Responses API استعمال کرتا ہے
- **Azure Identity**: محفوظ سائن اِن بذریعہ `AzureCliCredential` (`az login`)
- **محفوظ کنفیگریشن**: ماحول پر مبنی اینڈ پوائنٹ مینجمنٹ

### اہم اجزا

1. **AIAgent**: مرکزی ایجنٹ آرکیسٹریٹر جو گفتگو کے بہاؤ کو سنبھالتا ہے
2. **حسب ضرورت ٹولز**: `GetRandomDestination()` فنکشن جو ایجنٹ کے لیے دستیاب ہے
3. **Responses کلائنٹ**: Microsoft Foundry Responses پر مبنی گفتگو کا انٹرفیس
4. **اسٹریمنگ کی معاونت**: حقیقی وقت میں جواب تیار کرنے کی صلاحیتیں

### انضمام کا طریقہ

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 شروعات

اس نمونے میں ایجنٹس اسی عمل کے اندر چلتے ہیں۔ وہ ماڈل انفرنس کے لیے پروجیکٹ Responses API کو کال کرتے ہیں؛ یہ Foundry میں رجسٹر شدہ ایجنٹ ورژنز نہیں ہیں۔ پن کیے گئے SDK پیکیجز میں Responses اور ٹولز کی کچھ اقسام کو تجرباتی قرار دیا گیا ہے؛ مثالیں ان تشخیصی پیغامات کو واضح طور پر فعال کرتی ہیں۔

### شرائط

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) یا اس سے جدید
- ایک [Azure سبسکرپشن](https://azure.microsoft.com/free/) جس میں Microsoft Foundry پروجیکٹ اور Responses کو سپورٹ کرنے والی ماڈل ڈیپلائمنٹ ہو
- یہ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — اس کے ذریعے سائن اِن کریں `az login`

### درکار ماحول کے متغیرات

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

### نمونے کا کوڈ

کوڈ کی مثال چلانے کے لیے،

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

یا dotnet CLI استعمال کرتے ہوئے:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

مکمل کوڈ کے لیے [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) دیکھیں۔

## 🎓 اہم نکات

1. **ایجنٹ کی ساخت**: Microsoft Agent Framework، .NET میں AI ایجنٹس بنانے کے لیے ایک صاف ستھرا اور قسموں کے لحاظ سے محفوظ طریقہ فراہم کرتا ہے
2. **ٹولز کا انضمام**: ایسے فنکشنز جنہیں `[Description]` خصوصیات کے ساتھ نشان زد کیا گیا ہو، ایجنٹ کے لیے دستیاب ٹولز بن جاتے ہیں
3. **کنفیگریشن کا انتظام**: ماحول کے متغیرات اور محفوظ اسناد کا انتظام .NET کے بہترین طریقوں کے مطابق ہیں
4. **Microsoft Foundry Responses API**: ایجنٹ Azure.AI.Projects SDK کے ذریعے Microsoft Foundry Responses API استعمال کرتا ہے

## 🔗 اضافی وسائل

- [Microsoft Agent Framework کی دستاویزات](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET سنگل فائل ایپس](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->