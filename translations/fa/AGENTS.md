# AGENTS.md

## مروری بر پروژه

این مخزن شامل «عامل‌های هوش مصنوعی برای مبتدیان» است؛ دوره‌ای آموزشی و جامع که همه‌چیزِ لازم برای ساخت عامل‌های هوش مصنوعی را آموزش می‌دهد. این دوره از ۱۸ درس تشکیل شده است (با شماره‌های 00 تا 18) و مبانی، الگوهای طراحی، چارچوب‌ها، استقرار در محیط عملیاتی، عامل‌های محلی/روی دستگاه و امنیت عامل‌های هوش مصنوعی را پوشش می‌دهد.

**فناوری‌های کلیدی:**
- Python 3.12+
- دفترچه‌های Jupyter برای یادگیری تعاملی
- چارچوب‌های هوش مصنوعی: Microsoft Agent Framework (MAF)
- پلتفرم ابری: Microsoft Foundry و Microsoft Foundry Agent Service

**معماری:**
- ساختار مبتنی بر درس (پوشه‌های 00 تا 18)
- هر درس شامل مستندات README، نمونه‌کدها، (دفترچه‌های Jupyter)و تصاویر است
- پشتیبانی چندزبانه از طریق سامانه ترجمه خودکار
- دفترچه‌های Python در سراسر درس‌ها، عمدتاً با استفاده از Microsoft Agent Framework برای نمونه‌های ابری، به‌همراه استثناهای خاصِ ارائه‌دهنده و محیط اجرای محلی

## دستورهای راه‌اندازی

### پیش‌نیازها
- Python نسخهٔ 3.12 یا بالاتر
- اشتراک Azure (برای Microsoft Foundry)
- Azure CLI نصب‌شده و احراز هویت‌شده (`az login`)

### راه‌اندازی اولیه

1. **مخزن را کلون یا فورک کنید:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **محیط مجازی Python را ایجاد و فعال کنید:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **وابستگی‌ها را نصب کنید:**
   ```bash
   pip install -r requirements.txt
   ```

4. **متغیرهای محیطی را تنظیم کنید:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### متغیرهای محیطی موردنیاز

برای **Microsoft Foundry** (الزامی):
- `AZURE_AI_PROJECT_ENDPOINT` - نقطه پایانی پروژهٔ Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - نام استقرار مدل (برای نمونه، gpt-5-mini)

برای **یکپارچه‌سازی جستجوی اختیاری در درس 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) نقطه پایانی سرویس
- `AZURE_SEARCH_API_KEY` - کلید پرس‌وجو برای یک نمایهٔ موجود. دفترچهٔ Python درس 05 از داده‌های درون‌حافظه‌ای استفاده می‌کند.

احراز هویت: اجرا کنید `az login` پیش از اجرای دفترچه‌ها (از `AzureCliCredential`).

## گردش‌کار توسعه

### اجرای دفترچه‌های Jupyter

هر درس شامل چند دفترچهٔ Jupyter برای چارچوب‌های مختلف است:

1. **Jupyter را اجرا کنید:**
   ```bash
   jupyter notebook
   ```

2. **به پوشهٔ یک درس بروید** (برای نمونه، `01-intro-to-ai-agents/code_samples/`)

3. **دفترچه‌ها را باز و اجرا کنید:**
   - `*-python-agent-framework.ipynb` - با استفاده از Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - با استفاده از Microsoft Agent Framework (.NET)

### کار با Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- به اشتراک Azure نیاز دارد
- از `FoundryChatClient` برای Responses API پروژه استفاده می‌کند؛ `as_agent()` یک عامل درون‌فرایندی ایجاد می‌کند، نه یک منبع در پورتال.
- آمادهٔ محیط عملیاتی، با قابلیت مشاهده‌پذیری داخلی
- الگوی فایل: `*-python-agent-framework.ipynb`

## دستورالعمل‌های آزمون

