# Foundry IQ (Azure AI Search) सेटअप मार्गदर्शिका

यो मार्गदर्शिकाले पाठ्यक्रमका प्रत्यक्ष खोज उदाहरणहरूका लागि Azure AI Search सेवा र अनुक्रमणिका कन्फिगर गर्छ। हालको उत्पादनको नाम हो **Foundry IQ (Azure AI Search)**. अनुक्रमणिकालाई व्यवस्थित Foundry एजेन्ट उपकरणका रूपमा जडान गर्नु छुट्टै एकीकरण हो; हेर्नुहोस् [Foundry IQ उपकरण मार्गदर्शिका](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## पूर्वआवश्यकताहरू

सुरु गर्नुअघि, तपाईंसँग निम्न कुराहरू छन् भनी सुनिश्चित गर्नुहोस्:

- Azure सदस्यता। तपाईंसँग Azure सदस्यता छैन भने, यहाँ निःशुल्क खाता बनाउन सक्नुहुन्छ [Azure निःशुल्क खाता](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## चरण १: Azure Storage खाता बनाउनुहोस्

1. नयाँ Azure Storage खाता बनाउन यो निर्देशन पालना गर्नुहोस्, [Azure Storage खाता बनाउनुहोस्](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal),।
   **टिप्पणी**: Storage Account को प्रकार Standard General Purpose V2 हो भनी सुनिश्चित गर्नुहोस्।

## चरण २: Foundry IQ (Azure AI Search) सेवा बनाउनुहोस्

1. साइन इन गर्नुहोस् [Azure पोर्टल](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. बायाँपट्टिको नेभिगेसन फलकमा, क्लिक गर्नुहोस् **स्रोत सिर्जना गर्नुहोस्**.
3. खोज बाकसमा "Azure AI Search" टाइप गर्नुहोस् र चयन गर्नुहोस् **Azure AI Search** खोज नतिजाहरूको सूचीबाट।
4. क्लिक गर्नुहोस् **सिर्जना गर्नुहोस्** बटन।
5. को **आधारभूत कुराहरू** ट्याबमा, निम्न जानकारी दिनुहोस्:
   - **सदस्यता**: आफ्नो Azure सदस्यता चयन गर्नुहोस्।
   - **स्रोत समूह**: नयाँ स्रोत समूह बनाउनुहोस् वा पहिलेको एउटा चयन गर्नुहोस्।
   - **स्रोतको नाम**: आफ्नो खोज सेवाका लागि अद्वितीय नाम प्रविष्ट गर्नुहोस्।
   - **क्षेत्र**: आफ्ना प्रयोगकर्ताको सबैभन्दा नजिकको क्षेत्र चयन गर्नुहोस्।
   - **मूल्य निर्धारण तह**: आफ्ना आवश्यकताअनुसारको मूल्य निर्धारण तह छान्नुहोस्। परीक्षणका लागि निःशुल्क तहबाट सुरु गर्न सक्नुहुन्छ।
6. क्लिक गर्नुहोस् **समीक्षा गर्नुहोस् + सिर्जना गर्नुहोस्**.
7. सेटिङहरू समीक्षा गर्नुहोस् र क्लिक गर्नुहोस् **सिर्जना गर्नुहोस्** खोज सेवा बनाउन।

## चरण ३: Foundry IQ प्रयोग गर्न सुरु गर्नुहोस् (Azure AI Search)

1. डिप्लोयमेन्ट पूरा भएपछि, Azure पोर्टलमा आफ्नो खोज सेवामा जानुहोस्।
2. खोज सेवा अवलोकन फलकमा, URL प्रतिलिपि गर्नुहोस्। यो यस्तो देखिनुपर्छ `https://<service-name>.search.windows.net`.
3. **(सिफारिस गरिएको)** Microsoft Entra ID मार्फत कुञ्जीविहीन पहुँच सक्षम गर्नुहोस् (RBAC) तलको चरण ४ मा देखाइएअनुसार — कुञ्जी आवश्यक पर्दैन। यस मार्गदर्शिकाका नमुनाहरूले/अनुक्रमणिकाहरू अद्यावधिक गर्छन् र कागजातहरू अपलोड गर्छन्, जसका लागि **खोज सेवा योगदानकर्ता** र **खोज अनुक्रमणिका डेटा योगदानकर्ता** भूमिकाहरू (वा कुञ्जीमा आधारित प्रमाणीकरणका लागि **प्राथमिक प्रशासक कुञ्जी** — क्वेरी कुञ्जी होइन)आवश्यक पर्छ। RBAC प्रयोग गर्न नसक्ने अवस्थामा मात्र, खोल्नुहोस् **सेटिङहरू > कुञ्जीहरू** फलक र प्रतिलिपि गर्नुहोस् **प्राथमिक प्रशासक कुञ्जी**.
4. यसमा भएका चरणहरू पालना गर्नुहोस् [द्रुत सुरुवात मार्गदर्शिका](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) पृष्ठमा अनुक्रमणिका बनाउन, डेटा अपलोड गर्न र खोज गर्न।

## चरण ४: Azure AI Search उपकरणहरू प्रयोग गर्नुहोस्

Azure AI Search ले तपाईंको खोज क्षमता बढाउन विभिन्न उपकरणहरूसँग एकीकृत हुन्छ। उन्नत कन्फिगरेसन र सञ्चालनका लागि Azure CLI, Python SDK, .NET SDK र अन्य उपकरणहरू प्रयोग गर्न सक्नुहुन्छ।

### Azure CLI प्रयोग गर्दै

1. यहाँ दिइएका निर्देशनहरू पालना गरेर Azure CLI स्थापना गर्नुहोस् [Azure CLI स्थापना गर्नुहोस्](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. यो आदेश प्रयोग गरेर Azure CLI मा साइन इन गर्नुहोस्:

   ```bash
   az login
   ```
3. **(सिफारिस गरिएको) Microsoft Entra ID मार्फत कुञ्जीविहीन पहुँच सक्षम गर्नुहोस् (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC सक्षम हुँदा, तलका Python र .NET SDK नमुनाहरूले प्रमाणीकरणका लागि प्रयोग गर्छन् `DefaultAzureCredential`, जसले तपाईंको `az login` स्थानीय विकासका क्रममा सत्र प्रयोग गर्छ — प्रशासक कुञ्जी आवश्यक पर्दैन। हेर्नुहोस् [भूमिकाहरू प्रयोग गरेर Azure AI Search मा जडान गर्नुहोस्](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(वैकल्पिक उपाय) कुञ्जीमा आधारित प्रमाणीकरण** — RBAC प्रयोग गर्न नसक्ने अवस्थामा मात्र, प्रशासक कुञ्जी पनि भण्डारण गर्नुहोस्:

#### Azure AI Search इन्स्ट्यान्सका लागि दुवै endpoint र API key वातावरणीय चरहरूमा भण्डारण गर्नुहोस्।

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

1. Python का लागि Azure Cognitive Search क्लाइन्ट लाइब्रेरी र Azure Identity स्थापना गर्नुहोस्:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. अनुक्रमणिका बनाउन र कागजातहरू अपलोड गर्न निम्न Python कोड प्रयोग गर्नुहोस्:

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

1. .NET 10 SDK प्रयोग गरेर, अनुक्रमणिका बनाउन र कागजातहरू अपलोड गर्न निम्न आदेश चलाउनुहोस्:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET नमुनाले प्रयोग गर्छ `DefaultAzureCredential`, जसले स्थानीय विकासका क्रममा तपाईंको Azure CLI साइन-इन प्रयोग गर्न सक्छ `az login` ।

2. हेर्नुहोस् [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) पिन गरिएका प्याकेजहरू, अनुक्रमणिका स्किमा, कागजात अपलोड र वैकल्पिक कुञ्जीमा आधारित प्रमाणीकरणका लागि।

थप विस्तृत जानकारीका लागि, निम्न दस्तावेजहरू हेर्नुहोस्:

- [Foundry IQ (Azure AI Search) सेवा बनाउनुहोस्](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ प्रयोग गर्न सुरु गर्नुहोस् (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) एजेन्टहरूका लागि उपकरण](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## निष्कर्ष

तपाईंले Azure पोर्टल प्रयोग गरेर Azure AI Search सफलतापूर्वक सेटअप गर्नुभएको छ र उपकरणहरू एकीकृत गर्नुभएको छ। अब तपाईं आफ्ना खोज समाधानहरूलाई अझ प्रभावकारी बनाउन Azure AI Search का थप उन्नत सुविधाहरू र क्षमताहरू अन्वेषण गर्न सक्नुहुन्छ।

थप सहयोगका लागि, हेर्नुहोस् [Foundry IQ (Azure AI Search) दस्तावेजहरू](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->