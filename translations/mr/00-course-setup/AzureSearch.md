# Foundry IQ (Azure AI Search) सेटअप मार्गदर्शक

या मार्गदर्शकात अभ्यासक्रमातील थेट-शोध उदाहरणांसाठी Azure AI Search सेवा आणि इंडेक्स कॉन्फिगर केले आहेत. सध्याचे उत्पादन नाव आहे **Foundry IQ (Azure AI Search)**. इंडेक्सला व्यवस्थापित Foundry एजंट टूल म्हणून जोडणे हे स्वतंत्र एकत्रीकरण आहे; यासाठी पहा [Foundry IQ टूल मार्गदर्शक](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## पूर्वतयारी

सुरुवात करण्यापूर्वी, तुमच्याकडे खालील गोष्टी असल्याची खात्री करा:

- Azure सदस्यता. तुमच्याकडे Azure सदस्यता नसल्यास, येथे विनामूल्य खाते तयार करू शकता [Azure Free Account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## पायरी 1: Azure Storage Account तयार करा

1. ही सूचना पाळा, [Azure storage account तयार करा](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)नवीन Azure Storage Account तयार करण्यासाठी.
   **टीप**: Storage Account चा प्रकार Standard General Purpose V2 असल्याची खात्री करा.

## पायरी 2: Foundry IQ (Azure AI Search) सेवा तयार करा

1. यामध्ये साइन इन करा [Azure पोर्टल](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. डाव्या बाजूच्या नेव्हिगेशन पॅनमध्ये, यावर क्लिक करा **संसाधन तयार करा**.
3. शोध बॉक्समध्ये "Azure AI Search" टाइप करा आणि निवडा **Azure AI Search** निकालांच्या यादीतून.
4. यावर क्लिक करा **तयार करा** बटणावर.
5. मधील **मूलभूत गोष्टी** टॅबमध्ये, खालील माहिती द्या:
   - **सदस्यता**: तुमची Azure सदस्यता निवडा.
   - **संसाधन गट**: नवीन संसाधन गट तयार करा किंवा विद्यमान गट निवडा.
   - **संसाधनाचे नाव**: तुमच्या शोध सेवेसाठी एक अद्वितीय नाव प्रविष्ट करा.
   - **प्रदेश**: तुमच्या वापरकर्त्यांच्या सर्वात जवळचा प्रदेश निवडा.
   - **किंमत स्तर**: तुमच्या आवश्यकतांना अनुरूप असा किंमत स्तर निवडा. चाचणीसाठी तुम्ही Free स्तरापासून सुरुवात करू शकता.
6. यावर क्लिक करा **पुनरावलोकन करा + तयार करा**.
7. सेटिंग्जचे पुनरावलोकन करा आणि यावर क्लिक करा **तयार करा** शोध सेवा तयार करण्यासाठी.

## पायरी 3: Foundry IQ सह सुरुवात करा (Azure AI Search)

1. डिप्लॉयमेंट पूर्ण झाल्यानंतर, Azure पोर्टलमध्ये तुमच्या शोध सेवेकडे जा.
2. शोध सेवा आढावा पॅनमध्ये URL कॉपी करा. तो असा दिसायला हवा `https://<service-name>.search.windows.net`.
3. **(शिफारस केलेले)** Microsoft Entra ID सह कीविरहित प्रवेश सक्षम करा (RBAC) खालील पायरी 4 मध्ये दाखवल्याप्रमाणे — कोणतीही की आवश्यक नाही. या मार्गदर्शकातील नमुने तयार करतात/इंडेक्स अद्ययावत करतात आणि दस्तऐवज अपलोड करतात; यासाठी आवश्यक आहेत **Search Service Contributor** आणि **Search Index Data Contributor** भूमिका (किंवा की-आधारित प्रमाणीकरणासाठी, **प्राथमिक प्रशासक की** — क्वेरी की नव्हे). तुम्ही RBAC वापरू शकत नसाल तरच, उघडा **सेटिंग्ज > की** पॅन आणि कॉपी करा **प्राथमिक प्रशासक की**.
4. मधील पायऱ्या पाळा [द्रुत प्रारंभ मार्गदर्शक](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) इंडेक्स तयार करण्यासाठी, डेटा अपलोड करण्यासाठी आणि शोध घेण्यासाठीचे पृष्ठ.

## पायरी 4: Azure AI Search टूल्स वापरा

Azure AI Search तुमच्या शोध क्षमता वाढवण्यासाठी विविध टूल्ससोबत एकत्रितपणे कार्य करते. प्रगत कॉन्फिगरेशन आणि ऑपरेशन्ससाठी तुम्ही Azure CLI, Python SDK, .NET SDK आणि इतर टूल्स वापरू शकता.

### Azure CLI वापरणे

1. येथील सूचनांचे पालन करून Azure CLI स्थापित करा [Azure CLI स्थापित करा](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. हा आदेश वापरून Azure CLI मध्ये साइन इन करा:

   ```bash
   az login
   ```
3. **(शिफारस केलेले) Microsoft Entra ID सह कीविरहित प्रवेश सक्षम करा (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC सक्षम असल्यास, खालील Python आणि .NET SDK नमुने याच्या मदतीने प्रमाणीकरण करतात `DefaultAzureCredential`, जे तुमचे वापरते `az login` स्थानिक विकासादरम्यानचे सत्र — प्रशासक कीची आवश्यकता नाही. पहा [भूमिका वापरून Azure AI Search शी कनेक्ट करा](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(पर्यायी पद्धत) की-आधारित प्रमाणीकरण** — तुम्ही RBAC वापरू शकत नसाल तरच, प्रशासक की देखील साठवा:

#### Azure AI Search उदाहरणासाठी एंडपॉइंट आणि API की, पर्यावरणीय चलांमध्ये साठवा.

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

### Python SDK वापरणे

1. Azure Cognitive Search क्लायंट लायब्ररी आणि Python साठी Azure Identity स्थापित करा:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. इंडेक्स तयार करण्यासाठी आणि दस्तऐवज अपलोड करण्यासाठी खालील Python कोड वापरा:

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

### .NET SDK वापरणे

1. .NET 10 SDK सह, इंडेक्स तयार करण्यासाठी आणि दस्तऐवज अपलोड करण्यासाठी खालील आदेश चालवा:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET नमुना वापरतो `DefaultAzureCredential`, जे तुमच्या Azure CLI साइन-इनचा वापर करू शकते `az login` स्थानिक विकासादरम्यान.

2. पहा [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) पिन केलेली पॅकेजेस, इंडेक्स स्कीमा, दस्तऐवज अपलोड आणि पर्यायी की-आधारित प्रमाणीकरणासाठी.

अधिक तपशीलवार माहितीसाठी, खालील दस्तऐवज पहा:

- [Foundry IQ तयार करा (Azure AI Search) सेवा](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ सह सुरुवात करा (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) एजंट्ससाठी टूल](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## निष्कर्ष

तुम्ही Azure पोर्टलचा वापर करून Azure AI Search यशस्वीपणे सेट केले आहे आणि टूल्स एकत्रित केली आहेत. तुमची शोध निराकरणे अधिक सक्षम करण्यासाठी आता तुम्ही Azure AI Search ची अधिक प्रगत वैशिष्ट्ये आणि क्षमता जाणून घेऊ शकता.

अधिक मदतीसाठी, येथे भेट द्या [Foundry IQ (Azure AI Search) दस्तऐवज](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->