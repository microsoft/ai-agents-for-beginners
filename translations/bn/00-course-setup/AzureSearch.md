# Foundry IQ (Azure AI Search) সেটআপ গাইড

এই গাইডে কোর্সের সরাসরি-অনুসন্ধানের উদাহরণগুলোর জন্য একটি Azure AI Search পরিষেবা এবং ইনডেক্স কনফিগার করা হয়েছে। পণ্যটির বর্তমান নাম **Foundry IQ (Azure AI Search)**। একটি ইনডেক্সকে পরিচালিত Foundry এজেন্ট টুল হিসেবে সংযুক্ত করা একটি পৃথক ইন্টিগ্রেশন; [Foundry IQ টুল গাইড](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search) দেখুন।

## পূর্বশর্ত

শুরু করার আগে, নিশ্চিত করুন যে আপনার কাছে নিম্নলিখিতগুলো রয়েছে:

- একটি Azure সাবস্ক্রিপশন। আপনার Azure সাবস্ক্রিপশন না থাকলে, [Azure Free Account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691)-এ একটি বিনামূল্যের অ্যাকাউন্ট তৈরি করতে পারেন।

## ধাপ 1: একটি Azure Storage Account তৈরি করুন

1. একটি নতুন Azure Storage Account তৈরি করতে [একটি Azure storage account তৈরি করুন](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal) নির্দেশনাটি অনুসরণ করুন।
   **NOTE**: Storage Account-এর ধরন Standard General Purpose V2—এটি নিশ্চিত করুন।

## ধাপ 2: একটি Foundry IQ (Azure AI Search) পরিষেবা তৈরি করুন

1. [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691)-এ সাইন ইন করুন।
2. বাম পাশের নেভিগেশন প্যানে, **Create a resource**-এ ক্লিক করুন।
3. অনুসন্ধান বাক্সে "Azure AI Search" লিখুন এবং ফলাফলের তালিকা থেকে **Azure AI Search** নির্বাচন করুন।
4. **Create** বোতামে ক্লিক করুন।
5. **Basics** ট্যাবে, নিম্নলিখিত তথ্য দিন:
   - **Subscription**: আপনার Azure সাবস্ক্রিপশন নির্বাচন করুন।
   - **Resource group**: একটি নতুন রিসোর্স গ্রুপ তৈরি করুন অথবা বিদ্যমান একটি নির্বাচন করুন।
   - **Resource name**: আপনার অনুসন্ধান পরিষেবার জন্য একটি অনন্য নাম লিখুন।
   - **Region**: আপনার ব্যবহারকারীদের সবচেয়ে কাছের অঞ্চল নির্বাচন করুন।
   - **Pricing tier**: আপনার প্রয়োজন অনুযায়ী একটি মূল্যস্তর বেছে নিন। পরীক্ষার জন্য Free স্তর দিয়ে শুরু করতে পারেন।
6. **Review + create**-এ ক্লিক করুন।
7. সেটিংস পর্যালোচনা করুন এবং অনুসন্ধান পরিষেবাটি তৈরি করতে **Create**-এ ক্লিক করুন।

## ধাপ 3: Foundry IQ (Azure AI Search) দিয়ে শুরু করুন

1. ডিপ্লয়মেন্ট সম্পূর্ণ হলে, Azure portal-এ আপনার অনুসন্ধান পরিষেবাটিতে যান।
2. অনুসন্ধান পরিষেবার ওভারভিউ প্যানে, URL-টি কপি করুন। এটি দেখতে এমন হবে: `https://<service-name>.search.windows.net`।
3. **(প্রস্তাবিত)** নিচের ধাপ 4-এ দেখানো অনুযায়ী Microsoft Entra ID (RBAC) দিয়ে কী-ছাড়া অ্যাক্সেস চালু করুন — কোনো কী লাগবে না। এই গাইডের নমুনাগুলো ইনডেক্স তৈরি/আপডেট করে এবং ডকুমেন্ট আপলোড করে, যার জন্য **Search Service Contributor** এবং **Search Index Data Contributor** ভূমিকা প্রয়োজন (অথবা, কী-ভিত্তিক প্রমাণীকরণের ক্ষেত্রে, **primary admin key** — query key নয়)। শুধুমাত্র RBAC ব্যবহার করতে না পারলে, **Settings > Keys** প্যান খুলে **primary admin key** কপি করুন।
4. একটি ইনডেক্স তৈরি, ডেটা আপলোড এবং অনুসন্ধান চালানোর জন্য [Quickstart guide](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) পৃষ্ঠার ধাপগুলো অনুসরণ করুন।

## ধাপ 4: Azure AI Search টুল ব্যবহার করুন

আপনার অনুসন্ধানের সক্ষমতা বাড়াতে Azure AI Search বিভিন্ন টুলের সঙ্গে সমন্বিত হয়। উন্নত কনফিগারেশন ও কার্যক্রমের জন্য Azure CLI, Python SDK, .NET SDK এবং অন্যান্য টুল ব্যবহার করতে পারেন।

### Azure CLI ব্যবহার

