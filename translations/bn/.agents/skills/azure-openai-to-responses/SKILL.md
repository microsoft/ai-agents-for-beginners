---
name: azure-openai-to-responses
license: MIT
---
# Azure OpenAI Chat Completions থেকে Responses API-তে Python অ্যাপ মাইগ্রেট করুন

> **প্রামাণ্য নির্দেশনা — হুবহু অনুসরণ করুন**
>
> এই স্কিলটি Azure OpenAI Chat Completions ব্যবহারকারী Python কোডবেসগুলোকে
> একীভূত Responses API-তে মাইগ্রেট করে। এই নির্দেশনাগুলো নির্ভুলভাবে অনুসরণ করুন।
> প্যারামিটারের ম্যাপিং নিয়ে অনুমান করবেন না বা API-এর আকার বানিয়ে নেবেন না।

---

## ট্রিগার

ব্যবহারকারী চাইলে এই স্কিল সক্রিয় করুন:
- Azure OpenAI Chat Completions থেকে Responses API-তে একটি Python অ্যাপ মাইগ্রেট করতে
- Azure OpenAI-এর সঙ্গে ব্যবহার করা Python OpenAI SDK-কে সর্বশেষ API কাঠামোতে আপগ্রেড করতে
- Azure-এ Responses আবশ্যক এমন GPT-5 বা পরবর্তী মডেলের জন্য Python কোড প্রস্তুত করতে
- এটি থেকে স্যুইচ করতে `AzureOpenAI`/`AsyncAzureOpenAI` স্ট্যান্ডার্ড `OpenAI`/`AsyncOpenAI` v1 endpoint-সহ ক্লায়েন্টে
- সম্পর্কিত অবচয়-সতর্কতা ঠিক করতে `AzureOpenAI` কনস্ট্রাক্টর বা `api_version`

---

## ⚠️ মডেল সামঞ্জস্যতা — প্রথমেই যাচাই করুন

> **মাইগ্রেট করার আগে, আপনার Azure OpenAI deployment Responses API সমর্থন করে কি না যাচাই করুন.**

### ১. Smoke-test করে deployment যাচাই করুন (সবচেয়ে দ্রুত)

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

> **দ্রষ্টব্য**: `max_output_tokens` এর **সর্বনিম্ন মান 16** Azure OpenAI-এ। 16-এর কম মান দিলে 400 ত্রুটি হয়। Smoke test-এর জন্য 50+ ব্যবহার করুন।

এটি 404 দিলে, deployment-এর মডেলটি এখনো Responses সমর্থন করে না — নিচের রেফারেন্স দেখুন অথবা সমর্থিত মডেল দিয়ে পুনরায় deploy করুন।

### ২. আপনার অঞ্চলে উপলভ্য মডেলগুলো যাচাই করুন (প্রস্তাবিত)

আপনার নির্দিষ্ট অঞ্চলে Responses API সমর্থনসহ কোনগুলো উপলভ্য তা দেখতে অন্তর্নির্মিত মডেল সামঞ্জস্যতা টুলটি চালান:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

এটি Azure ARM-এ সরাসরি অনুসন্ধান করে একটি সামঞ্জস্যতা ম্যাট্রিক্স দেখায় — কোন মডেলগুলো Responses, কাঠামোবদ্ধ আউটপুট, টুল ইত্যাদি সমর্থন করে। ব্যবহার করুন `--filter gpt-5.1,gpt-5.2` ফলাফল সীমিত করতে, অথবা `--json` স্ক্রিপ্টিংয়ের জন্য।

### ৩. মডেল সমর্থনের সম্পূর্ণ রেফারেন্স

