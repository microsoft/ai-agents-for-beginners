# কোর্স সেটআপ

## ভূমিকা

এই পাঠে কোর্সের কোডের নমুনাগুলো কীভাবে চালাতে হয় তা আলোচনা করা হবে।

## অন্যান্য শিক্ষার্থীদের সঙ্গে যোগ দিন এবং সহায়তা পান

আপনার রিপো ক্লোন করা শুরু করার আগে, যোগ দিন [AI Agents For Beginners Discord চ্যানেলে](https://aka.ms/ai-agents/discord) সেটআপে সহায়তা পেতে, কোর্স সম্পর্কে প্রশ্ন করতে, অথবা অন্যান্য শিক্ষার্থীদের সঙ্গে যোগাযোগ করতে।

## এই রিপো ক্লোন বা ফর্ক করুন

শুরু করতে, GitHub রিপোজিটরিটি ক্লোন বা ফর্ক করুন। এতে কোর্সের উপকরণের নিজস্ব সংস্করণ তৈরি হবে, যাতে আপনি কোড চালাতে, পরীক্ষা করতে এবং পরিবর্তন করতে পারবেন!

এটি করতে লিংকে ক্লিক করুন <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">রিপো ফর্ক করুন</a>

এখন আপনার নিজের ফর্ক করা কোর্স সংস্করণটি নিচের লিংকে থাকার কথা:

![ফর্ক করা রিপো](../../../translated_images/bn/forked-repo.33f27ca1901baa6a.webp)

### শ্যালো ক্লোন (কর্মশালার জন্য সুপারিশকৃত / Codespaces)

  >সম্পূর্ণ রিপোজিটরিটি আকারে বড় হতে পারে (~৩ জিবি) সম্পূর্ণ ইতিহাস ও সব ফাইল ডাউনলোড করলে। আপনি যদি শুধু কর্মশালায় অংশ নেন বা মাত্র কয়েকটি পাঠের ফোল্ডার প্রয়োজন হয়, তাহলে শ্যালো ক্লোন (অথবা স্পার্স ক্লোন) অনেক কম ডেটা ডাউনলোড করে।

#### দ্রুত শ্যালো ক্লোন — ন্যূনতম ইতিহাস, সব ফাইল

নিচের কমান্ডগুলোতে প্রতিস্থাপন করুন `<your-username>` আপনার ফর্কের URL দিয়ে (অথবা চাইলে আপস্ট্রিম URL দিয়ে).

শুধু সর্বশেষ কমিটের ইতিহাস ক্লোন করতে (ছোট ডাউনলোড):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

একটি নির্দিষ্ট ব্রাঞ্চ ক্লোন করতে:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### আংশিক (স্পার্স) ক্লোন — ন্যূনতম ব্লব + শুধু নির্বাচিত ফোল্ডার

এতে পার্শিয়াল ক্লোন ও স্পার্স-চেকআউট ব্যবহার করা হয় (Git 2.25+ প্রয়োজন; পার্শিয়াল ক্লোন সমর্থনসহ আধুনিক Git ব্যবহারের সুপারিশ করা হয়):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

রিপো ফোল্ডারে প্রবেশ করুন:

```bash
cd ai-agents-for-beginners
```

এরপর আপনার প্রয়োজনীয় ফোল্ডারগুলো নির্দিষ্ট করুন (নিচের উদাহরণে দুটি ফোল্ডার দেখানো হয়েছে):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

ক্লোন করার পর ফাইলগুলো যাচাই করে, শুধু ফাইলগুলো দরকার হলে এবং জায়গা খালি করতে চাইলে (কোনো গিট ইতিহাস ছাড়া)রিপোজিটরির মেটাডেটা মুছে দিন (💀ফেরানো যাবে না — আপনি Git-এর সব কার্যকারিতা হারাবেন):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces ব্যবহার (স্থানীয়ভাবে বড় ডাউনলোড এড়ানোর জন্য সুপারিশকৃত)

- এই রিপোর জন্য একটি নতুন Codespace তৈরি করুন, এর মাধ্যমে [GitHub UI](https://github.com/codespaces).  

- নতুন তৈরি করা Codespace-এর টার্মিনালে শ্যালো/উপরের স্পার্স ক্লোন কমান্ডগুলোর একটি চালিয়ে শুধু প্রয়োজনীয় পাঠের ফোল্ডারগুলো Codespace ওয়ার্কস্পেসে আনুন।
- ঐচ্ছিক: Codespaces-এর ভেতরে ক্লোন করার পর অতিরিক্ত জায়গা খালি করতে .git সরিয়ে ফেলুন (সরানোর কমান্ডগুলো উপরে দেখুন).
- দ্রষ্টব্য: আপনি যদি রিপোটি সরাসরি Codespaces-এ খুলতে চান (অতিরিক্ত ক্লোন ছাড়াই)তাহলে মনে রাখবেন, Codespaces devcontainer পরিবেশ তৈরি করবে এবং আপনার প্রয়োজনের চেয়ে বেশি সংস্থান বরাদ্দ করতে পারে।

#### পরামর্শ

- সম্পাদনা ও/কমিট করতে চাইলে সব সময় ক্লোন URL আপনার ফর্কের URL দিয়ে প্রতিস্থাপন করুন।
- পরে আরও ইতিহাস বা ফাইল দরকার হলে, সেগুলো ফেচ করতে পারেন অথবা অতিরিক্ত ফোল্ডার অন্তর্ভুক্ত করতে sparse-checkout সমন্বয় করতে পারেন।

## কোড চালানো

এই কোর্সে একাধিক Jupyter Notebook রয়েছে, যেগুলো চালিয়ে AI Agent তৈরির হাতে-কলমে অভিজ্ঞতা নিতে পারবেন।

Foundry নোটবুকগুলো ব্যবহার করে **Microsoft Agent Framework (MAF)**. `FoundryChatClient` অনুরোধ পাঠায় **আপনার Foundry প্রজেক্টের Responses API-তে**. এজেন্ট ও এর Python টুলগুলো কার্নেলে চলে; এটি কল করলে `as_agent()` হোস্ট করা কোনো এজেন্ট প্রকাশিত হয় না।

নিচের নির্দেশনাগুলো প্রযোজ্য `*-python-agent-framework.ipynb` নোটবুকগুলোর জন্য। আলাদা Azure OpenAI ও স্থানীয়-মডেলের নোটবুকসহ অন্যান্য Python নমুনার পূর্বশর্ত নিজস্ব।

## প্রয়োজনীয়তা

- Python 3.12+
  - **দ্রষ্টব্য**: আপনার Python3.12 ইনস্টল করা না থাকলে, এটি ইনস্টল করে নিন। এরপর python3.12 ব্যবহার করে আপনার venv তৈরি করুন, যাতে requirements.txt ফাইল থেকে সঠিক সংস্করণগুলো ইনস্টল হয়।
  
    >উদাহরণ

    Python venv ডিরেক্টরি তৈরি করুন:

    ```bash
    python -m venv venv
    ```

    এরপর এর জন্য venv পরিবেশ সক্রিয় করুন:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: .NET ব্যবহার করা নমুনা কোডের জন্য ইনস্টল করে নিন [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) অথবা এর পরের সংস্করণ। এরপর, ইনস্টল করা .NET SDK সংস্করণ পরীক্ষা করুন:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — প্রমাণীকরণের জন্য প্রয়োজন। এখান থেকে ইনস্টল করুন [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure সাবস্ক্রিপশন** — Microsoft Foundry ও Microsoft Foundry Agent Service ব্যবহারের জন্য।
- **Microsoft Foundry প্রজেক্ট** — ডেপ্লয় করা মডেলসহ একটি প্রজেক্ট (যেমন, `gpt-5-mini`)। দেখুন [ধাপ ১](#step-1-create-a-microsoft-foundry-project) নিচে।

আমরা অন্তর্ভুক্ত করেছি একটি `requirements.txt` ফাইল, যা এই রিপোজিটরির রুটে রয়েছে এবং কোডের নমুনাগুলো চালানোর জন্য প্রয়োজনীয় সব Python প্যাকেজ এতে আছে।

রিপোজিটরির রুটে টার্মিনালে নিচের কমান্ডটি চালিয়ে এগুলো ইনস্টল করতে পারেন:

```bash
pip install -r requirements.txt
```

দ্বন্দ্ব ও সমস্যা এড়াতে Python ভার্চুয়াল পরিবেশ তৈরির সুপারিশ করছি।

## VSCode সেটআপ

নিশ্চিত করুন যে VSCode-এ Python-এর সঠিক সংস্করণ ব্যবহার করছেন।

![ছবি](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry ও Microsoft Foundry Agent Service সেট আপ করুন

### ধাপ ১: Microsoft Foundry প্রজেক্ট তৈরি করুন

নোটবুকগুলো চালাতে আপনার একটি Microsoft Foundry **প্রজেক্ট** ডেপ্লয় করা মডেলসহ প্রয়োজন। আগে থেকেই একটির অ্যাক্সেস থাকলে, ধাপ ২-এ যান। অন্যথায়, বর্তমান Microsoft Foundry অভিজ্ঞতায় প্রজেক্ট তৈরি করুন; হাবের প্রয়োজন নেই।

1. যান [ai.azure.com](https://ai.azure.com) এবং আপনার Azure অ্যাকাউন্ট দিয়ে সাইন ইন করুন।
2. নির্বাচন করুন **প্রজেক্ট তৈরি করুন** এবং প্রজেক্ট তৈরি করতে নির্দেশনাগুলো অনুসরণ করুন।
3. প্রজেক্টে যান **বিল্ড** → **মডেল**, একটি সমর্থিত মডেল নির্বাচন করে ডেপ্লয় করুন।

### ধাপ ২: আপনার প্রজেক্টের এন্ডপয়েন্ট ও মডেল ডেপ্লয়মেন্টের নাম সংগ্রহ করুন

Microsoft Foundry পোর্টালে আপনার প্রজেক্ট থেকে:

- **প্রজেক্ট এন্ডপয়েন্ট** — যান **ওভারভিউ** পৃষ্ঠায় গিয়ে এন্ডপয়েন্ট URL কপি করুন।

![প্রজেক্ট কানেকশন স্ট্রিং](../../../translated_images/bn/project-endpoint.8cf04c9975bbfbf1.webp)

- **মডেল ডেপ্লয়মেন্টের নাম** — যান **বিল্ড** → **মডেল**, আপনার ডেপ্লয় করা মডেল নির্বাচন করে এর ডেপ্লয়মেন্টের নাম লিখে রাখুন।

### ধাপ ৩: Azure-এ সাইন ইন করুন `az login`

চালান `az login` টার্মিনালে **যে মেশিনে বা Codespace-এ আপনার Jupyter কার্নেল চলে**. ধাপ ১-এর প্রজেক্ট থাকা সাবস্ক্রিপশনটি নির্বাচন করুন।

#### ব্যক্তিগত Microsoft অ্যাকাউন্ট

একটি ব্যক্তিগত Microsoft অ্যাকাউন্ট (যেমন `@hotmail.com` অথবা `@outlook.com`) Azure ফ্রি বা পে-অ্যাজ-ইউ-গো সাবস্ক্রিপশন থাকলে এই নোটবুকগুলো ব্যবহার করা যায়। আপনার **নেই** কাজের বা স্কুলের অ্যাকাউন্ট, কিংবা নতুন টেন্যান্ট দরকার। আপনার সাবস্ক্রিপশন আগে থেকেই একটি Microsoft Entra টেন্যান্টের সঙ্গে যুক্ত, যাকে প্রায়ই বলা হয় **ডিফল্ট ডিরেক্টরি**. তবুও উপলভ্য মডেল ডেপ্লয়মেন্ট ও কোটা লাগবে; মডেল কলের জন্য খরচ হতে পারে।

Azure পোর্টালে, আপনার সাবস্ক্রিপশন থাকা ডিরেক্টরিতে যান এবং কপি করুন **Microsoft Entra ID → ওভারভিউ → টেন্যান্ট ID**. CLI-তে সঠিক সাবস্ক্রিপশন আগে থেকেই নির্বাচিত থাকলে, `az account show --query tenantId -o tsv` একই ID দেয়। নিচের প্লেসহোল্ডারগুলো প্রতিস্থাপন করুন (কৌণিক বন্ধনীসহ):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **কেন `az login`?** এই নোটবুকগুলো ব্যবহার করে `AzureCliCredential` তাই এগুলো আপনার বেছে নেওয়া CLI পরিচয় ব্যবহার করে, এডিটরে ক্যাশ করা অন্য কোনো অ্যাকাউন্ট নয়। মডেল API কী লাগে না। সাধারণত আপনি **না** পাঠান `--scope`: SDK পরিষেবার জন্য একটি টোকেন চায়। CLI যদি Foundry audience-এর জন্য আবার সাইন ইন করতে বলে, তাহলে ব্যবহার করুন `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`। উপসর্গটি `https://` অক্ষত রাখুন।

#### শিক্ষার্থীকে প্রজেক্টে অ্যাক্সেস দিন

বিদ্যমান ডেপ্লয়মেন্টের বিপরীতে এই নোটবুকগুলো চালাতে ব্যবহার করুন **Foundry User** (আগে যার নাম ছিল **Azure AI User**) এতে **Foundry প্রজেক্ট**, অথবা এর প্যারেন্ট রিসোর্স থেকে উত্তরাধিকারসূত্রে পাওয়া সমতুল্য ডেটা-প্লেন অনুমতি। এই ভূমিকা প্রজেক্ট ইনফারেন্স ও এজেন্ট তৈরি সমর্থন করে। Azure রিসোর্স দেখার বা পরিচালনার অনুমতি থাকলেই ডেটা-প্লেন অ্যাক্সেস পাওয়া যায় না। ধাপ ১-এ প্রজেক্ট তৈরি ও মডেল ডেপ্লয় করা আলাদা প্রশাসনিক কাজ।

প্রজেক্টের **অ্যাক্সেস নিয়ন্ত্রণ (IAM)**, ভূমিকা যোগ করার আগে শিক্ষার্থীর অ্যাক্সেস পরীক্ষা করুন। প্রয়োজন হলে, ওই স্কোপে ভূমিকা বরাদ্দের অনুমতিসম্পন্ন কাউকে বলুন (যেমন, একজন **Owner** সেখানে) নিচের কমান্ডটি চালাতে। শিক্ষার্থীর **প্রজেক্টের টেন্যান্টে থাকা ব্যবহারকারী অবজেক্ট ID**, ব্যবহার করুন—ইমেইল, টেন্যান্ট ID বা সাবস্ক্রিপশন ID নয়। সাইন ইন করার পর শিক্ষার্থী এটি পেতে পারেন `az ad signed-in-user show --query id -o tsv`। প্রজেক্টের পূর্ণ Azure কপি করুন **রিসোর্স ID** (যার শেষে থাকবে `/accounts/<account>/projects/<project>`) প্রজেক্টের পোর্টাল প্রপার্টি থেকে; এটি **নয়** HTTPS এন্ডপয়েন্ট।

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

এটি সুপারিশকৃত স্থায়ী ভূমিকা ID, দেখুন [Microsoft Learn: Foundry-এর জন্য ভূমিকা-ভিত্তিক অ্যাক্সেস নিয়ন্ত্রণ](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)নতুন বরাদ্দ কার্যকর হতে কয়েক মিনিট সময় দিন।

### ধাপ ৪: আপনার `.env` ফাইল তৈরি করুন

উদাহরণ ফাইলটি কপি করুন:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

খুলুন `.env` এবং এই দুটি মান পূরণ করুন:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| ভেরিয়েবল | কোথায় পাবেন |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry পোর্টাল → আপনার প্রজেক্ট → **ওভারভিউ** পৃষ্ঠা |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry পোর্টাল → **বিল্ড** → **মডেল** → আপনার ডেপ্লয় করা মডেলের ডেপ্লয়মেন্টের নাম |
| `AZURE_TENANT_ID` (ঐচ্ছিক) | টোকেন অনুরোধগুলো প্রজেক্টের ডিরেক্টরিতে সীমাবদ্ধ রাখতে ধাপ ৩-এর টেন্যান্ট ID সেট করুন। সক্রিয় CLI ডিরেক্টরি ব্যবহার করতে চাইলে এটি সেট করবেন না। |

বেশিরভাগ পাঠের জন্য এতটুকুই যথেষ্ট! নোটবুকগুলো স্বয়ংক্রিয়ভাবে প্রমাণীকরণ করবে আপনার `az login` সেশনের মাধ্যমে।

### ধাপ ৫: Python নির্ভরতা ইনস্টল করুন

```bash
pip install -r requirements.txt
```

আগে তৈরি করা ভার্চুয়াল পরিবেশের ভেতরে এটি চালান, তারপর সেই পরিবেশটিকে নোটবুকের Jupyter কার্নেল হিসেবে নির্বাচন করুন।

### আপনার সেটআপ যাচাই করুন

- [ ] চালান `az account show` কার্নেলের পরিবেশে। পরীক্ষা করুন `tenantId` এবং সাবস্ক্রিপশন `id` Azure পোর্টালে Foundry প্রজেক্টের জন্য দেখানো ডিরেক্টরি ও সাবস্ক্রিপশনের সঙ্গে মিলিয়ে।
- [ ] চালান `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`। টাইমস্ট্যাম্প থাকলে বুঝবেন Entra একটি Foundry টোকেন দিয়েছে; কোয়েরিটি টোকেনটি প্রিন্ট করা এড়ায়। এটি **না** প্রজেক্টের অনুমতি পরীক্ষা করে।
- [ ] সেই সাবস্ক্রিপশনের Foundry রিসোর্স ও প্রজেক্ট খুলুন। এর **ওভারভিউ → প্রজেক্ট এন্ডপয়েন্ট** এর সঙ্গে তুলনা করুন `AZURE_AI_PROJECT_ENDPOINT` আপনার `.env`-এ, অ্যাকাউন্টের হোস্টনেম ও `/api/projects/<project-name>`সহ। একই প্রজেক্টে ডেপ্লয়মেন্টের নাম পরীক্ষা করুন। শুধু URL দেখে সাবস্ক্রিপশন বা টেন্যান্ট শনাক্ত করা যায় না।
- [ ] এর পরে `az login`, `az account set` অথবা `.env` পরিবর্তন করলে, Jupyter কার্নেল পুনরায় চালু করুন, তারপর প্রথম সেল থেকে নোটবুক চালান। প্রিফ্লাইট পরীক্ষা কনফিগারেশন ও টোকেন সংগ্রহ যাচাই করে; প্রথম এজেন্ট রান পরিষেবায় অ্যাক্সেস যাচাই করে। সাহায্য চাইলে টোকেন বা অ্যাকাউন্টের অমোছা আউটপুট শেয়ার করবেন না।

## ঐচ্ছিক সেটআপ: Foundry IQ (Azure AI Search; পাঠ ৫ ও ১৬)

পাঠ ৫ ও ১৬-তে ডিফল্টভাবে ব্যবহার করা হয় একটি **ইন-মেমরি নলেজ বেস** । পাঠ ৫ কখনো Search পরিষেবার সঙ্গে যোগাযোগ করে না। পাঠ ১৬ বিদ্যমান ইনডেক্স ব্যবহার করে শুধু তখনই, যখন **দুটিই** `AZURE_SEARCH_SERVICE_ENDPOINT` এবং `AZURE_SEARCH_API_KEY` সেট করা থাকে। এটি শুধু ইনডেক্সে কোয়েরি করে, তাই ব্যবহার করুন একটি **কোয়েরি কী**, অ্যাডমিন কী নয়। দেখুন [পাঠ ১৬-এর পূর্বশর্ত](../16-deploying-scalable-agents/README.md#prerequisites) ইনডেক্সের ফিল্ডগুলোর জন্য।

নিচের RBAC ধাপগুলো আলাদা ইনডেক্স-তৈরির নির্দেশিকা ও আপনার নিজস্ব কোডের জন্য প্রযোজ্য। পাঠের নোটবুকগুলোর ক্ষেত্রে এগুলো বাদ দিন; এগুলো পাঠ ১৬-তে কী ছাড়া Search সক্রিয় করে না।

1. **ভূমিকা-ভিত্তিক অ্যাক্সেস সক্রিয় করুন** আপনার Search পরিষেবায়:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **প্রয়োজনীয় ভূমিকা নিজেকে বরাদ্দ করুন** (তৈরি করতে/ইনডেক্স লোড ও কোয়েরি করতে):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **এন্ডপয়েন্ট যোগ করুন** আপনার `.env` ফাইলে:

| ভেরিয়েবল | কোথায় পাবেন |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure পোর্টাল → আপনার **Azure AI Search** রিসোর্স → **ওভারভিউ** → URL |
| `AZURE_SEARCH_API_KEY` | ঐচ্ছিক পাঠ ১৬ ইন্টিগ্রেশনের জন্য: Azure পোর্টাল → আপনার Search পরিষেবা → **সেটিংস** → **কী** → **কোয়েরি কী পরিচালনা করুন** |

> **কী ছাড়া কেন?** অ্যাডমিন কী আপনার Search পরিষেবায় লেখার পূর্ণ অ্যাক্সেস দেয় এবং এর মাধ্যমে ফাঁস হতে পারে `.env` ফাইল। RBAC ব্যবহার করলে, আপনার `az login` পরিচয়ই ব্যবহৃত হয়—কোর্সের নোটবুকগুলোতে ব্যবহৃত একই কী-ছাড়া Entra ID পদ্ধতি (এর মাধ্যমে `AzureCliCredential` / `DefaultAzureCredential`)। দেখুন [ভূমিকা ব্যবহার করে Azure AI Search-এ সংযোগ করুন](https://learn.microsoft.com/azure/search/search-security-rbac).

দেখুন [Azure AI Search সেটআপ নির্দেশিকা](./AzureSearch.md) Python ও .NET-এ সম্পূর্ণ ইনডেক্স-তৈরির নমুনার জন্য।

## সরাসরি Azure OpenAI কল করা নোটবুকগুলোর জন্য অতিরিক্ত সেটআপ

পাঠ ২-এর Azure OpenAI সংস্করণ এবং পাঠ ৬-এর system-message নোটবুক সরাসরি **Azure OpenAI** ব্যবহার করে, Foundry project-এর মাধ্যমে নয়। যেসব নমুনায় এগুলো ব্যবহার করা হয়, শুধু সেগুলোর জন্য নিচের ভেরিয়েবলগুলো সেট করুন; এগুলো `*-python-agent-framework.ipynb`.

| ভেরিয়েবল | কোথায় পাবেন |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → আপনার **Azure OpenAI** রিসোর্স → **Keys and Endpoint** → Endpoint (যেমন `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | আপনার ডেপ্লয় করা মডেলের নাম (যেমন `gpt-5-mini`) যেটি Responses API সমর্থন করে |
| `AZURE_OPENAI_API_KEY` | ঐচ্ছিক — শুধুমাত্র `az login` / Entra ID |

> Responses API স্থিতিশীল `/openai/v1/` এন্ডপয়েন্ট ব্যবহার করে, তাই `api-version` প্রয়োজন হয় না। সাইন ইন করুন `az login` keyless Entra ID প্রমাণীকরণ ব্যবহার করতে।

## বিকল্প প্রদানকারী: MiniMax (OpenAI-সামঞ্জস্যপূর্ণ)

[MiniMax](https://platform.minimaxi.com/) বৃহৎ কনটেক্সটের মডেল সরবরাহ করে (সর্বোচ্চ 204K টোকেন পর্যন্ত) OpenAI-সামঞ্জস্যপূর্ণ API-এর মাধ্যমে। Microsoft Agent Framework-এর `OpenAIChatClient` যেকোনো OpenAI-সামঞ্জস্যপূর্ণ এন্ডপয়েন্টে কাজ করে, তাই যেসব পাঠে `OpenAIChatClient`.

ব্যবহার করা হয়, সেগুলোর জন্য MiniMax-কে সরাসরি বিকল্প হিসেবে ব্যবহার করতে পারেন। এই ভেরিয়েবলগুলো যোগ করুন আপনার `.env` ফাইলে:

| ভেরিয়েবল | কোথায় পাবেন |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | ব্যবহার করুন `https://api.minimax.io/v1` (ডিফল্ট মান) |
| `MINIMAX_MODEL_ID` | যে মডেলটি ব্যবহার করবেন তার নাম (যেমন, `MiniMax-M3`) |

**নমুনা মডেল**: `MiniMax-M3` (প্রস্তাবিত), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (আরও দ্রুত সাড়া)। মডেলের নাম ও প্রাপ্যতা সময়ের সঙ্গে বদলাতে পারে, এবং কোনো নির্দিষ্ট মডেলে অ্যাক্সেস আপনার অ্যাকাউন্টের ওপর নির্ভর করতে পারে।

যেসব কোড নমুনায় `OpenAIChatClient` (ব্যবহার করা হয়, যেমন পাঠ ১৪-এর হোটেল বুকিং ওয়ার্কফ্লো,) আপনার MiniMax কনফিগারেশন স্বয়ংক্রিয়ভাবে শনাক্ত করে ব্যবহার করবে, যখন `MINIMAX_API_KEY` সেট করা থাকবে।

## বিকল্প প্রদানকারী: Novita AI (OpenAI-সামঞ্জস্যপূর্ণ)

[Novita AI](https://novita.ai/llm-api) ওপেন-সোর্স ও অত্যাধুনিক LLM-এর জন্য OpenAI-সামঞ্জস্যপূর্ণ API সরবরাহ করে (DeepSeek, Llama, Qwen এবং আরও অনেক কিছু)। Microsoft Agent Framework-এর `OpenAIChatClient` যেকোনো OpenAI-সামঞ্জস্যপূর্ণ এন্ডপয়েন্টে কাজ করে, তাই Azure OpenAI বা OpenAI-এর সরাসরি বিকল্প হিসেবে Novita AI ব্যবহার করতে পারেন।

এই ভেরিয়েবলগুলো যোগ করুন আপনার `.env` ফাইলে:

| ভেরিয়েবল | কোথায় পাবেন |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | ব্যবহার করুন `https://api.novita.ai/openai/v1` (ডিফল্ট মান) |
| `NOVITA_MODEL_ID` | যে মডেলটি ব্যবহার করবেন তার নাম (যেমন, `moonshotai/kimi-k3`) |

**নমুনা মডেল**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`। Novita AI আরও অনেক ওপেন-সোর্স মডেল পরিবারও হোস্ট করে (Llama, Qwen, GLM এবং আরও অনেক কিছু) — বর্তমান [Novita AI মডেল লাইব্রেরি](https://novita.ai/llm-api) দেখে উপলভ্য মডেল ও তাদের মডেল ID-এর তালিকা জেনে নিন।

বর্তমান নমুনাগুলো স্বয়ংক্রিয়ভাবে `NOVITA_*` ভেরিয়েবলগুলো ব্যবহার করে না। Novita AI ব্যবহার করতে, যে নমুনাটি চালাচ্ছেন তাতে `OpenAIChatClient` তৈরির সময় এই মানগুলো স্পষ্টভাবে পাস করুন।

## বিকল্প প্রদানকারী: Foundry Local (ডিভাইসেই মডেল চালান)

[Foundry Local](https://foundrylocal.ai) একটি হালকা রানটাইম, যা ভাষার মডেল ডাউনলোড, পরিচালনা ও পরিবেশন করে **সম্পূর্ণ আপনার নিজের মেশিনে** OpenAI-সামঞ্জস্যপূর্ণ API-এর মাধ্যমে — ক্লাউডের প্রয়োজন নেই।

Microsoft Agent Framework-এর `OpenAIChatClient` যেকোনো OpenAI-সামঞ্জস্যপূর্ণ এন্ডপয়েন্টে কাজ করে বলে, Foundry Local হলো Azure OpenAI-এর সরাসরি স্থানীয় বিকল্প।

**১. Foundry Local ইনস্টল করুন**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**২. একটি মডেল ডাউনলোড করে চালান** (এতে স্থানীয় পরিষেবাটিও চালু হবে):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**৩. Python SDK ইনস্টল করুন** মডেল লোড করতে এবং স্থানীয় এন্ডপয়েন্ট চালু করতে এটি ব্যবহার করা হয়:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**৪. Microsoft Agent Framework-কে আপনার স্থানীয় মডেল ব্যবহারের নির্দেশ দিন:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **দ্রষ্টব্য:** Foundry Local একটি OpenAI-সামঞ্জস্যপূর্ণ **Chat Completions** এন্ডপয়েন্ট দেয়। স্থানীয় ডেভেলপমেন্ট ও অফলাইন পরিস্থিতিতে এটি ব্যবহার করুন। সম্পূর্ণ **Responses API** বৈশিষ্ট্যসমষ্টির জন্য (স্টেটফুল কথোপকথন ইত্যাদি)ব্যবহার করতে Azure OpenAI বা Microsoft Foundry project ব্যবহার করুন।

## পাঠ ৮-এর জন্য অতিরিক্ত সেটআপ (Bing Grounding ওয়ার্কফ্লো)

পাঠ ৮-এর শর্তসাপেক্ষ ওয়ার্কফ্লো নমুনায় ব্যবহার করা হয় **Bing Search দিয়ে Grounding**. এর জন্য আপনার Foundry project-এর সঙ্গে সংযুক্ত আলাদা, অর্থপ্রদত্ত Bing রিসোর্স এবং এই টুল সমর্থনকারী একটি মডেল ডেপ্লয়মেন্ট প্রয়োজন। রিসোর্সটি তৈরি ও সংযুক্ত করতে project administrator-কে বলুন; প্রতিদিনের নোটবুক ব্যবহারকারীদের শুধু বিদ্যমান project সংযোগ ব্যবহারের অনুমতি প্রয়োজন। দেখুন [Bing Search টুল দিয়ে grounding agent তৈরি](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) বর্তমান সেটআপের ধাপগুলো জানতে।

এই ভেরিয়েবলটি সেট করুন `.env` যদি নমুনাটি চালানোর পরিকল্পনা থাকে:

| ভেরিয়েবল | কোথায় পাবেন |
|----------|-----------------|
| `BING_CONNECTION_ID` | আপনার Foundry project-এ খুলুন **Connections**, Bing Search সংযোগটি নির্বাচন করুন এবং এর সম্পূর্ণ project connection ID কপি করুন। দেখুন [Bing Search সেটআপ নির্দেশিকা](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## সমস্যা সমাধান

### “tenant-এর বিরুদ্ধে প্রমাণীকরণ ব্যর্থ হয়েছে” বা AADSTS ত্রুটি

project-এর directory পরীক্ষা করুন, তারপর চালান `az login --tenant "<tenant-id>"` এবং আবার তার subscription নির্বাচন করুন। আপনি যদি `AZURE_TENANT_ID`সেট করে থাকেন, তাহলে সেটি অবশ্যই মিলতে হবে। যেকোনো ইন্টারঅ্যাক্টিভ MFA বা সম্মতির অনুরোধ সম্পন্ন করুন। ত্রুটি থাকলে, নির্দিষ্ট AADSTS কোড ব্যবহার করে সমস্যাটি নির্ণয় করুন; নতুন directory তৈরি করলে বিদ্যমান project-এ অ্যাক্সেস পাওয়া যায় না।

### 401 বা 403 PermissionDenied

একটি **401** সাধারণত বোঝায় যে পরিষেবাটি টোকেন গ্রহণ করেনি: [আপনার সেটআপ যাচাই করুন](#verify-your-setup)এ সাইন-ইন, tenant, project endpoint এবং token audience পরীক্ষা করুন। সফলভাবে টোকেন পাওয়ার পর **403** এর অর্থ সাধারণত, সাইন-ইন করা principal-এর ওই project-এ **Foundry User** ভূমিকা নেই। আবার চেষ্টা করার আগে কার্যকর অ্যাসাইনমেন্ট, scope এবং তা কার্যকর হতে লাগা সময় পরীক্ষা করুন। সরাসরি Azure OpenAI মডেল কল সফল হওয়া মানেই Foundry Agent Service-এ অ্যাক্সেস আছে, এমন নয়।

### টার্মিনাল কাজ করে, কিন্তু নোটবুক করে না

VS Code-এ ব্যবহার করুন **কার্নেল নির্বাচন করুন** যে Python পরিবেশে আপনি `requirements.txt`ইনস্টল করেছেন, সেটি বেছে নিতে। নিশ্চিত না হলে নোটবুকে `import sys; print(sys.executable)` দেখুন। স্থানীয় টার্মিনাল, রিমোট কার্নেল এবং Codespace-এ CLI সেশন আলাদা হতে পারে। কার্নেল যেখানে চলে, সেখানে সাইন ইন করুন; পুরোনো shell ভেরিয়েবল যেন `.env`ওভাররাইড না করে তা পরীক্ষা করুন, কার্নেল পুনরায় চালু করুন এবং প্রথম সেল থেকে আবার চালান। VS Code Azure অ্যাকাউন্টটি `az account show`থেকে আলাদা হতে পারে; এই নোটবুকগুলো ইচ্ছাকৃতভাবে পরেরটি ব্যবহার করে।

অন্য কোনো নমুনায় যদি `DefaultAzureCredential`, [এর credential chain](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) ব্যবহার করা হয়, তাহলে সেটি CLI-এর আগে পরিবেশে কনফিগার করা service principal, managed identity বা ক্যাশ করা VS Code identity নির্বাচন করতে পারে। কোন identity-র project role আছে, তা পরীক্ষা করুন। স্থানীয় CLI-ভিত্তিক অনুশীলনের জন্য ব্যবহার করুন `AzureCliCredential` অনিচ্ছাকৃত identity-তে অনুমতি দেওয়ার বদলে।

### Windows-এ সাইন-ইন উইন্ডো ব্যর্থ হয় বা রিমোট অবস্থায় খোলে না

Windows Web Account Manager (WAM) ত্রুটি হলে, browser দিয়ে সাইন ইন করার চেষ্টা করুন: চালান `az config set core.enable_broker_on_windows=false`তারপর `az login --tenant "<tenant-id>"`। WAM ফিরিয়ে আনতে অপশনটি আবার সেট করুন `true` । Codespaces, SSH বা ব্রাউজারবিহীন অন্য পরিবেশে চালান `az login --tenant "<tenant-id>" --use-device-code` **রিমোট টার্মিনালে** এবং এর নির্দেশনা অনুসরণ করুন। দেখুন [ইন্টারঅ্যাক্টিভ Azure CLI সাইন-ইন](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS-এ SSL সার্টিফিকেট যাচাইকরণজনিত ত্রুটি

আপনি macOS ব্যবহার করলে এবং এ ধরনের ত্রুটির সম্মুখীন হলে:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

macOS-এ Python-এর একটি পরিচিত সমস্যা হলো, সিস্টেম SSL সার্টিফিকেটগুলো স্বয়ংক্রিয়ভাবে বিশ্বস্ত হিসেবে চিহ্নিত হয় না। নিচের সমাধানগুলো ক্রমানুসারে চেষ্টা করুন:

**বিকল্প ১: Python-এর Install Certificates স্ক্রিপ্ট চালান (প্রস্তাবিত)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**বিকল্প ২: ইনস্টল করে ব্যবহার করুন `truststore`**

```bash
pip install truststore
```

এরপর নেটওয়ার্কে কোনো অনুরোধ পাঠানোর আগে আপনার নোটবুক বা স্ক্রিপ্টের শুরুতে নিচেরটি যোগ করুন:

```python
import truststore
truststore.inject_into_ssl()
```

## কোথাও আটকে গেছেন?

এই সেটআপ চালাতে কোনো সমস্যা হলে, আমাদের <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord-এ যোগ দিন</a> অথবা <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">একটি issue তৈরি করুন</a>.

## পরবর্তী পাঠ

এখন আপনি এই কোর্সের কোড চালানোর জন্য প্রস্তুত। AI Agent-এর জগৎ সম্পর্কে আরও জানতে শুভকামনা! 

[AI Agent এবং Agent ব্যবহারের ক্ষেত্রগুলোর পরিচিতি](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->