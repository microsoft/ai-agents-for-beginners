# 🔍 استكشاف Microsoft Agent Framework - وكيل أساسي (.NET)

## 📋 أهداف التعلّم

يستكشف هذا المثال المفاهيم الأساسية لـ Microsoft Agent Framework من خلال تنفيذ وكيل أساسي في .NET. ستتعرّف على الأنماط الأساسية للأنظمة الوكيلة، وستفهم كيفية عمل الوكلاء الأذكياء من الداخل باستخدام C# ومنظومة .NET.

### ما ستكتشفه

- 🏗️ **بنية الوكيل**: فهم الهيكل الأساسي لوكلاء الذكاء الاصطناعي في .NET
- 🛠️ **تكامل الأدوات**: كيفية استخدام الوكلاء للدوال الخارجية لتوسيع الإمكانات  
- 💬 **تدفّق المحادثة**: إدارة المحادثات متعددة الأدوار والسياق باستخدام إدارة الجلسات
- 🔧 **أنماط التكوين**: أفضل الممارسات لإعداد الوكلاء وإدارتها في .NET

## 🎯 المفاهيم الأساسية التي يتناولها المثال

### مبادئ الأطر الوكيلة

- **الاستقلالية**: كيفية اتخاذ الوكلاء قرارات مستقلة باستخدام تجريدات الذكاء الاصطناعي في .NET
- **التفاعلية**: الاستجابة للتغيّرات البيئية ومدخلات المستخدم
- **الاستباقية**: المبادرة إلى اتخاذ الإجراءات استنادًا إلى الأهداف والسياق
- **القدرة الاجتماعية**: التفاعل بلغة طبيعية من خلال جلسات الوكلاء

### المكوّنات التقنية

- **AIAgent**: التنسيق الأساسي للوكلاء وإدارة المحادثات (.NET)
- **دوال الأدوات**: توسيع إمكانات الوكلاء باستخدام أساليب C# وسماتها
- **التكامل مع Microsoft Foundry**: الاستفادة من نماذج اللغة عبر واجهة Responses API في Microsoft Foundry
- **التكوين الآمن**: إدارة نقاط النهاية بالاستناد إلى البيئة

## 🔧 المجموعة التقنية

### التقنيات الأساسية

- Microsoft Agent Framework (.NET)
- التكامل مع Microsoft Foundry (Responses API)
- أنماط عميل Azure.AI.Projects
- التكوين بالاستناد إلى البيئة من بيئة العملية

### إمكانات الوكيل

- فهم اللغة الطبيعية وتوليدها
- استدعاء الدوال واستخدام الأدوات باستخدام سمات C#
- استجابات تراعي السياق باستخدام جلسات المحادثة
- بنية قابلة للتوسيع باستخدام أنماط حقن التبعيات

## 📚 مقارنة الأطر

يوضّح هذا المثال نهج Microsoft Agent Framework مقارنةً بالأطر الوكيلة الأخرى:

| الميزة | Microsoft Agent Framework | أطر أخرى |
|---------|-------------------------|------------------|
| **التكامل** | منظومة Microsoft الأصلية | توافق متفاوت |
| **البساطة** | واجهة برمجية نظيفة وبديهية | إعداد معقّد في كثير من الأحيان |
| **قابلية التوسّع** | تكامل سهل للأدوات | يعتمد على الإطار |
| **جاهزية المؤسسات** | مصمم للاستخدام في الإنتاج | تختلف باختلاف الإطار |

## 🚀 البدء

تعمل الوكلاء في هذا النموذج داخل العملية. وتستدعي واجهة Responses API الخاصة بالمشروع لاستدلال النموذج؛ وهي ليست إصدارات وكلاء مسجّلة في Foundry. تشير حزم SDK المثبّتة إلى أن بعض أنواع Responses والأدوات تجريبية؛ وتُفعّل الأمثلة صراحةً التشخيصات المتعلقة بها.

### المتطلبات الأساسية

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) أو إصدار أحدث
- [اشتراك Azure](https://azure.microsoft.com/free/) يتضمن مشروع Microsoft Foundry ونشر نموذج يدعم Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — سجّل الدخول باستخدام `az login`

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

أو باستخدام واجهة سطر الأوامر dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

راجع [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) للاطّلاع على التعليمات البرمجية كاملةً.

## 🎓 أهم النقاط المستفادة

1. **بنية الوكيل**: يوفر Microsoft Agent Framework نهجًا واضحًا وآمنًا من حيث الأنواع لبناء وكلاء الذكاء الاصطناعي في .NET
2. **تكامل الأدوات**: تصبح الدوال المزينة بسمات `[Description]` أدوات متاحة للوكيل
3. **سياق المحادثة**: تتيح إدارة الجلسات إجراء محادثات متعددة الأدوار مع مراعاة السياق بالكامل
4. **إدارة التكوين**: تتبع متغيرات البيئة والتعامل الآمن مع بيانات الاعتماد أفضل ممارسات .NET
5. **واجهة Responses API في Microsoft Foundry**: يستخدم الوكيل واجهة Responses API في Microsoft Foundry من خلال Azure.AI.Projects SDK

## 🔗 موارد إضافية

- [وثائق Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [حزم SDK لـ Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [تطبيقات .NET ذات الملف الواحد](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->