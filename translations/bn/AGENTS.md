# AGENTS.md

## প্রকল্পের সংক্ষিপ্ত বিবরণ

এই রিপোজিটরিতে রয়েছে “AI Agents for Beginners”—AI এজেন্ট তৈরি করতে প্রয়োজনীয় সবকিছু শেখানোর একটি পূর্ণাঙ্গ শিক্ষামূলক কোর্স। কোর্সটিতে ১৮টি পাঠ রয়েছে (০০-১৮ নম্বরযুক্ত) যেখানে মৌলিক বিষয়, ডিজাইন প্যাটার্ন, ফ্রেমওয়ার্ক, প্রোডাকশনে স্থাপন, স্থানীয়/ডিভাইসে চলা এজেন্ট এবং AI এজেন্টের নিরাপত্তা অন্তর্ভুক্ত।

**প্রধান প্রযুক্তি:**
- Python 3.12+
- ইন্টারেক্টিভ শেখার জন্য Jupyter Notebooks
- AI ফ্রেমওয়ার্ক: Microsoft Agent Framework (MAF)
- ক্লাউড প্ল্যাটফর্ম: Microsoft Foundry এবং Microsoft Foundry Agent Service

**আর্কিটেকচার:**
- পাঠভিত্তিক কাঠামো (00-18 ডিরেক্টরি)
- প্রতিটি পাঠে রয়েছে: README ডকুমেন্টেশন, কোডের নমুনা (Jupyter notebooks)এবং ছবি
- স্বয়ংক্রিয় অনুবাদ ব্যবস্থার মাধ্যমে বহুভাষিক সমর্থন
- পাঠগুলোতে Python notebooks রয়েছে; ক্লাউড উদাহরণে প্রধানত Microsoft Agent Framework ব্যবহার করা হয়েছে, তবে কিছু ক্ষেত্রে নির্দিষ্ট প্রদানকারী ও স্থানীয় রানটাইম ব্যবহৃত হয়েছে

## সেটআপ কমান্ড

### পূর্বশর্ত
- Python 3.12 বা তার পরের সংস্করণ
- Azure সাবস্ক্রিপশন (Microsoft Foundry-এর জন্য)
- Azure CLI ইনস্টল করা এবং প্রমাণীকৃত (`az login`)

### প্রাথমিক সেটআপ

1. **রিপোজিটরিটি ক্লোন করুন অথবা ফর্ক করুন:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python ভার্চুয়াল এনভায়রনমেন্ট তৈরি করে সক্রিয় করুন:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **নির্ভরতাগুলো ইনস্টল করুন:**
   ```bash
   pip install -r requirements.txt
   ```

4. **পরিবেশ ভেরিয়েবল সেট আপ করুন:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### প্রয়োজনীয় পরিবেশ ভেরিয়েবল

এর জন্য **Microsoft Foundry** (প্রয়োজনীয়):
- `AZURE_AI_PROJECT_ENDPOINT` Microsoft Foundry প্রকল্পের এন্ডপয়েন্ট
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` মডেল ডেপ্লয়মেন্টের নাম (যেমন, gpt-5-mini)

এর জন্য **Lesson 16-এ ঐচ্ছিক সার্চ ইন্টিগ্রেশন**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` Foundry IQ (Azure AI Search) সার্ভিস এন্ডপয়েন্ট
- `AZURE_SEARCH_API_KEY` বিদ্যমান ইনডেক্সের কোয়েরি কী। Lesson 05-এর Python notebook-এ ইন-মেমরি ডেটা ব্যবহার করা হয়েছে।

প্রমাণীকরণ: চালান `az login` notebooks চালানোর আগে (ব্যবহার করে `AzureCliCredential`).

## ডেভেলপমেন্ট ওয়ার্কফ্লো

### Jupyter Notebooks চালানো

প্রতিটি পাঠে বিভিন্ন ফ্রেমওয়ার্কের জন্য একাধিক Jupyter notebook রয়েছে:

1. **Jupyter চালু করুন:**
   ```bash
   jupyter notebook
   ```

2. **একটি পাঠের ডিরেক্টরিতে যান** (যেমন, `01-intro-to-ai-agents/code_samples/`)

3. **notebooks খুলে চালান:**
   - `*-python-agent-framework.ipynb` Microsoft Agent Framework ব্যবহার করে (Python)
   - `*-dotnet-agent-framework.ipynb` Microsoft Agent Framework ব্যবহার করে (.NET)

### Microsoft Agent Framework নিয়ে কাজ করা

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure সাবস্ক্রিপশন প্রয়োজন
- ব্যবহার করে `FoundryChatClient` প্রকল্পের Responses API-এর জন্য; `as_agent()` একটি ইন-প্রসেস এজেন্ট তৈরি করে, পোর্টাল রিসোর্স নয়।
- অন্তর্নির্মিত পর্যবেক্ষণযোগ্যতাসহ প্রোডাকশনের জন্য প্রস্তুত
- ফাইলের ধরন: `*-python-agent-framework.ipynb`

