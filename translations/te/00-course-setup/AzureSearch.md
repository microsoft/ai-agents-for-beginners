# Foundry IQ (Azure AI Search) సెటప్ గైడ్

ఈ గైడ్, కోర్సులోని ప్రత్యక్ష శోధన ఉదాహరణల కోసం Azure AI Search సేవను మరియు సూచికను కాన్ఫిగర్ చేస్తుంది. ప్రస్తుత ఉత్పత్తి పేరు **Foundry IQ (Azure AI Search)**. సూచికను నిర్వహిత Foundry ఏజెంట్ సాధనంగా కనెక్ట్ చేయడం వేరొక ఇంటిగ్రేషన్; [Foundry IQ సాధన గైడ్](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search) చూడండి.

## ముందస్తు అవసరాలు

ప్రారంభించడానికి ముందు, మీ వద్ద ఈ క్రిందివి ఉన్నాయని నిర్ధారించుకోండి:

- Azure సబ్‌స్క్రిప్షన్. మీకు Azure సబ్‌స్క్రిప్షన్ లేకపోతే, [Azure ఉచిత ఖాతా](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691)లో ఉచిత ఖాతాను సృష్టించవచ్చు.

## దశ 1: Azure Storage Account సృష్టించండి

1. కొత్త Azure Storage Account సృష్టించడానికి, ఈ సూచనలను అనుసరించండి: [Azure storage account సృష్టించండి](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal).
   **గమనిక**: Storage Account రకం Standard General Purpose V2 అని నిర్ధారించుకోండి.

## దశ 2: Foundry IQ (Azure AI Search) సేవను సృష్టించండి

