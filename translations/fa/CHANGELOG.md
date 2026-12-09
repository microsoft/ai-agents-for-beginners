# گزارش تغییرات

همه تغییرات مهم دورهٔ **عامل‌های هوش مصنوعی برای مبتدیان** در این فایل مستند شده‌اند.

## [منتشرشده] — 2026-12-07

### افزوده‌شده

- **راهنمای ورود به Azure با حساب شخصی** در [راه‌اندازی دوره](./00-course-setup/README.md)، شامل انتخاب مستأجر، سنجاق‌کردن اختیاری مستأجر، دسترسی به پروژهٔ Foundry، تأیید راه‌اندازی و عیب‌یابی احراز هویت.
- **نمونه‌های قابل‌اجرا از عامل پرامپتی Foundry و چارچوب Copilot** در درس 02، همراه با راهنمای مقایسهٔ عامل‌های پرامپتی، میزبانی‌شده و دیگر انواع عامل Microsoft.
- **وابستگی‌های اختیاری A2A از راه دور** در [درس 11](./11-agentic-protocols/README.md)، که از نصب پیش‌فرض دوره جدا شده‌اند، چون دفترچهٔ راهنمای گردش‌کار آن همکاری درون‌فرایندی را نشان می‌دهد.
- **اصلاح نمونهٔ سفر هم‌زمان درس 08** تا برنامه‌ریز به‌صورت مستقل کار کند، پاسخ‌های جریانی با شناسهٔ اجراکنندهٔ آن‌ها برچسب‌گذاری شوند و راهنما با گراف fan-out دفترچه مطابقت داشته باشد و توضیح دهد چه زمانی باید از وابستگی ترتیبی استفاده کرد.

### تغییرات

