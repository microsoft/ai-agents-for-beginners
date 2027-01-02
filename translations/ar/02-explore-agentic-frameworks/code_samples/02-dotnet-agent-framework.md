# 🔍 استكشاف Microsoft Agent Framework - وكيل أساسي (.NET)

## 📋 أهداف التعلّم

يستكشف هذا المثال المفاهيم الأساسية لـ Microsoft Agent Framework من خلال تنفيذ وكيل أساسي في .NET. ستتعرّف على الأنماط الأساسية للوكلاء، وتفهم كيفية عمل الوكلاء الأذكياء من الداخل باستخدام C# ومنظومة .NET.

### ما ستتعرّف عليه

- 🏗️ **بنية الوكيل**: فهم البنية الأساسية لوكلاء الذكاء الاصطناعي في .NET
- 🛠️ **تكامل الأدوات**: كيفية استخدام الوكلاء للدوال الخارجية لتوسيع قدراتهم  
- 💬 **تدفّق المحادثة**: إدارة المحادثات متعددة الأدوار والسياق باستخدام إدارة الجلسات
- 🔧 **أنماط التهيئة**: أفضل الممارسات لإعداد الوكلاء وإدارتهم في .NET

## 🎯 المفاهيم الأساسية التي يغطيها المثال

### مبادئ أطر عمل الوكلاء

- **الاستقلالية**: كيفية اتخاذ الوكلاء قرارات مستقلة باستخدام تجريدات الذكاء الاصطناعي في .NET
- **التفاعلية**: الاستجابة للتغيّرات في البيئة ومدخلات المستخدم
- **الاستباقية**: المبادرة بالتصرف استنادًا إلى الأهداف والسياق
- **القدرة على التواصل**: التفاعل باللغة الطبيعية عبر جلسات الوكلاء

### المكوّنات التقنية

- **AIAgent**: تنسيق الوكيل الأساسي وإدارة المحادثات (.NET)
- **دوال الأدوات**: توسيع قدرات الوكيل باستخدام C# الأساليب والسمات
- **التكامل مع Microsoft Foundry**: الاستفادة من نماذج اللغة عبر Responses API في Microsoft Foundry
- **التهيئة الآمنة**: إدارة نقاط النهاية استنادًا إلى البيئة

## 🔧 الحزمة التقنية

### التقنيات الأساسية

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) التكامل
- أنماط استخدام عميل Azure.AI.Projects
- التهيئة استنادًا إلى متغيرات بيئة العملية

### قدرات الوكيل

- فهم اللغة الطبيعية وتوليدها
- استدعاء الدوال واستخدام الأدوات باستخدام C# السمات
- استجابات تراعي السياق باستخدام جلسات المحادثة
- بنية قابلة للتوسيع باستخدام أنماط حقن التبعيات

## 📚 مقارنة أطر العمل

يوضح هذا المثال نهج Microsoft Agent Framework مقارنةً بأطر عمل الوكلاء الأخرى:

| الميزة | Microsoft Agent Framework | أطر العمل الأخرى |
|---------|-------------------------|------------------|
| **التكامل** | تكامل أصيل مع منظومة Microsoft | توافق متفاوت |
| **البساطة** | واجهة برمجة تطبيقات واضحة وبديهية | إعداد معقد في كثير من الأحيان |
| **قابلية التوسّع** | تكامل سهل للأدوات | يعتمد على إطار العمل |
| **جاهزية المؤسسات** | مصمم للاستخدام في بيئات الإنتاج | يختلف باختلاف إطار العمل |

## 🚀 البدء

تعمل الوكلاء في هذا النموذج ضمن العملية نفسها. وهي تستدعي Responses API للمشروع للاستدلال باستخدام النماذج؛ وليست إصدارات وكلاء مسجّلة في Foundry. وتُصنّف حزم SDK المثبّتة بعض أنواع Responses والأدوات على أنها تجريبية؛ لذلك تفعّل الأمثلة هذه التشخيصات صراحةً.

### المتطلبات الأساسية

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) أو إصدار أحدث
- و [اشتراك Azure](https://azure.microsoft.com/free/) مع مشروع Microsoft Foundry ونشر نموذج يدعم Responses
- و [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — سجّل الدخول باستخدام `az login`

### متغيرات البيئة المطلوبة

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

### نموذج التعليمات البرمجية

لتشغيل مثال التعليمات البرمجية،

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

أو باستخدام واجهة سطر أوامر dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

راجع [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) للاطلاع على الشيفرة الكاملة.

## 🎓 أبرز النقاط

1. **بنية الوكيل**: يوفر Microsoft Agent Framework نهجًا واضحًا وآمنًا من حيث الأنواع لإنشاء وكلاء الذكاء الاصطناعي في .NET
2. **تكامل الأدوات**: الدوال المزينة بـ `[Description]` السمات تصبح أدوات متاحة للوكيل
3. **سياق المحادثة**: تتيح إدارة الجلسات إجراء محادثات متعددة الأدوار مع إدراك كامل للسياق
4. **إدارة التهيئة**: تتبع متغيرات البيئة والتعامل الآمن مع بيانات الاعتماد أفضل ممارسات .NET
5. **Responses API في Microsoft Foundry**: يستخدم الوكيل Responses API في Microsoft Foundry عبر Azure.AI.Projects SDK

## 🔗 موارد إضافية

- [وثائق Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [حزم SDK الخاصة بـ Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->