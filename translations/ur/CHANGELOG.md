# تبدیلیوں کا ریکارڈ

میں کی گئی تمام اہم تبدیلیاں **AI Agents for Beginners** کورس اس فائل میں درج ہیں۔

## [Released] — 2026-12-07

### شامل کیا گیا

- **ذاتی اکاؤنٹ سے Azure میں سائن ان کرنے کی رہنمائی** میں [کورس سیٹ اپ](./00-course-setup/README.md)، جس میں ٹیننٹ کا انتخاب، اختیاری ٹیننٹ پننگ، Foundry پروجیکٹ تک رسائی، سیٹ اپ کی توثیق، اور توثیق سے متعلق مسائل کا حل شامل ہے۔
- **قابلِ عمل Foundry پرامپٹ ایجنٹ اور Copilot ہارنس کی مثالیں** سبق 02 میں، نیز پرامپٹ، ہوسٹڈ، اور Microsoft کے ایجنٹوں کی دیگر اقسام کا موازنہ کرنے والی رہنمائی۔
- **اختیاری ریموٹ A2A انحصار** میں [سبق 11](./11-agentic-protocols/README.md)، جنہیں کورس کی ڈیفالٹ تنصیب سے الگ رکھا گیا ہے کیونکہ ان کا ورک فلو نوٹ بک ان-پروسیس اشتراک کا مظاہرہ کرتا ہے۔
- **سبق 08 کی بیک وقت سفری مثال درست کی گئی** تاکہ پلانر آزادانہ طور پر کام کرے، ہر اسٹریم کیے گئے جواب پر اس کے ایگزیکیوٹر کی ID درج ہو، اور رہنما نوٹ بک کے fan-out گراف سے مطابقت رکھے نیز یہ وضاحت کرے کہ ترتیبی انحصار کب استعمال کرنا ہے۔

### تبدیل کیا گیا