این یک مخزن آموزشی با کد نمونه است، نه کد عملیاتی دارای آزمون‌های خودکار. برای بررسی راه‌اندازی و تغییرات خود:

### آزمون دستی

1. **محیط Python را آزمایش کنید:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **اجرای دفترچه را آزمایش کنید:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **متغیرهای محیطی را بررسی کنید:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### اجرای دفترچه‌های جداگانه

دفترچه‌ها را در Jupyter باز کنید و سلول‌ها را به‌ترتیب اجرا کنید. هر دفترچه مستقل است و شامل موارد زیر می‌شود:
- عبارت‌های import
- بارگذاری پیکربندی
- پیاده‌سازی‌های نمونهٔ عامل
- خروجی‌های موردانتظار در سلول‌های Markdown

### آزمون سریع عامل‌های مستقرشده

برای درس‌هایی که در آن‌ها عاملی به‌صورت عامل میزبانی‌شدهٔ Microsoft Foundry مستقر می‌شود (01, 04, 05, 16)، مخزن کاتالوگ‌های آزمون سریع را در `tests/` ارائه می‌کند که توسط گردش‌کار `.github/workflows/smoke-test.yml` از طریق [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) اجرا می‌شوند. این‌ها یک بررسی سبک پس از استقرار هستند (آیا عامل در دسترس است و از انتظارات پایهٔ پرامپت پیروی می‌کند؟)، و مکمل خط لولهٔ ارزیابی در درس‌های 10 و 16 هستند. ببینید [آزمون‌ها/README.md](./tests/README.md) برای نگاشت کاتالوگ به درس و عامل. درس 17 به‌صورت محلی با Foundry Local اجرا می‌شود و نقطهٔ پایانی میزبانی‌شده ندارد؛ بنابراین با اجرای مستقیم دفترچهٔ آن اعتبارسنجی می‌شود.

## سبک کدنویسی

### قراردادهای Python

- **نسخهٔ Python**: 3.12+
- **سبک کدنویسی**: از قراردادهای استاندارد Python، یعنی PEP 8، پیروی کنید
- **دفترچه‌ها**: برای توضیح مفاهیم از سلول‌های Markdown روشن استفاده کنید
- **واردسازی‌ها**: واردسازی‌ها را بر اساس کتابخانهٔ استاندارد، کتابخانه‌های شخص ثالث و واردسازی‌های محلی گروه‌بندی کنید

### قراردادهای دفترچهٔ Jupyter

- پیش از سلول‌های کد، سلول‌های Markdown توصیفی قرار دهید
- برای ارجاع، نمونه‌های خروجی را در دفترچه‌ها اضافه کنید
- از نام متغیرهای روشن و متناسب با مفاهیم درس استفاده کنید
- ترتیب اجرای دفترچه را خطی نگه دارید (سلول ۱ ← ۲ ← ۳...)

### سازمان‌دهی فایل‌ها

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## ساخت و استقرار

### ساخت مستندات

این مخزن برای مستندسازی از Markdown استفاده می‌کند:
- فایل‌های README.md در پوشهٔ هر درس
- فایل README.md اصلی در ریشهٔ مخزن
- سامانهٔ ترجمهٔ خودکار از طریق GitHub Actions

### CI/خط لولهٔ CD

واقع در `.github/workflows/`:

1. **co-op-translator.yml** - ترجمهٔ خودکار به بیش از ۵۰ زبان
2. **welcome-issue.yml** - خوشامدگویی به ایجادکنندگان مسئلهٔ جدید
3. **welcome-pr.yml** - خوشامدگویی به مشارکت‌کنندگان جدید درخواست ادغام

### استقرار

این یک مخزن آموزشی است و فرایند استقراری ندارد. کاربران می‌توانند:
1. مخزن را فورک یا کلون کنند
2. دفترچه‌ها را به‌صورت محلی یا در GitHub Codespaces اجرا کنند
3. با تغییر و آزمایش نمونه‌ها یاد بگیرند

