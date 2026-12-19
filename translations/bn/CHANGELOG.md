# পরিবর্তন-তালিকা

এর উল্লেখযোগ্য সব পরিবর্তন **নতুনদের জন্য AI এজেন্ট** কোর্সের এই ফাইলে নথিভুক্ত করা হয়েছে।

## [Released] — 2026-12-07

### যোগ করা হয়েছে

- **ব্যক্তিগত অ্যাকাউন্ট দিয়ে Azure-এ সাইন-ইন করার নির্দেশনা** এ [কোর্স সেটআপ](./00-course-setup/README.md)—এর মধ্যে রয়েছে টেন্যান্ট নির্বাচন, ঐচ্ছিক টেন্যান্ট পিনিং, Foundry প্রকল্পে প্রবেশাধিকার, সেটআপ যাচাই এবং প্রমাণীকরণ-সংক্রান্ত সমস্যা সমাধান।
- **চালানো যায় এমন Foundry prompt-agent ও Copilot harness উদাহরণ** Lesson 02-এ যোগ করা হয়েছে; পাশাপাশি prompt, hosted এবং অন্যান্য Microsoft এজেন্টের ধরনগুলোর তুলনা-সংক্রান্ত নির্দেশনাও রয়েছে।
- **ঐচ্ছিক দূরবর্তী A2A নির্ভরতা** এ [Lesson 11](./11-agentic-protocols/README.md)যোগ করা হয়েছে; এর workflow notebook-এ প্রক্রিয়ার ভেতরে সহযোগিতা দেখানো হয়েছে বলে এগুলোকে ডিফল্ট কোর্স ইনস্টলেশন থেকে আলাদা রাখা হয়েছে।
- **Lesson 08-এর সমসাময়িক ভ্রমণ উদাহরণটি সংশোধন করা হয়েছে** যাতে planner স্বতন্ত্রভাবে কাজ করে, স্ট্রিম করা প্রতিটি উত্তর executor ID দিয়ে চিহ্নিত হয়, এবং নির্দেশিকাটি notebook-এর fan-out graph-এর সঙ্গে মেলে ও কখন sequential dependency ব্যবহার করতে হবে তা ব্যাখ্যা করে।

### পরিবর্তন করা হয়েছে

