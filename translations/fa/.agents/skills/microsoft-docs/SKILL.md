---
name: microsoft-docs
---
# Microsoft Docs

مهارت پژوهش برای اکوسیستم فناوری مایکروسافت. learn.microsoft.com و مستنداتی را پوشش می‌دهد که خارج از آن قرار دارند (مخازن VS Code، GitHub، Aspire و Agent Framework).

---

## پیش‌فرض: Microsoft Learn MCP

از این ابزارها برای **همه‌چیز در learn.microsoft.com** — Azure، .NET، M365، Power Platform، Agent Framework، Semantic Kernel، Windows و موارد دیگر استفاده کنید. این ابزار اصلی برای اکثریت قریب‌به‌اتفاق پرس‌وجوهای مربوط به مستندات مایکروسافت است.

| ابزار | کاربرد |
|------|---------|
| `microsoft_docs_search` | جست‌وجو در learn.microsoft.com — مفاهیم، راهنماها، آموزش‌ها و پیکربندی |
| `microsoft_code_sample_search` | پیداکردن قطعه‌کدهای کاربردی از مستندات Learn. ارسال کنید `language` (`python`, `csharp`، و غیره) برای بهترین نتیجه |
| `microsoft_docs_fetch` | دریافت محتوای کامل صفحه از یک نشانی اینترنتی مشخص (وقتی گزیده‌های جست‌وجو کافی نیستند) |

از `microsoft_docs_fetch` پس از جست‌وجو استفاده کنید؛ وقتی به آموزش‌های کامل، همه گزینه‌های پیکربندی نیاز دارید یا گزیده‌های جست‌وجو ناقص‌اند.

---

## استثناها: چه زمانی از ابزارهای دیگر استفاده کنیم

دسته‌های زیر **خارج از** learn.microsoft.com قرار دارند. به‌جای آن از ابزار مشخص‌شده استفاده کنید.

### Aspire — استفاده از Aspire MCP Server (ترجیحی) یا Context7

مستندات Aspire در **aspire.dev**, قرار دارند، نه Learn. بهترین ابزار به نسخه Aspire CLI شما بستگی دارد:

**CLI 13.2+** (توصیه‌شده) — سرور Aspire MCP ابزارهای جست‌وجوی مستندات داخلی دارد:

| ابزار MCP | توضیح |
|----------|-------------|
| `list_docs` | فهرست‌کردن همه مستندات موجود در aspire.dev |
| `search_docs` | جست‌وجوی واژگانی وزن‌دار در محتوای aspire.dev |
| `get_doc` | بازیابی یک سند مشخص بر اساس نامک |

این موارد در Aspire CLI 13.2 ارائه می‌شوند ([درخواست ادغام #14028](https://github.com/microsoft/aspire/pull/14028)). برای به‌روزرسانی: `aspire update --self --channel daily`.

**CLI 13.1** — سرور MCP امکان جست‌وجوی یکپارچه‌سازی‌ها را فراهم می‌کند (`list_integrations`, `get_integration_docs`) اما **فاقد** جست‌وجوی مستندات است. به‌جای آن از Context7 استفاده کنید:

| شناسه کتابخانه | کاربرد |
|---|---|
| `/microsoft/aspire.dev` | اصلی — راهنماها، یکپارچه‌سازی‌ها، مرجع CLI و استقرار |
| `/microsoft/aspire` | کد منبع زمان اجرا — جزئیات داخلی API و پیاده‌سازی |
| `/communitytoolkit/aspire` | یکپارچه‌سازی‌های انجمن — Go، Java، Node.js، Ollama |

### VS Code — استفاده از Context7

مستندات VS Code در **code.visualstudio.com**, قرار دارند، نه Learn.

| شناسه کتابخانه | کاربرد |
|---|---|
| `/websites/code_visualstudio` | مستندات کاربری — تنظیمات، قابلیت‌ها، اشکال‌زدایی و توسعه از راه دور |
| `/websites/code_visualstudio_api` | API افزونه‌ها — webviews، TreeViews، فرمان‌ها و نقاط توسعه |

### GitHub — استفاده از Context7

مستندات GitHub در **docs.github.com** و **cli.github.com**.

| شناسه کتابخانه | کاربرد |
|---|---|
| `/websites/github_en` | Actions، API، مخازن، امنیت، مدیریت و Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) فرمان‌ها و پرچم‌ها |

### Agent Framework — استفاده از Learn MCP + Context7

آموزش‌های Agent Framework در learn.microsoft.com قرار دارند (از `microsoft_docs_search`)استفاده کنید، اما **مخزن GitHub** جزئیات سطح API دارد که اغلب از مستندات منتشرشده به‌روزتر است — به‌ویژه مرجع REST API مربوط به DevUI، گزینه‌های CLI و یکپارچه‌سازی .NET.

| شناسه کتابخانه | کاربرد |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | آموزش‌ها — راهنماهای DevUI، رهگیری و ارکستراسیون گردش‌کار |
| `/microsoft/agent-framework` | جزئیات API — نقاط پایانی REST مربوط به DevUI، پرچم‌های CLI، احراز هویت و .NET `AddDevUI`/`MapDevUI` |

**نکته DevUI:** برای راهنماهای چگونگی انجام کار، منبع وب‌سایت Learn را جست‌وجو کنید و سپس برای جزئیات سطح API سراغ منبع مخزن بروید (طرح‌واره‌های نقاط پایانی، پیکربندی پراکسی، توکن‌های احراز هویت).

---

## راه‌اندازی Context7

برای هر پرس‌وجوی Context7، ابتدا شناسه کتابخانه را resolve کنید (یک‌بار در هر نشست):

1. فراخوانی کنید `mcp_context7_resolve-library-id` با نام فناوری
2. فراخوانی کنید `mcp_context7_query-docs` با شناسه کتابخانه بازگشتی و یک پرس‌وجوی مشخص

---

## نوشتن پرس‌وجوهای مؤثر

مشخص باشید — نسخه، هدف و زبان را ذکر کنید:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

زمینه را هم ذکر کنید:
- **نسخه** در صورت لزوم (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **هدف کار** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **زبان** برای مستندات چندزبانه (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->