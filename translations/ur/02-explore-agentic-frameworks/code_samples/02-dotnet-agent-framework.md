# 🔍 Microsoft Agent Framework کی تلاش — بنیادی ایجنٹ (.NET)

## 📋 سیکھنے کے مقاصد

یہ مثال .NET میں ایک بنیادی ایجنٹ کے نفاذ کے ذریعے Microsoft Agent Framework کے بنیادی تصورات کا جائزہ لیتی ہے۔ آپ ایجنٹ پر مبنی بنیادی طریقے سیکھیں گے اور سمجھیں گے کہ ذہین ایجنٹس اندرونی طور پر کیسے کام کرتے ہیں، C# # اور .NET ایکو سسٹم کا استعمال کرتے ہوئے۔

### آپ کیا دریافت کریں گے

- 🏗️ **ایجنٹ کا ڈھانچہ**: .NET میں AI ایجنٹس کی بنیادی ساخت کو سمجھنا
- 🛠️ **ٹولز کا انضمام**: ایجنٹس صلاحیتیں بڑھانے کے لیے بیرونی فنکشنز کیسے استعمال کرتے ہیں  
- 💬 **گفتگو کا بہاؤ**: سیشن مینجمنٹ کے ذریعے متعدد مراحل پر مشتمل گفتگو اور سیاق و سباق کا انتظام
- 🔧 **ترتیب کی وضعیں**: .NET میں ایجنٹ کی ترتیب اور انتظام کے بہترین طریقے

## 🎯 زیرِ مطالعہ اہم تصورات

### ایجنٹ پر مبنی فریم ورک کے اصول

- **خود مختاری**: .NET AI تجریدات کا استعمال کرتے ہوئے ایجنٹس آزادانہ فیصلے کیسے کرتے ہیں
- **ردِعمل**: ماحولیاتی تبدیلیوں اور صارف کے اِن پٹس پر ردِعمل دینا
- **پیش قدمی**: اہداف اور سیاق و سباق کی بنیاد پر پہل کرنا
- **سماجی صلاحیت**: ایجنٹ سیشنز کے ذریعے قدرتی زبان میں تعامل

### تکنیکی اجزا

- **AIAgent**: ایجنٹ کی بنیادی آرکیسٹریشن اور گفتگو کا انتظام (.NET)
- **ٹول فنکشنز**: ایجنٹ کی صلاحیتوں کو بڑھانا، C# طریقوں اور اوصاف کے ذریعے
- **Microsoft Foundry کا انضمام**: Microsoft Foundry Responses API کے ذریعے زبان کے ماڈلز سے فائدہ اٹھانا
- **محفوظ ترتیب**: ماحولیاتی متغیرات پر مبنی اینڈ پوائنٹ کا انتظام

## 🔧 تکنیکی اسٹیک

### بنیادی ٹیکنالوجیز

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) کا انضمام
- Azure.AI.Projects کلائنٹ کے طریقے
- پروسیس کے ماحول سے ماحولیاتی متغیرات پر مبنی ترتیب

### ایجنٹ کی صلاحیتیں

- قدرتی زبان کو سمجھنا اور تخلیق کرنا
- فنکشن کالنگ اور ٹولز کا استعمال، C# اوصاف کے ساتھ
- گفتگو کے سیشنز کے ذریعے سیاق و سباق سے باخبر جوابات
- ڈیپینڈنسی اِن جیکشن کے طریقوں کے ساتھ قابلِ توسیع آرکیٹیکچر

## 📚 فریم ورک کا موازنہ

یہ مثال دوسرے ایجنٹ پر مبنی فریم ورکس کے مقابلے میں Microsoft Agent Framework کے طریقۂ کار کو ظاہر کرتی ہے:

| خصوصیت | Microsoft Agent Framework | دیگر فریم ورکس |
|---------|-------------------------|------------------|
| **انضمام** | Microsoft ایکو سسٹم میں مقامی طور پر مربوط | مختلف درجوں کی مطابقت |
| **سادگی** | سادہ اور بدیہی API | اکثر پیچیدہ سیٹ اپ |
| **قابلِ توسیع ہونا** | آسان ٹول انضمام | فریم ورک پر منحصر |
| **انٹرپرائز کے لیے تیار** | پروڈکشن کے لیے بنایا گیا | فریم ورک کے لحاظ سے مختلف |

## 🚀 آغاز کریں

اس نمونے میں ایجنٹس پروسیس کے اندر چلتے ہیں۔ ماڈل سے نتائج حاصل کرنے کے لیے وہ پروجیکٹ کے Responses API کو کال کرتے ہیں؛ یہ Foundry میں رجسٹر شدہ ایجنٹ ورژنز نہیں ہیں۔ پن کردہ SDK پیکیجز میں Responses اور ٹولز کی بعض اقسام کو تجرباتی نشان زد کیا گیا ہے؛ مثالیں ان تشخیصی پیغامات کے لیے واضح طور پر رضامندی ظاہر کرتی ہیں۔

### ضروریات

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) یا اس سے اعلیٰ ورژن
- ایک [Azure سبسکرپشن](https://azure.microsoft.com/free/) جس میں Microsoft Foundry پروجیکٹ اور Responses کو سپورٹ کرنے والی ماڈل ڈیپلائمنٹ ہو
- یہ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — اس کے ساتھ سائن اِن کریں `az login`

### درکار ماحولیاتی متغیرات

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

یا dotnet CLI استعمال کرتے ہوئے:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

مکمل کوڈ کے لیے [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) دیکھیں۔

## 🎓 اہم نکات

1. **ایجنٹ کا ڈھانچہ**: Microsoft Agent Framework، .NET میں AI ایجنٹس بنانے کے لیے صاف ستھرا اور ٹائپ سیف طریقہ فراہم کرتا ہے
2. **ٹولز کا انضمام**: ایسے فنکشنز جنہیں اس سے مزین کیا گیا ہو `[Description]` اوصاف ایجنٹ کے لیے دستیاب ٹولز بن جاتے ہیں
3. **گفتگو کا سیاق و سباق**: سیشن مینجمنٹ، مکمل سیاق و سباق کی آگاہی کے ساتھ متعدد مراحل پر مشتمل گفتگو ممکن بناتا ہے
4. **ترتیب کا انتظام**: ماحولیاتی متغیرات اور اسناد کا محفوظ انتظام .NET کے بہترین طریقوں کے مطابق ہے
5. **Microsoft Foundry Responses API**: ایجنٹ، Azure.AI.Projects SDK کے ذریعے Microsoft Foundry Responses API استعمال کرتا ہے

## 🔗 اضافی وسائل

- [Microsoft Agent Framework کی دستاویزات](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->