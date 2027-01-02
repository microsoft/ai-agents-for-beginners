---
name: azure-openai-to-responses
license: MIT
---
# ترحيل تطبيقات Python من Azure OpenAI Chat Completions إلى Responses API

> **إرشادات معتمدة — اتبعها بدقة**
>
> ترحّل هذه المهارة قواعد شيفرة Python التي تستخدم Azure OpenAI Chat Completions
> إلى Responses API الموحدة. اتبع هذه التعليمات بدقة.
> لا ترتجل تعيينات المعلمات ولا تخترع أشكالًا لواجهات API.

---

## المحفزات

فعّل هذه المهارة عندما يريد المستخدم:
- ترحيل تطبيق Python من Azure OpenAI Chat Completions إلى Responses API
- ترقية استخدام Python لـ OpenAI SDK إلى أحدث شكل لواجهة API مع Azure OpenAI
- إعداد شيفرة Python لنماذج GPT-5 أو الأحدث التي تتطلب Responses على Azure
- الانتقال من `AzureOpenAI`/`AsyncAzureOpenAI` إلى العميل القياسي `OpenAI`/`AsyncOpenAI` مع نقطة النهاية v1
- إصلاح تحذيرات الإهمال المتعلقة بمُنشئات `AzureOpenAI` أو `api_version`

---

## ⚠️ توافق النماذج — تحقّق أولًا

> **قبل الترحيل، تحقّق من أن نشر Azure OpenAI يدعم Responses API.**

### 1. اختبر النشر سريعًا (الأسرع)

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

> **ملاحظة**: `max_output_tokens` له حد أدنى قدره **16** في Azure OpenAI. تُرجع القيم الأقل من 16 خطأ 400. استخدم 50 أو أكثر للاختبارات السريعة.

إذا أعاد هذا خطأ 404، فهذا يعني أن نموذج النشر لا يدعم Responses بعد — راجع المرجع أدناه أو أعد النشر باستخدام نموذج مدعوم.

### 2. تحقّق من النماذج المتاحة في منطقتك (موصى به)

شغّل أداة توافق النماذج المضمّنة لمعرفة ما هو متاح مع دعم Responses API في منطقتك تحديدًا:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

يستعلم هذا مباشرةً من Azure ARM ويعرض مصفوفة توافق — توضح النماذج التي تدعم Responses والمخرجات المنظّمة والأدوات وغيرها. استخدم `--filter gpt-5.1,gpt-5.2` لتضييق نطاق النتائج أو `--json` للبرمجة النصية.

### 3. المرجع الكامل لدعم النماذج

