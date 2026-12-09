# AGENTS.md

## نظرة عامة على المشروع

يحتوي هذا المستودع على «AI Agents for Beginners»، وهي دورة تعليمية شاملة تغطي كل ما يلزم لبناء وكلاء الذكاء الاصطناعي. تتألف الدورة من 18 درسًا (مرقمة من 00 إلى 18) وتغطي الأساسيات وأنماط التصميم والأطر والنشر في بيئة الإنتاج والوكلاء المحليين/الذين يعملون على الجهاز، وأمان وكلاء الذكاء الاصطناعي.

**التقنيات الأساسية:**
- Python 3.12 أو أحدث
- دفاتر Jupyter للتعلم التفاعلي
- أطر الذكاء الاصطناعي: Microsoft Agent Framework (MAF)
- المنصة السحابية: Microsoft Foundry وMicrosoft Foundry Agent Service

**البنية:**
- بنية قائمة على الدروس (المجلدات من 00 إلى 18)
- يحتوي كل درس على توثيق README وعينات برمجية (دفاتر Jupyter)، وصور
- دعم متعدد اللغات عبر نظام ترجمة آلي
- دفاتر Python موزعة على الدروس، وتستخدم في الأمثلة السحابية Microsoft Agent Framework بصورة أساسية، مع استثناءات خاصة بمزودي الخدمة وبيئات التشغيل المحلية

## أوامر الإعداد

### المتطلبات الأساسية
- Python 3.12 أو أحدث
- اشتراك Azure (لاستخدام Microsoft Foundry)
- تثبيت Azure CLI والمصادقة عليه (`az login`)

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

4. **اضبط متغيرات البيئة:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### متغيرات البيئة المطلوبة

لـ **Microsoft Foundry** (مطلوب):
- `AZURE_AI_PROJECT_ENDPOINT` نقطة نهاية مشروع Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` اسم نشر النموذج (مثل gpt-5-mini)

لـ **تكامل البحث الاختياري في الدرس 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` نقطة نهاية خدمة Foundry IQ (Azure AI Search) المستخدمة للبحث
- `AZURE_SEARCH_API_KEY` مفتاح الاستعلام لفهرس موجود. يستخدم دفتر Python في الدرس 05 بيانات في الذاكرة.

المصادقة: شغّل `az login` قبل تشغيل الدفاتر (يستخدم `AzureCliCredential`).

## سير عمل التطوير

### تشغيل دفاتر Jupyter

يحتوي كل درس على عدة دفاتر Jupyter لأطر عمل مختلفة:

1. **ابدأ Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **انتقل إلى مجلد أحد الدروس** (مثل `01-intro-to-ai-agents/code_samples/`)

