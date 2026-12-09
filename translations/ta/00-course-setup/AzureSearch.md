# Foundry IQ (Azure AI Search) அமைவு வழிகாட்டி

இந்த வழிகாட்டி, பாடநெறியின் நேரடித் தேடல் எடுத்துக்காட்டுகளுக்காக Azure AI Search சேவை மற்றும் குறியீட்டை அமைக்கிறது. தற்போதைய தயாரிப்புப் பெயர் **Foundry IQ (Azure AI Search)**. நிர்வகிக்கப்படும் Foundry முகவர் கருவியாக ஒரு குறியீட்டை இணைப்பது தனியான ஒருங்கிணைப்பாகும்; [Foundry IQ கருவி வழிகாட்டியைப்](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search) பார்க்கவும்.

## முன்தேவைகள்

தொடங்குவதற்கு முன், பின்வருவன உங்களிடம் உள்ளதை உறுதிப்படுத்தவும்:

- Azure சந்தா. உங்களிடம் Azure சந்தா இல்லையெனில், [Azure இலவசக் கணக்கு](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691) பக்கத்தில் இலவசக் கணக்கை உருவாக்கலாம்.

## படி 1: Azure Storage கணக்கை உருவாக்குதல்

1. புதிய Azure Storage கணக்கை உருவாக்க, [Azure storage கணக்கை உருவாக்குதல்](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal) என்ற இந்த வழிமுறையைப் பின்பற்றவும்.
   **NOTE**: Storage கணக்கின் வகை Standard General Purpose V2 என்பதை உறுதிப்படுத்தவும்.

## படி 2: Foundry IQ (Azure AI Search) சேவையை உருவாக்குதல்

1. [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691)-இல் உள்நுழையவும்.
2. இடதுபுற வழிசெலுத்தல் பலகத்தில், **Create a resource** என்பதைக் கிளிக் செய்யவும்.
3. தேடல் பெட்டியில் "Azure AI Search" எனத் தட்டச்சு செய்து, முடிவுகளின் பட்டியலில் இருந்து **Azure AI Search** என்பதைத் தேர்ந்தெடுக்கவும்.
4. **Create** பொத்தானைக் கிளிக் செய்யவும்.
5. **Basics** தாவலில், பின்வரும் தகவல்களை வழங்கவும்:
   - **Subscription**: உங்கள் Azure சந்தாவைத் தேர்ந்தெடுக்கவும்.
   - **Resource group**: புதிய வளக் குழுவை உருவாக்கவும் அல்லது ஏற்கெனவே உள்ள ஒன்றைத் தேர்ந்தெடுக்கவும்.
   - **Resource name**: உங்கள் தேடல் சேவைக்கான தனித்துவமான பெயரை உள்ளிடவும்.
   - **Region**: உங்கள் பயனர்களுக்கு அருகிலுள்ள பிராந்தியத்தைத் தேர்ந்தெடுக்கவும்.
   - **Pricing tier**: உங்கள் தேவைகளுக்கு ஏற்ற விலை அடுக்கைத் தேர்ந்தெடுக்கவும். சோதனைக்காக Free அடுக்கில் தொடங்கலாம்.
6. **Review + create** என்பதைக் கிளிக் செய்யவும்.
7. அமைப்புகளை மதிப்பாய்வு செய்து, தேடல் சேவையை உருவாக்க **Create** என்பதைக் கிளிக் செய்யவும்.

## படி 3: Foundry IQ (Azure AI Search) உடன் தொடங்குதல்

1. வரிசைப்படுத்தல் முடிந்ததும், Azure portal-இல் உங்கள் தேடல் சேவைக்குச் செல்லவும்.
2. தேடல் சேவையின் மேலோட்டப் பலகத்தில், URL-ஐ நகலெடுக்கவும். அது `https://<service-name>.search.windows.net` போல இருக்க வேண்டும்.
3. **(பரிந்துரைக்கப்படுகிறது)** கீழே உள்ள படி 4-இல் காட்டப்பட்டுள்ளபடி, Microsoft Entra ID (RBAC) மூலம் விசையில்லா அணுகலை இயக்கவும் — விசை தேவையில்லை. இந்த வழிகாட்டியில் உள்ள எடுத்துக்காட்டுகள் குறியீடுகளை உருவாக்க/புதுப்பிக்கவும் ஆவணங்களைப் பதிவேற்றவும் செய்கின்றன; இவற்றுக்கு **Search Service Contributor** மற்றும் **Search Index Data Contributor** பங்குகள் தேவை (அல்லது, விசை அடிப்படையிலான அங்கீகாரத்திற்கு, **primary admin key** — query key அல்ல). உங்களால் RBAC-ஐப் பயன்படுத்த முடியாவிட்டால் மட்டுமே, **Settings > Keys** பலகத்தைத் திறந்து **primary admin key**-ஐ நகலெடுக்கவும்.
4. குறியீட்டை உருவாக்கவும், தரவைப் பதிவேற்றவும், தேடலைச் செய்யவும் [விரைவு தொடக்க வழிகாட்டி](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) பக்கத்திலுள்ள படிகளைப் பின்பற்றவும்.

