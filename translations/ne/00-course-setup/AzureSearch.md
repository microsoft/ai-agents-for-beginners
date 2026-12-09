# Foundry IQ (Azure AI Search) सेटअप मार्गदर्शिका

यो मार्गदर्शिकाले पाठ्यक्रमका प्रत्यक्ष खोज उदाहरणहरूका लागि Azure AI Search सेवा र इन्डेक्स कन्फिगर गर्छ। हालको उत्पादनको नाम **Foundry IQ (Azure AI Search)** हो। इन्डेक्सलाई व्यवस्थित Foundry एजेन्ट उपकरणका रूपमा जडान गर्नु छुट्टै एकीकरण हो; [Foundry IQ उपकरण मार्गदर्शिका](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search) हेर्नुहोस्।

## आवश्यकताहरू

सुरु गर्नुअघि, तपाईंसँग निम्न कुराहरू छन् भनी सुनिश्चित गर्नुहोस्:

- Azure सदस्यता। तपाईंसँग Azure सदस्यता छैन भने, [Azure Free Account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691) मा निःशुल्क खाता बनाउन सक्नुहुन्छ।

## चरण 1: Azure Storage Account सिर्जना गर्नुहोस्

1. नयाँ Azure Storage Account सिर्जना गर्न [Azure storage account सिर्जना गर्नुहोस्](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal) भन्ने यो निर्देशन पालना गर्नुहोस्।
   **नोट**: Storage Account को प्रकार Standard General Purpose V2 हो भनी सुनिश्चित गर्नुहोस्।

## चरण 2: Foundry IQ (Azure AI Search) सेवा सिर्जना गर्नुहोस्

1. [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691) मा साइन इन गर्नुहोस्।
2. बायाँपट्टिको नेभिगेसन प्यानमा **Create a resource** मा क्लिक गर्नुहोस्।
3. खोज बाकसमा "Azure AI Search" टाइप गर्नुहोस् र परिणामहरूको सूचीबाट **Azure AI Search** चयन गर्नुहोस्।
4. **Create** बटनमा क्लिक गर्नुहोस्।
5. **Basics** ट्याबमा निम्न जानकारी दिनुहोस्:
   - **Subscription**: आफ्नो Azure सदस्यता चयन गर्नुहोस्।
   - **Resource group**: नयाँ स्रोत समूह सिर्जना गर्नुहोस् वा अवस्थित एउटा चयन गर्नुहोस्।
   - **Resource name**: आफ्नो खोज सेवाका लागि अद्वितीय नाम प्रविष्ट गर्नुहोस्।
   - **Region**: आफ्ना प्रयोगकर्ताहरूको सबैभन्दा नजिकको क्षेत्र चयन गर्नुहोस्।
   - **Pricing tier**: आफ्ना आवश्यकताअनुसार मूल्य निर्धारण तह छान्नुहोस्। परीक्षणका लागि Free तहबाट सुरु गर्न सक्नुहुन्छ।
6. **Review + create** मा क्लिक गर्नुहोस्।
7. सेटिङहरू जाँच गर्नुहोस् र खोज सेवा सिर्जना गर्न **Create** मा क्लिक गर्नुहोस्।

## चरण 3: Foundry IQ (Azure AI Search) प्रयोग गर्न सुरु गर्नुहोस्

1. डिप्लोयमेन्ट पूरा भएपछि, Azure portal मा आफ्नो खोज सेवामा जानुहोस्।
2. खोज सेवाको अवलोकन प्यानमा URL प्रतिलिपि गर्नुहोस्। यो `https://<service-name>.search.windows.net` जस्तो देखिनुपर्छ।
3. **(सिफारिस गरिएको)** तलको चरण 4 मा देखाइएअनुसार Microsoft Entra ID (RBAC) मार्फत keyless पहुँच सक्षम गर्नुहोस् — कुनै key आवश्यक पर्दैन। यस मार्गदर्शिकाका नमुनाहरूले इन्डेक्सहरू सिर्जना/अद्यावधिक गर्छन् र कागजातहरू अपलोड गर्छन्, जसका लागि **Search Service Contributor** र **Search Index Data Contributor** भूमिकाहरू आवश्यक पर्छन् (वा key-आधारित प्रमाणीकरणका लागि **प्राथमिक admin key** — query key होइन)। यदि तपाईंले RBAC प्रयोग गर्न सक्नुहुन्न भने मात्र, **Settings > Keys** प्यान खोल्नुहोस् र **प्राथमिक admin key** प्रतिलिपि गर्नुहोस्।
4. इन्डेक्स सिर्जना गर्न, डेटा अपलोड गर्न र खोजी गर्न [Quickstart guide](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) पृष्ठका चरणहरू पालना गर्नुहोस्।

