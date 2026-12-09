# Foundry IQ (Azure AI Search) ಸೆಟಪ್ ಮಾರ್ಗದರ್ಶಿ

ಈ ಮಾರ್ಗದರ್ಶಿಯು ಕೋರ್ಸ್‌ನ ನೇರ-ಹುಡುಕಾಟದ ಉದಾಹರಣೆಗಳಿಗಾಗಿ Azure AI Search ಸೇವೆ ಮತ್ತು ಸೂಚಿಯನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುತ್ತದೆ. ಪ್ರಸ್ತುತ ಉತ್ಪನ್ನದ ಹೆಸರು **Foundry IQ (Azure AI Search)**. ಸೂಚಿಯನ್ನು ನಿರ್ವಹಿತ Foundry ಏಜೆಂಟ್ ಸಾಧನವಾಗಿ ಸಂಪರ್ಕಿಸುವುದು ಪ್ರತ್ಯೇಕ ಏಕೀಕರಣವಾಗಿದೆ; [Foundry IQ ಸಾಧನ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search) ನೋಡಿ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು, ನಿಮ್ಮ ಬಳಿ ಈ ಕೆಳಗಿನವುಗಳಿವೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ:

- Azure ಚಂದಾದಾರಿಕೆ. ನಿಮ್ಮ ಬಳಿ Azure ಚಂದಾದಾರಿಕೆ ಇಲ್ಲದಿದ್ದರೆ, [Azure ಉಚಿತ ಖಾತೆ](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691) ನಲ್ಲಿ ಉಚಿತ ಖಾತೆಯನ್ನು ರಚಿಸಬಹುದು.

## ಹಂತ 1: Azure Storage Account ರಚಿಸಿ

1. ಹೊಸ Azure Storage Account ರಚಿಸಲು, [Azure storage account ರಚಿಸಿ](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal) ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ.
   **ಸೂಚನೆ**: Storage Account ಪ್ರಕಾರ Standard General Purpose V2 ಆಗಿದೆಯೇ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.

## ಹಂತ 2: Foundry IQ (Azure AI Search) ಸೇವೆಯನ್ನು ರಚಿಸಿ

1. [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691) ಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ.
2. ಎಡಭಾಗದ ನ್ಯಾವಿಗೇಶನ್ ಫಲಕದಲ್ಲಿ, **ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿ** ಮೇಲೆ ಕ್ಲಿಕ್ ಮಾಡಿ.
3. ಹುಡುಕಾಟ ಪೆಟ್ಟಿಗೆಯಲ್ಲಿ "Azure AI Search" ಎಂದು ಟೈಪ್ ಮಾಡಿ ಮತ್ತು ಫಲಿತಾಂಶಗಳ ಪಟ್ಟಿಯಿಂದ **Azure AI Search** ಆಯ್ಕೆಮಾಡಿ.
4. **ರಚಿಸಿ** ಬಟನ್ ಕ್ಲಿಕ್ ಮಾಡಿ.
5. **ಮೂಲಭೂತಗಳು** ಟ್ಯಾಬ್‌ನಲ್ಲಿ, ಈ ಕೆಳಗಿನ ಮಾಹಿತಿಯನ್ನು ಒದಗಿಸಿ:
   - **ಚಂದಾದಾರಿಕೆ**: ನಿಮ್ಮ Azure ಚಂದಾದಾರಿಕೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ.
   - **ಸಂಪನ್ಮೂಲ ಗುಂಪು**: ಹೊಸ ಸಂಪನ್ಮೂಲ ಗುಂಪನ್ನು ರಚಿಸಿ ಅಥವಾ ಈಗಿರುವುದನ್ನು ಆಯ್ಕೆಮಾಡಿ.
   - **ಸಂಪನ್ಮೂಲದ ಹೆಸರು**: ನಿಮ್ಮ ಹುಡುಕಾಟ ಸೇವೆಗಾಗಿ ವಿಶಿಷ್ಟ ಹೆಸರನ್ನು ನಮೂದಿಸಿ.
   - **ಪ್ರದೇಶ**: ನಿಮ್ಮ ಬಳಕೆದಾರರಿಗೆ ಹತ್ತಿರವಿರುವ ಪ್ರದೇಶವನ್ನು ಆಯ್ಕೆಮಾಡಿ.
   - **ಬೆಲೆ ಶ್ರೇಣಿ**: ನಿಮ್ಮ ಅವಶ್ಯಕತೆಗಳಿಗೆ ಸೂಕ್ತವಾದ ಬೆಲೆ ಶ್ರೇಣಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ. ಪರೀಕ್ಷೆಗಾಗಿ ಉಚಿತ ಶ್ರೇಣಿಯಿಂದ ಪ್ರಾರಂಭಿಸಬಹುದು.
