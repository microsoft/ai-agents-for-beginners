# 🌍 وكيل سفر بالذكاء الاصطناعي باستخدام Microsoft Agent Framework (.NET)

## 📋 نظرة عامة على السيناريو

يوضح هذا المثال كيفية إنشاء وكيل ذكي لتخطيط السفر باستخدام Microsoft Agent Framework لـ .NET. يمكن للوكيل إنشاء برامج رحلات يومية مخصصة تلقائيًا لوجهات عشوائية حول العالم.

### الإمكانات الرئيسية:

- 🎲 **اختيار وجهة عشوائية**: يستخدم أداة مخصصة لاختيار وجهات العطلات
- 🗺️ **تخطيط ذكي للرحلات**: ينشئ برامج رحلات مفصلة يومًا بيوم
- 🔄 **بث في الوقت الفعلي**: يدعم الاستجابات الفورية واستجابات البث
- 🛠️ **تكامل الأدوات المخصصة**: يوضح كيفية توسيع إمكانات الوكيل

## 🔧 البنية التقنية

### التقنيات الأساسية

- **Microsoft Agent Framework**: أحدث تطبيق لـ .NET لتطوير وكلاء الذكاء الاصطناعي
- **Microsoft Foundry (Responses API)**: يستخدم واجهة Responses API الخاصة بـ Microsoft Foundry للاستدلال بالنموذج
- **Azure Identity**: تسجيل دخول آمن عبر `AzureCliCredential` (`az login`)
- **تكوين آمن**: إدارة نقاط النهاية بالاعتماد على البيئة

### المكونات الرئيسية

1. **AIAgent**: المنسق الرئيسي للوكيل الذي يتولى إدارة تدفق المحادثة
2. **الأدوات المخصصة**: دالة `GetRandomDestination()` المتاحة للوكيل
3. **Responses Client**: واجهة محادثة تستند إلى Microsoft Foundry Responses
4. **دعم البث**: إمكانات إنشاء الاستجابات في الوقت الفعلي

### نمط التكامل

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 بدء الاستخدام

تعمل الوكلاء في هذه العينة داخل العملية. وهي تستدعي واجهة Responses API الخاصة بالمشروع للاستدلال بالنموذج؛ وليست إصدارات وكلاء مسجلة في Foundry. تشير حزم SDK المثبتة إلى أن بعض أنواع Responses والأدوات تجريبية؛ وتسمح الأمثلة باستخدام هذه التشخيصات صراحةً.

### المتطلبات الأساسية

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) أو إصدار أحدث
- [اشتراك Azure](https://azure.microsoft.com/free/) مع مشروع Microsoft Foundry وعمليات نشر لنموذج يدعم Responses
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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

أو باستخدام dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

راجع [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) للاطلاع على التعليمات البرمجية كاملةً.

## 🎓 أبرز النقاط

1. **بنية الوكيل**: يوفر Microsoft Agent Framework نهجًا واضحًا وآمنًا من حيث الأنواع لإنشاء وكلاء الذكاء الاصطناعي في .NET
2. **تكامل الأدوات**: تصبح الدوال المزينة بسمات `[Description]` أدوات متاحة للوكيل
3. **إدارة التكوين**: تتبع متغيرات البيئة والتعامل الآمن مع بيانات الاعتماد أفضل ممارسات .NET
4. **Microsoft Foundry Responses API**: يستخدم الوكيل واجهة Microsoft Foundry Responses API عبر Azure.AI.Projects SDK

## 🔗 موارد إضافية

- [وثائق Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [حزم SDK الخاصة بـ Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [تطبيقات .NET أحادية الملف](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->