---
name: microsoft-docs
---
# Microsoft Docs

Microsoft প্রযুক্তি ইকোসিস্টেমের জন্য গবেষণা দক্ষতা। learn.microsoft.com এবং এর বাইরের ডকুমেন্টেশন কভার করে (VS Code, GitHub, Aspire, Agent Framework রিপোজিটরি).

---

## ডিফল্ট: Microsoft Learn MCP

এই টুলগুলো ব্যবহার করুন **learn.microsoft.com-এর সবকিছুর জন্য** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows এবং আরও অনেক কিছু। Microsoft ডকুমেন্টেশন-সংক্রান্ত অধিকাংশ প্রশ্নের জন্য এটিই প্রধান টুল।

| টুল | উদ্দেশ্য |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.com-এ ধারণা, গাইড, টিউটোরিয়াল ও কনফিগারেশন খুঁজুন |
| `microsoft_code_sample_search` | Learn ডকুমেন্টেশন থেকে কার্যকর কোডের উদাহরণ খুঁজুন। পাস করুন `language` (`python`, `csharp`ইত্যাদি।) সেরা ফলাফলের জন্য |
| `microsoft_docs_fetch` | নির্দিষ্ট URL থেকে সম্পূর্ণ পৃষ্ঠার বিষয়বস্তু পান (যখন সার্চের উদ্ধৃতাংশ যথেষ্ট নয়) |

ব্যবহার করুন `microsoft_docs_fetch` সম্পূর্ণ টিউটোরিয়াল, সব কনফিগারেশন বিকল্প দরকার হলে, অথবা সার্চের উদ্ধৃতাংশ কেটে গেলে অনুসন্ধানের পরে এটি ব্যবহার করুন।

---

## ব্যতিক্রম: কখন অন্য টুল ব্যবহার করবেন

নিচের বিভাগগুলো রয়েছে **বাইরে** learn.microsoft.com-এর। এর বদলে নির্দিষ্ট টুলটি ব্যবহার করুন।

### Aspire — Aspire MCP Server ব্যবহার করুন (অগ্রাধিকারযোগ্য) অথবা Context7

Aspire ডকুমেন্টেশন রয়েছে **aspire.dev-এ**, Learn-এ নয়। আপনার Aspire CLI সংস্করণের ওপর নির্ভর করে সেরা টুলটি বেছে নিন:

**CLI 13.2+** (প্রস্তাবিত) — Aspire MCP server-এ অন্তর্নির্মিত ডকুমেন্টেশন সার্চ টুল রয়েছে:

| MCP টুল | বিবরণ |
|----------|-------------|
| `list_docs` | aspire.dev থেকে উপলভ্য সব ডকুমেন্টেশনের তালিকা দেয় |
| `search_docs` | aspire.dev-এর বিষয়বস্তুতে ওজনযুক্ত লেক্সিক্যাল সার্চ |
| `get_doc` | স্লাগ দিয়ে নির্দিষ্ট ডকুমেন্ট আনে |

এগুলো Aspire CLI 13.2-এ অন্তর্ভুক্ত ([PR #14028](https://github.com/microsoft/aspire/pull/14028))-এ। আপডেট করতে: `aspire update --self --channel daily`.

**CLI 13.1** — MCP server ইন্টিগ্রেশন খোঁজার সুবিধা দেয় (`list_integrations`, `get_integration_docs`) তবে **নয়** ডকুমেন্টেশন সার্চ। বিকল্প হিসেবে Context7 ব্যবহার করুন:

| লাইব্রেরি ID | ব্যবহারের ক্ষেত্র |
|---|---|
| `/microsoft/aspire.dev` | প্রধান — গাইড, ইন্টিগ্রেশন, CLI রেফারেন্স, ডিপ্লয়মেন্ট |
| `/microsoft/aspire` | রানটাইম সোর্স — API-এর অভ্যন্তরীণ বিষয়, বাস্তবায়নের বিবরণ |
| `/communitytoolkit/aspire` | কমিউনিটি ইন্টিগ্রেশন — Go, Java, Node.js, Ollama |

### VS Code — Context7 ব্যবহার করুন

VS Code ডকুমেন্টেশন রয়েছে **code.visualstudio.com-এ**, Learn-এ নয়।

| লাইব্রেরি ID | ব্যবহারের ক্ষেত্র |
|---|---|
| `/websites/code_visualstudio` | ব্যবহারকারীর ডকুমেন্টেশন — সেটিংস, বৈশিষ্ট্য, ডিবাগিং, রিমোট ডেভেলপমেন্ট |
| `/websites/code_visualstudio_api` | এক্সটেনশন API — webview, TreeView, কমান্ড, অবদানের পয়েন্ট |

### GitHub — Context7 ব্যবহার করুন

GitHub ডকুমেন্টেশন রয়েছে **docs.github.com-এ** এবং **cli.github.com-এ**.

| লাইব্রেরি ID | ব্যবহারের ক্ষেত্র |
|---|---|
| `/websites/github_en` | Actions, API, রিপো, নিরাপত্তা, প্রশাসন, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) কমান্ড ও ফ্ল্যাগ |

### Agent Framework — Learn MCP + Context7 ব্যবহার করুন

Agent Framework-এর টিউটোরিয়ালগুলো learn.microsoft.com-এ রয়েছে (ব্যবহার করুন `microsoft_docs_search`), তবে **GitHub রিপোতে** API-স্তরের এমন বিস্তারিত তথ্য রয়েছে যা প্রায়ই প্রকাশিত ডকুমেন্টেশনের চেয়ে এগিয়ে থাকে—বিশেষ করে DevUI REST API রেফারেন্স, CLI বিকল্প এবং .NET ইন্টিগ্রেশনের ক্ষেত্রে।

| লাইব্রেরি ID | ব্যবহারের ক্ষেত্র |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | টিউটোরিয়াল — DevUI গাইড, ট্রেসিং, ওয়ার্কফ্লো অর্কেস্ট্রেশন |
| `/microsoft/agent-framework` | API-এর বিস্তারিত তথ্য — DevUI REST এন্ডপয়েন্ট, CLI ফ্ল্যাগ, প্রমাণীকরণ, .NET `AddDevUI`/`MapDevUI` |

**DevUI টিপ:** কীভাবে করতে হয় এমন গাইডের জন্য Learn ওয়েবসাইট সোর্সে, তারপর API-স্তরের নির্দিষ্ট তথ্যের জন্য রিপো সোর্সে অনুসন্ধান করুন (এন্ডপয়েন্ট স্কিমা, প্রক্সি কনফিগারেশন, প্রমাণীকরণ টোকেন).

---

## Context7 সেটআপ

Context7-এর যেকোনো কোয়েরির জন্য প্রথমে লাইব্রেরি ID নির্ধারণ করুন (প্রতি সেশনে একবার):

1. কল করুন `mcp_context7_resolve-library-id` প্রযুক্তির নাম দিয়ে
2. কল করুন `mcp_context7_query-docs` ফেরত পাওয়া লাইব্রেরি ID এবং একটি নির্দিষ্ট কোয়েরি দিয়ে

---

## কার্যকর কোয়েরি লেখা

নির্দিষ্টভাবে বলুন — সংস্করণ, উদ্দেশ্য এবং ভাষা অন্তর্ভুক্ত করুন:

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

প্রাসঙ্গিক তথ্য দিন:
- **সংস্করণ** প্রাসঙ্গিক হলে (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **কাজের উদ্দেশ্য** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **ভাষা** বহুভাষিক ডকুমেন্টেশনের জন্য (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->