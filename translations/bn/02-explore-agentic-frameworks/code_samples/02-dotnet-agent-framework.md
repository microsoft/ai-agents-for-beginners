# 🔍 Microsoft Agent Framework অন্বেষণ — মৌলিক এজেন্ট (.NET)

## 📋 শেখার লক্ষ্য

এই উদাহরণে .NET-এ একটি মৌলিক এজেন্ট বাস্তবায়নের মাধ্যমে Microsoft Agent Framework-এর মৌলিক ধারণাগুলো অন্বেষণ করা হয়েছে। আপনি মূল এজেন্টিক প্যাটার্নগুলো শিখবেন এবং C ব্যবহার করে পর্দার আড়ালে বুদ্ধিমান এজেন্টগুলো কীভাবে কাজ করে তা বুঝবেন# এবং .NET ইকোসিস্টেমের মাধ্যমে।

### আপনি যা জানবেন

- 🏗️ **এজেন্টের আর্কিটেকচার**: .NET-এ AI এজেন্টের মৌলিক কাঠামো বোঝা
- 🛠️ **টুল ইন্টিগ্রেশন**: সক্ষমতা বাড়াতে এজেন্টরা কীভাবে বাহ্যিক ফাংশন ব্যবহার করে  
- 💬 **কথোপকথনের প্রবাহ**: সেশন ব্যবস্থাপনার মাধ্যমে বহু-পর্যায়ের কথোপকথন ও প্রসঙ্গ পরিচালনা
- 🔧 **কনফিগারেশন প্যাটার্ন**: .NET-এ এজেন্ট সেটআপ ও পরিচালনার সর্বোত্তম অনুশীলন

## 🎯 আলোচিত মূল ধারণা

### এজেন্টিক ফ্রেমওয়ার্কের নীতিমালা

- **স্বায়ত্তশাসন**: .NET AI অ্যাবস্ট্রাকশন ব্যবহার করে এজেন্টরা কীভাবে স্বাধীন সিদ্ধান্ত নেয়
- **প্রতিক্রিয়াশীলতা**: পরিবেশের পরিবর্তন ও ব্যবহারকারীর ইনপুটে সাড়া দেওয়া
- **উদ্যোগী ভূমিকা**: লক্ষ্য ও প্রসঙ্গের ভিত্তিতে উদ্যোগ নেওয়া
- **সামাজিক সক্ষমতা**: এজেন্ট সেশনের মাধ্যমে স্বাভাবিক ভাষায় যোগাযোগ

### প্রযুক্তিগত উপাদান

- **AIAgent**: মূল এজেন্ট অর্কেস্ট্রেশন ও কথোপকথন ব্যবস্থাপনা (.NET)
- **টুল ফাংশন**: C দিয়ে এজেন্টের সক্ষমতা বাড়ানো# মেথড ও অ্যাট্রিবিউট
- **Microsoft Foundry ইন্টিগ্রেশন**: Microsoft Foundry Responses API-এর মাধ্যমে ভাষা মডেল ব্যবহার
- **নিরাপদ কনফিগারেশন**: পরিবেশভিত্তিক এন্ডপয়েন্ট ব্যবস্থাপনা

## 🔧 প্রযুক্তিগত স্ট্যাক

### মূল প্রযুক্তি

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) ইন্টিগ্রেশন
- Azure.AI.Projects ক্লায়েন্ট প্যাটার্ন
- প্রসেসের পরিবেশ থেকে পরিবেশভিত্তিক কনফিগারেশন

### এজেন্টের সক্ষমতা

- স্বাভাবিক ভাষা বোঝা ও তৈরি করা
- C দিয়ে ফাংশন কলিং ও টুল ব্যবহার# অ্যাট্রিবিউট
- কথোপকথন সেশনের মাধ্যমে প্রসঙ্গ-সচেতন উত্তর
- ডিপেন্ডেন্সি ইনজেকশন প্যাটার্নসহ সম্প্রসারণযোগ্য আর্কিটেকচার

