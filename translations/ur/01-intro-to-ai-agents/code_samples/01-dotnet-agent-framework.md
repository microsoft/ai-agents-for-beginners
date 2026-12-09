# 🌍 Microsoft Agent Framework کے ساتھ AI ٹریول ایجنٹ (.NET)

## 📋 منظرنامے کا جائزہ

یہ مثال دکھاتی ہے کہ .NET کے لیے Microsoft Agent Framework استعمال کرتے ہوئے ایک ذہین سفری منصوبہ ساز ایجنٹ کیسے بنایا جائے۔ ایجنٹ دنیا بھر میں بے ترتیب منتخب کردہ مقامات کے لیے خودکار طور پر ذاتی نوعیت کے ایک روزہ سفری منصوبے بنا سکتا ہے۔

### اہم صلاحیتیں:

- 🎲 **بے ترتیب منزل کا انتخاب**: چھٹیوں کے مقامات منتخب کرنے کے لیے ایک حسبِ ضرورت ٹول استعمال کرتا ہے
- 🗺️ **ذہین سفری منصوبہ بندی**: ہر دن کے لیے تفصیلی سفری منصوبے بناتا ہے
- 🔄 **حقیقی وقت میں اسٹریمنگ**: فوری اور اسٹریمنگ، دونوں طرح کے جوابات کی معاونت کرتا ہے
- 🛠️ **حسبِ ضرورت ٹول کا انضمام**: دکھاتا ہے کہ ایجنٹ کی صلاحیتوں کو کیسے بڑھایا جائے

## 🔧 تکنیکی ساخت

### بنیادی ٹیکنالوجیز

- **Microsoft Agent Framework**: AI ایجنٹ کی تیاری کے لیے .NET کا تازہ ترین نفاذ
- **Microsoft Foundry (Responses API)**: ماڈل سے نتائج حاصل کرنے کے لیے Microsoft Foundry Responses API استعمال کرتا ہے
- **Azure Identity**: محفوظ سائن اِن بذریعہ `AzureCliCredential` (`az login`)
- **محفوظ کنفیگریشن**: ماحولیاتی متغیرات پر مبنی اینڈ پوائنٹ کا انتظام

### اہم اجزا

1. **AIAgent**: ایجنٹ کا مرکزی آرکسٹریٹر جو گفتگو کے بہاؤ کو سنبھالتا ہے
2. **حسبِ ضرورت ٹولز**: `GetRandomDestination()` فنکشن ایجنٹ کے لیے دستیاب ہے
3. **Responses Client**: Microsoft Foundry Responses پر مبنی گفتگو کا انٹرفیس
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

## 🚀 آغاز

اس نمونے کے ایجنٹس اسی پراسیس میں چلتے ہیں۔ وہ ماڈل سے نتائج حاصل کرنے کے لیے پروجیکٹ کی Responses API کو کال کرتے ہیں؛ یہ Foundry میں رجسٹرڈ ایجنٹ ورژنز نہیں ہیں۔ مقررہ ورژنز والے SDK پیکجز، Responses اور ٹول کی بعض اقسام کو تجرباتی قرار دیتے ہیں؛ مثالیں ان تشخیصی انتباہات کو صراحت کے ساتھ قبول کرتی ہیں۔

### پیشگی تقاضے

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) یا اس سے نیا ورژن
- ایک [Azure سبسکرپشن](https://azure.microsoft.com/free/) جس میں Microsoft Foundry پروجیکٹ اور Responses کی معاونت کرنے والا ماڈل ڈیپلائمنٹ ہو
- یہ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — سائن اِن کریں بذریعہ `az login`

### مطلوبہ ماحولیاتی متغیرات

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

### نمونہ کوڈ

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

دیکھیں [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) مکمل کوڈ کے لیے۔

## 🎓 اہم نکات

1. **ایجنٹ کی ساخت**: Microsoft Agent Framework، .NET میں AI ایجنٹس بنانے کے لیے ایک واضح اور ٹائپ سیف طریقہ فراہم کرتا ہے
2. **ٹول کا انضمام**: وہ فنکشنز جن پر `[Description]` صفات لگائی گئی ہوں، ایجنٹ کے لیے دستیاب ٹولز بن جاتے ہیں
3. **کنفیگریشن کا انتظام**: ماحولیاتی متغیرات اور اسناد کو محفوظ طریقے سے سنبھالنے میں .NET کے بہترین طریقوں کی پیروی کی جاتی ہے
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