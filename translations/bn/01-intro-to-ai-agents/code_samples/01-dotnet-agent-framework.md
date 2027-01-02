# 🌍 Microsoft Agent Framework-সহ AI ভ্রমণ সহকারী (.NET)

## 📋 পরিস্থিতির সংক্ষিপ্ত বিবরণ

এই উদাহরণে দেখানো হয়েছে কীভাবে .NET-এর Microsoft Agent Framework ব্যবহার করে একটি বুদ্ধিমান ভ্রমণ পরিকল্পনাকারী এজেন্ট তৈরি করা যায়। এজেন্টটি সারা বিশ্বের এলোমেলো গন্তব্যের জন্য ব্যক্তিগত পছন্দ অনুযায়ী এক দিনের ভ্রমণসূচি স্বয়ংক্রিয়ভাবে তৈরি করতে পারে।

### মূল সক্ষমতাগুলো:

- 🎲 **এলোমেলো গন্তব্য নির্বাচন**: ছুটির গন্তব্য বেছে নিতে একটি কাস্টম টুল ব্যবহার করে
- 🗺️ **বুদ্ধিমান ভ্রমণ পরিকল্পনা**: দিন অনুযায়ী বিস্তারিত ভ্রমণসূচি তৈরি করে
- 🔄 **রিয়েল-টাইম স্ট্রিমিং**: তাৎক্ষণিক এবং স্ট্রিমিং—উভয় ধরনের প্রতিক্রিয়া সমর্থন করে
- 🛠️ **কাস্টম টুল ইন্টিগ্রেশন**: এজেন্টের সক্ষমতা কীভাবে বাড়ানো যায় তা দেখায়

## 🔧 প্রযুক্তিগত স্থাপত্য

### মূল প্রযুক্তি

- **Microsoft Agent Framework**: .NET-এ AI এজেন্ট তৈরির সর্বশেষ বাস্তবায়ন
- **Microsoft Foundry (Responses API)**: মডেল ইনফারেন্সের জন্য Microsoft Foundry Responses API ব্যবহার করে
- **Azure Identity**: এর মাধ্যমে নিরাপদে সাইন ইন `AzureCliCredential` (`az login`)
- **নিরাপদ কনফিগারেশন**: পরিবেশভিত্তিক এন্ডপয়েন্ট ব্যবস্থাপনা

### মূল উপাদান

1. **AIAgent**: মূল এজেন্ট অর্কেস্ট্রেটর, যা কথোপকথনের প্রবাহ পরিচালনা করে
2. **কাস্টম টুল**: `GetRandomDestination()` এজেন্টের জন্য উপলভ্য ফাংশন
3. **Responses ক্লায়েন্ট**: Microsoft Foundry Responses-ভিত্তিক কথোপকথন ইন্টারফেস
4. **স্ট্রিমিং সমর্থন**: রিয়েল-টাইমে প্রতিক্রিয়া তৈরির সক্ষমতা

### ইন্টিগ্রেশন প্যাটার্ন

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 শুরু করুন

এই নমুনার এজেন্টগুলো একই প্রক্রিয়ার মধ্যে চলে। মডেল ইনফারেন্সের জন্য এগুলো প্রজেক্ট Responses API-তে কল করে; Foundry-তে নিবন্ধিত এজেন্ট সংস্করণ হিসেবে এগুলো থাকে না। পিন করা SDK প্যাকেজে কিছু Responses এবং tool টাইপকে পরীক্ষামূলক হিসেবে চিহ্নিত করা হয়েছে; উদাহরণগুলো স্পষ্টভাবে সেই ডায়াগনস্টিকগুলোর জন্য সম্মতি দেয়।

### পূর্বশর্ত

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) অথবা এর পরের সংস্করণ
- একটি [Azure সাবস্ক্রিপশন](https://azure.microsoft.com/free/) যাতে একটি Microsoft Foundry প্রজেক্ট এবং Responses-সমর্থিত মডেল ডিপ্লয়মেন্ট আছে
- এবং [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) দিয়ে সাইন ইন করুন `az login`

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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

অথবা dotnet CLI ব্যবহার করে:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

সম্পূর্ণ কোডের জন্য দেখুন [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) ।

## 🎓 মূল শিক্ষণীয় বিষয়

1. **এজেন্ট আর্কিটেকচার**: Microsoft Agent Framework .NET-এ AI এজেন্ট তৈরির জন্য একটি পরিচ্ছন্ন, টাইপ-নিরাপদ পদ্ধতি দেয়
2. **টুল ইন্টিগ্রেশন**: যেসব ফাংশনে `[Description]` অ্যাট্রিবিউট যোগ করা হয়, সেগুলো এজেন্টের জন্য উপলভ্য টুল হয়ে ওঠে
3. **কনফিগারেশন ব্যবস্থাপনা**: পরিবেশ ভেরিয়েবল এবং নিরাপদ ক্রেডেনশিয়াল ব্যবস্থাপনা .NET-এর সর্বোত্তম অনুশীলন অনুসরণ করে
4. **Microsoft Foundry Responses API**: এজেন্টটি Azure.AI.Projects SDK-এর মাধ্যমে Microsoft Foundry Responses API ব্যবহার করে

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