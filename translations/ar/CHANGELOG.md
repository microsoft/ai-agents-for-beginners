# سجل التغييرات

تُوثَّق في هذا الملف جميع التغييرات البارزة في دورة **وكلاء الذكاء الاصطناعي للمبتدئين**.

## [صدرت] — 2026-12-07

### أُضيف

- **إرشادات تسجيل الدخول إلى Azure باستخدام حساب شخصي** في [إعداد الدورة](./00-course-setup/README.md)، بما في ذلك اختيار المستأجر، وتثبيت المستأجر اختياريًا، والوصول إلى مشروع Foundry، والتحقق من الإعداد، واستكشاف مشكلات المصادقة وإصلاحها.
- **أمثلة قابلة للتشغيل لوكلاء المطالبات في Foundry وأُطر عمل Copilot** في الدرس 02، إلى جانب إرشادات تقارن بين المطالبات والوكلاء المستضافين وأنواع وكلاء Microsoft الأخرى.
- **تبعيات A2A البعيدة الاختيارية** في [الدرس 11](./11-agentic-protocols/README.md)، مفصولة عن التثبيت الافتراضي للدورة لأن دفتر ملاحظات سير العمل يوضّح التعاون داخل العملية.
- **تصحيح مثال السفر المتزامن في الدرس 08** بحيث يعمل المخطِّط بصورة مستقلة، وتُوسم كل إجابة متدفقة بمعرّف المنفِّذ، ويتوافق الدليل مع مخطط التفريع في دفتر الملاحظات ويشرح متى ينبغي استخدام تبعية تسلسلية.

### تغييرات