## دستورالعمل‌های درخواست ادغام

### پیش از ارسال

1. **تغییرات خود را آزمایش کنید:**
   - دفترچه‌های مرتبط را به‌طور کامل اجرا کنید
   - بررسی کنید همهٔ سلول‌ها بدون خطا اجرا شوند
   - مناسب بودن خروجی‌ها را بررسی کنید

2. **به‌روزرسانی‌های مستندات:**
   - اگر مفاهیم جدیدی اضافه می‌کنید، README.md را به‌روزرسانی کنید
   - برای کدهای پیچیده در دفترچه‌ها توضیح اضافه کنید
   - مطمئن شوید سلول‌های Markdown هدف را توضیح می‌دهند

3. **تغییرات فایل‌ها:**
   - از ثبت کردن فایل‌های `.env` اجتناب کنید (از `.env.example`)
   - ثبت نکنید `venv/` یا `__pycache__/` پوشه‌ها را
   - اگر خروجی‌های دفترچه مفاهیم را نشان می‌دهند، آن‌ها را نگه دارید
   - فایل‌های موقت و دفترچه‌های پشتیبان را حذف کنید (`*-backup.ipynb`)

### قالب عنوان PR

از عنوان‌های توصیفی استفاده کنید:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### بررسی‌های الزامی

- دفترچه‌ها باید بدون خطا اجرا شوند
- فایل‌های README باید روشن و دقیق باشند
- از الگوهای کدنویسی موجود در مخزن پیروی کنید
- هماهنگی با درس‌های دیگر را حفظ کنید

## یادداشت‌های تکمیلی

### نکته‌های مهم و رایج

1. **ناسازگاری نسخهٔ Python:**
   - مطمئن شوید از Python 3.12 یا بالاتر استفاده می‌شود
   - ممکن است بعضی بسته‌ها با نسخه‌های قدیمی‌تر کار نکنند
   - از `python3 -m venv` برای تعیین صریح نسخهٔ Python استفاده کنید

2. **متغیرهای محیطی:**
   - همیشه ایجاد کنید `.env` از `.env.example`
   - ثبت نکنید `.env` فایل را (در `.gitignore`)
   - با `az login` برای احراز هویت Entra ID بدون کلید وارد شوید

3. **تعارض بسته‌ها:**
   - از یک محیط مجازی تازه استفاده کنید
   - از `requirements.txt` نصب کنید، نه بسته‌های جداگانه
   - ممکن است بعضی دفترچه‌ها به بسته‌های اضافی نیاز داشته باشند که در سلول‌های Markdown آن‌ها ذکر شده‌اند

4. **سرویس‌های Azure:**
   - سرویس‌های Azure AI به اشتراک فعال نیاز دارند
   - برخی قابلیت‌ها مختص منطقه‌ای خاص هستند
   - مطمئن شوید استقرار مدل Azure OpenAI شما از Responses API پشتیبانی می‌کند

### مسیر یادگیری

پیشروی پیشنهادی در درس‌ها:
1. **00-course-setup** - برای راه‌اندازی محیط از اینجا شروع کنید
2. **01-intro-to-ai-agents** - با مبانی عامل‌های هوش مصنوعی آشنا شوید
3. **02-explore-agentic-frameworks** - دربارهٔ چارچوب‌های مختلف یاد بگیرید
4. **03-agentic-design-patterns** - الگوهای طراحی اصلی
5. درس‌های شماره‌گذاری‌شده را به‌ترتیب ادامه دهید

### انتخاب چارچوب

