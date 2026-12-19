# سجل التغييرات

يتم توثيق جميع التغييرات الملحوظة على **AI Agents for Beginners** في هذه الدورة التدريبية في هذا الملف.

## [Released] — 2026-12-07

### أُضيف

- **إرشادات تسجيل الدخول إلى Azure باستخدام حساب شخصي** في [إعداد الدورة التدريبية](./00-course-setup/README.md)، بما في ذلك اختيار المستأجر، والتثبيت الاختياري للمستأجر، والوصول إلى مشروع Foundry، والتحقق من الإعداد، واستكشاف مشكلات المصادقة وإصلاحها.
- **أمثلة قابلة للتشغيل لوكيل المطالبات في Foundry وإطار عمل Copilot** في الدرس 02، إلى جانب إرشادات تقارن بين أنواع وكلاء Microsoft القائمة على المطالبات والمستضافة وغيرها.
- **تبعيات A2A عن بُعد اختيارية** في [الدرس 11](./11-agentic-protocols/README.md)، مع فصلها عن التثبيت الافتراضي للدورة لأن دفتر سير العمل يوضح التعاون داخل العملية.
- **تصحيح مثال السفر المتزامن في الدرس 08** بحيث يعمل المخطط بشكل مستقل، وتُوسم كل إجابة متدفقة بمعرّف المنفّذ، ويتوافق الدليل مع مخطط التفريع في دفتر الملاحظات ويوضح متى ينبغي استخدام اعتماد تسلسلي.

### تغييرات