- **کورس کا تازہ کردہ تعارف اور سیکھنے کی رہنمائی** مرکزی README اور [مطالعے کی رہنما کتاب](./STUDY_GUIDE.md)میں، تاکہ Foundry، براہِ راست Azure OpenAI، اور مقامی فراہم کنندہ کے طریقے واضح ہوں اور اسباق کی پیشگی ضروریات کے لنکس شامل ہوں۔
- **Foundry پر مبنی Python Agent Framework نوٹ بکس کے لیے توثیق کو معیاری بنایا گیا** Azure CLI اسناد کے ذریعے، اختیاری ٹیننٹ ہدف بندی اور قابلِ عمل ابتدائی جانچوں کے ساتھ۔ Azure کی کوئی فعال ترتیبات یا اسناد شامل نہیں ہیں۔
- **ڈیفالٹ SDK انحصاری پن تازہ کیے گئے** اور اختیاری A2A اڈاپٹر اور SDK کو الگ سے دستاویزی شکل دی گئی `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **سبق 11 کے MCP سرور کو MCP SDK 2.x پر منتقل کیا گیا `MCPServer` API**, اس کے براہِ راست کلائنٹ کو تازہ کیا گیا `streamable_http_client`، اور Chainlit ڈیمو کے MCP 1.x انحصار کے مجموعے کو الگ رکھا گیا۔ پروٹوکول کی مثال میں فرسودہ سرور کی جانب سے شروع کردہ سیمپلنگ یا لاگنگ نوٹیفکیشنز کے بغیر پیش رفت اور معلومات طلب کرنے کا مظاہرہ کیا گیا ہے۔
- **اسموک ٹیسٹ کی اجازت سے متعلق رہنمائی درست کی گئی** تاکہ ورک لوڈ کی شناخت کے لیے Foundry Agent Consumer استعمال ہو، بجائے اس کے کہ ڈویلپر کا Foundry User کردار استعمال کیا جائے۔

### توثیق اور حدود

- موجودہ روٹ اور الگ تھلگ Chainlit انحصاری مجموعے کامیابی سے حل ہو گئے `pip install --dry-run`؛ شائع شدہ پیکیج انڈیکسز نے تصدیق کی کہ پن کیے گئے Agent Framework، Azure، اور MCP ورژنز موجودہ ہیں۔
- MCP ایونٹ اسٹور کے چھ ٹیسٹ کامیاب ہوئے۔ MCP SDK 2.3.0 پر لوپ بیک انٹیگریشن رن نے ٹولز کی فہرست دکھائی، معلومات طلب کرنے کی درخواست قبول کی، سرور کے تینوں ٹول چلائے، اور پیش رفت کے کال بیکس وصول کیے؛ بیک وقت سفری گراف بھی مقامی ٹیسٹ ایجنٹس کے ساتھ Agent Framework Core 1.26.0 پر کامیاب رہا۔
- اس سے پہلے کی براہِ راست توثیق میں Python Agent Framework کی دس بنیادی نوٹ بکس اور سبق 02 کی پرامپٹ ایجنٹ اور ہارنس مثالیں شامل تھیں، اور توثیق کے پانچ مخصوص ٹیسٹ کامیاب ہوئے تھے۔ یہ موجودہ انحصاری تازہ کاری سے پہلے کی ہے اور اس بات کی تصدیق نہیں کرتی کہ ہر نوٹ بک موجودہ پنز پر کامیاب ہوتی ہے۔
- اختیاری A2A پیکیج کے جوڑے نے انحصار کی جانچ اور مقامی کلائنٹ کی تشکیل کامیابی سے مکمل کی۔ ریموٹ A2A باہمی مطابقت کی جانچ نہیں کی گئی۔
- ذاتی اکاؤنٹ سے سائن ان، ہوسٹڈ Foundry پر عمل درآمد، Azure پر مبنی نوٹ بک رنز، سبق 08 کا Bing کنکشن ورک فلو، اور ہوسٹڈ ایجنٹ کی تعیناتی کی براہِ راست جانچ نہیں کی گئی؛ سبق 08 کے ورک فلو کو مقامی ٹیسٹ ایجنٹس کے ساتھ آزمایا گیا۔
- کوئی فعال پروجیکٹ ترتیبات یا اسناد شامل نہیں کی گئیں، اور ترجمے کی فائلوں میں کوئی تبدیلی نہیں کی گئی۔

## [Released] — 2026-12-02

### شامل کیا گیا

- **Microsoft ایجنٹ کی اقسام کا جائزہ** میں [سبق 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot کے اعلانیہ/حسبِ ضرورت انجن ایجنٹس اور Microsoft Foundry کے پرامپٹ، آواز پر مبنی پرامپٹ، اور ہوسٹڈ ایجنٹس؛ Microsoft Copilot ہارنس (پیش نظارہ) رن ٹائم سے متعلق رہنمائی؛ انتخابی رہنما اور علم جانچنے کے تین سوالات۔
- **باہمی روابط** سے [سبق 01](./01-intro-to-ai-agents/README.md), [سبق 14](./14-microsoft-agent-framework/README.md)، اور [سبق 16](./16-deploying-scalable-agents/README.md)، نیز سبق 12 اور 13 میں سیاق و سباق کی انجینئرنگ اور میموری کے لنکس۔

### تبدیل کیا گیا

- **سبق 02 میں سروس سے متعلق رہنمائی** اب Microsoft Foundry Agent Service استعمال کرتی ہے (جو پہلے Azure AI Agent Service کہلاتی تھی)، عمومی پیش نظارہ ہونے کا دعویٰ ہٹاتی ہے، کورس کے V2 اسٹیک کو پرانے thread/run SDK کی مثالوں سے الگ کرتی ہے، اور موجودہ دستاویزات کے لنکس دیتی ہے۔
- **سبق 16 کی ہوسٹنگ سے متعلق رہنمائی** اب ہوسٹڈ ایجنٹ میں اپنی آرکیسٹریشن رکھنے اور پرامپٹ ایجنٹ میں Foundry کے زیرِ انتظام آرکیسٹریشن کے درمیان فرق واضح کرتی ہے۔ Microsoft Copilot ہارنس کا پیش نظارہ پروڈکشن ورک لوڈز کے لیے تجویز نہیں کیا جاتا۔
- **موجودہ ذرائع کے مطابق کی گئی اصلاحات** میں معاون Microsoft 365 اعلانیہ ایجنٹ کے منظرناموں کے لیے تجویز کردہ پرو کوڈ طریقے کے طور پر Work IQ Dev Tools شامل ہیں، اور Copilot Studio کے اس اختیار کا ذکر ہے جس سے معیاری ہارنس ایجنٹ سے ہارنس سے تقویت یافتہ ایجنٹ بنایا جا سکتا ہے۔

### نوٹس اور معلوم حدود

- Foundry کے اعلانیہ ورک فلو کا (پیش نظارہ) متروک ہو گیا **1 دسمبر 2026 کو**; ؛ جائزے میں Microsoft Agent Framework کے کوڈ پر مبنی آرکیسٹریشن اور منتقلی کی رہنمائی کی طرف اشارہ کیا گیا ہے۔
- ذرائع کی جانچ کی تاریخ **2 دسمبر 2026**. کوڈ کی مثالیں، نوٹ بکس، انحصار، اور CI تبدیل نہیں کیے گئے۔ ترجمے اور ترجمہ شدہ تصاویر انضمام کے بعد Co-op Translator کے لیے چھوڑ دی گئی ہیں۔

## [Released] — 2026-07-14

اس ریلیز میں کورس کو دو نئے فرسودہ ماڈلز سے ہٹا کر، باقی نوٹ بک اسباق کو مستحکم Microsoft Agent Framework API پر منتقل کیا گیا ہے، اور Python نوٹ بکس کی توثیق ایک فعال Microsoft Foundry تعیناتی کے خلاف کی گئی ہے۔

### تبدیل کیا گیا

- **فرسودہ ماڈلز کا استعمال ترک کیا گیا (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** دونوں `gpt-4.1` اور `gpt-4.1-mini` اب فرسودہ ہیں (اشاعت شدہ ریٹائرمنٹ کی تاریخ **14 اکتوبر 2026**)۔ کورس میں ہر حوالہ تبدیل کر دیا گیا (دستاویزات، `.env.example`، Python/.NET نوٹ بکس اور نمونے) غیر فرسودہ `gpt-5-mini`سے۔ سبق 16 کی ماڈل روٹنگ کی مثال میں چھوٹے اور/بڑے کا تقابل برقرار ہے، جس میں استعمال ہوتے ہیں `gpt-5-nano` (چھوٹا) اور `gpt-5-mini` (بڑا)۔ شامل کردہ فریقِ ثالث فائلیں ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))، تاریخی GitHub Models متن، اور `azure-openai-to-responses` اسکل کے صلاحیتوں سے متعلق نوٹس جان بوجھ کر تبدیل نہیں کیے گئے۔
- **سبق 14 کی ہینڈ آف نوٹ بک مستحکم API پر منتقل کی گئی.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) اب استعمال کرتی ہے `agent_framework.orchestrations.HandoffBuilder` کے ساتھ `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`پر مبنی اسٹریمِنگ، اور `FoundryChatClient` (ہٹائے گئے pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` علامتوں کی جگہ).
- **سبق 14 کی ہیومن-اِن-دی-لوپ نوٹ بک مستحکم API پر منتقل کی گئی.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) اب توقف کرتی ہے بذریعہ `ctx.request_info(...)` + `@response_handler` (ہٹائے گئے `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)کی جگہ، اس کے ساتھ بناتی ہے `WorkflowBuilder(start_executor=..., output_executors=[...])`، منظم آؤٹ پٹ چلاتی ہے بذریعہ `default_options={"response_format": ...}`، اور نوٹ بک کو بغیر نگرانی چلانے کے لیے اسکرپٹ شدہ جواب استعمال کرتی ہے (کوئی بلاک کرنے والا نہیں `input()`).
- **ماحول کی ترتیبات** ([.env.example](../../.env.example)): ماڈل تعیناتی کے نام تبدیل کر کے `gpt-5-mini`کر دیے؛ شامل کیا `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (سبق 16 کی روٹنگ) اور پہلے سے غائب `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (سبق 15 کا براؤزر استعمال).
- **انحصار** ([requirements.txt](../../requirements.txt)): پن کیا گیا `agent-framework`, `agent-framework-foundry`، اور `agent-framework-openai` کو `~=1.10.0` ایک باہم مطابقت رکھنے والے، توثیق شدہ مجموعے کے لیے (1.11.0 میں ان سطحوں پر تجرباتی، پچھلے ورژنز سے غیر مطابقت رکھنے والی تبدیلیاں شامل ہیں جو یہ اسباق استعمال کرتے ہیں).

### نوٹس اور معلوم حدود

- **فعال Microsoft Foundry کے خلاف توثیق شدہ.** Python نوٹ بکس کو بغیر ہیڈ کے چلایا گیا `nbconvert` ایک Microsoft Foundry پروجیکٹ کے خلاف، جس میں استعمال ہوئے `gpt-5-mini` (اور `gpt-5-nano` سبق 16 کی روٹنگ کے لیے)۔ اپنے پروجیکٹ میں ان کے مساوی غیر فرسودہ ماڈلز تعینات کریں؛ نوٹ بکس تعیناتی کا نام یہاں سے پڑھتی ہیں `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **بعض اسباق کے لیے اب بھی اضافی وسائل درکار ہیں.** سبق 05 کو Azure AI Search درکار ہے؛ سبق 08 کے Bing-grounding ورک فلو (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) کو Bing کنکشن اور Microsoft Foundry Agent Service کے ہوسٹڈ ٹولز درکار ہیں؛ سبق 13 کو (Cognee) اور سبق 17 کو (Foundry Local) اپنے رن ٹائم درکار ہیں۔

## [Released] — 2026-07-13

اس ریلیز میں تعیناتی کے سفر کو مکمل کرنے والے دو نئے اسباق شامل کیے گئے ہیں—ایجنٹس کو Microsoft Foundry کے ذریعے توسیع دینا اور انہیں ایک ورک اسٹیشن تک محدود کرنا—نیز ایک اسموک ٹیسٹ پائپ لائن، تازہ کردہ کورس نیویگیشن، سیکھنے والوں کے لیے نئی مہارتیں، اور تازہ کردہ برانڈنگ بھی شامل ہے۔

### شامل کیا گیا

- **سبق 16 — Microsoft Foundry کے ساتھ قابلِ توسیع ایجنٹس کی تعیناتی.** نیا سبق [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) اور قابلِ عمل نوٹ بک [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) ایک پروڈکشن کسٹمر سپورٹ ایجنٹ بنانے کے لیے (ٹولز، RAG، میموری، ماڈل روٹنگ، جوابی کیشنگ، انسانی منظوری، جانچ کا مرحلہ، اور OpenTelemetry ٹریسنگ)، ترقیاتی/تعیناتی/رن ٹائم کے Mermaid خاکوں، علم جانچنے کے سوال، اسائنمنٹ، اور چیلنج کے ساتھ۔
- **سبق 17 — Foundry Local اور Qwen کے ساتھ مقامی AI ایجنٹس بنانا.** نیا سبق [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) اور نوٹ بک [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) ایک مکمل طور پر آلے پر چلنے والا انجینئرنگ معاون بنانے کے لیے (Foundry Local کے ذریعے Qwen فنکشن کالنگ، سینڈ باکس میں بند فائل ٹولز، Chroma کے ساتھ مقامی RAG، اختیاری مقامی MCP)، مقامی استعمال تک محدود / مقامی RAG / اور ٹول کالنگ کے خاکوں، علم جانچنے کے سوال، اسائنمنٹ، اور چیلنج کے ساتھ۔
- **اسموک ٹیسٹ پائپ لائن.** نیا [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) ورک فلو [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) کے تحت فی سبق کیٹلاگز کے ساتھ [tests/](./tests/README.md) سبق 01، 04، 05، اور 16 کے قابلِ تعیناتی ایجنٹس کے لیے، نیز ایک انڈیکس README جو ہر کیٹلاگ کو اس کے سبق اور ہوسٹڈ ایجنٹ کے نام سے منسلک کرتی ہے۔ سبق 16 میں "تعینات کردہ ایجنٹ کی اسموک ٹیسٹس کے ذریعے توثیق" کا ایک حصہ شامل کیا گیا ہے؛ سبق 01/04/اور 05 میں اسموک ٹیسٹ کا اختیاری حوالہ شامل کیا گیا ہے۔
- **سیکھنے والوں کی مہارتیں.** کے تحت نئی Agent Skills `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (سبق 16 اور 17 کی رہنمائی کو پیکیج کرنے کے لیے)، اور [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (فعال Microsoft Foundry کے خلاف نوٹ بک کے نمونوں کی توثیق کرنے کا طریقہ / Azure OpenAI سیٹ اپ).
- **نوٹ بک کی توثیق چلانے والا.** نیا [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) جو ہر Python نوٹ بک کو بغیر ہیڈ کے چلاتا ہے `nbconvert` اور کامیابی کی/ناکامی کی میٹرکس (کے ساتھ `results.json`)۔ یہ خودکار طور پر ریپو کی روٹ ڈائریکٹری اور Python کا پتا لگاتا ہے، غیر کورس نوٹ بکس کو خارج کرتا ہے (`.venv`, `site-packages`, `translations`، اسکل ٹیمپلیٹ کے اثاثے) اور `.NET` ڈیفالٹ کے طور پر نوٹ بکس کو خارج کرتا ہے، اور معاونت کرتا ہے `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`، اور `-Python`.
- **کورس نیویگیشن.** سبق 11–15 کے لیے پچھلے/اور اگلے سبق کے لنکس شامل کیے گئے (جو پہلے موجود نہیں تھے) تاکہ دونوں سمتوں میں پورا کورس 00 → 18 تک جڑ جائے۔
- **نئے تھمب نیلز.** سبق 16 اور 17 کے لیے سبق کے تھمب نیلز، نیز ریپوزٹری کی تازہ کردہ سوشل تصویر [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (اب دو نئے اسباق اور ان کے `aka.ms/ai-agents-beginners` URL).
- **انحصار** ([requirements.txt](../../requirements.txt)): شامل کیا گیا `foundry-local-sdk` اور `chromadb` سبق 17 کے لیے۔

### تبدیل کیا گیا

- **مرکزی [README.md](./README.md)** کا اسباق کا جدول: اب سبق 16 اور 17 اپنے مواد کے لنکس دیتے ہیں (جو پہلے "جلد آ رہا ہے" تھے)؛ ریپوزٹری کی تصویر کو تازہ کر کے `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: میں سبق بہ سبق رہنما اور سیکھنے کے راستوں میں سبق 16 اور 17 شامل کیے گئے، نیز "تعینات کردہ ایجنٹس کی اسموک ٹیسٹس کے ذریعے توثیق" کا ایک حصہ شامل کیا گیا۔
- **[AGENTS.md](./AGENTS.md)**: میں اسباق کی تعداد/کی تفصیل (00–18)تازہ کی گئی، اسموک ٹیسٹنگ کی توثیق کا حصہ شامل کیا گیا، اور سبق 16/اور 17 کے نمونوں کے نام رکھنے کی مثالیں شامل کی گئیں۔
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "میں "پچھلا سبق" اب سبق 17 کی طرف اشارہ کرتا ہے (جو پہلے سبق 15 تھا)، اور یوں سلسلہ مکمل ہوتا ہے۔
- **غیر متروک ماڈلز کے حوالے معیاری بنائے.** تمام `gpt-4o` / `gpt-4o-mini` حوالہ جات کورس بھر میں (دستاویزات، `.env.example`، Python/.NET نوٹ بکس اور نمونے) کے ساتھ `gpt-4.1-mini` — `gpt-4o` (تمام ورژنز) 2026 میں ریٹائر ہو رہا ہے۔ سبق 16 کی ماڈل روٹنگ کی مثال ایک چھوٹا/بڑے کے ساتھ تقابل `gpt-4.1-mini` (چھوٹے) اور `gpt-4.1` (بڑے)۔ Python نوٹ بکس اب ماحولیاتی متغیرات سے ماڈل منتخب کرتے ہیں (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) ماڈل کا نام ہارڈ کوڈ کرنے کے بجائے۔

### نوٹس اور معلوم حدود

- **اجازتِ رسائی کا ابتدائی ٹیسٹ.** Azure OIDC راز ترتیب دیں (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) اور ورک لوڈ شناخت کو تفویض کریں **Foundry Agent Consumer** ہر ہدفی ایجنٹ پر، یا متعدد ایجنٹس کی جانچ کے وقت پروجیکٹ کی سطح پر۔ ورک فلو شناخت کو ڈویلپر کا **Foundry User** کردار درکار نہیں۔ دیکھیں [ٹیسٹس/README.md](./tests/README.md).
- **سبق 17 صرف مقامی طور پر چلتا ہے.** اس کا کوئی Foundry Responses endpoint نہیں، اس لیے ابتدائی ٹیسٹ کی کارروائی لاگو نہیں ہوتی؛ اسے اپنی ورک اسٹیشن پر نوٹ بک چلا کر جانچیں۔

## [Released] — 2026-07-06

اس ریلیز میں کورس کو منتقل کیا گیا ہے **Azure OpenAI Responses API**, پروڈکٹ کے نام معیاری بنائے گئے ہیں **Microsoft Foundry** اور **Microsoft Agent Framework (MAF)**, GitHub Models کو ریٹائر کیا گیا ہے، SDK ورژنز اپ ڈیٹ کیے گئے ہیں، اور مقامی ماڈلز اور Foundry پر دیگر فریم ورکس کی میزبانی کے بارے میں نیا مواد شامل کیا گیا ہے۔

### شامل کیا گیا

- **مائیگریشن اسکل** — انسٹال کیا گیا [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (سے [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) کے تحت `.agents/skills/`، بشمول اس کے حوالہ جات اور اسکینر اسکرپٹ۔
- **Foundry Local (ڈیوائس پر ماڈلز چلائیں)** — "متبادل فراہم کنندہ: Foundry Local" کا نیا سیکشن [00-course-setup/README.md](./00-course-setup/README.md) انسٹالیشن کا احاطہ کرتا ہے (`winget` / `brew`), `foundry model run`، `foundry-local-sdk`، اور مربوط کرنے کا طریقہ `FoundryLocalManager` Microsoft Agent Framework کے ساتھ بذریعہ `OpenAIChatClient`.
- **LangChain کی میزبانی / Microsoft Foundry پر LangGraph ایجنٹس** — نیا سیکشن [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) اور چلانے کے قابل ایک نمونہ [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) استعمال کرتے ہوئے `langchain-azure-ai[hosting]` اور `ResponsesHostServer` (پروٹوکول `/responses` ،)کی بنیاد پر [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — "حقیقی دنیا کی مثال: Microsoft Project Opal" کا نیا سیکشن [15-browser-use/README.md](./15-browser-use/README.md) Opal کو انٹرپرائز کمپیوٹر استعمال کرنے والے ایجنٹ کے طور پر پیش کرتا ہے اور اسے کورس کے تصورات سے جوڑتا ہے (انسان کی شمولیت، اعتماد/سیکیورٹی، منصوبہ بندی، Skills).
- **سبق 02 کا دوسرا Python نمونہ** — شامل کیا گیا [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) ("تبدیلیاں" دیکھیں — سابقہ Semantic Kernel نوٹ بک سے منتقل کیا گیا) اور سبق کی README میں اس کا لنک دیا گیا۔
- **ماڈلز اور فراہم کنندگان** سیکشن شامل کیا گیا [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### تبدیلیاں

- **Chat Completions → Responses API (Python).** وہ نمونے جو ماڈل کو براہِ راست کال کرتے تھے، Chat Completions سے Responses API پر منتقل کیے گئے (`client.responses.create(input=..., store=False)`, `resp.output_text`)، استعمال کرتے ہوئے `OpenAI` کلائنٹ، مستحکم Azure OpenAI `/openai/v1/` اینڈپوائنٹ (کوئی نہیں `api_version`)۔ متاثرہ نمونوں میں شامل ہیں:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — فنکشن کالنگ کی مکمل رہنمائی (ٹول اسکیما کو Responses فارمیٹ میں سادہ کیا گیا، ٹول کے نتائج اس صورت میں واپس کیے گئے `function_call_output`, `max_output_tokens`، وغیرہ۔).
- **GitHub Models → Azure OpenAI.** GitHub Models متروک ہے (جولائی 2026 میں ریٹائر ہو رہا ہے **جولائی 2026**) اور Responses API کو سپورٹ نہیں کرتا۔ GitHub Models کے کوڈ کے تمام راستے Azure OpenAI میں تبدیل کیے گئے / Python اور .NET کے تمام نمونوں میں Microsoft Foundry:
  - Python: سبق 08 کے ورک فلو نوٹ بکس (`01`–`03`)، سبق 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + ساتھی `.md` دستاویزات، اور سبق 08 کے dotNET ورک فلو نوٹ بکس/`.md` (`01`–`03`) اب استعمال کرتے ہیں `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` کے ساتھ `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** سابقہ `02-semantic-kernel.ipynb` کو Azure OpenAI کے ساتھ Microsoft Agent Framework استعمال کرنے کے لیے دوبارہ لکھا گیا (Responses API) اور اس کا نام تبدیل کرکے رکھا گیا `02-python-agent-framework-azure-openai.ipynb`.
- **معیاری بنایا گیا `FoundryChatClient` + `as_agent`.** README اور نوٹ بک کا وہ کوڈ جس میں حوالہ موجود تھا `AzureAIProjectAgentProvider` سبق 01 اور فریم ورک کے اپنے نمونوں میں استعمال ہونے والے مستند انداز کے مطابق معیاری بنایا گیا: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` کے ساتھ `provider.as_agent(...)`۔ سبق 02–14 کی READMEs اور نوٹ بکس میں اپ ڈیٹ کیا گیا (مثلاً سبق 13 کی میموری، سبق 14 کی تمام نوٹ بکس، `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **پروڈکٹ کے نام.** انگریزی مواد میں ہر جگہ نام تبدیل کیے گئے:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (غیر تبدیل شدہ: "Azure OpenAI"، "Azure AI Search"، "Azure AI Inference"، اور ماحولیاتی متغیرات کے نام۔)
- **انحصار** ([requirements.txt](../../requirements.txt)):
  - متعین کیا گیا `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - متعین کیا گیا `openai>=1.108.1` (Responses API کے لیے کم از کم ورژن).
  - ہٹایا گیا `azure-ai-inference` (یہ صرف منتقل شدہ GitHub Models نمونوں میں استعمال ہوتا تھا).
- **ماحولیاتی ترتیب** ([.env.example](../../.env.example)): GitHub Models کے متغیرات ہٹائے گئے (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)؛ شامل کیے گئے `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`، اور اختیاری `AZURE_OPENAI_API_KEY`؛ نام Microsoft Foundry کے مطابق اپ ڈیٹ کیے گئے۔
- **دستاویزات** — اپ ڈیٹ کیا گیا [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)، اور [STUDY_GUIDE.md](./STUDY_GUIDE.md) مندرجہ بالا کے لیے (ترتیب کے ماحولیاتی متغیرات، تصدیقی کوڈ، فراہم کنندہ کی رہنمائی، نام).

### ہٹایا گیا

- ترتیب کی دستاویزات سے GitHub Models کے تعارفی مراحل اور ماحولیاتی متغیرات (Azure OpenAI نے ان کی جگہ لے لی / Microsoft Foundry).

### سیکیورٹی / رازداری (عوامی اشتراک کی صفائی)

- Jupyter نوٹ بک کے وہ اجرا شدہ نتائج صاف کیے جن میں حقیقی **Azure سبسکرپشن ID**, وسائل گروپ کے / وسائل کے نام اور Bing کنکشن ID، نیز ڈویلپر کے **مقامی فائل کے راستے اور صارف نام**, لیک ہو گئے تھے:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- تصدیق کی گئی کہ ٹریک کیے جانے والے انگریزی مواد میں کوئی API کلید، ٹوکن، سبسکرپشن ID، یا ذاتی راستہ باقی نہیں (وہ `GITHUB_TOKEN` حوالہ جات جو باقی ہیں، وہ ورک فلو میں GitHub Actions ٹوکن اور سبق 11 کی ترتیب میں GitHub MCP سرور PAT ہیں — دونوں جائز ہیں اور GitHub Models سے غیر متعلق ہیں).

### نوٹس اور معلوم حدود

- **نہیں چلائے گئے/کمپائل کیے گئے.** یہ تعلیمی نمونے API/کے درست ناموں کے مطابق اپ ڈیٹ کیے گئے ہیں؛ انہیں لائیو Azure وسائل پر نہیں چلایا گیا، اور اس ماحول میں .NET نمونے کمپائل نہیں کیے گئے۔ اپنے Microsoft Foundry کے خلاف توثیق کریں / Azure OpenAI ڈیپلائمنٹ۔
- **ماڈل ڈیپلائمنٹ کو Responses API سپورٹ کرنا چاہیے.** ایسی ڈیپلائمنٹ استعمال کریں جیسے `gpt-4.1-mini`, `gpt-4.1`، یا ایک `gpt-5.x` ماڈل۔ پرانے ماڈلز بنیادی Responses فعالیت کو سپورٹ کرتے ہیں، لیکن ہر فیچر کو نہیں۔
- **ایجنٹ فریم ورک کا ورژن.** نمونے تازہ ترین MAF کو ہدف بناتے ہیں (`>=1.10.0`)۔ ایجنٹ بنانے کی مستند کال یہ ہے `client.as_agent(...)`؛ APIs کی تصدیق فریم ورک کی شائع شدہ دستاویزات اور انسٹال شدہ بلڈ کے ذریعے کی گئی۔ اگر آپ کوئی مختلف ورژن پن کرتے ہیں تو طریقوں کی دستیابی کی تصدیق کریں (`as_agent` کے مقابلے میں `create_agent`).
- **سبق 08 کا ورک فلو نوٹ بک 04** جان بوجھ کر برقرار رکھتا ہے `AzureAIAgentClient` (سے `agent-framework-azure-ai`) کیونکہ یہ Microsoft Foundry Agent Service کے میزبانی کردہ ٹولز استعمال کرتا ہے (Bing grounding، code interpreter)؛ یہ پہلے ہی Responses پر مبنی ہے۔
- **..NET کی ڈیفالٹ ڈیپلائمنٹ.** سبق 08 کے .NET ورک فلو کے دو نمونوں میں پہلے ایک مخصوص ماڈل ہارڈ کوڈ تھا؛ اب ان کی ڈیفالٹ ترتیب یہ ہے `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)۔ اگر کوئی نمونہ ملٹی موڈل پر منحصر ہو/ویژن ان پٹ، تو ترتیب دیں `AZURE_OPENAI_DEPLOYMENT` کسی موزوں ماڈل پر۔
- **Foundry Local** OpenAI سے مطابقت رکھنے والا **Chat Completions** اینڈپوائنٹ فراہم کرتا ہے اور مقامی ترقی کے لیے بنایا گیا ہے؛ مکمل Responses API فیچر سیٹ کے لیے استعمال کریں / Microsoft Foundry

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->