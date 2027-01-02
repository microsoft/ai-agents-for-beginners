---
name: testing-course-samples
---
# কোর্সের নমুনাগুলো পরীক্ষা করা

যাচাই করুন যে লেসন নোটবুক ও কোড নমুনাগুলো একটি সক্রিয়
Microsoft Foundry / Azure OpenAI সেটআপে চলে। রিপোজিটরিতে একটি রানার রয়েছে
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) যা
প্রতিটি Python নোটবুক হেডলেসভাবে চালায় এবং PASS/FAIL ম্যাট্রিক্স প্রিন্ট করে।

## কখন ব্যবহার করবেন
- "আমার Azure সাবস্ক্রিপশনের বিরুদ্ধে সব নোটবুক / নমুনা যাচাই করুন।"
- "প্যাকেজ আপগ্রেড বা মডেল পরিবর্তনের পর কোর্সে স্মোক টেস্ট চালান।"
- "কোন লেসনগুলো লাইভে এখনও সফল / ব্যর্থ হয়?"

এটি **ব্যবহার করবেন না** AI Smoke Test GitHub Action-এর ক্ষেত্রে (যা যাচাই করে *ডিপ্লয় করা*
হোস্টেড এজেন্টগুলো—দেখুন [`tests/README.md`](../../../tests/README.md))। এই স্কিলটি
নোটবুকগুলো স্থানীয়ভাবে চালায়।

## পূর্বশর্ত (আগে যাচাই করুন)
Python চালু করা বা নির্ভরতা ইনস্টল করার আগে, রানার এবং
আপনি যে নোটবুকগুলো চালাতে চান, সেগুলোর প্রতিটির বিষয়বস্তু পর্যালোচনা করুন। ব্যবহার করুন `-List` Python চালু না করেই নির্বাচন প্রিভিউ করতে
পর্যালোচনা না করা PR ব্রাঞ্চ বা পরিবর্তিত ক্লোন চালাবেন না
যেখানে ক্রেডেনশিয়াল রয়েছে এমন পরিবেশে।

1. **Python 3.12+** কোর্সের নির্ভরতাসহ: `python -m pip install -r requirements.txt`
   এবং এক্সিকিউটর: `python -m pip install nbconvert ipykernel`.