- **تحديث نظرة عامة على الدورة وإرشادات التعلم** في الملف README الرئيسي و [دليل الدراسة](./STUDY_GUIDE.md)، مع توضيح مسارات Foundry وAzure OpenAI المباشر وموفري الخدمات المحليين، وإضافة روابط إلى المتطلبات الأساسية للدروس.
- **توحيد المصادقة لدفاتر ملاحظات Python الخاصة بإطار عمل الوكلاء المدعومة بـ Foundry** باستخدام بيانات اعتماد Azure CLI مع استهداف اختياري للمستأجر وفحوصات مسبقة واضحة وقابلة للتنفيذ. لا تتضمن هذه الدفاتر إعدادات Azure مباشرة أو بيانات اعتماد.
- **تحديث تثبيتات تبعيات SDK الافتراضية** وتوثيق محوّل A2A الاختياري وSDK بشكل منفصل في `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **نقل خادم MCP في الدرس 11 إلى MCP SDK 2.x `MCPServer` API**, وتحديث عميله المباشر لـ `streamable_http_client`، وعزل مجموعة تبعيات MCP 1.x الخاصة بعرض Chainlit التوضيحي. يوضح نموذج البروتوكول التقدم وطلب المعلومات دون إشعارات أخذ عينات أو تسجيل بدأها الخادم وأصبحت مهملة.
- **تصحيح إرشادات تفويض اختبار الدخان** لاستخدام Foundry Agent Consumer لهوية حمل العمل بدلاً من دور Foundry User الخاص بالمطور.

### التحقق والقيود

- تم حل مجموعات التبعيات الحالية في الجذر وChainlit المعزولة بنجاح باستخدام `pip install --dry-run`؛ وأكدت فهارس الحزم المنشورة أن إصدارات Agent Framework وAzure وMCP المثبتة هي الأحدث.
- اجتازت ستة اختبارات لمخزن أحداث MCP. أظهر اختبار تكامل على loopback باستخدام MCP SDK 2.3.0 الأدوات، وقَبِل طلب المعلومات، وشغّل أدوات الخادم الثلاث، وتلقى عمليات استدعاء ردود التقدم؛ كما اجتاز مخطط السفر المتزامن الاختبار على Agent Framework Core 1.26.0 باستخدام وكلاء اختبار محليين.
- شمل التحقق المباشر السابق عشرة من دفاتر ملاحظات Python الأساسية الخاصة بإطار عمل الوكلاء وأمثلة وكيل المطالبات وإطار العمل في الدرس 02، واجتازت خمسة اختبارات مركزة للمصادقة. وقد سبق ذلك تحديث التبعيات الحالي، ولا يثبت اجتياز جميع دفاتر الملاحظات باستخدام التثبيتات الحالية.
- اجتاز زوج حزم A2A الاختياري فحوصات التبعيات وإنشاء العميل محليًا. ولم يُختبر التشغيل البيني لـ A2A عن بُعد.
- لم يُختبر مباشرةً تسجيل الدخول بحساب شخصي، أو تنفيذ Foundry المستضاف، أو تشغيل دفاتر الملاحظات المدعومة بـ Azure، أو سير عمل اتصال Bing في الدرس 08، أو نشر الوكلاء المستضافين؛ وقد جُرّب سير عمل الدرس 08 باستخدام وكلاء اختبار محليين.
- لم تُضف أي إعدادات أو بيانات اعتماد مباشرة للمشروع، ولم تُعدّل ملفات الترجمة.

## [Released] — 2026-12-02

### أُضيف

- **نظرة عامة على أنواع وكلاء Microsoft** في [الدرس 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): جداول مقارنة لوكلاء Microsoft 365 Copilot التصريحيين ذوي/محرك مخصص، ووكلاء المطالبات والصوت والمضيفين في Microsoft Foundry؛ وإرشادات وقت تشغيل معاينة إطار عمل Microsoft Copilot (المعاينة) ؛ ودليل للاختيار وثلاثة أسئلة للتحقق من المعرفة.
- **روابط متبادلة** من [الدرس 01](./01-intro-to-ai-agents/README.md), [والدرس 14](./14-microsoft-agent-framework/README.md)، و [الدرس 16](./16-deploying-scalable-agents/README.md)، إلى جانب روابط إلى هندسة السياق والذاكرة في الدرسين 12 و13.

### تغييرات

- **إرشادات الخدمات في الدرس 02** تستخدم الآن Microsoft Foundry Agent Service (المعروفة سابقًا باسم Azure AI Agent Service)، وتزيل العبارة العامة التي تفيد بأن الخدمة في المعاينة العامة، وتميز مجموعة V2 في الدورة عن أمثلة SDK القديمة الخاصة بسلاسل المحادثات/والتشغيل، وتوفر روابط إلى الوثائق الحالية.
- **إرشادات الاستضافة في الدرس 16** تميز الآن بين امتلاك التنسيق في وكيل مستضاف والتنسيق الذي تديره Foundry في وكيل المطالبات. ولا يُوصى باستخدام معاينة إطار عمل Microsoft Copilot لأحمال العمل الإنتاجية.
- **تشمل التصحيحات المستندة إلى المصادر الحالية** أدوات Work IQ للمطورين باعتبارها المسار الموصى به للبرمجة الاحترافية في سيناريوهات وكلاء Microsoft 365 التصريحيين المدعومة، وخيار Copilot Studio لإنشاء وكيل مدعوم بإطار عمل من وكيل يستخدم إطار العمل القياسي.

### ملاحظات وقيود معروفة

- سير عمل Foundry التصريحي (المعاينة) توقف في **1 ديسمبر 2026**; وتشير النظرة العامة إلى التنسيق القائم على التعليمات البرمجية باستخدام Microsoft Agent Framework وإرشادات الترحيل.
- تم التحقق من المصادر في **2 ديسمبر 2026**. لم تتغير عينات التعليمات البرمجية أو دفاتر الملاحظات أو التبعيات أو التكامل المستمر. تُترك الترجمات والصور المترجمة إلى Co-op Translator بعد الدمج.

## [Released] — 2026-07-14

ينقل هذا الإصدار الدورة التدريبية بعيدًا عن نموذجين أُعلِن حديثًا عن إهمالهما، ويرحّل دفاتر الملاحظات المتبقية في الدروس إلى واجهة API المستقرة لـ Microsoft Agent Framework، ويتحقق من دفاتر Python مقابل عملية نشر مباشرة لـ Microsoft Foundry.

### تغييرات

- **الانتقال بعيدًا عن النماذج المهملة (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** كلا النموذجين `gpt-4.1` و `gpt-4.1-mini` مهملان الآن (تاريخ التقاعد المنشور **14 أكتوبر 2026**). استُبدلت جميع الإشارات في الدورة التدريبية (والوثائق، `.env.example`ودفاتر ملاحظات Python/و.NET والعينات) بالنماذج غير المهملة `gpt-5-mini`. يحتفظ مثال توجيه النماذج في الدرس 16 بمقارنة صغيرة بين/والكبير باستخدام `gpt-5-nano` (الصغير) و `gpt-5-mini` (الكبير). تُركت ملفات الجهات الخارجية المضمّنة ([15-browser-use/وllms.txt](../../15-browser-use/llms.txt))ونص GitHub Models التاريخي، `azure-openai-to-responses` وملاحظات إمكانات المهارة دون تغيير عمدًا.
- **ترحيل دفتر تسليم المهام في الدرس 14 إلى الواجهة المستقرة.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) يستخدم الآن `agent_framework.orchestrations.HandoffBuilder` مع البث المستند إلى `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`، ويستبدل الرموز `FoundryChatClient` (المزالة من الإصدارات السابقة لـ 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` ،).
- **ترحيل دفتر التفاعل البشري ضمن الحلقة في الدرس 14 إلى الواجهة المستقرة.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) يتوقف الآن مؤقتًا عبر `ctx.request_info(...)` + `@response_handler` (مستبدلًا `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)المزالة، ويُنشأ باستخدام `WorkflowBuilder(start_executor=..., output_executors=[...])`، ويوجّه الإخراج المنظم عبر `default_options={"response_format": ...}`، ويستخدم إجابة مكتوبة مسبقًا لتشغيل دفتر الملاحظات دون إشراف (من دون حظر `input()`).
- **إعداد البيئة** ([.env.example](../../.env.example)): تغيير أسماء عمليات نشر النماذج إلى `gpt-5-mini`؛ وإضافة `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (توجيه الدرس 16) و `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (استخدام المتصفح في الدرس 15).
- **التبعيات** ([requirements.txt](../../requirements.txt)): تثبيت `agent-framework`, `agent-framework-foundry`و `agent-framework-openai` على `~=1.10.0` للحصول على مجموعة متسقة ذاتيًا تم التحقق منها (يقدم الإصدار 1.11.0 تغييرات تجريبية غير متوافقة تؤثر في الواجهات المستخدمة في هذه الدروس).

### ملاحظات وقيود معروفة

- **تم التحقق باستخدام Microsoft Foundry مباشر.** نُفذت دفاتر Python دون واجهة رسومية باستخدام `nbconvert` مقابل مشروع Microsoft Foundry باستخدام `gpt-5-mini` (و `gpt-5-nano` لتوجيه الدرس 16). انشر نماذج مكافئة غير مهملة في مشروعك؛ تقرأ دفاتر الملاحظات اسم عملية النشر من `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **لا تزال بعض الدروس تتطلب موارد إضافية.** يتطلب الدرس 05 Azure AI Search؛ ويتطلب سير عمل إرساء Bing في الدرس 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) اتصال Bing وأدوات Microsoft Foundry Agent Service المستضافة؛ أما الدرس 13 (فيتطلب Cognee) والدرس 17 (فيتطلب Foundry Local) بيئات تشغيل خاصة بهما.