6. **ಪರಿಶೀಲಿಸಿ + ರಚಿಸಿ** ಕ್ಲಿಕ್ ಮಾಡಿ.
7. ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಹುಡುಕಾಟ ಸೇವೆಯನ್ನು ರಚಿಸಲು **ರಚಿಸಿ** ಕ್ಲಿಕ್ ಮಾಡಿ.

## ಹಂತ 3: Foundry IQ (Azure AI Search) ನೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸಿ

1. ನಿಯೋಜನೆ ಪೂರ್ಣಗೊಂಡ ನಂತರ, Azure portal ನಲ್ಲಿ ನಿಮ್ಮ ಹುಡುಕಾಟ ಸೇವೆಗೆ ನ್ಯಾವಿಗೇಟ್ ಮಾಡಿ.
2. ಹುಡುಕಾಟ ಸೇವೆಯ ಅವಲೋಕನ ಫಲಕದಲ್ಲಿ, URL ಅನ್ನು ನಕಲಿಸಿ. ಅದು `https://<service-name>.search.windows.net` ರಂತೆ ಕಾಣಬೇಕು.
3. **(ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)** ಕೆಳಗಿನ ಹಂತ 4 ರಲ್ಲಿ ತೋರಿಸಿರುವಂತೆ Microsoft Entra ID (RBAC) ಮೂಲಕ ಕೀ-ರಹಿತ ಪ್ರವೇಶವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ — ಕೀ ಅಗತ್ಯವಿಲ್ಲ. ಈ ಮಾರ್ಗದರ್ಶಿಯ ಮಾದರಿಗಳು ಸೂಚಿಗಳನ್ನು ರಚಿಸುತ್ತವೆ/ನವೀಕರಿಸುತ್ತವೆ ಮತ್ತು ಡಾಕ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡುತ್ತವೆ; ಇದಕ್ಕೆ **Search Service Contributor** ಮತ್ತು **Search Index Data Contributor** ಪಾತ್ರಗಳು (ಅಥವಾ, ಕೀ-ಆಧಾರಿತ ದೃಢೀಕರಣಕ್ಕಾಗಿ, **ಪ್ರಾಥಮಿಕ ನಿರ್ವಾಹಕ ಕೀ** — ಕ್ವೆರಿ ಕೀ ಅಲ್ಲ) ಅಗತ್ಯವಿದೆ. ನೀವು RBAC ಬಳಸಲು ಸಾಧ್ಯವಾಗದಿದ್ದರೆ ಮಾತ್ರ, **ಸೆಟ್ಟಿಂಗ್‌ಗಳು > ಕೀಗಳು** ಫಲಕವನ್ನು ತೆರೆಯಿರಿ ಮತ್ತು **ಪ್ರಾಥಮಿಕ ನಿರ್ವಾಹಕ ಕೀ**ಯನ್ನು ನಕಲಿಸಿ.
4. ಸೂಚಿಯನ್ನು ರಚಿಸಲು, ಡೇಟಾವನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಲು ಮತ್ತು ಹುಡುಕಾಟ ನಡೆಸಲು [ತ್ವರಿತ ಪ್ರಾರಂಭ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) ಪುಟದಲ್ಲಿನ ಹಂತಗಳನ್ನು ಅನುಸರಿಸಿ.

## ಹಂತ 4: Azure AI Search ಸಾಧನಗಳನ್ನು ಬಳಸಿ

Azure AI Search ನಿಮ್ಮ ಹುಡುಕಾಟ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಹೆಚ್ಚಿಸಲು ವಿವಿಧ ಸಾಧನಗಳೊಂದಿಗೆ ಸಂಯೋಜನೆಗೊಳ್ಳುತ್ತದೆ. ಸುಧಾರಿತ ಕಾನ್ಫಿಗರೇಶನ್‌ಗಳು ಮತ್ತು ಕಾರ್ಯಾಚರಣೆಗಳಿಗಾಗಿ Azure CLI, Python SDK, .NET SDK ಮತ್ತು ಇತರ ಸಾಧನಗಳನ್ನು ಬಳಸಬಹುದು.

### Azure CLI ಬಳಸುವುದು

1. [Azure CLI ಸ್ಥಾಪಿಸಿ](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691) ನಲ್ಲಿನ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ Azure CLI ಸ್ಥಾಪಿಸಿ.
2. ಈ ಆಜ್ಞೆಯನ್ನು ಬಳಸಿ Azure CLI ಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ:

   ```bash
   az login
   ```