## படி 4: Azure AI Search கருவிகளைப் பயன்படுத்துதல்

உங்கள் தேடல் திறன்களை மேம்படுத்த Azure AI Search பல்வேறு கருவிகளுடன் ஒருங்கிணைகிறது. மேம்பட்ட உள்ளமைவுகள் மற்றும் செயல்பாடுகளுக்கு Azure CLI, Python SDK, .NET SDK மற்றும் பிற கருவிகளைப் பயன்படுத்தலாம்.

### Azure CLI-ஐப் பயன்படுத்துதல்

1. [Azure CLI-ஐ நிறுவுதல்](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691) என்பதில் உள்ள வழிமுறைகளைப் பின்பற்றி Azure CLI-ஐ நிறுவவும்.
2. பின்வரும் கட்டளையைப் பயன்படுத்தி Azure CLI-இல் உள்நுழையவும்:

   ```bash
   az login
   ```
3. **(பரிந்துரைக்கப்படுகிறது) Microsoft Entra ID (RBAC) மூலம் விசையில்லா அணுகலை இயக்கவும்:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC இயக்கப்பட்டவுடன், கீழே உள்ள Python மற்றும் .NET SDK எடுத்துக்காட்டுகள் `DefaultAzureCredential` மூலம் அங்கீகரிக்கப்படும். இது உள்ளூர் மேம்பாட்டின்போது உங்கள் `az login` அமர்வைப் பயன்படுத்துகிறது — நிர்வாக விசை தேவையில்லை. [பங்குகளைப் பயன்படுத்தி Azure AI Search-உடன் இணைத்தல்](https://learn.microsoft.com/azure/search/search-security-rbac) என்பதைப் பார்க்கவும்.

4. **(மாற்று வழி) விசை அடிப்படையிலான அங்கீகாரம்** — உங்களால் RBAC-ஐப் பயன்படுத்த முடியாவிட்டால் மட்டுமே, நிர்வாக விசையையும் சேமிக்கவும்:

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

1. Python-க்கான Azure Cognitive Search client library மற்றும் Azure Identity-ஐ நிறுவவும்:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. குறியீட்டை உருவாக்கவும் ஆவணங்களைப் பதிவேற்றவும் பின்வரும் Python குறியீட்டைப் பயன்படுத்தவும்:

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

1. .NET 10 SDK-ஐக் கொண்டு, குறியீட்டை உருவாக்கவும் ஆவணங்களைப் பதிவேற்றவும் பின்வரும் கட்டளையை இயக்கவும்:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET எடுத்துக்காட்டு `DefaultAzureCredential`-ஐப் பயன்படுத்துகிறது; இது உள்ளூர் மேம்பாட்டின்போது `az login` வழியாக உங்கள் Azure CLI உள்நுழைவைப் பயன்படுத்தலாம்.

2. நிர்ணயிக்கப்பட்ட தொகுப்புகள், குறியீட்டு ஸ்கீமா, ஆவணப் பதிவேற்றம் மற்றும் விருப்பமான விசை அடிப்படையிலான அங்கீகாரம் ஆகியவற்றுக்கு [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) என்பதைப் பார்க்கவும்.

மேலும் விரிவான தகவல்களுக்கு, பின்வரும் ஆவணங்களைப் பார்க்கவும்:

- [Foundry IQ (Azure AI Search) சேவையை உருவாக்குதல்](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search) உடன் தொடங்குதல்](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [முகவர்களுக்கான Foundry IQ (Azure AI Search) கருவி](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## முடிவுரை

Azure portal மற்றும் ஒருங்கிணைந்த கருவிகளைப் பயன்படுத்தி Azure AI Search-ஐ வெற்றிகரமாக அமைத்துள்ளீர்கள். உங்கள் தேடல் தீர்வுகளை மேம்படுத்த, Azure AI Search-இன் மேலும் மேம்பட்ட அம்சங்களையும் திறன்களையும் இப்போது ஆராயலாம்.

மேலும் உதவிக்கு, [Foundry IQ (Azure AI Search) ஆவணங்களை](https://learn.microsoft.com/azure/search/) பார்வையிடவும்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->