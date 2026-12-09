# পরিবর্তন-তালিকা

এর উল্লেখযোগ্য সব পরিবর্তন **নতুনদের জন্য AI এজেন্ট** কোর্সের এই ফাইলে নথিভুক্ত করা হয়েছে।

## [Released] — 2026-12-07

### যোগ করা হয়েছে

- **ব্যক্তিগত অ্যাকাউন্ট দিয়ে Azure-এ সাইন-ইন করার নির্দেশনা** এ [কোর্স সেটআপ](./00-course-setup/README.md)—এর মধ্যে রয়েছে টেন্যান্ট নির্বাচন, ঐচ্ছিকভাবে টেন্যান্ট নির্দিষ্ট করা, Foundry প্রজেক্টে অ্যাক্সেস, সেটআপ যাচাই এবং প্রমাণীকরণ-সংক্রান্ত সমস্যা সমাধান।
- **চালানোর উপযোগী Foundry প্রম্পট-এজেন্ট ও Copilot হারনেসের উদাহরণ** Lesson 02-এ, প্রম্পট, হোস্টেড এবং অন্যান্য Microsoft এজেন্টের ধরনগুলোর তুলনামূলক নির্দেশনার পাশাপাশি।
- **ঐচ্ছিক রিমোট A2A নির্ভরতা** এ [Lesson 11](./11-agentic-protocols/README.md)—এ, ডিফল্ট কোর্স ইনস্টলেশন থেকে আলাদা করে রাখা হয়েছে, কারণ এর ওয়ার্কফ্লো নোটবুকে একই প্রক্রিয়ার মধ্যে সহযোগিতা দেখানো হয়েছে।
- **Lesson 08-এর সমসাময়িক ভ্রমণের উদাহরণ সংশোধন করা হয়েছে** যাতে প্ল্যানারটি স্বতন্ত্রভাবে কাজ করে, স্ট্রিম করা প্রতিটি উত্তরকে তার এক্সিকিউটরের ID দিয়ে চিহ্নিত করা হয় এবং গাইডটি নোটবুকের fan-out গ্রাফের সঙ্গে মেলে ও কখন ধারাবাহিক নির্ভরতা ব্যবহার করতে হবে তা ব্যাখ্যা করে।

### পরিবর্তন করা হয়েছে