- **কোর্সের হালনাগাদ পরিচিতি ও শেখার নির্দেশনা** মূল README এবং [অধ্যয়ন নির্দেশিকা](./STUDY_GUIDE.md)তে; এতে Foundry, সরাসরি Azure OpenAI এবং স্থানীয় প্রদানকারীর পথগুলো স্পষ্ট করা হয়েছে এবং পাঠের পূর্বশর্তের লিংক যোগ করা হয়েছে।
- **Foundry-ভিত্তিক Python Agent Framework notebook-গুলোর প্রমাণীকরণ একরূপ করা হয়েছে** ঐচ্ছিক টেন্যান্ট নির্দিষ্টকরণ এবং কার্যকর প্রাক্‌-যাচাইসহ Azure CLI শংসাপত্র ব্যবহার করে। কোনো সক্রিয় Azure সেটিংস বা শংসাপত্র অন্তর্ভুক্ত করা হয়নি।
- **ডিফল্ট SDK নির্ভরতার সংস্করণ-পিন হালনাগাদ করা হয়েছে** এবং ঐচ্ছিক A2A adapter ও SDK আলাদাভাবে নথিভুক্ত করা হয়েছে `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Lesson 11-এর MCP সার্ভারকে MCP SDK 2.x-এ স্থানান্তর করা হয়েছে `MCPServer` API-তে**, এর সরাসরি client হালনাগাদ করা হয়েছে `streamable_http_client`এবং Chainlit ডেমোর MCP 1.x নির্ভরতার সেট আলাদা রাখা হয়েছে। প্রোটোকল নমুনায় অবচিত সার্ভার-সূচিত sampling বা logging notification ছাড়া progress ও elicitation দেখানো হয়েছে।
- **smoke-test-এর অনুমোদন নির্দেশনা সংশোধন করা হয়েছে** যাতে workload identity-র জন্য ডেভেলপারের Foundry User ভূমিকার পরিবর্তে Foundry Agent Consumer ব্যবহার করা হয়।

### যাচাইকরণ ও সীমাবদ্ধতা

- বর্তমান root এবং বিচ্ছিন্ন Chainlit নির্ভরতার সেটগুলো সফলভাবে সমাধান হয়েছে `pip install --dry-run`; প্রকাশিত package index-গুলো নিশ্চিত করেছে যে পিন করা Agent Framework, Azure এবং MCP সংস্করণগুলো সর্বশেষ।
- MCP event-store-এর ছয়টি পরীক্ষা পাস করেছে। MCP SDK 2.3.0-এ loopback integration চালিয়ে tools তালিকাভুক্ত হয়েছে, elicitation গ্রহণ করেছে, তিনটি সার্ভার টুলই চালিয়েছে এবং progress callback পেয়েছে; সমসাময়িক travel graph-টিও স্থানীয় test agent ব্যবহার করে Agent Framework Core 1.26.0-এ পাস করেছে।
- এর আগে সরাসরি যাচাইকরণে মূল Python Agent Framework-এর দশটি notebook এবং Lesson 02-এর prompt-agent ও harness উদাহরণ অন্তর্ভুক্ত ছিল; প্রমাণীকরণ-নির্দিষ্ট পাঁচটি পরীক্ষাও পাস করেছিল। এটি বর্তমান নির্ভরতা হালনাগাদের আগের কাজ, তাই বর্তমান পিনে প্রতিটি notebook পাস করে—এটি প্রমাণ করে না।
- ঐচ্ছিক A2A package জুটি নির্ভরতা পরীক্ষা এবং স্থানীয় client নির্মাণে পাস করেছে। দূরবর্তী A2A আন্তঃকার্যকারিতা পরীক্ষা করা হয়নি।
- ব্যক্তিগত অ্যাকাউন্টে সাইন-ইন, hosted Foundry চালানো, Azure-সমর্থিত notebook চালানো, Lesson 08-এর Bing সংযোগ workflow এবং hosted-agent deployment সরাসরি পরীক্ষা করা হয়নি; Lesson 08-এর workflow স্থানীয় test agent দিয়ে চালানো হয়েছে।
- কোনো সক্রিয় প্রকল্পের সেটিংস বা শংসাপত্র যোগ করা হয়নি, এবং অনুবাদ ফাইল পরিবর্তন করা হয়নি।

## [Released] — 2026-12-02

### যোগ করা হয়েছে

- **Microsoft এজেন্টের ধরনসমূহের পরিচিতি** এ [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot declarative/custom engine agent এবং Microsoft Foundry prompt, voice-based prompt ও hosted agent-এর তুলনামূলক সারণি; Microsoft Copilot harness (প্রিভিউ) রানটাইম নির্দেশনা; বেছে নেওয়ার নির্দেশিকা এবং জ্ঞান যাচাইয়ের তিনটি প্রশ্ন।
- **পারস্পরিক লিংক** থেকে [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md)এবং [Lesson 16](./16-deploying-scalable-agents/README.md)এর সঙ্গে, পাশাপাশি Lesson 12 ও 13-এর context engineering এবং memory-র লিংক।

### পরিবর্তন করা হয়েছে

- **Lesson 02-এর পরিষেবা-সংক্রান্ত নির্দেশনা** এখন Microsoft Foundry Agent Service ব্যবহার করে (যা আগে Azure AI Agent Service নামে পরিচিত ছিল); সর্বত্র প্রযোজ্য public-preview বিবৃতি বাদ দেওয়া হয়েছে, কোর্সের V2 stack-কে legacy thread/run SDK উদাহরণ থেকে আলাদা করা হয়েছে, এবং বর্তমান ডকুমেন্টেশনের লিংক যোগ করা হয়েছে।
- **Lesson 16-এর hosting নির্দেশনা** এখন hosted agent-এ নিজে orchestration পরিচালনা করা এবং prompt agent-এ Foundry-পরিচালিত orchestration-এর পার্থক্য স্পষ্ট করে। Microsoft Copilot harness প্রিভিউ production workload-এর জন্য সুপারিশ করা হয় না।
- **বর্তমান উৎস অনুযায়ী সংশোধন** সমর্থিত Microsoft 365 declarative-agent পরিস্থিতির জন্য সুপারিশকৃত pro-code পথ হিসেবে Work IQ Dev Tools এবং standard-harness agent থেকে harness-চালিত agent তৈরির Copilot Studio বিকল্প অন্তর্ভুক্ত।

### নোট ও পরিচিত সীমাবদ্ধতা

- Foundry declarative workflow (প্রিভিউ) বন্ধ হয়েছে **১ ডিসেম্বর ২০২৬-এ**; পরিচিতিতে Microsoft Agent Framework-এর code-based orchestration এবং স্থানান্তর-সংক্রান্ত নির্দেশনার লিংক রয়েছে।
- উৎসগুলো যাচাই করা হয়েছে **২ ডিসেম্বর ২০২৬-এ**. কোড নমুনা, notebook, নির্ভরতা এবং CI অপরিবর্তিত। অনুবাদ ও অনূদিত ছবি merge-এর পর Co-op Translator-এর জন্য রাখা হয়েছে।

## [Released] — 2026-07-14

এই রিলিজে কোর্সটিকে সদ্য অবচিত হওয়া দুটি model থেকে সরানো হয়েছে, বাকি Lesson notebook-গুলোকে স্থিতিশীল Microsoft Agent Framework API-তে স্থানান্তর করা হয়েছে, এবং সরাসরি Microsoft Foundry deployment-এর বিপরীতে Python notebook-গুলো যাচাই করা হয়েছে।

### পরিবর্তন করা হয়েছে

- **অবচিত model ব্যবহার বন্ধ (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** দুটিই `gpt-4.1` এবং `gpt-4.1-mini` এখন অবচিত (প্রকাশিত অবসরের তারিখ **১৪ অক্টোবর ২০২৬**). কোর্সে থাকা প্রতিটি উল্লেখ প্রতিস্থাপন করা হয়েছে (ডকুমেন্টেশন, `.env.example`Python/.NET notebook ও নমুনা) অবচিত নয় এমন `gpt-5-mini`দিয়ে। Lesson 16-এর model-routing উদাহরণে ছোট/ও বড়-এর তুলনা রাখা হয়েছে, যেখানে ব্যবহৃত হয়েছে `gpt-5-nano` (ছোট) এবং `gpt-5-mini` (বড়). তৃতীয় পক্ষের অন্তর্ভুক্ত ফাইল ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), ঐতিহাসিক GitHub Models লেখা এবং `azure-openai-to-responses` skill-এর সক্ষমতা-সংক্রান্ত নোট ইচ্ছাকৃতভাবে অপরিবর্তিত রাখা হয়েছে।
- **Lesson 14-এর handoff notebook স্থিতিশীল API-তে স্থানান্তর করা হয়েছে.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) এখন ব্যবহার করে `agent_framework.orchestrations.HandoffBuilder` সহ `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`-ভিত্তিক streaming, এবং `FoundryChatClient` (অপসারিত pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` চিহ্নগুলোর পরিবর্তে).
- **Lesson 14-এর human-in-the-loop notebook স্থিতিশীল API-তে স্থানান্তর করা হয়েছে.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) এখন বিরতি দেয় `ctx.request_info(...)` + `@response_handler` (অপসারিত `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)এর পরিবর্তে; তৈরি করা হয়েছে `WorkflowBuilder(start_executor=..., output_executors=[...])`দিয়ে, structured output পরিচালিত হয় `default_options={"response_format": ...}`দিয়ে, এবং notebook-টি স্বয়ংক্রিয়ভাবে চালানোর জন্য scripted উত্তর ব্যবহার করা হয়েছে (কোনো বাধাদানকারী `input()`).
- **পরিবেশ কনফিগারেশন** ([.env.example](../../.env.example))-এ model deployment-এর নাম পরিবর্তন করা হয়েছে `gpt-5-mini`; যোগ করা হয়েছে `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16-এর routing) এবং আগে অনুপস্থিত `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15-এর browser-use).
- **নির্ভরতা** ([requirements.txt](../../requirements.txt)): পিন করা হয়েছে `agent-framework`, `agent-framework-foundry`এবং `agent-framework-openai` এ `~=1.10.0` একটি সামঞ্জস্যপূর্ণ, যাচাইকৃত সেটের জন্য (1.11.0-তে এই পাঠগুলোতে ব্যবহৃত interface-গুলোতে পরীক্ষামূলক, ভাঙন-সৃষ্টিকারী পরিবর্তন রয়েছে).

### নোট ও পরিচিত সীমাবদ্ধতা

- **সরাসরি Microsoft Foundry-এর বিপরীতে যাচাই করা হয়েছে.** Python notebook-গুলো headless পদ্ধতিতে চালানো হয়েছে `nbconvert` ব্যবহার করে Microsoft Foundry প্রকল্পের বিপরীতে, যেখানে ব্যবহৃত হয়েছে `gpt-5-mini` (এবং `gpt-5-nano` Lesson 16-এর routing-এর জন্য). নিজের প্রকল্পে সমতুল্য অবচিত নয় এমন model deploy করুন; notebook-গুলো deployment-এর নাম পড়ে `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **কিছু পাঠের জন্য এখনও অতিরিক্ত সংস্থান দরকার.** Lesson 05-এ Azure AI Search দরকার; Lesson 08-এর Bing-grounding workflow-এ (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) একটি Bing connection এবং Microsoft Foundry Agent Service-এর hosted tool দরকার; Lesson 13-এ (Cognee) এবং Lesson 17-এ (Foundry Local) এর নিজস্ব runtime দরকার।

