# কোর্স সেটআপ

## ভূমিকা

এই পাঠে কোর্সের কোডের নমুনাগুলো কীভাবে চালাতে হয় তা দেখানো হবে।

## অন্যান্য শিক্ষার্থীদের সঙ্গে যোগ দিন এবং সাহায্য নিন

আপনার রিপো ক্লোন করার আগে যোগ দিন [AI Agents For Beginners Discord চ্যানেলে](https://aka.ms/ai-agents/discord) সেটআপে সাহায্য, কোর্স সম্পর্কে প্রশ্ন, কিংবা অন্যান্য শিক্ষার্থীদের সঙ্গে যোগাযোগের জন্য।

## এই রিপো ক্লোন বা ফর্ক করুন

শুরু করতে GitHub রিপোজিটরিটি ক্লোন বা ফর্ক করুন। এতে কোর্সের উপকরণগুলোর নিজস্ব একটি সংস্করণ তৈরি হবে, যা দিয়ে আপনি কোড চালাতে, পরীক্ষা করতে এবং পরিবর্তন করতে পারবেন!

এটি করতে লিংকে ক্লিক করুন <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">রিপোটি ফর্ক করুন</a>

এখন নিচের লিংকে এই কোর্সের নিজের ফর্ক করা সংস্করণটি থাকার কথা:

![ফর্ক করা রিপো](../../../translated_images/bn/forked-repo.33f27ca1901baa6a.webp)

### শ্যালো ক্লোন (কর্মশালার জন্য সুপারিশকৃত / Codespaces)

  >সম্পূর্ণ রিপোজিটরিটি বেশ বড় হতে পারে (~৩ জিবি) সম্পূর্ণ ইতিহাস ও সব ফাইল ডাউনলোড করলে। আপনি যদি শুধু কর্মশালায় অংশ নেন বা কয়েকটি পাঠের ফোল্ডারই দরকার হয়, তাহলে শ্যালো ক্লোন (অথবা স্পার্স ক্লোন) অনেক কম ডেটা ডাউনলোড করে।

#### দ্রুত শ্যালো ক্লোন — ন্যূনতম ইতিহাস, সব ফাইল

প্রতিস্থাপন করুন `<your-username>` নিচের কমান্ডগুলোতে আপনার ফর্কের URL দিয়ে (অথবা চাইলে আপস্ট্রিম URL দিয়ে).

শুধু সাম্প্রতিক কমিটের ইতিহাস ক্লোন করতে (ছোট ডাউনলোড):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

একটি নির্দিষ্ট ব্রাঞ্চ ক্লোন করতে:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### আংশিক (স্পার্স) ক্লোন — ন্যূনতম ব্লব + শুধু নির্বাচিত ফোল্ডার

এতে partial clone এবং sparse-checkout ব্যবহার করা হয় (এর জন্য Git 2.25+ দরকার; partial clone সমর্থনকারী আধুনিক Git ব্যবহার করার পরামর্শ দেওয়া হয়):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

রিপো ফোল্ডারে যান:

```bash
cd ai-agents-for-beginners
```

এরপর আপনার প্রয়োজনীয় ফোল্ডারগুলো নির্দিষ্ট করুন (নিচের উদাহরণে দুটি ফোল্ডার দেখানো হয়েছে):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

ক্লোন করার পর ফাইলগুলো যাচাই করে নিলে, যদি শুধু ফাইলগুলোই দরকার হয় এবং জায়গা খালি করতে চান (Git-এর ইতিহাস ছাড়া)তাহলে রিপোজিটরির মেটাডেটা মুছে দিন (💀এটি ফিরিয়ে আনা যাবে না — Git-এর সব কার্যকারিতা হারাবেন):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces ব্যবহার (স্থানীয়ভাবে বড় ডাউনলোড এড়াতে সুপারিশকৃত)

- এই রিপোর জন্য একটি নতুন Codespace তৈরি করুন [GitHub UI](https://github.com/codespaces).  

- নতুন তৈরি করা Codespace-এর টার্মিনালে, শ্যালো ক্লোনের যেকোনো একটি কমান্ড চালান/উপরের স্পার্স ক্লোন কমান্ডগুলো চালিয়ে আপনার প্রয়োজনীয় পাঠের ফোল্ডারগুলো Codespace workspace-এ আনুন।
- ঐচ্ছিক: Codespaces-এর ভেতরে ক্লোন করার পর অতিরিক্ত জায়গা খালি করতে .git মুছে ফেলুন (মুছে ফেলার কমান্ডগুলো উপরে দেখুন).
- দ্রষ্টব্য: আপনি যদি রিপোটি সরাসরি Codespaces-এ খুলতে চান (অতিরিক্ত ক্লোন ছাড়া)তাহলে মনে রাখবেন, Codespaces devcontainer পরিবেশ তৈরি করবে এবং আপনার প্রয়োজনের চেয়ে বেশি কিছু সরবরাহ করতে পারে।

#### পরামর্শ

- সম্পাদনা ও/কমিট করতে চাইলে ক্লোন URL-টি সব সময় আপনার ফর্কের URL দিয়ে প্রতিস্থাপন করুন।
- পরে আরও ইতিহাস বা ফাইলের প্রয়োজন হলে, সেগুলো fetch করতে পারেন অথবা অতিরিক্ত ফোল্ডার অন্তর্ভুক্ত করতে sparse-checkout সমন্বয় করতে পারেন।

## কোড চালানো

এই কোর্সে Jupyter Notebooks-এর একটি ধারাবাহিকতা রয়েছে, যেগুলো চালিয়ে AI Agent তৈরির হাতে-কলমে অভিজ্ঞতা নিতে পারবেন।

Foundry নোটবুকগুলোতে ব্যবহার করা হয় **Microsoft Agent Framework (MAF)**. `FoundryChatClient` এতে অনুরোধ পাঠানো হয় **আপনার Foundry প্রজেক্টের Responses API-তে**. এজেন্ট এবং এর Python টুলগুলো kernel-এ চলে; এটি কল করলে `as_agent()` কোনো হোস্ট করা এজেন্ট প্রকাশ করা হয় না।

নিচের নির্দেশাবলি প্রযোজ্য `*-python-agent-framework.ipynb` নোটবুকগুলোর ক্ষেত্রে। Azure OpenAI এবং স্থানীয় মডেলের আলাদা নোটবুকসহ অন্যান্য Python নমুনাগুলোর নিজস্ব পূর্বশর্ত রয়েছে।

## প্রয়োজনীয়তা

- Python 3.12+
  - **দ্রষ্টব্য**: Python3.12 ইনস্টল করা না থাকলে, এটি ইনস্টল করে নিন। এরপর requirements.txt ফাইল থেকে সঠিক সংস্করণগুলো ইনস্টল হচ্ছে কি না নিশ্চিত করতে python3.12 ব্যবহার করে venv তৈরি করুন।
  
    >উদাহরণ

    Python venv ডিরেক্টরি তৈরি করুন:

    ```bash
    python -m venv venv
    ```

    এরপর venv পরিবেশটি সক্রিয় করুন:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: .NET ব্যবহার করা কোডের নমুনাগুলোর জন্য ইনস্টল করে নিন [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) বা তার পরের সংস্করণ। এরপর ইনস্টল করা .NET SDK সংস্করণটি দেখুন:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — প্রমাণীকরণের জন্য প্রয়োজন। এখান থেকে ইনস্টল করুন [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure সাবস্ক্রিপশন** — Microsoft Foundry এবং Microsoft Foundry Agent Service ব্যবহারের জন্য।
- **Microsoft Foundry প্রজেক্ট** — এমন একটি প্রজেক্ট যাতে একটি মডেল ডিপ্লয় করা আছে (যেমন, `gpt-5-mini`)। দেখুন [ধাপ ১](#step-1-create-a-microsoft-foundry-project) নিচে।

আমরা একটি `requirements.txt` ফাইল এই রিপোজিটরির মূল ফোল্ডারে রেখেছি, যাতে কোডের নমুনাগুলো চালানোর জন্য প্রয়োজনীয় সব Python প্যাকেজ রয়েছে।

রিপোজিটরির মূল ফোল্ডারে টার্মিনাল খুলে নিচের কমান্ডটি চালিয়ে প্যাকেজগুলো ইনস্টল করতে পারেন:

```bash
pip install -r requirements.txt
```

দ্বন্দ্ব ও সমস্যা এড়াতে Python ভার্চুয়াল এনভায়রনমেন্ট তৈরির পরামর্শ দিচ্ছি।

## VSCode সেটআপ

VSCode-এ Python-এর সঠিক সংস্করণ ব্যবহার করছেন কি না নিশ্চিত করুন।

![ছবি](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry এবং Microsoft Foundry Agent Service সেটআপ করুন

### ধাপ ১: Microsoft Foundry প্রজেক্ট তৈরি করুন

নোটবুকগুলো চালাতে আপনার একটি Microsoft Foundry **প্রজেক্ট** এবং ডিপ্লয় করা মডেল দরকার। আগে থেকেই অ্যাক্সেস থাকলে ধাপ ২-এ যান। অন্যথায়, বর্তমান Microsoft Foundry পরিবেশে প্রজেক্টটি তৈরি করুন; হাবের প্রয়োজন নেই।

1. যান [ai.azure.com](https://ai.azure.com) এবং আপনার Azure অ্যাকাউন্ট দিয়ে সাইন ইন করুন।
2. নির্বাচন করুন **প্রজেক্ট তৈরি করুন** এবং প্রজেক্ট তৈরির নির্দেশনাগুলো অনুসরণ করুন।
3. প্রজেক্টে যান **Build** → **Models**, একটি সমর্থিত মডেল নির্বাচন করে ডিপ্লয় করুন।

### ধাপ ২: আপনার প্রজেক্টের এন্ডপয়েন্ট ও মডেল ডিপ্লয়মেন্টের নাম সংগ্রহ করুন

Microsoft Foundry পোর্টালে আপনার প্রজেক্ট থেকে:

- **প্রজেক্ট এন্ডপয়েন্ট** — যান **Overview** পৃষ্ঠায় এবং এন্ডপয়েন্টের URL কপি করুন।

![প্রজেক্টের কানেকশন স্ট্রিং](../../../translated_images/bn/project-endpoint.8cf04c9975bbfbf1.webp)

- **মডেল ডিপ্লয়মেন্টের নাম** — যান **Build** → **Models**, আপনার ডিপ্লয় করা মডেলটি নির্বাচন করে তার ডিপ্লয়মেন্টের নাম লিখে রাখুন।

### ধাপ ৩: Azure-এ সাইন ইন করুন `az login`

টার্মিনালে চালান `az login` চালান **যে মেশিনে বা Codespace-এ আপনার Jupyter kernel চলছে, সেটিতে**. ধাপ ১-এর প্রজেক্টটি যে সাবস্ক্রিপশনে রয়েছে, সেটি বেছে নিন।

#### ব্যক্তিগত Microsoft অ্যাকাউন্ট

ব্যক্তিগত Microsoft অ্যাকাউন্ট (যেমন `@hotmail.com` অথবা `@outlook.com`) Azure ফ্রি বা pay-as-you-go সাবস্ক্রিপশনসহ ব্যবহার করে এই নোটবুকগুলো চালানো যায়। আপনার **নেই** কর্মস্থল বা শিক্ষাপ্রতিষ্ঠানের অ্যাকাউন্ট কিংবা নতুন টেন্যান্টের দরকার। আপনার সাবস্ক্রিপশনটি আগে থেকেই একটি Microsoft Entra টেন্যান্টের সঙ্গে যুক্ত, যেটিকে প্রায়ই বলা হয় **Default Directory**. তবুও ব্যবহারযোগ্য মডেল ডিপ্লয়মেন্ট ও কোটা থাকতে হবে; মডেল কলের জন্য খরচ হতে পারে।

Azure পোর্টালে আপনার সাবস্ক্রিপশন থাকা ডিরেক্টরিতে যান এবং কপি করুন **Microsoft Entra ID → Overview → Tenant ID**. CLI-তে আগে থেকেই সঠিক সাবস্ক্রিপশন নির্বাচিত থাকলে, `az account show --query tenantId -o tsv` একই ID দেখায়। নিচের স্থানধারকগুলো প্রতিস্থাপন করুন (কৌণিক বন্ধনীসহ):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **কেন `az login`?** এই নোটবুকগুলো ব্যবহার করে `AzureCliCredential` তাই আপনার বেছে নেওয়া CLI পরিচয় ব্যবহার করে, এডিটরে ক্যাশ করা অন্য কোনো অ্যাকাউন্ট নয়। মডেল API কী প্রয়োজন নেই। সাধারণত **নয়** পাস `--scope`: SDK সার্ভিসের জন্য একটি টোকেন চায়। Foundry audience-এর জন্য আবার সাইন ইন করতে CLI স্পষ্টভাবে বললে, ব্যবহার করুন `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`। `https://` উপসর্গটি রেখে দিন।

#### শিক্ষার্থীকে প্রজেক্টে অ্যাক্সেস দিন

আগে থেকে থাকা কোনো ডিপ্লয়মেন্ট ব্যবহার করে এই নোটবুকগুলো চালাতে, দিন **Foundry User** (আগে যার নাম ছিল **Azure AI User**) এ ভূমিকা **Foundry প্রজেক্টে**, অথবা এর অভিভাবক রিসোর্স থেকে পাওয়া সমতুল্য data-plane অনুমতি। এই ভূমিকা প্রজেক্টে ইনফারেন্স চালানো এবং এজেন্ট তৈরিতে সহায়তা করে। Azure রিসোর্স দেখার বা পরিচালনার অনুমতি থাকলেই data-plane অ্যাক্সেস পাওয়া যায় না। ধাপ ১-এ প্রজেক্ট তৈরি করা এবং মডেল ডিপ্লয় করা আলাদা প্রশাসনিক কাজ।

প্রজেক্টের **অ্যাক্সেস নিয়ন্ত্রণ (IAM)**, ভূমিকা যোগ করার আগে শিক্ষার্থীর অ্যাক্সেস যাচাই করুন। প্রয়োজন হলে, ওই scope-এ ভূমিকা নির্ধারণের অনুমতিসম্পন্ন কাউকে বলুন (যেমন, একজন **Owner** সেখানে) নিচের কমান্ডটি চালাতে। শিক্ষার্থীর **প্রজেক্টের টেন্যান্টে থাকা user object ID**, ব্যবহার করুন, ইমেইল, টেন্যান্ট ID বা সাবস্ক্রিপশন ID নয়। সাইন ইন করার পর শিক্ষার্থী এটি পেতে পারেন `az ad signed-in-user show --query id -o tsv`। প্রজেক্টের সম্পূর্ণ Azure **রিসোর্স ID** (শেষে থাকা `/accounts/<account>/projects/<project>`) পোর্টালের properties থেকে কপি করুন; এটি **নয়** HTTPS এন্ডপয়েন্ট।

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

এটি হলো প্রস্তাবিত স্থায়ী ভূমিকা ID, যা পাওয়া যাবে [Microsoft Learn: Foundry-এর ভূমিকা-ভিত্তিক অ্যাক্সেস নিয়ন্ত্রণ](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)এ। নতুন ভূমিকা কার্যকর হতে কয়েক মিনিট সময় দিন।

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
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry পোর্টাল → আপনার প্রজেক্ট → **Overview** পৃষ্ঠা |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry পোর্টাল → **Build** → **Models** → আপনার ডিপ্লয় করা মডেলের ডিপ্লয়মেন্টের নাম |
| `AZURE_TENANT_ID` (ঐচ্ছিক) | টোকেনের অনুরোধ প্রজেক্টের ডিরেক্টরিতে নির্দিষ্ট করতে ধাপ ৩ থেকে পাওয়া tenant ID দিন। সক্রিয় CLI ডিরেক্টরি ব্যবহার করতে চাইলে এটি ফাঁকা রাখুন। |

বেশিরভাগ পাঠের জন্য এতটুকুই যথেষ্ট! নোটবুকগুলো স্বয়ংক্রিয়ভাবে প্রমাণীকরণ করবে আপনার `az login` সেশনের মাধ্যমে।

### ধাপ ৫: Python নির্ভরতা ইনস্টল করুন

```bash
pip install -r requirements.txt
```

আগে তৈরি করা ভার্চুয়াল এনভায়রনমেন্টের ভেতরে এটি চালান, তারপর সেই এনভায়রনমেন্টটিকে নোটবুকের Jupyter kernel হিসেবে নির্বাচন করুন।

### আপনার সেটআপ যাচাই করুন

- [ ] চালান `az account show` kernel-এর পরিবেশে। যাচাই করুন `tenantId` এবং সাবস্ক্রিপশন `id` Azure পোর্টালে Foundry প্রজেক্টের জন্য দেখানো ডিরেক্টরি ও সাবস্ক্রিপশনের সঙ্গে মিলছে কি না।
- [ ] চালান `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`। টাইমস্ট্যাম্প দেখা গেলে বোঝা যায় Entra একটি Foundry টোকেন দিয়েছে; এই অনুসন্ধানে টোকেনটি নিজে দেখানো হয় না। এতে **হয় না** প্রজেক্টের অনুমতি পরীক্ষা।
- [ ] সেই সাবস্ক্রিপশনের Foundry রিসোর্স ও প্রজেক্ট খুলুন। মিলিয়ে দেখুন **Overview → Project endpoint** এর সঙ্গে `AZURE_AI_PROJECT_ENDPOINT` আপনার `.env`-এ, অ্যাকাউন্টের হোস্টনেম এবং `/api/projects/<project-name>`সহ। একই প্রজেক্টে ডিপ্লয়মেন্টের নামও যাচাই করুন। শুধু URL থেকে সাবস্ক্রিপশন বা টেন্যান্ট চেনা যায় না।
- [ ] এরপর `az login`, `az account set` অথবা কোনো `.env` সম্পাদনার পর Jupyter kernel রিস্টার্ট করুন, তারপর প্রথম সেল থেকে নোটবুক চালান। প্রাথমিক যাচাই কনফিগারেশন ও টোকেন সংগ্রহ পরীক্ষা করে; এজেন্ট প্রথমবার চালালে সার্ভিস অ্যাক্সেস পরীক্ষা হয়। সাহায্য চাইলে টোকেন বা অ্যাকাউন্টের অঢাকা তথ্য শেয়ার করবেন না।

## ঐচ্ছিক সেটআপ: Foundry IQ (Azure AI Search; পাঠ ৫ ও ১৬)

পাঠ ৫ ও ১৬-তে ডিফল্টভাবে ব্যবহার করা হয় একটি **মেমরিতে থাকা নলেজ বেস** । পাঠ ৫ কখনো Search সার্ভিসে যোগাযোগ করে না। পাঠ ১৬-তে আগে থেকে থাকা ইনডেক্স ব্যবহার করা হয় শুধু তখনই, যখন **দুটিই** `AZURE_SEARCH_SERVICE_ENDPOINT` এবং `AZURE_SEARCH_API_KEY` সেট করা থাকে। এটি শুধু ইনডেক্স থেকে অনুসন্ধান করে, তাই ব্যবহার করুন একটি **কোয়েরি কী**, অ্যাডমিন কী নয়। দেখুন [পাঠ ১৬-এর পূর্বশর্ত](../16-deploying-scalable-agents/README.md#prerequisites) ইনডেক্সের ফিল্ডগুলোর জন্য।

নিচের RBAC ধাপগুলো আলাদা ইনডেক্স-তৈরির নির্দেশিকা এবং আপনার নিজের কোডের জন্য। পাঠের নোটবুকগুলোর ক্ষেত্রে এগুলো বাদ দিন; এগুলো পাঠ ১৬-তে কী ছাড়া Search ব্যবহারের ব্যবস্থা করে না।

1. **ভূমিকা-ভিত্তিক অ্যাক্সেস চালু করুন** আপনার Search সার্ভিসে:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **প্রয়োজনীয় ভূমিকা নিজেকে নির্ধারণ করুন** (তৈরি করতে/ইনডেক্স লোড ও অনুসন্ধান করতে):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **এন্ডপয়েন্ট যোগ করুন** আপনার `.env` ফাইলে:

| ভেরিয়েবল | কোথায় পাবেন |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure পোর্টাল → আপনার **Azure AI Search** রিসোর্স → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | ঐচ্ছিক পাঠ ১৬ ইন্টিগ্রেশনের জন্য: Azure পোর্টাল → আপনার Search সার্ভিস → **Settings** → **Keys** → **Manage query keys** |

> **কী ছাড়া কেন?** অ্যাডমিন কী আপনার Search সার্ভিসে সম্পূর্ণ লেখার অনুমতি দেয় এবং এর মাধ্যমে ফাঁস হতে পারে `.env` ফাইলের মাধ্যমে। RBAC ব্যবহার করলে, আপনার `az login` পরিচয় ব্যবহার করা হয় — কোর্সের নোটবুকগুলোতে ব্যবহৃত একই কী-বিহীন Entra ID পদ্ধতি (এর মাধ্যমে `AzureCliCredential` / `DefaultAzureCredential`)। দেখুন [ভূমিকা ব্যবহার করে Azure AI Search-এ সংযোগ করুন](https://learn.microsoft.com/azure/search/search-security-rbac).

দেখুন [Azure AI Search সেটআপ নির্দেশিকা](./AzureSearch.md) Python ও .NET-এ ইনডেক্স তৈরির সম্পূর্ণ নমুনার জন্য।

## সরাসরি Azure OpenAI কল করা নোটবুকগুলোর জন্য অতিরিক্ত সেটআপ

Lesson 2-এর Azure OpenAI সংস্করণ এবং Lesson 6-এর system-message নোটবুক সরাসরি কল করে **Azure OpenAI** Foundry project-এর মাধ্যমে না গিয়ে। যেসব নমুনায় নিচের ভেরিয়েবলগুলো ব্যবহার করা হয়, শুধু সেগুলোর জন্যই এগুলো সেট করুন; এগুলো `*-python-agent-framework.ipynb`.

| ভেরিয়েবল | কোথায় পাবেন |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → আপনার **Azure OpenAI** রিসোর্স → **Keys and Endpoint** → Endpoint (যেমন, `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | আপনার ডিপ্লয় করা মডেলের নাম (যেমন, `gpt-5-mini`) যা Responses API সমর্থন করে |
| `AZURE_OPENAI_API_KEY` | ঐচ্ছিক — key-ভিত্তিক প্রমাণীকরণ ব্যবহার করলে, `az login` / Entra ID |

> Responses API-তে স্থিতিশীল `/openai/v1/` এন্ডপয়েন্ট ব্যবহার করা হয়, তাই `api-version` প্রয়োজন হয় না। সাইন ইন করুন `az login` key-বিহীন Entra ID প্রমাণীকরণ ব্যবহার করতে।

## বিকল্প প্রদানকারী: MiniMax (OpenAI-সামঞ্জস্যপূর্ণ)

[MiniMax](https://platform.minimaxi.com/) বড় কনটেক্সটের মডেল দেয় (সর্বোচ্চ 204K টোকেন) OpenAI-সামঞ্জস্যপূর্ণ API-এর মাধ্যমে। Microsoft Agent Framework-এর `OpenAIChatClient` যেকোনো OpenAI-সামঞ্জস্যপূর্ণ এন্ডপয়েন্টের সঙ্গে কাজ করে, তাই যেসব লেসনে `OpenAIChatClient`.

এই ভেরিয়েবলগুলো যোগ করুন আপনার `.env` ফাইলে:

| ভেরিয়েবল | কোথায় পাবেন |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | ব্যবহার করুন `https://api.minimax.io/v1` (ডিফল্ট মান) |
| `MINIMAX_MODEL_ID` | ব্যবহারের জন্য মডেলের নাম (যেমন, `MiniMax-M3`) |

**উদাহরণ মডেল**: `MiniMax-M3` (প্রস্তাবিত), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (আরও দ্রুত উত্তর)। সময়ের সঙ্গে মডেলের নাম ও প্রাপ্যতা বদলাতে পারে, এবং কোনো নির্দিষ্ট মডেলে প্রবেশাধিকার আপনার অ্যাকাউন্টের ওপর নির্ভর করতে পারে।

যেসব কোড নমুনায় `OpenAIChatClient` (যেমন, Lesson 14-এর হোটেল বুকিং ওয়ার্কফ্লো) ব্যবহার করা হয়েছে, সেগুলো আপনার MiniMax কনফিগারেশন স্বয়ংক্রিয়ভাবে শনাক্ত করে ব্যবহার করবে, যখন `MINIMAX_API_KEY` সেট করা থাকবে।

## বিকল্প প্রদানকারী: Novita AI (OpenAI-সামঞ্জস্যপূর্ণ)

[Novita AI](https://novita.ai/llm-api) ওপেন-সোর্স ও অত্যাধুনিক LLM-এর জন্য OpenAI-সামঞ্জস্যপূর্ণ API দেয় (DeepSeek, Llama, Qwen এবং আরও অনেক কিছু)। Microsoft Agent Framework-এর `OpenAIChatClient` যেকোনো OpenAI-সামঞ্জস্যপূর্ণ এন্ডপয়েন্টের সঙ্গে কাজ করে, তাই Azure OpenAI বা OpenAI-এর সরাসরি বিকল্প হিসেবে Novita AI ব্যবহার করতে পারেন।

এই ভেরিয়েবলগুলো যোগ করুন আপনার `.env` ফাইলে:

| ভেরিয়েবল | কোথায় পাবেন |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | ব্যবহার করুন `https://api.novita.ai/openai/v1` (ডিফল্ট মান) |
| `NOVITA_MODEL_ID` | ব্যবহারের জন্য মডেলের নাম (যেমন, `moonshotai/kimi-k3`) |

**উদাহরণ মডেল**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`। Novita AI আরও অনেক ওপেন-সোর্স মডেল পরিবার হোস্ট করে (Llama, Qwen, GLM এবং আরও অনেক কিছু) — বর্তমান প্রাপ্য মডেল ও তাদের মডেল ID-এর তালিকার জন্য দেখুন [Novita AI মডেল লাইব্রেরি](https://novita.ai/llm-api) ।

বর্তমান নমুনাগুলো স্বয়ংক্রিয়ভাবে `NOVITA_*` ভেরিয়েবলগুলো ব্যবহার করে না। Novita AI ব্যবহার করতে, যে নমুনাটি চালাচ্ছেন তাতে `OpenAIChatClient` তৈরি করার সময় এই মানগুলো স্পষ্টভাবে দিয়ে দিন।

## বিকল্প প্রদানকারী: Foundry Local (ডিভাইসেই মডেল চালান)

[Foundry Local](https://foundrylocal.ai) একটি হালকা রানটাইম, যা ভাষার মডেল ডাউনলোড, পরিচালনা ও পরিবেশন করে **সম্পূর্ণ আপনার নিজের মেশিনে** OpenAI-সামঞ্জস্যপূর্ণ API-এর মাধ্যমে — কোনো ক্লাউডের প্রয়োজন নেই।

Microsoft Agent Framework-এর `OpenAIChatClient` যেকোনো OpenAI-সামঞ্জস্যপূর্ণ এন্ডপয়েন্টের সঙ্গে কাজ করে বলে, Azure OpenAI-এর স্থানীয় বিকল্প হিসেবে Foundry Local ব্যবহার করা যায়।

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

**৩. Python SDK ইনস্টল করুন** যা মডেল লোড করতে ও স্থানীয় এন্ডপয়েন্ট চালু করতে ব্যবহৃত হয়:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**৪. Microsoft Agent Framework-কে আপনার স্থানীয় মডেলের দিকে নির্দেশ করুন:**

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

> **দ্রষ্টব্য:** Foundry Local একটি OpenAI-সামঞ্জস্যপূর্ণ **Chat Completions** এন্ডপয়েন্ট দেয়। স্থানীয় ডেভেলপমেন্ট ও অফলাইন পরিস্থিতিতে এটি ব্যবহার করুন। সম্পূর্ণ **Responses API** বৈশিষ্ট্যসমষ্টির জন্য (স্টেটফুল কথোপকথন ইত্যাদি)Azure OpenAI অথবা Microsoft Foundry project ব্যবহার করুন।

## Lesson 8-এর অতিরিক্ত সেটআপ (Bing Grounding ওয়ার্কফ্লো)

Lesson 8-এর শর্তসাপেক্ষ ওয়ার্কফ্লো নমুনায় **Grounding with Bing Search**. ব্যবহার করা হয়। এর জন্য আপনার Foundry project-এর সঙ্গে সংযুক্ত আলাদা, অর্থপ্রদত্ত Bing রিসোর্স এবং টুলটি সমর্থন করে এমন একটি মডেল ডিপ্লয়মেন্ট প্রয়োজন। রিসোর্সটি বরাদ্দ ও সংযুক্ত করতে project administrator-কে বলুন; প্রতিদিনের নোটবুক ব্যবহারকারীদের শুধু বিদ্যমান project সংযোগ ব্যবহারের অনুমতি থাকলেই হবে। দেখুন [Bing Search টুলসহ grounding agent](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) বর্তমান সেটআপের ধাপগুলোর জন্য।

এই ভেরিয়েবলটি সেট করুন `.env` যদি নমুনাটি চালানোর পরিকল্পনা থাকে:

| ভেরিয়েবল | কোথায় পাবেন |
|----------|-----------------|
| `BING_CONNECTION_ID` | আপনার Foundry project-এ খুলুন **Connections**, Bing Search সংযোগটি বেছে নিন এবং এর সম্পূর্ণ project connection ID কপি করুন। দেখুন [Bing Search সেটআপ নির্দেশিকা](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## সমস্যা সমাধান

### “Authentication failed against tenant” অথবা AADSTS ত্রুটি

project-এর directory পরীক্ষা করুন, তারপর চালান `az login --tenant "<tenant-id>"` এবং আবার তার subscription নির্বাচন করুন। আপনি যদি `AZURE_TENANT_ID`সেট করে থাকেন, তবে সেটি মিলতে হবে। যেকোনো ইন্টার‌্যাক্টিভ MFA বা সম্মতির অনুরোধ সম্পন্ন করুন। ত্রুটি থাকলে, নির্দিষ্ট AADSTS কোড ব্যবহার করে কারণ নির্ণয় করুন; নতুন directory তৈরি করলে বিদ্যমান project-এ প্রবেশাধিকার পাওয়া যায় না।

### 401 বা 403 PermissionDenied

একটি **401** সাধারণত বোঝায় যে পরিষেবাটি টোকেন গ্রহণ করেনি: সাইন-ইন, tenant, project endpoint এবং token audience পরীক্ষা করুন [আপনার সেটআপ যাচাই করুন](#verify-your-setup)। একটি **403** টোকেন সফলভাবে পাওয়ার পর দেখা দিলে সাধারণত বোঝায় যে সাইন-ইন করা principal-এর ওই project-এ **Foundry User** ভূমিকা নেই। আবার চেষ্টা করার আগে কার্যকর অ্যাসাইনমেন্ট, scope এবং সেটি কার্যকর হতে লাগা সময় পরীক্ষা করুন। Azure OpenAI মডেলে সরাসরি সফল কল করা মানেই Foundry Agent Service-এ প্রবেশাধিকার আছে, এমন নয়।

### টার্মিনাল কাজ করে, কিন্তু নোটবুক করে না

VS Code-এ ব্যবহার করুন **Select Kernel** আপনি যে Python পরিবেশে ইনস্টল করেছেন সেটি বেছে নিতে `requirements.txt`। নিশ্চিত না হলে নোটবুকে `import sys; print(sys.executable)` পরীক্ষা করুন। স্থানীয় টার্মিনাল, দূরবর্তী kernel এবং Codespace—প্রতিটিতে আলাদা CLI session থাকতে পারে। kernel যেখানে চলে, সেখানেই সাইন ইন করুন; পুরোনো shell variable দিয়ে `.env`ওভাররাইড হচ্ছে কি না পরীক্ষা করুন, kernel পুনরায় চালু করুন এবং প্রথম cell থেকে আবার চালান। VS Code Azure account, `az account show`থেকে আলাদা হতে পারে; এই নোটবুকগুলো ইচ্ছাকৃতভাবে পরেরটিই ব্যবহার করে।

অন্য কোনো নমুনা যদি `DefaultAzureCredential`, [এর credential chain ব্যবহার করে,](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) তাহলে CLI-এর আগে পরিবেশে কনফিগার করা service principal, managed identity অথবা ক্যাশ করা VS Code identity বেছে নিতে পারে। কোন identity-র project role আছে তা পরীক্ষা করুন। স্থানীয় CLI-ভিত্তিক অনুশীলনের জন্য ব্যবহার করুন `AzureCliCredential` অনিচ্ছাকৃত identity-তে অনুমতি দেওয়ার পরিবর্তে।

### Windows-এ সাইন-ইন উইন্ডো কাজ করে না বা দূর থেকে খোলা যায় না

Windows Web Account Manager (WAM) ত্রুটি হলে, ব্রাউজার দিয়ে সাইন ইন করার চেষ্টা করুন: চালান `az config set core.enable_broker_on_windows=false`তারপর `az login --tenant "<tenant-id>"`। WAM-এ ফেরার জন্য অপশনটি আবার সেট করুন `true` । Codespaces, SSH বা ব্রাউজারবিহীন অন্য পরিবেশে চালান `az login --tenant "<tenant-id>" --use-device-code` **দূরবর্তী টার্মিনালে** এবং নির্দেশনা অনুসরণ করুন। দেখুন [ইন্টার‌্যাক্টিভ Azure CLI সাইন-ইন](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS-এ SSL সার্টিফিকেট যাচাইকরণে ত্রুটি

আপনি macOS ব্যবহার করলে এবং এ ধরনের ত্রুটি দেখা দিলে:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

macOS-এ Python-এর একটি পরিচিত সমস্যা, যেখানে সিস্টেমের SSL সার্টিফিকেট স্বয়ংক্রিয়ভাবে বিশ্বাসযোগ্য হিসেবে চিহ্নিত হয় না। নিচের সমাধানগুলো ক্রমানুসারে চেষ্টা করুন:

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

এখন আপনি এই কোর্সের কোড চালানোর জন্য প্রস্তুত। AI Agent-এর জগৎ সম্পর্কে আরও শিখুন—শুভকামনা! 

[AI Agent এবং Agent ব্যবহারের ক্ষেত্রের পরিচিতি](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->