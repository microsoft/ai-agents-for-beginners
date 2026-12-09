# تبدیلیوں کا ریکارڈ

تمام نمایاں تبدیلیاں جو **ابتدائی افراد کے لیے AI ایجنٹس** کورس میں کی گئی ہیں، اس فائل میں درج ہیں۔

## [Released] — 2026-12-07

### شامل کیا گیا

- **ذاتی اکاؤنٹ سے Azure میں سائن ان کرنے کی رہنمائی** میں [کورس کی ترتیب](./00-course-setup/README.md)، جس میں ٹیننٹ کا انتخاب، اختیاری ٹیننٹ پننگ، Foundry پروجیکٹ تک رسائی، سیٹ اپ کی تصدیق، اور توثیق کے مسائل حل کرنا شامل ہیں۔
- **قابلِ عمل Foundry prompt-agent اور Copilot harness کی مثالیں** سبق 02 میں، prompt، hosted، اور Microsoft ایجنٹس کی دیگر اقسام کا موازنہ کرنے والی رہنمائی کے ساتھ۔
- **اختیاری ریموٹ A2A انحصارات** میں [سبق 11](./11-agentic-protocols/README.md)، انہیں کورس کی طے شدہ تنصیب سے الگ رکھا گیا ہے، کیونکہ اس کا ورک فلو نوٹ بک in-process تعاون کا مظاہرہ کرتا ہے۔
- **سبق 08 کی بیک وقت سفری مثال درست کی** تاکہ planner آزادانہ طور پر کام کرے، ہر streamed جواب پر اس کے executor ID کا لیبل ہو، اور رہنما نوٹ بک کے fan-out گراف سے مطابقت رکھے اور بتائے کہ sequential dependency کب استعمال کرنی چاہیے۔

### تبدیلیاں

