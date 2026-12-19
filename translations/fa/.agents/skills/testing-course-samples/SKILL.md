---
name: testing-course-samples
---
# آزمایش نمونه‌های دوره

اعتبارسنجی کنید که دفترچه‌های درس و نمونه‌کدها با یک محیط زنده
Microsoft Foundry / و پیکربندی Azure OpenAI اجرا شوند. مخزن یک اجراکننده در
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) که
هر دفترچه Python را بدون رابط کاربری اجرا می‌کند و ماتریس PASS/FAIL را چاپ می‌کند.

## زمان استفاده
- «اعتبارسنجی همه دفترچه‌ها / و نمونه‌ها در برابر اشتراک Azure من.»
- «پس از ارتقای بسته‌ها یا تغییر مدل‌ها، دوره را آزمایش سریع کنید.»
- «کدام درس‌ها در محیط زنده موفق می‌شوند / و کدام شکست می‌خورند؟»

لطفاً **استفاده نکنید** از این مورد برای AI Smoke Test GitHub Action (که اعتبارسنجی می‌کند *مستقرشده*
عامل‌های میزبانی‌شده را — ببینید [`tests/README.md`](../../../tests/README.md)). این مهارت
دفترچه‌ها را به‌صورت محلی اجرا می‌کند.

## پیش‌نیازها (ابتدا بررسی کنید)
پیش از راه‌اندازی Python یا نصب وابستگی‌ها، اجراکننده و
محتوای هر دفترچه‌ای را که قصد اجرای آن را دارید بررسی کنید. از `-List` برای پیش‌نمایش انتخاب استفاده کنید
بدون راه‌اندازی Python. شاخه‌های PR بررسی‌نشده یا نسخه‌های دست‌کاری‌شده را
در محیطی که اعتبارنامه در آن موجود است اجرا نکنید.

1. **Python 3.12+** به‌همراه وابستگی‌های دوره: `python -m pip install -r requirements.txt`
   به‌علاوه اجراکننده: `python -m pip install nbconvert ipykernel`.
2. **`.env` در ریشه مخزن** (از روی کپی کنید [`.env.example`](../../../../../.env.example)) که دست‌کم شامل این موارد باشد:
   - `AZURE_AI_PROJECT_ENDPOINT` — نقطه پایانی پروژه Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — یک استقرار منسوخ‌نشده (برای نمونه، `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) و `AZURE_OPENAI_DEPLOYMENT`
     برای درس‌هایی که مستقیماً Azure OpenAI را فراخوانی می‌کنند (درس 06، 02-azure-openai، handoff درس 14/حلقه انسانی).
3. **`az login`** تکمیل‌شده — نمونه‌ها با `AzureCliCredential` (Entra ID و بدون کلید احراز هویت می‌کنند).
4. بررسی کنید که استقرار مدل وجود دارد:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## اجرای اعتبارسنجی
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
بدون `-TrustSelectedNotebooks` و یک انتخاب، اجرا متوقف می‌شود
(`-Filter`, `-Only`یا `-All`). `-All` نمی‌توان آن را با فیلترهای انتخاب ترکیب کرد.
فیلترها انتخاب‌گرهای کاربردی هستند، نه مرزهای امنیتی؛ نویسه‌های عام گسترده ممکن است
دفترچه‌های تازه‌افزوده‌شده را هم دربر بگیرند. محتوای انتخاب‌شده را بررسی کنید، نه فقط نام فایل‌ها را.

تأیید اعتماد **محیط سندباکس نیست**, بررسی امضا یا تضمینی برای امن‌بودن
یک دفترچه نیست. کد دفترچه با دسترسی‌های کاربر شما اجرا می‌شود و می‌تواند به
فایل‌های قابل‌خواندن، (از جمله `.env`)متغیرهای محیطی به‌ارث‌رسیده، منابع شبکه،
و اعتبارنامه‌های Azure در دسترس دسترسی داشته باشد. ثبت‌شدن یک دفترچه در مخزن یا پاک‌بودن درخت Git
اعتمادپذیری را ثابت نمی‌کند. یک اجراکننده که به‌طور مخرب تغییر داده شده باشد می‌تواند حفاظ خودش را حذف کند.
اگر لازم است کدی واقعاً غیرقابل‌اعتماد را بررسی یا اجرا کنید، از اجراکننده‌ای مطمئن و جداسازیِ جداگانهٔ اعمال‌شده، بدون اعتبارنامه یا
اتصال پوشه‌های حساس استفاده کنید.

اسکریپت نسخه‌های اجراشده، گزارش‌های جداگانه برای هر دفترچه و `results.json` را در
`$env:TEMP\aiab-nbval` می‌نویسد و با تعداد شکست‌ها خارج می‌شود.

شکست‌های گذرا (محدودیت نرخ HTTP 429 در اشتراک مشترک، گاهی اختلال در
`AzureCliCredential` توکن یا پایان مهلت زمانی) به‌طور خودکار دوباره تلاش می‌شوند
(`-Retries`؛ پیش‌فرض 2 بار، با `-RetryDelaySeconds` وقفهٔ افزایشی؛ پیش‌فرض 20). اگر یک
استقرار مدل مرتباً با خطای 429 مواجه می‌شود، سهمیهٔ GlobalStandard
TPM اشتراک (`az cognitiveservices usage list -l <region>`) را بررسی کنید — افزایش ظرفیت یک
استقرار *به‌تنهایی کمکی نمی‌کند، اگر سهمیهٔ* اشتراک تمام شده باشد.

## تفسیر نتایج
- `PASS` — دفترچه از ابتدا تا انتها بدون خطای سلول اجرا شد.
- `FAIL` — نخستین `*Error` / `*Exception` خط نمایش داده می‌شود؛ برای دیدن
  `log_*.txt` ردپای کامل پشته، فایل متناظر را در پوشهٔ خروجی باز کنید.
- شکست هر دفترچه به `-Timeout` (ازای هر سلول محدود می‌شود)؛ بنابراین اگر یک سلول
  حلقهٔ انسانی متوقف شود، نتیجه به‌شکل `StdinNotImplementedError` نمایش داده می‌شود، نه اینکه اجرا معطل بماند.

## درس‌هایی که به منابع بیشتری نیاز دارند (انتظار می‌رود بدون آن‌ها شکست بخورند)
| درس | نیازمندی اضافی |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`، کلید) — مسیر جایگزین درون‌حافظه‌ای دارد |
| 11 MCP / GitHub | سرور GitHub MCP به‌علاوه PAT |
| 13 memory (cognee) | `cognee` که با یک ارائه‌دهندهٔ مدل پیکربندی شده باشد |
| 15 browser-use | مرورگرهای Playwright نصب‌شده (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | زمان اجرای Foundry Local به‌علاوه یک مدل Qwen دانلودشده (روی دستگاه، بدون ابر) |
| `*-dotnet-*` دفترچه‌ها | هستهٔ .NET Interactive (به‌طور پیش‌فرض مستثناست؛ از `-IncludeDotnet`) |

## گزارش‌دهی
خلاصه را به‌شکل جدول PASS/و FAIL، گروه‌بندی‌شده برحسب درس، ارائه کنید. پس‌رفت‌های واقعی را جدا کنید
(خطاهای/کد و پیکربندی که باید رفع شوند) از کمبودهای محیطی (نبود Search/Foundry Local/PAT),
و برای هر شکست واقعی، `log_*.txt` مورد ناموفق را ذکر کنید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->