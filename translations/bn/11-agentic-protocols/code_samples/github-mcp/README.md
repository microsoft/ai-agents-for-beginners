# GitHub MCP সার্ভার উদাহরণ

## বিবরণ

এটি Microsoft Reactor-এর মাধ্যমে আয়োজিত AI Agents Hackathon-এর জন্য তৈরি একটি ডেমো ছিল।

ব্যবহারকারীর Github রিপোজিটরির ওপর ভিত্তি করে হ্যাকাথন প্রকল্পের সুপারিশ করতে এই টুলগুলো ব্যবহার করা হয়।
এটি করা হয়:

1. **Github Agent** - রিপোজিটরি এবং সেগুলো সম্পর্কে তথ্য সংগ্রহ করতে Github MCP Server ব্যবহার করে।
2. **Hackathon Agent** - Github Agent-এর কাছ থেকে তথ্য নিয়ে, প্রকল্পগুলো, ব্যবহারকারীর ব্যবহৃত ভাষা এবং AI Agents hackathon-এর প্রকল্প ট্র্যাকগুলোর ওপর ভিত্তি করে সৃজনশীল হ্যাকাথন প্রকল্পের ধারণা তৈরি করে।
3. **Events Agent** - হ্যাকাথন এজেন্টের পরামর্শের ভিত্তিতে, events agent AI Agent Hackathon সিরিজের প্রাসঙ্গিক ইভেন্টগুলোর সুপারিশ করে।
## কোড চালানো 

### নির্ভরতা ইনস্টল করুন

এই ঐচ্ছিক Chainlit UI-তে Chainlit-এর অন্তর্নির্মিত MCP ইন্টিগ্রেশন ব্যবহার করা হয়। Chainlit
2.12.0-এর জন্য বর্তমানে `mcp<2` প্রয়োজন, অন্যদিকে কোর্সের অন্যান্য MCP নমুনায়
MCP SDK 2.3.0 ব্যবহার করা হয়। এই ডেমোটি তার নিজস্ব ভার্চুয়াল এনভায়রনমেন্টে রাখুন:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### এনভায়রনমেন্ট ভেরিয়েবল

এই ডেমোতে Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server এবং Azure AI Search ব্যবহার করা হয়।

এই টুলগুলো ব্যবহার করার জন্য প্রয়োজনীয় এনভায়রনমেন্ট ভেরিয়েবল সেট করা আছে কি না নিশ্চিত করুন:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit সার্ভার চালানো

MCP সার্ভারের সঙ্গে সংযোগ করতে, এই ডেমোতে চ্যাট ইন্টারফেস হিসেবে Chainlit ব্যবহার করা হয়। 

সার্ভার চালাতে, টার্মিনালে নিম্নলিখিত কমান্ডটি ব্যবহার করুন:

```bash
chainlit run app.py -w
```

এর ফলে আপনার Chainlit সার্ভার `localhost:8000`-এ চালু হওয়ার পাশাপাশি, Azure AI Search Index-এ `event-descriptions.md` কনটেন্টও যোগ হবে। 

## MCP সার্ভারের সঙ্গে সংযোগ করা

Github MCP Server-এর সঙ্গে সংযোগ করতে, "Type your message here.." চ্যাট বক্সের নিচে থাকা "plug" আইকনটি নির্বাচন করুন:

![MCP সংযোগ](../../../../../translated_images/bn/mcp-chainlit-1.7ed66d648e3cfb28.webp)

এরপর Github MCP Server-এর সঙ্গে সংযোগের কমান্ড যোগ করতে "Connect an MCP"-তে ক্লিক করুন:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

"[YOUR PERSONAL ACCESS TOKEN]"-এর জায়গায় আপনার আসল Personal Access Token বসান। 

সংযোগ করার পর, সংযোগটি সফল হয়েছে তা নিশ্চিত করতে plug আইকনের পাশে (1) দেখতে পাবেন। না দেখলে, `chainlit run app.py -w` ব্যবহার করে chainlit সার্ভারটি পুনরায় চালু করার চেষ্টা করুন।

## ডেমো ব্যবহার করা 

হ্যাকাথন প্রকল্পের সুপারিশ করার এজেন্ট ওয়ার্কফ্লো শুরু করতে, আপনি এমন একটি বার্তা লিখতে পারেন: 

"Github ব্যবহারকারী koreyspace-এর জন্য হ্যাকাথন প্রকল্পের সুপারিশ করুন"

Router Agent আপনার অনুরোধ বিশ্লেষণ করে নির্ধারণ করবে, আপনার প্রশ্নের উত্তর দেওয়ার জন্য কোন এজেন্টগুলোর (GitHub, Hackathon, এবং Events) সমন্বয় সবচেয়ে উপযুক্ত। GitHub রিপোজিটরি বিশ্লেষণ, প্রকল্পের ধারণা তৈরি এবং প্রাসঙ্গিক প্রযুক্তি ইভেন্টের ভিত্তিতে বিস্তৃত সুপারিশ দিতে এজেন্টগুলো একসঙ্গে কাজ করে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->