## [Released] — 2026-07-13

يضيف هذا الإصدار درسين جديدين يكملان مسار النشر — توسيع نطاق الوكلاء حتى Microsoft Foundry وتقليصهم إلى محطة عمل واحدة — إلى جانب مسار لاختبارات الدخان، وتحديث التنقل في الدورة التدريبية، ومهارات جديدة للمتعلمين، وعلامة تجارية محدّثة.

### أُضيف

- **الدرس 16 — نشر وكلاء قابلين للتوسع باستخدام Microsoft Foundry.** درس جديد [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) ودفتر ملاحظات قابل للتشغيل [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) لبناء وكيل إنتاجي لدعم العملاء (يتضمن الأدوات، والاسترجاع المعزز بالتوليد، والذاكرة، وتوجيه النماذج، وتخزين الاستجابات مؤقتًا، والموافقة البشرية، وبوابة تقييم، وتتبع OpenTelemetry)، مع مخططات Mermaid لبيئتي التطوير/والنشر/ووقت التشغيل، واختبار للمعرفة، ومهمة، وتحدٍّ.
- **الدرس 17 — إنشاء وكلاء ذكاء اصطناعي محليين باستخدام Foundry Local وQwen.** درس جديد [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) ودفتر ملاحظات [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) لبناء مساعد هندسي يعمل بالكامل على الجهاز (يتضمن استدعاء دوال Qwen عبر Foundry Local، وأدوات ملفات معزولة، واسترجاعًا معززًا بالتوليد محليًا باستخدام Chroma، وMCP محليًا اختياريًا)، مع مخططات / للاسترجاع المعزز بالتوليد المحلي / واستدعاء الأدوات محليًا فقط، واختبار للمعرفة، ومهمة، وتحدٍّ.
- **مسار اختبارات الدخان.** مسار جديد [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) لسير العمل [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) بالإضافة إلى فهارس لكل درس ضمن [tests/](./tests/README.md) للوكلاء القابلين للنشر في الدروس 01 و04 و05 و16، مع ملف README للفهرس يربط كل فهرس بدرسه واسم الوكيل المستضاف. يُضاف إلى الدرس 16 قسم بعنوان «التحقق من وكيل منشور باستخدام اختبارات الدخان»؛ ويُضاف إلى الدرسين 01/04/و05 رابط اختياري لاختبار الدخان.
- **مهارات المتعلمين.** مهارات الوكلاء الجديدة ضمن `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (لتجميع إرشادات الدرسين 16 و17)، و [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (للتحقق من عينات دفاتر الملاحظات مقابل Microsoft Foundry مباشر / وإعداد Azure OpenAI).
- **مشغّل التحقق من دفاتر الملاحظات.** جديد [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) ينفّذ كل دفتر ملاحظات Python دون واجهة رسومية باستخدام `nbconvert` ويطبع مصفوفة PASS/وFAIL (بالإضافة إلى `results.json`). يكتشف جذر المستودع وPython تلقائيًا، ويستثني دفاتر الملاحظات غير التابعة للدورة (`.venv`, `site-packages`, `translations`وأصول قوالب المهارات) و `.NET` دفاتر الملاحظات افتراضيًا، ويدعم `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`، و `-Python`.
- **التنقل في الدورة.** إضافة روابط الدرس السابق/والدرس التالي للدروس 11–15 (التي كانت تفتقر إليها سابقًا) لربط الدورة كاملة من 00 إلى 18 في كلا الاتجاهين.
- **صور مصغرة جديدة.** صور مصغرة للدرسين 16 و17، بالإضافة إلى صورة اجتماعية محدّثة للمستودع [ضمن images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (تعلن الآن عن الدرسين الجديدين و `aka.ms/ai-agents-beginners` عنوان URL).
- **التبعيات** ([requirements.txt](../../requirements.txt)): أُضيفت `foundry-local-sdk` و `chromadb` للدرس 17.

### تغييرات

- **الملف الرئيسي [README.md](./README.md)** جدول الدروس: ترتبط الدروس 16 و17 الآن بمحتواها (بعد أن كانت حالتها «قريبًا»)؛ وتحديث صورة المستودع إلى `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: إضافة الدرسين 16 و17 إلى الدليل المفصل بحسب الدروس ومسارات التعلم، وإضافة قسم بعنوان «التحقق من الوكلاء المنشورين باستخدام اختبارات الدخان».
- **[AGENTS.md](./AGENTS.md)**: تحديث عدد الدروس/ووصفها (00–18)، وإضافة قسم للتحقق باختبارات الدخان، وإضافة أمثلة لتسمية عينات الدرسين 16/و17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "يشير «الدرس السابق» الآن إلى الدرس 17 (بعد أن كان يشير إلى الدرس 15)، وبذلك تكتمل السلسلة.
- **توحيد الإشارات إلى النماذج غير المتوقفة.** استُبدلت جميع `gpt-4o` / `gpt-4o-mini` الإشارات في أنحاء الدورة (الوثائق، `.env.example`ودفاتر Python/وعيّنات .NET) باستخدام `gpt-4.1-mini` — `gpt-4o` (جميع الإصدارات) سيتم إيقافه في عام 2026. ويُبقي مثال توجيه النماذج في الدرس 16 على مقارنة صغيرة/ومقارنة كبيرة باستخدام `gpt-4.1-mini` (small) و `gpt-4.1` (large). تستخدم دفاتر Python الآن متغيرات البيئة لاختيار النموذج (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) بدلاً من تثبيت اسم النموذج في الشيفرة.

