---
name: microsoft-docs
---
# Microsoft Docs

مهارة بحث في منظومة تقنيات Microsoft. تشمل learn.microsoft.com والوثائق الموجودة خارجها (مستودعات VS Code وGitHub وAspire وAgent Framework).

---

## الافتراضي: Microsoft Learn MCP

استخدم هذه الأدوات لكل ما يتعلق بـ **محتوى learn.microsoft.com** — Azure و.NET وM365 وPower Platform وAgent Framework وSemantic Kernel وWindows وغيرها. هذه هي الأداة الأساسية للغالبية العظمى من الاستفسارات المتعلقة بوثائق Microsoft.

| الأداة | الغرض |
|------|---------|
| `microsoft_docs_search` | البحث في learn.microsoft.com — المفاهيم والأدلة والبرامج التعليمية والإعدادات |
| `microsoft_code_sample_search` | العثور على مقتطفات برمجية عملية من وثائق Learn. مرّر `language` (`python`, `csharp`، وما إلى ذلك) للحصول على أفضل النتائج |
| `microsoft_docs_fetch` | الحصول على المحتوى الكامل لصفحة من عنوان URL محدد (عندما لا تكون مقتطفات البحث كافية) |

استخدم `microsoft_docs_fetch` بعد البحث عندما تحتاج إلى برامج تعليمية كاملة أو جميع خيارات الإعداد، أو عندما تكون مقتطفات البحث مبتورة.

---

## استثناءات: متى تستخدم أدوات أخرى

توجد الفئات التالية **خارج** learn.microsoft.com. استخدم الأداة المحددة بدلاً من ذلك.

### Aspire — استخدم Aspire MCP Server (المفضّل) أو Context7

توجد وثائق Aspire على **aspire.dev**, وليس على Learn. تعتمد أفضل أداة على إصدار Aspire CLI لديك:

**CLI 13.2+** (موصى به) — يتضمن خادم Aspire MCP أدوات مضمّنة للبحث في الوثائق:

| أداة MCP | الوصف |
|----------|-------------|
| `list_docs` | يسرد جميع الوثائق المتاحة على aspire.dev |
| `search_docs` | بحث معجمي موزون عبر محتوى aspire.dev |
| `get_doc` | استرجاع مستند محدد باستخدام المعرّف النصي (slug) |

هذه الأدوات مضمنة في Aspire CLI 13.2 ([طلب السحب #14028](https://github.com/microsoft/aspire/pull/14028)). للتحديث: `aspire update --self --channel daily`.

**CLI 13.1** — يوفر خادم MCP إمكانية البحث عن عمليات التكامل (`list_integrations`, `get_integration_docs`) لكن **لا يوفر** البحث في الوثائق. استخدم Context7 بديلاً لذلك:

| معرّف المكتبة | يُستخدم في |
|---|---|
| `/microsoft/aspire.dev` | الأساسي — الأدلة وعمليات التكامل ومرجع CLI والنشر |
| `/microsoft/aspire` | مصدر وقت التشغيل — تفاصيل واجهة API الداخلية وتفاصيل التنفيذ |
| `/communitytoolkit/aspire` | عمليات تكامل المجتمع — Go وJava وNode.js وOllama |

### VS Code — استخدم Context7

توجد وثائق VS Code على **code.visualstudio.com**, وليس على Learn.

| معرّف المكتبة | يُستخدم في |
|---|---|
| `/websites/code_visualstudio` | وثائق المستخدم — الإعدادات والميزات وتصحيح الأخطاء والتطوير عن بُعد |
| `/websites/code_visualstudio_api` | واجهة API للإضافات — عروض الويب وTreeViews والأوامر ونقاط المساهمة |

### GitHub — استخدم Context7

توجد وثائق GitHub على **docs.github.com** و **cli.github.com**.

| معرّف المكتبة | يُستخدم في |
|---|---|
| `/websites/github_en` | Actions وAPI والمستودعات والأمان والإدارة وCopilot |
| `/websites/cli_github` | واجهة سطر أوامر GitHub (`gh`) الأوامر والخيارات |

### Agent Framework — استخدم Learn MCP وContext7

توجد البرامج التعليمية لـ Agent Framework على learn.microsoft.com (استخدم `microsoft_docs_search`)، لكن **مستودع GitHub** يحتوي على تفاصيل على مستوى API غالباً ما تكون أحدث من الوثائق المنشورة — ولا سيما مرجع DevUI REST API وخيارات CLI والتكامل مع .NET.

| معرّف المكتبة | يُستخدم في |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | البرامج التعليمية — أدلة DevUI والتتبّع وتنسيق سير العمل |
| `/microsoft/agent-framework` | تفاصيل API — نقاط نهاية DevUI REST وخيارات CLI والمصادقة و.NET `AddDevUI`/`MapDevUI` |

**نصيحة DevUI:** استعلم من مصدر موقع Learn عن أدلة «كيفية الاستخدام»، ثم من مصدر المستودع للحصول على تفاصيل محددة على مستوى API (مخططات نقاط النهاية وإعداد الوكيل ورموز المصادقة).

---

## إعداد Context7

لكل استعلام في Context7، حلّل معرّف المكتبة أولاً (مرة واحدة في كل جلسة):

1. استدعِ `mcp_context7_resolve-library-id` باستخدام اسم التقنية
2. استدعِ `mcp_context7_query-docs` باستخدام معرّف المكتبة المُعاد واستعلام محدد

---

## كتابة استعلامات فعّالة

كن محدداً — أدرج الإصدار والهدف واللغة:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

أدرج السياق:
- **الإصدار** عند الحاجة (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **الهدف من المهمة** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **اللغة** للوثائق متعددة اللغات (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->