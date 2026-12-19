---
name: azure-openai-to-responses
license: MIT
---
# انتقال برنامه‌های Python از Azure OpenAI Chat Completions به Responses API

> **دستورالعمل‌های معتبر — دقیقاً رعایت کنید**
>
> این مهارت، کدبیس‌های Python را که از Azure OpenAI Chat Completions استفاده می‌کنند
> به Responses API یکپارچه منتقل می‌کند. این دستورالعمل‌ها را دقیق دنبال کنید.
> در نگاشت پارامترها بداهه‌پردازی نکنید و شکل‌های API را از خودتان نسازید.

---

## موارد فعال‌سازی

این مهارت را زمانی فعال کنید که کاربر بخواهد:
- یک برنامه Python را از Azure OpenAI Chat Completions به Responses API منتقل کند
- استفاده از OpenAI SDK در Python را برای کار با Azure OpenAI به جدیدترین شکل API ارتقا دهد
- کد Python را برای مدل‌های GPT-5 یا جدیدتر که در Azure به Responses نیاز دارند آماده کند
- تغییر از `AzureOpenAI`/`AsyncAzureOpenAI` به کلاینت استاندارد `OpenAI`/`AsyncOpenAI` با نقطه پایانی v1
- هشدارهای منسوخ‌شدن مربوط به سازنده‌های `AzureOpenAI` یا سازنده‌های `api_version`

---

## ⚠️ سازگاری مدل — ابتدا بررسی کنید

> **پیش از انتقال، بررسی کنید که استقرار Azure OpenAI شما از Responses API پشتیبانی می‌کند.**

### ۱. استقرار خود را به‌سرعت آزمایش کنید (سریع‌ترین روش)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> **توجه**: `max_output_tokens` دارای حداقل مقدار **۱۶ است** در Azure OpenAI. مقادیر کمتر از ۱۶ خطای 400 برمی‌گردانند. برای آزمایش سریع از ۵۰ یا بیشتر استفاده کنید.

اگر این درخواست خطای 404 برگرداند، مدل استقرار از Responses پشتیبانی نمی‌کند؛ مرجع زیر را بررسی کنید یا با مدلی پشتیبانی‌شده دوباره استقرار دهید.

### ۲. مدل‌های موجود در منطقه خود را بررسی کنید (توصیه‌شده)

ابزار داخلی سازگاری مدل را اجرا کنید تا ببینید در منطقه خاص شما چه مدل‌هایی با پشتیبانی از Responses API در دسترس هستند:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

این ابزار Azure ARM را به‌صورت زنده بررسی می‌کند و ماتریس سازگاری را نشان می‌دهد — از جمله اینکه کدام مدل‌ها از Responses، خروجی ساختاریافته، ابزارها و موارد دیگر پشتیبانی می‌کنند. برای محدود کردن نتایج از `--filter gpt-5.1,gpt-5.2` استفاده کنید یا برای اسکریپت‌نویسی از `--json` استفاده کنید.

### ۳. مرجع کامل پشتیبانی مدل‌ها