## [Released] — 2026-07-13

এই রিলিজে deployment-এর পরিসর সম্পূর্ণ করে এমন দুটি নতুন পাঠ যোগ হয়েছে—Microsoft Foundry পর্যন্ত agent-কে প্রসারিত করা এবং একক workstation-এ সীমিত করা—এছাড়া রয়েছে smoke-test pipeline, হালনাগাদ কোর্স নেভিগেশন, শিক্ষার্থীদের জন্য নতুন skill এবং আপডেট করা ব্র্যান্ডিং।

### যোগ করা হয়েছে

- **Lesson 16 — Microsoft Foundry দিয়ে স্কেলযোগ্য Agent Deploy করা.** নতুন পাঠ [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) এবং চালানো যায় এমন notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) একটি production customer-support agent তৈরি করা (tools, RAG, memory, model routing, response caching, human approval, evaluation gate এবং OpenTelemetry tracing)সহ development/deployment/runtime Mermaid diagram, জ্ঞান যাচাই, একটি assignment এবং একটি challenge।
- **Lesson 17 — Foundry Local ও Qwen দিয়ে স্থানীয় AI Agent তৈরি.** নতুন পাঠ [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) এবং notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) সম্পূর্ণ ডিভাইসেই চলা একটি engineering assistant তৈরি করা (Foundry Local-এর মাধ্যমে Qwen function calling, sandbox-এ সীমাবদ্ধ file tool, Chroma দিয়ে স্থানীয় RAG, ঐচ্ছিক স্থানীয় MCP)সহ শুধু স্থানীয় / স্থানীয়-RAG / tool-calling diagram, জ্ঞান যাচাই, একটি assignment এবং একটি challenge।
- **Smoke-test pipeline.** নতুন [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) এবং এর পাশাপাশি পাঠভিত্তিক catalog [tests/](./tests/README.md) Lesson 01, 04, 05 ও 16-এর deploy করা যায় এমন agent-এর জন্য; প্রতিটি catalog-কে তার পাঠ ও hosted-agent নামের সঙ্গে যুক্ত করা একটি index README-সহ। Lesson 16-এ “Smoke Test দিয়ে Deploy করা Agent যাচাই” বিভাগ যোগ হয়েছে; Lesson 01/04/ও 05-এ ঐচ্ছিক smoke-test নির্দেশক যোগ হয়েছে।
- **শিক্ষার্থীদের skill.** এর অধীনে নতুন Agent Skill `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (যা Lesson 16 ও 17-এর নির্দেশনা প্যাকেজ করে)এবং [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (যা সরাসরি Microsoft Foundry-এর বিপরীতে notebook নমুনা যাচাই করার পদ্ধতি / Azure OpenAI সেটআপ).
- **Notebook যাচাইয়ের runner.** নতুন [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) যা প্রতিটি Python notebook headless পদ্ধতিতে চালায় `nbconvert` এবং PASS/FAIL-এর সারণি দেখায় (এছাড়াও `results.json`)এটি স্বয়ংক্রিয়ভাবে repo root ও Python শনাক্ত করে, কোর্সের বাইরের notebook বাদ দেয় (`.venv`, `site-packages`, `translations`, skill template-এর সম্পদ) এবং `.NET` ডিফল্টভাবে notebook বাদ দেয়, এবং সমর্থন করে `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`এবং `-Python`.
- **কোর্স নেভিগেশন.** যোগ করা হয়েছে Previous/Lesson 11–15-এ Next lesson-এর লিংক (যা আগে অনুপস্থিত ছিল) যাতে পুরো কোর্সটি দুই দিকেই 00 → 18 ক্রমানুসারে যুক্ত থাকে।
- **নতুন thumbnail.** Lesson 16 ও 17-এর জন্য lesson thumbnail, এবং হালনাগাদ repository social image [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (যাতে এখন দুটি নতুন পাঠ এবং `aka.ms/ai-agents-beginners` URL প্রচার করা হচ্ছে).
- **নির্ভরতা** ([requirements.txt](../../requirements.txt)): যোগ করা হয়েছে `foundry-local-sdk` এবং `chromadb` Lesson 17-এর জন্য।

### পরিবর্তন করা হয়েছে

- **মূল [README.md](./README.md)** পাঠের সারণি: Lesson 16 ও 17 এখন তাদের বিষয়বস্তুর লিংক দেয় (যেগুলো আগে “শীঘ্রই আসছে” ছিল); repository image-এর সংস্করণ বাড়িয়ে করা হয়েছে `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: পাঠভিত্তিক নির্দেশিকা ও শেখার পথগুলোতে Lesson 16 ও 17 যোগ করা হয়েছে, এবং “Smoke Test দিয়ে Deploy করা Agent যাচাই” বিভাগ যুক্ত হয়েছে।
- **[AGENTS.md](./AGENTS.md)**: পাঠের সংখ্যা হালনাগাদ করা হয়েছে/বিবরণ (00–18)এবং smoke-testing যাচাইয়ের বিভাগ ও Lesson 16/ও 17-এর নমুনার নামকরণের উদাহরণ যোগ করা হয়েছে।
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Previous Lesson” এখন Lesson 17-এ নির্দেশ করে (আগে যা ছিল Lesson 15), ফলে ধারাবাহিকতা সম্পূর্ণ হয়েছে।
- **অপ্রচলিত নয় এমন মডেলগুলোর জন্য মডেল রেফারেন্স মানসম্মত করা হয়েছে.** সব `gpt-4o` / `gpt-4o-mini` কোর্সজুড়ে থাকা রেফারেন্স (ডকুমেন্টেশন, `.env.example`, Python/.NET নোটবুক ও নমুনা) দিয়ে `gpt-4.1-mini` — `gpt-4o` (সব সংস্করণ) 2026 সালে অবসরে যাচ্ছে। Lesson 16-এর মডেল-রাউটিং উদাহরণে ছোট/বড়টির সঙ্গে তুলনা দেখাতে `gpt-4.1-mini` (ছোট) এবং `gpt-4.1` (বড়)। Python নোটবুকগুলো এখন পরিবেশ ভেরিয়েবল থেকে মডেল নির্বাচন করে (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) মডেলের নাম হার্ডকোড করার পরিবর্তে।