- **মূল README এবং** -এ কোর্সের সংক্ষিপ্ত পরিচিতি ও শেখার নির্দেশনা হালনাগাদ করা হয়েছে [স্টাডি গাইড](./STUDY_GUIDE.md)—এ Foundry, সরাসরি Azure OpenAI এবং স্থানীয় প্রোভাইডার ব্যবহারের পথগুলো স্পষ্ট করা হয়েছে এবং পাঠের পূর্বশর্তগুলোর লিংক দেওয়া হয়েছে।
- **Foundry-ভিত্তিক Python Agent Framework নোটবুকগুলোর প্রমাণীকরণ মানসম্মত করা হয়েছে** ঐচ্ছিক টেন্যান্ট নির্দিষ্টকরণ ও কার্যকর প্রি-ফ্লাইট যাচাইসহ Azure CLI ক্রেডেনশিয়াল ব্যবহারের জন্য। কোনো লাইভ Azure সেটিংস বা ক্রেডেনশিয়াল অন্তর্ভুক্ত করা হয়নি।
- **ডিফল্ট SDK নির্ভরতার নির্দিষ্ট সংস্করণগুলো হালনাগাদ করা হয়েছে** এবং ঐচ্ছিক A2A অ্যাডাপ্টার ও SDK আলাদাভাবে নথিভুক্ত করা হয়েছে `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Lesson 11-এর MCP সার্ভারকে MCP SDK 2.x-এ স্থানান্তর করা হয়েছে `MCPServer` API**, এবং এর সরাসরি ক্লায়েন্টকে হালনাগাদ করা হয়েছে `streamable_http_client`; Chainlit ডেমোর MCP 1.x নির্ভরতার সেট আলাদা করা হয়েছে। প্রোটোকল নমুনায় অবচিত সার্ভার-সূচিত স্যাম্পলিং বা লগিং বিজ্ঞপ্তি ছাড়াই অগ্রগতি ও তথ্য আহরণের উদাহরণ দেখানো হয়েছে।
- **স্মোক-টেস্টের অনুমোদনসংক্রান্ত নির্দেশনা সংশোধন করা হয়েছে** যাতে ডেভেলপারের Foundry User ভূমিকার পরিবর্তে ওয়ার্কলোড আইডেন্টিটির জন্য Foundry Agent Consumer ব্যবহার করা হয়।

### যাচাই ও সীমাবদ্ধতা

- বর্তমান রুট ও আলাদা Chainlit নির্ভরতার সেটগুলো সফলভাবে সমাধান করা হয়েছে `pip install --dry-run`; প্রকাশিত প্যাকেজ ইনডেক্স নিশ্চিত করেছে যে নির্দিষ্ট Agent Framework, Azure এবং MCP সংস্করণগুলোই সর্বশেষ।
- MCP ইভেন্ট-স্টোরের ছয়টি পরীক্ষা পাস করেছে। MCP SDK 2.3.0-এ একটি loopback ইন্টিগ্রেশন রান টুলগুলোর তালিকা দেখিয়েছে, তথ্য আহরণ গ্রহণ করেছে, সার্ভারের তিনটি টুলই চালিয়েছে এবং অগ্রগতির callback পেয়েছে; Agent Framework Core 1.26.0-এ স্থানীয় টেস্ট এজেন্ট ব্যবহার করেও সমসাময়িক ভ্রমণ গ্রাফটি পাস করেছে।
- এর আগে লাইভ যাচাইয়ে Python Agent Framework-এর দশটি মূল নোটবুক এবং Lesson 02-এর প্রম্পট-এজেন্ট ও হারনেসের উদাহরণ পরীক্ষা করা হয়েছিল; প্রমাণীকরণসংক্রান্ত পাঁচটি নির্দিষ্ট পরীক্ষাও পাস করেছিল। এই যাচাই বর্তমান নির্ভরতা হালনাগাদের আগের, তাই বর্তমান নির্দিষ্ট সংস্করণে প্রতিটি নোটবুক পাস করে—এটি প্রমাণ করে না।
- ঐচ্ছিক A2A প্যাকেজের জোড়াটি নির্ভরতা যাচাই ও স্থানীয় ক্লায়েন্ট তৈরির পরীক্ষায় পাস করেছে। রিমোট A2A আন্তঃকার্যক্ষমতা পরীক্ষা করা হয়নি।
- ব্যক্তিগত অ্যাকাউন্টে সাইন-ইন, হোস্টেড Foundry-তে কাজ চালানো, Azure-নির্ভর নোটবুক রান, Lesson 08-এর Bing সংযোগ ওয়ার্কফ্লো এবং হোস্টেড এজেন্ট ডিপ্লয়মেন্ট লাইভ পরীক্ষা করা হয়নি; Lesson 08-এর ওয়ার্কফ্লোটি স্থানীয় টেস্ট এজেন্ট দিয়ে পরীক্ষা করা হয়েছে।
- কোনো লাইভ প্রজেক্ট সেটিংস বা ক্রেডেনশিয়াল যোগ করা হয়নি, এবং অনুবাদ ফাইল পরিবর্তন করা হয়নি।

## [Released] — 2026-12-02

### যোগ করা হয়েছে

- **Microsoft এজেন্টের ধরনগুলোর সংক্ষিপ্ত পরিচিতি** এ [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot-এর ডিক্লারেটিভ/কাস্টম-ইঞ্জিন এজেন্ট এবং Microsoft Foundry-এর প্রম্পট, ভয়েস-ভিত্তিক প্রম্পট ও হোস্টেড এজেন্টের তুলনামূলক সারণি; Microsoft Copilot হারনেসের (প্রিভিউ) রানটাইম নির্দেশনা; একটি নির্বাচন-নির্দেশিকা এবং জ্ঞান যাচাইয়ের তিনটি প্রশ্ন।
- **পারস্পরিক লিংক** থেকে [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md)এবং [Lesson 16](./16-deploying-scalable-agents/README.md)—এর পাশাপাশি Lesson 12 ও 13-এর কনটেক্সট ইঞ্জিনিয়ারিং এবং মেমোরি বিষয়ের লিংক।

### পরিবর্তন করা হয়েছে

- **Lesson 02-এর সার্ভিসসংক্রান্ত নির্দেশনায়** এখন Microsoft Foundry Agent Service ব্যবহার করা হয়েছে (আগে Azure AI Agent Service নামে পরিচিত); সর্বত্র পাবলিক প্রিভিউ বলা হয়েছে—এমন বক্তব্য বাদ দেওয়া হয়েছে; কোর্সের V2 স্ট্যাককে লিগ্যাসি thread/run SDK উদাহরণ থেকে আলাদা করা হয়েছে এবং বর্তমান ডকুমেন্টেশনের লিংক দেওয়া হয়েছে।
- **Lesson 16-এর হোস্টিং নির্দেশনায়** এখন হোস্টেড এজেন্টে নিজস্ব অর্কেস্ট্রেশন পরিচালনা করা এবং প্রম্পট এজেন্টে Foundry-পরিচালিত অর্কেস্ট্রেশনের পার্থক্য স্পষ্ট করা হয়েছে। Microsoft Copilot হারনেস প্রিভিউ প্রোডাকশন ওয়ার্কলোডের জন্য সুপারিশ করা হয় না।
- **বর্তমান সোর্স অনুযায়ী সংশোধনের** মধ্যে রয়েছে সমর্থিত Microsoft 365 ডিক্লারেটিভ-এজেন্ট পরিস্থিতিতে প্রস্তাবিত প্রো-কোড পথ হিসেবে Work IQ Dev Tools এবং স্ট্যান্ডার্ড-হারনেস এজেন্ট থেকে হারনেস-চালিত এজেন্ট তৈরির Copilot Studio বিকল্প।

### নোট ও পরিচিত সীমাবদ্ধতা

- Foundry-এর ডিক্লারেটিভ ওয়ার্কফ্লো (প্রিভিউ) বন্ধ করা হয়েছে **১ ডিসেম্বর ২০২৬**; ; সংক্ষিপ্ত পরিচিতিতে Microsoft Agent Framework-এর কোড-ভিত্তিক অর্কেস্ট্রেশন ও স্থানান্তরের নির্দেশনা দেওয়া হয়েছে।
- যাচাই করা সোর্সের তারিখ **২ ডিসেম্বর ২০২৬**. কোড নমুনা, নোটবুক, নির্ভরতা এবং CI অপরিবর্তিত। মার্জ হওয়ার পর অনুবাদ ও অনূদিত ছবি Co-op Translator-এর জন্য রাখা হয়েছে।

## [Released] — 2026-07-14

এই রিলিজে কোর্স থেকে সদ্য অবচিত দুটি মডেল সরানো হয়েছে, বাকি Lesson নোটবুকগুলোকে স্থিতিশীল Microsoft Agent Framework API-তে স্থানান্তর করা হয়েছে এবং লাইভ Microsoft Foundry ডিপ্লয়মেন্টের বিপরীতে Python নোটবুকগুলো যাচাই করা হয়েছে।

### পরিবর্তন করা হয়েছে

- **অবচিত মডেল থেকে সরে আসা হয়েছে (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** দুটিই `gpt-4.1` এবং `gpt-4.1-mini` এখন অবচিত (প্রকাশিত অবসরের তারিখ **১৪ অক্টোবর ২০২৬**). কোর্সের প্রতিটি উল্লেখ বদলে (ডকুমেন্টেশন, `.env.example`, Python/.NET নোটবুক ও নমুনায়) অবচিত নয়—এমনটি ব্যবহার করা হয়েছে `gpt-5-mini`. Lesson 16-এর মডেল-রাউটিং উদাহরণে ছোট/এবং বড়র পার্থক্য দেখাতে `gpt-5-nano` (ছোট) ও `gpt-5-mini` (বড়)রাখা হয়েছে। তৃতীয় পক্ষের ভেন্ডর করা ফাইল ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), GitHub Models-এর ঐতিহাসিক লেখা এবং `azure-openai-to-responses` স্কিলের সক্ষমতা-সংক্রান্ত নোট ইচ্ছাকৃতভাবে অপরিবর্তিত রাখা হয়েছে।
- **Lesson 14-এর হ্যান্ডঅফ নোটবুক স্থিতিশীল API-তে স্থানান্তর করা হয়েছে.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) এখন ব্যবহার করে `agent_framework.orchestrations.HandoffBuilder` সহ `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`-ভিত্তিক স্ট্রিমিং, এবং `FoundryChatClient` (সরিয়ে দেওয়া প্রি-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` সিম্বলগুলোর পরিবর্তে).
- **Lesson 14-এর হিউম্যান-ইন-দ্য-লুপ নোটবুক স্থিতিশীল API-তে স্থানান্তর করা হয়েছে.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) এখন বিরতি দেয় `ctx.request_info(...)` + `@response_handler` (সরিয়ে দেওয়া `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)এর পরিবর্তে, `WorkflowBuilder(start_executor=..., output_executors=[...])`দিয়ে তৈরি করে, কাঠামোবদ্ধ আউটপুট চালায় `default_options={"response_format": ...}`দিয়ে এবং নোটবুকটি তত্ত্বাবধান ছাড়াই চালানোর জন্য স্ক্রিপ্ট করা উত্তর ব্যবহার করে (অবরুদ্ধ করার মতো নয় `input()`).
- **পরিবেশ কনফিগারেশন** ([.env.example](../../.env.example)): মডেল ডিপ্লয়মেন্টের নাম পরিবর্তন করে `gpt-5-mini`করা হয়েছে; যোগ করা হয়েছে `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16-এর রাউটিং) এবং আগে অনুপস্থিত থাকা `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15-এর ব্রাউজার-ব্যবহার).
- **নির্ভরতা** ([requirements.txt](../../requirements.txt)): নির্দিষ্ট সংস্করণ দেওয়া হয়েছে `agent-framework`, `agent-framework-foundry`, এবং `agent-framework-openai` তে `~=1.10.0` যাতে সেটটি সামঞ্জস্যপূর্ণ ও যাচাইকৃত হয় (1.11.0-এ এই পাঠগুলোতে ব্যবহৃত ইন্টারফেসে পরীক্ষামূলক, ভাঙন-ঘটাতে পারে এমন পরিবর্তন রয়েছে).

### নোট ও পরিচিত সীমাবদ্ধতা

- **লাইভ Microsoft Foundry-এর বিপরীতে যাচাই করা হয়েছে.** Python নোটবুকগুলো হেডলেসভাবে চালানো হয়েছে `nbconvert` ব্যবহার করে, `gpt-5-mini` (এবং `gpt-5-nano` Lesson 16-এর রাউটিংয়ের জন্য). আপনার নিজস্ব প্রজেক্টে এর সমতুল্য অবচিত নয় এমন মডেল ডিপ্লয় করুন; নোটবুকগুলো ডিপ্লয়মেন্টের নাম পড়ে `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **কিছু Lesson-এর জন্য এখনও অতিরিক্ত রিসোর্স প্রয়োজন.** Lesson 05-এর জন্য Azure AI Search দরকার; Lesson 08-এর Bing-grounding ওয়ার্কফ্লোর (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) জন্য Bing সংযোগ এবং Microsoft Foundry Agent Service-এর হোস্টেড টুল দরকার; Lesson 13-এর (Cognee) এবং Lesson 17-এর (Foundry Local) নিজস্ব রানটাইম প্রয়োজন।

