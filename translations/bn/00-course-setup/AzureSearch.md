# Foundry IQ (Azure AI Search) সেটআপ নির্দেশিকা

এই নির্দেশিকায় কোর্সের সরাসরি অনুসন্ধানের উদাহরণগুলোর জন্য একটি Azure AI Search পরিষেবা ও ইনডেক্স কনফিগার করা হয়েছে। বর্তমান পণ্যের নাম হলো **Foundry IQ (Azure AI Search)**. ইনডেক্সকে পরিচালিত Foundry এজেন্ট টুল হিসেবে সংযুক্ত করা একটি পৃথক ইন্টিগ্রেশন; দেখুন [Foundry IQ টুল নির্দেশিকা](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## পূর্বশর্ত

শুরু করার আগে নিশ্চিত করুন যে আপনার কাছে নিচের জিনিসগুলো রয়েছে:

- একটি Azure সাবস্ক্রিপশন। Azure সাবস্ক্রিপশন না থাকলে, এখানে একটি বিনামূল্যের অ্যাকাউন্ট তৈরি করতে পারেন [Azure-এর বিনামূল্যের অ্যাকাউন্ট](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## ধাপ ১: একটি Azure Storage Account তৈরি করুন

1. এই নির্দেশনাটি অনুসরণ করুন, [একটি Azure storage account তৈরি করুন](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), একটি নতুন Azure Storage Account তৈরি করতে।
   **দ্রষ্টব্য**: নিশ্চিত করুন যে Storage Account-এর ধরন Standard General Purpose V2।

## ধাপ ২: একটি Foundry IQ (Azure AI Search) পরিষেবা তৈরি করুন

1. সাইন ইন করুন [Azure পোর্টালে](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. বাম পাশের নেভিগেশন প্যানে ক্লিক করুন **একটি রিসোর্স তৈরি করুন**.
3. সার্চ বক্সে "Azure AI Search" লিখুন এবং নির্বাচন করুন **Azure AI Search** ফলাফলের তালিকা থেকে।
4. ক্লিক করুন **তৈরি করুন** বোতামে।
5. ট্যাবে **মৌলিক তথ্য** নিচের তথ্যগুলো দিন:
   - **সাবস্ক্রিপশন**: আপনার Azure সাবস্ক্রিপশন নির্বাচন করুন।
   - **রিসোর্স গ্রুপ**: একটি নতুন রিসোর্স গ্রুপ তৈরি করুন অথবা বিদ্যমান একটি নির্বাচন করুন।
   - **রিসোর্সের নাম**: আপনার সার্চ পরিষেবার জন্য একটি অনন্য নাম লিখুন।
   - **অঞ্চল**: আপনার ব্যবহারকারীদের সবচেয়ে কাছের অঞ্চলটি নির্বাচন করুন।
   - **মূল্য নির্ধারণের স্তর**: আপনার প্রয়োজন অনুযায়ী একটি মূল্য নির্ধারণের স্তর বেছে নিন। পরীক্ষার জন্য Free স্তর দিয়ে শুরু করতে পারেন।
6. ক্লিক করুন **পর্যালোচনা করুন + তৈরি করুন**.
7. সেটিংসগুলো পর্যালোচনা করুন এবং ক্লিক করুন **তৈরি করুন** সার্চ পরিষেবাটি তৈরি করতে।

## ধাপ ৩: Foundry IQ দিয়ে শুরু করুন (Azure AI Search)

1. ডিপ্লয়মেন্ট সম্পন্ন হলে, Azure পোর্টালে আপনার সার্চ পরিষেবায় যান।
2. সার্চ পরিষেবার ওভারভিউ প্যানে URL-টি কপি করুন। এটি দেখতে এমন হওয়া উচিত `https://<service-name>.search.windows.net`.
3. **(প্রস্তাবিত)** Microsoft Entra ID দিয়ে কী-ছাড়া অ্যাক্সেস চালু করুন (RBAC) নিচে ধাপ ৪-এ দেখানো হয়েছে—কোনো কী দরকার নেই। এই নির্দেশিকার নমুনাগুলো তৈরি করে/ইনডেক্স আপডেট করে এবং নথি আপলোড করে, যার জন্য প্রয়োজন **Search Service Contributor** এবং **Search Index Data Contributor** ভূমিকা (অথবা কী-ভিত্তিক প্রমাণীকরণের জন্য **প্রাথমিক অ্যাডমিন কী** —কোয়েরি কী নয়). RBAC ব্যবহার করতে না পারলেই কেবল খুলুন **সেটিংস > কী** প্যানেল এবং কপি করুন **প্রাথমিক অ্যাডমিন কী**.
4. ধাপগুলো অনুসরণ করুন [দ্রুত শুরু করার নির্দেশিকা](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) পৃষ্ঠা, একটি ইনডেক্স তৈরি করতে, ডেটা আপলোড করতে এবং অনুসন্ধান চালাতে।

## ধাপ ৪: Azure AI Search টুল ব্যবহার করুন

Azure AI Search বিভিন্ন টুলের সঙ্গে সমন্বিত হয়ে আপনার অনুসন্ধান সক্ষমতা বাড়ায়। উন্নত কনফিগারেশন ও কার্যক্রমের জন্য আপনি Azure CLI, Python SDK, .NET SDK এবং অন্যান্য টুল ব্যবহার করতে পারেন।

### Azure CLI ব্যবহার

1. নির্দেশনা অনুসরণ করে Azure CLI ইনস্টল করুন [Azure CLI ইনস্টল করুন](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. এই কমান্ডটি ব্যবহার করে Azure CLI-তে সাইন ইন করুন:

   ```bash
   az login
   ```
3. **(প্রস্তাবিত) Microsoft Entra ID দিয়ে কী-ছাড়া অ্যাক্সেস চালু করুন (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC চালু থাকলে, নিচের Python ও .NET SDK নমুনাগুলো প্রমাণীকরণের জন্য ব্যবহার করে `DefaultAzureCredential`, যা আপনার `az login` স্থানীয় উন্নয়নের সময় সেশন ব্যবহার করে—অ্যাডমিন কী দরকার নেই। দেখুন [ভূমিকা ব্যবহার করে Azure AI Search-এ সংযোগ করুন](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(বিকল্প) কী-ভিত্তিক প্রমাণীকরণ** —শুধু RBAC ব্যবহার করতে না পারলেই, অ্যাডমিন কী-টিও সংরক্ষণ করুন:

#### Azure AI Search ইনস্ট্যান্সের এন্ডপয়েন্ট এবং API কী—দুটিই পরিবেশ ভেরিয়েবলে সংরক্ষণ করুন।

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

2. একটি ইনডেক্স তৈরি এবং নথি আপলোড করতে নিচের Python কোডটি ব্যবহার করুন:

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

1. .NET 10 SDK দিয়ে, একটি ইনডেক্স তৈরি এবং নথি আপলোড করতে নিচের কমান্ডটি চালান:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET নমুনাটি ব্যবহার করে `DefaultAzureCredential`, যা স্থানীয় উন্নয়নের সময় আপনার Azure CLI সাইন-ইন ব্যবহার করতে পারে। `az login` স্থানীয় উন্নয়নের সময়।

2. দেখুন [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) নির্দিষ্ট করা প্যাকেজ, ইনডেক্স স্কিমা, নথি আপলোড এবং ঐচ্ছিক কী-ভিত্তিক প্রমাণীকরণের জন্য।

আরও বিস্তারিত তথ্যের জন্য, নিচের ডকুমেন্টেশন দেখুন:

- [একটি Foundry IQ তৈরি করুন (Azure AI Search) পরিষেবা](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ দিয়ে শুরু করুন (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) এজেন্টদের জন্য টুল](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## উপসংহার

আপনি Azure পোর্টাল ব্যবহার করে সফলভাবে Azure AI Search সেটআপ করেছেন এবং টুলগুলো সমন্বিত করেছেন। আপনার অনুসন্ধান সমাধান উন্নত করতে এখন Azure AI Search-এর আরও উন্নত বৈশিষ্ট্য ও সক্ষমতাগুলো ঘুরে দেখতে পারেন।

আরও সহায়তার জন্য, দেখুন [Foundry IQ (Azure AI Search) ডকুমেন্টেশন](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->