- **استعلام مباشر**: `python migrate.py models` (راجع أعلاه — خاص بالمنطقة ومحدّث دائمًا)
- **استعراض التوفّر**: [جدول ملخّص النماذج وتوفّرها حسب المنطقة](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **البدء السريع والإرشادات**: **https://aka.ms/openai/start**

### ⚠️ قيود النماذج الأقدم

> **تحذير**: قد لا تدعم النماذج الأقدم (أي تلك التي سبقت `gpt-4.1`) جميع ميزات Responses API دعمًا كاملًا.
>
> القيود المعروفة في النماذج الأقدم:
> - **`reasoning` المعلمة**: غير مدعومة في كثير من النماذج غير الاستدلالية. لا ترحّل `reasoning` إلا إذا كانت موجودة أصلًا في الشيفرة الأصلية.
> - **`seed` المعلمة**: غير مدعومة إطلاقًا في Responses API — أزلها من جميع الطلبات.
> - **المخرجات المنظّمة عبر `text.format`**: قد لا تفرض النماذج الأقدم `strict: true` مخططات JSON بشكل موثوق.
> - **تنسيق استدعاء الأدوات**: تنسّق GPT-5 وما بعدها استدعاءات الأدوات كجزء من الاستدلال الداخلي. تعمل النماذج الأقدم مع Responses أيضًا، لكنها تفتقر إلى هذا التكامل العميق.
> - **قيود درجة الحرارة**: عند الترحيل إلى `gpt-5`يجب حذف temperature أو ضبطها على `1`. لا تفرض النماذج الأقدم هذا القيد.

### نماذج الاستدلال من سلسلة O (o1 وo3-mini وo3 وo4-mini)

لنماذج سلسلة O قيود فريدة على المعلمات. عند ترحيل التطبيقات التي تستهدف نماذج سلسلة O:

- **`temperature`**: يجب أن تكون القيمة `1` (أو أن تُحذف). لا تقبل نماذج سلسلة O قيمًا أخرى.
- **`max_completion_tokens` → `max_output_tokens`**: يجب على التطبيقات التي تستخدم `max_completion_tokens` الخاصة بـ Azure الانتقال إلى `max_output_tokens`. اضبط القيم على مستويات مرتفعة (4096+) لأن رموز الاستدلال تُحتسب ضمن الحد.
- **`reasoning_effort`**: إذا كان التطبيق يستخدم `reasoning_effort` (منخفض/متوسط/مرتفع)، فأبقِ عليه — تدعم Responses API هذه المعلمة لنماذج سلسلة O.
- **سلوك البث**: قد تخزّن نماذج سلسلة O المخرجات مؤقتًا حتى اكتمال الاستدلال قبل إصدار أحداث فروق النص. يظل البث يعمل، لكن أول `response.output_text.delta` قد يصل بعد تأخير أطول مقارنةً بنماذج GPT.
- **`top_p`**: غير مدعوم في سلسلة O — أزله إذا كان موجودًا.
- **استخدام الأدوات**: تدعم نماذج سلسلة O الأدوات عبر Responses API مثل نماذج GPT، لكن جودة تنسيق استدعاءات الأدوات تختلف حسب النموذج.

**إجراء — تنبيه استباقي بشأن النموذج**: أثناء مرحلة الفحص، تحقّق من النموذج الذي يستهدفه التطبيق (أسماء النشر ومتغيرات البيئة والإعدادات). إذا كان النموذج أقدم من `gpt-4.1` (أي ليس gpt-4.1 أو أحدث)، فأبلغ المستخدم استباقيًا بما يلي:
- سينجح الترحيل في النصوص الأساسية والمحادثات والبث والأدوات باستخدام النموذج الحالي.
- توفر النماذج الأحدث (`gpt-5.1`, `gpt-5.2`) تنسيقًا أفضل لاستدعاء الأدوات وفرضًا للمخرجات المنظّمة وقدرات الاستدلال وتوفّرًا عبر المناطق.
- ينبغي لهم التفكير في ترقية النشر عندما يكونون مستعدين — فهذا لا يمنع الترحيل.

لا تمنع الترحيل أو ترفضه استنادًا إلى إصدار النموذج. هذا التنبيه للمعلومات فقط.

### GitHub Models لا يدعم Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) لا يدعم Responses API.**

إذا احتوت قاعدة الشيفرة على مسار برمجي لـ GitHub Models (فابحث عن `base_url` الذي يشير إلى `models.github.ai` أو `models.inference.ai.azure.com`), **وأزله بالكامل** أثناء الترحيل. تتطلب Responses API استخدام Azure OpenAI أو OpenAI أو نقطة نهاية محلية متوافقة (مثل Ollama مع دعم Responses).

الإجراء أثناء الفحص:
- أشر إلى أي مسارات برمجية لـ GitHub Models لإزالتها.

---

## ترحيل أُطر العمل

تستخدم تطبيقات كثيرة أُطر عمل أعلى مستوى مبنية على OpenAI. عند ترحيلها، تتغير واجهة API الخاصة بإطار العمل نفسه — وليس فقط استدعاءات OpenAI الأساسية.

### Microsoft Agent Framework (MAF)

**تحقّق أولًا من إصدار MAF** — يعتمد الترحيل على ما إذا كنت تستخدم MAF 1.0.0 أو أحدث، أم إصدارًا تجريبيًا سابقًا لـ 1.0.0/أو rc.

#### MAF 1.0.0 أو أحدث (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **يستخدم Responses API بالفعل** — لا حاجة إلى الترحيل. إذا كانت قاعدة الشيفرة تستخدم `OpenAIChatCompletionClient` (القديم، الذي يستخدم `chat.completions.create`)، فاستبدله بـ `OpenAIChatClient`.

| قبل | بعد |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

للتحقّق من إصدارك: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### إصدارات MAF السابقة لـ 1.0.0 (الإصدارات التجريبية/وإصدارات rc)

في إصدارات MAF السابقة لـ 1.0.0، كان `OpenAIChatClient` يستخدم Chat Completions. حدّث إلى `agent-framework-openai>=1.0.0` حيث إن `OpenAIChatClient` يستخدم Responses API افتراضيًا.

لا حاجة إلى تغييرات أخرى — تظل واجهات API الخاصة بـ `Agent` والأدوات كما هي.

### LangChain (`langchain-openai`)

أضف `use_responses_api=True` إلى `ChatOpenAI()`. حدّث أيضًا طريقة الوصول إلى الاستجابة من `.content` إلى `.text`.

| قبل | بعد |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

للاطلاع على أمثلة الشيفرة الكاملة قبل التغيير/وبعده، راجع [cheat-sheet.md](./references/cheat-sheet.md).

---

## إرشادات ترحيل الواجهة الأمامية

> **تُعد Responses API شأنًا خاصًا بالخادم.** رحّل الواجهة الخلفية لـ Python؛ وينبغي أن يظل عقد HTTP الخاص بالواجهة الأمامية كما هو، إلا إذا كانت الواجهة الخلفية مجرد وسيط تمرير رقيق — ففي هذه الحالة، فكّر في اعتماد شكل طلب Responses لإزالة طبقة التحويل. إذا كانت الواجهة الأمامية تستدعي OpenAI مباشرةً باستخدام مفتاح من جهة العميل، فانقل هذه الاستدعاءات إلى واجهة خلفية أولًا.

### `@microsoft/ai-chat-protocol` الإهمال

إن حزمة `@microsoft/ai-chat-protocol` npm مهملة وينبغي استبدالها بـ [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). إذا صادفتها في واجهة أمامية:

1. استبدل وسم script من CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. أزل إنشاء `AIChatProtocolClient` النسخة (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. استبدل `client.getStreamedCompletion(messages)` باستدعاء مباشر لـ `fetch()` نقطة نهاية البث في الواجهة الخلفية.
4. استبدل `for await (const response of result)` بـ `for await (const chunk of readNDJSONStream(response.body))`.
5. حدّث الوصول إلى الخاصية من `response.delta.content` / `response.error` إلى `chunk.delta.content` / `chunk.error`.

---

## الأهداف

- حدّد جميع مواضع استدعاء Python التي تستخدم Chat Completions أو Completions القديمة مع Azure OpenAI.
- اقترح خطة ترحيل وتسلسلًا لقاعدة شيفرة Python.
- أجرِ تعديلات آمنة ومحدودة للانتقال إلى Responses API.
- حدّث الجهات المستدعية لاستهلاك مخطط مخرجات Responses؛ لا تستخدم أغلفة للتوافق مع الإصدارات السابقة.
- شغّل الاختبارات/وفحوصات lint؛ وأصلح الأعطال البسيطة التي تسبب بها الترحيل.
- أعد مجموعات تغييرات صغيرة يسهل مراجعتها، وقدّم ملخصًا نهائيًا يتضمن الفروق (ولا تنفّذ commit).

---

## ضوابط الحماية

- عدّل الملفات داخل مساحة عمل Git فقط. لا تكتب مطلقًا خارجها.
- لا تُبقِ على وسائل التحايل للتوافق مع الإصدارات السابقة؛ رحّل الشيفرة إلى شكل API الجديد.
- لا تُبقِ تعليقات انتقالية/أو ملفات نسخ احتياطية متروكة.
- حافظ على دلالات البث إذا كانت مستخدمة سابقًا؛ وإلا فاستخدم الوضع غير المتدفق.
- اطلب الموافقة قبل تشغيل الأوامر أو إجراء استدعاءات الشبكة إذا كان وضع الموافقة مفعّلًا.
- لا تشغّل `git add`/`git commit`/`git push`؛ أجرِ تعديلات على ملفات شجرة العمل فقط.

---

## الخطوة 0: ترحيل عميل Azure OpenAI (المتطلبات الأساسية)

إذا كانت قاعدة الشيفرة تستخدم `AzureOpenAI` أو `AsyncAzureOpenAI` من المُنشئات، فارحل أولًا إلى المُنشئات القياسية `OpenAI` / `AsyncOpenAI` . فالمُنشئات الخاصة بـ Azure مهملة في `openai>=1.108.1`.

### لماذا مسار واجهة v1؟

تستخدم نقطة النهاية الجديدة `/openai/v1` العميل القياسي `OpenAI()` بدلًا من `AzureOpenAI()`، ولا تتطلب المعلمة `api_version` ، وتعمل بالطريقة نفسها مع OpenAI وAzure OpenAI. شيفرة العميل نفسها ملائمة للمستقبل — دون الحاجة إلى إدارة الإصدارات.

### التغييرات الرئيسية

| قبل | بعد |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | أزله بالكامل |

### قائمة التحقّق من التنظيف

- أزل `api_version` المعامل من إنشاء العميل.
- أزل `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` متغيرات البيئة من `.env`وإعدادات التطبيق وملفات Bicep/الخاصة بالبنية التحتية.
- أعد تسمية `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` في `.env`وإعدادات التطبيق وBicep/والبنية التحتية وتجهيزات الاختبار (وفقًا لاصطلاح Azure Identity SDK القياسي).
- تأكّد من `openai>=1.108.1` في `requirements.txt` أو `pyproject.toml`.

### ترحيل متغيرات البيئة

| متغير البيئة القديم | الإجراء | ملاحظات |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **أزل** | لا حاجة إلى `api_version` مع نقطة نهاية v1 |
| `AZURE_OPENAI_API_VERSION` | **أزل** | كما سبق |
| `AZURE_OPENAI_CLIENT_ID` | **أعد التسمية** → `AZURE_CLIENT_ID` | اصطلاح Azure Identity SDK القياسي لـ `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **أبقِ عليه** | لا يزال مطلوبًا لـ `base_url` الإنشاء |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **أبقِ عليه** | يُستخدم بوصفه `model` معلمة في `responses.create` |
| `AZURE_OPENAI_API_KEY` | **أبقِ عليه** | يُستخدم بوصفه `api_key` للمصادقة باستخدام مفتاح |

للاطلاع على أمثلة شيفرة إعداد العميل (المتزامن وغير المتزامن وEntraID ومفتاح API ومتعدد المستأجرين)راجع [cheat-sheet.md](./references/cheat-sheet.md).

---

## الخطوة 1: اكتشاف مواضع الاستدعاء القديمة

شغّل البرنامج النصي [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) للعثور على جميع مواضع الاستدعاء التي تحتاج إلى ترحيل:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

أو نفّذ عمليات البحث هذه يدويًا — كل نتيجة مطابقة هدف للترحيل:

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

### قواعد إرشادية (للاكتشاف وإعادة الكتابة)

- **عميل Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **مُنشئات عميل Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **الأدوات**: حوّل تعريفات أدوات استدعاء الدوال من التنسيق المتداخل (`{"type": "function", "function": {"name": ...}}`) إلى تنسيق Responses المسطّح (`{"type": "function", "name": ...}`)؛ استخدم `tool_choice`؛ وأعِد نتائج الأدوات على هيئة عناصر `{"type": "function_call_output", "call_id": ..., "output": ...}` items (وليس `{"role": "tool", ...}`).
- **جولات ذهاب وإياب للأدوات**: عندما يعيد النموذج استدعاءات الدوال، ألحِق `response.output` عناصر بالمحادثة (وليس `{"role": "assistant", "tool_calls": [...]}` dict يدويًا)ثم ألحِق `function_call_output` عناصر لكل نتيجة.
- **أمثلة الأدوات قليلة اللقطات**: إذا تضمنت المحادثة أمثلة ثابتة لاستدعاءات الأدوات، فحوّلها إلى `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` items `fc_`.
- **`pydantic_function_tool()`**: هذا المساعد ما يزال ينشئ التنسيق المتداخل القديم، وهو **غير متوافق** مع `responses.create()`. استبدله بتعريفات يدوية للأدوات أو بغلاف لتسطيحها.
- **متعدد الأدوار**: حافظ على سجل المحادثة في التطبيق؛ ومرّر الأدوار السابقة عبر `input` items.
- **التنسيق**: استبدل المستوى الأعلى في Chat `response_format` بـ `text.format` في Responses. الشكل المعتمد: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **عناصر المحتوى**: استبدل Chat `content[].type: "text"` بـ Responses `content[].type: "input_text"` لأدوار المستخدم/والنظام.
- **عناصر محتوى الصور**: استبدل Chat `content[].type: "image_url"` بـ Responses `content[].type: "input_image"`. يتغير `image_url` الحقل من كائن متداخل `{"url": "..."}` إلى سلسلة نصية مسطحة. راجع ورقة الغش للاطلاع على أمثلة ما قبل/وبعد.
- **جهد الاستدلال**: **انقل فقط `reasoning` إذا كان موجودًا أصلًا في الشيفرة الأصلية**.
- **معالجة أخطاء مرشح المحتوى**: تغيرت بنية نص الخطأ. استخدم Chat Completions `error.body["innererror"]["content_filter_result"]` (المفرد)وتستخدم Responses API `error.body["content_filters"][0]["content_filter_results"]` (الجمع، داخل مصفوفة). الشيفرة التي تصل إلى `innererror` ستُطلق `KeyError`. أعد كتابتها لاستخدام المسار الجديد.
- **استدعاءات HTTP الخام**: إذا كان التطبيق يستدعي REST API لـ Azure OpenAI مباشرةً (عبر `requests`, `httpx`وما إلى ذلك.) باستخدام `/openai/deployments/{name}/chat/completions?api-version=...`أعد الكتابة إلى `/openai/v1/responses`. يتغير متن الطلب: `messages` → `input`، أضف `max_output_tokens` و `store: false`، أزل `api-version` معامل الاستعلام. يتغير متن الاستجابة: `choices[0].message.content` → `output[0].content[0].text` (ملاحظة: `output_text` هي خاصية ملائمة في SDK غير موجودة في JSON الخاص بـ REST الخام).

---

## الخطوة 2: تطبيق الترحيل

### ملاحظات الترحيل (Chat Completions → Responses)

- **سبب الترحيل**: Responses هي واجهة API موحدة للنصوص والأدوات والبث؛ أما Chat Completions فهي قديمة. مع GPT-5، يلزم استخدام Responses لتحقيق أفضل أداء.
- **HTTP**: يتغير Azure endpoint من `/openai/deployments/{name}/chat/completions` إلى `/openai/v1/responses`.
- **الحقول**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` تبقى.
- **التنسيق**: `response_format` → `text.format` بكائن سليم.
- **عناصر المحتوى**: استبدل Chat `content[].type: "text"` بـ Responses `content[].type: "input_text"` لأدوار النظام/والمستخدم.
- **عناصر محتوى الصور**: استبدل Chat `content[].type: "image_url"` بـ Responses `content[].type: "input_image"`. بسط `image_url` الحقل من `{"image_url": {"url": "..."}}` إلى `{"image_url": "..."}` (سلسلة نصية عادية — إما عنوان URL عبر HTTPS أو `data:image/...;base64,...` URI بيانات).

### مرجع تعيين المعلمات

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (مصفوفة من العناصر) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (كائن) |
| `temperature` | `temperature` (بلا تغيير) |
| `stop` | `stop` (بلا تغيير) |
| `frequency_penalty` | `frequency_penalty` (بلا تغيير) |
| `presence_penalty` | `presence_penalty` (بلا تغيير) |
| `tools` / استدعاء الدوال | `tools` (بلا تغيير) |
| `seed` | **إزالة** (غير مدعوم) |
| `store` | `store` (عيّن إلى `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (سلسلة مسطحة) |

للاطلاع على أمثلة كاملة للشيفرة قبل/وبعد، راجع [cheat-sheet.md](./references/cheat-sheet.md).

لترحيل بنية الاختبارات (المحاكيات واللقطات والتأكيدات)راجع [test-migration.md](./references/test-migration.md).

لاستكشاف الأخطاء وإصلاحها والتعرّف على المآزق، راجع [troubleshooting.md](./references/troubleshooting.md).

---

## الاحتفاظ بالبيانات والحالة

- عيّن `store: false` في جميع طلبات Responses.
- لا تعتمد على معرّفات الرسائل السابقة أو السياق المخزّن على الخادم؛ احتفظ بإدارة الحالة لدى العميل وقلّل البيانات الوصفية.

---

## معايير القبول

### بوابات مستوى الشيفرة (يجب أن تنجح جميعها)

- [ ] لا توجد أي نتائج مطابقة لـ `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` في الملفات التي تم ترحيلها.
- [ ] لا توجد أي نتائج مطابقة لـ `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — تستخدم جميع المنشئات `OpenAI`/`AsyncOpenAI` مع نقطة النهاية v1.
- [ ] لا توجد أي نتائج مطابقة لـ `rg "models\.github\.ai|models\.inference\.ai\.azure"` — أزيلت مسارات الشيفرة الخاصة بـ GitHub Models.
- [ ] لا توجد أي نتائج مطابقة لـ `rg "OpenAIChatCompletionClient"` — تستخدم الشيفرة مع MAF 1.0.0+ `OpenAIChatClient` (التي تستخدم Responses API). في الإصدارات السابقة لـ 1.0.0، قم بالترقية إلى `agent-framework-openai>=1.0.0`.
- [ ] جميع `ChatOpenAI(...)` الاستدعاءات تتضمن `use_responses_api=True`.
- [ ] لا توجد أي نتائج مطابقة لـ `rg "choices\[0\]"` — تستخدم كل عمليات الوصول إلى الاستجابة `resp.output_text` أو مخطط مخرجات Responses.
- [ ] لا يوجد `response_format` في المستوى الأعلى؛ تستخدم جميع المخرجات المنظّمة `text={"format": {...}}`.
- [ ] `openai>=1.108.1` و `azure-identity` في `requirements.txt` أو `pyproject.toml`؛ أُعيد تثبيت التبعيات.
- [ ] `store=False` عيّن في كل `responses.create` استدعاء.
- [ ] لا يوجد `api_version` عند إنشاء العميل؛ `AZURE_OPENAI_API_VERSION` أزيل من ملفات البيئة والبنية التحتية.

### بوابات بنية الاختبارات (يجب أن تنجح جميعها)

- [ ] لا توجد نتائج مطابقة لـ `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] لا توجد نتائج مطابقة لـ `rg "_azure_ad_token_provider" tests/` — حُدثت التأكيدات للتحقق من `isinstance(client, AsyncOpenAI)` أو `base_url`.
- [ ] لا توجد نتائج مطابقة لـ `rg "prompt_filter_results|content_filter_results" tests/` — أزيلت محاكيات المرشح الخاصة بـ Azure.
- [ ] تستخدم تجهيزات المحاكاة `kwargs.get("input")` لا `kwargs.get("messages")`.
- [ ] اللقطات / حُدثت الملفات المرجعية لتطابق شكل بث Responses (لا `choices[0]`, `function_call`, `logprobs`وما إلى ذلك.).
- [ ] `pytest` ينجح دون أي إخفاقات بعد تحديث جميع الاختبارات.

### بوابات السلوك (تحقق يدويًا أو عبر مشغّل الاختبارات)

- [ ] **إكمال أساسي**: غير متدفق `responses.create` يعيد قيمة غير فارغة `output_text`.
- [ ] **تكافؤ البث**: إذا استخدمت الشيفرة الأصلية البث، فإن الشيفرة المُرحّلة تبث وتنتج `response.output_text.delta` أحداثًا ذات فروق غير فارغة.
- [ ] **مخرجات منظمة**: إذا كنت تستخدم `text.format` مع `json_schema`, `json.loads(resp.output_text)` ينجح ويتوافق مع المخطط.
- [ ] **حلقة استدعاء الأدوات**: إذا استُخدمت الأدوات، يصدر النموذج استدعاءات الأدوات، وينفذها التطبيق، ويعيد الطلب اللاحق استجابة نهائية `output_text` (لا توجد حلقة لا نهائية).
- [ ] **تكافؤ التنفيذ غير المتزامن**: إذا `AsyncAzureOpenAI` استُخدم، `AsyncOpenAI` يعمل المكافئ مع `await`.
- [ ] **معدل الأخطاء**: لا توجد أخطاء 400 جديدة/401/أو أخطاء 404 مقارنة بخط الأساس قبل الترحيل.

### المخرجات

- يتضمن الملخص الملفات المعدّلة، وأعداد مواقع الاستدعاء القديمة قبل/وبعد، والخطوات التالية.
- التغييرات تعديلات في شجرة العمل فقط (بلا عمليات إيداع).

---

## متطلبات إصدار SDK

| الحزمة | الحد الأدنى للإصدار |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | الأحدث (لمصادقة EntraID) |

---

## المراجع

- [ورقة الغش — جميع مقتطفات الشيفرة](./references/cheat-sheet.md)
- [ترحيل الاختبارات — المحاكيات واللقطات والتأكيدات](./references/test-migration.md)
- [استكشاف الأخطاء وإصلاحها — الأخطاء وجدول المخاطر والمآزق](./references/troubleshooting.md)
- [detect_legacy.py — ماسح آلي](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [مجموعة بدء Azure OpenAI](https://aka.ms/openai/start)
- [وثائق Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [دورة حياة إصدار Azure OpenAI API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [مرجع OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->