### ملاحظات وقيود معروفة

- **اختبار دخان للتفويض.** اضبط أسرار Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) وعَيّن هوية حمل العمل **Foundry Agent Consumer** لكل وكيل مستهدف، أو على مستوى المشروع عند اختبار عدة وكلاء. لا تحتاج هوية سير العمل إلى دور المطوّر **Foundry User** اطّلع على [الاختبارات/README.md](./tests/README.md).
- **الدرس 17 للاستخدام المحلي فقط.** ليس له نقطة نهاية Foundry Responses، لذا لا ينطبق إجراء اختبار الدخان؛ تحقّق من صحته بتشغيل دفتر الملاحظات على جهازك.

## [Released] — 2026-07-06

ينقل هذا الإصدار الدورة إلى **Azure OpenAI Responses API**, ويوحّد تسمية المنتجات وفق **Microsoft Foundry** و **Microsoft Agent Framework (MAF)**, ويوقف GitHub Models، ويحدّث إصدارات SDK، ويضيف محتوى جديدًا عن النماذج المحلية واستضافة أطر عمل أخرى على Foundry.

### ما أُضيف

- **مهارة الترحيل** — ثُبّتت [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) مهارة Agent (من [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) ضمن `.agents/skills/`، بما في ذلك مراجعها والبرنامج النصي للفحص.
- **Foundry Local (تشغيل النماذج على الجهاز)** — قسم جديد بعنوان «موفّر بديل: Foundry Local» في [00-course-setup/README.md](./00-course-setup/README.md) يتناول التثبيت (`winget` / `brew`), `foundry model run`و `foundry-local-sdk`وطريقة الربط `FoundryLocalManager` بـ Microsoft Agent Framework عبر `OpenAIChatClient`.
- **استضافة LangChain / وكلاء LangGraph على Microsoft Foundry** — قسم جديد في [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) بالإضافة إلى عيّنة قابلة للتشغيل [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) باستخدام `langchain-azure-ai[hosting]` و `ResponsesHostServer` (بروتوكول `/responses` ال)استنادًا إلى [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — قسم جديد بعنوان «مثال واقعي: Microsoft Project Opal» في [15-browser-use/README.md](./15-browser-use/README.md) يقدّم Opal بوصفه وكيلاً مؤسسيًا لاستخدام الحاسوب، ويربطه بمفاهيم الدورة (الإنسان في الحلقة، والثقة،/والأمان، والتخطيط، والمهارات).
- **عيّنة Python ثانية للدرس 02** — أُضيف [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (راجع «ما تغيّر» — جرى ترحيلها من دفتر Semantic Kernel السابق) ورُبطت بملف README للدرس.
- **النماذج والموفّرون** أُضيف قسم [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### ما تغيّر

- **من Chat Completions إلى Responses API (في Python).** رُحّلت العيّنات التي تستدعي النموذج مباشرةً من Chat Completions إلى Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)باستخدام `OpenAI` العميل مع نقطة نهاية Azure OpenAI المستقرة `/openai/v1/` والنهائية (دون استخدام `api_version`). تشمل العيّنات المتأثرة:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — الشرح الكامل لاستدعاء الدوال (حُوّل مخطط الأداة إلى تنسيق Responses، وأُعيدت نتائج الأداة على هيئة `function_call_output`, `max_output_tokens`، وغير ذلك.).
- **من GitHub Models إلى Azure OpenAI.** أُعلن إهمال GitHub Models (وسيُوقَف في **يوليو 2026**) ولا يدعم Responses API. حُوّلت جميع مسارات الشيفرة الخاصة بـ GitHub Models إلى Azure OpenAI / وMicrosoft Foundry في عيّنات Python و.NET:
  - Python: دفاتر سير العمل في الدرس 08 (`01`–`03`)والدرس 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` ، بالإضافة إلى `.md` الوثائق ودفاتر سير عمل dotNET في الدرس 08/`.md` (`01`–`03`) تستخدم الآن `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` مع `AzureCliCredential`.
- **من Semantic Kernel إلى Microsoft Agent Framework.** أُعيدت كتابة `02-semantic-kernel.ipynb` السابق لاستخدام Microsoft Agent Framework مع Azure OpenAI (Responses API) وأُعيدت تسميته إلى `02-python-agent-framework-azure-openai.ipynb`.
- **التوحيد وفق `FoundryChatClient` + `as_agent`.** وُحّدت ملفات README وشيفرة دفاتر الملاحظات التي تشير إلى `AzureAIProjectAgentProvider` وفق النمط المعتمد المستخدم في الدرس 01 وعيّنات إطار العمل نفسه: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` مع `provider.as_agent(...)`. حُدّثت المواضع في ملفات README ودفاتر الملاحظات للدروس 02–14 (مثل ذاكرة الدرس 13 وجميع دفاتر الدرس 14، `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **تسمية المنتجات.** أُعيدت التسمية في المحتوى الإنجليزي بأكمله:
  - «Azure AI Foundry» / «Azure AI Studio» ← **Microsoft Foundry**
  - «Azure AI Agent Service» ← **Microsoft Foundry Agent Service**
  - (لم تتغير: «Azure OpenAI» و«Azure AI Search» و«Azure AI Inference» وأسماء متغيرات البيئة.)
- **التبعيات** ([requirements.txt](../../requirements.txt)):
  - تثبيت الإصدارات `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - تثبيت الإصدارات `openai>=1.108.1` (الحد الأدنى المطلوب لـ Responses API).
  - أُزيلت `azure-ai-inference` (إذ لم تكن تُستخدم إلا في عيّنات GitHub Models التي جرى ترحيلها).
- **إعداد البيئة** ([.env.example](../../.env.example)): أُزيلت متغيرات GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)وأُضيفت `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`ومتغيرات اختيارية `AZURE_OPENAI_API_KEY`وحُدّثت التسمية إلى Microsoft Foundry.
- **الوثائق** — حُدّثت [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)و [STUDY_GUIDE.md](./STUDY_GUIDE.md) لتشمل ما سبق (متغيرات بيئة الإعداد، ومقتطف التحقق، وإرشادات الموفّرين، والتسمية).

### ما أُزيل

- خطوات بدء استخدام GitHub Models ومتغيرات البيئة من وثائق الإعداد (بعد أن حلّ Azure OpenAI محلها / وMicrosoft Foundry).

### الأمان / الخصوصية (تنظيف المشاركة العامة)

- مُسحت مخرجات تنفيذ دفاتر Jupyter التي كشفت عن **معرّف اشتراك Azure حقيقي**, وأسماء مجموعات الموارد / وأسماء الموارد ومعرّف اتصال Bing، بالإضافة إلى **مسارات الملفات المحلية للمطوّرين وأسماء المستخدمين**, في:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- تم التحقق من عدم بقاء مفاتيح API أو الرموز أو معرّفات الاشتراك أو المسارات الشخصية في المحتوى الإنجليزي المتعقّب (أما `GITHUB_TOKEN` الإشارات المتبقية فهي رمز GitHub Actions في مهام سير العمل ورمز PAT لخادم GitHub MCP في إعداد الدرس 11 — وكلاهما مشروع ولا علاقة له بـ GitHub Models).

### ملاحظات وقيود معروفة

- **لم تُشغّل/ولم تُترجم.** هذه عيّنات تعليمية حُدّثت لتصحيح واجهة API/والتسمية؛ ولم تُشغّل على موارد Azure حية، كما لم تُترجم عيّنات .NET في هذه البيئة. تحقّق من صحتها باستخدام موارد Microsoft Foundry الخاصة بك / ونشر Azure OpenAI.
- **يجب أن يدعم نشر النموذج Responses API.** استخدم نشرًا مثل `gpt-4.1-mini`, `gpt-4.1`، أو نموذجًا `gpt-5.x` . تدعم النماذج الأقدم الوظائف الأساسية لـ Responses، لكن ليس كل الميزات.
- **إصدار إطار عمل الوكلاء.** تستهدف العيّنات أحدث إصدار من MAF (`>=1.10.0`). واستدعاء إنشاء الوكيل المعتمد هو `client.as_agent(...)`؛ وقد جرى التحقق من واجهات API بالاستناد إلى الوثائق المنشورة لإطار العمل وإصدار مُثبّت منه. إذا ثبّت إصدارًا مختلفًا، فتحقّق من توفر الطرق (`as_agent` مقارنةً بـ `create_agent`).
- **دفتر سير العمل 04 للدرس 08** يُبقي عمدًا على `AzureAIAgentClient` (من `agent-framework-azure-ai`) لأنه يستخدم أدوات مستضافة في Microsoft Foundry Agent Service (لإرساء Bing ومفسّر الشيفرة)؛ وهو بالفعل مبني على Responses.
- **.نشر .NET الافتراضي.** كان نموذجان من عيّنات سير العمل dotNET للدرس 08 يثبتان نموذجًا بعينه في الشيفرة؛ أما الآن فيستخدمان افتراضيًا `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). إذا كانت العيّنة تعتمد على مدخلات/الرؤية متعددة الوسائط، فعيّن `AZURE_OPENAI_DEPLOYMENT` على نموذج مناسب.
- **Foundry Local** يوفّر نقطة نهاية متوافقة مع OpenAI من نوع **Chat Completions** ومخصّص للتطوير المحلي؛ استخدم Azure OpenAI / أو Microsoft Foundry للاستفادة من مجموعة ميزات Responses API الكاملة.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->