- **کورس کا تازہ کردہ جائزہ اور سیکھنے کی رہنمائی** مرکزی README اور [مطالعے کی رہنما](./STUDY_GUIDE.md)میں، Foundry، براہِ راست Azure OpenAI، اور مقامی provider کے راستے واضح کرتے ہوئے اور اسباق کی پیشگی ضروریات کے روابط شامل کرتے ہوئے۔
- **Foundry پر مبنی Python Agent Framework نوٹ بکس کے لیے توثیق کا طریقۂ کار یکساں بنایا** Azure CLI کی اسناد پر، اختیاری ٹیننٹ ہدف بندی اور قابلِ عمل ابتدائی جانچوں کے ساتھ۔ Azure کی کوئی فعال ترتیبات یا اسناد شامل نہیں ہیں۔
- **SDK کے طے شدہ انحصارات کے پن تازہ کیے** اور اختیاری A2A adapter اور SDK کو الگ سے دستاویز کیا `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **سبق 11 کے MCP سرور کو MCP SDK 2.x پر منتقل کیا `MCPServer` API**, اور اس کے براہِ راست client کو تازہ کیا `streamable_http_client`، اور Chainlit demo کے MCP 1.x انحصارات کو الگ رکھا۔ پروٹوکول کی مثال، فرسودہ server-initiated sampling یا logging notifications کے بغیر، پیش رفت اور elicitation دکھاتی ہے۔
- **smoke test کی اجازت سے متعلق رہنمائی درست کی** تاکہ workload identity کے لیے ڈویلپر کے Foundry User کردار کے بجائے Foundry Agent Consumer استعمال ہو۔

### توثیق اور حدود

- موجودہ root اور الگ تھلگ Chainlit انحصارات کے سیٹ کامیابی سے حل ہو گئے `pip install --dry-run`؛ شائع شدہ package indexes نے تصدیق کی کہ پن کیے گئے Agent Framework، Azure، اور MCP ورژنز تازہ ترین ہیں۔
- MCP event-store کے چھ ٹیسٹ کامیاب ہوئے۔ MCP SDK 2.3.0 پر loopback انٹیگریشن رن میں tools کی فہرست دکھائی گئی، elicitation قبول کی گئی، سرور کے تینوں tools چلائے گئے، اور progress callbacks موصول ہوئے؛ بیک وقت سفری گراف بھی مقامی test agents استعمال کرتے ہوئے Agent Framework Core 1.26.0 پر کامیاب ہوا۔
- اس سے پہلے کی live توثیق میں Python Agent Framework کی دس بنیادی نوٹ بکس اور سبق 02 کی prompt-agent اور harness مثالیں شامل تھیں، اور توثیق کے پانچ مخصوص ٹیسٹ کامیاب ہوئے۔ یہ موجودہ انحصارات کی تازہ کاری سے پہلے کی ہے اور اس بات کا ثبوت نہیں کہ ہر نوٹ بک موجودہ پنز پر کامیاب ہوتی ہے۔
- اختیاری A2A package کے جوڑے نے انحصارات کی جانچ اور مقامی client کی تشکیل کامیابی سے مکمل کی۔ ریموٹ A2A باہمی مطابقت کی جانچ نہیں کی گئی۔
- ذاتی اکاؤنٹ سے سائن ان، hosted Foundry پر عمل درآمد، Azure سے منسلک نوٹ بک رنز، سبق 08 کا Bing connection ورک فلو، اور hosted-agent کی تعیناتی کو live طور پر نہیں آزمایا گیا؛ سبق 08 کا ورک فلو مقامی test agents کے ساتھ آزمایا گیا۔
- پروجیکٹ کی کوئی فعال ترتیبات یا اسناد شامل نہیں کی گئیں، اور ترجمے کی فائلوں میں کوئی تبدیلی نہیں کی گئی۔

## [Released] — 2026-12-02

### شامل کیا گیا

- **Microsoft ایجنٹس کی اقسام کا جائزہ** میں [سبق 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot declarative/custom engine agents اور Microsoft Foundry prompt، voice-based prompt، اور hosted agents کے تقابلی جدول؛ Microsoft Copilot harness (پیش منظر) رن ٹائم کی رہنمائی؛ انتخابی رہنما اور علم جانچنے کے تین سوالات۔
- **باہمی روابط** سے [سبق 01](./01-intro-to-ai-agents/README.md), [سبق 14](./14-microsoft-agent-framework/README.md)، اور [سبق 16](./16-deploying-scalable-agents/README.md)، نیز اسباق 12 اور 13 میں context engineering اور memory کے روابط۔

### تبدیلیاں

- **سبق 02 میں سروس سے متعلق رہنمائی** اب Microsoft Foundry Agent Service استعمال کرتی ہے (جو پہلے Azure AI Agent Service کہلاتی تھی)، عمومی public-preview بیان ہٹا دیا گیا ہے، اور کورس کے V2 stack کو پرانے thread/run SDK کی مثالوں سے الگ بیان کیا گیا ہے، نیز موجودہ دستاویزات کے روابط شامل کیے گئے ہیں۔
- **سبق 16 میں hosting سے متعلق رہنمائی** اب hosted agent میں اپنی orchestration کا انتظام کرنے اور prompt agent میں Foundry کے زیرِ انتظام orchestration کے درمیان فرق واضح کرتی ہے۔ Microsoft Copilot harness preview کو production workloads کے لیے تجویز نہیں کیا جاتا۔
- **موجودہ ماخذ کے مطابق اصلاحات** میں معاون Microsoft 365 declarative-agent استعمال کے لیے Work IQ Dev Tools کو تجویز کردہ pro-code راستہ شامل کرنا، اور Copilot Studio میں standard-harness agent سے harness-powered agent بنانے کے اختیار کو شامل کرنا شامل ہے۔

### نوٹس اور معلوم حدود

- Foundry کے declarative workflows کا (پیش منظر) کو **1 دسمبر 2026**; کو بند کر دیا گیا؛ جائزے میں Microsoft Agent Framework کے code-based orchestration اور منتقلی کی رہنمائی کی طرف اشارہ ہے۔
- ماخذ کی جانچ کی تاریخ **2 دسمبر 2026**. کوڈ کی مثالیں، نوٹ بکس، انحصارات، اور CI میں کوئی تبدیلی نہیں کی گئی۔ انضمام کے بعد ترجمے اور ترجمہ شدہ تصاویر Co-op Translator کے لیے چھوڑ دی گئی ہیں۔

## [Released] — 2026-07-14

اس ریلیز میں دو نئے فرسودہ قرار دیے گئے ماڈلز کا استعمال ترک کیا گیا ہے، باقی سبق کی نوٹ بکس کو مستحکم Microsoft Agent Framework API پر منتقل کیا گیا ہے، اور Python نوٹ بکس کو فعال Microsoft Foundry تعیناتی کے خلاف جانچا گیا ہے۔

### تبدیلیاں

- **فرسودہ ماڈلز کا استعمال ترک کیا (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** دونوں `gpt-4.1` اور `gpt-4.1-mini` اب فرسودہ قرار دیے جا چکے ہیں (اشاعت میں دی گئی ریٹائرمنٹ کی تاریخ **14 اکتوبر 2026**)۔ کورس میں ہر حوالہ بدل دیا گیا (دستاویزات، `.env.example`، Python/.NET نوٹ بکس اور نمونے) غیر فرسودہ `gpt-5-mini`سے۔ سبق 16 کی model-routing مثال میں چھوٹے اور/بڑے کا مختصر موازنہ برقرار رکھا گیا ہے، جس میں استعمال ہوتے ہیں `gpt-5-nano` (چھوٹے) اور `gpt-5-mini` (بڑے)۔ شامل شدہ تیسرے فریق کی فائلیں ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))، تاریخی GitHub Models متن، اور `azure-openai-to-responses` skill کے صلاحیت سے متعلق نوٹس جان بوجھ کر تبدیل نہیں کیے گئے۔
- **سبق 14 کی handoff نوٹ بک مستحکم API پر منتقل کی گئی.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) اب استعمال کرتی ہے `agent_framework.orchestrations.HandoffBuilder` ، جس کے ساتھ `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`پر مبنی streaming ہے، اور ہٹائے گئے pre-1.0 `FoundryChatClient` (symbols کی جگہ استعمال کیا گیا ہے `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` علامات).
- **سبق 14 کی human-in-the-loop نوٹ بک مستحکم API پر منتقل کی گئی.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) اب توقف کرتی ہے `ctx.request_info(...)` + `@response_handler` (کے ذریعے، ہٹائے گئے `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)کی جگہ، `WorkflowBuilder(start_executor=..., output_executors=[...])`کے ساتھ بناتی ہے، `default_options={"response_format": ...}`کے ذریعے structured output چلاتی ہے، اور نوٹ بک کو بغیر نگرانی چلانے کے لیے scripted جواب استعمال کرتی ہے (بغیر کسی رکاوٹ کے `input()`).
- **ماحول کی تشکیل** ([.env.example](../../.env.example)): ماڈل کی تعیناتیوں کے نام تبدیل کر کے `gpt-5-mini`کر دیے؛ شامل کیا `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (سبق 16 کی routing) اور پہلے سے موجود نہ ہونے والی `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (سبق 15 کی browser-use).
- **انحصارات** ([requirements.txt](../../requirements.txt)): پن کیے گئے `agent-framework`, `agent-framework-foundry`، اور `agent-framework-openai` کو `~=1.10.0` ایک باہم مطابقت رکھنے والے، توثیق شدہ سیٹ کے لیے (1.11.0 میں ان سرفیسز کے لیے تجرباتی، توڑنے والی تبدیلیاں شامل ہیں جنہیں یہ اسباق استعمال کرتے ہیں).