## [Released] — 2026-07-13

এই রিলিজে ডিপ্লয়মেন্টের পরিসর সম্পূর্ণ করে এমন দুটি নতুন Lesson যোগ করা হয়েছে—এজেন্টকে Microsoft Foundry-তে বড় পরিসরে চালানো এবং একটি ওয়ার্কস্টেশনে সীমাবদ্ধ রাখা—এর পাশাপাশি একটি স্মোক-টেস্ট পাইপলাইন, হালনাগাদ কোর্স নেভিগেশন, শিক্ষার্থীদের নতুন স্কিল এবং আপডেট করা ব্র্যান্ডিং যোগ করা হয়েছে।

### যোগ করা হয়েছে

- **Lesson 16 — Microsoft Foundry দিয়ে স্কেলযোগ্য এজেন্ট ডিপ্লয় করা.** নতুন Lesson [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) এবং চালানোর উপযোগী নোটবুক [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) প্রোডাকশন-উপযোগী কাস্টমার-সাপোর্ট এজেন্ট তৈরি (টুল, RAG, মেমোরি, মডেল রাউটিং, রেসপন্স ক্যাশিং, মানুষের অনুমোদন, একটি মূল্যায়ন গেট এবং OpenTelemetry ট্রেসিংসহ), ডেভেলপমেন্ট/ডিপ্লয়মেন্ট/রানটাইমের Mermaid ডায়াগ্রাম, জ্ঞান যাচাই, অ্যাসাইনমেন্ট এবং চ্যালেঞ্জসহ।
- **Lesson 17 — Foundry Local ও Qwen দিয়ে স্থানীয় AI এজেন্ট তৈরি.** নতুন Lesson [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) এবং নোটবুক [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) সম্পূর্ণ ডিভাইসেই চলা একটি ইঞ্জিনিয়ারিং সহকারী তৈরি (Foundry Local-এর মাধ্যমে Qwen-এর ফাংশন কলিং, স্যান্ডবক্স করা ফাইল টুল, Chroma-সহ স্থানীয় RAG, ঐচ্ছিক স্থানীয় MCP)এবং স্থানীয়ভাবে চালানোর জন্য / স্থানীয়-RAG / টুল-কলিং ডায়াগ্রাম, জ্ঞান যাচাই, অ্যাসাইনমেন্ট এবং চ্যালেঞ্জসহ।
- **স্মোক-টেস্ট পাইপলাইন.** নতুন [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) ওয়ার্কফ্লো [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) এবং প্রতিটি পাঠের জন্য ক্যাটালগ যোগ করা হয়েছে [tests/](./tests/README.md) —এ, Lesson 01, 04, 05 ও 16-এর ডিপ্লয়যোগ্য এজেন্টের জন্য; প্রতিটি ক্যাটালগকে তার পাঠ ও হোস্টেড-এজেন্টের নামের সঙ্গে মিলিয়ে দেখানো একটি সূচি README-ও রয়েছে। Lesson 16-এ “স্মোক টেস্ট দিয়ে ডিপ্লয় করা এজেন্ট যাচাই” শীর্ষক অংশ যোগ করা হয়েছে; Lesson 01/04/এবং 05-এ ঐচ্ছিক স্মোক-টেস্টের নির্দেশনা যোগ করা হয়েছে।
- **শিক্ষার্থীদের স্কিল.** এর অধীনে নতুন Agent Skills `.agents/skills/`: [স্কেলযোগ্য-এজেন্ট-ডিপ্লয়](./.agents/skills/deploying-scalable-agents/SKILL.md), [স্থানীয়-AI-এজেন্ট](./.agents/skills/local-ai-agents/SKILL.md) (যা Lesson 16 ও 17-এর নির্দেশনাগুলোকে প্যাকেজ করে)এবং [কোর্স-নমুনা-পরীক্ষা](./.agents/skills/testing-course-samples/SKILL.md) (কীভাবে লাইভ Microsoft Foundry-এর বিপরীতে নোটবুকের নমুনাগুলো যাচাই করতে হয় / Azure OpenAI সেটআপ).
- **নোটবুক যাচাই রানার.** নতুন [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) যা Python-এর প্রতিটি নোটবুক হেডলেসভাবে চালায় `nbconvert` এবং PASS/FAIL ম্যাট্রিক্স (প্রিন্ট করে `results.json`). এটি স্বয়ংক্রিয়ভাবে রিপোর রুট ও Python শনাক্ত করে, কোর্সের বাইরের নোটবুক বাদ দেয় (`.venv`, `site-packages`, `translations`, স্কিল টেমপ্লেটের অ্যাসেট) এবং `.NET` ডিফল্টভাবে নোটবুক বাদ দেয়, আর সমর্থন করে `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, এবং `-Python`.
- **কোর্স নেভিগেশন.** যোগ করা হয়েছে: আগের/এবং পরের পাঠের লিংক Lesson 11–15-এ (যেগুলো আগে অনুপস্থিত ছিল) যাতে পুরো কোর্সটি দুই দিকেই 00 → 18 ধারায় যুক্ত হয়।
- **নতুন থাম্বনেইল.** Lesson 16 ও 17-এর থাম্বনেইল এবং রিপোর হালনাগাদ সামাজিক ছবি [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (এখন নতুন দুটি Lesson-এর প্রচার করছে এবং এতে রয়েছে `aka.ms/ai-agents-beginners` URL).
- **নির্ভরতা** ([requirements.txt](../../requirements.txt)): যোগ করা হয়েছে `foundry-local-sdk` এবং `chromadb` Lesson 17-এর জন্য।

### পরিবর্তন করা হয়েছে

- **মূল [README.md](./README.md)** -এর পাঠ-তালিকা: Lesson 16 ও 17-এর বিষয়বস্তুর লিংক এখন যুক্ত হয়েছে (আগে ছিল “শিগগির আসছে”); রিপোর ছবি আপডেট করা হয়েছে `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: পাঠভিত্তিক গাইড ও শেখার পথগুলোতে Lesson 16 ও 17 যোগ করা হয়েছে, এবং “ডিপ্লয় করা এজেন্ট স্মোক টেস্ট দিয়ে যাচাই” শীর্ষক অংশও যোগ করা হয়েছে।
- **[AGENTS.md](./AGENTS.md)**: পাঠের সংখ্যা/বিবরণ (00–18)হালনাগাদ করা হয়েছে; স্মোক-টেস্ট যাচাইয়ের অংশ এবং Lesson 16/17-এর নমুনার নামকরণের উদাহরণ যোগ করা হয়েছে।
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "“আগের পাঠ” এখন Lesson 17-এ নির্দেশ করে (আগে ছিল Lesson 15)এতে ধারাটি সম্পূর্ণ হয়েছে।
- **অবচিত নয় এমন মডেলগুলোর মডেল-রেফারেন্স মানসম্মত করা হয়েছে.** সব `gpt-4o` / `gpt-4o-mini` কোর্সজুড়ে থাকা রেফারেন্স (ডকুমেন্ট, `.env.example`, Python/.NET নোটবুক ও নমুনা) দিয়ে প্রতিস্থাপন করা হয়েছে `gpt-4.1-mini` — `gpt-4o` (সব সংস্করণ) ২০২৬ সালে অবসর নিচ্ছে। Lesson 16-এর মডেল-রাউটিং উদাহরণে ছোট/বড়টির সঙ্গে বৈপরীত্য দেখাতে `gpt-4.1-mini` (ছোট) এবং `gpt-4.1` (বড়)রাখা হয়েছে। Python নোটবুকগুলোতে এখন পরিবেশ ভেরিয়েবল থেকে মডেল নির্বাচন করা হয় (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) মডেলের নাম হার্ড-কোড না করে।

