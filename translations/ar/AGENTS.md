# AGENTS.md

## نظرة عامة على المشروع

يحتوي هذا المستودع على «AI Agents for Beginners»، وهي دورة تعليمية شاملة تعلّم كل ما يلزم لبناء وكلاء الذكاء الاصطناعي. تتألف الدورة من 18 درسًا (مرقمة من 00 إلى 18) تغطي الأساسيات وأنماط التصميم وأطر العمل والنشر في بيئة الإنتاج والوكلاء المحليين/على الجهاز وأمن وكلاء الذكاء الاصطناعي.

**التقنيات الرئيسية:**
- Python 3.12 فأحدث
- دفاتر Jupyter للتعلّم التفاعلي
- أطر عمل الذكاء الاصطناعي: Microsoft Agent Framework (MAF)
- المنصة السحابية: Microsoft Foundry وMicrosoft Foundry Agent Service

**البنية:**
- هيكل قائم على الدروس (مجلدات 00-18)
- يحتوي كل درس على: وثائق README وعينات من التعليمات البرمجية (دفاتر Jupyter)وصور
- دعم متعدد اللغات عبر نظام ترجمة آلي
- دفاتر Python عبر الدروس، وتستخدم بصورة أساسية Microsoft Agent Framework للأمثلة السحابية، مع استثناءات خاصة بموفّرين محددين وبيئات تشغيل محلية

## أوامر الإعداد

### المتطلبات الأساسية
- Python 3.12 أو إصدار أحدث
- اشتراك Azure (لـ Microsoft Foundry)
- تثبيت Azure CLI وتسجيل الدخول إليه (`az login`)

### الإعداد الأولي

1. **استنسخ المستودع أو أنشئ نسخة متفرعة منه:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **أنشئ بيئة Python افتراضية وفعّلها:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **ثبّت التبعيات:**
   ```bash
   pip install -r requirements.txt
   ```

4. **أعدّ متغيرات البيئة:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### متغيرات البيئة المطلوبة

بالنسبة إلى **Microsoft Foundry** (مطلوب):
- `AZURE_AI_PROJECT_ENDPOINT` نقطة نهاية مشروع Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` اسم نشر النموذج (مثل gpt-5-mini)

بالنسبة إلى **تكامل البحث الاختياري في الدرس 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` Foundry IQ (Azure AI Search) نقطة نهاية الخدمة
- `AZURE_SEARCH_API_KEY` مفتاح استعلام لفهرس موجود. يستخدم دفتر Python في الدرس 05 بيانات داخل الذاكرة.

المصادقة: شغّل `az login` قبل تشغيل الدفاتر (يستخدم `AzureCliCredential`).

## سير عمل التطوير

### تشغيل دفاتر Jupyter

يحتوي كل درس على عدة دفاتر Jupyter لأطر عمل مختلفة:

1. **شغّل Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **انتقل إلى مجلد الدرس** (مثل `01-intro-to-ai-agents/code_samples/`)

