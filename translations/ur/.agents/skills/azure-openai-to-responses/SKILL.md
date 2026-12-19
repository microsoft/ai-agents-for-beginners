---
name: azure-openai-to-responses
license: MIT
---
# Azure OpenAI Chat Completions سے Responses API پر Python ایپس منتقل کریں

> **مستند رہنمائی — بالکل اسی پر عمل کریں**
>
> یہ اسکل Azure OpenAI Chat Completions استعمال کرنے والے Python کوڈ بیسز کو
> متحدہ Responses API پر منتقل کرتی ہے۔ ان ہدایات پر بعینہٖ عمل کریں۔
> پیرامیٹرز کی میپنگ خود سے نہ کریں اور API کی نئی شکلیں نہ گھڑیں۔

---

## فعال ہونے کی وجوہات

اس اسکل کو اس وقت فعال کریں جب صارف یہ چاہے:
- Python ایپ کو Azure OpenAI Chat Completions سے Responses API پر منتقل کرنا
- Azure OpenAI کے ساتھ تازہ ترین API شکل استعمال کرنے کے لیے Python OpenAI SDK کو اپ گریڈ کرنا
- Azure پر Responses کی ضرورت رکھنے والے GPT-5 یا اس سے نئے ماڈلز کے لیے Python کوڈ تیار کرنا
- سے منتقلی `AzureOpenAI`/`AsyncAzureOpenAI` معیاری `OpenAI`/`AsyncOpenAI` v1 endpoint والے کلائنٹ پر
- سے متعلق فرسودگی کی تنبیہات درست کرنا `AzureOpenAI` کنسٹرکٹرز یا `api_version`

---

## ⚠️ ماڈل کی مطابقت — پہلے جانچیں

> **منتقلی سے پہلے تصدیق کریں کہ آپ کی Azure OpenAI deployment، Responses API کو سپورٹ کرتی ہے.**

### 1. اپنی deployment کا فوری ٹیسٹ کریں (تیز ترین)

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

> **نوٹ**: `max_output_tokens` کی کم از کم قدر **16** ہے۔ Azure OpenAI پر 16 سے کم قدریں 400 کی خرابی دیتی ہیں۔ فوری ٹیسٹ کے لیے 50+ استعمال کریں۔

اگر اس سے 404 موصول ہو، تو deployment کا ماڈل ابھی Responses کو سپورٹ نہیں کرتا — نیچے حوالہ دیکھیں یا معاون ماڈل کے ساتھ دوبارہ تعینات کریں۔

### 2. اپنے علاقے میں دستیاب ماڈلز دیکھیں (تجویز کردہ)

اپنے مخصوص علاقے میں Responses API کی معاونت کے ساتھ دستیاب ماڈلز دیکھنے کے لیے بلٹ اِن ماڈل مطابقت ٹول چلائیں:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

یہ Azure ARM سے براہِ راست استفسار کرتا ہے اور مطابقت کی میٹرکس دکھاتا ہے — کون سے ماڈلز Responses، structured output، tools وغیرہ کو سپورٹ کرتے ہیں۔ نتائج محدود کرنے کے لیے `--filter gpt-5.1,gpt-5.2` استعمال کریں یا `--json` اسکرپٹنگ کے لیے استعمال کریں۔

### 3. ماڈل معاونت کا مکمل حوالہ

