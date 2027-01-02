# تاریخچه تغییرات

همه تغییرات مهم در **دوره هوش مصنوعی برای مبتدیان** در این فایل مستند شده‌اند.

## [Released] — 2026-12-07

### افزوده‌شده

- **راهنمای ورود به Azure با حساب شخصی** در [راه‌اندازی دوره](./00-course-setup/README.md)، شامل انتخاب مستأجر، سنجاق‌کردن اختیاری مستأجر، دسترسی به پروژه Foundry، تأیید راه‌اندازی و عیب‌یابی احراز هویت.
- **نمونه‌های قابل‌اجرا از عاملِ prompt در Foundry و harness برای Copilot** در درس 02، به‌همراه راهنمای مقایسه عامل‌های prompt، میزبانی‌شده و دیگر انواع عامل Microsoft.
- **وابستگی‌های اختیاری A2A از راه دور** در [درس 11](./11-agentic-protocols/README.md)، جدا از نصب پیش‌فرض دوره، زیرا دفترچه‌کار گردش‌کار آن همکاری درون‌فرایندی را نشان می‌دهد.
- **نمونه سفر هم‌زمان درس 08 اصلاح شد** تا برنامه‌ریز به‌طور مستقل کار کند، هر پاسخ جریانی با شناسه اجراکننده‌اش برچسب بخورد و راهنما با نمودار fan-out دفترچه‌کار مطابقت داشته باشد و زمان استفاده از وابستگی ترتیبی را توضیح دهد.

### تغییریافته