3. **افتح الدفاتر وشغّلها:**
   - `*-python-agent-framework.ipynb` باستخدام Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` باستخدام Microsoft Agent Framework (.NET)

### العمل باستخدام Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- يتطلب اشتراكًا في Azure
- يستخدم `FoundryChatClient` واجهة Responses API للمشروع؛ `as_agent()` وينشئ وكيلًا ضمن العملية، وليس موردًا على البوابة.
- جاهز للإنتاج مع إمكانية مراقبة مدمجة
- نمط الملفات: `*-python-agent-framework.ipynb`

## تعليمات الاختبار

هذا مستودع تعليمي يضم أمثلة على التعليمات البرمجية، وليس تعليمات برمجية إنتاجية تتضمن اختبارات آلية. للتحقق من إعدادك وتغييراتك:

### الاختبار اليدوي

1. **اختبر بيئة Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **اختبر تشغيل الدفاتر:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **تحقق من متغيرات البيئة:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### تشغيل دفاتر فردية

افتح الدفاتر في Jupyter ونفّذ الخلايا بالتتابع. كل دفتر مستقل بذاته ويتضمن:
- عبارات الاستيراد
- تحميل الإعدادات
- أمثلة على تطبيقات الوكلاء
- المخرجات المتوقعة في خلايا Markdown

### اختبار أولي للوكلاء المنشورة

بالنسبة إلى الدروس التي يُنشر فيها وكيل بوصفه وكيلًا مستضافًا على Microsoft Foundry (01, 04, 05, 16)، يوفّر المستودع قوائم اختبارات أولية ضمن `tests/` ويُشغّلها سير عمل `.github/workflows/smoke-test.yml` من خلال إجراء [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) وهي بمثابة بوابة تحقق خفيفة بعد النشر (هل يمكن الوصول إلى الوكيل وهل يلتزم بتوقعات المطالبة الأساسية؟)، وتكمل مسار التقييم في الدرسين 10 و16. راجع [مجلد tests/ملف README.md](./tests/README.md) للاطلاع على الربط بين الكتالوج والدرس والوكيل. يُشغّل الدرس 17 محليًا باستخدام Foundry Local، ولا يملك نقطة نهاية مستضافة، لذا يجري التحقق منه بتشغيل دفتَرِه مباشرةً.

## نمط التعليمات البرمجية

### اصطلاحات Python

- **إصدار Python**: 3.12+
- **نمط التعليمات البرمجية**: اتبع اصطلاحات PEP 8 القياسية في Python
- **الدفاتر**: استخدم خلايا Markdown واضحة لشرح المفاهيم
- **عمليات الاستيراد**: جمّع عمليات الاستيراد بحسب المكتبة القياسية والجهات الخارجية والمحلية

### اصطلاحات دفاتر Jupyter

- أدرج خلايا Markdown وصفية قبل خلايا التعليمات البرمجية
- أضف أمثلة للمخرجات في الدفاتر للرجوع إليها
- استخدم أسماء متغيرات واضحة تتوافق مع مفاهيم الدرس
- حافظ على تسلسل تنفيذ الدفتر (الخلية 1 ← 2 ← 3...)

### تنظيم الملفات

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## البناء والنشر

### إنشاء الوثائق

يستخدم هذا المستودع Markdown للوثائق:
- ملفات README.md في مجلد كل درس
- ملف README.md الرئيسي في جذر المستودع
- نظام ترجمة آلي عبر GitHub Actions

### التكامل المستمر/خط أنابيب التسليم المستمر

موجود في `.github/workflows/`:

1. **co-op-translator.yml** ترجمة آلية إلى أكثر من 50 لغة
2. **welcome-issue.yml** يرحّب بمنشئي المشكلات الجدد
3. **welcome-pr.yml** يرحّب بالمساهمين الجدد في طلبات السحب

### النشر

هذا مستودع تعليمي؛ لا توجد عملية نشر. بإمكان المستخدمين:
1. تفريع المستودع أو استنساخه
2. تشغيل الدفاتر محليًا أو في GitHub Codespaces
3. التعلّم عبر تعديل الأمثلة وتجربتها

## إرشادات طلبات السحب

### قبل الإرسال

1. **اختبر تغييراتك:**
   - شغّل الدفاتر المتأثرة بالكامل
   - تحقق من تنفيذ جميع الخلايا دون أخطاء
   - تحقق من ملاءمة المخرجات

2. **تحديثات الوثائق:**
   - حدّث README.md عند إضافة مفاهيم جديدة
   - أضف تعليقات إلى الدفاتر لتوضيح التعليمات البرمجية المعقدة
   - تأكد من أن خلايا Markdown توضّح الغرض

3. **تغييرات الملفات:**
   - تجنب إضافة ملفات `.env` إلى المستودع (استخدم `.env.example`)
   - لا تضف `venv/` أو `__pycache__/` مجلدات
   - أبقِ مخرجات الدفاتر عندما توضّح المفاهيم
   - أزل الملفات المؤقتة والدفاتر الاحتياطية (`*-backup.ipynb`)

### تنسيق عنوان طلب السحب

استخدم عناوين وصفية:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### الفحوصات المطلوبة

- ينبغي تشغيل الدفاتر دون أخطاء
- ينبغي أن تكون ملفات README واضحة ودقيقة
- اتبع أنماط التعليمات البرمجية الموجودة في المستودع
- حافظ على الاتساق مع الدروس الأخرى

## ملاحظات إضافية

### مشكلات شائعة

1. **عدم تطابق إصدار Python:**
   - تأكد من استخدام Python 3.12 أو إصدار أحدث
   - قد لا تعمل بعض الحزم مع الإصدارات الأقدم
   - استخدم `python3 -m venv` لتحديد إصدار Python صراحةً

2. **متغيرات البيئة:**
   - أنشئ دائمًا `.env` من `.env.example`
   - لا تضف `.env` إلى المستودع (فهو موجود في `.gitignore`)
   - سجّل الدخول باستخدام `az login` للمصادقة في Entra ID دون مفاتيح

3. **تعارضات الحزم:**
   - استخدم بيئة افتراضية جديدة
   - ثبّت الحزم من `requirements.txt` بدلًا من تثبيت الحزم فرادى
   - قد تتطلب بعض الدفاتر حزمًا إضافية مذكورة في خلايا Markdown فيها

4. **خدمات Azure:**
   - تتطلب خدمات Azure AI اشتراكًا نشطًا
   - تتوفر بعض الميزات في مناطق محددة
   - تأكد من أن نشر نموذج Azure OpenAI يدعم Responses API

### مسار التعلّم

التدرّج الموصى به عبر الدروس:
1. **00-course-setup** ابدأ هنا لإعداد البيئة
2. **01-intro-to-ai-agents** تعرّف على أساسيات وكلاء الذكاء الاصطناعي
3. **02-explore-agentic-frameworks** تعرّف على أطر العمل المختلفة
4. **03-agentic-design-patterns** أنماط التصميم الأساسية
5. تابع الدروس المرقمة بالتسلسل

### اختيار إطار العمل

اختر إطار العمل وبيئة التشغيل وفقًا لأهدافك:
- **معظم أمثلة Python السحابية**: Microsoft Agent Framework (MAF) مع `FoundryChatClient`; `as_agent()` ينشئ وكيلًا ضمن العملية.
- **استثناءات**: تستدعي بعض العينات Azure OpenAI مباشرةً، ويستخدم الدرس 17 Foundry Local. راجع ملف README الخاص بالدرس لمعرفة متطلباته الأساسية.
- **وكلاء المطالبات من جانب الخادم** تتطلب استدعاءً صريحًا لإنشاء إصدار الوكيل. أما استضافة تعليمات إطار العمل البرمجية فهي خطوة نشر منفصلة؛ راجع الدرسين 02 و16.

### الحصول على المساعدة

- انضم إلى [مجتمع Microsoft Foundry على Discord](https://aka.ms/ai-agents/discord)
- راجع ملفات README للدروس للحصول على إرشادات محددة
- راجع [README.md](./README.md) الرئيسي للاطلاع على نظرة عامة على الدورة
- ارجع إلى [إعداد الدورة](./00-course-setup/README.md) للحصول على تعليمات إعداد مفصلة

### المساهمة

هذا مشروع تعليمي مفتوح. نرحب بالمساهمات:
- تحسين أمثلة التعليمات البرمجية
- تصحيح الأخطاء المطبعية أو الأخطاء الأخرى
- إضافة تعليقات توضيحية
- اقتراح موضوعات دروس جديدة
- الترجمة إلى لغات إضافية

راجع [مشكلات GitHub](https://github.com/microsoft/ai-agents-for-beginners/issues) للاطلاع على الاحتياجات الحالية.

## سياق خاص بالمشروع

### الدعم متعدد اللغات

يستخدم هذا المستودع نظام ترجمة آليًا:
- دعم أكثر من 50 لغة
- الترجمات في مجلدات `/translations/<lang-code>/` اللغات
- يتولى سير عمل GitHub Actions معالجة تحديثات الترجمة
- الملفات المصدرية باللغة الإنجليزية في جذر المستودع

### هيكل الدرس

يتبع كل درس نمطًا موحدًا:
1. صورة مصغّرة للفيديو مع رابط
2. محتوى الدرس المكتوب (README.md)
3. عينات تعليمات برمجية بأطر عمل متعددة
4. أهداف التعلّم والمتطلبات الأساسية
5. روابط لموارد تعليمية إضافية

### تسمية عينات التعليمات البرمجية

التنسيق: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` الدرس 1، MAF بلغة Python
- `14-sequential.ipynb` الدرس 14، أنماط MAF المتقدمة
- `16-python-agent-framework.ipynb` الدرس 16، وكيل دعم العملاء الإنتاجي
- `17-local-agent-foundry-local.ipynb` الدرس 17، وكيل محلي باستخدام Foundry Local + Qwen

### مجلدات خاصة

- `translated_images/` صور مترجمة
- `images/` الصور الأصلية للمحتوى الإنجليزي
- `.devcontainer/` إعداد حاوية التطوير في VS Code
- `.github/` سير عمل GitHub Actions وقوالبه

### التبعيات

الحزم الرئيسية من `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` Microsoft Agent Framework وتكاملات الدورة
- `azure-ai-projects` مشاريع Microsoft Foundry وإصدارات الوكلاء
- `azure-identity` مصادقة Azure (AzureCliCredential)
- `azure-search-documents` تكامل Azure AI Search
- `mcp[cli]` دعم Model Context Protocol

تستخدم عملاء A2A البعيدون الاختياريون `agent-framework-a2a` و `a2a-sdk`، ويُثبّت كل منهما على حدة ضمن `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->