### নোট ও জ্ঞাত সীমাবদ্ধতা

- **অনুমোদন স্মোক-টেস্ট.** Azure OIDC সিক্রেট কনফিগার করুন (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) এবং workload identity-কে বরাদ্দ করুন **Foundry Agent Consumer** প্রতিটি লক্ষ্য এজেন্টে, অথবা একাধিক এজেন্ট পরীক্ষা করার সময় প্রজেক্ট পর্যায়ে। ওয়ার্কফ্লো পরিচয়ের ডেভেলপারের **Foundry User** ভূমিকার প্রয়োজন নেই। দেখুন [পরীক্ষার/README.md](./tests/README.md).
- **Lesson 17 শুধু স্থানীয়ভাবে চলে.** এতে Foundry Responses endpoint নেই, তাই স্মোক-টেস্ট অ্যাকশন প্রযোজ্য নয়; আপনার ওয়ার্কস্টেশনে নোটবুক চালিয়ে এটি যাচাই করুন।

## [Released] — 2026-07-06

এই রিলিজে কোর্সটিকে **Azure OpenAI Responses API**, পণ্যের নামকরণ মানসম্মত করে **Microsoft Foundry** এবং **Microsoft Agent Framework (MAF)**, -এ স্থানান্তর করা হয়েছে; GitHub Models অবসর নেওয়া হয়েছে, SDK সংস্করণ হালনাগাদ করা হয়েছে এবং স্থানীয় মডেল ও Foundry-তে অন্য ফ্রেমওয়ার্ক হোস্ট করার বিষয়ে নতুন বিষয়বস্তু যোগ করা হয়েছে।

