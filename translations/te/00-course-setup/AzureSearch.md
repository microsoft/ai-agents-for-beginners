# Foundry IQ (Azure AI Search) సెటప్ గైడ్

ఈ గైడ్ కోర్సులోని డైరెక్ట్-సెర్చ్ ఉదాహరణల కోసం Azure AI Search సేవను, ఇండెక్స్‌ను కాన్ఫిగర్ చేస్తుంది. ప్రస్తుత ఉత్పత్తి పేరు **Foundry IQ (Azure AI Search)**. ఇండెక్స్‌ను నిర్వహిత Foundry ఏజెంట్ సాధనంగా కనెక్ట్ చేయడం వేరొక అనుసంధానం; చూడండి [Foundry IQ సాధన మార్గదర్శి](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## ముందస్తు అవసరాలు

ప్రారంభించడానికి ముందు, మీ వద్ద ఇవి ఉన్నాయని నిర్ధారించుకోండి:

- ఒక Azure సబ్‌స్క్రిప్షన్. మీ వద్ద Azure సబ్‌స్క్రిప్షన్ లేకపోతే, ఇక్కడ ఉచిత ఖాతాను సృష్టించవచ్చు [Azure ఉచిత ఖాతా](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## దశ 1: Azure Storage ఖాతాను సృష్టించండి

1. కొత్త Azure Storage ఖాతాను సృష్టించడానికి, ఈ సూచనను అనుసరించండి, [Azure storage ఖాతాను సృష్టించండి](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal).
   **గమనిక**: Storage ఖాతా రకం Standard General Purpose V2 అని నిర్ధారించుకోండి.

## దశ 2: Foundry IQ (Azure AI Search) సేవను సృష్టించండి

1. దీనిలోకి సైన్ ఇన్ చేయండి [Azure పోర్టల్](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. ఎడమవైపు నావిగేషన్ పేన్‌లో, క్లిక్ చేయండి **వనరును సృష్టించండి**.
3. శోధన పెట్టెలో, "Azure AI Search" అని టైప్ చేసి, దీన్ని ఎంచుకోండి **Azure AI Search** ఫలితాల జాబితా నుంచి.
4. క్లిక్ చేయండి **సృష్టించు** బటన్‌ను.
5. లో **ప్రాథమికాలు** ట్యాబ్‌లో, ఈ సమాచారాన్ని అందించండి:
   - **సబ్‌స్క్రిప్షన్**: మీ Azure సబ్‌స్క్రిప్షన్‌ను ఎంచుకోండి.
   - **రిసోర్స్ గ్రూప్**: కొత్త రిసోర్స్ గ్రూప్‌ను సృష్టించండి లేదా ఇప్పటికే ఉన్నదాన్ని ఎంచుకోండి.
   - **రిసోర్స్ పేరు**: మీ శోధన సేవ కోసం ప్రత్యేకమైన పేరును నమోదు చేయండి.
   - **ప్రాంతం**: మీ వినియోగదారులకు దగ్గరలో ఉన్న ప్రాంతాన్ని ఎంచుకోండి.
   - **ధరల శ్రేణి**: మీ అవసరాలకు సరిపోయే ధరల శ్రేణిని ఎంచుకోండి. పరీక్ష కోసం ఉచిత శ్రేణితో ప్రారంభించవచ్చు.
6. క్లిక్ చేయండి **సమీక్షించి సృష్టించండి**.
7. సెట్టింగ్‌లను సమీక్షించి, క్లిక్ చేయండి **సృష్టించు** శోధన సేవను సృష్టించడానికి.

## దశ 3: Foundry IQతో ప్రారంభించండి (Azure AI Search)

1. డిప్లాయ్‌మెంట్ పూర్తయిన తర్వాత, Azure పోర్టల్‌లో మీ శోధన సేవకు వెళ్లండి.
2. శోధన సేవ యొక్క అవలోకన పేన్‌లో, URLని కాపీ చేయండి. అది ఇలా కనిపించాలి `https://<service-name>.search.windows.net`.
3. **(సిఫార్సు చేయబడింది)** Microsoft Entra IDతో కీ అవసరం లేని ప్రాప్యతను ప్రారంభించండి (RBAC) క్రింద దశ 4లో చూపిన విధంగా — కీ అవసరం లేదు. ఈ గైడ్‌లోని నమూనాలు సృష్టించి/ఇండెక్స్‌లను నవీకరించి, పత్రాలను అప్‌లోడ్ చేస్తాయి; వీటికి **Search Service Contributor** మరియు **Search Index Data Contributor** పాత్రలు అవసరం (లేదా, కీ-ఆధారిత ప్రామాణీకరణ కోసం, **ప్రాథమిక అడ్మిన్ కీ** — క్వెరీ కీ కాదు). RBACని ఉపయోగించలేని పరిస్థితిలో మాత్రమే, **సెట్టింగ్‌లు > కీలు** పేన్‌ను తెరిచి, కాపీ చేయండి **ప్రాథమిక అడ్మిన్ కీ**.
4. లోని దశలను అనుసరించండి [త్వరితప్రారంభ మార్గదర్శి](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) పేజీని ఉపయోగించి ఇండెక్స్‌ను సృష్టించండి, డేటాను అప్‌లోడ్ చేయండి, శోధనను నిర్వహించండి.

## దశ 4: Azure AI Search సాధనాలను ఉపయోగించండి

మీ శోధన సామర్థ్యాలను మెరుగుపరచడానికి Azure AI Search వివిధ సాధనాలతో అనుసంధానమవుతుంది. అధునాతన కాన్ఫిగరేషన్‌లు, కార్యకలాపాల కోసం Azure CLI, Python SDK, .NET SDK మరియు ఇతర సాధనాలను ఉపయోగించవచ్చు.

### Azure CLIని ఉపయోగించడం

1. ఇక్కడి సూచనలను అనుసరించి Azure CLIని ఇన్‌స్టాల్ చేయండి [Azure CLIని ఇన్‌స్టాల్ చేయండి](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. ఈ ఆదేశాన్ని ఉపయోగించి Azure CLIకి సైన్ ఇన్ చేయండి:

   ```bash
   az login
   ```
3. **(సిఫార్సు చేయబడింది) Microsoft Entra IDతో కీ అవసరం లేని ప్రాప్యతను ప్రారంభించండి (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC ప్రారంభించబడినప్పుడు, క్రింది Python, .NET SDK నమూనాలు ప్రామాణీకరణ కోసం ఉపయోగిస్తాయి `DefaultAzureCredential`, ఇది మీ `az login` స్థానిక అభివృద్ధి సమయంలో సెషన్‌ను ఉపయోగిస్తుంది — అడ్మిన్ కీ అవసరం లేదు. చూడండి [పాత్రలను ఉపయోగించి Azure AI Searchకు కనెక్ట్ చేయండి](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(ప్రత్యామ్నాయం) కీ-ఆధారిత ప్రామాణీకరణ** — RBACని ఉపయోగించలేని పరిస్థితిలో మాత్రమే, అడ్మిన్ కీని కూడా నిల్వ చేయండి:

#### Azure AI Search ఇన్‌స్టాన్స్ కోసం ఎండ్‌పాయింట్, API కీ రెండింటినీ ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌లో నిల్వ చేయండి.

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

### Python SDKని ఉపయోగించడం

1. Python కోసం Azure Cognitive Search క్లయింట్ లైబ్రరీ, Azure Identityని ఇన్‌స్టాల్ చేయండి:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. ఇండెక్స్‌ను సృష్టించి, పత్రాలను అప్‌లోడ్ చేయడానికి క్రింది Python కోడ్‌ను ఉపయోగించండి:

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

### .NET SDKని ఉపయోగించడం

1. .NET 10 SDKతో, ఇండెక్స్‌ను సృష్టించి పత్రాలను అప్‌లోడ్ చేయడానికి ఈ ఆదేశాన్ని అమలు చేయండి:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET నమూనా ఉపయోగించేది `DefaultAzureCredential`, ఇది మీ Azure CLI సైన్-ఇన్‌ను ఉపయోగించగలదు `az login` స్థానిక అభివృద్ధి సమయంలో.

2. చూడండి [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) స్థిరపరచిన ప్యాకేజీలు, ఇండెక్స్ స్కీమా, పత్రాల అప్‌లోడ్, ఐచ్ఛిక కీ-ఆధారిత ప్రామాణీకరణ కోసం.

మరింత వివరణాత్మక సమాచారం కోసం, క్రింది డాక్యుమెంటేషన్‌ను చూడండి:

- [Foundry IQను సృష్టించండి (Azure AI Search) సేవ](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQతో ప్రారంభించండి (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) ఏజెంట్ల కోసం సాధనం](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## ముగింపు

Azure పోర్టల్‌ను ఉపయోగించి Azure AI Searchను విజయవంతంగా సెటప్ చేసి, సాధనాలను అనుసంధానించారు. మీ శోధన పరిష్కారాలను మెరుగుపరచడానికి, ఇప్పుడు Azure AI Search యొక్క మరింత అధునాతన ఫీచర్లు, సామర్థ్యాలను అన్వేషించవచ్చు.

మరింత సహాయం కోసం, సందర్శించండి [Foundry IQ (Azure AI Search) డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->