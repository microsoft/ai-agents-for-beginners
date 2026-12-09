# নতুনদের জন্য AI এজেন্ট - একটি কোর্স

![নতুনদের জন্য AI এজেন্ট](../../translated_images/bn/repo-thumbnailv3.917487e234b90100.webp)

## AI এজেন্ট তৈরি শুরু করতে আপনার যা জানা দরকার, তা শেখানোর একটি কোর্স

[![GitHub লাইসেন্স](https://img.shields.io/github/license/microsoft/ai-agents-for-beginners.svg)](https://github.com/microsoft/ai-agents-for-beginners/blob/master/LICENSE?WT.mc_id=academic-105485-koreyst)
[![GitHub অবদানকারী](https://img.shields.io/github/contributors/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/graphs/contributors/?WT.mc_id=academic-105485-koreyst)
[![GitHub ইস্যু](https://img.shields.io/github/issues/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/issues/?WT.mc_id=academic-105485-koreyst)
[![GitHub পুল রিকোয়েস্ট](https://img.shields.io/github/issues-pr/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/pulls/?WT.mc_id=academic-105485-koreyst)
[![পুল রিকোয়েস্ট স্বাগতম](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com?WT.mc_id=academic-105485-koreyst)

### 🌐 বহু-ভাষা সমর্থন

#### [Co-op Translator](https://github.com/Azure/co-op-translator) দিয়ে রক্ষণাবেক্ষণ করা অনুবাদ

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[আরবি](../ar/README.md) | [বাংলা](./README.md) | [বুলগেরীয়](../bg/README.md) | [বার্মিজ (মিয়ানমার)](../my/README.md) | [চীনা (সরলীকৃত)](../zh-CN/README.md) | [চীনা (ঐতিহ্যবাহী, হংকং)](../zh-HK/README.md) | [চীনা (ঐতিহ্যবাহী, ম্যাকাও)](../zh-MO/README.md) | [চীনা (ঐতিহ্যবাহী, তাইওয়ান)](../zh-TW/README.md) | [ক্রোয়েশীয়](../hr/README.md) | [চেক](../cs/README.md) | [ড্যানিশ](../da/README.md) | [ডাচ](../nl/README.md) | [এস্তোনীয়](../et/README.md) | [ফিনিশ](../fi/README.md) | [ফরাসি](../fr/README.md) | [জার্মান](../de/README.md) | [গ্রিক](../el/README.md) | [হিব্রু](../he/README.md) | [হিন্দি](../hi/README.md) | [হাঙ্গেরীয়](../hu/README.md) | [ইন্দোনেশীয়](../id/README.md) | [ইতালীয়](../it/README.md) | [জাপানি](../ja/README.md) | [কন্নড়](../kn/README.md) | [খমের](../km/README.md) | [কোরীয়](../ko/README.md) | [লিথুয়ানীয়](../lt/README.md) | [মালয়](../ms/README.md) | [মালয়ালম](../ml/README.md) | [মারাঠি](../mr/README.md) | [নেপালি](../ne/README.md) | [নাইজেরীয় পিজিন](../pcm/README.md) | [নরওয়েজীয়](../no/README.md) | [ফারসি (ফার্সি)](../fa/README.md) | [পোলিশ](../pl/README.md) | [পর্তুগিজ (ব্রাজিল)](../pt-BR/README.md) | [পর্তুগিজ (পর্তুগাল)](../pt-PT/README.md) | [পাঞ্জাবি (গুরুমুখী)](../pa/README.md) | [রোমানীয়](../ro/README.md) | [রুশ](../ru/README.md) | [সার্বীয় (সিরিলিক)](../sr/README.md) | [স্লোভাক](../sk/README.md) | [স্লোভেনীয়](../sl/README.md) | [স্প্যানিশ](../es/README.md) | [সোয়াহিলি](../sw/README.md) | [সুইডিশ](../sv/README.md) | [তাগালগ (ফিলিপিনো)](../tl/README.md) | [তামিল](../ta/README.md) | [তেলুগু](../te/README.md) | [থাই](../th/README.md) | [তুর্কি](../tr/README.md) | [ইউক্রেনীয়](../uk/README.md) | [উর্দু](../ur/README.md) | [ভিয়েতনামি](../vi/README.md)

> **স্থানীয়ভাবে ক্লোন করতে পছন্দ করেন?**
>
> এই রিপোজিটরিতে ৫০টিরও বেশি ভাষার অনুবাদ রয়েছে, যা ডাউনলোডের আকার উল্লেখযোগ্যভাবে বাড়িয়ে দেয়। অনুবাদ ছাড়া ক্লোন করতে sparse checkout ব্যবহার করুন:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/ai-agents-for-beginners.git
> cd ai-agents-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/ai-agents-for-beginners.git
> cd ai-agents-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> এতে অনেক দ্রুত ডাউনলোডের মাধ্যমে কোর্সটি সম্পূর্ণ করার জন্য প্রয়োজনীয় সবকিছু পাবেন।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**আরও ভাষার বিকল্পের জন্য, [Co-op Translator-এর সমর্থিত ভাষাগুলো](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) দেখুন।**

[![GitHub পর্যবেক্ষক](https://img.shields.io/github/watchers/microsoft/ai-agents-for-beginners.svg?style=social&label=Watch)](https://GitHub.com/microsoft/ai-agents-for-beginners/watchers/?WT.mc_id=academic-105485-koreyst)
[![GitHub ফর্ক](https://img.shields.io/github/forks/microsoft/ai-agents-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/ai-agents-for-beginners/network/?WT.mc_id=academic-105485-koreyst)
[![GitHub স্টার](https://img.shields.io/github/stars/microsoft/ai-agents-for-beginners.svg?style=social&label=Star)](https://GitHub.com/microsoft/ai-agents-for-beginners/stargazers/?WT.mc_id=academic-105485-koreyst)

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/ATgtXmAS5D)](https://discord.com/invite/ATgtXmAS5D)


## 🌱 শুরু করা

এই কোর্সে AI এজেন্ট তৈরির মৌলিক বিষয়গুলো নিয়ে পাঠ রয়েছে। প্রতিটি পাঠে আলাদা একটি বিষয় শেখানো হয়, তাই আপনার পছন্দমতো যেকোনো জায়গা থেকে শুরু করুন!

এই কোর্সে বহু-ভাষা সমর্থন রয়েছে। আমাদের [উপলভ্য ভাষাগুলো এখানে](#-multi-language-support) দেখুন। 

আপনি যদি একটি প্রস্তাবিত শেখার পথ এবং প্রতিটি পাঠের পর্যালোচনার জন্য নির্দেশনা চান, তাহলে [অধ্যয়ন নির্দেশিকা](./STUDY_GUIDE.md) দেখুন।

জেনারেটিভ AI মডেল দিয়ে প্রথমবার কাজ শুরু করলে, আমাদের [নতুনদের জন্য জেনারেটিভ AI](https://aka.ms/genai-beginners) কোর্সটি দেখুন, যেখানে GenAI দিয়ে তৈরির ওপর ২১টি পাঠ রয়েছে।

কোড চালাতে এই রিপোতে [স্টার (🌟) দিতে](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) এবং [রিপোটির ফর্ক তৈরি করতে](https://github.com/microsoft/ai-agents-for-beginners/fork) ভুলবেন না।

### অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হন, আপনার প্রশ্নের উত্তর পান

AI এজেন্ট তৈরি করতে গিয়ে আটকে গেলে বা কোনো প্রশ্ন থাকলে, [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord)-এর আমাদের নির্দিষ্ট Discord চ্যানেলে যোগ দিন।

### আপনার যা প্রয়োজন 

এই কোর্সের প্রতিটি পাঠে কোডের উদাহরণ রয়েছে, যা code_samples ফোল্ডারে পাওয়া যাবে। নিজের কপি তৈরি করতে আপনি [এই রিপোটি ফর্ক করতে পারেন](https://github.com/microsoft/ai-agents-for-beginners/fork)।  

প্রধান Python নোটবুকগুলো আপনার Jupyter কার্নেলে Microsoft Agent Framework এজেন্ট চালায় এবং Microsoft Foundry প্রজেক্টে Responses API কল করে। নোটবুক চালালে কোনো এজেন্ট ডিপ্লয় হয় না। পরবর্তী পাঠগুলোতে managed prompt এজেন্ট এবং নিজের কোডকে hosted agent হিসেবে ডিপ্লয় করা নিয়ে আলোচনা করা হয়েছে।

- [Microsoft Foundry](https://aka.ms/ai-agents-beginners/ai-foundry) — ক্লাউড উদাহরণগুলোর জন্য Azure সাবস্ক্রিপশন প্রয়োজন। ব্যক্তিগত Microsoft অ্যাকাউন্ট ব্যবহার করা যাবে; কাজ বা শিক্ষাপ্রতিষ্ঠানের অ্যাকাউন্ট এবং নতুন tenant প্রয়োজন নেই। সাইন-ইন ও প্রজেক্ট অ্যাক্সেসের জন্য [কোর্স সেটআপ](./00-course-setup/README.md) দেখুন।

এই কোর্সে Microsoft-এর নিম্নলিখিত AI Agent ফ্রেমওয়ার্ক ও পরিষেবাগুলো ব্যবহার করা হয়েছে:

- [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/agent-framework/overview/)
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

কিছু কোডের উদাহরণ [MiniMax](https://platform.minimaxi.com/)-এর মতো বিকল্প OpenAI-সামঞ্জস্যপূর্ণ প্রোভাইডারকেও সমর্থন করে, যা বড়-প্রসঙ্গের মডেল (সর্বোচ্চ 204K টোকেন পর্যন্ত) সরবরাহ করে। কনফিগারেশনের বিস্তারিত জানতে [কোর্স সেটআপ](./00-course-setup/README.md) দেখুন।

এই কোর্সের কোড চালানো সম্পর্কে আরও জানতে [কোর্স সেটআপ](./00-course-setup/README.md) দেখুন।

## 🙏 সাহায্য করতে চান?

আপনার কি কোনো পরামর্শ আছে বা বানান কিংবা কোডে কোনো ভুল পেয়েছেন? [একটি ইস্যু জমা দিন](https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst) অথবা [একটি পুল রিকোয়েস্ট তৈরি করুন](https://github.com/microsoft/ai-agents-for-beginners/pulls?WT.mc_id=academic-105485-koreyst)



## 📂 প্রতিটি পাঠে রয়েছে

- README-তে লিখিত পাঠ এবং যেখানে উপলভ্য সেখানে ভিডিও
- Python এবং/অথবা .NET কোডের উদাহরণ; ক্লাউডের জন্য বেশিরভাগ Python উদাহরণে Microsoft Foundry-এর সঙ্গে Microsoft Agent Framework ব্যবহার করা হয়েছে
- শেখা চালিয়ে যাওয়ার জন্য অতিরিক্ত সংস্থানের লিংক


## 🗃️ পাঠসমূহ

| **পাঠ**                                   | **লেখা ও কোড**                                    | **ভিডিও**                                                  | **অতিরিক্ত শেখা**                                                                     |
|----------------------------------------------|----------------------------------------------------|------------------------------------------------------------|----------------------------------------------------------------------------------------|
| AI এজেন্ট ও এজেন্ট ব্যবহারের ক্ষেত্র পরিচিতি       | [লিংক](./01-intro-to-ai-agents/README.md)          | [ভিডিও](https://youtu.be/3zgm60bXmQk?si=z8QygFvYQv-9WtO1)  | [লিংক](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI এজেন্টিক ফ্রেমওয়ার্ক অন্বেষণ              | [লিংক](./02-explore-agentic-frameworks/README.md)  | [ভিডিও](https://youtu.be/ODwF-EZo_O8?si=Vawth4hzVaHv-u0H)  | [লিংক](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI এজেন্টিক ডিজাইন প্যাটার্ন বোঝা     | [লিংক](./03-agentic-design-patterns/README.md)     | [ভিডিও](https://youtu.be/m9lM8qqoOEA?si=BIzHwzstTPL8o9GF)  | [লিংক](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| টুল ব্যবহারের ডিজাইন প্যাটার্ন                      | [লিংক](./04-tool-use/README.md)                    | [ভিডিও](https://youtu.be/vieRiPRx-gI?si=2z6O2Xu2cu_Jz46N)  | [লিংক](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| এজেন্টিক RAG                                  | [লিংক](./05-agentic-rag/README.md)                 | [ভিডিও](https://youtu.be/WcjAARvdL7I?si=gKPWsQpKiIlDH9A3)  | [লিংক](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| বিশ্বাসযোগ্য AI এজেন্ট তৈরি               | [লিংক](./06-building-trustworthy-agents/README.md) | [ভিডিও](https://youtu.be/iZKkMEGBCUQ?si=jZjpiMnGFOE9L8OK ) | [লিংক](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| পরিকল্পনা ডিজাইন প্যাটার্ন                      | [লিংক](./07-planning-design/README.md)             | [ভিডিও](https://youtu.be/kPfJ2BrBCMY?si=6SC_iv_E5-mzucnC)  | [লিংক](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| বহু-এজেন্ট ডিজাইন প্যাটার্ন                   | [লিংক](./08-multi-agent/README.md)                 | [ভিডিও](https://youtu.be/V6HpE9hZEx0?si=rMgDhEu7wXo2uo6g)  | [লিংক](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| মেটাকগনিশন ডিজাইন প্যাটার্ন                 | [লিংক](./09-metacognition/README.md)               | [ভিডিও](https://youtu.be/His9R6gw6Ec?si=8gck6vvdSNCt6OcF)  | [লিংক](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| প্রোডাকশনে AI এজেন্ট                      | [লিংক](./10-ai-agents-production/README.md)        | [ভিডিও](https://youtu.be/l4TP6IyJxmQ?si=31dnhexRo6yLRJDl)  | [লিংক](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| এজেন্টিক প্রোটোকল ব্যবহার (MCP, A2A এবং NLWeb) | [লিংক](./11-agentic-protocols/README.md)           | [ভিডিও](https://youtu.be/X-Dh9R3Opn8)                                 | [লিংক](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| AI এজেন্টের জন্য কনটেক্সট ইঞ্জিনিয়ারিং            | [লিংক](./12-context-engineering/README.md)         | [ভিডিও](https://youtu.be/F5zqRV7gEag)                                 | [লিংক](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| এজেন্টিক মেমরি পরিচালনা                      | [লিংক](./13-agent-memory/README.md)     |      [ভিডিও](https://youtu.be/QrYbHesIxpw?si=vZkVwKrQ4ieCcIPx)                                                      |                                                                                        |
| Microsoft Agent Framework অন্বেষণ                         | [লিংক](./14-microsoft-agent-framework/README.md)                            |                                                            |                                                                                        |
| কম্পিউটার ব্যবহারের এজেন্ট তৈরি (CUA)           | [লিংক](./15-browser-use/README.md)     |                                                            | [লিংক](https://docs.browser-use.com/examples/templates/playwright-integration)         |
| স্কেলযোগ্য এজেন্ট ডিপ্লয় করা                    | [লিংক](./16-deploying-scalable-agents/README.md) |                                                    | [লিংক](https://learn.microsoft.com/azure/foundry/agents/overview)                      |
| স্থানীয় AI এজেন্ট তৈরি                     | [লিংক](./17-creating-local-ai-agents/README.md)  |                                                    | [লিংক](https://learn.microsoft.com/azure/foundry-local/get-started)                   |
| AI এজেন্ট সুরক্ষিত করা                           | [লিংক](./18-securing-ai-agents/README.md)  |                                                            | [লিংক](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |

## 🎒 অন্যান্য কোর্স

আমাদের দল অন্যান্য কোর্সও তৈরি করে! দেখে নিন:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![নতুনদের জন্য LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![নতুনদের জন্য LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![নতুনদের জন্য LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / এজেন্ট
[![নতুনদের জন্য AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য এজ এআই](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য এআই এজেন্ট](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### জেনারেটিভ এআই সিরিজ
[![নতুনদের জন্য জেনারেটিভ এআই](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![জেনারেটিভ এআই (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![জেনারেটিভ এআই (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![জেনারেটিভ এআই (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### মূল শিক্ষণ
[![নতুনদের জন্য মেশিন লার্নিং](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য ডেটা সায়েন্স](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য এআই](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য সাইবার নিরাপত্তা](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![নতুনদের জন্য ওয়েব ডেভেলপমেন্ট](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য আইওটি](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য এক্সআর ডেভেলপমেন্ট](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### কোপাইলট সিরিজ
[![এআই-সহযোগিতায় পেয়ার প্রোগ্রামিংয়ের জন্য কোপাইলট](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C#/.NET-এর জন্য কোপাইলট](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![কোপাইলট অ্যাডভেঞ্চার](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## 🌟 সম্প্রদায়ের প্রতি কৃতজ্ঞতা

Agentic RAG প্রদর্শনকারী গুরুত্বপূর্ণ কোড নমুনা অবদান রাখার জন্য [Shivam Goyal](https://www.linkedin.com/in/shivam2003/)-কে ধন্যবাদ।

## অবদান

এই প্রকল্পে অবদান ও পরামর্শ স্বাগত।  অধিকাংশ অবদানের জন্য আপনাকে একটি
অবদানকারী লাইসেন্স চুক্তিতে (CLA) সম্মত হতে হবে, যেখানে ঘোষণা করা হয় যে আপনার অবদান ব্যবহারের অধিকার আপনার আছে এবং আপনি আমাদের সেই অধিকার প্রদান করছেন।
আপনার অবদান ব্যবহারের অধিকার। বিস্তারিত জানতে, দেখুন <https://cla.opensource.microsoft.com>।

আপনি যখন একটি পুল রিকোয়েস্ট জমা দেবেন, তখন একটি CLA বট স্বয়ংক্রিয়ভাবে নির্ধারণ করবে যে আপনাকে
CLA প্রদান করতে হবে কি না এবং সেই অনুযায়ী PR সাজিয়ে দেবে (যেমন, স্ট্যাটাস চেক, মন্তব্য)। বটের দেওয়া নির্দেশনাগুলো অনুসরণ করুন।
আমাদের CLA ব্যবহার করা সমস্ত রিপোজিটরিতে আপনাকে এটি কেবল একবারই করতে হবে।

এই প্রকল্পে [Microsoft-এর ওপেন সোর্স আচরণবিধি](https://opensource.microsoft.com/codeofconduct/) গ্রহণ করা হয়েছে।
আরও তথ্যের জন্য [আচরণবিধি সম্পর্কিত প্রায়শই জিজ্ঞাসিত প্রশ্নাবলি](https://opensource.microsoft.com/codeofconduct/faq/) দেখুন অথবা
অতিরিক্ত প্রশ্ন বা মন্তব্য থাকলে [opencode@microsoft.com](mailto:opencode@microsoft.com)-এ যোগাযোগ করুন।

## ট্রেডমার্ক

এই প্রকল্পে প্রকল্প, পণ্য বা পরিষেবার ট্রেডমার্ক বা লোগো থাকতে পারে। Microsoft-এর ট্রেডমার্ক
বা লোগোর অনুমোদিত ব্যবহার
[Microsoft-এর ট্রেডমার্ক ও ব্র্যান্ড নির্দেশিকা](https://www.microsoft.com/legal/intellectualproperty/trademarks/usage/general) অনুযায়ী হতে হবে এবং তা অনুসরণ করতে হবে।
এই প্রকল্পের পরিবর্তিত সংস্করণে Microsoft-এর ট্রেডমার্ক বা লোগোর ব্যবহার বিভ্রান্তি সৃষ্টি করতে পারবে না বা Microsoft-এর পৃষ্ঠপোষকতার ইঙ্গিত দিতে পারবে না।
তৃতীয় পক্ষের ট্রেডমার্ক বা লোগোর যেকোনো ব্যবহার সংশ্লিষ্ট তৃতীয় পক্ষের নীতিমালার অধীন।

## সহায়তা নিন


আটকে গেলে বা এআই অ্যাপ তৈরি সম্পর্কে কোনো প্রশ্ন থাকলে, যোগ দিন:

[![Microsoft Foundry Discord](https://img.shields.io/badge/Discord-Azure_AI_Foundry_Community_Discord-blue?style=for-the-badge&logo=discord&color=5865f2&logoColor=fff)](https://aka.ms/foundry/discord)

পণ্য সম্পর্কে মতামত জানাতে বা নির্মাণের সময় কোনো ত্রুটির সম্মুখীন হলে, এখানে যান:

[![Microsoft Foundry ডেভেলপার ফোরাম](https://img.shields.io/badge/GitHub-Azure_AI_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->