- **مرور کلی دوره و راهنمای یادگیری به‌روزرسانی شد** در README اصلی و [راهنمای مطالعه](./STUDY_GUIDE.md)، مسیرهای Foundry،‏ Azure OpenAI مستقیم و ارائه‌دهنده محلی را روشن می‌کند و به پیش‌نیازهای درس‌ها پیوند می‌دهد.
- **احراز هویت دفترچه‌کارهای Python مبتنی بر Foundry در Agent Framework استاندارد شد** و اکنون از اعتبارنامه‌های Azure CLI با امکان تعیین اختیاری مستأجر و بررسی‌های پیش‌نیازِ کاربردی استفاده می‌کند. هیچ تنظیم زنده Azure یا اعتبارنامه‌ای گنجانده نشده است.
- **نسخه‌های پیش‌فرض وابستگی‌های SDK به‌روزرسانی شدند** و مبدل اختیاری A2A و SDK آن جداگانه مستند شده‌اند در `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **سرور MCP درس 11 به MCP SDK 2.x منتقل شد `MCPServer` API**, و کارخواه مستقیم آن برای `streamable_http_client`به‌روزرسانی شد و مجموعه وابستگی MCP 1.x دموی Chainlit جدا شد. نمونه پروتکل، پیشرفت و دریافت اطلاعات را بدون اعلان‌های منسوخ نمونه‌گیری یا ثبت وقایعِ آغازشده از سمت سرور نشان می‌دهد.
- **راهنمای مجوزدهی آزمون دود اصلاح شد** تا برای هویت بارکاری از Foundry Agent Consumer استفاده کند، نه نقش Foundry User توسعه‌دهنده.

### اعتبارسنجی و محدودیت‌ها

- مجموعه‌های وابستگی فعلی ریشه و Chainlit جداشده با موفقیت حل‌وفصل شدند؛ `pip install --dry-run`فهرست‌های بسته‌های منتشرشده تأیید کردند که نسخه‌های سنجاق‌شده Agent Framework،‏ Azure و MCP به‌روز هستند.
- شش آزمون مخزن رویداد MCP با موفقیت گذشتند. اجرای یکپارچه‌سازی روی loopback با MCP SDK 2.3.0 ابزارها را فهرست کرد، دریافت اطلاعات را پذیرفت، هر سه ابزار سرور را اجرا کرد و فراخوانی‌های بازخورد پیشرفت را دریافت کرد؛ نمودار سفر هم‌زمان نیز با Agent Framework Core 1.26.0 و استفاده از عامل‌های آزمون محلی موفق شد.
- اعتبارسنجی زنده پیشین، ده دفترچه‌کار اصلی Python در Agent Framework و نمونه‌های عامل prompt و harness درس 02 را پوشش می‌داد و پنج آزمون متمرکز احراز هویت نیز موفق شدند. این اعتبارسنجی پیش از به‌روزرسانی فعلی وابستگی‌ها انجام شده و ثابت نمی‌کند که همه دفترچه‌کارها با نسخه‌های سنجاق‌شده فعلی موفق می‌شوند.
- جفت بسته اختیاری A2A بررسی وابستگی و ساخت کارخواه محلی را با موفقیت گذراند. هم‌کنش‌پذیری A2A از راه دور آزمایش نشد.
- ورود با حساب شخصی، اجرای میزبانی‌شده Foundry، اجرای دفترچه‌کارهای متکی به Azure، گردش‌کار اتصال Bing درس 08 و استقرار عامل میزبانی‌شده به‌صورت زنده آزمایش نشدند؛ گردش‌کار درس 08 با عامل‌های آزمون محلی اجرا شد.
- هیچ تنظیم یا اعتبارنامه زنده پروژه‌ای افزوده نشد و فایل‌های ترجمه تغییر نکردند.

## [Released] — 2026-12-02

### افزوده‌شده

- **مروری بر انواع عامل Microsoft** در [درس 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): جدول‌های مقایسه‌ای برای عامل‌های declarative/با موتور سفارشی Microsoft 365 و عامل‌های prompt، مبتنی بر prompt صوتی و میزبانی‌شده Microsoft Foundry؛ harness برای Copilot مایکروسافت (پیش‌نمایش) راهنمای زمان اجرا؛ راهنمای انتخاب و سه پرسش سنجش آموخته‌ها.
- **پیوندهای متقابل** از [درس 01](./01-intro-to-ai-agents/README.md), [درس 14](./14-microsoft-agent-framework/README.md)و [درس 16](./16-deploying-scalable-agents/README.md)، به‌علاوه پیوندهایی به مهندسی زمینه و حافظه در درس‌های 12 و 13.

### تغییریافته

- **راهنمای سرویس درس 02** اکنون از Microsoft Foundry Agent Service استفاده می‌کند (که پیش‌تر Azure AI Agent Service نام داشت)، عبارت کلیِ پیش‌نمایش عمومی را حذف می‌کند، پشته V2 دوره را از نمونه‌های SDK قدیمی thread/run متمایز می‌کند و به مستندات به‌روز پیوند می‌دهد.
- **راهنمای میزبانی درس 16** اکنون مالکیت هماهنگ‌سازی در یک عامل میزبانی‌شده را از هماهنگ‌سازی مدیریت‌شده توسط Foundry در یک عامل prompt متمایز می‌کند. پیش‌نمایش harness برای Copilot مایکروسافت برای بارهای کاری تولید توصیه نمی‌شود.
- **اصلاحات بر اساس منابع فعلی** شامل معرفی Work IQ Dev Tools به‌عنوان مسیر پیشنهادی pro-code برای سناریوهای پشتیبانی‌شده عامل declarative در Microsoft 365 و امکان Copilot Studio برای ساخت عامل مبتنی بر harness از یک عامل standard-harness است.

### یادداشت‌ها و محدودیت‌های شناخته‌شده

- گردش‌کارهای declarative در Foundry (پیش‌نمایش) در تاریخ **1 دسامبر 2026**; منسوخ شد؛ مرور کلی به هماهنگ‌سازی مبتنی بر کد با Microsoft Agent Framework و راهنمای مهاجرت اشاره می‌کند.
- منابع بررسی‌شده در **2 دسامبر 2026**. نمونه‌های کد، دفترچه‌کارها، وابستگی‌ها و CI بدون تغییر مانده‌اند. ترجمه‌ها و تصاویر ترجمه‌شده پس از ادغام به Co-op Translator واگذار می‌شوند.

## [Released] — 2026-07-14

این نسخه دوره را از دو مدل تازه‌منسوخ‌شده خارج می‌کند، دفترچه‌کارهای باقی‌مانده درس‌ها را به API پایدار Microsoft Agent Framework منتقل می‌کند و دفترچه‌کارهای Python را در برابر استقرار زنده Microsoft Foundry اعتبارسنجی می‌کند.

### تغییریافته

- **خروج از مدل‌های منسوخ‌شده (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** هر دو `gpt-4.1` و `gpt-4.1-mini` اکنون منسوخ شده‌اند (تاریخ اعلام‌شده بازنشستگی **14 اکتبر 2026**). همه ارجاع‌های دوره جایگزین شدند (مستندات، `.env.example`، دفترچه‌کارهای Python/و .NET و نمونه‌ها) با گزینه غیرمنسوخ‌شده `gpt-5-mini`. نمونه مسیریابی مدل درس 16 تضاد کوچکی میان/و بزرگ را با استفاده از `gpt-5-nano` (کوچک) و `gpt-5-mini` (بزرگ)حفظ می‌کند. فایل‌های فروشنده‌شده شخص ثالث ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))، متن تاریخی GitHub Models و `azure-openai-to-responses` یادداشت‌های قابلیت مهارت عمداً بدون تغییر باقی ماندند.
- **دفترچه‌کار تحویل‌گیری درس 14 به API پایدار منتقل شد.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) اکنون از `agent_framework.orchestrations.HandoffBuilder` استفاده می‌کند، با جریان‌دهی مبتنی بر `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`و `FoundryChatClient` (که جایگزین نمادهای حذف‌شده پیش از نسخه 1.0 می‌شود `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` نمادها).
- **دفترچه‌کار human-in-the-loop درس 14 به API پایدار منتقل شد.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) اکنون از طریق `ctx.request_info(...)` + `@response_handler` (مکث می‌کند و جایگزین `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)حذف‌شده می‌شود، با `WorkflowBuilder(start_executor=..., output_executors=[...])`ساخته می‌شود، خروجی ساختاریافته از طریق `default_options={"response_format": ...}`هدایت می‌شود و از یک پاسخ اسکریپت‌شده استفاده می‌کند تا دفترچه‌کار بدون دخالت کاربر اجرا شود (بدون مسدودشدن `input()`).
- **پیکربندی محیط** ([.env.example](../../.env.example)): نام‌های استقرار مدل به این موارد تغییر کردند `gpt-5-mini`؛ افزوده شد `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (مسیریابی درس 16) و موردِ پیش‌تر جامانده `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (استفاده از مرورگر در درس 15).
- **وابستگی‌ها** ([requirements.txt](../../requirements.txt)): نسخه این موارد سنجاق شد `agent-framework`, `agent-framework-foundry`و `agent-framework-openai` به `~=1.10.0` برای مجموعه‌ای سازگار و اعتبارسنجی‌شده (نسخه 1.11.0 تغییرات آزمایشی ناسازگاری در سطح‌های مورد استفاده این درس‌ها ارائه می‌کند).

