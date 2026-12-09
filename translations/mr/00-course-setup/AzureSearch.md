# Foundry IQ (Azure AI Search) सेटअप मार्गदर्शिका

ही मार्गदर्शिका अभ्यासक्रमातील थेट-शोध उदाहरणांसाठी Azure AI Search सेवा आणि अनुक्रमणिका कॉन्फिगर करते. सध्याचे उत्पादनाचे नाव **Foundry IQ (Azure AI Search)** आहे. अनुक्रमणिका व्यवस्थापित Foundry एजंट साधन म्हणून जोडणे हे स्वतंत्र एकत्रीकरण आहे; [Foundry IQ साधन मार्गदर्शिका](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search) पहा.

## पूर्वतयारी

सुरुवात करण्यापूर्वी, तुमच्याकडे खालील गोष्टी असल्याची खात्री करा:

- Azure सदस्यता. तुमच्याकडे Azure सदस्यता नसल्यास, [Azure Free Account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691) येथे मोफत खाते तयार करू शकता.

## पायरी 1: Azure Storage Account तयार करा

1. नवीन Azure Storage Account तयार करण्यासाठी [Azure storage account तयार करा](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal) या सूचनेचे पालन करा.
   **टीप**: Storage Account चा प्रकार Standard General Purpose V2 असल्याची खात्री करा.

## पायरी 2: Foundry IQ (Azure AI Search) सेवा तयार करा

1. [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691) मध्ये साइन इन करा.
2. डाव्या बाजूच्या नेव्हिगेशन पटलात, **संसाधन तयार करा** वर क्लिक करा.
3. शोध बॉक्समध्ये "Azure AI Search" टाइप करा आणि परिणामांच्या यादीतून **Azure AI Search** निवडा.
4. **तयार करा** बटणावर क्लिक करा.
5. **मूलभूत** टॅबमध्ये, खालील माहिती द्या:
   - **सदस्यता**: तुमची Azure सदस्यता निवडा.
   - **संसाधन गट**: नवीन संसाधन गट तयार करा किंवा आधीचा निवडा.
   - **संसाधनाचे नाव**: तुमच्या शोध सेवेसाठी एक अद्वितीय नाव द्या.
   - **प्रदेश**: तुमच्या वापरकर्त्यांच्या सर्वात जवळचा प्रदेश निवडा.
   - **किंमत स्तर**: तुमच्या आवश्यकतांना अनुरूप असा किंमत स्तर निवडा. चाचणीसाठी तुम्ही मोफत स्तरापासून सुरुवात करू शकता.
6. **पुनरावलोकन + तयार करा** वर क्लिक करा.
7. सेटिंग्जचे पुनरावलोकन करा आणि शोध सेवा तयार करण्यासाठी **तयार करा** वर क्लिक करा.

## पायरी 3: Foundry IQ (Azure AI Search) सह सुरुवात करा

1. उपयोजन पूर्ण झाल्यावर, Azure portal मधील तुमच्या शोध सेवेकडे जा.
2. शोध सेवा आढावा पटलात, URL कॉपी करा. तो `https://<service-name>.search.windows.net` सारखा दिसायला हवा.
3. **(शिफारस केलेले)** खालील पायरी 4 मध्ये दाखवल्याप्रमाणे Microsoft Entra ID (RBAC) वापरून की-विरहित प्रवेश सक्षम करा — कीची गरज नाही. या मार्गदर्शिकेतील नमुने अनुक्रमणिका तयार/अपडेट करतात आणि दस्तऐवज अपलोड करतात; यासाठी **Search Service Contributor** आणि **Search Index Data Contributor** भूमिका आवश्यक आहेत (किंवा की-आधारित प्रमाणीकरणासाठी **प्राथमिक प्रशासक की** — क्वेरी की नाही). तुम्ही RBAC वापरू शकत नसाल तरच, **सेटिंग्ज > की** पटल उघडा आणि **प्राथमिक प्रशासक की** कॉपी करा.
4. अनुक्रमणिका तयार करण्यासाठी, डेटा अपलोड करण्यासाठी आणि शोध करण्यासाठी [द्रुत प्रारंभ मार्गदर्शिका](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) पृष्ठातील पायऱ्यांचे पालन करा.

## पायरी 4: Azure AI Search साधने वापरा

तुमच्या शोध क्षमता वाढवण्यासाठी Azure AI Search विविध साधनांसह एकत्रित होते. प्रगत कॉन्फिगरेशन आणि कार्यांसाठी तुम्ही Azure CLI, Python SDK, .NET SDK आणि इतर साधने वापरू शकता.

### Azure CLI वापरणे

1. [Azure CLI स्थापित करा](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691) येथील सूचनांचे पालन करून Azure CLI स्थापित करा.
2. खालील कमांड वापरून Azure CLI मध्ये साइन इन करा:

   ```bash
   az login
   ```
3. **(शिफारस केलेले) Microsoft Entra ID (RBAC) वापरून की-विरहित प्रवेश सक्षम करा:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC सक्षम केल्यावर, खालील Python आणि .NET SDK नमुने `DefaultAzureCredential` वापरून प्रमाणीकरण करतात. स्थानिक विकासादरम्यान ते तुमचे `az login` सत्र वापरते — प्रशासक कीची गरज नाही. [भूमिकांचा वापर करून Azure AI Search शी कनेक्ट करा](https://learn.microsoft.com/azure/search/search-security-rbac) पहा.

4. **(पर्यायी) की-आधारित प्रमाणीकरण** — तुम्ही RBAC वापरू शकत नसाल तरच, प्रशासक कीदेखील संग्रहित करा:

#### Azure AI Search उदाहरणाचा एंडपॉइंट आणि API की दोन्ही पर्यावरणीय चलांमध्ये संग्रहित करा.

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

1. Python साठी Azure Cognitive Search क्लायंट लायब्ररी आणि Azure Identity स्थापित करा:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. अनुक्रमणिका तयार करण्यासाठी आणि दस्तऐवज अपलोड करण्यासाठी खालील Python कोड वापरा:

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

1. .NET 10 SDK वापरून, अनुक्रमणिका तयार करण्यासाठी आणि दस्तऐवज अपलोड करण्यासाठी खालील कमांड चालवा:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET नमुना `DefaultAzureCredential` वापरतो; स्थानिक विकासादरम्यान ते `az login` मधील तुमचे Azure CLI साइन-इन वापरू शकते.

2. पिन केलेली पॅकेजेस, अनुक्रमणिका स्कीमा, दस्तऐवज अपलोड आणि पर्यायी की-आधारित प्रमाणीकरणासाठी [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) पहा.

अधिक तपशीलवार माहितीसाठी, खालील दस्तऐवजीकरणाचा संदर्भ घ्या:

- [Foundry IQ (Azure AI Search) सेवा तयार करा](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search) सह सुरुवात करा](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [एजंटसाठी Foundry IQ (Azure AI Search) साधन](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## निष्कर्ष

Azure portal आणि एकत्रित साधनांचा वापर करून तुम्ही Azure AI Search यशस्वीपणे सेट अप केले आहे. तुमचे शोध उपाय अधिक सक्षम करण्यासाठी आता तुम्ही Azure AI Search ची अधिक प्रगत वैशिष्ट्ये आणि क्षमता जाणून घेऊ शकता.

पुढील मदतीसाठी, [Foundry IQ (Azure AI Search) दस्तऐवजीकरण](https://learn.microsoft.com/azure/search/) ला भेट द्या.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->