- **براہِ راست استفسار**: `python migrate.py models` (اوپر دیکھیں — علاقے کے لحاظ سے مخصوص، ہمیشہ تازہ ترین)
- **دستیابی دیکھیں**: [ماڈلز کا خلاصہ جدول اور علاقے کے لحاظ سے دستیابی](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **فوری آغاز اور رہنمائی**: **https://aka.ms/openai/start**

### ⚠️ پرانے ماڈلز کی حدود

> **انتباہ**: پرانے ماڈلز (یعنی وہ جو `gpt-4.1`) سے پہلے کے ہیں، ممکن ہے Responses API کی تمام خصوصیات کو مکمل طور پر سپورٹ نہ کریں۔
>
> پرانے ماڈلز کی معلوم حدود:
> - **`reasoning` پیرامیٹر**: بہت سے غیر reasoning ماڈلز میں معاونت یافتہ نہیں۔ صرف اسی صورت میں منتقل کریں `reasoning` جب یہ اصل کوڈ میں پہلے سے موجود ہو۔
> - **`seed` پیرامیٹر**: Responses API میں بالکل معاونت یافتہ نہیں — تمام درخواستوں سے ہٹا دیں۔
> - **کے ذریعے structured output `text.format`**: پرانے ماڈلز شاید `strict: true` JSON schemas کو قابلِ اعتماد طور پر نافذ نہ کریں۔
> - **ٹول آرکیسٹریشن**: GPT-5+ اندرونی reasoning کے حصے کے طور پر ٹول کالز کی آرکیسٹریشن کرتا ہے۔ Responses پر پرانے ماڈلز پھر بھی کام کرتے ہیں، مگر اس گہری یکجائی کے بغیر۔
> - **Temperature کی پابندیاں**: پر منتقلی کے وقت `gpt-5`، temperature کو شامل نہیں کرنا چاہیے یا اسے `1`پر سیٹ کرنا چاہیے۔ پرانے ماڈلز پر ایسی کوئی پابندی نہیں۔

### O-series reasoning ماڈلز (o1، o3-mini، o3، o4-mini)

O-series ماڈلز پر پیرامیٹرز کی مخصوص پابندیاں ہیں۔ O-series ماڈلز کو ہدف بنانے والی ایپس منتقل کرتے وقت:

- **`temperature`**: یہ لازماً `1` (ہونا چاہیے یا اسے شامل نہ کریں)۔ O-series ماڈلز دوسری قدریں قبول نہیں کرتے۔
- **`max_completion_tokens` → `max_output_tokens`**: Azure کے مخصوص `max_completion_tokens` استعمال کرنے والی ایپس کو `max_output_tokens`پر منتقل ہونا چاہیے۔ بڑی قدریں سیٹ کریں (4096+) کیونکہ reasoning tokens بھی حد میں شمار ہوتے ہیں۔
- **`reasoning_effort`**: اگر ایپ `reasoning_effort` (low/medium/high)استعمال کرتی ہے تو اسے برقرار رکھیں — Responses API، O-series ماڈلز کے لیے اس پیرامیٹر کو سپورٹ کرتی ہے۔
- **Streaming کا رویہ**: O-series ماڈلز، متن کے delta ایونٹس جاری کرنے سے پہلے reasoning مکمل ہونے تک آؤٹ پٹ کو بفر کر سکتے ہیں۔ Streaming پھر بھی کام کرتی ہے، لیکن پہلا `response.output_text.delta` GPT ماڈلز کے مقابلے میں زیادہ تاخیر سے آ سکتا ہے۔
- **`top_p`**: O-series پر معاونت یافتہ نہیں — موجود ہو تو ہٹا دیں۔
- **ٹولز کا استعمال**: O-series ماڈلز، Responses API کے ذریعے GPT ماڈلز کی طرح ٹولز کو سپورٹ کرتے ہیں، لیکن ٹول کالز کی آرکیسٹریشن کا معیار ماڈل کے لحاظ سے مختلف ہوتا ہے۔

**اقدام — ماڈل کے بارے میں پیشگی مشورہ**: اسکین کے مرحلے میں دیکھیں کہ ایپ کون سا ماڈل ہدف بنا رہی ہے (deployment کے نام، env vars، config)۔ اگر ماڈل `gpt-4.1` ((gpt-4.1+ نہیں))سے پرانا ہو، تو صارف کو پیشگی بتائیں:
- موجودہ ماڈل پر بنیادی متن، چیٹ، streaming اور tools کے لیے منتقلی کام کرے گی۔
- نئے ماڈلز (`gpt-5.1`, `gpt-5.2`) بہتر ٹول آرکیسٹریشن، structured output کا نفاذ، reasoning اور مختلف علاقوں میں دستیابی فراہم کرتے ہیں۔
- انہیں تیار ہونے پر اپنی deployment اپ گریڈ کرنے پر غور کرنا چاہیے — یہ منتقلی کی راہ میں رکاوٹ نہیں۔

ماڈل کے ورژن کی بنیاد پر منتقلی نہ روکیں اور نہ ہی انکار کریں۔ یہ مشورہ صرف معلوماتی ہے۔

### GitHub Models، Responses API کو سپورٹ نہیں کرتا

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) Responses API کو سپورٹ نہیں کرتا.**