### নোট ও পরিচিত সীমাবদ্ধতা

- **অনুমোদন স্মোক-টেস্ট.** Azure OIDC সিক্রেট কনফিগার করুন (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) এবং ওয়ার্কলোড আইডেন্টিটিকে বরাদ্দ করুন **Foundry Agent Consumer** প্রতিটি লক্ষ্য এজেন্টে, অথবা একাধিক এজেন্ট পরীক্ষা করার সময় প্রজেক্ট-স্কোপে। ওয়ার্কফ্লো আইডেন্টিটির ডেভেলপারের **Foundry User** ভূমিকা প্রয়োজন নেই। দেখুন [পরীক্ষার/README.md](./tests/README.md).
- **Lesson 17 শুধু লোকাল ব্যবহারের জন্য.** এতে Foundry Responses endpoint নেই, তাই স্মোক-টেস্ট অ্যাকশন প্রযোজ্য নয়; আপনার ওয়ার্কস্টেশনে নোটবুক চালিয়ে এটি যাচাই করুন।

## [Released] — 2026-07-06

এই রিলিজে কোর্সটি স্থানান্তর করা হয়েছে **Azure OpenAI Responses API**, পণ্যের নাম মানসম্মত করা হয়েছে **Microsoft Foundry** এবং **Microsoft Agent Framework (MAF)**, GitHub Models-এর ব্যবহার বন্ধ করা হয়েছে, SDK সংস্করণগুলো হালনাগাদ করা হয়েছে, এবং লোকাল মডেল ও Foundry-তে অন্যান্য ফ্রেমওয়ার্ক হোস্ট করার বিষয়ে নতুন বিষয়বস্তু যোগ করা হয়েছে।