- **تحديث نظرة عامة على الدورة وإرشادات التعلّم** في الملف التمهيدي الرئيسي و[دليل الدراسة](./STUDY_GUIDE.md)، مع توضيح المسارات الخاصة بـ Foundry وAzure OpenAI المباشر والمزوّدين المحليين، وإضافة روابط إلى المتطلبات الأساسية للدروس.
- **توحيد المصادقة لدفاتر ملاحظات Python Agent Framework المدعومة بـ Foundry** باستخدام بيانات اعتماد Azure CLI مع استهداف اختياري للمستأجر وفحوصات تمهيدية عملية. لم تُضمّن أي إعدادات أو بيانات اعتماد مباشرة لـ Azure.
- **تحديث تثبيتات تبعيات SDK الافتراضية** وتوثيق محوّل A2A وSDK الاختياريين بصورة منفصلة في `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **ترحيل خادم MCP في الدرس 11 إلى واجهة برمجة التطبيقات `MCPServer` الخاصة بـ MCP SDK 2.x**، وتحديث عميله المباشر لـ `streamable_http_client`، وعزل مجموعة تبعيات MCP 1.x لعرض Chainlit التوضيحي. يوضّح نموذج البروتوكول التقدّم وطلب المعلومات دون إشعارات أخذ العينات أو التسجيل التي يبدأها الخادم والمتوقفة.
- **تصحيح إرشادات التفويض لاختبار الدخان** لاستخدام Foundry Agent Consumer لهوية عبء العمل بدلًا من دور Foundry User الخاص بالمطوّر.

### التحقق والقيود

- تم حل مجموعات التبعيات الحالية في الجذر وChainlit المعزول بنجاح باستخدام `pip install --dry-run`؛ وأكدت فهارس الحزم المنشورة أن إصدارات Agent Framework وAzure وMCP المثبتة هي الأحدث.
- اجتازت ستة اختبارات لمخزن أحداث MCP. وفي عملية تكامل محلية على MCP SDK 2.3.0، عُرضت الأدوات، وقُبل طلب المعلومات، وشُغّلت أدوات الخادم الثلاث، ووُردت استدعاءات التقدّم؛ كما اجتاز مخطط السفر المتزامن الاختبار على Agent Framework Core 1.26.0 باستخدام وكلاء اختبار محليين.
- شمل التحقق المباشر السابق عشرة من دفاتر ملاحظات Python Agent Framework الأساسية، وأمثلة وكيل المطالبات وإطار العمل في الدرس 02، مع اجتياز خمسة اختبارات مركّزة للمصادقة. سبق ذلك التحديث الحالي للتبعيات، ولا يثبت اجتياز كل دفتر ملاحظات باستخدام التثبيتات الحالية.
- اجتاز زوج حزم A2A الاختياري فحوصات التبعيات وإنشاء العميل المحلي. لم يُختبر التشغيل البيني لـ A2A عن بُعد.
- لم يُختبر مباشرةً تسجيل الدخول باستخدام حساب شخصي، أو التنفيذ المستضاف في Foundry، أو تشغيل دفاتر الملاحظات المدعوم بـ Azure، أو سير عمل اتصال Bing في الدرس 08، أو نشر الوكلاء المستضافين؛ وقد جُرّب سير العمل في الدرس 08 باستخدام وكلاء اختبار محليين.
- لم تُضف أي إعدادات أو بيانات اعتماد مباشرة للمشروعات، ولم تُعدّل ملفات الترجمة.

## [صدرت] — 2026-12-02

### أُضيف

- **نظرة عامة على أنواع وكلاء Microsoft** في [الدرس 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): جداول مقارنة لوكلاء Microsoft 365 Copilot التصريحيين وذوي المحرك المخصص، ووكلاء Microsoft Foundry للمطالبات والمطالبات الصوتية والمستضافين؛ وإرشادات وقت تشغيل إطار عمل Microsoft Copilot (معاينة)؛ ودليل للاختيار وثلاثة أسئلة للتحقق من المعرفة.
- **روابط متبادلة** من [الدرس 01](./01-intro-to-ai-agents/README.md) و[الدرس 14](./14-microsoft-agent-framework/README.md) و[الدرس 16](./16-deploying-scalable-agents/README.md)، بالإضافة إلى روابط إلى هندسة السياق والذاكرة في الدرسين 12 و13.

### تغييرات

- **تستخدم إرشادات الخدمة في الدرس 02 الآن Microsoft Foundry Agent Service** (المعروفة سابقًا باسم Azure AI Agent Service)، وتحذف العبارة الشاملة التي تفيد بأن الخدمة في معاينة عامة، وتميّز مجموعة الدورة V2 عن أمثلة SDK القديمة الخاصة بالمحادثات والتشغيلات، وتربط بالوثائق الحالية.
- **تميّز إرشادات الاستضافة في الدرس 16 الآن بين امتلاك التنسيق في الوكيل المستضاف والتنسيق الذي يديره Foundry في وكيل المطالبات.** لا يُوصى بإطار عمل Microsoft Copilot في المعاينة لأعباء عمل الإنتاج.
- **تشمل تصحيحات المصادر الحالية** اعتماد Work IQ Dev Tools بوصفها المسار الموصى به للمحترفين البرمجيين في سيناريوهات وكلاء Microsoft 365 التصريحيين المدعومة، وإتاحة Copilot Studio إنشاء وكيل مدعوم بإطار عمل من وكيل يستخدم إطار العمل القياسي.

### ملاحظات وقيود معروفة

- أُوقفت تدفقات العمل التصريحية في Foundry (معاينة) في **1 ديسمبر 2026**؛ وتشير النظرة العامة إلى التنسيق المعتمد على التعليمات البرمجية في Microsoft Agent Framework وإرشادات الترحيل.
- جرى التحقق من المصادر في **2 ديسمبر 2026**. لم تتغير عينات التعليمات البرمجية ودفاتر الملاحظات والتبعيات وCI. تُترك الترجمات والصور المترجمة لمترجم Co-op بعد الدمج.

## [صدرت] — 2026-07-14

تنقل هذه النسخة الدورة بعيدًا عن نموذجين أُعلن حديثًا عن إيقافهما، وترحّل دفاتر الملاحظات المتبقية للدروس إلى واجهة Microsoft Agent Framework API المستقرة، وتتحقق من دفاتر ملاحظات Python مقابل نشر مباشر لـ Microsoft Foundry.

### تغييرات

- **الابتعاد عن النماذج المتوقفة (`gpt-4.1` / `gpt-4.1-mini` ← `gpt-5-mini`).** أُعلن الآن عن إيقاف كل من `gpt-4.1` و`gpt-4.1-mini` (تاريخ الإيقاف المنشور **14 أكتوبر 2026**). استُبدلت جميع الإشارات إليهما في الدورة (الوثائق و`.env.example` ودفاتر الملاحظات والعينات لـ Python/.NET) بـ `gpt-5-mini` غير المتوقف. يحتفظ مثال توجيه النماذج في الدرس 16 بالتباين بين نموذج صغير وكبير باستخدام `gpt-5-nano` (صغير) و`gpt-5-mini` (كبير). تُركت ملفات الجهات الخارجية المضمّنة ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))، ونص GitHub Models التاريخي، وملاحظات إمكانات مهارة `azure-openai-to-responses` دون تغيير عمدًا.
- **ترحيل دفتر التسليم في الدرس 14 إلى الواجهة المستقرة.** يستخدم [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) الآن `agent_framework.orchestrations.HandoffBuilder` مع `.with_start_agent(...)` و`HandoffAgentUserRequest.create_response(...)` والبث القائم على `event.type` و`FoundryChatClient` (بدلًا من الرموز `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` المحذوفة من الإصدارات السابقة لـ 1.0).
- **ترحيل دفتر الإنسان ضمن الحلقة في الدرس 14 إلى الواجهة المستقرة.** يوقف [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) التنفيذ الآن باستخدام `ctx.request_info(...)` + `@response_handler` (بدلًا من `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse` المحذوفة)، ويُنشأ باستخدام `WorkflowBuilder(start_executor=..., output_executors=[...])`، ويوجّه المخرجات المنظّمة عبر `default_options={"response_format": ...}`، ويستخدم إجابة مكتوبة مسبقًا لتشغيل دفتر الملاحظات دون تدخل (من دون `input()` حاجب).
- **إعداد البيئة** ([.env.example](../../.env.example)): تغيير أسماء نشر النماذج إلى `gpt-5-mini`؛ وإضافة `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (لتوجيه الدرس 16) و`AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` الذي كان مفقودًا سابقًا (لاستخدام المتصفح في الدرس 15).
- **التبعيات** ([requirements.txt](../../requirements.txt)): تثبيت `agent-framework` و`agent-framework-foundry` و`agent-framework-openai` على `~=1.10.0` لمجموعة متسقة ذاتيًا تم التحقق من صلاحيتها (يتضمن الإصدار 1.11.0 تغييرات تجريبية كاسرة للتوافق في الواجهات التي تستخدمها هذه الدروس).

