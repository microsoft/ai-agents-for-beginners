---
name: microsoft-docs
---
# Microsoft Docs

Microsoft ٹیکنالوجی ایکو سسٹم کے لیے تحقیقی مہارت۔ learn.microsoft.com اور اس سے باہر موجود دستاویزات کا احاطہ کرتی ہے (VS Code، GitHub، Aspire، Agent Framework کے ریپوز).

---

## طے شدہ: Microsoft Learn MCP

ان ٹولز کو استعمال کریں **learn.microsoft.com پر موجود ہر چیز کے لیے** — Azure، .NET، M365، Power Platform، Agent Framework، Semantic Kernel، Windows، اور مزید۔ Microsoft دستاویزات سے متعلق زیادہ تر سوالات کے لیے یہی بنیادی ٹول ہے۔

| ٹول | مقصد |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.com پر تلاش کریں — تصورات، گائیڈز، ٹیوٹوریلز، کنفیگریشن |
| `microsoft_code_sample_search` | Learn دستاویزات سے کام کرنے والے کوڈ کے نمونے تلاش کریں۔ بہترین نتائج کے لیے `language` (`python`, `csharp`، وغیرہ) شامل کریں |
| `microsoft_docs_fetch` | کسی مخصوص URL سے صفحے کا مکمل مواد حاصل کریں (جب تلاش کے اقتباسات کافی نہ ہوں) |

استعمال کریں `microsoft_docs_fetch` تلاش کے بعد، جب آپ کو مکمل ٹیوٹوریلز، کنفیگریشن کے تمام اختیارات درکار ہوں، یا تلاش کے اقتباسات نامکمل ہوں۔

---

## استثنا: دوسرے ٹولز کب استعمال کریں

درج ذیل زمرے **سے باہر** learn.microsoft.com پر موجود ہیں۔ اس کے بجائے مخصوص ٹول استعمال کریں۔

### Aspire — Aspire MCP Server استعمال کریں (ترجیحی) یا Context7

Aspire کی دستاویزات یہاں موجود ہیں: **aspire.dev**, Learn پر نہیں۔ بہترین ٹول کا انحصار آپ کے Aspire CLI ورژن پر ہے:

**CLI 13.2+** (تجویز کردہ) — Aspire MCP server میں دستاویزات تلاش کرنے کے بلٹ اِن ٹولز شامل ہیں:

| MCP ٹول | تفصیل |
|----------|-------------|
| `list_docs` | aspire.dev پر دستیاب تمام دستاویزات کی فہرست دکھاتا ہے |
| `search_docs` | aspire.dev کے مواد میں وزن دار لغوی تلاش |
| `get_doc` | سلگ کے ذریعے مخصوص دستاویز حاصل کرتا ہے |

یہ Aspire CLI 13.2 میں شامل ہیں ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). اپ ڈیٹ کرنے کے لیے: `aspire update --self --channel daily`.

**CLI 13.1** — MCP server انٹیگریشن تلاش فراہم کرتا ہے (`list_integrations`, `get_integration_docs`) لیکن **نہیں** دستاویزات کی تلاش۔ اس کے بجائے Context7 استعمال کریں:

| لائبریری ID | استعمال |
|---|---|
| `/microsoft/aspire.dev` | بنیادی — گائیڈز، انٹیگریشنز، CLI حوالہ، تعیناتی |
| `/microsoft/aspire` | رن ٹائم سورس — API کے اندرونی حصے، نفاذ کی تفصیلات |
| `/communitytoolkit/aspire` | کمیونٹی انٹیگریشنز — Go، Java، Node.js، Ollama |

### VS Code — Context7 استعمال کریں

VS Code کی دستاویزات یہاں موجود ہیں: **code.visualstudio.com**, Learn پر نہیں۔

| لائبریری ID | استعمال |
|---|---|
| `/websites/code_visualstudio` | صارف کی دستاویزات — ترتیبات، خصوصیات، ڈیبگنگ، ریموٹ ڈیولپمنٹ |
| `/websites/code_visualstudio_api` | ایکسٹینشن API — webviews، TreeViews، کمانڈز، تعاون کے مقامات |

### GitHub — Context7 استعمال کریں

GitHub کی دستاویزات یہاں موجود ہیں: **docs.github.com** اور **cli.github.com**.

| لائبریری ID | استعمال |
|---|---|
| `/websites/github_en` | Actions، API، ریپوز، سیکیورٹی، ایڈمن، Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) کمانڈز اور فلیگز |

### Agent Framework — Learn MCP + Context7 استعمال کریں

Agent Framework کے ٹیوٹوریلز learn.microsoft.com پر ہیں (استعمال کریں `microsoft_docs_search`)، لیکن **GitHub ریپو** میں API کی سطح کی ایسی تفصیلات موجود ہیں جو اکثر شائع شدہ دستاویزات سے زیادہ تازہ ہوتی ہیں—خصوصاً DevUI REST API کا حوالہ، CLI کے اختیارات، اور .NET انٹیگریشن۔

| لائبریری ID | استعمال |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | ٹیوٹوریلز — DevUI گائیڈز، ٹریسنگ، ورک فلو آرکیسٹریشن |
| `/microsoft/agent-framework` | API کی تفصیلات — DevUI REST اینڈپوائنٹس، CLI فلیگز، تصدیق، .NET `AddDevUI`/`MapDevUI` |

**DevUI ٹِپ:** طریقۂ کار کی گائیڈز کے لیے Learn ویب سائٹ کا سورس، پھر API کی سطح کی مخصوص تفصیلات کے لیے ریپو سورس تلاش کریں (اینڈپوائنٹ اسکیمے، پراکسی کنفیگ، تصدیقی ٹوکن).

---

## Context7 کی ترتیب

Context7 کے کسی بھی سوال کے لیے، پہلے لائبریری ID حاصل کریں (ہر سیشن میں ایک بار):

1. کال کریں `mcp_context7_resolve-library-id` ٹیکنالوجی کے نام کے ساتھ
2. کال کریں `mcp_context7_query-docs` واپس ملنے والی لائبریری ID اور مخصوص سوال کے ساتھ

---

## مؤثر سوالات لکھنا

واضح رہیں — ورژن، مقصد، اور زبان شامل کریں:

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

سیاق و سباق شامل کریں:
- **ورژن** جہاں متعلقہ ہو (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **کام کا مقصد** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **زبان** کثیراللسانی دستاویزات کے لیے (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->