1. [Azure CLI ইনস্টল করুন](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691)-এ দেওয়া নির্দেশনা অনুসরণ করে Azure CLI ইনস্টল করুন।
2. নিম্নলিখিত কমান্ডটি ব্যবহার করে Azure CLI-তে সাইন ইন করুন:

   ```bash
   az login
   ```
3. **(প্রস্তাবিত) Microsoft Entra ID (RBAC) দিয়ে কী-ছাড়া অ্যাক্সেস চালু করুন:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC চালু থাকলে, নিচের Python এবং .NET SDK নমুনাগুলো `DefaultAzureCredential` দিয়ে প্রমাণীকরণ করে, যা স্থানীয় ডেভেলপমেন্টের সময় আপনার `az login` সেশন ব্যবহার করে — কোনো অ্যাডমিন কী লাগবে না। [ভূমিকা ব্যবহার করে Azure AI Search-এ সংযোগ করুন](https://learn.microsoft.com/azure/search/search-security-rbac) দেখুন।

4. **(বিকল্প) কী-ভিত্তিক প্রমাণীকরণ** — শুধুমাত্র RBAC ব্যবহার করতে না পারলে, অ্যাডমিন কী-টিও সংরক্ষণ করুন:

#### Azure AI Search ইনস্ট্যান্সের এন্ডপয়েন্ট ও API কী—দুটিই পরিবেশ ভেরিয়েবলে সংরক্ষণ করুন।

   * **zsh / bash**
     ```bash
     # az search service show has no "endpoint" field; build the URL from the service name.
     export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
     export AZURE_SEARCH_API_KEY=$(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

   * **PowerShell**
     ```powershell
     # az search service show has no "endpoint" field; build the URL from the service name.
     $env:AZURE_SEARCH_SERVICE_ENDPOINT = "https://<service-name>.search.windows.net"
     $env:AZURE_SEARCH_API_KEY = $(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

### Python SDK ব্যবহার

1. Python-এর জন্য Azure Cognitive Search ক্লায়েন্ট লাইব্রেরি এবং Azure Identity ইনস্টল করুন:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. একটি ইনডেক্স তৈরি এবং ডকুমেন্ট আপলোড করতে নিম্নলিখিত Python কোড ব্যবহার করুন:

    ```python
    import os
    from azure.identity import DefaultAzureCredential
    from azure.search.documents import SearchClient
    from azure.search.documents.indexes import SearchIndexClient
    from azure.search.documents.indexes.models import SearchIndex, SimpleField, edm

    service_endpoint = os.getenv("AZURE_SEARCH_SERVICE_ENDPOINT")
    index_name = "sample-index"

    # Keyless (recommended): uses your `az login` identity via Entra ID RBAC.
    # Requires the "Search Service Contributor" and "Search Index Data Contributor" roles.
    credential = DefaultAzureCredential()
    # Fallback (key-based auth):
    # from azure.core.credentials import AzureKeyCredential
    # credential = AzureKeyCredential(os.getenv("AZURE_SEARCH_API_KEY"))
    index_client = SearchIndexClient(service_endpoint, credential)

    fields = [
        SimpleField(name="id", type=edm.String, key=True),
        SimpleField(name="content", type=edm.String, searchable=True),
    ]

    index = SearchIndex(name=index_name, fields=fields)

    index_client.create_index(index)

    search_client = SearchClient(service_endpoint, index_name, credential)

    documents = [
        {"id": "1", "content": "Hello world"},
        {"id": "2", "content": "Azure Cognitive Search"}
    ]

    search_client.upload_documents(documents)
    ```

### .NET SDK ব্যবহার

1. .NET 10 SDK ব্যবহার করে, একটি ইনডেক্স তৈরি এবং ডকুমেন্ট আপলোড করতে নিম্নলিখিত কমান্ডটি চালান:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET নমুনাটিতে `DefaultAzureCredential` ব্যবহার করা হয়েছে, যা স্থানীয় ডেভেলপমেন্টের সময় `az login` থেকে আপনার Azure CLI সাইন-ইন ব্যবহার করতে পারে।

2. নির্দিষ্ট করা প্যাকেজ, ইনডেক্স স্কিমা, ডকুমেন্ট আপলোড এবং ঐচ্ছিক কী-ভিত্তিক প্রমাণীকরণের জন্য [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) দেখুন।

আরও বিস্তারিত তথ্যের জন্য, নিম্নলিখিত ডকুমেন্টেশন দেখুন:

- [একটি Foundry IQ (Azure AI Search) পরিষেবা তৈরি করুন](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search) দিয়ে শুরু করুন](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [এজেন্টদের জন্য Foundry IQ (Azure AI Search) টুল](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## উপসংহার

Azure portal এবং ইন্টিগ্রেটেড টুল ব্যবহার করে আপনি সফলভাবে Azure AI Search সেট আপ করেছেন। আপনার অনুসন্ধান সমাধান উন্নত করতে এখন Azure AI Search-এর আরও উন্নত বৈশিষ্ট্য ও সক্ষমতাগুলো অন্বেষণ করতে পারেন।

আরও সহায়তার জন্য, [Foundry IQ (Azure AI Search) ডকুমেন্টেশন](https://learn.microsoft.com/azure/search/) দেখুন।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->