## পরীক্ষার নির্দেশাবলি

এটি একটি শিক্ষামূলক রিপোজিটরি; এখানে স্বয়ংক্রিয় পরীক্ষা-সহ প্রোডাকশন কোডের বদলে উদাহরণ কোড রয়েছে। আপনার সেটআপ ও পরিবর্তন যাচাই করতে:

### ম্যানুয়াল পরীক্ষা

1. **Python পরিবেশ পরীক্ষা করুন:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **notebook চালানো পরীক্ষা করুন:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **পরিবেশ ভেরিয়েবল যাচাই করুন:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### আলাদা notebook চালানো

Jupyter-এ notebook খুলে ক্রমানুসারে সেলগুলো চালান। প্রতিটি notebook স্বয়ংসম্পূর্ণ এবং এতে রয়েছে:
- ইমপোর্ট স্টেটমেন্ট
- কনফিগারেশন লোড করা
- এজেন্ট বাস্তবায়নের উদাহরণ
- মার্কডাউন সেলে প্রত্যাশিত আউটপুট

### ডেপ্লয় করা এজেন্টের স্মোক টেস্ট

যেসব পাঠে এজেন্টকে Microsoft Foundry-তে হোস্ট করা এজেন্ট হিসেবে ডেপ্লয় করা হয় (01, 04, 05, 16)সেগুলোর জন্য রিপোতে স্মোক-টেস্ট ক্যাটালগ রয়েছে `tests/` যা চালানো হয় `.github/workflows/smoke-test.yml` ওয়ার্কফ্লোর মাধ্যমে [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) অ্যাকশন। এগুলো ডেপ্লয়মেন্ট-পরবর্তী একটি হালকা যাচাইধাপ (এজেন্টটি পৌঁছানো যায় কি না এবং প্রম্পটের মৌলিক প্রত্যাশা পূরণ করে কি না); এগুলো Lesson 10 ও 16-এর মূল্যায়ন পাইপলাইনের পরিপূরক। দেখুন [tests/README.md](./tests/README.md) ক্যাটালগ-পাঠ-এজেন্টের সম্পর্কের তালিকার জন্য। Lesson 17 Foundry Local দিয়ে স্থানীয়ভাবে চলে এবং এর কোনো হোস্টেড এন্ডপয়েন্ট নেই, তাই সরাসরি notebook চালিয়ে এটি যাচাই করা হয়।

## কোডের স্টাইল

### Python-এর রীতিনীতি

- **Python সংস্করণ**: 3.12+
- **কোডের স্টাইল**: Python PEP 8-এর প্রচলিত রীতিনীতি অনুসরণ করুন
- **Notebooks**: ধারণাগুলো ব্যাখ্যা করতে স্পষ্ট মার্কডাউন সেল ব্যবহার করুন
- **ইমপোর্ট**: স্ট্যান্ডার্ড লাইব্রেরি, তৃতীয় পক্ষের এবং স্থানীয় ইমপোর্ট আলাদা দলে সাজান

### Jupyter Notebook-এর রীতিনীতি

- কোড সেলের আগে বর্ণনামূলক মার্কডাউন সেল যুক্ত করুন
- তথ্যসূত্রের জন্য notebooks-এ আউটপুটের উদাহরণ যোগ করুন
- পাঠের ধারণার সঙ্গে সামঞ্জস্যপূর্ণ স্পষ্ট ভেরিয়েবলের নাম ব্যবহার করুন
- notebook চালানোর ক্রম সরলরৈখিক রাখুন (সেল ১ → ২ → ৩...)

### ফাইলের বিন্যাস

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## বিল্ড ও ডেপ্লয়মেন্ট

### ডকুমেন্টেশন তৈরি

এই রিপোজিটরিতে ডকুমেন্টেশনের জন্য Markdown ব্যবহার করা হয়:
- প্রতিটি পাঠের ফোল্ডারে README.md ফাইল
- রিপোজিটরির মূল ফোল্ডারে প্রধান README.md
- GitHub Actions-এর মাধ্যমে স্বয়ংক্রিয় অনুবাদ ব্যবস্থা

### CI/CD পাইপলাইন

অবস্থিত `.github/workflows/`:

1. **co-op-translator.yml** ৫০টিরও বেশি ভাষায় স্বয়ংক্রিয় অনুবাদ
2. **welcome-issue.yml** নতুন ইস্যু তৈরি করা ব্যক্তিদের স্বাগত জানায়
3. **welcome-pr.yml** নতুন পুল রিকোয়েস্ট অবদানকারীদের স্বাগত জানায়