- **সরাসরি অনুসন্ধান**: `python migrate.py models` (উপরে দেখুন — অঞ্চলভিত্তিক, সবসময় হালনাগাদ)
- **উপলভ্যতা দেখুন**: [মডেলের সারসংক্ষেপ টেবিল ও অঞ্চলভিত্তিক উপলভ্যতা](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **দ্রুত শুরু ও নির্দেশিকা**: **https://aka.ms/openai/start**

### ⚠️ পুরোনো মডেলের সীমাবদ্ধতা

> **সতর্কতা**: পুরোনো মডেলগুলো (যেগুলো `gpt-4.1`) এর আগের, সেগুলো Responses API-এর সব বৈশিষ্ট্য পুরোপুরি সমর্থন নাও করতে পারে।
>
> পুরোনো মডেলগুলোর পরিচিত সীমাবদ্ধতা:
> - **`reasoning` প্যারামিটার**: অনেক non-reasoning মডেলে সমর্থিত নয়। শুধু তখনই মাইগ্রেট করুন `reasoning` যদি এটি মূল কোডে আগে থেকেই উপস্থিত থাকে।
> - **`seed` প্যারামিটার**: Responses API-তে একেবারেই সমর্থিত নয় — সব অনুরোধ থেকে সরিয়ে দিন।
> - **এর মাধ্যমে কাঠামোবদ্ধ আউটপুট `text.format`**: পুরোনো মডেলগুলো নির্ভরযোগ্যভাবে `strict: true` JSON schema প্রয়োগ নাও করতে পারে।
> - **টুল অর্কেস্ট্রেশন**: GPT-5+ অভ্যন্তরীণ reasoning-এর অংশ হিসেবে টুল কল অর্কেস্ট্রেট করে। Responses-এ পুরোনো মডেলগুলোও কাজ করে, তবে এই গভীর সমন্বয় নেই।
> - **Temperature-এর সীমাবদ্ধতা**: মাইগ্রেট করার সময় `gpt-5`, temperature বাদ দিতে হবে অথবা `1`সেট করতে হবে। পুরোনো মডেলগুলোর ক্ষেত্রে এমন সীমাবদ্ধতা নেই।

### O-সিরিজের reasoning মডেল (o1, o3-mini, o3, o4-mini)

O-সিরিজের মডেলগুলোর প্যারামিটারে অনন্য সীমাবদ্ধতা রয়েছে। O-সিরিজের মডেল লক্ষ্য করে তৈরি অ্যাপ মাইগ্রেট করার সময়:

- **`temperature`**: অবশ্যই `1` (অথবা বাদ দিতে হবে). O-সিরিজের মডেল অন্য মান গ্রহণ করে না।
- **`max_completion_tokens` → `max_output_tokens`**: Azure-নির্দিষ্ট `max_completion_tokens` ব্যবহারকারী অ্যাপগুলোর স্যুইচ করতে হবে `max_output_tokens`। উচ্চ মান নির্ধারণ করুন (4096+) কারণ reasoning token-গুলো সীমার মধ্যে গণনা হয়।
- **`reasoning_effort`**: অ্যাপটি ব্যবহার করলে `reasoning_effort` (low/medium/high), সেটি রেখে দিন — Responses API O-সিরিজের মডেলগুলোর জন্য এই প্যারামিটার সমর্থন করে।
- **স্ট্রিমিংয়ের আচরণ**: টেক্সট delta event পাঠানোর আগে reasoning সম্পূর্ণ হওয়া পর্যন্ত O-সিরিজের মডেলগুলো আউটপুট আটকে রাখতে পারে। স্ট্রিমিং কাজ করে, তবে প্রথম `response.output_text.delta` GPT মডেলের তুলনায় বেশি দেরিতে আসতে পারে।
- **`top_p`**: O-সিরিজে সমর্থিত নয় — উপস্থিত থাকলে সরিয়ে দিন।
- **টুল ব্যবহার**: O-সিরিজের মডেল Responses API-এর মাধ্যমে GPT মডেলের মতোই টুল সমর্থন করে, তবে টুল কল অর্কেস্ট্রেশনের মান মডেলভেদে ভিন্ন হয়।

**করণীয় — মডেল সম্পর্কে আগাম পরামর্শ**: স্ক্যান পর্যায়ে অ্যাপটি কোন মডেল লক্ষ্য করে তা যাচাই করুন (deployment-এর নাম, env var, কনফিগারেশন). মডেলটি যদি `gpt-4.1` (not gpt-4.1+)এর আগের হয়, ব্যবহারকারীকে আগেভাগে জানান:
- তাদের বর্তমান মডেলে সাধারণ টেক্সট, চ্যাট, স্ট্রিমিং ও টুলের জন্য মাইগ্রেশন কাজ করবে।
- আরও নতুন মডেল (`gpt-5.1`, `gpt-5.2`) উন্নত টুল অর্কেস্ট্রেশন, কাঠামোবদ্ধ আউটপুট প্রয়োগ, reasoning এবং বিভিন্ন অঞ্চলে উপলভ্যতা দেয়।
- প্রস্তুত হলে তাদের deployment আপগ্রেড করার কথা বিবেচনা করা উচিত — এটি মাইগ্রেশনে বাধা নয়।

মডেল সংস্করণের ভিত্তিতে মাইগ্রেশন আটকে দেবেন না বা প্রত্যাখ্যান করবেন না। এই পরামর্শটি কেবল তথ্যের জন্য।

### GitHub Models Responses API সমর্থন করে না

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) Responses API সমর্থন করে না.**

