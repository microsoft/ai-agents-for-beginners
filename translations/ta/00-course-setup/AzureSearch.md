# Foundry IQ (Azure AI Search) அமைப்பு வழிகாட்டி

பாடநெறியின் நேரடி தேடல் எடுத்துக்காட்டுகளுக்காக Azure AI Search சேவையையும் குறியீட்டையும் இந்த வழிகாட்டி அமைக்கிறது. தற்போதைய தயாரிப்புப் பெயர் **Foundry IQ (Azure AI Search)**. குறியீட்டை நிர்வகிக்கப்படும் Foundry முகவர் கருவியாக இணைப்பது தனியான ஒருங்கிணைப்பாகும்; இதற்கு [Foundry IQ கருவி வழிகாட்டியைப் பார்க்கவும்](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## முன்தேவைகள்

தொடங்குவதற்கு முன், பின்வருவன உங்களிடம் இருப்பதை உறுதிசெய்யவும்:

- Azure சந்தா. Azure சந்தா உங்களிடம் இல்லையெனில், இலவசக் கணக்கை இங்கே உருவாக்கலாம்: [Azure இலவசக் கணக்கு](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## படி 1: Azure Storage கணக்கை உருவாக்குதல்

1. புதிய Azure Storage கணக்கை உருவாக்க, இந்த வழிமுறையைப் பின்பற்றவும்: [Azure Storage கணக்கை உருவாக்குதல்](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal).
   **குறிப்பு**: Storage கணக்கின் வகை Standard General Purpose V2 என்பதை உறுதிசெய்யவும்.

## படி 2: Foundry IQ (Azure AI Search) சேவையை உருவாக்குதல்

1. இதில் உள்நுழையவும்: [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. இடதுபுற வழிசெலுத்தல் பலகத்தில், இதைக் கிளிக் செய்யவும்: **ஒரு வளத்தை உருவாக்கு**.
3. தேடல் பெட்டியில் "Azure AI Search" எனத் தட்டச்சு செய்து, முடிவுகள் பட்டியலில் இருந்து **Azure AI Search** என்பதைத் தேர்ந்தெடுக்கவும்.
4. இதைக் கிளிக் செய்யவும்: **உருவாக்கு** பொத்தான்.
5. இதில் **அடிப்படைகள்** தாவலில், பின்வரும் தகவல்களை வழங்கவும்:
   - **சந்தா**: உங்கள் Azure சந்தாவைத் தேர்ந்தெடுக்கவும்.
   - **வளக் குழு**: புதிய வளக் குழுவை உருவாக்கவும் அல்லது ஏற்கனவே உள்ள ஒன்றைத் தேர்ந்தெடுக்கவும்.
   - **வளப் பெயர்**: உங்கள் தேடல் சேவைக்கான தனித்துவமான பெயரை உள்ளிடவும்.
   - **பிராந்தியம்**: உங்கள் பயனர்களுக்கு அருகிலுள்ள பிராந்தியத்தைத் தேர்ந்தெடுக்கவும்.
   - **விலை நிலை**: உங்கள் தேவைகளுக்குப் பொருத்தமான விலை நிலையைத் தேர்ந்தெடுக்கவும். சோதனைக்காக இலவச நிலை மூலம் தொடங்கலாம்.
6. இதைக் கிளிக் செய்யவும்: **மதிப்பாய்வு + உருவாக்கு**.
7. அமைப்புகளை மதிப்பாய்வு செய்து, இதைக் கிளிக் செய்யவும்: **உருவாக்கு** தேடல் சேவையை உருவாக்க.

## படி 3: Foundry IQ உடன் தொடங்குதல் (Azure AI Search)

1. நிறுவல் முடிந்ததும், Azure portal-இல் உங்கள் தேடல் சேவைக்குச் செல்லவும்.
2. தேடல் சேவையின் மேலோட்டப் பலகத்தில், URL-ஐ நகலெடுக்கவும். இது இவ்வாறு இருக்கும்: `https://<service-name>.search.windows.net`.
3. **(பரிந்துரைக்கப்படுகிறது)** Microsoft Entra ID மூலம் விசையில்லா அணுகலை இயக்கவும் (RBAC) கீழே உள்ள படி 4-இல் காட்டப்பட்டுள்ளபடி — விசை தேவையில்லை. இந்த வழிகாட்டியிலுள்ள மாதிரிகள் குறியீடுகளை உருவாக்கி/புதுப்பித்து, ஆவணங்களைப் பதிவேற்றுகின்றன; இதற்கு **Search Service Contributor** மற்றும் **Search Index Data Contributor** பாத்திரங்கள் தேவை (அல்லது விசை அடிப்படையிலான அங்கீகாரத்திற்கு, **முதன்மை நிர்வாகி விசை** தேவை — வினவல் விசை அல்ல). RBAC-ஐப் பயன்படுத்த முடியாதபோது மட்டுமே, **அமைப்புகள் > விசைகள்** பலகைக்குச் சென்று **முதன்மை நிர்வாகி விசையை**.
4. பின்வரும் படிகளைப் பின்பற்றவும்: [விரைவு தொடக்க வழிகாட்டி](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) பக்கத்தில் குறியீட்டை உருவாக்கவும், தரவைப் பதிவேற்றவும், தேடலைச் செய்யவும்.

## படி 4: Azure AI Search கருவிகளைப் பயன்படுத்துதல்

Azure AI Search, உங்கள் தேடல் திறன்களை மேம்படுத்தப் பல்வேறு கருவிகளுடன் ஒருங்கிணைகிறது. மேம்பட்ட உள்ளமைவுகளுக்கும் செயல்பாடுகளுக்கும் Azure CLI, Python SDK, .NET SDK மற்றும் பிற கருவிகளைப் பயன்படுத்தலாம்.

### Azure CLI-ஐப் பயன்படுத்துதல்

1. பின்வரும் வழிமுறைகளைப் பின்பற்றி Azure CLI-ஐ நிறுவவும்: [Azure CLI-ஐ நிறுவுதல்](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. பின்வரும் கட்டளையைப் பயன்படுத்தி Azure CLI-இல் உள்நுழையவும்:

   ```bash
   az login
   ```
3. **(பரிந்துரைக்கப்படுகிறது) Microsoft Entra ID மூலம் விசையில்லா அணுகலை இயக்கவும் (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC இயக்கப்பட்டிருக்கும்போது, கீழேயுள்ள Python மற்றும் .NET SDK மாதிரிகள் அங்கீகரிப்பிற்காக `DefaultAzureCredential`ஐப் பயன்படுத்துகின்றன; இது உங்கள் `az login` உள்ளூர் மேம்பாட்டின்போது அமர்வைப் பயன்படுத்துகிறது — நிர்வாகி விசை தேவையில்லை. இதைப் பார்க்கவும்: [பாத்திரங்களைப் பயன்படுத்தி Azure AI Search-உடன் இணைத்தல்](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(மாற்று வழி) விசை அடிப்படையிலான அங்கீகாரம்** — RBAC-ஐப் பயன்படுத்த முடியாதபோது மட்டுமே, நிர்வாகி விசையையும் சேமிக்கவும்:

#### Azure AI Search நிகழ்வுக்கான endpoint மற்றும் API விசை இரண்டையும் சூழல் மாறிகளில் சேமிக்கவும்.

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

### Python SDK-ஐப் பயன்படுத்துதல்

1. Azure Cognitive Search கிளையன்ட் நூலகத்தையும் Python-க்கான Azure Identity-யையும் நிறுவவும்:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. குறியீட்டை உருவாக்கி ஆவணங்களைப் பதிவேற்ற, பின்வரும் Python குறியீட்டைப் பயன்படுத்தவும்:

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

### .NET SDK-ஐப் பயன்படுத்துதல்

1. .NET 10 SDK மூலம், குறியீட்டை உருவாக்கி ஆவணங்களைப் பதிவேற்ற பின்வரும் கட்டளையை இயக்கவும்:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET மாதிரி பயன்படுத்துவது `DefaultAzureCredential`; உள்ளூர் மேம்பாட்டின்போது `az login` இலிருந்து உங்கள் Azure CLI உள்நுழைவைப் பயன்படுத்தலாம்.

2. இதைக் காண்க: [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) நிலையான தொகுப்புகள், குறியீட்டு வடிவமைப்பு, ஆவணப் பதிவேற்றம் மற்றும் விருப்பமான விசை அடிப்படையிலான அங்கீகாரம் ஆகியவற்றுக்கு.

மேலும் விரிவான தகவல்களுக்கு, பின்வரும் ஆவணங்களைப் பார்க்கவும்:

- [Foundry IQ ஒன்றை உருவாக்குதல் (Azure AI Search) சேவை](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ உடன் தொடங்குதல் (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) முகவர்களுக்கான கருவி](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## முடிவுரை

Azure portal மற்றும் ஒருங்கிணைக்கப்பட்ட கருவிகளைப் பயன்படுத்தி Azure AI Search-ஐ வெற்றிகரமாக அமைத்துள்ளீர்கள். உங்கள் தேடல் தீர்வுகளை மேம்படுத்த, Azure AI Search-இன் மேலும் மேம்பட்ட அம்சங்களையும் திறன்களையும் இப்போது ஆராயலாம்.

மேலும் உதவிக்கு, இங்கு செல்லவும்: [Foundry IQ (Azure AI Search) ஆவணங்கள்](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->