### ডেপ্লয়মেন্ট

এটি একটি শিক্ষামূলক রিপোজিটরি—কোনো ডেপ্লয়মেন্ট প্রক্রিয়া নেই। ব্যবহারকারীরা:
1. রিপোজিটরিটি ফর্ক বা ক্লোন করুন
2. স্থানীয়ভাবে অথবা GitHub Codespaces-এ notebooks চালান
3. উদাহরণগুলো পরিবর্তন ও পরীক্ষা করে শিখুন

## পুল রিকোয়েস্টের নির্দেশিকা

### জমা দেওয়ার আগে

1. **আপনার পরিবর্তন পরীক্ষা করুন:**
   - প্রভাবিত notebooks সম্পূর্ণভাবে চালান
   - সব সেল ত্রুটি ছাড়াই চলে কি না যাচাই করুন
   - আউটপুটগুলো উপযুক্ত কি না পরীক্ষা করুন

2. **ডকুমেন্টেশন হালনাগাদ:**
   - নতুন ধারণা যোগ করলে README.md হালনাগাদ করুন
   - জটিল কোডের জন্য notebooks-এ মন্তব্য যোগ করুন
   - মার্কডাউন সেলে উদ্দেশ্য ব্যাখ্যা করা হয়েছে কি না নিশ্চিত করুন

3. **ফাইলের পরিবর্তন:**
   - কমিট করা এড়িয়ে চলুন `.env` ফাইল (ব্যবহার করুন `.env.example`)
   - কমিট করবেন না `venv/` অথবা `__pycache__/` ডিরেক্টরি
   - ধারণা বোঝাতে সহায়ক হলে notebook-এর আউটপুট রেখে দিন
   - অস্থায়ী ফাইল ও ব্যাকআপ notebook সরিয়ে ফেলুন (`*-backup.ipynb`)

### PR শিরোনামের ধরন

বর্ণনামূলক শিরোনাম ব্যবহার করুন:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### আবশ্যিক যাচাই

- notebooks ত্রুটিহীনভাবে চলা উচিত
- README ফাইল স্পষ্ট ও নির্ভুল হওয়া উচিত
- রিপোজিটরির বিদ্যমান কোডের ধরন অনুসরণ করুন
- অন্যান্য পাঠের সঙ্গে সামঞ্জস্য বজায় রাখুন

## অতিরিক্ত নোট

### সাধারণ সমস্যা

1. **Python সংস্করণের অমিল:**
   - Python 3.12+ ব্যবহার করা হচ্ছে নিশ্চিত করুন
   - কিছু প্যাকেজ পুরোনো সংস্করণে কাজ নাও করতে পারে
   - স্পষ্টভাবে Python সংস্করণ নির্দিষ্ট করতে ব্যবহার করুন `python3 -m venv` Python সংস্করণ

2. **পরিবেশ ভেরিয়েবল:**
   - সর্বদা তৈরি করুন `.env` থেকে `.env.example`
   - কমিট করবেন না `.env` ফাইল (এটি রয়েছে `.gitignore`)
   - সাইন ইন করুন `az login` কী ছাড়া Entra ID প্রমাণীকরণের জন্য

3. **প্যাকেজের দ্বন্দ্ব:**
   - একটি নতুন ভার্চুয়াল এনভায়রনমেন্ট ব্যবহার করুন
   - থেকে ইনস্টল করুন `requirements.txt` আলাদা আলাদা প্যাকেজ ইনস্টল করার বদলে
   - কিছু notebook-এর মার্কডাউন সেলে উল্লেখিত অতিরিক্ত প্যাকেজ প্রয়োজন হতে পারে

4. **Azure পরিষেবা:**
   - Azure AI পরিষেবার জন্য সক্রিয় সাবস্ক্রিপশন প্রয়োজন
   - কিছু বৈশিষ্ট্য নির্দিষ্ট অঞ্চলের জন্য
   - আপনার Azure OpenAI মডেল ডেপ্লয়মেন্টে Responses API সমর্থিত কি না নিশ্চিত করুন

### শেখার পথ

পাঠগুলো ধারাবাহিকভাবে শেখার প্রস্তাবিত ক্রম:
1. **00-course-setup** পরিবেশ সেটআপের জন্য এখান থেকে শুরু করুন
2. **01-intro-to-ai-agents** AI এজেন্টের মৌলিক ধারণা বুঝুন
3. **02-explore-agentic-frameworks** বিভিন্ন ফ্রেমওয়ার্ক সম্পর্কে জানুন
4. **03-agentic-design-patterns** মূল ডিজাইন প্যাটার্ন
5. সংখ্যা অনুযায়ী পরের পাঠগুলো ধারাবাহিকভাবে চালিয়ে যান

### ফ্রেমওয়ার্ক নির্বাচন