اگر کوڈ بیس میں GitHub Models کا کوڈ راستہ موجود ہو (تلاش کریں `base_url` جو اس طرف اشارہ کرتا ہو `models.github.ai` یا `models.inference.ai.azure.com`), **اسے مکمل طور پر ہٹا دیں** منتقلی کے دوران۔ Responses API کے لیے Azure OpenAI، OpenAI، یا اس سے مطابقت رکھنے والا مقامی endpoint درکار ہے (مثلاً Responses کی معاونت والا Ollama).

اسکین کے دوران اقدام:
- GitHub Models کے کوڈ راستوں کو ہٹانے کے لیے نشان زد کریں۔

---

## فریم ورک کی منتقلی

بہت سی ایپس OpenAI کے اوپر اعلیٰ سطح کے فریم ورکس استعمال کرتی ہیں۔ انہیں منتقل کرتے وقت خود فریم ورک کی API بھی تبدیل ہوتی ہے — صرف بنیادی OpenAI کالز نہیں۔

### Microsoft Agent Framework (MAF)

**پہلے اپنا MAF ورژن دیکھیں** — منتقلی کا انحصار اس بات پر ہے کہ آپ MAF 1.0.0+ استعمال کر رہے ہیں یا 1.0.0 سے پہلے کا بیٹا/rc۔

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **پہلے ہی Responses API استعمال کرتا ہے** — منتقلی کی ضرورت نہیں۔ اگر کوڈ بیس پرانا استعمال کرتا ہے `OpenAIChatCompletionClient` (جو یہ استعمال کرتا ہے `chat.completions.create`)، تو اسے اس سے بدل دیں `OpenAIChatClient`.

| پہلے | بعد میں |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

اپنا ورژن چیک کرنے کے لیے: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF، 1.0.0 سے پہلے (بیٹا/rc ریلیزز)

MAF کے 1.0.0 سے پہلے کے ورژن میں، `OpenAIChatClient` Chat Completions استعمال کرتا تھا۔ اپ گریڈ کریں `agent-framework-openai>=1.0.0` جہاں `OpenAIChatClient` پہلے سے Responses API استعمال کرتا ہے۔

کسی اور تبدیلی کی ضرورت نہیں — `Agent` اور tools کی APIs وہی رہتی ہیں۔

### LangChain (`langchain-openai`)

شامل کریں `use_responses_api=True` میں `ChatOpenAI()`۔ نیز response تک رسائی کو اس سے اپ ڈیٹ کریں `.content` سے `.text`.

| پہلے | بعد میں |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

مکمل پہلے اور بعد کے/کوڈ کی مثالوں کے لیے دیکھیں [cheat-sheet.md](./references/cheat-sheet.md).

---

## فرنٹ اینڈ کی منتقلی سے متعلق رہنمائی

> **Responses API کا تعلق سرور سائیڈ سے ہے.** اپنا Python بیک اینڈ منتقل کریں؛ فرنٹ اینڈ کا HTTP معاہدہ جوں کا توں رہنا چاہیے، الا یہ کہ آپ کا بیک اینڈ صرف ایک باریک پاس تھرو ہو — ایسی صورت میں ترجمے کی ایک تہہ ختم کرنے کے لیے Responses کی درخواست کی شکل اپنانے پر غور کریں۔ اگر فرنٹ اینڈ کلائنٹ سائیڈ کلید کے ساتھ براہِ راست OpenAI کو کال کرتا ہے، تو پہلے ان کالز کو بیک اینڈ پر منتقل کریں۔

### `@microsoft/ai-chat-protocol` فرسودگی

یہ `@microsoft/ai-chat-protocol` npm پیکیج فرسودہ ہے اور اسے اس سے بدلنا چاہیے [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)۔ اگر فرنٹ اینڈ میں یہ ملے تو:

1. CDN script tag کو بدلیں:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. ہٹا دیں `AIChatProtocolClient` کی تشکیل (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. کو اس سے بدلیں `client.getStreamedCompletion(messages)` براہِ راست `fetch()` بیک اینڈ کے streaming endpoint پر کال۔
4. کو بدلیں `for await (const response of result)` سے `for await (const chunk of readNDJSONStream(response.body))`.
5. پراپرٹی تک رسائی کو اس سے اپ ڈیٹ کریں `response.delta.content` / `response.error` سے `chunk.delta.content` / `chunk.error`.

---

## مقاصد

- Azure OpenAI کے خلاف Chat Completions یا پرانے Completions استعمال کرنے والی Python کی تمام کال سائٹس کی فہرست بنائیں۔
- Python کوڈ بیس کے لیے منتقلی کا منصوبہ اور ترتیب تجویز کریں۔
- Responses API پر منتقل ہونے کے لیے محفوظ اور کم سے کم تبدیلیاں لاگو کریں۔
- کال کرنے والوں کو Responses کے آؤٹ پٹ اسکیما کے مطابق اپ ڈیٹ کریں؛ بیک ورڈ کمپیٹیبلٹی کے لیے کوئی wrapper نہیں۔
- ٹیسٹ چلائیں/اور lint چلائیں؛ منتقلی سے پیدا ہونے والی معمولی خرابیاں درست کریں۔
- چھوٹے، نظرثانی کے قابل تبدیلیوں کے سیٹ تیار کریں اور آخر میں diffs کے ساتھ خلاصہ دیں (commit نہ کریں).

---

## حفاظتی حدود

- صرف git workspace کے اندر فائلوں میں تبدیلی کریں۔ اس سے باہر کبھی نہ لکھیں۔
- بیک ورڈ کمپیٹیبلٹی کے لیے shims برقرار نہ رکھیں؛ کوڈ کو نئی API شکل پر منتقل کریں۔
- حذف شدہ اجزا کے نشانی تبصرے/یا بیک اپ فائلیں باقی نہ چھوڑیں۔
- اگر پہلے streaming استعمال ہوتی تھی تو اس کا رویہ برقرار رکھیں؛ بصورتِ دیگر non-streaming استعمال کریں۔
- اگر منظوری کا موڈ فعال ہو تو کمانڈز یا نیٹ ورک کالز چلانے سے پہلے منظوری لیں۔
- یہ نہ چلائیں `git add`/`git commit`/`git push`؛ صرف working tree میں تبدیلیاں کریں۔

---

## مرحلہ 0: Azure OpenAI کلائنٹ کی منتقلی (شرطِ لازم)

اگر کوڈ بیس استعمال کرتا ہے `AzureOpenAI` یا `AsyncAzureOpenAI` کنسٹرکٹرز، تو پہلے معیاری `OpenAI` / `AsyncOpenAI` کنسٹرکٹرز پر منتقل کریں۔ Azure کے مخصوص کنسٹرکٹرز فرسودہ ہیں `openai>=1.108.1`.

### v1 API کا راستہ کیوں؟

نیا `/openai/v1` endpoint، معیاری `OpenAI()` کلائنٹ استعمال کرتا ہے، بجائے `AzureOpenAI()`کے؛ اسے کسی `api_version` پیرامیٹر کی ضرورت نہیں اور یہ OpenAI اور Azure OpenAI دونوں پر یکساں کام کرتا ہے۔ یہی کلائنٹ کوڈ مستقبل کے لیے بھی موزوں ہے — ورژن مینجمنٹ کی ضرورت نہیں۔

### اہم تبدیلیاں

| پہلے | بعد میں |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | مکمل طور پر ہٹا دیں |

### صفائی کی چیک لسٹ

- ہٹا دیں `api_version` کلائنٹ بناتے وقت سے دلیل۔
- ہٹا دیں `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` ماحولیاتی متغیرات کو `.env`، app settings اور Bicep/infra فائلوں سے۔
- کا نام بدلیں `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` میں `.env`، app settings، Bicep/infra اور ٹیسٹ fixtures میں (Azure Identity SDK کے معیاری طریقۂ کار کے مطابق).
- یقینی بنائیں کہ `openai>=1.108.1` میں `requirements.txt` یا `pyproject.toml`.

### ماحولیاتی متغیرات کی منتقلی

| پرانا env var | اقدام | نوٹس |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **ہٹا دیں** | v1 endpoint کے ساتھ `api_version` کی ضرورت نہیں |
| `AZURE_OPENAI_API_VERSION` | **ہٹا دیں** | اوپر جیسا ہی |
| `AZURE_OPENAI_CLIENT_ID` | **نام بدلیں** → `AZURE_CLIENT_ID` | کے لیے Azure Identity SDK کا معیاری طریقۂ کار `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **برقرار رکھیں** | اب بھی درکار ہے `base_url` بنانے کے لیے |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **برقرار رکھیں** | کے طور پر استعمال ہوتا ہے `model` param in `responses.create` |
| `AZURE_OPENAI_API_KEY` | **برقرار رکھیں** | کے طور پر استعمال ہوتا ہے `api_key` کلید پر مبنی تصدیق کے لیے |

کلائنٹ سیٹ اپ کے کوڈ کی مثالوں کے لیے (sync، async، EntraID، API key، multi-tenant)دیکھیں [cheat-sheet.md](./references/cheat-sheet.md).

---

## مرحلہ 1: پرانی کال سائٹس کا پتا لگائیں

چلائیں [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) اسکرپٹ، تاکہ منتقلی کی ضرورت رکھنے والی تمام کال سائٹس مل جائیں:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

یا یہ تلاشیں دستی طور پر کریں — ہر نتیجہ منتقلی کا ہدف ہے:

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

### شناختی اصول (شناخت اور دوبارہ تحریر)

- **Chat Completions کلائنٹ**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure کلائنٹ کنسٹرکٹرز**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **ٹولز**: nested format میں موجود function-calling tool definitions کو (`{"type": "function", "function": {"name": ...}}`) Responses کے flat format میں تبدیل کریں (`{"type": "function", "name": ...}`)؛ استعمال کریں `tool_choice`؛ اور tool کے نتائج کو بطور `{"type": "function_call_output", "call_id": ..., "output": ...}` items واپس کریں (نہ `{"role": "tool", ...}`).
- **ٹول کے راؤنڈ ٹرپس**: جب ماڈل فنکشن کالز واپس کرے تو شامل کریں `response.output` گفتگو میں items (دستی `{"role": "assistant", "tool_calls": [...]}` dict)، پھر شامل کریں `function_call_output` ہر نتیجے کے لیے items۔
- **Few-shot ٹول کی مثالیں**: اگر گفتگو میں ہارڈ کوڈ کی گئی ٹول کال کی مثالیں ہوں، تو انہیں تبدیل کریں `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` items۔ IDs کا آغاز لازماً اس سے ہونا چاہیے `fc_`.
- **`pydantic_function_tool()`**: یہ ہیلپر اب بھی پرانا نیسٹڈ فارمیٹ بناتا ہے اور **مطابقت نہیں رکھتا** کے ساتھ `responses.create()`۔ دستی ٹول تعریفوں یا flattening wrapper سے تبدیل کریں۔
- **متعدد ٹرن**: ایپ میں گفتگو کی ہسٹری برقرار رکھیں؛ پچھلے ٹرنز فراہم کریں `input` items کے ذریعے۔
- **فارمیٹنگ**: Chat کے اعلیٰ سطحی `response_format` کو تبدیل کریں `text.format` Responses میں۔ معیاری ساخت: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **مواد کے items**: Chat کو تبدیل کریں `content[].type: "text"` Responses سے `content[].type: "input_text"` صارف کے/اور system ٹرنز کے لیے۔
- **تصویری مواد کے items**: Chat کو تبدیل کریں `content[].type: "image_url"` Responses سے `content[].type: "input_image"`۔ `image_url` فیلڈ ایک نیسٹڈ آبجیکٹ سے بدل کر `{"url": "..."}` ایک سادہ سٹرنگ ہو جاتا ہے۔ پہلے اور/بعد کی مثالوں کے لیے چیٹ شیٹ دیکھیں۔
- **Reasoning کی کوشش**: **صرف اسی صورت منتقل کریں `reasoning` جب یہ پہلے سے اصل کوڈ میں موجود ہو**.
- **مواد کے فلٹر کی خرابیوں کا ہینڈلنگ**: خرابی کے باڈی کی ساخت تبدیل ہو گئی ہے۔ Chat Completions میں `error.body["innererror"]["content_filter_result"]` (واحد)استعمال ہوتا تھا؛ Responses API میں `error.body["content_filters"][0]["content_filter_results"]` (جمع، ایک array کے اندر)۔ وہ کوڈ جو رسائی حاصل کرتا ہے `innererror` خرابی دے گا `KeyError`۔ نیا پاتھ استعمال کرنے کے لیے اسے دوبارہ لکھیں۔
- **براہِ راست HTTP کالز**: اگر ایپ براہِ راست Azure OpenAI REST API کو کال کرتی ہے (کے ذریعے `requests`, `httpx`وغیرہ) استعمال کرتے ہوئے `/openai/deployments/{name}/chat/completions?api-version=...`، اسے دوبارہ لکھیں `/openai/v1/responses`۔ درخواست کی باڈی تبدیل ہوتی ہے: `messages` → `input`، شامل کریں `max_output_tokens` اور `store: false`، ہٹائیں `api-version` کوئری پیرامیٹر۔ جواب کی باڈی تبدیل ہوتی ہے: `choices[0].message.content` → `output[0].content[0].text` (نوٹ: `output_text` ایک SDK کی سہولت والی پراپرٹی ہے، جو خام REST JSON میں موجود نہیں ہوتی).

---

## مرحلہ 2: مائیگریشن لاگو کریں

### مائیگریشن کے نوٹس (Chat Completions → Responses)

- **مائیگریشن کیوں کریں**: Responses متن، ٹولز اور اسٹریمنگ کے لیے متحدہ API ہے؛ Chat Completions پرانا ہے۔ GPT-5 کے ساتھ بہترین کارکردگی کے لیے Responses ضروری ہے۔
- **HTTP**: Azure endpoint تبدیل ہو کر یہ ہو جاتا ہے `/openai/deployments/{name}/chat/completions` سے `/openai/v1/responses`.
- **فیلڈز**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` برقرار رہتا ہے۔
- **فارمیٹنگ**: `response_format` → `text.format` مناسب آبجیکٹ کے ساتھ۔
- **مواد کے items**: Chat کو تبدیل کریں `content[].type: "text"` Responses سے `content[].type: "input_text"` system اور/user ٹرنز کے لیے۔
- **تصویری مواد کے items**: Chat کو تبدیل کریں `content[].type: "image_url"` Responses سے `content[].type: "input_image"`۔ فلیٹن کریں `image_url` فیلڈ کو `{"image_url": {"url": "..."}}` سے `{"image_url": "..."}` (ایک سادہ سٹرنگ میں — یا تو HTTPS URL یا `data:image/...;base64,...` data URI).

### پیرامیٹر میپنگ کا حوالہ

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (items کی array) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (آبجیکٹ) |
| `temperature` | `temperature` (غیر تبدیل شدہ) |
| `stop` | `stop` (غیر تبدیل شدہ) |
| `frequency_penalty` | `frequency_penalty` (غیر تبدیل شدہ) |
| `presence_penalty` | `presence_penalty` (غیر تبدیل شدہ) |
| `tools` / فنکشن کالنگ | `tools` (غیر تبدیل شدہ) |
| `seed` | **ہٹائیں** (معاونت یافتہ نہیں) |
| `store` | `store` (پر سیٹ کریں `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (سادہ سٹرنگ) |

مکمل پہلے اور/بعد کے کوڈ کی مثالوں کے لیے دیکھیں [cheat-sheet.md](./references/cheat-sheet.md).

ٹیسٹ انفراسٹرکچر کی مائیگریشن کے لیے (mocks، snapshots، assertions)دیکھیں [test-migration.md](./references/test-migration.md).

خرابیوں اور ممکنہ مسائل کے حل کے لیے دیکھیں [troubleshooting.md](./references/troubleshooting.md).

---

## ڈیٹا برقرار رکھنا اور اسٹیٹ

- سیٹ کریں `store: false` تمام Responses درخواستوں پر۔
- پچھلے message IDs یا سرور پر محفوظ سیاق و سباق پر انحصار نہ کریں؛ اسٹیٹ کلائنٹ کے زیرِ انتظام رکھیں اور میٹاڈیٹا کم سے کم رکھیں۔

---

## قبولیت کے معیار

### کوڈ کی سطح کے تقاضے (سبھی پورے ہونے چاہییں)

- [ ] کے لیے کوئی میچ نہ ہو `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` منتقل شدہ فائلوں میں۔
- [ ] کے لیے کوئی میچ نہ ہو `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — تمام constructors یہ استعمال کریں `OpenAI`/`AsyncOpenAI` v1 endpoint کے ساتھ۔
- [ ] کے لیے کوئی میچ نہ ہو `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models کے کوڈ پاتھ ہٹا دیے گئے ہوں۔
- [ ] کے لیے کوئی میچ نہ ہو `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ کا کوڈ یہ استعمال کرے `OpenAIChatClient` (جو Responses API استعمال کرتا ہے)۔ 1.0.0 سے پہلے کے ورژن میں، اپ گریڈ کریں `agent-framework-openai>=1.0.0`.
- [ ] تمام `ChatOpenAI(...)` کالز میں شامل ہو `use_responses_api=True`.
- [ ] کے لیے کوئی میچ نہ ہو `rg "choices\[0\]"` — تمام جوابی رسائی یہ استعمال کرے `resp.output_text` یا Responses کا آؤٹ پٹ اسکیمہ۔
- [ ] کوئی `response_format` اعلیٰ سطح پر نہیں؛ تمام ساختہ آؤٹ پٹ یہ استعمال کرے `text={"format": {...}}`.
- [ ] `openai>=1.108.1` اور `azure-identity` میں `requirements.txt` یا `pyproject.toml`؛ dependencies دوبارہ انسٹال ہوں۔
- [ ] `store=False` ہر `responses.create` کال پر سیٹ ہو۔
- [ ] کوئی `api_version` کلائنٹ کی تشکیل میں نہیں؛ `AZURE_OPENAI_API_VERSION` env فائلوں اور infra سے ہٹا دیا گیا ہو۔

### ٹیسٹ انفراسٹرکچر کے تقاضے (سبھی پورے ہونے چاہییں)

- [ ] کے لیے کوئی میچ نہ ہو `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] کے لیے کوئی میچ نہ ہو `rg "_azure_ad_token_provider" tests/` — assertions کو جانچنے کے لیے اپ ڈیٹ کیا گیا ہو `isinstance(client, AsyncOpenAI)` یا `base_url`.
- [ ] کے لیے کوئی میچ نہ ہو `rg "prompt_filter_results|content_filter_results" tests/` — Azure سے مخصوص filter mocks ہٹا دیے گئے ہوں۔
- [ ] Mock fixtures میں یہ استعمال ہو `kwargs.get("input")` یہ نہیں `kwargs.get("messages")`.
- [ ] Snapshot / golden فائلیں Responses کی streaming شکل کے مطابق اپ ڈیٹ ہوں (کوئی `choices[0]`, `function_call`, `logprobs`وغیرہ).
- [ ] `pytest` تمام ٹیسٹ اپ ڈیٹس کے بعد صفر ناکامیوں کے ساتھ کامیاب ہو۔

### رویّے سے متعلق تقاضے (دستی طور پر یا test harness کے ذریعے تصدیق کریں)

- [ ] **بنیادی تکمیل**: غیر اسٹریمنگ `responses.create` غیر خالی واپس کرے `output_text`.
- [ ] **اسٹریم کی یکسانیت**: اگر اصل کوڈ میں اسٹریمنگ استعمال ہوتی تھی، تو منتقل شدہ کوڈ اسٹریمنگ کرے اور یہ فراہم کرے `response.output_text.delta` غیر خالی deltas والے ایونٹس۔
- [ ] **ساختہ آؤٹ پٹ**: اگر استعمال ہو رہا ہو `text.format` کے ساتھ `json_schema`, `json.loads(resp.output_text)` کامیاب ہو اور اسکیمے سے مطابقت رکھے۔
- [ ] **ٹول کال کا لوپ**: اگر ٹولز استعمال ہوں، تو ماڈل ٹول کالز جاری کرے، ایپ انہیں انجام دے، اور فالو اپ درخواست حتمی جواب واپس کرے `output_text` (کوئی لامتناہی لوپ نہیں).
- [ ] **Async کی یکسانیت**: اگر `AsyncAzureOpenAI` استعمال کیا گیا تھا، تو `AsyncOpenAI` کے ساتھ مساوی طور پر کام کرے `await`.
- [ ] **خرابی کی شرح**: کوئی نئی 400 یا/401/404 خرابیاں، مائیگریشن سے پہلے کی بنیادی سطح کے مقابلے میں۔

### قابلِ فراہمی نتائج

- خلاصے میں ترمیم شدہ فائلیں، پہلے اور/بعد میں legacy call sites کی تعداد، اور اگلے اقدامات شامل ہوں۔
- تبدیلیاں صرف ورکنگ ٹری میں ترامیم ہوں (کوئی commits نہیں).

---

## SDK ورژن کے تقاضے

| پیکیج | کم از کم ورژن |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | تازہ ترین (EntraID کی توثیق کے لیے) |

---

## حوالہ جات

- [چیٹ شیٹ — کوڈ کے تمام اقتباسات](./references/cheat-sheet.md)
- [ٹیسٹ مائیگریشن — mocks، snapshots، assertions](./references/test-migration.md)
- [مسائل کا حل — خرابیاں، خطرات کی جدول، ممکنہ مسائل](./references/troubleshooting.md)
- [detect_legacy.py — خودکار اسکینر](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Azure OpenAI Responses API دستاویزات](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API ورژن لائف سائیکل](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API کا حوالہ](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->