### نوٹس اور معلوم حدود

- **فعال Microsoft Foundry کے خلاف توثیق.** Python نوٹ بکس کو بغیر نگرانی چلایا گیا، `nbconvert` کا استعمال کرتے ہوئے، Microsoft Foundry پروجیکٹ کے خلاف `gpt-5-mini` (اور `gpt-5-nano` سبق 16 کی routing کے لیے)۔ اپنے پروجیکٹ میں ان کے مساوی غیر فرسودہ ماڈلز تعینات کریں؛ نوٹ بکس تعیناتی کا نام یہاں سے پڑھتی ہیں `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **کچھ اسباق کے لیے اب بھی اضافی وسائل درکار ہیں.** سبق 05 کے لیے Azure AI Search درکار ہے؛ سبق 08 کے Bing-grounding ورک فلو (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) کے لیے Bing connection اور Microsoft Foundry Agent Service کے hosted tools درکار ہیں؛ سبق 13 (Cognee) اور سبق 17 (Foundry Local) کے لیے اپنے الگ رن ٹائم درکار ہیں۔

## [Released] — 2026-07-13

اس ریلیز میں تعیناتی کے سلسلے کو مکمل کرنے والے دو نئے اسباق شامل ہیں—ایجنٹس کو Microsoft Foundry کے ذریعے بڑے پیمانے پر بڑھانا اور انہیں ایک workstation تک محدود کرنا—نیز smoke-test پائپ لائن، تازہ کردہ کورس نیویگیشن، سیکھنے والوں کے لیے نئی skills، اور تازہ برانڈنگ بھی شامل ہے۔

### شامل کیا گیا

- **سبق 16 — Microsoft Foundry کے ساتھ قابلِ توسیع ایجنٹس کی تعیناتی.** نیا سبق [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) اور قابلِ عمل نوٹ بک [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) ایک production customer-support agent بنانے کے لیے (tools، RAG، memory، model routing، response caching، انسانی منظوری، evaluation gate، اور OpenTelemetry tracing)، جن میں development/تعیناتی/رن ٹائم کے Mermaid خاکے، علم کی جانچ، ایک اسائنمنٹ، اور ایک چیلنج شامل ہیں۔
- **سبق 17 — Foundry Local اور Qwen کے ساتھ مقامی AI ایجنٹس بنانا.** نیا سبق [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) اور نوٹ بک [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) ایک مکمل طور پر ڈیوائس پر چلنے والا engineering assistant بنانے کے لیے (Foundry Local کے ذریعے Qwen function calling، sandboxed file tools، Chroma کے ساتھ مقامی RAG، اختیاری مقامی MCP)، اور صرف مقامی / مقامی-RAG / tool-calling کے خاکے، علم کی جانچ، ایک اسائنمنٹ، اور ایک چیلنج شامل ہیں۔
- **Smoke-test پائپ لائن.** نیا [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) کے علاوہ ہر سبق کے لیے catalogs [tests/](./tests/README.md) میں، اسباق 01، 04، 05، اور 16 کے قابلِ تعیناتی ایجنٹس کے لیے، اور ایک index README جو ہر catalog کو اس کے سبق اور hosted-agent کے نام سے جوڑتا ہے۔ سبق 16 میں "تعینات شدہ ایجنٹ کی Smoke Tests سے توثیق" کا ایک حصہ شامل کیا گیا ہے؛ اسباق 01/04/05 میں smoke-test کا ایک اختیاری حوالہ شامل کیا گیا ہے۔
- **سیکھنے والوں کی skills.** نئی Agent Skills یہاں `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (سبق 16 اور 17 کی رہنمائی کو package کرنے کے لیے)، اور [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (لائیو Microsoft Foundry کے خلاف نوٹ بک کے نمونوں کی توثیق کرنے کا طریقہ / Azure OpenAI سیٹ اپ).
- **نوٹ بک کی توثیق کا runner.** نیا [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) جو ہر Python نوٹ بک کو بغیر نگرانی چلاتا ہے، `nbconvert` اور PASS/FAIL کا میٹرکس دکھاتا ہے (ساتھ ہی `results.json`)۔ یہ خودکار طور پر repo root اور Python کا پتا لگاتا ہے، غیر کورس نوٹ بکس کو خارج کرتا ہے (`.venv`, `site-packages`, `translations`، skill template کے assets) اور `.NET` طے شدہ طور پر نوٹ بکس کو، اور معاونت کرتا ہے `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`، اور `-Python`.
- **کورس نیویگیشن.** اسباق 11–15 کے لیے پچھلے/اگلے سبق کے روابط شامل کیے گئے (جو پہلے موجود نہیں تھے) تاکہ پورا کورس دونوں سمتوں میں 00 → 18 تک منسلک ہو۔
- **نئے تھمب نیلز.** اسباق 16 اور 17 کے لیے سبق کے تھمب نیلز، نیز repository کی تازہ کردہ سوشل تصویر [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (اب دو نئے اسباق اور ان کے `aka.ms/ai-agents-beginners` URL کی تشہیر کرتی ہے).
- **انحصارات** ([requirements.txt](../../requirements.txt)): شامل کیا گیا `foundry-local-sdk` اور `chromadb` سبق 17 کے لیے۔

### تبدیلیاں

- **مرکزی [README.md](./README.md)** میں اسباق کا جدول: اسباق 16 اور 17 اب اپنے مواد سے منسلک ہیں (جو پہلے "جلد آ رہا ہے" تھے)؛ repository کی تصویر کو بڑھا کر `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: میں سبق بہ سبق رہنما اور سیکھنے کے راستوں میں اسباق 16 اور 17 شامل کیے گئے، نیز "تعینات شدہ ایجنٹس کی Smoke Tests سے توثیق" کا ایک حصہ شامل کیا گیا۔
- **[AGENTS.md](./AGENTS.md)**: میں اسباق کی تعداد/کی وضاحت (00–18)تازہ کی گئی، smoke-testing کی توثیق کا حصہ شامل کیا گیا، اور سبق 16/17 کے نمونوں کے نام رکھنے کی مثالیں شامل کی گئیں۔
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "پچھلے سبق" کا ربط اب سبق 17 پر جاتا ہے (پہلے سبق 15 تھا)، جس سے سلسلہ مکمل ہوتا ہے۔
- **غیر متروک ماڈلز کے معیاری حوالہ جات.** تمام `gpt-4o` / `gpt-4o-mini` حوالہ جات کو کورس میں (دستاویزات، `.env.example`، Python/.NET نوٹ بکس اور نمونوں) سے `gpt-4.1-mini` — `gpt-4o` (تمام ورژنز) 2026 میں ریٹائر ہو رہا ہے۔ سبق 16 کی ماڈل روٹنگ مثال میں ایک چھوٹا/اور بڑے ماڈل کا تقابل برقرار ہے، جس میں `gpt-4.1-mini` (چھوٹا) اور `gpt-4.1` (بڑا)ماڈل استعمال کیے گئے ہیں۔ Python نوٹ بکس اب ماڈل کا انتخاب ماحول کے متغیرات سے کرتے ہیں (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) ماڈل کا نام hard-code کرنے کے بجائے۔

### نوٹس اور معلوم حدود

- **اجازت کی جانچ.** Azure OIDC سیکریٹس ترتیب دیں (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) اور ورک لوڈ آئیڈینٹیٹی کو تفویض کریں **Foundry Agent Consumer** ہر ہدف ایجنٹ پر، یا متعدد ایجنٹس کی جانچ کرتے وقت پروجیکٹ کی سطح پر۔ ورک فلو آئیڈینٹیٹی کو ڈویلپر کے **Foundry User** کردار کی ضرورت نہیں۔ ملاحظہ کریں [ٹیسٹس/README.md](./tests/README.md).
- **سبق 17 صرف مقامی طور پر چلتا ہے.** اس میں Foundry Responses endpoint موجود نہیں، اس لیے smoke-test ایکشن لاگو نہیں ہوتا؛ اپنے ورک اسٹیشن پر نوٹ بک چلا کر اس کی توثیق کریں۔

## [Released] — 2026-07-06

اس ریلیز میں کورس کو منتقل کیا گیا ہے **Azure OpenAI Responses API**, مصنوعات کے ناموں کو معیاری بنایا گیا ہے **Microsoft Foundry** اور **Microsoft Agent Framework (MAF)**, GitHub Models کو ریٹائر کیا گیا ہے، SDK ورژنز اپ ڈیٹ کیے گئے ہیں، اور مقامی ماڈلز اور Foundry پر دیگر فریم ورکس کی میزبانی کے بارے میں نیا مواد شامل کیا گیا ہے۔

### شامل کیا گیا

- **منتقلی کی مہارت** — انسٹال کی گئی [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (اس ماخذ سے [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) اس مقام پر `.agents/skills/`، اس کے حوالہ جات اور اسکینر اسکرپٹ سمیت۔
- **Foundry Local (آلہ پر ماڈلز چلائیں)** — "متبادل فراہم کنندہ: Foundry Local" کا نیا سیکشن [00-course-setup/README.md](./00-course-setup/README.md) جس میں انسٹالیشن (`winget` / `brew`), `foundry model run`، `foundry-local-sdk`اور کنکشن قائم کرنے کا طریقہ شامل ہے `FoundryLocalManager` Microsoft Agent Framework کے ساتھ، بذریعہ `OpenAIChatClient`.
- **LangChain کی میزبانی / Microsoft Foundry پر LangGraph ایجنٹس کی** — نیا سیکشن [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) کے ساتھ ایک قابلِ اجرا نمونہ [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) استعمال کرتا ہے `langchain-azure-ai[hosting]` اور `ResponsesHostServer` (اس `/responses` پروٹوکول کو)کی بنیاد پر [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — "حقیقی دنیا کی مثال: Microsoft Project Opal" کا نیا سیکشن [15-browser-use/README.md](./15-browser-use/README.md) میں Opal کو انٹرپرائز کمپیوٹر استعمال کرنے والے ایجنٹ کے طور پر پیش کرتا ہے اور اسے کورس کے تصورات سے جوڑتا ہے (انسان کی نگرانی، اعتماد/سیکیورٹی، منصوبہ بندی، Skills).
- **سبق 02 کا دوسرا Python نمونہ** — شامل کیا گیا [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) ("تبدیلیاں" دیکھیں — سابقہ Semantic Kernel نوٹ بک سے منتقل کیا گیا) اور سبق کی README میں اس کا لنک شامل کیا گیا۔
- **ماڈلز اور فراہم کنندگان** سیکشن شامل کیا گیا [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### تبدیلیاں

- **Chat Completions → Responses API (Python).** وہ نمونے جو ماڈل کو براہِ راست کال کرتے تھے، Chat Completions سے Responses API میں منتقل کیے گئے (`client.responses.create(input=..., store=False)`, `resp.output_text`)استعمال کرتے ہوئے `OpenAI` کلائنٹ کے ذریعے، مستحکم Azure OpenAI `/openai/v1/` اینڈ پوائنٹ (کے؛ `api_version`)متاثرہ نمونوں میں شامل ہیں:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — فنکشن کالنگ کی مکمل رہنمائی (ٹول اسکیمہ کو Responses فارمیٹ میں تبدیل کیا گیا، ٹول کے نتائج واپس کیے جاتے ہیں بطور `function_call_output`, `max_output_tokens`، وغیرہ۔).
- **GitHub Models → Azure OpenAI.** GitHub Models فرسودہ ہے (اور اس کی ریٹائرمنٹ **جولائی 2026 میں ہے**) اور Responses API کی معاونت نہیں کرتا۔ GitHub Models کے تمام کوڈ راستوں کو Azure OpenAI میں تبدیل کیا گیا / Python اور .NET کے نمونوں میں Microsoft Foundry کے ساتھ:
  - Python: سبق 08 کے ورک فلو نوٹ بکس (`01`–`03`)، سبق 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` اور اس کے ساتھ `.md` دستاویزات، اور سبق 08 کے dotNET ورک فلو نوٹ بکس/`.md` (`01`–`03`) اب استعمال کرتے ہیں `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` کے ساتھ `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** سابقہ `02-semantic-kernel.ipynb` کو Azure OpenAI کے ساتھ Microsoft Agent Framework استعمال کرنے کے لیے دوبارہ لکھا گیا (Responses API) اور اس کا نام تبدیل کر کے رکھا گیا `02-python-agent-framework-azure-openai.ipynb`.
- **معیاری بنایا گیا `FoundryChatClient` + `as_agent`.** README اور نوٹ بک کے کوڈ میں جہاں بھی حوالہ دیا گیا تھا `AzureAIProjectAgentProvider` اسے سبق 01 اور فریم ورک کے اپنے نمونوں میں استعمال ہونے والے مستند طریقۂ کار کے مطابق معیاری بنایا گیا: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` کے ساتھ `provider.as_agent(...)`سبق 02–14 کی READMEs اور نوٹ بکس میں اپ ڈیٹ کیا گیا (مثلاً، سبق 13 کی میموری، سبق 14 کی تمام نوٹ بکس، `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **مصنوعات کے نام.** انگریزی مواد میں ہر جگہ نام تبدیل کیے گئے:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (یہ نام تبدیل نہیں ہوئے: "Azure OpenAI", "Azure AI Search", "Azure AI Inference"، اور ماحول کے متغیرات کے نام۔)
- **انحصاریاں** ([requirements.txt](../../requirements.txt)):
  - مقررہ ورژن `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - مقررہ ورژن `openai>=1.108.1` (Responses API کے لیے کم از کم ورژن).
  - ہٹا دیا گیا `azure-ai-inference` (یہ صرف منتقل کیے گئے GitHub Models نمونوں میں استعمال ہوتا تھا).
- **ماحول کی ترتیب** ([.env.example](../../.env.example)): GitHub Models کے متغیرات ہٹا دیے گئے (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)؛ شامل کیے گئے `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`، اور اختیاری `AZURE_OPENAI_API_KEY`؛ ناموں کو Microsoft Foundry کے مطابق اپ ڈیٹ کیا گیا۔
- **دستاویزات** — اپ ڈیٹ کیا گیا [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)، اور [STUDY_GUIDE.md](./STUDY_GUIDE.md) مندرجہ بالا کے لیے (ترتیب کے ماحول کے متغیرات، توثیقی کوڈ، فراہم کنندہ کی رہنمائی، نام).

### ہٹایا گیا

- ترتیب کی دستاویزات سے GitHub Models کے ابتدائی مراحل اور ماحول کے متغیرات (جن کی جگہ Azure OpenAI نے لے لی / Microsoft Foundry).

### سیکیورٹی / رازداری (عوامی اشتراک کی صفائی)

- Jupyter نوٹ بک کے عمل درآمد کے نتائج صاف کیے گئے، جن میں حقیقی **Azure سبسکرپشن ID**, وسائل کے گروپ کے / وسائل کے نام اور Bing کنکشن ID، نیز ڈویلپر کے **مقامی فائل کے راستے اور صارف نام**, یہاں سے:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- تصدیق کی گئی کہ زیرِ نگرانی انگریزی مواد میں کوئی API کیز، ٹوکنز، سبسکرپشن IDs یا ذاتی راستے باقی نہیں رہے (وہ `GITHUB_TOKEN` حوالہ جات جو باقی ہیں، وہ ورک فلو میں GitHub Actions ٹوکن اور سبق 11 کی ترتیب میں GitHub MCP سرور PAT ہیں — دونوں جائز ہیں اور GitHub Models سے غیر متعلق ہیں).

### نوٹس اور معلوم حدود

- **نہیں چلائے گئے/نہ ہی مرتب کیے گئے.** یہ تعلیمی نمونے API/کے ناموں کی درستی کے لیے اپ ڈیٹ کیے گئے ہیں؛ انہیں فعال Azure وسائل کے ساتھ نہیں چلایا گیا، اور اس ماحول میں .NET نمونے مرتب نہیں کیے گئے۔ اپنے Microsoft Foundry / Azure OpenAI کی تعیناتی کے ساتھ توثیق کریں۔
- **ماڈل کی تعیناتی میں Responses API کی معاونت ہونی چاہیے.** ایسی تعیناتی استعمال کریں جیسے `gpt-4.1-mini`, `gpt-4.1`، یا کوئی `gpt-5.x` ماڈل۔ پرانے ماڈلز Responses کی بنیادی فعالیتوں کی معاونت کرتے ہیں، لیکن ہر خصوصیت کی نہیں۔
- **ایجنٹ فریم ورک کا ورژن.** نمونے MAF کے تازہ ترین ورژن کو ہدف بناتے ہیں (`>=1.10.0`)۔ ایجنٹ بنانے کا مستند فنکشن کال یہ ہے `client.as_agent(...)`؛ APIs کی توثیق فریم ورک کی شائع شدہ دستاویزات اور نصب شدہ بلڈ کے ساتھ کی گئی۔ اگر آپ کوئی مختلف ورژن مقرر کرتے ہیں تو دستیاب طریقوں کی تصدیق کریں (`as_agent` بمقابلہ `create_agent`).
- **سبق 08 کے ورک فلو نوٹ بک 04 میں** جان بوجھ کر برقرار رکھا گیا ہے `AzureAIAgentClient` (سے `agent-framework-azure-ai`) کیونکہ یہ Microsoft Foundry Agent Service کے میزبان ٹولز استعمال کرتا ہے (Bing grounding، code interpreter)؛ یہ پہلے ہی Responses پر مبنی ہے۔
- **..NET کی ڈیفالٹ تعیناتی.** سبق 08 کے .NET ورک فلو کے دو نمونوں میں پہلے ایک مخصوص ماڈل hard-code کیا گیا تھا؛ اب ان کی ڈیفالٹ قدر یہ ہے `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)۔ اگر کوئی نمونہ ملٹی موڈل/ویژن اِن پٹ پر انحصار کرتا ہے، تو سیٹ کریں `AZURE_OPENAI_DEPLOYMENT` کو کسی موزوں ماڈل پر۔
- **Foundry Local** ایک OpenAI سے مطابقت رکھنے والا **Chat Completions** اینڈ پوائنٹ فراہم کرتا ہے اور مقامی ترقی کے لیے بنایا گیا ہے؛ Azure OpenAI استعمال کریں / مکمل Responses API فیچر سیٹ کے لیے Microsoft Foundry۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->