چارچوب و محیط اجرا را بر اساس هدف‌های خود انتخاب کنید:
- **بیشتر نمونه‌های ابری Python**: Microsoft Agent Framework (MAF) با `FoundryChatClient`; `as_agent()` یک عامل درون‌فرایندی ایجاد می‌کند.
- **استثناها**: برخی نمونه‌ها مستقیماً Azure OpenAI را فراخوانی می‌کنند و درس 17 از Foundry Local استفاده می‌کند. پیش‌نیازهای هر درس را در README آن بررسی کنید.
- **عامل‌های پرامپتی سمت سرور** به فراخوانی صریح برای ایجاد نسخهٔ عامل نیاز دارند. میزبانی کد چارچوب، مرحلهٔ استقراری جداگانه است؛ درس‌های 02 و 16 را ببینید.

### دریافت کمک

- به [انجمن Discord مربوط به Microsoft Foundry](https://aka.ms/ai-agents/discord)
- برای راهنمایی‌های مشخص، فایل‌های README درس‌ها را مرور کنید
- برای مرور کلی دوره، [README.md](./README.md) اصلی را بررسی کنید
- برای دستورالعمل‌های دقیق راه‌اندازی به [راه‌اندازی دوره](./00-course-setup/README.md) مراجعه کنید

### مشارکت

این یک پروژهٔ آموزشی آزاد است. از مشارکت‌ها استقبال می‌شود:
- نمونه‌کدها را بهبود دهید
- غلط‌های تایپی یا خطاها را برطرف کنید
- توضیحات روشن‌کننده اضافه کنید
- موضوع‌های جدید برای درس پیشنهاد دهید
- به زبان‌های بیشتری ترجمه کنید

برای نیازهای فعلی، [مسائل GitHub](https://github.com/microsoft/ai-agents-for-beginners/issues) را ببینید.

## اطلاعات ویژهٔ پروژه

### پشتیبانی چندزبانه

این مخزن از سامانهٔ ترجمهٔ خودکار استفاده می‌کند:
- پشتیبانی از بیش از ۵۰ زبان
- ترجمه‌ها در پوشه‌های `/translations/<lang-code>/` قرار دارند
- گردش‌کار GitHub Actions به‌روزرسانی‌های ترجمه را مدیریت می‌کند
- فایل‌های منبع به زبان انگلیسی در ریشهٔ مخزن قرار دارند

### ساختار درس

هر درس از الگویی یکسان پیروی می‌کند:
1. تصویر بندانگشتی ویدیو همراه با پیوند
2. محتوای نوشتاری درس (README.md)
3. نمونه‌کدها در چارچوب‌های مختلف
4. هدف‌های یادگیری و پیش‌نیازها
5. پیوند به منابع یادگیری بیشتر

### نام‌گذاری نمونه‌کدها

قالب: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - درس 1، MAF Python
- `14-sequential.ipynb` - درس 14، الگوهای پیشرفتهٔ MAF
- `16-python-agent-framework.ipynb` - درس 16، عامل پشتیبانی مشتری در محیط عملیاتی
- `17-local-agent-foundry-local.ipynb` - درس 17، عامل محلی با Foundry Local + Qwen

### پوشه‌های ویژه

- `translated_images/` - تصاویر بومی‌سازی‌شده برای ترجمه‌ها
- `images/` - تصاویر اصلی محتوای انگلیسی
- `.devcontainer/` - پیکربندی کانتینر توسعهٔ VS Code
- `.github/` - گردش‌کارها و قالب‌های GitHub Actions

### وابستگی‌ها

بسته‌های کلیدی از `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework و یکپارچه‌سازی‌های دوره
- `azure-ai-projects` - پروژه‌ها و نسخه‌های عامل Microsoft Foundry
- `azure-identity` - احراز هویت Azure (AzureCliCredential)
- `azure-search-documents` - یکپارچه‌سازی Azure AI Search
- `mcp[cli]` - پشتیبانی از Model Context Protocol

کلاینت‌های راه‌دور A2A اختیاری از `agent-framework-a2a` و `a2a-sdk`استفاده می‌کنند که هرکدام جداگانه نسخه‌بندی و تثبیت شده‌اند در `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->