### ملاحظات وقيود معروفة

- **تم التحقق باستخدام Microsoft Foundry مباشر.** نُفّذت دفاتر ملاحظات Python دون واجهة باستخدام `nbconvert` مقابل مشروع Microsoft Foundry باستخدام `gpt-5-mini` (و`gpt-5-nano` لتوجيه الدرس 16). انشر نماذج مكافئة غير متوقفة في مشروعك؛ إذ تقرأ دفاتر الملاحظات اسم النشر من `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **تتطلب بعض الدروس موارد إضافية.** يحتاج الدرس 05 إلى Azure AI Search؛ ويحتاج سير عمل الارتكاز إلى Bing في الدرس 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) إلى اتصال Bing وأدوات مستضافة في Microsoft Foundry Agent Service؛ ويحتاج الدرس 13 (Cognee) والدرس 17 (Foundry Local) إلى بيئتي تشغيل خاصتين بهما.

## [صدرت] — 2026-07-13

تضيف هذه النسخة درسين جديدين يكتمل بهما مسار النشر — توسيع نطاق الوكلاء إلى Microsoft Foundry وتقليصه إلى محطة عمل واحدة — بالإضافة إلى مسار لاختبار الدخان، وتحديث التنقل في الدورة، ومهارات جديدة للمتعلمين، وعلامة تجارية محدّثة.

### أُضيف

- **الدرس 16 — نشر وكلاء قابلين للتوسع باستخدام Microsoft Foundry.** درس جديد [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) ودفتر ملاحظات قابل للتشغيل [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) لإنشاء وكيل دعم عملاء إنتاجي (الأدوات، وRAG، والذاكرة، وتوجيه النماذج، والتخزين المؤقت للاستجابات، وموافقة الإنسان، وبوابة التقييم، وتتبع OpenTelemetry)، مع مخططات Mermaid للتطوير والنشر ووقت التشغيل، واختبار معرفة، وواجب، وتحدٍّ.
- **الدرس 17 — إنشاء وكلاء ذكاء اصطناعي محليين باستخدام Foundry Local وQwen.** درس جديد [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) ودفتر ملاحظات [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) لإنشاء مساعد هندسي يعمل بالكامل على الجهاز (استدعاء وظائف Qwen عبر Foundry Local، وأدوات ملفات معزولة، وRAG محلي باستخدام Chroma، وMCP محلي اختياري)، مع مخططات للتشغيل المحلي فقط وRAG المحلي واستدعاء الأدوات، واختبار معرفة، وواجب، وتحدٍّ.
- **مسار اختبار الدخان.** سير عمل جديد [اختبار دخان الذكاء الاصطناعي](https://github.com/marketplace/actions/ai-smoke-test) في [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) بالإضافة إلى فهارس لكل درس ضمن [tests/](./tests/README.md) للوكلاء القابلين للنشر في الدروس 01 و04 و05 و16، مع ملف README فهرسي يربط كل فهرس بدرسه واسم الوكيل المستضاف. أُضيف إلى الدرس 16 قسم «التحقق من وكيل منشور باستخدام اختبارات الدخان»؛ وأُضيفت إلى الدروس 01/04/05 إشارة اختيارية إلى اختبار الدخان.
- **مهارات المتعلمين.** مهارات Agent جديدة ضمن `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md)، و[local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (تجميع إرشادات الدرسين 16 و17)، و[testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (كيفية التحقق من عينات دفاتر الملاحظات مقابل إعداد مباشر لـ Microsoft Foundry / Azure OpenAI).
- **مشغّل التحقق من دفاتر الملاحظات.** ملف جديد [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) ينفّذ كل دفتر ملاحظات Python دون واجهة باستخدام `nbconvert` ويطبع مصفوفة PASS/FAIL (بالإضافة إلى `results.json`). يكتشف تلقائيًا جذر المستودع وPython، ويستثني افتراضيًا دفاتر الملاحظات غير التابعة للدورة (`.venv` و`site-packages` و`translations` وأصول قوالب المهارات) ودفاتر الملاحظات `.NET`، ويدعم `-Filter` و`-Timeout` و`-List` و`-IncludeDotnet` و`-Python`.
- **التنقل في الدورة.** أُضيفت روابط الدرس السابق/التالي إلى الدروس 11–15 (وكانت مفقودة سابقًا)، بحيث تتسلسل الدورة بأكملها من 00 إلى 18 في كلا الاتجاهين.
- **صور مصغّرة جديدة.** صور مصغّرة للدرسين 16 و17، بالإضافة إلى تحديث صورة المستودع الاجتماعية [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (تعلن الآن عن الدرسين الجديدين وعنوان URL ‏`aka.ms/ai-agents-beginners`).
- **التبعيات** ([requirements.txt](../../requirements.txt)): أُضيف `foundry-local-sdk` و`chromadb` للدرس 17.

### تغييرات

- **جدول الدروس في [README.md](./README.md) الرئيسي:** ترتبط الدروس 16 و17 الآن بمحتواها (وكانت الحالة «قريبًا» سابقًا)؛ وتُرقّى صورة المستودع إلى `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md):** أُضيف الدرسين 16 و17 إلى الدليل المفصل حسب الدروس ومسارات التعلّم، وأُضيف قسم «التحقق من الوكلاء المنشورين باستخدام اختبارات الدخان».
- **[AGENTS.md](./AGENTS.md):** تحديث عدد الدروس ووصفها (00–18)، وإضافة قسم للتحقق باختبار الدخان، وإضافة أمثلة لتسمية عينات الدرسين 16 و17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md):** يشير «الدرس السابق» الآن إلى الدرس 17 (وكان يشير إلى الدرس 15)، مما يُكمل التسلسل.
- **مراجع نماذج موحّدة للنماذج غير المتقادمة.** استُبدلت جميع مراجع `gpt-4o` / `gpt-4o-mini` في أنحاء الدورة (المستندات و`.env.example` ودفاتر ملاحظات Python/.NET والعينات) بـ `gpt-4.1-mini` — إذ سيُحال `gpt-4o` (جميع الإصدارات) إلى التقاعد في عام 2026. يحتفظ مثال توجيه النماذج في الدرس 16 بالتباين بين النموذج الصغير والكبير باستخدام `gpt-4.1-mini` (صغير) و`gpt-4.1` (كبير). أصبحت دفاتر ملاحظات Python تختار النموذج من متغيرات البيئة (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) بدلًا من تثبيت اسم نموذج في الشيفرة.

### ملاحظات وقيود معروفة

- **التفويض لاختبار الدخان.** اضبط أسرار Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) وامنح هوية حمل العمل دور **Foundry Agent Consumer** على كل وكيل مستهدف، أو على مستوى المشروع عند اختبار عدة وكلاء. لا تحتاج هوية سير العمل إلى دور المطوّر **Foundry User**. راجع [tests/README.md](./tests/README.md).
- **الدرس 17 يعمل محليًا فقط.** لا توجد له نقطة نهاية Foundry Responses، لذا لا ينطبق عليه إجراء اختبار الدخان؛ تحقّق من صحته بتشغيل دفتر الملاحظات على محطة العمل لديك.

## [صدر] — 2026-07-06

ينقل هذا الإصدار الدورة إلى **Azure OpenAI Responses API**، ويوحّد تسمية المنتجات لتصبح **Microsoft Foundry** و**Microsoft Agent Framework (MAF)**، ويُحيل GitHub Models إلى التقاعد، ويحدّث إصدارات SDK، ويضيف محتوى جديدًا عن النماذج المحلية واستضافة أطر العمل الأخرى على Foundry.

### أُضيف

- **مهارة الترحيل** — تثبيت مهارة الوكيل [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (من [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) ضمن `.agents/skills/`، بما في ذلك مراجعها والبرنامج النصي للفحص.
- **Foundry Local (تشغيل النماذج على الجهاز)** — إضافة قسم جديد بعنوان "Alternative Provider: Foundry Local" إلى [00-course-setup/README.md](./00-course-setup/README.md)، ويغطي التثبيت (`winget` / `brew`) و`foundry model run` و`foundry-local-sdk` وربط `FoundryLocalManager` بـ Microsoft Agent Framework عبر `OpenAIChatClient`.
- **استضافة وكلاء LangChain / LangGraph على Microsoft Foundry** — إضافة قسم جديد إلى [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) مع عينة قابلة للتشغيل [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) تستخدم `langchain-azure-ai[hosting]` و`ResponsesHostServer` (بروتوكول `/responses`)، استنادًا إلى [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — إضافة قسم جديد بعنوان "Real-World Example: Microsoft Project Opal" إلى [15-browser-use/README.md](./15-browser-use/README.md)، يعرض Opal باعتباره وكيلًا مؤسسيًا لاستخدام الكمبيوتر، ويربطه بمفاهيم الدورة (الإنسان ضمن حلقة التحكم، والثقة/الأمان، والتخطيط، والمهارات).
- **عينة Python ثانية للدرس 02** — إضافة [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (راجع "التغييرات" — نُقلت من دفتر ملاحظات Semantic Kernel السابق) وربطها بملف README الخاص بالدرس.
- إضافة قسم **النماذج وموفّرو الخدمات** إلى [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### تغييرات

- **Chat Completions → Responses API (Python).** رُحّلت العينات التي تستدعي النموذج مباشرةً من Chat Completions إلى Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)، باستخدام عميل `OpenAI` مع نقطة النهاية المستقرة Azure OpenAI `/openai/v1/` (من دون `api_version`). تشمل العينات المتأثرة ما يلي:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — الشرح الكامل لاستدعاء الدوال (تسطيح مخطط الأداة إلى تنسيق Responses، وإرجاع نتائج الأدوات على هيئة `function_call_output` و`max_output_tokens` وما إلى ذلك).
- **GitHub Models → Azure OpenAI.** خدمة GitHub Models متقادمة (سيُحال استخدامها إلى التقاعد في **يوليو 2026**) ولا تدعم Responses API. حُوّلت جميع مسارات الشيفرة الخاصة بـ GitHub Models إلى Azure OpenAI / Microsoft Foundry في عينات Python و.NET:
  - Python: دفاتر سير العمل في الدرس 08 (`01`–`03`)، والدرس 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04` و`07` و`08` `*-dotnet-agent-framework.cs` + المستندات المصاحبة `.md`، ودفاتر سير عمل dotNET للدرس 08/`.md` (`01`–`03`) تستخدم الآن `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` مع `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** أُعيدت كتابة `02-semantic-kernel.ipynb` السابق لاستخدام Microsoft Agent Framework مع Azure OpenAI (Responses API)، وأُعيدت تسميته إلى `02-python-agent-framework-azure-openai.ipynb`.
- **توحيد الاستخدام على `FoundryChatClient` + `as_agent`.** وُحّد استخدام الشيفرة في ملفات README ودفاتر الملاحظات التي أشارت إلى `AzureAIProjectAgentProvider` وفق النمط المعتمد في الدرس 01 وعينات إطار العمل نفسه: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` مع `provider.as_agent(...)`. طُبّق التحديث على ملفات README ودفاتر الملاحظات في الدروس 02–14 (مثل ذاكرة الدرس 13 وجميع دفاتر ملاحظات الدرس 14 و`11-agentic-protocols/code_samples/github-mcp/app.py`).
- **تسمية المنتجات.** أُعيدت التسمية في المحتوى الإنجليزي:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (لم تتغير: "Azure OpenAI" و"Azure AI Search" و"Azure AI Inference" وأسماء متغيرات البيئة.)
- **التبعيات** ([requirements.txt](../../requirements.txt)):
  - تثبيت إصدارات `agent-framework>=1.10.0` و`agent-framework-foundry>=1.10.0` و`agent-framework-openai>=1.10.0`.
  - تثبيت الإصدار `openai>=1.108.1` (الحد الأدنى المطلوب لـ Responses API).
  - إزالة `azure-ai-inference` (كان يُستخدم فقط في عينات GitHub Models التي رُحّلت).
- **إعداد البيئة** ([.env.example](../../.env.example)): إزالة متغيرات GitHub Models (`GITHUB_TOKEN` و`GITHUB_ENDPOINT` و`GITHUB_MODEL_ID`)، وإضافة `AZURE_OPENAI_ENDPOINT` و`AZURE_OPENAI_DEPLOYMENT` و`AZURE_OPENAI_API_KEY` الاختياري، وتحديث التسمية لتصبح Microsoft Foundry.
- **المستندات** — تحديث [00-course-setup/README.md](./00-course-setup/README.md) و[AGENTS.md](./AGENTS.md) و[README.md](./README.md) و[STUDY_GUIDE.md](./STUDY_GUIDE.md) لتضمين ما سبق (متغيرات بيئة الإعداد، ومقتطف التحقق، وإرشادات موفّري الخدمات، والتسمية).

### أُزيل

- إزالة خطوات بدء استخدام GitHub Models ومتغيرات البيئة من مستندات الإعداد (استُعيض عنها بـ Azure OpenAI / Microsoft Foundry).

### الأمان / الخصوصية (تنظيف المحتوى قبل مشاركته علنًا)

- مسح مخرجات تنفيذ دفاتر Jupyter التي كشفت عن **معرّف اشتراك Azure** حقيقي، وأسماء مجموعة الموارد / الموارد، ومعرّف اتصال Bing، بالإضافة إلى **مسارات الملفات المحلية وأسماء المستخدمين** الخاصة بالمطوّر، في:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- التحقق من عدم بقاء أي مفاتيح API أو رموز وصول أو معرّفات اشتراك أو مسارات شخصية في المحتوى الإنجليزي المُتتبَّع (الإشارات المتبقية إلى `GITHUB_TOKEN` هي رمز GitHub Actions في مسارات العمل ورمز PAT لخادم GitHub MCP في إعداد الدرس 11 — وكلاهما مشروع ولا يرتبط بـ GitHub Models).

### ملاحظات وقيود معروفة

- **لم تُنفّذ/تُترجم.** هذه عينات تعليمية حُدّثت لضمان صحة استخدام API والتسمية؛ ولم تُشغّل على موارد Azure مباشرة، كما لم تُترجم عينات .NET في هذه البيئة. تحقّق منها باستخدام نشر Microsoft Foundry / Azure OpenAI الخاص بك.
- **يجب أن يدعم نشر النموذج Responses API.** استخدم نشرًا مثل `gpt-4.1-mini` أو `gpt-4.1` أو نموذج `gpt-5.x`. تدعم النماذج الأقدم الوظائف الأساسية لـ Responses، لكن ليس كل الميزات.
- **إصدار إطار عمل الوكلاء.** تستهدف العينات أحدث إصدار من MAF (`>=1.10.0`). استدعاء إنشاء الوكيل المعتمد هو `client.as_agent(...)`؛ وقد جرى التحقق من واجهات API بالاستناد إلى المستندات المنشورة لإطار العمل وإلى إصدار مُثبّت. إذا ثبّت إصدارًا مختلفًا، فتحقّق من توفر الدوال (`as_agent` مقابل `create_agent`).
- **دفتر سير العمل 04 للدرس 08** يحتفظ عمدًا بـ `AzureAIAgentClient` (من `agent-framework-azure-ai`) لأنه يستخدم الأدوات المستضافة في Microsoft Foundry Agent Service (تأصيل Bing ومفسّر الشيفرة)؛ وهو يعتمد بالفعل على Responses.
- **النشر الافتراضي لـ .NET.** كانت عينتان لسير العمل dotNET في الدرس 08 تثبّتان نموذجًا محددًا في الشيفرة؛ وأصبحتا الآن تستخدمان افتراضيًا `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). إذا اعتمدت العينة على إدخال متعدد الوسائط/الرؤية، فعيّن `AZURE_OPENAI_DEPLOYMENT` إلى نموذج مناسب.
- **Foundry Local** يوفّر نقطة نهاية **Chat Completions** متوافقة مع OpenAI ومخصصة للتطوير المحلي؛ استخدم Azure OpenAI / Microsoft Foundry للاستفادة من مجموعة ميزات Responses API كاملة.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->