- **به‌روزرسانی نمای کلی دوره و راهنمای یادگیری** در README اصلی و [راهنمای مطالعه](./STUDY_GUIDE.md)، با شفاف‌سازی مسیرهای Foundry، Azure OpenAI مستقیم و ارائه‌دهندهٔ محلی و پیوند به پیش‌نیازهای درس‌ها.
- **استانداردسازی احراز هویت برای دفترچه‌های Python Agent Framework متکی بر Foundry** با استفاده از اعتبارنامه‌های Azure CLI، امکان تعیین مستأجر به‌صورت اختیاری و بررسی‌های اولیهٔ کاربردی. هیچ تنظیمات زنده یا اعتبارنامه‌ای برای Azure گنجانده نشده است.
- **به‌روزرسانی نسخه‌های پیش‌فرض وابستگی‌های SDK** و مستندسازی جداگانهٔ آداپتور و SDK اختیاری A2A در `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **انتقال سرور MCP درس 11 به API `MCPServer` نسخهٔ MCP SDK 2.x**، به‌روزرسانی کلاینت مستقیم آن برای `streamable_http_client` و جداسازی مجموعهٔ وابستگی‌های MCP 1.x نمایشی Chainlit. نمونهٔ پروتکل، پیشرفت و دریافت اطلاعات را بدون اعلان‌های نمونه‌برداری یا ثبت وقایع منسوخ‌شده‌ای که سرور آغاز می‌کند، نشان می‌دهد.
- **اصلاح راهنمای مجوزدهی آزمون دود** برای استفاده از نقش Foundry Agent Consumer برای هویت بار کاری، به‌جای نقش Foundry User توسعه‌دهنده.

### اعتبارسنجی و محدودیت‌ها

- مجموعه‌های وابستگی فعلی ریشه و Chainlit ایزوله با موفقیت حل شدند؛ `pip install --dry-run`؛ فهرست‌های بسته‌های منتشرشده تأیید کردند که نسخه‌های پین‌شدهٔ Agent Framework، Azure و MCP به‌روز هستند.
- شش آزمون مخزن رویداد MCP با موفقیت گذشتند. اجرای یکپارچه‌سازی loopback روی MCP SDK 2.3.0 ابزارها را فهرست کرد، دریافت اطلاعات را پذیرفت، هر سه ابزار سرور را اجرا کرد و فراخوانی‌های برگشتی پیشرفت را دریافت کرد؛ گراف سفر هم‌زمان نیز روی Agent Framework Core 1.26.0 با استفاده از عامل‌های آزمون محلی با موفقیت اجرا شد.
- اعتبارسنجی زندهٔ پیشین، ده دفترچهٔ اصلی Python Agent Framework و نمونه‌های عامل پرامپتی و چارچوب درس 02 را پوشش داد و پنج آزمون متمرکز احراز هویت نیز با موفقیت گذشتند. این اعتبارسنجی پیش از به‌روزرسانی فعلی وابستگی‌ها انجام شده و ثابت نمی‌کند که همهٔ دفترچه‌ها با نسخه‌های پین‌شدهٔ فعلی اجرا می‌شوند.
- جفت بستهٔ اختیاری A2A بررسی‌های وابستگی و ساخت کلاینت محلی را با موفقیت گذراند. قابلیت همکاری A2A از راه دور آزمایش نشد.
- ورود با حساب شخصی، اجرای Foundry میزبانی‌شده، اجرای دفترچه‌ها با Azure، گردش‌کار اتصال Bing درس 08 و استقرار عامل میزبانی‌شده به‌صورت زنده آزمایش نشدند؛ گردش‌کار درس 08 با عامل‌های آزمون محلی اجرا شد.
- هیچ تنظیمات یا اعتبارنامهٔ زندهٔ پروژه‌ای اضافه نشد و فایل‌های ترجمه تغییر نکردند.

## [منتشرشده] — 2026-12-02

### افزوده‌شده

- **نمای کلی انواع عامل‌های Microsoft** در [درس 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): جدول‌های مقایسه‌ای برای عامل‌های اعلانی/موتور سفارشی Microsoft 365 Copilot و عامل‌های پرامپتی، پرامپتی صوت‌محور و میزبانی‌شدهٔ Microsoft Foundry؛ راهنمای زمان اجرای Microsoft Copilot harness (پیش‌نمایش)؛ راهنمای انتخاب و سه پرسش سنجش دانش.
- **پیوندهای متقابل** از [درس 01](./01-intro-to-ai-agents/README.md)، [درس 14](./14-microsoft-agent-framework/README.md) و [درس 16](./16-deploying-scalable-agents/README.md)، به‌علاوهٔ پیوندهایی به مهندسی زمینه و حافظه در درس‌های 12 و 13.

### تغییرات

- **راهنمای سرویس درس 02** اکنون از Microsoft Foundry Agent Service (که پیش‌تر Azure AI Agent Service نام داشت) استفاده می‌کند، عبارت کلی مربوط به پیش‌نمایش عمومی را حذف می‌کند، پشتهٔ V2 دوره را از نمونه‌های قدیمی SDK مبتنی بر thread/run متمایز می‌کند و به مستندات فعلی پیوند می‌دهد.
- **راهنمای میزبانی درس 16** اکنون مالکیت هماهنگ‌سازی را در عامل میزبانی‌شده از هماهنگ‌سازی مدیریت‌شدهٔ Foundry در عامل پرامپتی متمایز می‌کند. پیش‌نمایش Microsoft Copilot harness برای بارهای کاری تولیدی توصیه نمی‌شود.
- **اصلاحات مبتنی بر منابع فعلی** شامل معرفی Work IQ Dev Tools به‌عنوان مسیر پیشنهادی pro-code برای سناریوهای پشتیبانی‌شدهٔ عامل اعلانی Microsoft 365 و امکان Copilot Studio برای ایجاد عاملی مبتنی بر harness از یک عامل استاندارد harness است.

### یادداشت‌ها و محدودیت‌های شناخته‌شده

- گردش‌کارهای اعلانی Foundry (پیش‌نمایش) در **1 دسامبر 2026** بازنشسته شدند؛ نمای کلی به هماهنگ‌سازی مبتنی بر کد با Microsoft Agent Framework و راهنمای مهاجرت اشاره می‌کند.
- منابع در **2 دسامبر 2026** بررسی شدند. نمونه‌های کد، دفترچه‌ها، وابستگی‌ها و CI تغییری نکرده‌اند. ترجمه‌ها و تصاویر ترجمه‌شده پس از ادغام به Co-op Translator واگذار می‌شوند.

## [منتشرشده] — 2026-07-14

این نسخه، دوره را از دو مدل که به‌تازگی منسوخ شده‌اند دور می‌کند، دفترچه‌های باقی‌ماندهٔ درس‌ها را به API پایدار Microsoft Agent Framework منتقل می‌کند و دفترچه‌های Python را در برابر استقرار زندهٔ Microsoft Foundry اعتبارسنجی می‌کند.

### تغییرات

- **کنارگذاشتن مدل‌های منسوخ‌شده (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** هر دو `gpt-4.1` و `gpt-4.1-mini` اکنون منسوخ شده‌اند (تاریخ بازنشستگی اعلام‌شده **14 اکتبر 2026**). همهٔ ارجاعات دوره (مستندات، `.env.example`، دفترچه‌ها و نمونه‌های Python/.NET) با `gpt-5-mini` غیرمنسوخ‌شده جایگزین شدند. نمونهٔ مسیریابی مدل درس 16 تضاد کوچک/بزرگ را با استفاده از `gpt-5-nano` (کوچک) و `gpt-5-mini` (بزرگ) حفظ می‌کند. فایل‌های شخص ثالث فروشنده‌شده ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))، متن تاریخی GitHub Models و یادداشت‌های قابلیت مهارت `azure-openai-to-responses` عمداً بدون تغییر باقی ماندند.
- **انتقال دفترچهٔ handoff درس 14 به API پایدار.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) اکنون از `agent_framework.orchestrations.HandoffBuilder` همراه با `.with_start_agent(...)`، جریان‌سازی مبتنی بر `HandoffAgentUserRequest.create_response(...)` و `event.type` و `FoundryChatClient` استفاده می‌کند (جایگزین نمادهای پیش از نسخهٔ 1.0 یعنی `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` که حذف شده بودند).
- **انتقال دفترچهٔ انسان‌درحلقهٔ درس 14 به API پایدار.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) اکنون با `ctx.request_info(...)` + `@response_handler` مکث می‌کند (جایگزین `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse` حذف‌شده)، با `WorkflowBuilder(start_executor=..., output_executors=[...])` ساخته می‌شود، خروجی ساختاریافته را از طریق `default_options={"response_format": ...}` هدایت می‌کند و از پاسخ اسکریپت‌شده استفاده می‌کند تا دفترچه بدون نیاز به نظارت اجرا شود (بدون `input()` مسدودکننده).
- **پیکربندی محیط** ([.env.example](../../.env.example)): نام استقرار مدل‌ها به `gpt-5-mini` تغییر کرد؛ `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (مسیریابی درس 16) و `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (استفاده از مرورگر درس 15) که پیش‌تر جا افتاده بود، اضافه شدند.
- **وابستگی‌ها** ([requirements.txt](../../requirements.txt)): `agent-framework`، `agent-framework-foundry` و `agent-framework-openai` برای داشتن مجموعه‌ای سازگار و اعتبارسنجی‌شده به `~=1.10.0` پین شدند (نسخهٔ 1.11.0 تغییرات ناسازگار آزمایشی را در رابط‌هایی ارائه می‌کند که این درس‌ها استفاده می‌کنند).

### یادداشت‌ها و محدودیت‌های شناخته‌شده

- **اعتبارسنجی‌شده در برابر Microsoft Foundry زنده.** دفترچه‌های Python بدون رابط کاربری و با `nbconvert` در برابر یک پروژهٔ Microsoft Foundry با استفاده از `gpt-5-mini` (و `gpt-5-nano` برای مسیریابی درس 16) اجرا شدند. مدل‌های معادل و غیرمنسوخ‌شده را در پروژهٔ خود مستقر کنید؛ دفترچه‌ها نام استقرار را از `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT` می‌خوانند.
- **برخی درس‌ها همچنان به منابع اضافی نیاز دارند.** درس 05 به Azure AI Search نیاز دارد؛ گردش‌کار Bing-grounding درس 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) به اتصال Bing و ابزارهای میزبانی‌شدهٔ Microsoft Foundry Agent Service نیاز دارد؛ درس 13 (Cognee) و درس 17 (Foundry Local) به محیط‌های زمان اجرای خود نیاز دارند.

## [منتشرشده] — 2026-07-13

این نسخه دو درس جدید اضافه می‌کند که مسیر استقرار را کامل می‌کنند — گسترش عامل‌ها تا Microsoft Foundry و کوچک‌سازی آن‌ها تا یک ایستگاه کاری — به‌علاوهٔ خط لولهٔ آزمون دود، پیمایش به‌روزشدهٔ دوره، مهارت‌های جدید برای یادگیرندگان و برندسازی به‌روزشده.

### افزوده‌شده

- **درس 16 — استقرار عامل‌های مقیاس‌پذیر با Microsoft Foundry.** درس جدید [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) و دفترچهٔ قابل‌اجرای [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) برای ساخت عامل پشتیبانی مشتری آمادهٔ تولید (ابزارها، RAG، حافظه، مسیریابی مدل، ذخیره‌سازی پاسخ در حافظهٔ نهان، تأیید انسانی، دروازهٔ ارزیابی و رهگیری OpenTelemetry)، همراه با نمودارهای Mermaid توسعه/استقرار/زمان اجرا، سنجش دانش، تکلیف و چالش.
- **درس 17 — ساخت عامل‌های هوش مصنوعی محلی با Foundry Local و Qwen.** درس جدید [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) و دفترچهٔ [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) برای ساخت دستیار مهندسی کاملاً روی دستگاه (فراخوانی تابع Qwen از طریق Foundry Local، ابزارهای فایل ایزوله، RAG محلی با Chroma، MCP محلی اختیاری)، همراه با نمودارهای فقط-محلی / RAG-محلی / فراخوانی-ابزار، سنجش دانش، تکلیف و چالش.
- **خط لولهٔ آزمون دود.** گردش‌کار جدید [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) در [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml)، به‌علاوهٔ کاتالوگ‌های هر درس در [tests/](./tests/README.md) برای عامل‌های قابل‌استقرار در درس‌های 01، 04، 05 و 16، همراه با یک README فهرست که هر کاتالوگ را به درس و نام عامل میزبانی‌شدهٔ مربوط نگاشت می‌کند. درس 16 بخشی با عنوان «اعتبارسنجی عامل مستقرشده با آزمون‌های دود» اضافه می‌کند؛ درس‌های 01/04/05 نیز پیوندی اختیاری به آزمون دود اضافه می‌کنند.
- **مهارت‌های یادگیرنده.** مهارت‌های جدید Agent در `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md)، [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (بسته‌بندی راهنمای درس‌های 16 و 17) و [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (نحوهٔ اعتبارسنجی نمونه‌های دفترچه در برابر راه‌اندازی زندهٔ Microsoft Foundry / Azure OpenAI).
- **اجراکنندهٔ اعتبارسنجی دفترچه‌ها.** اسکریپت جدید [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) که همهٔ دفترچه‌های Python را بدون رابط کاربری با `nbconvert` اجرا می‌کند و ماتریس PASS/FAIL را چاپ می‌کند (به‌علاوهٔ `results.json`). به‌طور خودکار ریشهٔ مخزن و Python را شناسایی می‌کند، دفترچه‌های غیردوره‌ای (`.venv`، `site-packages`، `translations`، دارایی‌های الگوی مهارت) و دفترچه‌های `.NET` را به‌طور پیش‌فرض کنار می‌گذارد و از `-Filter`، `-Timeout`، `-List`، `-IncludeDotnet` و `-Python` پشتیبانی می‌کند.
- **پیمایش دوره.** پیوندهای درس قبلی/بعدی به درس‌های 11–15 اضافه شدند (که پیش‌تر وجود نداشتند) تا کل دوره در هر دو جهت از 00 تا 18 به‌هم‌پیوسته باشد.
- **تصاویر بندانگشتی جدید.** تصاویر بندانگشتی درس‌های 16 و 17، به‌علاوهٔ تصویر اجتماعی به‌روزشدهٔ مخزن [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (که اکنون دو درس جدید و نشانی اینترنتی `aka.ms/ai-agents-beginners` را تبلیغ می‌کند).
- **وابستگی‌ها** ([requirements.txt](../../requirements.txt)): `foundry-local-sdk` و `chromadb` برای درس 17 اضافه شدند.

### تغییرات

- **جدول درس‌های [README.md](./README.md) اصلی**: درس‌های 16 و 17 اکنون به محتوای خود پیوند دارند (پیش‌تر «به‌زودی» بودند)؛ تصویر مخزن به `repo-thumbnailv3.png` ارتقا یافت.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: درس‌های 16 و 17 به راهنمای تک‌تک درس‌ها و مسیرهای یادگیری اضافه شدند و بخشی با عنوان «اعتبارسنجی عامل‌های مستقرشده با آزمون‌های دود» نیز افزوده شد.
- **[AGENTS.md](./AGENTS.md)**: شمار و توضیحات درس‌ها (00–18) به‌روز شدند، بخشی برای اعتبارسنجی با آزمون دود افزوده شد و نمونه‌هایی از نام‌گذاری نمونه‌های درس 16/17 اضافه شدند.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: «درس قبلی» اکنون به درس 17 اشاره می‌کند (پیش‌تر درس 15 بود) و زنجیره را کامل می‌کند.
- **یکسان‌سازی ارجاع‌ها به مدل‌های غیرازرده‌شده.** جایگزین شدند همهٔ `gpt-4o` / `gpt-4o-mini` ارجاع‌ها در سراسر دوره (مستندات، `.env.example`Python/نوت‌بوک‌ها و نمونه‌های .NET) با `gpt-4.1-mini` — `gpt-4o` (همهٔ نسخه‌ها) در سال ۲۰۲۶ بازنشسته می‌شود. نمونهٔ مسیریابی مدل در درس ۱۶ همچنان تفاوت کوچکی میان/و `gpt-4.1-mini` (کوچک) و `gpt-4.1` (بزرگ)دارد. نوت‌بوک‌های Python اکنون مدل را از متغیرهای محیطی انتخاب می‌کنند (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) به‌جای آنکه نام مدل را مستقیماً در کد بنویسند.

### یادداشت‌ها و محدودیت‌های شناخته‌شده

- **آزمایش سریع مجوزدهی.** رازهای OIDC در Azure را پیکربندی کنید (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) و هویت بارکاری را اختصاص دهید **Foundry Agent Consumer** به هر عامل هدف، یا در سطح پروژه هنگام آزمایش چند عامل. هویت گردش‌کار به نقش توسعه‌دهندهٔ **Foundry User** نیازی ندارد. ببینید [آزمون‌ها/README.md](./tests/README.md).
- **درس ۱۷ فقط محلی است.** این درس نقطهٔ پایانی Foundry Responses ندارد؛ بنابراین اقدام آزمایش سریع کاربرد ندارد. با اجرای نوت‌بوک روی رایانهٔ خود آن را اعتبارسنجی کنید.

## [Released] — 2026-07-06

این نسخه دوره را به **Azure OpenAI Responses API**, منتقل می‌کند، نام‌گذاری محصولات را بر مبنای **Microsoft Foundry** و **Microsoft Agent Framework (MAF)**, یکسان می‌کند، GitHub Models را بازنشسته می‌کند، نسخه‌های SDK را به‌روزرسانی می‌کند و محتوای تازه‌ای دربارهٔ مدل‌های محلی و میزبانی چارچوب‌های دیگر در Foundry می‌افزاید.

### افزوده‌شده

- **مهارت مهاجرت** — نصب شد [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (از [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) در مسیر `.agents/skills/`، همراه با مراجع و اسکریپت اسکنر آن.
- **Foundry Local (اجرای مدل‌ها روی دستگاه)** — بخش تازهٔ «ارائه‌دهندهٔ جایگزین: Foundry Local» در [00-course-setup/README.md](./00-course-setup/README.md) که نصب را پوشش می‌دهد (`winget` / `brew`), `foundry model run`، `foundry-local-sdk`و راه‌اندازی `FoundryLocalManager` از طریق Microsoft Agent Framework `OpenAIChatClient`.
- **میزبانی عامل‌های LangChain / و LangGraph در Microsoft Foundry** — بخش تازه‌ای در [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) به‌علاوهٔ یک نمونهٔ قابل‌اجرا [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) با استفاده از `langchain-azure-ai[hosting]` و `ResponsesHostServer` (پروتکل `/responses` protocol)، بر پایهٔ [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — بخش تازهٔ «نمونهٔ واقعی: Microsoft Project Opal» در [15-browser-use/README.md](./15-browser-use/README.md) که Opal را به‌عنوان یک عامل سازمانی برای تعامل با رایانه معرفی می‌کند و آن را با مفاهیم دوره مرتبط می‌سازد (حضور انسان در حلقه، اعتماد/امنیت، برنامه‌ریزی، مهارت‌ها).
- **نمونهٔ دوم Python برای درس ۰۲** — افزوده شد [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (به «تغییرات» مراجعه کنید — از نوت‌بوک پیشین Semantic Kernel مهاجرت داده شده است) و پیوند آن در README درس قرار گرفت.
- **مدل‌ها و ارائه‌دهندگان** بخش افزوده‌شده به [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### تغییرات

- **Chat Completions → Responses API (Python).** نمونه‌هایی که مستقیماً مدل را فراخوانی می‌کردند، از Chat Completions به Responses API منتقل شدند (`client.responses.create(input=..., store=False)`, `resp.output_text`)و از `OpenAI` کارخواه در برابر نقطهٔ پایانی پایدار Azure OpenAI استفاده می‌کنند `/openai/v1/` نقطهٔ پایانی (بدون `api_version`). نمونه‌های متأثر عبارت‌اند از:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — راهنمای کامل فراخوانی تابع (طرح‌وارهٔ ابزار به قالب Responses تبدیل شد و نتایج ابزار به‌صورت `function_call_output`, `max_output_tokens`، و غیره، بازگردانده می‌شوند.).
- **GitHub Models → Azure OpenAI.** GitHub Models منسوخ شده است (و در **ژوئیهٔ ۲۰۲۶**) بازنشسته می‌شود و از Responses API پشتیبانی نمی‌کند. تمام مسیرهای کد GitHub Models به Azure OpenAI تبدیل شدند / و در نمونه‌های Python و .NET از Microsoft Foundry استفاده می‌کنند:
  - Python: نوت‌بوک‌های گردش‌کار درس ۰۸ (`01`–`03`)، درس ۱۴ (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + نمونهٔ همراه `.md` مستندات و نوت‌بوک‌های گردش‌کار dotNET درس ۰۸/`.md` (`01`–`03`) اکنون از `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` به‌همراه `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** مورد قبلی `02-semantic-kernel.ipynb` بازنویسی شد تا از Microsoft Agent Framework به‌همراه Azure OpenAI استفاده کند (Responses API) و نام آن به `02-python-agent-framework-azure-openai.ipynb`.
- **یکسان‌سازی بر مبنای `FoundryChatClient` + `as_agent`.** کد README و نوت‌بوک‌هایی که به `AzureAIProjectAgentProvider` ارجاع می‌دادند، با الگوی معیار مورد استفاده در درس ۰۱ و نمونه‌های خود چارچوب یکسان‌سازی شدند: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` با `provider.as_agent(...)`. در READMEها و نوت‌بوک‌های درس‌های ۰۲ تا ۱۴ به‌روزرسانی شد (برای نمونه، حافظهٔ درس ۱۳ و همهٔ نوت‌بوک‌های درس ۱۴، `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **نام‌گذاری محصولات.** در سراسر محتوای انگلیسی تغییر نام یافت:
  - «Azure AI Foundry» / «Azure AI Studio» → **Microsoft Foundry**
  - «Azure AI Agent Service» → **Microsoft Foundry Agent Service**
  - (تغییری نکردند: «Azure OpenAI»، «Azure AI Search»، «Azure AI Inference» و نام‌های متغیرهای محیطی.)
- **وابستگی‌ها** ([requirements.txt](../../requirements.txt)):
  - نسخهٔ مشخص‌شده `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - نسخهٔ مشخص‌شده `openai>=1.108.1` (حداقل نسخه برای Responses API).
  - حذف شد `azure-ai-inference` (فقط در نمونه‌های مهاجرت‌یافتهٔ GitHub Models استفاده می‌شد).
- **پیکربندی محیط** ([.env.example](../../.env.example)): متغیرهای GitHub Models حذف شدند (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)؛ افزوده شد `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`و اختیاری `AZURE_OPENAI_API_KEY`؛ نام‌گذاری به Microsoft Foundry به‌روزرسانی شد.
- **مستندات** — به‌روزرسانی شد [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)و [STUDY_GUIDE.md](./STUDY_GUIDE.md) برای موارد بالا (متغیرهای محیطی راه‌اندازی، قطعه‌کد اعتبارسنجی، راهنمای ارائه‌دهنده و نام‌گذاری).

### حذف‌شده

- مراحل راه‌اندازی و متغیرهای محیطی GitHub Models از مستندات راه‌اندازی (جایگزین‌شده با Azure OpenAI / و Microsoft Foundry).

### امنیت / حریم خصوصی (پاک‌سازی محتوای عمومی‌به‌اشتراک‌گذاشته‌شده)

- خروجی‌های اجرای نوت‌بوک‌های Jupyter که یک **شناسهٔ اشتراک Azure**, ، نام‌های گروه منابع / ، نام منابع و شناسهٔ اتصال Bing واقعی را افشا می‌کردند، همراه با مسیرهای فایل محلی و نام‌های کاربری توسعه‌دهنده **مسیرهای فایل محلی و نام‌های کاربری توسعه‌دهنده**, از این موارد پاک شدند:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- تأیید شد که هیچ کلید API، توکن، شناسهٔ اشتراک یا مسیر شخصی در محتوای انگلیسیِ تحت رهگیری باقی نمانده است (تنها `GITHUB_TOKEN` موارد باقی‌مانده، توکن GitHub Actions در گردش‌کارها و PAT سرور GitHub MCP در راه‌اندازی درس ۱۱ هستند؛ هر دو معتبرند و ارتباطی با GitHub Models ندارند).

### یادداشت‌ها و محدودیت‌های شناخته‌شده

- **اجرا یا/کامپایل نشده‌اند.** این نمونه‌های آموزشی برای درستی نام‌گذاری API به‌روزرسانی شده‌اند؛/آن‌ها در برابر منابع زندهٔ Azure اجرا نشده‌اند و نمونه‌های .NET نیز در این محیط کامپایل نشده‌اند. آن‌ها را با استقرار Microsoft Foundry / یا Azure OpenAI خود اعتبارسنجی کنید.
- **استقرار مدل باید از Responses API پشتیبانی کند.** از استقراری مانند `gpt-4.1-mini`, `gpt-4.1`، یا یک `gpt-5.x` مدل استفاده کنید. مدل‌های قدیمی‌تر از قابلیت‌های اصلی Responses پشتیبانی می‌کنند، اما نه از همهٔ ویژگی‌ها.
- **نسخهٔ چارچوب عامل.** نمونه‌ها از جدیدترین نسخهٔ MAF استفاده می‌کنند (`>=1.10.0`). فراخوانی معیار برای ایجاد عامل `client.as_agent(...)`است؛ APIها با مستندات منتشرشدهٔ چارچوب و یک ساخت نصب‌شده اعتبارسنجی شدند. اگر نسخهٔ دیگری را تثبیت می‌کنید، در دسترس بودن متدها را بررسی کنید (`as_agent` در مقایسه با `create_agent`).
- **نوت‌بوک گردش‌کار ۰۴ درس ۰۸** عمداً نگه می‌دارد `AzureAIAgentClient` (از `agent-framework-azure-ai`) چون از ابزارهای میزبانی‌شدهٔ Microsoft Foundry Agent Service استفاده می‌کند (اتصال به Bing، مفسر کد)؛ این نوت‌بوک از قبل مبتنی بر Responses است.
- **.استقرار پیش‌فرض .NET.** دو نمونهٔ گردش‌کار dotNET درس ۰۸ پیش‌تر یک مدل مشخص را مستقیماً در کد نوشته بودند؛ اکنون به‌طور پیش‌فرض از `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)استفاده می‌کنند. اگر نمونه‌ای به ورودی چندوجهی/بینایی متکی است، مقدار `AZURE_OPENAI_DEPLOYMENT` را روی مدلی مناسب تنظیم کنید.
- **Foundry Local** یک نقطهٔ پایانی سازگار با OpenAI ارائه می‌دهد **Chat Completions** و برای توسعهٔ محلی در نظر گرفته شده است؛ برای دسترسی به مجموعهٔ کامل قابلیت‌های Responses API از Azure OpenAI / یا Microsoft Foundry استفاده کنید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->