- **پرس‌وجوی زنده**: `python migrate.py models` (به بالا مراجعه کنید — وابسته به منطقه و همواره به‌روز)
- **مشاهده دسترس‌پذیری**: [جدول خلاصه مدل‌ها و دسترس‌پذیری در مناطق](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **راهنمای شروع سریع و راهنمایی**: **https://aka.ms/openai/start**

### ⚠️ محدودیت‌های مدل‌های قدیمی‌تر

> **هشدار**: مدل‌های قدیمی‌تر (مدل‌هایی که پیش از `gpt-4.1`) عرضه شده‌اند، ممکن است از همه قابلیت‌های Responses API به‌طور کامل پشتیبانی نکنند.
>
> محدودیت‌های شناخته‌شده در مدل‌های قدیمی‌تر:
> - **`reasoning` پارامتر**: در بسیاری از مدل‌های بدون استدلال پشتیبانی نمی‌شود. فقط در صورتی منتقل کنید که `reasoning` از قبل در کد اصلی وجود داشته باشد.
> - **`seed` پارامتر**: اصلاً در Responses API پشتیبانی نمی‌شود — آن را از همه درخواست‌ها حذف کنید.
> - **خروجی ساختاریافته از طریق `text.format`**: مدل‌های قدیمی‌تر ممکن است `strict: true` را به‌طور قابل‌اعتماد اعمال نکنند.
> - **هماهنگ‌سازی ابزارها**: مدل‌های GPT-5 به بالا، فراخوانی ابزارها را به‌عنوان بخشی از استدلال داخلی هماهنگ می‌کنند. مدل‌های قدیمی‌تر در Responses همچنان کار می‌کنند، اما این یکپارچگی عمیق را ندارند.
> - **محدودیت‌های temperature**: هنگام انتقال به `gpt-5`، باید temperature حذف شود یا روی `1`تنظیم شود. مدل‌های قدیمی‌تر چنین محدودیتی ندارند.

### مدل‌های استدلالی سری O (o1، o3-mini، o3، o4-mini)

مدل‌های سری O محدودیت‌های پارامتری ویژه‌ای دارند. هنگام انتقال برنامه‌هایی که از مدل‌های سری O استفاده می‌کنند:

- **`temperature`**: باید `1` (باشد یا حذف شود). مدل‌های سری O مقادیر دیگری را نمی‌پذیرند.
- **`max_completion_tokens` → `max_output_tokens`**: برنامه‌هایی که از مورد ویژه Azure `max_completion_tokens` استفاده می‌کنند، باید به `max_output_tokens`تغییر کنند. مقادیر بالا را تنظیم کنید (4096+) زیرا توکن‌های استدلال نیز جزو این محدودیت به‌شمار می‌آیند.
- **`reasoning_effort`**: اگر برنامه از `reasoning_effort` (کم/متوسط/زیاد)استفاده می‌کند، آن را حفظ کنید — Responses API از این پارامتر برای مدل‌های سری O پشتیبانی می‌کند.
- **رفتار جریانی**: مدل‌های سری O ممکن است تا پایان استدلال، خروجی را بافر کنند و سپس رویدادهای متنی delta را ارسال کنند. جریان‌دهی همچنان کار می‌کند، اما نخستین `response.output_text.delta` ممکن است با تأخیری بیشتر از مدل‌های GPT برسد.
- **`top_p`**: در مدل‌های سری O پشتیبانی نمی‌شود — اگر وجود دارد، حذفش کنید.
- **استفاده از ابزارها**: مدل‌های سری O مانند مدل‌های GPT از ابزارها از طریق Responses API پشتیبانی می‌کنند، اما کیفیت هماهنگ‌سازی فراخوانی ابزارها بسته به مدل متفاوت است.

**اقدام — توصیه پیش‌دستانه درباره مدل**: در مرحله بررسی، مدل مورد استفاده برنامه را بررسی کنید (نام استقرارها، متغیرهای محیطی، پیکربندی). اگر مدل قدیمی‌تر از `gpt-4.1` (یعنی gpt-4.1 یا جدیدتر نیست)، پیش‌دستانه به کاربر بگویید:
- انتقال برای متن پایه، گفت‌وگو، جریان‌دهی و ابزارها روی مدل فعلی آن‌ها کار خواهد کرد.
- مدل‌های جدیدتر (`gpt-5.1`, `gpt-5.2`) هماهنگ‌سازی بهتر ابزارها، اعمال مطمئن‌تر خروجی ساختاریافته، استدلال و دسترس‌پذیری در مناطق مختلف را ارائه می‌دهند.
- وقتی آماده بودند، بهتر است ارتقای استقرار خود را بررسی کنند — این کار مانع انتقال نیست.

بر اساس نسخه مدل، انتقال را متوقف نکنید یا از آن سر باز نزنید. این توصیه صرفاً جهت اطلاع است.

### GitHub Models از Responses API پشتیبانی نمی‌کند

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) از Responses API پشتیبانی نمی‌کند.**