### যোগ করা হয়েছে

- **মাইগ্রেশন স্কিল** — ইনস্টল করা হয়েছে [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (থেকে [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) এর অধীনে `.agents/skills/`, এর রেফারেন্স এবং স্ক্যানার স্ক্রিপ্টসহ।
- **Foundry Local (ডিভাইসেই মডেল চালানো)** — "বিকল্প প্রোভাইডার: Foundry Local" নামে নতুন বিভাগ [00-course-setup/README.md](./00-course-setup/README.md) ইনস্টলেশন সম্পর্কে (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`এবং সংযোগ স্থাপনের পদ্ধতি `FoundryLocalManager` এর মাধ্যমে Microsoft Agent Framework-এর সঙ্গে `OpenAIChatClient`.
- **LangChain হোস্ট করা / Microsoft Foundry-তে LangGraph এজেন্ট** — নতুন বিভাগ [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) এছাড়াও চালানোর উপযোগী নমুনা [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) যা ব্যবহার করে `langchain-azure-ai[hosting]` এবং `ResponsesHostServer` (প্রোটোকল `/responses` প্রোটোকল), এর ভিত্তিতে [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — "বাস্তব উদাহরণ: Microsoft Project Opal" নামে নতুন বিভাগ [15-browser-use/README.md](./15-browser-use/README.md) Opal-কে এন্টারপ্রাইজ-পর্যায়ের কম্পিউটার-ব্যবহারকারী এজেন্ট হিসেবে তুলে ধরে এবং কোর্সের ধারণাগুলোর সঙ্গে এর সম্পর্ক দেখায় (মানুষের তত্ত্বাবধান, আস্থা/নিরাপত্তা, পরিকল্পনা, Skills).
- **Lesson 02-এর দ্বিতীয় Python নমুনা** — যোগ করা হয়েছে [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) ("পরিবর্তিত" দেখুন — আগের Semantic Kernel নোটবুক থেকে স্থানান্তর করা হয়েছে) এবং লেসনের README-তে এর লিংক যোগ করা হয়েছে।
- **মডেল ও প্রোভাইডার** বিভাগ যোগ করা হয়েছে [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### পরিবর্তিত

- **Chat Completions → Responses API (Python).** যেসব নমুনা সরাসরি মডেলকে কল করত, সেগুলো Chat Completions থেকে Responses API-তে স্থানান্তর করা হয়েছে (`client.responses.create(input=..., store=False)`, `resp.output_text`), ব্যবহার করে `OpenAI` স্থিতিশীল Azure OpenAI `/openai/v1/` এন্ডপয়েন্ট (নেই `api_version`)। প্রভাবিত নমুনাগুলোর মধ্যে রয়েছে:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — সম্পূর্ণ function-calling নির্দেশিকা (টুলের স্কিমা Responses ফরম্যাটে রূপান্তরিত করা হয়েছে, টুলের ফলাফল ফেরত দেওয়া হয়েছে `function_call_output`, `max_output_tokens`, ইত্যাদি।).
- **GitHub Models → Azure OpenAI.** GitHub Models অপ্রচলিত ঘোষণা করা হয়েছে (যার ব্যবহার বন্ধ হবে **জুলাই 2026-এ**) এবং এটি Responses API সমর্থন করে না। GitHub Models-এর সব কোড পথ Azure OpenAI-তে রূপান্তর করা হয়েছে / Python ও .NET-এর নমুনাজুড়ে Microsoft Foundry:
  - Python: Lesson 08-এর ওয়ার্কফ্লো নোটবুকগুলো (`01`–`03`), Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + সংশ্লিষ্ট `.md` ডকুমেন্টেশন, এবং Lesson 08-এর dotNET ওয়ার্কফ্লো নোটবুকগুলো/`.md` (`01`–`03`) এখন ব্যবহার করে `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` এর সঙ্গে `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** আগের `02-semantic-kernel.ipynb` Microsoft Agent Framework ও Azure OpenAI ব্যবহার করার জন্য পুনর্লিখন করা হয়েছে (Responses API) এবং নাম পরিবর্তন করে রাখা হয়েছে `02-python-agent-framework-azure-openai.ipynb`.
- **মানসম্মত করা হয়েছে `FoundryChatClient` + `as_agent`.** README ও নোটবুকের কোডে উল্লেখিত `AzureAIProjectAgentProvider` Lesson 01 এবং ফ্রেমওয়ার্কের নিজস্ব নমুনায় ব্যবহৃত প্রামাণ্য ধরন অনুযায়ী মানসম্মত করা হয়েছে: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` এর সঙ্গে `provider.as_agent(...)`। Lesson 02–14-এর README ও নোটবুকজুড়ে হালনাগাদ করা হয়েছে (যেমন, Lesson 13-এর মেমরি, Lesson 14-এর সব নোটবুক, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **পণ্যের নাম.** ইংরেজি বিষয়বস্তুজুড়ে নাম পরিবর্তন করা হয়েছে:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (অপরিবর্তিত: "Azure OpenAI", "Azure AI Search", "Azure AI Inference", এবং পরিবেশ ভেরিয়েবলের নাম।)
- **নির্ভরতা** ([requirements.txt](../../requirements.txt)):
  - নির্দিষ্ট সংস্করণে স্থির করা হয়েছে `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - নির্দিষ্ট সংস্করণে স্থির করা হয়েছে `openai>=1.108.1` (Responses API-এর জন্য সর্বনিম্ন সংস্করণ).
  - সরানো হয়েছে `azure-ai-inference` (এটি শুধু স্থানান্তরিত GitHub Models নমুনাগুলোতে ব্যবহৃত হতো).
- **পরিবেশ কনফিগারেশন** ([.env.example](../../.env.example)): GitHub Models-এর ভেরিয়েবলগুলো সরানো হয়েছে (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)যোগ করা হয়েছে `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, এবং ঐচ্ছিক `AZURE_OPENAI_API_KEY`; নাম Microsoft Foundry অনুযায়ী হালনাগাদ করা হয়েছে।
- **ডকুমেন্টেশন** — হালনাগাদ করা হয়েছে [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), এবং [STUDY_GUIDE.md](./STUDY_GUIDE.md) উপরের বিষয়গুলোর জন্য (সেটআপের পরিবেশ ভেরিয়েবল, যাচাইকরণ স্নিপেট, প্রোভাইডার নির্দেশিকা, নামকরণ).

### সরানো হয়েছে

- সেটআপ ডকুমেন্টেশন থেকে GitHub Models-এর অনবোর্ডিং ধাপ ও পরিবেশ ভেরিয়েবল (Azure OpenAI দ্বারা প্রতিস্থাপিত / Microsoft Foundry).

### নিরাপত্তা / গোপনীয়তা (সর্বজনীন শেয়ারিং-সংক্রান্ত পরিচ্ছন্নতা)

- Jupyter নোটবুকের এক্সিকিউশন আউটপুট থেকে ফাঁস হওয়া বাস্তব **Azure subscription ID**, resource-group / রিসোর্সের নাম এবং Bing connection ID, পাশাপাশি ডেভেলপারের **লোকাল ফাইলের পথ ও ব্যবহারকারীর নাম**, এগুলোতে:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- যাচাই করা হয়েছে যে ট্র্যাক করা ইংরেজি বিষয়বস্তুতে কোনো API কী, টোকেন, subscription ID বা ব্যক্তিগত পথ অবশিষ্ট নেই (যে `GITHUB_TOKEN` রেফারেন্সগুলো অবশিষ্ট আছে, সেগুলো হলো ওয়ার্কফ্লোতে GitHub Actions টোকেন এবং Lesson 11 সেটআপে GitHub MCP server PAT — দুটিই বৈধ এবং GitHub Models-এর সঙ্গে সম্পর্কিত নয়).

### নোট ও পরিচিত সীমাবদ্ধতা

- **চালানো হয়নি/কম্পাইল করা হয়নি.** এগুলো API/নামকরণের যথার্থতা হালনাগাদ করা শিক্ষামূলক নমুনা; এগুলো লাইভ Azure রিসোর্সের বিরুদ্ধে চালানো হয়নি, এবং এই পরিবেশে .NET নমুনাগুলো কম্পাইল করা হয়নি। আপনার নিজস্ব Microsoft Foundry / Azure OpenAI ডিপ্লয়মেন্টের বিরুদ্ধে যাচাই করুন।
- **মডেল ডিপ্লয়মেন্টে Responses API সমর্থিত হতে হবে.** এ ধরনের ডিপ্লয়মেন্ট ব্যবহার করুন `gpt-4.1-mini`, `gpt-4.1`, অথবা একটি `gpt-5.x` মডেল। পুরোনো মডেলগুলো Responses-এর মূল কার্যকারিতা সমর্থন করে, তবে সব ফিচার নয়।
- **এজেন্ট-ফ্রেমওয়ার্ক সংস্করণ.** নমুনাগুলো সর্বশেষ MAF-কে লক্ষ্য করে (`>=1.10.0`)। এজেন্ট তৈরির প্রামাণ্য কলটি হলো `client.as_agent(...)`; ফ্রেমওয়ার্কের প্রকাশিত ডকুমেন্টেশন এবং ইনস্টল করা বিল্ডের বিপরীতে API-গুলো যাচাই করা হয়েছে। আপনি অন্য সংস্করণ নির্দিষ্ট করলে, মেথডটি উপলভ্য কি না তা নিশ্চিত করুন (`as_agent` এর পরিবর্তে `create_agent`).
- **Lesson 08-এর workflow notebook 04** ইচ্ছাকৃতভাবে ব্যবহার করে `AzureAIAgentClient` (থেকে `agent-framework-azure-ai`) কারণ এটি Microsoft Foundry Agent Service-এর হোস্ট করা টুল ব্যবহার করে (Bing grounding, code interpreter); এটি আগে থেকেই Responses-ভিত্তিক।
- **..NET-এর ডিফল্ট ডিপ্লয়মেন্ট.** Lesson 08-এর দুটি dotNET ওয়ার্কফ্লো নমুনায় আগে নির্দিষ্ট একটি মডেল হার্ডকোড করা ছিল; এখন ডিফল্ট হিসেবে ব্যবহৃত হয় `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)। কোনো নমুনা মাল্টিমোডাল/ভিশন ইনপুটের ওপর নির্ভর করলে, সেট করুন `AZURE_OPENAI_DEPLOYMENT` উপযুক্ত একটি মডেলে।
- **Foundry Local** OpenAI-সামঞ্জস্যপূর্ণ একটি **Chat Completions** এন্ডপয়েন্ট দেয় এবং লোকাল ডেভেলপমেন্টের জন্য তৈরি; Azure OpenAI ব্যবহার করুন / সম্পূর্ণ Responses API ফিচার সেটের জন্য Microsoft Foundry।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->