### যোগ করা হয়েছে

- **মাইগ্রেশন স্কিল** — ইনস্টল করা হয়েছে [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (থেকে [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) এর অধীনে `.agents/skills/`এর রেফারেন্স ও স্ক্যানার স্ক্রিপ্টসহ।
- **Foundry Local (ডিভাইসে মডেল চালানো)** — নতুন “বিকল্প প্রোভাইডার: Foundry Local” বিভাগ [00-course-setup/README.md](./00-course-setup/README.md) ইনস্টলেশন (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`কীভাবে সংযুক্ত করতে হয় `FoundryLocalManager` Microsoft Agent Framework-এর সঙ্গে `OpenAIChatClient`.
- **LangChain হোস্ট করা / Microsoft Foundry-তে LangGraph এজেন্ট** — নতুন বিভাগ [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) এবং চালানো যায় এমন একটি নমুনা [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) যাতে ব্যবহার করা হয়েছে `langchain-azure-ai[hosting]` এবং `ResponsesHostServer` (প্রোটোকলটি `/responses` ভিত্তিতে)এর [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — “বাস্তব উদাহরণ: Microsoft Project Opal” শিরোনামের নতুন বিভাগ [15-browser-use/README.md](./15-browser-use/README.md) যেখানে Opal-কে এন্টারপ্রাইজের কম্পিউটার-ব্যবহারকারী এজেন্ট হিসেবে উপস্থাপন করে কোর্সের ধারণাগুলোর সঙ্গে সম্পর্ক দেখানো হয়েছে (মানব-নিয়ন্ত্রণ, আস্থা/নিরাপত্তা, পরিকল্পনা, Skills).
- **Lesson 02-এর দ্বিতীয় Python নমুনা** — যোগ করা হয়েছে [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (“পরিবর্তিত” অংশ দেখুন — আগের Semantic Kernel নোটবুক থেকে স্থানান্তর করা হয়েছে) এবং লেসনের README-তে এর লিংক দেওয়া হয়েছে।
- **মডেল ও প্রোভাইডার** বিভাগ যোগ করা হয়েছে [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### পরিবর্তিত

- **Chat Completions → Responses API (Python).** যে নমুনাগুলো সরাসরি মডেল কল করত, সেগুলো Chat Completions থেকে Responses API-তে স্থানান্তর করা হয়েছে (`client.responses.create(input=..., store=False)`, `resp.output_text`), ব্যবহার করে `OpenAI` স্থিতিশীল Azure OpenAI `/openai/v1/` এন্ডপয়েন্টের সঙ্গে ক্লায়েন্ট (নেই `api_version`)। প্রভাবিত নমুনাগুলোর মধ্যে রয়েছে:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — সম্পূর্ণ function-calling নির্দেশিকা (Responses ফরম্যাটে রূপান্তরিত টুল স্কিমা, টুলের ফলাফল ফেরত দেওয়া হয় `function_call_output`, `max_output_tokens`ইত্যাদি।).
- **GitHub Models → Azure OpenAI.** GitHub Models অবচিত হয়েছে (যা অবসর নেবে **জুলাই ২০২৬-এ**) এবং Responses API সমর্থন করে না। GitHub Models ব্যবহার করা সব কোডপথ Azure OpenAI-তে রূপান্তর করা হয়েছে / Python ও .NET-এর নমুনাজুড়ে Microsoft Foundry-তে:
  - Python: Lesson 08-এর ওয়ার্কফ্লো নোটবুক (`01`–`03`), Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + সহগামী `.md` ডকুমেন্ট এবং Lesson 08-এর dotNET ওয়ার্কফ্লো নোটবুকগুলো/`.md` (`01`–`03`) এখন ব্যবহার করে `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` সহ `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** আগের `02-semantic-kernel.ipynb` Azure OpenAI-সহ Microsoft Agent Framework ব্যবহার করার জন্য নতুন করে লেখা হয়েছে (Responses API) এবং নতুন নাম দেওয়া হয়েছে `02-python-agent-framework-azure-openai.ipynb`.
- **মানসম্মত করা হয়েছে `FoundryChatClient` + `as_agent`.** যে README ও নোটবুকের কোডে উল্লেখ ছিল `AzureAIProjectAgentProvider` সেগুলোকে Lesson 01 এবং ফ্রেমওয়ার্কের নিজস্ব নমুনায় ব্যবহৃত প্রামাণ্য প্যাটার্ন অনুযায়ী মানসম্মত করা হয়েছে: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` সহ `provider.as_agent(...)`Lesson 02–14-এর README ও নোটবুকজুড়ে হালনাগাদ করা হয়েছে (যেমন, Lesson 13-এর মেমোরি, Lesson 14-এর সব নোটবুক, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **পণ্যের নামকরণ.** ইংরেজি বিষয়বস্তুজুড়ে নামগুলো পরিবর্তন করা হয়েছে:
  - “Azure AI Foundry” / “Azure AI Studio” → **Microsoft Foundry**
  - “Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (অপরিবর্তিত: “Azure OpenAI”, “Azure AI Search”, “Azure AI Inference” এবং পরিবেশ-ভেরিয়েবলের নাম।)
- **নির্ভরতা** ([requirements.txt](../../requirements.txt)):
  - নির্দিষ্ট সংস্করণে স্থির করা হয়েছে `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - নির্দিষ্ট সংস্করণে স্থির করা হয়েছে `openai>=1.108.1` (Responses API-এর ন্যূনতম সংস্করণ).
  - সরিয়ে ফেলা হয়েছে `azure-ai-inference` (এটি শুধু স্থানান্তরিত GitHub Models নমুনাগুলোতে ব্যবহৃত হতো).
- **পরিবেশ কনফিগারেশন** ([.env.example](../../.env.example)): GitHub Models-এর ভেরিয়েবলগুলো সরানো হয়েছে (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)যোগ করা হয়েছে `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, এবং ঐচ্ছিক `AZURE_OPENAI_API_KEY`; Microsoft Foundry অনুযায়ী নামকরণ হালনাগাদ করা হয়েছে।
- **ডকুমেন্টেশন** — হালনাগাদ করা হয়েছে [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)এবং [STUDY_GUIDE.md](./STUDY_GUIDE.md) উপরের বিষয়গুলোর জন্য (সেটআপের পরিবেশ ভেরিয়েবল, যাচাইকরণ স্নিপেট, প্রোভাইডার-সংক্রান্ত নির্দেশনা ও নামকরণ).

### সরানো হয়েছে

- সেটআপ ডকুমেন্ট থেকে GitHub Models-এর পরিচিতিমূলক ধাপ ও পরিবেশ ভেরিয়েবল (যেগুলোর বদলে এসেছে Azure OpenAI / Microsoft Foundry).

### নিরাপত্তা / গোপনীয়তা (সবার সঙ্গে শেয়ার করা বিষয়বস্তু পরিষ্কার করা)

- Jupyter নোটবুকের এক্সিকিউশন আউটপুট মুছে ফেলা হয়েছে, যেখানে ফাঁস হয়েছিল প্রকৃত **Azure সাবস্ক্রিপশন আইডি**, রিসোর্স গ্রুপের / রিসোর্সের নাম ও Bing সংযোগ আইডি, পাশাপাশি ডেভেলপারের **স্থানীয় ফাইলের পাথ ও ব্যবহারকারীর নাম**, এখানে:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- যাচাই করা হয়েছে যে ট্র্যাক করা ইংরেজি বিষয়বস্তুতে কোনো API কী, টোকেন, সাবস্ক্রিপশন আইডি বা ব্যক্তিগত পাথ অবশিষ্ট নেই (যে `GITHUB_TOKEN` রেফারেন্সগুলো রয়ে গেছে, সেগুলো হলো ওয়ার্কফ্লোতে GitHub Actions টোকেন এবং Lesson 11-এর সেটআপে GitHub MCP server PAT—দুটিই বৈধ এবং GitHub Models-এর সঙ্গে সম্পর্কিত নয়).

### নোট ও জ্ঞাত সীমাবদ্ধতা

- **চালানো হয়নি/কম্পাইল করা হয়নি.** এগুলো API/ও নামকরণের নির্ভুলতা হালনাগাদ করা শিক্ষামূলক নমুনা; লাইভ Azure রিসোর্সে চালানো হয়নি এবং এই পরিবেশে .NET নমুনাগুলো কম্পাইল করা হয়নি। আপনার নিজস্ব Microsoft Foundry / Azure OpenAI ডিপ্লয়মেন্টে যাচাই করুন।
- **মডেল ডিপ্লয়মেন্টে Responses API সমর্থন থাকতে হবে.** যেমন একটি ডিপ্লয়মেন্ট ব্যবহার করুন `gpt-4.1-mini`, `gpt-4.1`, অথবা একটি `gpt-5.x` মডেল। পুরোনো মডেলগুলো Responses-এর মূল কার্যকারিতা সমর্থন করে, তবে সব ফিচার নয়।
- **Agent framework-এর সংস্করণ.** নমুনাগুলো সর্বশেষ MAF-কে লক্ষ্য করে (`>=1.10.0`)। এজেন্ট তৈরির প্রামাণ্য কলটি হলো `client.as_agent(...)`; ফ্রেমওয়ার্কের প্রকাশিত ডকুমেন্টেশন ও ইনস্টল করা বিল্ডের সঙ্গে API যাচাই করা হয়েছে। অন্য সংস্করণ নির্দিষ্ট করে ব্যবহার করলে, মেথডটি পাওয়া যায় কি না নিশ্চিত করুন (`as_agent` এর বিপরীতে `create_agent`).
- **Lesson 08-এর ওয়ার্কফ্লো নোটবুক 04** ইচ্ছাকৃতভাবে ব্যবহার করে `AzureAIAgentClient` (থেকে `agent-framework-azure-ai`) কারণ এটি Microsoft Foundry Agent Service-এর হোস্ট করা টুল ব্যবহার করে (Bing grounding, code interpreter); এটি ইতিমধ্যেই Responses-ভিত্তিক।
- **..NET-এর ডিফল্ট ডিপ্লয়মেন্ট.** Lesson 08-এর .NET ওয়ার্কফ্লো নমুনার দুটিতে আগে একটি নির্দিষ্ট মডেল হার্ড-কোড করা ছিল; এখন ডিফল্ট হিসেবে ব্যবহৃত হয় `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)। কোনো নমুনা যদি মাল্টিমোডাল/ভিশন ইনপুটের ওপর নির্ভর করে, তাহলে সেট করুন `AZURE_OPENAI_DEPLOYMENT` উপযুক্ত একটি মডেলে।
- **Foundry Local** OpenAI-সামঞ্জস্যপূর্ণ **Chat Completions** এন্ডপয়েন্ট দেয় এবং স্থানীয় ডেভেলপমেন্টের জন্য তৈরি; Azure OpenAI ব্যবহার করুন / সম্পূর্ণ Responses API ফিচারসমূহের জন্য Microsoft Foundry।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->