اگر کدبیس مسیر کدی برای GitHub Models دارد (به دنبال `base_url` باشید که به `models.github.ai` یا `models.inference.ai.azure.com`), **اشاره می‌کند و آن را در جریان انتقال کاملاً حذف کنید** . Responses API به Azure OpenAI، OpenAI یا یک نقطه پایانی محلی سازگار نیاز دارد (برای مثال Ollama با پشتیبانی از Responses).

اقدام هنگام بررسی:
- هر مسیر کدی مربوط به GitHub Models را برای حذف علامت‌گذاری کنید.

---

## انتقال چارچوب‌ها

بسیاری از برنامه‌ها از چارچوب‌های سطح بالاتر مبتنی بر OpenAI استفاده می‌کنند. هنگام انتقال این برنامه‌ها، API خود چارچوب تغییر می‌کند — نه فقط فراخوانی‌های زیربنایی OpenAI.

### Microsoft Agent Framework (MAF)

**ابتدا نسخه MAF خود را بررسی کنید** — روند انتقال به این بستگی دارد که از MAF 1.0.0 یا بالاتر استفاده می‌کنید یا از نسخه بتای پیش از 1.0.0/یا rc.

#### MAF 1.0.0 یا بالاتر (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **هم‌اکنون از Responses API استفاده می‌کند** — نیازی به انتقال نیست. اگر کدبیس از نسخه قدیمی `OpenAIChatCompletionClient` (که از `chat.completions.create`)استفاده می‌کند، بهره می‌برد، آن را با `OpenAIChatClient`.

| پیش از | پس از |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

برای بررسی نسخه خود: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### نسخه‌های پیش از MAF 1.0.0 (بتا/و rc)

در نسخه‌های پیش از MAF 1.0.0، `OpenAIChatClient` از Chat Completions استفاده می‌کرد. به `agent-framework-openai>=1.0.0` ارتقا دهید؛ جایی که `OpenAIChatClient` به‌طور پیش‌فرض از Responses API استفاده می‌کند.

به تغییر دیگری نیاز نیست — `Agent` و APIهای ابزار بدون تغییر می‌مانند.

### LangChain (`langchain-openai`)

اضافه کنید `use_responses_api=True` به `ChatOpenAI()`. همچنین دسترسی به پاسخ را از `.content` به `.text`.

| پیش از | پس از |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

برای نمونه‌کدهای کامل پیش و/پس از تغییر، به [cheat-sheet.md مراجعه کنید](./references/cheat-sheet.md).

---

## راهنمای انتقال بخش فرانت‌اند

> **Responses API مربوط به سمت سرور است.** بک‌اند Python خود را منتقل کنید؛ قرارداد HTTP فرانت‌اند باید بدون تغییر بماند، مگر اینکه بک‌اند شما صرفاً یک مسیر عبور باشد — در این صورت، برای حذف لایه تبدیل، استفاده از شکل درخواست Responses را در نظر بگیرید. اگر فرانت‌اند مستقیماً و با کلید سمت کاربر OpenAI را فراخوانی می‌کند، ابتدا این فراخوانی‌ها را به بک‌اند منتقل کنید.

### `@microsoft/ai-chat-protocol` منسوخ‌شدن

بسته `@microsoft/ai-chat-protocol` npm منسوخ شده است و باید با [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)جایگزین شود. اگر در فرانت‌اند با آن روبه‌رو شدید:

1. برچسب اسکریپت CDN را جایگزین کنید:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
۲. نمونه‌سازی `AIChatProtocolClient` را حذف کنید (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. را جایگزین کنید `client.getStreamedCompletion(messages)` با یک فراخوانی مستقیم `fetch()` به نقطه پایانی جریان‌دهی بک‌اند.
4. را جایگزین کنید `for await (const response of result)` با `for await (const chunk of readNDJSONStream(response.body))`.
5. دسترسی به ویژگی را از `response.delta.content` / `response.error` به تغییر دهید `chunk.delta.content` / `chunk.error`.

---

## اهداف

- همه محل‌های فراخوانی Python را که در برابر Azure OpenAI از Chat Completions یا Completions قدیمی استفاده می‌کنند، فهرست کنید.
- طرح و ترتیب اجرای انتقال کدبیس Python را پیشنهاد دهید.
- تغییرات ایمن و حداقلی را برای استفاده از Responses API اعمال کنید.
- فراخواننده‌ها را برای مصرف طرح‌واره خروجی Responses به‌روزرسانی کنید؛ هیچ لایه سازگاری رو به عقب اضافه نکنید.
- آزمون‌ها را اجرا کنید/و lintها را بررسی کنید؛ شکست‌های جزئی ناشی از انتقال را برطرف کنید.
- مجموعه‌تغییرهای کوچک و قابل‌بازبینی آماده کنید و خلاصه نهایی را همراه با diffها ارائه دهید (تغییرات را commit نکنید).

---

## محدودیت‌ها

- فقط فایل‌های داخل فضای کاری git را تغییر دهید. هرگز بیرون از آن چیزی ننویسید.
- لایه‌های موقت سازگاری رو به عقب را حفظ نکنید؛ کد را به شکل API جدید منتقل کنید.
- یادداشت‌های انتقال/یا فایل‌های پشتیبان باقی نگذارید.
- اگر پیش‌تر از جریان‌دهی استفاده می‌شد، معنای آن را حفظ کنید؛ در غیر این صورت از حالت غیرجریانی استفاده کنید.
- اگر حالت تأیید فعال است، پیش از اجرای فرمان‌ها یا فراخوانی‌های شبکه تأیید بگیرید.
- اجرا نکنید `git add`/`git commit`/`git push`؛ فقط تغییرات درخت کاری را ایجاد کنید.

---

## گام ۰: انتقال کلاینت Azure OpenAI (پیش‌نیاز)

اگر کدبیس از سازنده‌های `AzureOpenAI` یا `AsyncAzureOpenAI` استفاده می‌کند، ابتدا آن‌ها را به سازنده‌های استاندارد `OpenAI` / `AsyncOpenAI` منتقل کنید. سازنده‌های مختص Azure در `openai>=1.108.1`.

### چرا مسیر API v1؟

نقطه پایانی جدید `/openai/v1` از کلاینت استاندارد `OpenAI()` به‌جای `AzureOpenAI()`استفاده می‌کند، به پارامتر `api_version` نیازی ندارد و در OpenAI و Azure OpenAI یکسان کار می‌کند. کد کلاینت یکسان، برای آینده هم آماده است — دیگر نیازی به مدیریت نسخه نیست.

### تغییرات کلیدی

| پیش از | پس از |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | کاملاً حذف شود |

### فهرست پاک‌سازی

- حذف کنید `api_version` آرگومان را از ساخت کلاینت حذف کنید.
- حذف کنید `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` متغیرهای محیطی را از `.env`، تنظیمات برنامه و/فایل‌های زیرساخت Bicep حذف کنید.
- تغییر نام دهید `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` در `.env`، تنظیمات برنامه، زیرساخت Bicep/و داده‌های آزمایشی (مطابق با قرارداد استاندارد Azure Identity SDK).
- مطمئن شوید `openai>=1.108.1` در `requirements.txt` یا `pyproject.toml`.

### انتقال متغیرهای محیطی

| متغیر محیطی قدیمی | اقدام | یادداشت‌ها |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **حذف کنید** | هیچ `api_version` نیازی به آن نیست؛ نقطه پایانی v1 استفاده می‌شود |
| `AZURE_OPENAI_API_VERSION` | **حذف کنید** | همانند مورد بالا |
| `AZURE_OPENAI_CLIENT_ID` | **تغییر نام دهید** → `AZURE_CLIENT_ID` | طبق قرارداد استاندارد Azure Identity SDK برای `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **حفظ کنید** | برای ساخت `base_url` همچنان لازم است |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **حفظ کنید** | به‌عنوان پارامتر `model` در `responses.create` |
| `AZURE_OPENAI_API_KEY` | **حفظ کنید** | به‌عنوان `api_key` برای احراز هویت مبتنی بر کلید استفاده می‌شود |

برای نمونه‌کدهای راه‌اندازی کلاینت (همگام، ناهمگام، EntraID، کلید API، چندمستاجری)، به [cheat-sheet.md مراجعه کنید](./references/cheat-sheet.md).

---

## گام ۱: شناسایی محل‌های فراخوانی قدیمی

اسکریپت [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) را اجرا کنید تا همه محل‌های فراخوانی نیازمند انتقال را پیدا کنید:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

یا این جست‌وجوها را دستی اجرا کنید — هر نتیجه‌ای هدفی برای انتقال است:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### قواعد ابتکاری (شناسایی و بازنویسی)

- **کلاینت Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **سازنده‌های کلاینت Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **ابزارها**: تعریف ابزارهای فراخوانی تابع را از قالب تو‌در‌تو (`{"type": "function", "function": {"name": ...}}`) به قالب تخت Responses تبدیل کنید (`{"type": "function", "name": ...}`)؛ از `tool_choice`استفاده کنید؛ نتایج ابزار را به‌صورت `{"type": "function_call_output", "call_id": ..., "output": ...}` موارد برگردانید (نه `{"role": "tool", ...}`).
- **رفت‌وبرگشت‌های ابزار**: وقتی مدل فراخوانی‌های تابع برمی‌گرداند، موارد `response.output` را به گفتگو اضافه کنید (نه یک `{"role": "assistant", "tool_calls": [...]}` دیکشنری)، سپس موارد `function_call_output` را برای هر نتیجه اضافه کنید.
- **نمونه‌های چندشاتِ ابزار**: اگر گفتگو شامل نمونه‌های فراخوانی ابزارِ ثابت است، آن‌ها را به موارد `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` تبدیل کنید. شناسه‌ها باید با `fc_`.
- **`pydantic_function_tool()`**: این دستیار همچنان قالب تو‌در‌توی قدیمی را تولید می‌کند و با **سازگار نیست** با `responses.create()`جایگزین کنید. از تعریف‌های دستی ابزار یا یک پوششِ تخت‌سازی استفاده کنید.
- **چندمرحله‌ای**: تاریخچهٔ گفتگو را در برنامه نگه دارید؛ نوبت‌های قبلی را از طریق موارد `input` ارسال کنید.
- **قالب‌بندی**: سطح بالای Chat را با `response_format` جایگزین کنید `text.format` در Responses. شکل استاندارد: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **موارد محتوا**: Chat را `content[].type: "text"` با Responses جایگزین کنید `content[].type: "input_text"` برای نوبت‌های کاربر یا/سیستم.
- **موارد محتوای تصویر**: Chat را `content[].type: "image_url"` با Responses جایگزین کنید `content[].type: "input_image"`. فیلد `image_url` از یک شیء تو‌در‌تو `{"url": "..."}` به یک رشتهٔ تخت تغییر می‌کند. برای نمونه‌های قبل و/بعد، برگهٔ تقلب را ببینید.
- **میزان تلاش استدلال**: **فقط زمانی منتقل کنید `reasoning` که از قبل در کد اصلی وجود داشته باشد**.
- **مدیریت خطای فیلتر محتوا**: ساختار بدنهٔ خطا تغییر کرده است. Chat Completions از `error.body["innererror"]["content_filter_result"]` (مفرد)استفاده می‌کرد؛ API پاسخ‌ها از `error.body["content_filters"][0]["content_filter_results"]` (جمع، درون یک آرایه)استفاده می‌کند. کدی که به `innererror` دسترسی پیدا کند، خطای `KeyError`ایجاد می‌کند. مسیر جدید را به‌کار ببرید.
- **فراخوانی‌های HTTP خام**: اگر برنامه مستقیماً API REST مربوط به Azure OpenAI را فراخوانی می‌کند (از طریق `requests`, `httpx`و غیره،) با استفاده از `/openai/deployments/{name}/chat/completions?api-version=...`، آن را به `/openai/v1/responses`بازنویسی کنید. بدنهٔ درخواست تغییر می‌کند: `messages` → `input`، اضافه کنید `max_output_tokens` و `store: false`، حذف کنید `api-version` پارامتر پرس‌وجو را. بدنهٔ پاسخ تغییر می‌کند: `choices[0].message.content` → `output[0].content[0].text` (توجه: `output_text` ویژگیِ تسهیل‌گر SDK است و در JSON خام REST وجود ندارد).

---

## مرحلهٔ ۲: اعمال مهاجرت

### یادداشت‌های مهاجرت (Chat Completions → Responses)

- **دلیل مهاجرت**: Responses API یکپارچه‌ای برای متن، ابزارها و جریان‌سازی است؛ Chat Completions قدیمی است. برای بهترین عملکرد با GPT-5، استفاده از Responses ضروری است.
- **HTTP**: نقطهٔ پایانی Azure از `/openai/deployments/{name}/chat/completions` به `/openai/v1/responses`.
- **تغییر می‌کند**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` بدون تغییر می‌ماند.
- **قالب‌بندی**: `response_format` → `text.format` با یک شیء مناسب.
- **موارد محتوا**: Chat را با `content[].type: "text"` Responses جایگزین کنید `content[].type: "input_text"` برای نوبت‌های سیستم و/کاربر.
- **موارد محتوای تصویر**: Chat را با `content[].type: "image_url"` Responses جایگزین کنید `content[].type: "input_image"`. فیلد `image_url` را از `{"image_url": {"url": "..."}}` به `{"image_url": "..."}` (یک رشتهٔ ساده تبدیل کنید؛ یعنی یک URL با HTTPS یا یک `data:image/...;base64,...` URI داده).

### مرجع نگاشت پارامترها

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (آرایه‌ای از موارد) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (شیء) |
| `temperature` | `temperature` (بدون تغییر) |
| `stop` | `stop` (بدون تغییر) |
| `frequency_penalty` | `frequency_penalty` (بدون تغییر) |
| `presence_penalty` | `presence_penalty` (بدون تغییر) |
| `tools` / فراخوانی تابع | `tools` (بدون تغییر) |
| `seed` | **حذف شود** (پشتیبانی نمی‌شود) |
| `store` | `store` (تنظیم‌شده روی `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (رشتهٔ تخت) |

برای نمونه‌کدهای کاملِ قبل و/بعد، به [cheat-sheet.md](./references/cheat-sheet.md).

برای مهاجرت زیرساخت آزمون (شبیه‌سازها، تصاویر لحظه‌ای، گزاره‌ها)، به [test-migration.md](./references/test-migration.md).

برای عیب‌یابی خطاها و نکات مهم، به [troubleshooting.md](./references/troubleshooting.md).

---

## نگهداشت داده و وضعیت

- تنظیم کنید `store: false` را در همهٔ درخواست‌های Responses.
- به شناسه‌های پیام قبلی یا زمینهٔ ذخیره‌شده در سرور اتکا نکنید؛ وضعیت را در سمت کلاینت مدیریت کنید و فراداده را به حداقل برسانید.

---

## معیارهای پذیرش

### دروازه‌های سطح کد (همه باید بگذرند)

- [ ] هیچ موردی از `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` در فایل‌های مهاجرت‌یافته یافت نشود.
- [ ] هیچ موردی از `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` یافت نشود — همهٔ سازنده‌ها از `OpenAI`/`AsyncOpenAI` با نقطهٔ پایانی v1 استفاده کنند.
- [ ] هیچ موردی از `rg "models\.github\.ai|models\.inference\.ai\.azure"` یافت نشود — مسیرهای کد GitHub Models حذف شده باشند.
- [ ] هیچ موردی از `rg "OpenAIChatCompletionClient"` یافت نشود — کد MAF نسخهٔ 1.0.0+ از `OpenAIChatClient` (استفاده کند که از Responses API بهره می‌برد). در نسخه‌های پیش از 1.0.0، به `agent-framework-openai>=1.0.0`.
- [ ] ارتقا دهید. همهٔ `ChatOpenAI(...)` فراخوانی‌ها باید شامل `use_responses_api=True`.
- [ ] هیچ موردی از `rg "choices\[0\]"` یافت نشود — دسترسی به پاسخ‌ها همگی از طریق `resp.output_text` یا طرح خروجی Responses انجام شود.
- [ ] هیچ `response_format` در سطح بالایی نباشد؛ همهٔ خروجی‌های ساخت‌یافته از `text={"format": {...}}`.
- [ ] `openai>=1.108.1` و `azure-identity` در `requirements.txt` یا `pyproject.toml`استفاده کنند؛ وابستگی‌ها دوباره نصب شوند.
- [ ] `store=False` در هر فراخوانی `responses.create` تنظیم شود.
- [ ] هیچ `api_version` در ساخت کلاینت وجود نداشته باشد؛ از فایل‌های محیط و زیرساخت `AZURE_OPENAI_API_VERSION` حذف شده باشد.

### دروازه‌های زیرساخت آزمون (همه باید بگذرند)

- [ ] هیچ موردی از `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] هیچ موردی از `rg "_azure_ad_token_provider" tests/` یافت نشود — گزاره‌ها برای بررسی `isinstance(client, AsyncOpenAI)` یا `base_url`.
- [ ] هیچ موردی از `rg "prompt_filter_results|content_filter_results" tests/` یافت نشود — شبیه‌سازهای فیلترِ ویژهٔ Azure حذف شده باشند.
- [ ] داده‌های ثابت شبیه‌ساز از `kwargs.get("input")` استفاده کنند، نه از `kwargs.get("messages")`.
- [ ] تصاویر لحظه‌ای / فایل‌های طلایی به شکل جریان‌سازی Responses به‌روزرسانی شده باشند (بدون `choices[0]`, `function_call`, `logprobs`و غیره.).
- [ ] `pytest` پس از همهٔ به‌روزرسانی‌های آزمون، بدون هیچ شکست‌آزمونی بگذرد.

### دروازه‌های رفتاری (به‌صورت دستی یا با ابزار اجرای آزمون بررسی کنید)

- [ ] **تکمیل پایه**: غیرجریانی `responses.create` خروجی غیرخالی برمی‌گرداند `output_text`.
- [ ] **هم‌ارزی جریان**: اگر کد اصلی از جریان‌سازی استفاده می‌کرد، کد مهاجرت‌یافته جریان‌سازی می‌کند و `response.output_text.delta` رویدادهایی با بخش‌های تغییریافتهٔ غیرخالی تولید می‌کند.
- [ ] **خروجی ساخت‌یافته**: اگر از `text.format` با `json_schema`, `json.loads(resp.output_text)` استفاده می‌شود، اجرا موفق است و با طرح مطابقت دارد.
- [ ] **حلقهٔ فراخوانی ابزار**: اگر از ابزارها استفاده شود، مدل فراخوانی ابزار صادر می‌کند، برنامه آن‌ها را اجرا می‌کند و درخواست پیگیری، پاسخ نهایی را برمی‌گرداند `output_text` (بدون حلقهٔ بی‌نهایت).
- [ ] **هم‌ارزی ناهمگام**: اگر `AsyncAzureOpenAI` استفاده می‌شد، `AsyncOpenAI` عملکردی معادل با `await`.
- [ ] **نرخ خطا**: هیچ خطای جدید ۴۰۰ یا/401/۴۰۴ در مقایسه با خط مبنای پیش از مهاجرت وجود نداشته باشد.

### موارد تحویلی

- خلاصه شامل فایل‌های ویرایش‌شده، شمارش پیش و/پس از محل‌های فراخوانی قدیمی و گام‌های بعدی باشد.
- تغییرات فقط ویرایش‌های درخت کاری هستند (بدون کامیت).

---

## الزامات نسخهٔ SDK

| بسته | حداقل نسخه |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | آخرین نسخه (برای احراز هویت EntraID) |

---

## منابع

- [برگهٔ تقلب — همهٔ قطعه‌کدها](./references/cheat-sheet.md)
- [مهاجرت آزمون — شبیه‌سازها، تصاویر لحظه‌ای، گزاره‌ها](./references/test-migration.md)
- [عیب‌یابی — خطاها، جدول ریسک، نکات مهم](./references/troubleshooting.md)
- [detect_legacy.py — اسکنر خودکار](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [کیت شروع Azure OpenAI](https://aka.ms/openai/start)
- [مستندات Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [چرخهٔ عمر نسخهٔ API مربوط به Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [مرجع OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->