## 📚 ফ্রেমওয়ার্কের তুলনা

এই উদাহরণে অন্যান্য এজেন্টিক ফ্রেমওয়ার্কের তুলনায় Microsoft Agent Framework-এর পদ্ধতি দেখানো হয়েছে:

| বৈশিষ্ট্য | Microsoft Agent Framework | অন্যান্য ফ্রেমওয়ার্ক |
|---------|-------------------------|------------------|
| **ইন্টিগ্রেশন** | Microsoft ইকোসিস্টেমের সঙ্গে নেটিভ ইন্টিগ্রেশন | সামঞ্জস্যের ভিন্নতা |
| **সরলতা** | পরিচ্ছন্ন, সহজবোধ্য API | প্রায়ই জটিল সেটআপ |
| **সম্প্রসারণযোগ্যতা** | সহজ টুল ইন্টিগ্রেশন | ফ্রেমওয়ার্কনির্ভর |
| **এন্টারপ্রাইজ-প্রস্তুত** | প্রোডাকশনের জন্য তৈরি | ফ্রেমওয়ার্কভেদে ভিন্ন |

## 🚀 শুরু করুন

এই নমুনার এজেন্টগুলো প্রসেসের ভেতরে চলে। মডেল ইনফারেন্সের জন্য তারা প্রজেক্টের Responses API কল করে; Foundry-তে নিবন্ধিত এজেন্ট সংস্করণ হিসেবে এগুলো কাজ করে না। পিন করা SDK প্যাকেজে Responses ও tool-এর কিছু টাইপকে পরীক্ষামূলক হিসেবে চিহ্নিত করা হয়েছে; উদাহরণগুলোতে সেই ডায়াগনস্টিকগুলো স্পষ্টভাবে অনুমোদন করা হয়েছে।

### পূর্বশর্ত

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) অথবা এর পরের সংস্করণ
- একটি [Azure সাবস্ক্রিপশন](https://azure.microsoft.com/free/) যাতে Microsoft Foundry প্রজেক্ট এবং Responses-সক্ষম মডেল ডিপ্লয়মেন্ট রয়েছে
- এবং [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — এতে সাইন ইন করুন `az login`

### প্রয়োজনীয় পরিবেশ ভেরিয়েবল

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### নমুনা কোড

কোডের উদাহরণটি চালাতে,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

অথবা dotnet CLI ব্যবহার করে:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

সম্পূর্ণ কোডের জন্য দেখুন [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) ।

## 🎓 মূল শিক্ষণীয় বিষয়

1. **এজেন্টের আর্কিটেকচার**: Microsoft Agent Framework .NET-এ AI এজেন্ট তৈরির জন্য পরিচ্ছন্ন, টাইপ-নিরাপদ পদ্ধতি প্রদান করে
2. **টুল ইন্টিগ্রেশন**: যেসব ফাংশনে `[Description]` অ্যাট্রিবিউট যুক্ত থাকে, সেগুলো এজেন্টের জন্য উপলভ্য টুল হয়ে ওঠে
3. **কথোপকথনের প্রসঙ্গ**: সেশন ব্যবস্থাপনা সম্পূর্ণ প্রসঙ্গ-সচেতনতাসহ বহু-পর্যায়ের কথোপকথন চালাতে সক্ষম করে
4. **কনফিগারেশন ব্যবস্থাপনা**: পরিবেশ ভেরিয়েবল ও নিরাপদ ক্রেডেনশিয়াল ব্যবস্থাপনা .NET-এর সর্বোত্তম অনুশীলন অনুসরণ করে
5. **Microsoft Foundry Responses API**: এজেন্ট Azure.AI.Projects SDK-এর মাধ্যমে Microsoft Foundry Responses API ব্যবহার করে

## 🔗 অতিরিক্ত রিসোর্স

- [Microsoft Agent Framework-এর ডকুমেন্টেশন](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->