3. **افتح الدفاتر وشغّلها:**
   - `*-python-agent-framework.ipynb` باستخدام Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` باستخدام Microsoft Agent Framework (.NET)

### العمل مع Microsoft Agent Framework

**Microsoft Agent Framework مع Microsoft Foundry:**
- يتطلب اشتراك Azure
- يستخدم `FoundryChatClient` لواجهة Responses API الخاصة بالمشروع؛ `as_agent()` ينشئ وكيلًا داخل العملية، وليس موردًا في البوابة.
- جاهز للإنتاج مع إمكانية مراقبة مدمجة
- نمط الملفات: `*-python-agent-framework.ipynb`

## تعليمات الاختبار

هذا مستودع تعليمي يحتوي على أمثلة برمجية، وليس على شيفرة إنتاجية مصحوبة باختبارات آلية. للتحقق من إعدادك وتغييراتك:

### الاختبار اليدوي

1. **اختبر بيئة Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **اختبر تنفيذ الدفاتر:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **تحقق من متغيرات البيئة:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### تشغيل الدفاتر الفردية

افتح الدفاتر في Jupyter ونفّذ الخلايا بالتتابع. كل دفتر مستقل بذاته ويتضمن:
- عبارات الاستيراد
- تحميل الإعدادات
- أمثلة على تنفيذ الوكلاء
- المخرجات المتوقعة في خلايا Markdown

### اختبار سلامة الوكلاء المنشورين

في الدروس التي يُنشر فيها وكيل مستضاف على Microsoft Foundry (01, 04, 05, 16)، يتضمن المستودع قوائم لاختبارات السلامة ضمن `tests/` ويشغّلها سير العمل `.github/workflows/smoke-test.yml` عبر الإجراء [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) بعد النشر. وتشكل هذه الاختبارات نقطة تحقق بسيطة (هل يمكن الوصول إلى الوكيل وهل يستجيب للمطالبات كما هو متوقع على نحو أساسي؟)، وهي تكمل مسار التقييم في الدرسين 10 و16. راجع [tests/README.md](./tests/README.md) للاطلاع على الربط بين القوائم والدروس والوكلاء. يعمل الدرس 17 محليًا باستخدام Foundry Local وليس له نقطة نهاية مستضافة، لذا يُتحقق منه بتشغيل دفتره مباشرة.

## أسلوب كتابة الشيفرة

### اصطلاحات Python

- **إصدار Python**: 3.12+
- **أسلوب الشيفرة**: اتبع اصطلاحات Python PEP 8 القياسية
- **الدفاتر**: استخدم خلايا Markdown واضحة لشرح المفاهيم
- **عمليات الاستيراد**: جمّع عمليات الاستيراد حسب المكتبة القياسية ثم مكتبات الجهات الخارجية ثم المكتبات المحلية

### اصطلاحات دفاتر Jupyter

- أدرج خلايا Markdown وصفية قبل خلايا الشيفرة
- أضف أمثلة للمخرجات في الدفاتر للرجوع إليها
- استخدم أسماء متغيرات واضحة تتوافق مع مفاهيم الدرس
- حافظ على ترتيب خطي لتنفيذ الدفتر (الخلية 1 ثم 2 ثم 3 وهكذا)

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

### بناء التوثيق

يستخدم هذا المستودع Markdown للتوثيق:
- ملفات README.md في مجلد كل درس
- ملف README.md الرئيسي في جذر المستودع
- نظام ترجمة آلي عبر GitHub Actions

### التكامل المستمر/مسار التسليم المستمر

يوجد في `.github/workflows/`:

1. **co-op-translator.yml** للترجمة الآلية إلى أكثر من 50 لغة
2. **welcome-issue.yml** للترحيب بمن ينشئون مسائل جديدة
3. **welcome-pr.yml** للترحيب بالمساهمين الجدد في طلبات السحب

### النشر

هذا مستودع تعليمي، ولا توجد عملية نشر. يقوم المستخدمون بما يلي:
1. إنشاء نسخة متفرعة من المستودع أو استنساخه
2. تشغيل الدفاتر محليًا أو في GitHub Codespaces
3. التعلم من خلال تعديل الأمثلة وتجربتها

## إرشادات طلبات السحب

### قبل التقديم

1. **اختبر تغييراتك:**
   - شغّل الدفاتر المتأثرة بالكامل
   - تحقق من تنفيذ جميع الخلايا دون أخطاء
   - تحقق من أن المخرجات مناسبة

2. **تحديثات التوثيق:**
   - حدّث README.md عند إضافة مفاهيم جديدة
   - أضف تعليقات في الدفاتر للشيفرة المعقدة
   - تأكد من أن خلايا Markdown تشرح الغرض

3. **تغييرات الملفات:**
   - تجنب تضمين ملفات `.env` في الالتزامات (استخدم `.env.example`)
   - لا تضمّن مجلدات `venv/` أو `__pycache__/` في الالتزامات
   - احتفظ بمخرجات الدفاتر عندما توضح المفاهيم
   - احذف الملفات المؤقتة والنسخ الاحتياطية للدفاتر (`*-backup.ipynb`)

### تنسيق عنوان طلب السحب

استخدم عناوين وصفية:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### الفحوصات المطلوبة

- يجب أن تعمل الدفاتر دون أخطاء
- يجب أن تكون ملفات README واضحة ودقيقة
- اتبع أنماط الشيفرة الموجودة في المستودع
- حافظ على الاتساق مع الدروس الأخرى

## ملاحظات إضافية

### مشكلات شائعة

1. **عدم توافق إصدار Python:**
   - تأكد من استخدام Python 3.12 أو أحدث
   - قد لا تعمل بعض الحزم مع الإصدارات الأقدم
   - استخدم `python3 -m venv` لتحديد إصدار Python صراحةً

2. **متغيرات البيئة:**
   - أنشئ دائمًا `.env` انطلاقًا من `.env.example`
   - لا تُضمّن `.env` في الالتزامات (فهو مدرج في `.gitignore`)
   - سجّل الدخول باستخدام `az login` للمصادقة عبر Entra ID دون مفاتيح

3. **تعارضات الحزم:**
   - استخدم بيئة افتراضية جديدة
   - ثبّت من `requirements.txt` بدلًا من تثبيت الحزم منفردة
   - قد تتطلب بعض الدفاتر حزمًا إضافية مذكورة في خلايا Markdown الخاصة بها

4. **خدمات Azure:**
   - تتطلب خدمات Azure AI اشتراكًا نشطًا
   - بعض الميزات متاحة في مناطق محددة فقط
   - تأكد من أن نشر نموذج Azure OpenAI يدعم Responses API

### مسار التعلم

التدرج الموصى به في الدروس:
1. **00-course-setup** ابدأ هنا لإعداد البيئة
2. **01-intro-to-ai-agents** افهم أساسيات وكلاء الذكاء الاصطناعي
3. **02-explore-agentic-frameworks** تعرّف على أطر العمل المختلفة
4. **03-agentic-design-patterns** أنماط التصميم الأساسية
5. تابع الدروس المرقمة بالتسلسل

### اختيار إطار العمل

اختر إطار العمل وبيئة التشغيل بناءً على أهدافك:
- **معظم أمثلة Python السحابية**: Microsoft Agent Framework (MAF) مع `FoundryChatClient`; `as_agent()` ينشئ وكيلًا داخل العملية.
- **الاستثناءات**: تستدعي بعض العينات Azure OpenAI مباشرةً، ويستخدم الدرس 17 Foundry Local. راجع ملف README الخاص بالدرس لمعرفة متطلباته الأساسية.
- **وكلاء المطالبات على جانب الخادم** يتطلبون استدعاءً صريحًا لإنشاء إصدار للوكيل. استضافة شيفرة إطار العمل خطوة نشر منفصلة؛ راجع الدرسين 02 و16.

### الحصول على المساعدة

- انضم إلى [مجتمع Microsoft Foundry على Discord](https://aka.ms/ai-agents/discord)
- راجع ملفات README للدروس للحصول على إرشادات محددة
- اطّلع على ملف [README.md](./README.md) الرئيسي للحصول على نظرة عامة على الدورة
- ارجع إلى [إعداد الدورة](./00-course-setup/README.md) للحصول على تعليمات إعداد مفصلة

### المساهمة

هذا مشروع تعليمي مفتوح، ونرحب بالمساهمات التالية:
- تحسين الأمثلة البرمجية
- إصلاح الأخطاء المطبعية أو غيرها
- إضافة تعليقات توضيحية
- اقتراح موضوعات لدروس جديدة
- الترجمة إلى لغات إضافية

راجع [مسائل GitHub](https://github.com/microsoft/ai-agents-for-beginners/issues) لمعرفة الاحتياجات الحالية.

## سياق خاص بالمشروع

### دعم تعدد اللغات

يستخدم هذا المستودع نظام ترجمة آليًا:
- يدعم أكثر من 50 لغة
- توجد الترجمات في مجلدات `/translations/<lang-code>/` المخصصة لها
- يتولى سير عمل GitHub Actions تحديث الترجمات
- الملفات المصدرية باللغة الإنجليزية في جذر المستودع

### بنية الدرس

يتبع كل درس نمطًا موحدًا:
1. صورة مصغرة للفيديو مع رابط
2. محتوى الدرس المكتوب (README.md)
3. عينات برمجية بأطر عمل متعددة
4. أهداف التعلم والمتطلبات الأساسية
5. روابط لمصادر تعلم إضافية

### تسمية العينات البرمجية

التنسيق: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` الدرس 1، ‏MAF باستخدام Python
- `14-sequential.ipynb` الدرس 14، أنماط MAF المتقدمة
- `16-python-agent-framework.ipynb` الدرس 16، وكيل دعم عملاء للإنتاج
- `17-local-agent-foundry-local.ipynb` الدرس 17، وكيل محلي باستخدام Foundry Local وQwen

### مجلدات خاصة

- `translated_images/` صور محلية للترجمات
- `images/` الصور الأصلية للمحتوى الإنجليزي
- `.devcontainer/` إعداد حاوية تطوير VS Code
- `.github/` سير عمل GitHub Actions وقوالبه

### التبعيات

الحزم الأساسية من `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` Microsoft Agent Framework وتكاملات الدورة
- `azure-ai-projects` مشروعات Microsoft Foundry وإصدارات الوكلاء
- `azure-identity` مصادقة Azure (AzureCliCredential)
- `azure-search-documents` تكامل Azure AI Search
- `mcp[cli]` دعم Model Context Protocol

تستخدم عملاء A2A البعيدة الاختيارية `agent-framework-a2a` و `a2a-sdk`، وهما مثبتتان بإصدارات محددة بشكل منفصل في `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->