## चरण 4: Azure AI Search उपकरणहरू प्रयोग गर्नुहोस्

Azure AI Search ले तपाईंको खोज क्षमता बढाउन विभिन्न उपकरणहरूसँग एकीकृत हुन्छ। उन्नत कन्फिगरेसन र सञ्चालनका लागि Azure CLI, Python SDK, .NET SDK र अन्य उपकरणहरू प्रयोग गर्न सक्नुहुन्छ।

### Azure CLI प्रयोग गर्दै

1. [Azure CLI स्थापना गर्नुहोस्](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691) मा दिइएका निर्देशनहरू पालना गरेर Azure CLI स्थापना गर्नुहोस्।
2. निम्न आदेश प्रयोग गरेर Azure CLI मा साइन इन गर्नुहोस्:

   ```bash
   az login
   ```
3. **(सिफारिस गरिएको) Microsoft Entra ID (RBAC) मार्फत keyless पहुँच सक्षम गर्नुहोस्:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC सक्षम भएपछि, तलका Python र .NET SDK नमुनाहरूले `DefaultAzureCredential` मार्फत प्रमाणीकरण गर्छन्, जसले स्थानीय विकासका क्रममा तपाईंको `az login` सत्र प्रयोग गर्छ — admin key आवश्यक पर्दैन। [भूमिकाहरू प्रयोग गरेर Azure AI Search मा जडान गर्नुहोस्](https://learn.microsoft.com/azure/search/search-security-rbac) हेर्नुहोस्।

4. **(वैकल्पिक उपाय) Key-आधारित प्रमाणीकरण** — RBAC प्रयोग गर्न नसक्ने अवस्थामा मात्र, admin key पनि भण्डारण गर्नुहोस्:

#### Azure AI Search उदाहरणका endpoint र API key दुवैलाई वातावरण चरहरूमा भण्डारण गर्नुहोस्।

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

### Python SDK प्रयोग गर्दै

1. Python का लागि Azure Cognitive Search client library र Azure Identity स्थापना गर्नुहोस्:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. इन्डेक्स सिर्जना गर्न र कागजातहरू अपलोड गर्न निम्न Python कोड प्रयोग गर्नुहोस्:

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

### .NET SDK प्रयोग गर्दै

1. .NET 10 SDK प्रयोग गरी इन्डेक्स सिर्जना गर्न र कागजातहरू अपलोड गर्न निम्न आदेश चलाउनुहोस्:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET नमुनाले `DefaultAzureCredential` प्रयोग गर्छ, जसले स्थानीय विकासका क्रममा `az login` बाट तपाईंको Azure CLI साइन-इन प्रयोग गर्न सक्छ।

2. निश्चित गरिएका प्याकेजहरू, इन्डेक्स स्किमा, कागजात अपलोड र वैकल्पिक key-आधारित प्रमाणीकरणका लागि [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) हेर्नुहोस्।

थप विस्तृत जानकारीका लागि, निम्न कागजातहरू हेर्नुहोस्:

- [Foundry IQ (Azure AI Search) सेवा सिर्जना गर्नुहोस्](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search) प्रयोग गर्न सुरु गर्नुहोस्](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [एजेन्टहरूका लागि Foundry IQ (Azure AI Search) उपकरण](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## निष्कर्ष

तपाईंले Azure portal र एकीकृत उपकरणहरू प्रयोग गरेर Azure AI Search सफलतापूर्वक सेटअप गर्नुभएको छ। अब आफ्नो खोज समाधानहरूलाई अझ प्रभावकारी बनाउन Azure AI Search का थप उन्नत सुविधाहरू र क्षमताहरू अन्वेषण गर्न सक्नुहुन्छ।

थप सहायताका लागि, [Foundry IQ (Azure AI Search) कागजातहरू](https://learn.microsoft.com/azure/search/) मा जानुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->