1. [Azure పోర్టల్](https://portal.azure.com/?wt.mc_id=studentamb_258691)లో సైన్ ఇన్ చేయండి.
2. ఎడమ వైపు నావిగేషన్ పేన్‌లో, **వనరును సృష్టించండి**పై క్లిక్ చేయండి.
3. శోధన పెట్టెలో "Azure AI Search" అని టైప్ చేసి, ఫలితాల జాబితా నుండి **Azure AI Search** ఎంచుకోండి.
4. **సృష్టించు** బటన్‌పై క్లిక్ చేయండి.
5. **ప్రాథమికాలు** ట్యాబ్‌లో, కింది సమాచారాన్ని అందించండి:
   - **సబ్‌స్క్రిప్షన్**: మీ Azure సబ్‌స్క్రిప్షన్‌ను ఎంచుకోండి.
   - **వనరుల సమూహం**: కొత్త వనరుల సమూహాన్ని సృష్టించండి లేదా ఇప్పటికే ఉన్నదాన్ని ఎంచుకోండి.
   - **వనరు పేరు**: మీ శోధన సేవకు ప్రత్యేకమైన పేరును నమోదు చేయండి.
   - **ప్రాంతం**: మీ వినియోగదారులకు దగ్గరగా ఉన్న ప్రాంతాన్ని ఎంచుకోండి.
   - **ధర శ్రేణి**: మీ అవసరాలకు సరిపోయే ధర శ్రేణిని ఎంచుకోండి. పరీక్ష కోసం ఉచిత శ్రేణితో ప్రారంభించవచ్చు.
6. **సమీక్షించండి + సృష్టించండి**పై క్లిక్ చేయండి.
7. సెట్టింగ్‌లను సమీక్షించి, శోధన సేవను సృష్టించడానికి **సృష్టించు**పై క్లిక్ చేయండి.

## Foundry IQ (Azure AI Search)తో ప్రారంభించండి

1. డిప్లాయ్‌మెంట్ పూర్తయిన తర్వాత, Azure పోర్టల్‌లో మీ శోధన సేవకు వెళ్లండి.
2. శోధన సేవ అవలోకనం పేన్‌లో, URLను కాపీ చేయండి. అది `https://<service-name>.search.windows.net`లా కనిపించాలి.
3. **(సిఫార్సు చేయబడింది)** క్రింది దశ 4లో చూపిన విధంగా Microsoft Entra ID (RBAC)తో కీ-రహిత యాక్సెస్‌ను ప్రారంభించండి — కీ అవసరం లేదు. ఈ గైడ్‌లోని నమూనాలు సూచికలను సృష్టిస్తాయి/నవీకరిస్తాయి మరియు పత్రాలను అప్‌లోడ్ చేస్తాయి; వీటికి **Search Service Contributor** మరియు **Search Index Data Contributor** పాత్రలు అవసరం (లేదా, కీ-ఆధారిత ప్రామాణీకరణ కోసం, **ప్రాథమిక అడ్మిన్ కీ** — ప్రశ్న కీ కాదు). మీరు RBACను ఉపయోగించలేని పక్షంలో మాత్రమే, **సెట్టింగ్‌లు > కీలు** పేన్‌ను తెరిచి **ప్రాథమిక అడ్మిన్ కీ**ని కాపీ చేయండి.
4. సూచికను సృష్టించడానికి, డేటాను అప్‌లోడ్ చేయడానికి, శోధన చేయడానికి [త్వరిత ప్రారంభ గైడ్](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) పేజీలోని దశలను అనుసరించండి.

## Azure AI Search సాధనాలను ఉపయోగించండి

మీ శోధన సామర్థ్యాలను మెరుగుపరచడానికి Azure AI Search వివిధ సాధనాలతో ఇంటిగ్రేట్ అవుతుంది. అధునాతన కాన్ఫిగరేషన్‌లు మరియు కార్యకలాపాల కోసం మీరు Azure CLI, Python SDK, .NET SDK మరియు ఇతర సాధనాలను ఉపయోగించవచ్చు.

### Azure CLIని ఉపయోగించడం

1. [Azure CLIని ఇన్‌స్టాల్ చేయండి](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691)లోని సూచనలను అనుసరించి Azure CLIని ఇన్‌స్టాల్ చేయండి.
2. ఈ ఆదేశాన్ని ఉపయోగించి Azure CLIలో సైన్ ఇన్ చేయండి:

   ```bash
   az login
   ```
3. **(సిఫార్సు చేయబడింది) Microsoft Entra ID (RBAC)తో కీ-రహిత యాక్సెస్‌ను ప్రారంభించండి:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC ప్రారంభించబడినప్పుడు, దిగువ Python మరియు .NET SDK నమూనాలు `DefaultAzureCredential`తో ప్రామాణీకరణ చేస్తాయి; ఇది స్థానిక అభివృద్ధి సమయంలో మీ `az login` సెషన్‌ను ఉపయోగిస్తుంది — అడ్మిన్ కీ అవసరం లేదు. [పాత్రలను ఉపయోగించి Azure AI Searchకు కనెక్ట్ చేయండి](https://learn.microsoft.com/azure/search/search-security-rbac) చూడండి.

4. **(ప్రత్యామ్నాయం) కీ-ఆధారిత ప్రామాణీకరణ** — మీరు RBACను ఉపయోగించలేని పక్షంలో మాత్రమే, అడ్మిన్ కీని కూడా నిల్వ చేయండి:

#### Azure AI Search ఉదాహరణ కోసం ఎండ్‌పాయింట్ మరియు API కీ రెండింటినీ ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌లో నిల్వ చేయండి.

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

1. Python కోసం Azure Cognitive Search క్లయింట్ లైబ్రరీ మరియు Azure Identityని ఇన్‌స్టాల్ చేయండి:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. సూచికను సృష్టించి, పత్రాలను అప్‌లోడ్ చేయడానికి కింది Python కోడ్‌ను ఉపయోగించండి:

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

1. .NET 10 SDKతో, సూచికను సృష్టించి పత్రాలను అప్‌లోడ్ చేయడానికి కింది ఆదేశాన్ని అమలు చేయండి:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET నమూనా `DefaultAzureCredential`ను ఉపయోగిస్తుంది; ఇది స్థానిక అభివృద్ధి సమయంలో `az login` నుండి మీ Azure CLI సైన్-ఇన్‌ను ఉపయోగించగలదు.

2. పిన్ చేసిన ప్యాకేజీలు, సూచిక స్కీమా, పత్రాల అప్‌లోడ్ మరియు ఐచ్ఛిక కీ-ఆధారిత ప్రామాణీకరణ కోసం [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) చూడండి.

మరింత వివరమైన సమాచారం కోసం, కింది డాక్యుమెంటేషన్‌ను చూడండి:

- [Foundry IQ (Azure AI Search) సేవను సృష్టించండి](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search)తో ప్రారంభించండి](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [ఏజెంట్ల కోసం Foundry IQ (Azure AI Search) సాధనం](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## ముగింపు

మీరు Azure పోర్టల్ మరియు ఇంటిగ్రేటెడ్ సాధనాలను ఉపయోగించి Azure AI Searchను విజయవంతంగా సెటప్ చేశారు. మీ శోధన పరిష్కారాలను మెరుగుపరచడానికి ఇప్పుడు Azure AI Searchలోని మరింత అధునాతన ఫీచర్‌లు మరియు సామర్థ్యాలను అన్వేషించవచ్చు.

మరింత సహాయం కోసం, [Foundry IQ (Azure AI Search) డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/search/)ను సందర్శించండి.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->