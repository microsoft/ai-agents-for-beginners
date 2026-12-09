# 🔍 Microsoft Agent Framework کا جائزہ - بنیادی ایجنٹ (.NET)

## 📋 سیکھنے کے مقاصد

یہ مثال .NET میں ایک بنیادی ایجنٹ کے نفاذ کے ذریعے Microsoft Agent Framework کے بنیادی تصورات کا جائزہ لیتی ہے۔ آپ بنیادی ایجنٹک پیٹرنز سیکھیں گے اور سمجھیں گے کہ C# اور .NET ایکوسسٹم کے تحت ذہین ایجنٹس کیسے کام کرتے ہیں۔

### آپ کیا دریافت کریں گے

- 🏗️ **ایجنٹ آرکیٹیکچر**: .NET میں AI ایجنٹس کی بنیادی ساخت کو سمجھنا
- 🛠️ **ٹول انٹیگریشن**: ایجنٹس صلاحیتوں کو بڑھانے کے لیے بیرونی فنکشنز کیسے استعمال کرتے ہیں  
- 💬 **گفتگو کا بہاؤ**: سیشن مینجمنٹ کے ذریعے متعدد ادوار پر مشتمل گفتگو اور سیاق و سباق کا انتظام
- 🔧 **کنفیگریشن پیٹرنز**: .NET میں ایجنٹ کی ترتیب اور مینجمنٹ کے بہترین طریقے

## 🎯 شامل کلیدی تصورات

### ایجنٹک فریم ورک کے اصول

- **خود مختاری**: .NET AI تجریدات استعمال کرتے ہوئے ایجنٹس آزادانہ فیصلے کیسے کرتے ہیں
- **ردِعمل**: ماحول کی تبدیلیوں اور صارف کے اِن پٹس پر ردِعمل دینا
- **فعالیت**: اہداف اور سیاق و سباق کی بنیاد پر پہل کرنا
- **سماجی صلاحیت**: ایجنٹ سیشنز کے ذریعے فطری زبان میں تعامل کرنا

### تکنیکی اجزا

- **AIAgent**: ایجنٹ کی بنیادی آرکیسٹریشن اور گفتگو کا انتظام (.NET)
- **ٹول فنکشنز**: C# میتھڈز اور ایٹریبیوٹس کے ذریعے ایجنٹ کی صلاحیتوں میں اضافہ
- **Microsoft Foundry انٹیگریشن**: Microsoft Foundry Responses API کے ذریعے زبان کے ماڈلز سے فائدہ اٹھانا
- **محفوظ کنفیگریشن**: ماحول پر مبنی اینڈ پوائنٹ مینجمنٹ

## 🔧 تکنیکی اسٹیک

### بنیادی ٹیکنالوجیز

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) انٹیگریشن
- Azure.AI.Projects کلائنٹ پیٹرنز
- پروسیس کے ماحول سے ماحول پر مبنی کنفیگریشن

### ایجنٹ کی صلاحیتیں

- فطری زبان کو سمجھنا اور تیار کرنا
- C# ایٹریبیوٹس کے ساتھ فنکشن کالنگ اور ٹول کا استعمال
- گفتگو کے سیشنز کے ساتھ سیاق و سباق سے باخبر جوابات
- ڈیپینڈنسی انجیکشن پیٹرنز کے ساتھ قابلِ توسیع آرکیٹیکچر

## 📚 فریم ورک کا موازنہ

یہ مثال دیگر ایجنٹک فریم ورکس کے مقابلے میں Microsoft Agent Framework کا طریقۂ کار دکھاتی ہے:

| خصوصیت | Microsoft Agent Framework | دیگر فریم ورکس |
|---------|-------------------------|------------------|
| **انٹیگریشن** | مقامی Microsoft ایکوسسٹم | مختلف نوعیت کی مطابقت |
| **سادگی** | صاف ستھرا، بدیہی API | اکثر پیچیدہ سیٹ اپ |
| **قابلِ توسیع ہونا** | آسان ٹول انٹیگریشن | فریم ورک پر منحصر |
| **انٹرپرائز کے لیے تیار** | پروڈکشن کے لیے تیار کردہ | فریم ورک کے لحاظ سے مختلف |

## 🚀 آغاز کریں

اس نمونے میں ایجنٹس پروسیس کے اندر چلتے ہیں۔ وہ ماڈل انفیرنس کے لیے پروجیکٹ Responses API کو کال کرتے ہیں؛ یہ Foundry میں رجسٹرڈ ایجنٹ ورژنز نہیں ہیں۔ پن کردہ SDK پیکیجز میں Responses اور ٹول کی کچھ اقسام کو تجرباتی قرار دیا گیا ہے؛ مثالوں میں ان تشخیصی پیغامات کے لیے واضح طور پر opt in کیا گیا ہے۔

### پیشگی ضروریات

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) یا اس سے زیادہ
- Microsoft Foundry پروجیکٹ اور Responses کو سپورٹ کرنے والی ماڈل ڈیپلائمنٹ کے ساتھ ایک [Azure سبسکرپشن](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login` کے ساتھ سائن اِن کریں

### مطلوبہ ماحول کے متغیرات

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

یا dotnet CLI استعمال کرتے ہوئے:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

مکمل کوڈ کے لیے [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) دیکھیں۔

## 🎓 اہم نکات

1. **ایجنٹ آرکیٹیکچر**: Microsoft Agent Framework .NET میں AI ایجنٹس بنانے کے لیے ایک صاف ستھرا، ٹائپ سیف طریقۂ کار فراہم کرتا ہے
2. **ٹول انٹیگریشن**: `[Description]` ایٹریبیوٹس سے مزین فنکشنز ایجنٹ کے لیے دستیاب ٹولز بن جاتے ہیں
3. **گفتگو کا سیاق و سباق**: سیشن مینجمنٹ مکمل سیاق و سباق کی آگاہی کے ساتھ متعدد ادوار پر مشتمل گفتگو ممکن بناتی ہے
4. **کنفیگریشن مینجمنٹ**: ماحول کے متغیرات اور محفوظ اسناد کا انتظام .NET کے بہترین طریقوں کے مطابق ہے
5. **Microsoft Foundry Responses API**: ایجنٹ Azure.AI.Projects SDK کے ذریعے Microsoft Foundry Responses API استعمال کرتا ہے

## 🔗 اضافی وسائل

- [Microsoft Agent Framework دستاویزات](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET سنگل فائل ایپس](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->