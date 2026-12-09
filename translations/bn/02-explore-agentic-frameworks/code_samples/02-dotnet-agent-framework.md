# 🔍 Microsoft Agent Framework অন্বেষণ - Basic Agent (.NET)

## 📋 শেখার লক্ষ্য

এই উদাহরণে .NET-এ একটি সাধারণ এজেন্ট বাস্তবায়নের মাধ্যমে Microsoft Agent Framework-এর মৌলিক ধারণাগুলো অন্বেষণ করা হয়েছে। আপনি এজেন্টিক প্যাটার্নগুলোর মূল বিষয় শিখবেন এবং C# ও .NET ইকোসিস্টেম ব্যবহার করে বুদ্ধিমান এজেন্টগুলো ভেতরে কীভাবে কাজ করে তা বুঝতে পারবেন।

### আপনি যা জানবেন

- 🏗️ **এজেন্ট আর্কিটেকচার**: .NET-এ AI এজেন্টের মৌলিক কাঠামো বোঝা
- 🛠️ **টুল ইন্টিগ্রেশন**: সক্ষমতা বাড়াতে এজেন্টরা কীভাবে বাহ্যিক ফাংশন ব্যবহার করে  
- 💬 **কথোপকথনের প্রবাহ**: সেশন ব্যবস্থাপনার মাধ্যমে বহু-পর্বের কথোপকথন ও প্রসঙ্গ পরিচালনা
- 🔧 **কনফিগারেশন প্যাটার্ন**: .NET-এ এজেন্ট সেটআপ ও ব্যবস্থাপনার সর্বোত্তম অনুশীলন

## 🎯 আলোচিত মূল ধারণা

### এজেন্টিক ফ্রেমওয়ার্কের নীতিমালা

- **স্বায়ত্তশাসন**: .NET AI অ্যাবস্ট্রাকশন ব্যবহার করে এজেন্টরা কীভাবে স্বাধীন সিদ্ধান্ত নেয়
- **প্রতিক্রিয়াশীলতা**: পরিবেশের পরিবর্তন ও ব্যবহারকারীর ইনপুটে সাড়া দেওয়া
- **সক্রিয়তা**: লক্ষ্য ও প্রসঙ্গের ভিত্তিতে উদ্যোগ নেওয়া
- **সামাজিক সক্ষমতা**: এজেন্ট সেশনের মাধ্যমে স্বাভাবিক ভাষায় যোগাযোগ করা

### প্রযুক্তিগত উপাদান

- **AIAgent**: এজেন্টের মূল অর্কেস্ট্রেশন ও কথোপকথন ব্যবস্থাপনা (.NET)
- **টুল ফাংশন**: C# মেথড ও অ্যাট্রিবিউট দিয়ে এজেন্টের সক্ষমতা বাড়ানো
- **Microsoft Foundry ইন্টিগ্রেশন**: Microsoft Foundry Responses API-এর মাধ্যমে ভাষার মডেল ব্যবহার করা
- **নিরাপদ কনফিগারেশন**: এনভায়রনমেন্ট-ভিত্তিক এন্ডপয়েন্ট ব্যবস্থাপনা

## 🔧 প্রযুক্তিগত স্ট্যাক

### মূল প্রযুক্তি

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) ইন্টিগ্রেশন
- Azure.AI.Projects ক্লায়েন্ট প্যাটার্ন
- প্রসেস এনভায়রনমেন্ট থেকে এনভায়রনমেন্ট-ভিত্তিক কনফিগারেশন

### এজেন্টের সক্ষমতা

- স্বাভাবিক ভাষা বোঝা ও তৈরি করা
- C# অ্যাট্রিবিউট ব্যবহার করে ফাংশন কল করা ও টুল ব্যবহার
- কথোপকথন সেশনের মাধ্যমে প্রসঙ্গ-সচেতন উত্তর
- ডিপেন্ডেন্সি ইনজেকশন প্যাটার্নসহ সম্প্রসারণযোগ্য আর্কিটেকচার

## 📚 ফ্রেমওয়ার্কের তুলনা

এই উদাহরণে অন্যান্য এজেন্টিক ফ্রেমওয়ার্কের তুলনায় Microsoft Agent Framework-এর পদ্ধতি দেখানো হয়েছে:

| বৈশিষ্ট্য | Microsoft Agent Framework | অন্যান্য ফ্রেমওয়ার্ক |
|---------|-------------------------|------------------|
| **ইন্টিগ্রেশন** | Microsoft ইকোসিস্টেমের সঙ্গে নেটিভ | সামঞ্জস্যের মাত্রা ভিন্ন |
| **সরলতা** | পরিষ্কার, স্বজ্ঞাত API | সেটআপ প্রায়ই জটিল |
| **সম্প্রসারণযোগ্যতা** | সহজ টুল ইন্টিগ্রেশন | ফ্রেমওয়ার্ক-নির্ভর |
| **এন্টারপ্রাইজের জন্য প্রস্তুত** | প্রোডাকশনের জন্য তৈরি | ফ্রেমওয়ার্কভেদে ভিন্ন |

## 🚀 শুরু করা যাক

এই নমুনার এজেন্টগুলো প্রসেসের ভেতরে চলে। মডেল ইনফারেন্সের জন্য এগুলো প্রজেক্ট Responses API-তে কল করে; এগুলো Foundry-তে নিবন্ধিত এজেন্ট সংস্করণ নয়। পিন করা SDK প্যাকেজে কিছু Responses ও tool টাইপকে পরীক্ষামূলক হিসেবে চিহ্নিত করা হয়েছে; উদাহরণগুলোতে স্পষ্টভাবে সেই ডায়াগনস্টিকগুলোর জন্য সম্মতি দেওয়া হয়েছে।

### পূর্বশর্ত

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) বা তার পরের সংস্করণ
- Microsoft Foundry প্রজেক্ট এবং Responses-সক্ষম মডেল ডিপ্লয়মেন্টসহ একটি [Azure সাবস্ক্রিপশন](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login` দিয়ে সাইন ইন করুন

### প্রয়োজনীয় এনভায়রনমেন্ট ভেরিয়েবল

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

সম্পূর্ণ কোডের জন্য [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) দেখুন।

## 🎓 মূল শিক্ষা

1. **এজেন্ট আর্কিটেকচার**: Microsoft Agent Framework .NET-এ AI এজেন্ট তৈরির জন্য একটি পরিষ্কার, টাইপ-সুরক্ষিত পদ্ধতি দেয়
2. **টুল ইন্টিগ্রেশন**: `[Description]` অ্যাট্রিবিউট দিয়ে সাজানো ফাংশনগুলো এজেন্টের জন্য ব্যবহারযোগ্য টুল হয়ে ওঠে
3. **কথোপকথনের প্রসঙ্গ**: সেশন ব্যবস্থাপনা সম্পূর্ণ প্রসঙ্গ-সচেতনতাসহ বহু-পর্বের কথোপকথন সক্ষম করে
4. **কনফিগারেশন ব্যবস্থাপনা**: এনভায়রনমেন্ট ভেরিয়েবল ও নিরাপদ ক্রেডেনশিয়াল ব্যবস্থাপনা .NET-এর সর্বোত্তম অনুশীলন অনুসরণ করে
5. **Microsoft Foundry Responses API**: এজেন্টটি Azure.AI.Projects SDK-এর মাধ্যমে Microsoft Foundry Responses API ব্যবহার করে

## 🔗 অতিরিক্ত রিসোর্স

- [Microsoft Agent Framework ডকুমেন্টেশন](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->