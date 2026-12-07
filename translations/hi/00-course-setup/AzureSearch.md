# Foundry IQ (Azure AI Search) सेटअप गाइड

यह गाइड पाठ्यक्रम के डायरेक्ट-सर्च उदाहरणों के लिए Azure AI Search सेवा और इंडेक्स कॉन्फ़िगर करती है। वर्तमान उत्पाद का नाम **Foundry IQ (Azure AI Search)** है। किसी इंडेक्स को प्रबंधित Foundry एजेंट टूल के रूप में जोड़ना एक अलग इंटीग्रेशन है; [Foundry IQ टूल गाइड](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search) देखें।

## आवश्यकताएँ

शुरू करने से पहले, सुनिश्चित करें कि आपके पास निम्नलिखित हैं:

- Azure सदस्यता। यदि आपके पास Azure सदस्यता नहीं है, तो आप [Azure Free Account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691) पर मुफ़्त खाता बना सकते हैं।

## चरण 1: Azure Storage Account बनाएँ

1. नया Azure Storage Account बनाने के लिए, इस निर्देश का पालन करें: [Azure storage account बनाएँ](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)।
   **NOTE**: सुनिश्चित करें कि Storage Account का प्रकार Standard General Purpose V2 है।

## चरण 2: Foundry IQ (Azure AI Search) सेवा बनाएँ

1. [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691) में साइन इन करें।
2. बाईं ओर के नेविगेशन पैन में, **संसाधन बनाएँ** पर क्लिक करें।
3. खोज बॉक्स में "Azure AI Search" टाइप करें और परिणामों की सूची से **Azure AI Search** चुनें।
4. **Create** बटन पर क्लिक करें।
5. **Basics** टैब में, निम्नलिखित जानकारी दें:
   - **Subscription**: अपनी Azure सदस्यता चुनें।
   - **Resource group**: एक नया संसाधन समूह बनाएँ या मौजूदा समूह चुनें।
   - **Resource name**: अपनी सर्च सेवा के लिए एक विशिष्ट नाम दर्ज करें।
   - **Region**: अपने उपयोगकर्ताओं के सबसे निकट का क्षेत्र चुनें।
   - **Pricing tier**: अपनी आवश्यकताओं के अनुसार मूल्य निर्धारण स्तर चुनें। परीक्षण के लिए आप Free स्तर से शुरुआत कर सकते हैं।
6. **Review + create** पर क्लिक करें।
7. सेटिंग की समीक्षा करें और सर्च सेवा बनाने के लिए **Create** पर क्लिक करें।

## चरण 3: Foundry IQ (Azure AI Search) के साथ शुरुआत करें

1. डिप्लॉयमेंट पूरा हो जाने पर, Azure पोर्टल में अपनी सर्च सेवा पर जाएँ।
2. सर्च सेवा के ओवरव्यू पैन में, URL कॉपी करें। यह `https://<service-name>.search.windows.net` जैसा दिखना चाहिए।
3. **(अनुशंसित)** नीचे चरण 4 में दिखाए अनुसार Microsoft Entra ID (RBAC) के साथ बिना कुंजी वाली पहुँच सक्षम करें — किसी कुंजी की आवश्यकता नहीं है। इस गाइड के नमूने इंडेक्स बनाते/अपडेट करते हैं और दस्तावेज़ अपलोड करते हैं, जिसके लिए **Search Service Contributor** और **Search Index Data Contributor** भूमिकाएँ आवश्यक हैं (या, कुंजी-आधारित प्रमाणीकरण के लिए, **प्राथमिक एडमिन कुंजी** — क्वेरी कुंजी नहीं)। यदि आप RBAC का उपयोग नहीं कर सकते, तभी **Settings > Keys** पैन खोलें और **प्राथमिक एडमिन कुंजी** कॉपी करें।
4. इंडेक्स बनाने, डेटा अपलोड करने और खोज करने के लिए [Quickstart guide](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) पृष्ठ के चरणों का पालन करें।

## चरण 4: Azure AI Search टूल का उपयोग करें

Azure AI Search आपकी खोज क्षमताओं को बेहतर बनाने के लिए विभिन्न टूल के साथ इंटीग्रेट होता है। उन्नत कॉन्फ़िगरेशन और कार्रवाइयों के लिए आप Azure CLI, Python SDK, .NET SDK और अन्य टूल का उपयोग कर सकते हैं।

### Azure CLI का उपयोग करना

1. [Azure CLI इंस्टॉल करें](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691) पर दिए निर्देशों का पालन करके Azure CLI इंस्टॉल करें।
2. इस कमांड का उपयोग करके Azure CLI में साइन इन करें:

   ```bash
   az login
   ```
3. **(अनुशंसित) Microsoft Entra ID (RBAC) के साथ बिना कुंजी वाली पहुँच सक्षम करें:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC सक्षम होने पर, नीचे दिए गए Python और .NET SDK नमूने `DefaultAzureCredential` से प्रमाणित होते हैं, जो स्थानीय डेवलपमेंट के दौरान आपके `az login` सत्र का उपयोग करता है — एडमिन कुंजी की आवश्यकता नहीं है। [भूमिकाओं का उपयोग करके Azure AI Search से कनेक्ट करें](https://learn.microsoft.com/azure/search/search-security-rbac) देखें।

4. **(वैकल्पिक तरीका) कुंजी-आधारित प्रमाणीकरण** — केवल तभी, जब आप RBAC का उपयोग नहीं कर सकते; एडमिन कुंजी भी संग्रहीत करें:

#### Azure AI Search इंस्टेंस के एंडपॉइंट और API कुंजी, दोनों को पर्यावरण चर में संग्रहीत करें।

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

### Python SDK का उपयोग करना

1. Python के लिए Azure Cognitive Search क्लाइंट लाइब्रेरी और Azure Identity इंस्टॉल करें:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. इंडेक्स बनाने और दस्तावेज़ अपलोड करने के लिए निम्नलिखित Python कोड का उपयोग करें:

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

### .NET SDK का उपयोग करना

1. .NET 10 SDK के साथ, इंडेक्स बनाने और दस्तावेज़ अपलोड करने के लिए निम्नलिखित कमांड चलाएँ:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET नमूना `DefaultAzureCredential` का उपयोग करता है, जो स्थानीय डेवलपमेंट के दौरान `az login` से आपके Azure CLI साइन-इन का उपयोग कर सकता है।

2. पिन किए गए पैकेज, इंडेक्स स्कीमा, दस्तावेज़ अपलोड और वैकल्पिक कुंजी-आधारित प्रमाणीकरण के लिए [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) देखें।

अधिक विस्तृत जानकारी के लिए, निम्नलिखित दस्तावेज़ देखें:

- [Foundry IQ (Azure AI Search) सेवा बनाएँ](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search) के साथ शुरुआत करें](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [एजेंट के लिए Foundry IQ (Azure AI Search) टूल](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## निष्कर्ष

आपने Azure पोर्टल और इंटीग्रेटेड टूल का उपयोग करके Azure AI Search सफलतापूर्वक सेट अप कर लिया है। अब आप अपने खोज समाधानों को बेहतर बनाने के लिए Azure AI Search की अधिक उन्नत सुविधाओं और क्षमताओं को एक्सप्लोर कर सकते हैं।

आगे सहायता के लिए, [Foundry IQ (Azure AI Search) दस्तावेज़](https://learn.microsoft.com/azure/search/) पर जाएँ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->