আপনার লক্ষ্য অনুযায়ী ফ্রেমওয়ার্ক ও রানটাইম বেছে নিন:
- **বেশির ভাগ ক্লাউড Python উদাহরণ**: Microsoft Agent Framework (MAF) সহ `FoundryChatClient`; `as_agent()` একটি ইন-প্রসেস এজেন্ট তৈরি করে।
- **ব্যতিক্রম**: কিছু নমুনা সরাসরি Azure OpenAI কল করে এবং Lesson 17-এ Foundry Local ব্যবহৃত হয়। পূর্বশর্ত জানতে সংশ্লিষ্ট পাঠের README দেখুন।
- **সার্ভার-সাইড প্রম্পট এজেন্ট** স্পষ্টভাবে এজেন্ট-সংস্করণ তৈরির কল প্রয়োজন। ফ্রেমওয়ার্ক কোড হোস্ট করা একটি আলাদা ডেপ্লয়মেন্ট ধাপ; Lesson 02 ও 16 দেখুন।

### সহায়তা নিন

- যোগ দিন [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- নির্দিষ্ট নির্দেশনার জন্য পাঠের README ফাইলগুলো দেখুন
- প্রধান [README.md](./README.md) কোর্সের সংক্ষিপ্ত বিবরণের জন্য
- দেখুন [Course Setup](./00-course-setup/README.md) বিস্তারিত সেটআপ নির্দেশনার জন্য

### অবদান

এটি একটি উন্মুক্ত শিক্ষামূলক প্রকল্প। অবদান স্বাগত:
- কোডের উদাহরণ উন্নত করুন
- মুদ্রণপ্রমাদ বা ত্রুটি ঠিক করুন
- ব্যাখ্যামূলক মন্তব্য যোগ করুন
- নতুন পাঠের বিষয় প্রস্তাব করুন
- অতিরিক্ত ভাষায় অনুবাদ করুন

দেখুন [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) বর্তমান প্রয়োজনের জন্য।

## প্রকল্প-নির্দিষ্ট তথ্য

### বহুভাষিক সমর্থন

এই রিপোজিটরিতে একটি স্বয়ংক্রিয় অনুবাদ ব্যবস্থা ব্যবহৃত হয়:
- ৫০টিরও বেশি ভাষা সমর্থিত
- অনুবাদগুলো `/translations/<lang-code>/` ডিরেক্টরিতে
- GitHub Actions ওয়ার্কফ্লো অনুবাদ হালনাগাদ সামলায়
- উৎস ফাইলগুলো রিপোজিটরির মূল ফোল্ডারে ইংরেজিতে রয়েছে

### পাঠের কাঠামো

প্রতিটি পাঠে একই ধরনের বিন্যাস অনুসরণ করা হয়:
1. লিংকসহ ভিডিওর থাম্বনেইল
2. লিখিত পাঠের বিষয়বস্তু (README.md)
3. একাধিক ফ্রেমওয়ার্কে কোডের নমুনা
4. শেখার লক্ষ্য ও পূর্বশর্ত
5. অতিরিক্ত শেখার রিসোর্সের লিংক

### কোড নমুনার নামকরণ

বিন্যাস: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` পাঠ ১, MAF Python
- `14-sequential.ipynb` পাঠ ১৪, MAF-এর উন্নত প্যাটার্ন
- `16-python-agent-framework.ipynb` পাঠ ১৬, প্রোডাকশনের কাস্টমার-সাপোর্ট এজেন্ট
- `17-local-agent-foundry-local.ipynb` পাঠ ১৭, Foundry Local + Qwen-সহ স্থানীয় এজেন্ট

### বিশেষ ডিরেক্টরি

- `translated_images/` অনুবাদের জন্য স্থানীয়কৃত ছবি
- `images/` ইংরেজি বিষয়বস্তুর মূল ছবি
- `.devcontainer/` VS Code ডেভেলপমেন্ট কনটেইনারের কনফিগারেশন
- `.github/` GitHub Actions ওয়ার্কফ্লো ও টেমপ্লেট

### নির্ভরতা

এর মূল প্যাকেজগুলো `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` Microsoft Agent Framework এবং কোর্স ইন্টিগ্রেশন
- `azure-ai-projects` Microsoft Foundry প্রকল্প ও এজেন্ট সংস্করণ
- `azure-identity` Azure প্রমাণীকরণ (AzureCliCredential)
- `azure-search-documents` Azure AI Search ইন্টিগ্রেশন
- `mcp[cli]` Model Context Protocol সমর্থন

ঐচ্ছিক দূরবর্তী A2A ক্লায়েন্ট ব্যবহার করে `agent-framework-a2a` এবং `a2a-sdk`আলাদাভাবে নির্দিষ্ট সংস্করণে পিন করা হয়েছে `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->