কোডবেসে যদি GitHub Models-এর কোনো কোডপথ থাকে (খুঁজুন `base_url` যা নির্দেশ করছে `models.github.ai` অথবা `models.inference.ai.azure.com`), **মাইগ্রেশনের সময় পুরোপুরি সরিয়ে দিন** . Responses API-এর জন্য Azure OpenAI, OpenAI অথবা সামঞ্জস্যপূর্ণ স্থানীয় endpoint প্রয়োজন (যেমন, Responses সমর্থনসহ Ollama).

স্ক্যানের সময় করণীয়:
- GitHub Models-এর যেকোনো কোডপথ সরানোর জন্য চিহ্নিত করুন।

---

## ফ্রেমওয়ার্ক মাইগ্রেশন

অনেক অ্যাপ OpenAI-এর ওপর উচ্চ-স্তরের ফ্রেমওয়ার্ক ব্যবহার করে। এগুলো মাইগ্রেট করার সময় শুধু OpenAI-এর অন্তর্নিহিত কল নয়, ফ্রেমওয়ার্কের নিজস্ব API-ও পরিবর্তিত হয়।

### Microsoft Agent Framework (MAF)

**প্রথমে আপনার MAF সংস্করণ যাচাই করুন** — মাইগ্রেশন নির্ভর করে আপনি MAF 1.0.0+ নাকি 1.0.0-এর আগের beta/rc-তে আছেন তার ওপর

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **ইতিমধ্যে Responses API ব্যবহার করে** — মাইগ্রেশনের প্রয়োজন নেই। কোডবেসে পুরোনো `OpenAIChatCompletionClient` (ব্যবহার করা হলে, যা ব্যবহার করে `chat.completions.create`), সেটির বদলে এটি ব্যবহার করুন `OpenAIChatClient`.

| আগে | পরে |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

আপনার সংস্করণ যাচাই করতে: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0-এর আগের সংস্করণ (beta/rc রিলিজ)

1.0.0-এর আগের MAF-এ, `OpenAIChatClient` Chat Completions ব্যবহার করত। আপগ্রেড করুন `agent-framework-openai>=1.0.0` যেখানে `OpenAIChatClient` ডিফল্টভাবে Responses API ব্যবহার করে।

অন্য কোনো পরিবর্তনের প্রয়োজন নেই — `Agent` এবং tool API একই থাকে।

### LangChain (`langchain-openai`)

যোগ করুন `use_responses_api=True` এর সঙ্গে `ChatOpenAI()`. পাশাপাশি response-এর মান নেওয়ার পদ্ধতি আপডেট করুন `.content` থেকে `.text`.

| আগে | পরে |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

সম্পূর্ণ আগের ও পরের/কোডের উদাহরণের জন্য দেখুন [cheat-sheet.md](./references/cheat-sheet.md).

---

## ফ্রন্টএন্ড মাইগ্রেশন নির্দেশিকা

