# Foundry IQ (Azure AI Search) सेटअप गाइड

यह मार्गदर्शिका पाठ्यक्रम के सीधे खोज वाले उदाहरणों के लिए Azure AI Search सेवा और इंडेक्स कॉन्फ़िगर करती है। वर्तमान उत्पाद का नाम है **Foundry IQ (Azure AI Search)**. इंडेक्स को प्रबंधित Foundry एजेंट टूल के रूप में कनेक्ट करना एक अलग एकीकरण है; इसके लिए देखें [Foundry IQ टूल गाइड](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## आवश्यकताएँ

शुरू करने से पहले, सुनिश्चित करें कि आपके पास निम्नलिखित हैं:

- एक Azure सदस्यता। यदि आपके पास Azure सदस्यता नहीं है, तो आप यहाँ मुफ़्त खाता बना सकते हैं [Azure मुफ़्त खाता](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## चरण 1: Azure Storage Account बनाएँ

1. नया Azure Storage Account बनाने के लिए, इस निर्देश का पालन करें: [Azure स्टोरेज खाता बनाएँ](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), ताकि नया Azure Storage Account बनाया जा सके।
   **ध्यान दें**: सुनिश्चित करें कि Storage Account का प्रकार Standard General Purpose V2 है।

## चरण 2: Foundry IQ (Azure AI Search) सेवा बनाएँ

1. में साइन इन करें [Azure पोर्टल](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. बाईं ओर के नेविगेशन पैन में, क्लिक करें **संसाधन बनाएँ**.
3. खोज बॉक्स में, "Azure AI Search" टाइप करें और चुनें **Azure AI Search** परिणामों की सूची में से।
4. क्लिक करें **बनाएँ** बटन पर।
5. में **मूलभूत सेटिंग्स** टैब में, निम्नलिखित जानकारी दें:
   - **सदस्यता**: अपनी Azure सदस्यता चुनें।
   - **संसाधन समूह**: नया संसाधन समूह बनाएँ या कोई मौजूदा समूह चुनें।
   - **संसाधन का नाम**: अपनी खोज सेवा के लिए एक अद्वितीय नाम दर्ज करें।
   - **क्षेत्र**: अपने उपयोगकर्ताओं के सबसे नज़दीकी क्षेत्र का चयन करें।
   - **मूल्य निर्धारण स्तर**: अपनी आवश्यकताओं के अनुसार मूल्य निर्धारण स्तर चुनें। परीक्षण के लिए आप मुफ़्त स्तर से शुरुआत कर सकते हैं।
6. क्लिक करें **समीक्षा करें + बनाएँ**.
7. सेटिंग्स की समीक्षा करें और क्लिक करें **बनाएँ** खोज सेवा बनाने के लिए।

## चरण 3: Foundry IQ के साथ शुरुआत करें (Azure AI Search)

1. परिनियोजन पूरा होने के बाद, Azure पोर्टल में अपनी खोज सेवा पर जाएँ।
2. खोज सेवा के अवलोकन पैन में, URL कॉपी करें। यह कुछ इस तरह दिखना चाहिए `https://<service-name>.search.windows.net`.
3. **(अनुशंसित)** Microsoft Entra ID के साथ कुंजीरहित पहुँच सक्षम करें (RBAC) जैसा कि नीचे चरण 4 में दिखाया गया है — किसी कुंजी की आवश्यकता नहीं। इस गाइड के नमूने/इंडेक्स को अपडेट करते हैं और दस्तावेज़ अपलोड करते हैं, जिसके लिए इनकी आवश्यकता होती है **Search Service Contributor** और **Search Index Data Contributor** भूमिकाओं (या, कुंजी-आधारित प्रमाणीकरण के लिए, **प्राथमिक एडमिन कुंजी** — क्वेरी कुंजी नहीं)की। केवल तभी जब आप RBAC का उपयोग नहीं कर सकते, तो **सेटिंग्स > कुंजियाँ** पैन खोलें और कॉपी करें **प्राथमिक एडमिन कुंजी**.
4. इन चरणों का पालन करें [त्वरित शुरुआत गाइड](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) पृष्ठ पर इंडेक्स बनाने, डेटा अपलोड करने और खोज करने के लिए।

## चरण 4: Azure AI Search टूल का उपयोग करें

Azure AI Search आपकी खोज क्षमताओं को बेहतर बनाने के लिए विभिन्न टूल के साथ एकीकृत होता है। उन्नत कॉन्फ़िगरेशन और संचालन के लिए आप Azure CLI, Python SDK, .NET SDK और अन्य टूल का उपयोग कर सकते हैं।

### Azure CLI का उपयोग करना

1. यहाँ दिए गए निर्देशों का पालन करके Azure CLI इंस्टॉल करें [Azure CLI इंस्टॉल करें](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. इस कमांड का उपयोग करके Azure CLI में साइन इन करें:

   ```bash
   az login
   ```
3. **(अनुशंसित) Microsoft Entra ID के साथ कुंजीरहित पहुँच सक्षम करें (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC सक्षम होने पर, नीचे दिए गए Python और .NET SDK नमूने इससे प्रमाणित होते हैं `DefaultAzureCredential`, जो स्थानीय विकास के दौरान आपके `az login` सेशन का उपयोग करता है — किसी एडमिन कुंजी की आवश्यकता नहीं। देखें [भूमिकाओं का उपयोग करके Azure AI Search से कनेक्ट करें](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(वैकल्पिक तरीका) कुंजी-आधारित प्रमाणीकरण** — केवल तभी उपयोग करें जब आप RBAC का उपयोग नहीं कर सकते; एडमिन कुंजी को भी संग्रहीत करें:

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

    .NET नमूना उपयोग करता है `DefaultAzureCredential`, जो Azure CLI में आपके साइन-इन का उपयोग कर सकता है `az login` स्थानीय विकास के दौरान।

2. देखें [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) पिन किए गए पैकेज, इंडेक्स स्कीमा, दस्तावेज़ अपलोड और वैकल्पिक कुंजी-आधारित प्रमाणीकरण के लिए।

अधिक विस्तृत जानकारी के लिए, निम्नलिखित दस्तावेज़ देखें:

- [Foundry IQ बनाएँ (Azure AI Search) सेवा](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ के साथ शुरुआत करें (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) एजेंटों के लिए टूल](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## निष्कर्ष

आपने Azure पोर्टल का उपयोग करके Azure AI Search को सफलतापूर्वक सेट अप किया है और टूल एकीकृत किए हैं। अब आप अपने खोज समाधानों को बेहतर बनाने के लिए Azure AI Search की अधिक उन्नत सुविधाओं और क्षमताओं का पता लगा सकते हैं।

अधिक सहायता के लिए, यहाँ जाएँ [Foundry IQ (Azure AI Search) दस्तावेज़](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->