2. **`.env` রিপোর রুটে** (কপি করুন [`.env.example`](../../../../../.env.example)) অন্তত এগুলোসহ:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry প্রজেক্ট এন্ডপয়েন্ট
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — অবচিত নয় এমন একটি ডিপ্লয়মেন্ট (যেমন `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) এবং `AZURE_OPENAI_DEPLOYMENT`
     যেসব লেসনে সরাসরি Azure OpenAI কল করা হয়, সেগুলোর জন্য (Lesson 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** সম্পন্ন — নমুনাগুলো প্রমাণীকরণের জন্য ব্যবহার করে `AzureCliCredential` (Entra ID, কী ছাড়া).
4. মডেল ডিপ্লয়মেন্টটি আছে কি না যাচাই করুন:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## যাচাইকরণ চালানো
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
এগুলো না থাকলে এক্সিকিউশন বন্ধ হয়ে যায় `-TrustSelectedNotebooks` এবং একটি নির্বাচন
(`-Filter`, `-Only`, অথবা `-All`). `-All` নির্বাচন ফিল্টারের সঙ্গে একত্রে ব্যবহার করা যায় না।
ফিল্টারগুলো সুবিধাজনক নির্বাচক, নিরাপত্তার সীমারেখা নয়; বিস্তৃত ওয়াইল্ডকার্ডের ফলে
নতুন যোগ করা নোটবুকও অন্তর্ভুক্ত হতে পারে। শুধু ফাইলের নাম নয়, নির্বাচিত বিষয়বস্তু পর্যালোচনা করুন।

বিশ্বাসের স্বীকৃতিটি **স্যান্ডবক্স নয়**, স্বাক্ষর যাচাই নয়, কিংবা নিশ্চয়তাও নয় যে
কোনো নোটবুক নিরাপদ। নোটবুকের কোড আপনার ব্যবহারকারীর বিশেষাধিকার নিয়ে চলে এবং অ্যাক্সেস করতে পারে
পাঠযোগ্য ফাইল (যার মধ্যে রয়েছে `.env`), উত্তরাধিকারসূত্রে পাওয়া পরিবেশ ভেরিয়েবল, নেটওয়ার্ক
রিসোর্স এবং উপলভ্য Azure ক্রেডেনশিয়াল। ট্র্যাক করা নোটবুক বা পরিচ্ছন্ন Git ট্রি
বিশ্বাসযোগ্যতা নিশ্চিত করে না। ক্ষতিকারকভাবে পরিবর্তিত রানার নিজেই নিজের বাধা সরিয়ে দিতে পারে।
বিশ্বাসযোগ্য রানার ব্যবহার করুন এবং সত্যিকারের অবিশ্বস্ত কোড পরিদর্শন বা চালাতে হলে
ক্রেডেনশিয়াল বা সংবেদনশীল মাউন্ট ছাড়া আলাদাভাবে বলবৎ করা আইসোলেশন ব্যবহার করুন।

স্ক্রিপ্টটি চালানো কপি, প্রতিটি নোটবুকের লগ এবং `results.json` লিখে রাখে
`$env:TEMP\aiab-nbval` এবং ব্যর্থতার সংখ্যা দিয়ে এক্সিট করে।

সাময়িক ব্যর্থতা (শেয়ার করা সাবস্ক্রিপশনে HTTP 429 রেট লিমিট, মাঝে মাঝে
`AzureCliCredential` টোকেনের সমস্যা, অথবা টাইমআউট) স্বয়ংক্রিয়ভাবে পুনরায় চেষ্টা করা হয়
(`-Retries`, ডিফল্ট 2 বার, `-RetryDelaySeconds` ব্যাকঅফসহ, ডিফল্ট 20)। যদি কোনো
মডেল ডিপ্লয়মেন্টে নিয়মিত 429 ত্রুটি হয়, তাহলে সাবস্ক্রিপশনের GlobalStandard
TPM কোটা (`az cognitiveservices usage list -l <region>`) পরীক্ষা করুন—শুধু একটি
ডিপ্লয়মেন্টের ক্যাপাসিটি বাড়ালে কোনো লাভ হবে না, যদি *সাবস্ক্রিপশনের* কোটা শেষ হয়ে যায়।

## ফলাফল ব্যাখ্যা
- `PASS` — নোটবুকটি শেষ পর্যন্ত চলেছে, কোনো সেল ত্রুটি ছাড়াই।
- `FAIL` — প্রথম `*Error` / `*Exception` লাইনটি দেখানো হয়েছে; সম্পূর্ণ ট্রেসব্যাকের জন্য আউটপুট ডিরেক্টরিতে থাকা সংশ্লিষ্ট
  `log_*.txt` খুলুন।
- একটি নোটবুকের ব্যর্থতা সীমাবদ্ধ থাকে `-Timeout` (প্রতি সেলে), তাই আটকে যাওয়া
  human-in-the-loop সেলটি `StdinNotImplementedError` হিসেবে দেখা যায়, আটকে থাকে না।

## যেসব লেসনে অতিরিক্ত রিসোর্স দরকার (সেগুলো ছাড়া ব্যর্থ হবে বলে প্রত্যাশিত)
| লেসন | অতিরিক্ত প্রয়োজনীয়তা |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, কী) — মেমরিতে ফলব্যাক ব্যবস্থা রয়েছে |
| 11 MCP / GitHub | GitHub MCP সার্ভার + PAT |
| 13 memory (cognee) | `cognee` একটি মডেল প্রোভাইডার দিয়ে কনফিগার করা |
| 15 browser-use | Playwright ব্রাউজার ইনস্টল করা (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local রানটাইম + ডাউনলোড করা Qwen মডেল (ডিভাইসে চলে, ক্লাউড লাগে না) |
| `*-dotnet-*` নোটবুকগুলো | .NET Interactive কার্নেল (ডিফল্টভাবে বাদ; ব্যবহার করুন `-IncludeDotnet`) |

## ফলাফল জানানো
লেসন অনুযায়ী সাজানো PASS/FAIL টেবিল হিসেবে সারসংক্ষেপ দিন। প্রকৃত রিগ্রেশনগুলো আলাদা করুন
(কোডের/যে কনফিগারেশন বাগগুলো ঠিক করতে হবে) পরিবেশগত ঘাটতি থেকে (অনুপস্থিত Search/Foundry Local/PAT),
এবং প্রকৃত প্রতিটি ব্যর্থতার জন্য ব্যর্থ হওয়া `log_*.txt` উল্লেখ করুন।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->