> **Responses API হলো সার্ভার-সাইডের বিষয়.** আপনার Python backend মাইগ্রেট করুন; backend কেবল সরাসরি ফরোয়ার্ড না করলে ফ্রন্টএন্ডের HTTP চুক্তি অপরিবর্তিত রাখা উচিত — সে ক্ষেত্রে অনুবাদের একটি স্তর বাদ দিতে Responses-এর অনুরোধ কাঠামো গ্রহণ করার কথা বিবেচনা করুন। ফ্রন্টএন্ড যদি client-side key দিয়ে সরাসরি OpenAI-কে কল করে, আগে সেই কলগুলো backend-এ সরান।

### `@microsoft/ai-chat-protocol` অবচয়

এটি `@microsoft/ai-chat-protocol` npm প্যাকেজটি অবচিত হয়েছে এবং এর বদলে ব্যবহার করা উচিত [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)। ফ্রন্টএন্ডে এটি পেলে:

1. CDN script tag-এর বদলে ব্যবহার করুন:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
২. সরিয়ে দিন `AIChatProtocolClient` ইনস্ট্যানশিয়েশন (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. এর বদলে ব্যবহার করুন `client.getStreamedCompletion(messages)` একটি সরাসরি `fetch()` backend streaming endpoint-এ কল।
4. এর বদলে ব্যবহার করুন `for await (const response of result)` দিয়ে `for await (const chunk of readNDJSONStream(response.body))`.
5. প্রপার্টি থেকে মান নেওয়ার পদ্ধতি আপডেট করুন `response.delta.content` / `response.error` থেকে `chunk.delta.content` / `chunk.error`.

---

## লক্ষ্য

- Azure OpenAI-এর সঙ্গে Chat Completions বা পুরোনো Completions ব্যবহারকারী সব Python call site শনাক্ত করুন।
- Python কোডবেসের জন্য মাইগ্রেশন পরিকল্পনা ও ক্রম প্রস্তাব করুন।
- Responses API-তে স্যুইচ করার জন্য নিরাপদ, ন্যূনতম সম্পাদনা করুন।
- Responses আউটপুট schema ব্যবহার করার জন্য কলারগুলো আপডেট করুন; ব্যাকওয়ার্ড-কম্প্যাটিবিলিটি wrapper নয়।
- পরীক্ষা/lint চালান; মাইগ্রেশনের ফলে তৈরি হওয়া সামান্য ত্রুটিগুলো ঠিক করুন।
- ছোট, পর্যালোচনাযোগ্য পরিবর্তনসমষ্টি প্রস্তুত করুন এবং diff-সহ চূড়ান্ত সারসংক্ষেপ দিন (commit করবেন না).

---

## সীমারেখা

- শুধু git workspace-এর ভেতরের ফাইল পরিবর্তন করুন। কখনোই এর বাইরে লিখবেন না।
- ব্যাকওয়ার্ড-কম্প্যাটিবিলিটি shim রাখবেন না; কোডকে নতুন API কাঠামোতে মাইগ্রেট করুন।
- অপ্রয়োজনীয় অবশিষ্ট/রূপান্তর-সংক্রান্ত মন্তব্য বা ব্যাকআপ ফাইল রাখবেন না।
- আগে ব্যবহার করা হয়ে থাকলে স্ট্রিমিংয়ের আচরণ বজায় রাখুন; অন্যথায় non-streaming ব্যবহার করুন।
- অনুমোদন মোডে থাকলে কমান্ড চালানো বা নেটওয়ার্ক কল করার আগে অনুমতি নিন।
- চালাবেন না `git add`/`git commit`/`git push`; শুধু working tree-তে সম্পাদনা করুন।

---

## ধাপ ০: Azure OpenAI ক্লায়েন্ট মাইগ্রেশন (পূর্বশর্ত)

কোডবেসে `AzureOpenAI` অথবা `AsyncAzureOpenAI` কনস্ট্রাক্টর ব্যবহার করা হলে, প্রথমে স্ট্যান্ডার্ড `OpenAI` / `AsyncOpenAI` কনস্ট্রাক্টরে মাইগ্রেট করুন। Azure-নির্দিষ্ট কনস্ট্রাক্টরগুলো অবচিত হয়েছে `openai>=1.108.1`.

### v1 API path কেন?

নতুন `/openai/v1` endpoint-এ স্ট্যান্ডার্ড `OpenAI()` ক্লায়েন্ট ব্যবহার করা হয়, `AzureOpenAI()`এর বদলে; কোনো `api_version` প্যারামিটার লাগে না এবং OpenAI ও Azure OpenAI—উভয়ের ক্ষেত্রে একইভাবে কাজ করে। একই ক্লায়েন্ট কোড ভবিষ্যতের জন্যও উপযোগী — সংস্করণ ব্যবস্থাপনার প্রয়োজন নেই।

### মূল পরিবর্তন

| আগে | পরে |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | পুরোপুরি সরিয়ে দিন |

### পরিষ্কারের যাচাইতালিকা

- সরান `api_version` ক্লায়েন্ট তৈরির সময়ের আর্গুমেন্ট।
- সরান `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` পরিবেশ ভেরিয়েবলগুলো `.env`, অ্যাপ সেটিংস এবং Bicep/ইনফ্রা ফাইলগুলো থেকে।
- নাম পরিবর্তন করুন `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` এর মধ্যে `.env`, অ্যাপ সেটিংস, Bicep/ইনফ্রা এবং test fixture-এ (স্ট্যান্ডার্ড Azure Identity SDK নিয়মাবলী).
- নিশ্চিত করুন `openai>=1.108.1` এর মধ্যে `requirements.txt` অথবা `pyproject.toml`.

### পরিবেশ ভেরিয়েবল মাইগ্রেশন

| পুরোনো env var | করণীয় | নোট |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **সরান** | v1 endpoint-এর ক্ষেত্রে `api_version` প্রয়োজন নেই |
| `AZURE_OPENAI_API_VERSION` | **সরান** | উপরের মতোই |
| `AZURE_OPENAI_CLIENT_ID` | **নাম পরিবর্তন করুন** → `AZURE_CLIENT_ID` | এর জন্য স্ট্যান্ডার্ড Azure Identity SDK নিয়মাবলী `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **রাখুন** | এখনও প্রয়োজন `base_url` তৈরির জন্য |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **রাখুন** | হিসেবে ব্যবহৃত `model` এর param `responses.create` |
| `AZURE_OPENAI_API_KEY` | **রাখুন** | হিসেবে ব্যবহৃত `api_key` key-ভিত্তিক auth-এর জন্য |

ক্লায়েন্ট সেটআপের কোড উদাহরণের জন্য (sync, async, EntraID, API key, multi-tenant)দেখুন [cheat-sheet.md](./references/cheat-sheet.md).

---

## ধাপ ১: পুরোনো কল সাইট শনাক্ত করুন

চালান [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) মাইগ্রেট করতে হবে এমন সব কল সাইট খুঁজে বের করার স্ক্রিপ্ট:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

অথবা এই অনুসন্ধানগুলো হাতে চালান — প্রতিটি মিলই মাইগ্রেশনের লক্ষ্য:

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

### চেনার নিয়ম (শনাক্ত ও পুনর্লিখন)

- **Chat Completions ক্লায়েন্ট**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure ক্লায়েন্ট কনস্ট্রাক্টর**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **টুল**: nested format-এর function-calling tool definition-গুলোকে রূপান্তর করুন (`{"type": "function", "function": {"name": ...}}`) Responses-এর flat format-এ (`{"type": "function", "name": ...}`); ব্যবহার করুন `tool_choice`; tool result-গুলো ফেরত দিন `{"type": "function_call_output", "call_id": ..., "output": ...}` item হিসেবে (নয় `{"role": "tool", ...}`).
- **টুলের রাউন্ড-ট্রিপ**: মডেল যখন ফাংশন কল ফেরত দেয়, তখন যোগ করুন `response.output` কথোপকথনে আইটেম (ম্যানুয়াল `{"role": "assistant", "tool_calls": [...]}` dict), তারপর যোগ করুন `function_call_output` প্রতিটি ফলাফলের জন্য আইটেম।
- **ফিউ-শট টুলের উদাহরণ**: কথোপকথনে হার্ডকোড করা টুল কলের উদাহরণ থাকলে, সেগুলোকে `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` আইটেমে রূপান্তর করুন। ID অবশ্যই শুরু হতে হবে `fc_`.
- **`pydantic_function_tool()`**: এই helper এখনও পুরোনো নেস্টেড ফরম্যাট তৈরি করে এবং এটি **সামঞ্জস্যপূর্ণ নয়** এর সঙ্গে `responses.create()`। ম্যানুয়াল টুল সংজ্ঞা অথবা ফ্ল্যাটেনিং wrapper দিয়ে প্রতিস্থাপন করুন।
- **মাল্টি-টার্ন**: অ্যাপে কথোপকথনের ইতিহাস সংরক্ষণ করুন; আগের টার্নগুলো পাঠান `input` আইটেমের মাধ্যমে।
- **ফরম্যাটিং**: Chat-এর শীর্ষ-স্তরের `response_format` এর পরিবর্তে ব্যবহার করুন `text.format` Responses-এ। আদর্শ আকৃতি: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **কনটেন্ট আইটেম**: Chat-কে প্রতিস্থাপন করুন `content[].type: "text"` Responses দিয়ে `content[].type: "input_text"` ব্যবহারকারী/সিস্টেম টার্নের জন্য।
- **ছবির কনটেন্ট আইটেম**: Chat-কে প্রতিস্থাপন করুন `content[].type: "image_url"` Responses দিয়ে `content[].type: "input_image"`। `image_url` ফিল্ডটি নেস্টেড অবজেক্ট থেকে `{"url": "..."}` একটি সরল স্ট্রিংয়ে বদলে যায়। আগে ও/পরে কেমন হবে, উদাহরণের জন্য চিট শিট দেখুন।
- **রিজনিংয়ের মাত্রা**: **শুধু মাইগ্রেট করুন `reasoning` যদি এটি মূল কোডে আগে থেকেই থাকে**.
- **কনটেন্ট ফিল্টার ত্রুটি পরিচালনা**: ত্রুটির বডির কাঠামো বদলেছে। Chat Completions-এ ব্যবহৃত হতো `error.body["innererror"]["content_filter_result"]` (একবচন); Responses API-তে ব্যবহৃত হয় `error.body["content_filters"][0]["content_filter_results"]` (অ্যারের ভেতরে বহুবচন)। যে কোডে অ্যাক্সেস করা হয় `innererror` সেটি ত্রুটি দেবে `KeyError`। নতুন পথ ব্যবহার করার জন্য কোডটি পুনর্লিখুন।
- **সরাসরি HTTP কল**: অ্যাপটি যদি সরাসরি Azure OpenAI REST API-তে কল করে (এর মাধ্যমে `requests`, `httpx`ইত্যাদি) ব্যবহার করে `/openai/deployments/{name}/chat/completions?api-version=...`তাহলে বদলে লিখুন `/openai/v1/responses`। অনুরোধের বডি বদলাবে: `messages` → `input`যোগ করুন `max_output_tokens` এবং `store: false`সরিয়ে দিন `api-version` কোয়েরি প্যারামিটার। প্রতিক্রিয়ার বডিও বদলাবে: `choices[0].message.content` → `output[0].content[0].text` (মনে রাখবেন: `output_text` SDK-এর সুবিধাজনক একটি প্রপার্টি, যা raw REST JSON-এ নেই).

---

## ধাপ ২: মাইগ্রেশন প্রয়োগ

### মাইগ্রেশন সংক্রান্ত নোট (Chat Completions → Responses)

- **মাইগ্রেট করার কারণ**: Responses হলো টেক্সট, টুল এবং স্ট্রিমিংয়ের জন্য সমন্বিত API; Chat Completions পুরোনো। GPT-5-এর ক্ষেত্রে সর্বোত্তম পারফরম্যান্সের জন্য Responses আবশ্যক।
- **HTTP**: Azure endpoint বদলে যায় `/openai/deployments/{name}/chat/completions` থেকে `/openai/v1/responses`.
- **ফিল্ড**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` অপরিবর্তিত থাকে।
- **ফরম্যাটিং**: `response_format` → `text.format` যথাযথ অবজেক্ট দিয়ে
- **কনটেন্ট আইটেম**: Chat-কে প্রতিস্থাপন করুন `content[].type: "text"` Responses দিয়ে `content[].type: "input_text"` সিস্টেম/ব্যবহারকারী টার্নের জন্য।
- **ছবির কনটেন্ট আইটেম**: Chat-কে প্রতিস্থাপন করুন `content[].type: "image_url"` Responses দিয়ে `content[].type: "input_image"`। `image_url` ফিল্ডটি `{"image_url": {"url": "..."}}` থেকে `{"image_url": "..."}` (একটি সাধারণ স্ট্রিংয়ে সমতল করুন—হয় HTTPS URL, নয়তো একটি `data:image/...;base64,...` data URI).

### প্যারামিটার ম্যাপিংয়ের নির্দেশিকা

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (আইটেমের অ্যারে) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (অবজেক্ট) |
| `temperature` | `temperature` (অপরিবর্তিত) |
| `stop` | `stop` (অপরিবর্তিত) |
| `frequency_penalty` | `frequency_penalty` (অপরিবর্তিত) |
| `presence_penalty` | `presence_penalty` (অপরিবর্তিত) |
| `tools` / ফাংশন কলিং | `tools` (অপরিবর্তিত) |
| `seed` | **সরিয়ে দিন** (সমর্থিত নয়) |
| `store` | `store` (নির্ধারণ করুন `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (সমতল স্ট্রিং) |

সম্পূর্ণ আগের ও/পরের কোডের উদাহরণের জন্য দেখুন [cheat-sheet.md](./references/cheat-sheet.md).

পরীক্ষার পরিকাঠামো মাইগ্রেশনের জন্য (মক, স্ন্যাপশট, অ্যাসারশন)দেখুন [test-migration.md](./references/test-migration.md).

সমস্যা সমাধান, ত্রুটি ও সতর্কতা সম্পর্কে জানতে দেখুন [troubleshooting.md](./references/troubleshooting.md).

---

## ডেটা সংরক্ষণ ও অবস্থা

- নির্ধারণ করুন `store: false` সব Responses অনুরোধে।
- আগের মেসেজ ID বা সার্ভারে সংরক্ষিত কনটেক্সটের ওপর নির্ভর করবেন না; অবস্থা ক্লায়েন্টে পরিচালিত রাখুন এবং মেটাডেটা কমিয়ে দিন।

---

## গ্রহণযোগ্যতার মানদণ্ড

### কোড-স্তরের শর্ত (সবগুলো অবশ্যই পাস করতে হবে)

- [ ] কোনো মিল নেই `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` মাইগ্রেট করা ফাইলে।
- [ ] কোনো মিল নেই `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — সব constructor ব্যবহার করে `OpenAI`/`AsyncOpenAI` v1 endpoint-সহ।
- [ ] কোনো মিল নেই `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models-এর কোড পথ সরানো হয়েছে।
- [ ] কোনো মিল নেই `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ কোডে ব্যবহার করা হয়েছে `OpenAIChatClient` (যা Responses API ব্যবহার করে)। 1.0.0-এর আগের সংস্করণ হলে আপগ্রেড করুন `agent-framework-openai>=1.0.0`.
- [ ] সব `ChatOpenAI(...)` কলের মধ্যে থাকতে হবে `use_responses_api=True`.
- [ ] কোনো মিল নেই `rg "choices\[0\]"` — সব প্রতিক্রিয়া অ্যাক্সেস ব্যবহার করে `resp.output_text` অথবা Responses-এর আউটপুট স্কিমা।
- [ ] শীর্ষ স্তরে `response_format` নেই; সব কাঠামোবদ্ধ আউটপুট ব্যবহার করে `text={"format": {...}}`.
- [ ] `openai>=1.108.1` এবং `azure-identity` এর মধ্যে `requirements.txt` অথবা `pyproject.toml`; নির্ভরতাগুলো পুনরায় ইনস্টল করা হয়েছে।
- [ ] `store=False` প্রতিটি `responses.create` কলে নির্ধারণ করা হয়েছে।
- [ ] ক্লায়েন্ট তৈরিতে `api_version` নেই; `AZURE_OPENAI_API_VERSION` পরিবেশের ফাইল ও পরিকাঠামো থেকে সরানো হয়েছে।

### পরীক্ষার পরিকাঠামোর শর্ত (সবগুলো অবশ্যই পাস করতে হবে)

- [ ] কোনো মিল নেই `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] কোনো মিল নেই `rg "_azure_ad_token_provider" tests/` — অ্যাসারশন আপডেট করে পরীক্ষা করে `isinstance(client, AsyncOpenAI)` অথবা `base_url`.
- [ ] কোনো মিল নেই `rg "prompt_filter_results|content_filter_results" tests/` — Azure-নির্দিষ্ট ফিল্টার মক সরানো হয়েছে।
- [ ] মক ফিক্সচার ব্যবহার করে `kwargs.get("input")` নয় `kwargs.get("messages")`.
- [ ] স্ন্যাপশট / গোল্ডেন ফাইল Responses স্ট্রিমিংয়ের কাঠামো অনুযায়ী আপডেট করা হয়েছে (কোনো `choices[0]`, `function_call`, `logprobs`ইত্যাদি নেই।).
- [ ] `pytest` সব পরীক্ষা আপডেট করার পর শূন্য ব্যর্থতায় পাস করে।

### আচরণগত শর্ত (ম্যানুয়ালি অথবা টেস্ট হারনেসের মাধ্যমে যাচাই করুন)

- [ ] **সাধারণ কমপ্লিশন**: নন-স্ট্রিমিং `responses.create` শূন্য নয় এমন `output_text`.
- [ ] **স্ট্রিমের সমতা**: মূল কোডে স্ট্রিমিং ব্যবহার করা হলে, মাইগ্রেট করা কোড স্ট্রিম করে এবং ফেরত দেয় `response.output_text.delta` শূন্য নয় এমন ডেল্টাসহ ইভেন্ট।
- [ ] **কাঠামোবদ্ধ আউটপুট**: ব্যবহার করলে `text.format` এর সঙ্গে `json_schema`, `json.loads(resp.output_text)` সফল হয় এবং স্কিমার সঙ্গে মেলে।
- [ ] **টুল-কল লুপ**: টুল ব্যবহার করা হলে, মডেল টুল কল দেয়, অ্যাপ সেগুলো সম্পাদন করে এবং পরবর্তী অনুরোধে একটি চূড়ান্ত ফলাফল আসে `output_text` (কোনো অসীম লুপ নেই).
- [ ] **অ্যাসিঙ্ক সমতা**: যদি `AsyncAzureOpenAI` ব্যবহার করা হয়ে থাকে, `AsyncOpenAI` এর সঙ্গে সমতুল্যটি কাজ করে `await`.
- [ ] **ত্রুটির হার**: নতুন কোনো 400/401/বা 404 ত্রুটি নেই, মাইগ্রেশনের আগের ভিত্তিমানের তুলনায়।

### সরবরাহযোগ্য বিষয়

- সারাংশে সম্পাদিত ফাইল, পুরোনো কল সাইটের আগের ও/পরের সংখ্যা এবং পরবর্তী পদক্ষেপ অন্তর্ভুক্ত রয়েছে।
- পরিবর্তনগুলো শুধু ওয়ার্কিং-ট্রির সম্পাদনা (কোনো কমিট নেই).

---

## SDK সংস্করণের আবশ্যকতা

| প্যাকেজ | সর্বনিম্ন সংস্করণ |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | সর্বশেষ (EntraID প্রমাণীকরণের জন্য) |

---

## তথ্যসূত্র

- [চিট শিট — সব কোড স্নিপেট](./references/cheat-sheet.md)
- [পরীক্ষা মাইগ্রেশন — মক, স্ন্যাপশট, অ্যাসারশন](./references/test-migration.md)
- [সমস্যা সমাধান — ত্রুটি, ঝুঁকির তালিকা, সতর্কতা](./references/troubleshooting.md)
- [detect_legacy.py — স্বয়ংক্রিয় স্ক্যানার](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Azure OpenAI Responses API ডকুমেন্টেশন](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API সংস্করণের জীবনচক্র](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API রেফারেন্স](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->