### یادداشت‌ها و محدودیت‌های شناخته‌شده

- **در برابر Microsoft Foundry زنده اعتبارسنجی شد.** دفترچه‌کارهای Python به‌صورت headless اجرا شدند، با استفاده از `nbconvert` در یک پروژه Microsoft Foundry با استفاده از `gpt-5-mini` (و `gpt-5-nano` برای مسیریابی درس 16). مدل‌های معادلِ غیرمنسوخ‌شده را در پروژه خود مستقر کنید؛ دفترچه‌کارها نام استقرار را از `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **برای بعضی درس‌ها همچنان به منابع اضافی نیاز است.** درس 05 به Azure AI Search نیاز دارد؛ گردش‌کار Bing-grounding درس 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) به اتصال Bing و ابزارهای میزبانی‌شده Microsoft Foundry Agent Service نیاز دارد؛ درس 13 (Cognee) و درس 17 (Foundry Local) به زمان‌اجرای مخصوص خود نیاز دارند.

## [Released] — 2026-07-13

این نسخه با افزودن دو درس جدید، مسیر استقرار را کامل می‌کند—از مقیاس‌دادن عامل‌ها تا Microsoft Foundry و کوچک‌کردن آن‌ها تا یک ایستگاه کاری—و همچنین یک خط لوله آزمون دود، ناوبری به‌روزشده دوره، مهارت‌های تازه برای یادگیرندگان و نشان‌گذاری به‌روزشده ارائه می‌دهد.

### افزوده‌شده

- **درس 16 — استقرار عامل‌های مقیاس‌پذیر با Microsoft Foundry.** درس جدید [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) و دفترچه‌کار قابل‌اجرا [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) برای ساخت یک عامل پشتیبانی مشتری آماده تولید (ابزارها، RAG، حافظه، مسیریابی مدل، ذخیره‌سازی پاسخ در حافظه نهان، تأیید انسانی، دروازه ارزیابی و رهگیری OpenTelemetry)، همراه با نمودارهای Mermaid زمان‌اجرای/استقرار/و توسعه، سنجش آموخته‌ها، تکلیف و چالش.
- **درس 17 — ساخت عامل‌های هوش مصنوعی محلی با Foundry Local و Qwen.** درس جدید [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) و دفترچه‌کار [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) برای ساخت دستیار مهندسی کاملاً روی دستگاه (فراخوانی تابع Qwen از طریق Foundry Local، ابزارهای فایل sandbox‌شده، RAG محلی با Chroma و MCP محلی اختیاری)، همراه با نمودارهای / RAG محلی / و فراخوانی ابزار محلی، سنجش آموخته‌ها، تکلیف و چالش.
- **خط لوله آزمون دود.** جدید [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) گردش‌کار [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) به‌علاوه فهرست‌های مخصوص هر درس در [tests/](./tests/README.md) برای عامل‌های قابل‌استقرار در درس‌های 01، 04، 05 و 16، همراه با یک README فهرست که هر فهرست را به درس و نام عامل میزبانی‌شده مربوط می‌کند. بخشی با عنوان «اعتبارسنجی عامل مستقرشده با آزمون‌های دود» به درس 16 افزوده شد؛ درس‌های 01/04/و 05 نیز ارجاع اختیاری به آزمون دود دریافت کردند.
- **مهارت‌های یادگیرندگان.** مهارت‌های جدید Agent در مسیر `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (برای بسته‌بندی راهنمای درس‌های 16 و 17)، و [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (برای چگونگی اعتبارسنجی نمونه‌های دفترچه‌کار در برابر Microsoft Foundry زنده / و راه‌اندازی Azure OpenAI).
- **اجراکننده اعتبارسنجی دفترچه‌کار.** جدید [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) که هر دفترچه‌کار Python را به‌صورت headless با `nbconvert` اجرا می‌کند و ماتریس PASS/و FAIL را چاپ می‌کند (به‌علاوه `results.json`). ریشه مخزن و Python را خودکار تشخیص می‌دهد و دفترچه‌کارهای غیرمرتبط با دوره را مستثنا می‌کند (`.venv`, `site-packages`, `translations`و دارایی‌های الگوی مهارت) ، و `.NET` دفترچه‌کارها را به‌طور پیش‌فرض مستثنا می‌کند و از این گزینه‌ها پشتیبانی می‌کند `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`، و `-Python`.
- **ناوبری دوره.** پیوندهای درس قبلی و/بعدی به درس‌های 11 تا 15 افزوده شدند (که پیش‌تر جا افتاده بودند) تا تمام دوره در هر دو جهت از 00 تا 18 به هم پیوسته شود.
- **تصاویر بندانگشتی جدید.** تصاویر بندانگشتی درس‌های 16 و 17، به‌علاوه تصویر اجتماعی به‌روزشده مخزن [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (اکنون دو درس جدید و نشانی `aka.ms/ai-agents-beginners` را معرفی می‌کند).
- **وابستگی‌ها** ([requirements.txt](../../requirements.txt)): افزوده شد `foundry-local-sdk` و `chromadb` برای درس 17.

### تغییریافته

- **اصلی [README.md](./README.md)** جدول درس‌ها: درس‌های 16 و 17 اکنون به محتوای خود پیوند دارند (که پیش‌تر «به‌زودی» درج شده بود)؛ تصویر مخزن به‌روزرسانی شد به `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: درس‌های 16 و 17 به راهنمای درس‌به‌درس و مسیرهای یادگیری افزوده شدند، به‌همراه بخشی با عنوان «اعتبارسنجی عامل‌های مستقرشده با آزمون‌های دود».
- **[AGENTS.md](./AGENTS.md)**: تعداد درس‌ها به‌روزرسانی شد/توضیحات (00–18)، بخشی برای اعتبارسنجی با آزمون دود افزوده شد و نمونه‌های نام‌گذاری درس‌های 16/و 17 نیز اضافه شدند.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "«درس قبلی» اکنون به درس 17 اشاره می‌کند (که پیش‌تر درس 15 بود)و زنجیره را کامل می‌کند.
- **ارجاع‌های مدل را به مدل‌های غیرمنسوخ‌شده استاندارد کرد.** همهٔ `gpt-4o` / `gpt-4o-mini` ارجاع‌ها را در سراسر دوره با (مستندات `.env.example`، دفترچه‌های Python/، دفترچه‌ها و نمونه‌های .NET) جایگزین کرد `gpt-4.1-mini` — `gpt-4o` (همهٔ نسخه‌ها) در سال ۲۰۲۶ بازنشسته می‌شود. نمونهٔ مسیریابی مدل در درس ۱۶، یک/برای مقایسه با `gpt-4.1-mini` (کوچک) و `gpt-4.1` (بزرگ)را نگه می‌دارد. دفترچه‌های Python اکنون مدل را از متغیرهای محیطی انتخاب می‌کنند (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) نه اینکه نام مدل را به‌صورت ثابت در کد بنویسند.

### یادداشت‌ها و محدودیت‌های شناخته‌شده

- **آزمون دود.** رازهای Azure OIDC را پیکربندی کنید (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) و هویت بارکاری را اختصاص دهید **Foundry Agent Consumer** به هر عامل هدف، یا در سطح پروژه هنگام آزمودن چند عامل. هویت گردش‌کار به نقش توسعه‌دهنده یعنی **Foundry User** نیازی ندارد. ببینید [آزمون‌ها/README.md](./tests/README.md).
- **درس ۱۷ فقط محلی است.** این درس نقطهٔ پایانی Foundry Responses ندارد؛ بنابراین کنش آزمون دود کاربردی نیست. با اجرای دفترچه در رایانهٔ خود آن را اعتبارسنجی کنید.

## [Released] — 2026-07-06

این انتشار دوره را به **Azure OpenAI Responses API**, نام‌گذاری محصولات را بر اساس **Microsoft Foundry** و **Microsoft Agent Framework (MAF)**, منتقل می‌کند، GitHub Models را بازنشسته می‌کند، نسخه‌های SDK را به‌روزرسانی می‌کند و محتوای تازه‌ای دربارهٔ مدل‌های محلی و میزبانی چارچوب‌های دیگر در Foundry می‌افزاید.

### افزوده‌شده

- **مهارت مهاجرت** — [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) مهارت عامل (از [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) در مسیر `.agents/skills/`، ازجمله مراجع و اسکریپت اسکنر آن، نصب شد.
- **Foundry Local (اجرای مدل‌ها روی دستگاه)** — بخش تازهٔ «ارائه‌دهندهٔ جایگزین: Foundry Local» در [00-course-setup/README.md](./00-course-setup/README.md) که نصب را پوشش می‌دهد (`winget` / `brew`), `foundry model run`، `foundry-local-sdk`و اتصال `FoundryLocalManager` به Microsoft Agent Framework از طریق `OpenAIChatClient`.
- **میزبانی LangChain / و عامل‌های LangGraph در Microsoft Foundry** — بخش تازه‌ای در [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) به‌علاوهٔ یک نمونهٔ قابل‌اجرا [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) با استفاده از `langchain-azure-ai[hosting]` و `ResponsesHostServer` (پروتکل `/responses` ، بر اساس)و با اقتباس از [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — بخش تازهٔ «نمونهٔ واقعی: Microsoft Project Opal» در [15-browser-use/README.md](./15-browser-use/README.md) که Opal را به‌عنوان عامل سازمانیِ استفاده از رایانه معرفی می‌کند و آن را با مفاهیم دوره مرتبط می‌سازد (انسان در حلقه، اعتماد/امنیت، برنامه‌ریزی، مهارت‌ها).
- **نمونهٔ دوم Python برای درس ۰۲** — افزوده شد [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (به «تغییریافته» مراجعه کنید — از دفترچهٔ پیشین Semantic Kernel منتقل شده است) و پیوند آن به README درس افزوده شد.
- **بخش مدل‌ها و ارائه‌دهندگان** به [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### تغییریافته

- **Chat Completions → Responses API (در Python).** نمونه‌هایی که مستقیماً مدل را فراخوانی می‌کردند، از Chat Completions به Responses API منتقل شدند (`client.responses.create(input=..., store=False)`, `resp.output_text`)و از `OpenAI` کلاینت به‌همراه نقطهٔ پایانی پایدار Azure OpenAI استفاده می‌کنند `/openai/v1/` نقطهٔ پایانی (بدون `api_version`)تغییر. نمونه‌های تحت‌تأثیر عبارت‌اند از:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — راهنمای کامل فراخوانی تابع (طرحوارهٔ ابزار به قالب Responses تبدیل شد و نتایج ابزار با قالب `function_call_output`, `max_output_tokens`بازگردانده شدند و موارد دیگر.).
- **GitHub Models → Azure OpenAI.** GitHub Models منسوخ شده است (و بازنشسته می‌شود در **ژوئیهٔ ۲۰۲۶**) و از Responses API پشتیبانی نمی‌کند. همهٔ مسیرهای کد GitHub Models به Azure OpenAI تبدیل شدند / و Microsoft Foundry در نمونه‌های Python و .NET:
  - Python: دفترچه‌های گردش‌کار درس ۰۸ (`01`–`03`)، درس ۱۴ (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` به‌علاوهٔ `.md` مستندات همراه و دفترچه‌های گردش‌کار dotNET درس ۰۸/`.md` (`01`–`03`) اکنون از `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` استفاده می‌کنند `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** مورد پیشین `02-semantic-kernel.ipynb` بازنویسی شد تا از Microsoft Agent Framework به‌همراه Azure OpenAI استفاده کند (Responses API) و نام آن تغییر کرد به `02-python-agent-framework-azure-openai.ipynb`.
- **استانداردسازی بر اساس `FoundryChatClient` + `as_agent`.** کد README و دفترچه‌هایی که به `AzureAIProjectAgentProvider` ارجاع داشتند، بر اساس الگوی معیارِ به‌کاررفته در درس ۰۱ و نمونه‌های خود چارچوب یکپارچه شدند: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` با `provider.as_agent(...)`به‌روزرسانی در READMEها و دفترچه‌های درس‌های ۰۲ تا ۱۴ (برای نمونه، حافظهٔ درس ۱۳ و همهٔ دفترچه‌های درس ۱۴، `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **نام‌گذاری محصولات.** در سراسر محتوای انگلیسی تغییر نام داده شد:
  - «Azure AI Foundry» / «Azure AI Studio» → **Microsoft Foundry**
  - «Azure AI Agent Service» → **Microsoft Foundry Agent Service**
  - (بدون تغییر: «Azure OpenAI»، «Azure AI Search»، «Azure AI Inference» و نام متغیرهای محیطی.)
- **وابستگی‌ها** ([requirements.txt](../../requirements.txt)):
  - نسخهٔ ثابت‌شدهٔ `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - نسخهٔ ثابت‌شدهٔ `openai>=1.108.1` (حداقل نسخه برای Responses API).
  - حذف شد `azure-ai-inference` (فقط در نمونه‌های مهاجرت‌یافتهٔ GitHub Models استفاده می‌شد).
- **پیکربندی محیط** ([.env.example](../../.env.example)): متغیرهای GitHub Models حذف شدند (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)افزوده شد `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`و متغیر اختیاری `AZURE_OPENAI_API_KEY`؛ نام‌گذاری به Microsoft Foundry به‌روزرسانی شد.
- **مستندات** — به‌روزرسانی شد [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)و [STUDY_GUIDE.md](./STUDY_GUIDE.md) برای موارد بالا (متغیرهای محیطی راه‌اندازی، قطعه‌کد تأیید، راهنمای ارائه‌دهندگان و نام‌گذاری).

### حذف‌شده

- مراحل آشنایی با GitHub Models و متغیرهای محیطی از مستندات راه‌اندازی (که جایگزین شده‌اند با Azure OpenAI / و Microsoft Foundry).

### امنیت / حریم خصوصی (پاک‌سازی اشتراک‌گذاری عمومی)

- خروجی‌های اجرای دفترچه‌های Jupyter که یک **شناسهٔ اشتراک Azure**, ، گروه منابع، / نام منابع و شناسهٔ اتصال Bing را افشا می‌کردند پاک شدند؛ همچنین موارد زیر حذف شدند: **مسیرهای فایل محلی توسعه‌دهندگان و نام‌های کاربری**, در:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- تأیید شد که هیچ کلید API، توکن، شناسهٔ اشتراک یا مسیر شخصی در محتوای انگلیسیِ ردیابی‌شده باقی نمانده است (تنها `GITHUB_TOKEN` موارد باقی‌مانده، توکن GitHub Actions در گردش‌کارها و PAT سرور GitHub MCP در راه‌اندازی درس ۱۱ هستند؛ هر دو معتبرند و ارتباطی با GitHub Models ندارند).

### یادداشت‌ها و محدودیت‌های شناخته‌شده

- **اجرا نشده‌اند/یا کامپایل نشده‌اند.** این‌ها نمونه‌های آموزشی هستند که برای درستی API و/نام‌گذاری به‌روزرسانی شده‌اند؛ آن‌ها را با منابع زندهٔ Azure اجرا نکرده‌ایم و نمونه‌های .NET نیز در این محیط کامپایل نشده‌اند. با استقرار Microsoft Foundry خودتان اعتبارسنجی کنید / یا استقرار Azure OpenAI.
- **استقرار مدل باید از Responses API پشتیبانی کند.** از استقراری مانند `gpt-4.1-mini`, `gpt-4.1`استفاده کنید، یا از `gpt-5.x` مدل. مدل‌های قدیمی‌تر از قابلیت‌های اصلی Responses پشتیبانی می‌کنند، اما نه از همهٔ قابلیت‌ها.
- **نسخهٔ چارچوب عامل.** نمونه‌ها از آخرین نسخهٔ MAF استفاده می‌کنند (`>=1.10.0`)و فراخوانی معیار برای ایجاد عامل، `client.as_agent(...)`است. APIها با مستندات منتشرشدهٔ چارچوب و یک نسخهٔ نصب‌شده اعتبارسنجی شدند. اگر نسخهٔ دیگری را تثبیت می‌کنید، در دسترس‌بودن متدها را بررسی کنید (`as_agent` در مقایسه با `create_agent`).
- **دفترچهٔ ۰۴ گردش‌کار درس ۰۸** عمداً از `AzureAIAgentClient` (استفاده می‌کند `agent-framework-azure-ai`) زیرا از ابزارهای میزبانی‌شدهٔ Microsoft Foundry Agent Service استفاده می‌کند (اتصال Bing، مفسر کد)؛ این دفترچه از قبل مبتنی بر Responses است.
- **.استقرار پیش‌فرض .NET.** دو نمونهٔ گردش‌کار dotNET درس ۰۸ پیش‌تر مدل مشخصی را به‌صورت ثابت در کد داشتند؛ اکنون به‌طور پیش‌فرض از `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)استفاده می‌کنند. اگر نمونه‌ای به ورودی چندوجهیِ/بینایی نیاز دارد، مقدار `AZURE_OPENAI_DEPLOYMENT` را روی مدل مناسبی تنظیم کنید.
- **Foundry Local** نقطهٔ پایانی سازگار با OpenAI از نوع **Chat Completions** ارائه می‌دهد و برای توسعهٔ محلی در نظر گرفته شده است؛ برای مجموعهٔ کامل قابلیت‌های Responses API از Azure OpenAI / یا Microsoft Foundry استفاده کنید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->