3. **(ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ) Microsoft Entra ID (RBAC) ಮೂಲಕ ಕೀ-ರಹಿತ ಪ್ರವೇಶವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC ಸಕ್ರಿಯಗೊಳಿಸಿದಾಗ, ಕೆಳಗಿನ Python ಮತ್ತು .NET SDK ಮಾದರಿಗಳು `DefaultAzureCredential` ಬಳಸಿ ದೃಢೀಕರಿಸುತ್ತವೆ. ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿಯ ಸಮಯದಲ್ಲಿ ಇದು ನಿಮ್ಮ `az login` ಸೆಷನ್ ಅನ್ನು ಬಳಸುತ್ತದೆ — ನಿರ್ವಾಹಕ ಕೀ ಅಗತ್ಯವಿಲ್ಲ. [ಪಾತ್ರಗಳನ್ನು ಬಳಸಿಕೊಂಡು Azure AI Search ಗೆ ಸಂಪರ್ಕಿಸಿ](https://learn.microsoft.com/azure/search/search-security-rbac) ನೋಡಿ.

4. **(ಪರ್ಯಾಯ) ಕೀ-ಆಧಾರಿತ ದೃಢೀಕರಣ** — ನೀವು RBAC ಬಳಸಲು ಸಾಧ್ಯವಾಗದಿದ್ದರೆ ಮಾತ್ರ, ನಿರ್ವಾಹಕ ಕೀಯನ್ನೂ ಸಂಗ್ರಹಿಸಿ:

#### Azure AI Search ನಿದರ್ಶನದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು API ಕೀ ಎರಡನ್ನೂ ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳಲ್ಲಿ ಸಂಗ್ರಹಿಸಿ.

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

### Python SDK ಬಳಸುವುದು

1. Python ಗಾಗಿ Azure Cognitive Search ಕ್ಲೈಂಟ್ ಲೈಬ್ರರಿ ಮತ್ತು Azure Identity ಸ್ಥಾಪಿಸಿ:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. ಸೂಚಿಯನ್ನು ರಚಿಸಲು ಮತ್ತು ಡಾಕ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಲು ಈ ಕೆಳಗಿನ Python ಕೋಡ್ ಬಳಸಿ:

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

### .NET SDK ಬಳಸುವುದು

1. .NET 10 SDK ಬಳಸಿ, ಸೂಚಿಯನ್ನು ರಚಿಸಲು ಮತ್ತು ಡಾಕ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಲು ಈ ಕೆಳಗಿನ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಿ:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET ಮಾದರಿಯು `DefaultAzureCredential` ಅನ್ನು ಬಳಸುತ್ತದೆ; ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿಯ ಸಮಯದಲ್ಲಿ ಇದು `az login` ನಿಂದ ನಿಮ್ಮ Azure CLI ಸೈನ್-ಇನ್ ಅನ್ನು ಬಳಸಬಹುದು.

ಪಿನ್ ಮಾಡಲಾದ ಪ್ಯಾಕೇಜ್‌ಗಳು, ಸೂಚಿ ಸ್ಕೀಮಾ, ಡಾಕ್ಯುಮೆಂಟ್ ಅಪ್‌ಲೋಡ್ ಮತ್ತು ಐಚ್ಛಿಕ ಕೀ-ಆಧಾರಿತ ದೃಢೀಕರಣಕ್ಕಾಗಿ [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) ನೋಡಿ.

ಹೆಚ್ಚು ವಿವರವಾದ ಮಾಹಿತಿಗಾಗಿ, ಈ ಕೆಳಗಿನ ದಸ್ತಾವೇಜನ್ನು ನೋಡಿ:

- [Foundry IQ (Azure AI Search) ಸೇವೆಯನ್ನು ರಚಿಸಿ](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search) ನೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸಿ](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ Foundry IQ (Azure AI Search) ಸಾಧನ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## ತೀರ್ಮಾನ

Azure portal ಮತ್ತು ಸಂಯೋಜಿತ ಸಾಧನಗಳನ್ನು ಬಳಸಿಕೊಂಡು ನೀವು Azure AI Search ಅನ್ನು ಯಶಸ್ವಿಯಾಗಿ ಹೊಂದಿಸಿದ್ದೀರಿ. ನಿಮ್ಮ ಹುಡುಕಾಟ ಪರಿಹಾರಗಳನ್ನು ಹೆಚ್ಚಿಸಲು, ಈಗ Azure AI Search ನ ಇನ್ನಷ್ಟು ಸುಧಾರಿತ ವೈಶಿಷ್ಟ್ಯಗಳು ಮತ್ತು ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಅನ್ವೇಷಿಸಬಹುದು.

ಹೆಚ್ಚಿನ ಸಹಾಯಕ್ಕಾಗಿ, [Foundry IQ (Azure AI Search) ದಸ್ತಾವೇಜನ್ನು](https://learn.microsoft.com/azure/search/) ಗೆ ಭೇಟಿ ನೀಡಿ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->