# Foundry IQ (Azure AI Search) ਸੈਟਅੱਪ ਗਾਈਡ

ਇਹ ਗਾਈਡ ਕੋਰਸ ਦੀਆਂ ਸਿੱਧੀ ਖੋਜ ਵਾਲੀਆਂ ਉਦਾਹਰਨਾਂ ਲਈ Azure AI Search ਸੇਵਾ ਅਤੇ ਇੰਡੈਕਸ ਨੂੰ ਕੌਂਫਿਗਰ ਕਰਦੀ ਹੈ। ਮੌਜੂਦਾ ਉਤਪਾਦ ਦਾ ਨਾਮ ਹੈ **Foundry IQ (Azure AI Search)**. ਇੰਡੈਕਸ ਨੂੰ ਪ੍ਰਬੰਧਿਤ Foundry ਏਜੰਟ ਟੂਲ ਵਜੋਂ ਕਨੈਕਟ ਕਰਨਾ ਇੱਕ ਵੱਖਰਾ ਏਕੀਕਰਨ ਹੈ; ਵੇਖੋ [Foundry IQ ਟੂਲ ਗਾਈਡ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## ਪੂਰਵ-ਲੋੜਾਂ

ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡੇ ਕੋਲ ਇਹ ਚੀਜ਼ਾਂ ਹਨ:

- ਇੱਕ Azure ਗਾਹਕੀ। ਜੇ ਤੁਹਾਡੇ ਕੋਲ Azure ਗਾਹਕੀ ਨਹੀਂ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਇੱਥੇ ਮੁਫ਼ਤ ਖਾਤਾ ਬਣਾ ਸਕਦੇ ਹੋ [Azure ਮੁਫ਼ਤ ਖਾਤਾ](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## ਪੜਾਅ 1: Azure ਸਟੋਰੇਜ ਖਾਤਾ ਬਣਾਓ

1. ਇੱਕ ਨਵਾਂ Azure ਸਟੋਰੇਜ ਖਾਤਾ ਬਣਾਉਣ ਲਈ ਇਹ ਹਦਾਇਤ [Azure ਸਟੋਰੇਜ ਖਾਤਾ ਬਣਾਓ](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)ਦੀ ਪਾਲਣਾ ਕਰੋ।
   **ਨੋਟ**: ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਸਟੋਰੇਜ ਖਾਤੇ ਦੀ ਕਿਸਮ Standard General Purpose V2 ਹੈ।

## ਪੜਾਅ 2: Foundry IQ (Azure AI Search) ਸੇਵਾ ਬਣਾਓ

1. ਸਾਈਨ ਇਨ ਕਰੋ [Azure ਪੋਰਟਲ](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. ਖੱਬੇ ਪਾਸੇ ਵਾਲੇ ਨੈਵੀਗੇਸ਼ਨ ਪੈਨ ਵਿੱਚ, ਕਲਿੱਕ ਕਰੋ **ਸਰੋਤ ਬਣਾਓ**.
3. ਖੋਜ ਬਾਕਸ ਵਿੱਚ "Azure AI Search" ਟਾਈਪ ਕਰੋ ਅਤੇ ਚੁਣੋ **Azure AI Search** ਨਤੀਜਿਆਂ ਦੀ ਸੂਚੀ ਵਿੱਚੋਂ।
4. ਕਲਿੱਕ ਕਰੋ **ਬਣਾਓ** ਬਟਨ।
5. ਵਿੱਚ **ਮੂਲ ਸੈਟਿੰਗਾਂ** ਟੈਬ ਵਿੱਚ, ਇਹ ਜਾਣਕਾਰੀ ਦਿਓ:
   - **ਗਾਹਕੀ**: ਆਪਣੀ Azure ਗਾਹਕੀ ਚੁਣੋ।
   - **ਸਰੋਤ ਸਮੂਹ**: ਨਵਾਂ ਸਰੋਤ ਸਮੂਹ ਬਣਾਓ ਜਾਂ ਮੌਜੂਦਾ ਸਮੂਹ ਚੁਣੋ।
   - **ਸਰੋਤ ਦਾ ਨਾਮ**: ਆਪਣੀ ਖੋਜ ਸੇਵਾ ਲਈ ਇੱਕ ਵਿਲੱਖਣ ਨਾਮ ਦਿਓ।
   - **ਖੇਤਰ**: ਆਪਣੇ ਵਰਤੋਂਕਾਰਾਂ ਦੇ ਸਭ ਤੋਂ ਨੇੜਲਾ ਖੇਤਰ ਚੁਣੋ।
   - **ਕੀਮਤ ਪੱਧਰ**: ਆਪਣੀਆਂ ਲੋੜਾਂ ਅਨੁਸਾਰ ਕੀਮਤ ਪੱਧਰ ਚੁਣੋ। ਜਾਂਚ ਲਈ ਤੁਸੀਂ ਮੁਫ਼ਤ ਪੱਧਰ ਨਾਲ ਸ਼ੁਰੂ ਕਰ ਸਕਦੇ ਹੋ।
6. ਕਲਿੱਕ ਕਰੋ **ਸਮੀਖਿਆ ਕਰੋ + ਬਣਾਓ**.
7. ਸੈਟਿੰਗਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਕਲਿੱਕ ਕਰੋ **ਬਣਾਓ** ਖੋਜ ਸੇਵਾ ਬਣਾਉਣ ਲਈ।

## ਪੜਾਅ 3: Foundry IQ ਨਾਲ ਸ਼ੁਰੂਆਤ ਕਰੋ (Azure AI Search)

1. ਤੈਨਾਤੀ ਪੂਰੀ ਹੋਣ ਤੋਂ ਬਾਅਦ, Azure ਪੋਰਟਲ ਵਿੱਚ ਆਪਣੀ ਖੋਜ ਸੇਵਾ 'ਤੇ ਜਾਓ।
2. ਖੋਜ ਸੇਵਾ ਦੇ ਓਵਰਵਿਊ ਪੈਨ ਵਿੱਚ, URL ਕਾਪੀ ਕਰੋ। ਇਹ ਇਸ ਤਰ੍ਹਾਂ ਦਿਸਣਾ ਚਾਹੀਦਾ ਹੈ `https://<service-name>.search.windows.net`.
3. **(ਸਿਫ਼ਾਰਸ਼ੀ)** Microsoft Entra ID ਨਾਲ ਕੁੰਜੀ-ਰਹਿਤ ਪਹੁੰਚ ਸਮਰੱਥ ਕਰੋ (RBAC) ਜਿਵੇਂ ਹੇਠਾਂ ਪੜਾਅ 4 ਵਿੱਚ ਦਿਖਾਇਆ ਗਿਆ ਹੈ — ਕਿਸੇ ਕੁੰਜੀ ਦੀ ਲੋੜ ਨਹੀਂ। ਇਸ ਗਾਈਡ ਦੇ ਨਮੂਨੇ ਬਣਾਉਂਦੇ ਹਨ/ਇੰਡੈਕਸ ਅੱਪਡੇਟ ਕਰਦੇ ਹਨ ਅਤੇ ਦਸਤਾਵੇਜ਼ ਅੱਪਲੋਡ ਕਰਦੇ ਹਨ, ਜਿਸ ਲਈ ਲੋੜੀਂਦੇ ਹਨ **Search Service Contributor** ਅਤੇ **Search Index Data Contributor** ਭੂਮਿਕਾਵਾਂ (ਜਾਂ, ਕੁੰਜੀ-ਅਧਾਰਿਤ ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ, **ਮੁੱਖ ਐਡਮਿਨ ਕੁੰਜੀ** — ਕਿਊਰੀ ਕੁੰਜੀ ਨਹੀਂ)। ਸਿਰਫ਼ ਜੇ ਤੁਸੀਂ RBAC ਵਰਤ ਨਹੀਂ ਸਕਦੇ, ਤਾਂ ਖੋਲ੍ਹੋ **ਸੈਟਿੰਗਾਂ > ਕੁੰਜੀਆਂ** ਪੈਨ ਅਤੇ ਕਾਪੀ ਕਰੋ **ਮੁੱਖ ਐਡਮਿਨ ਕੁੰਜੀ**.
4. ਇਨ੍ਹਾਂ ਕਦਮਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ [ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ ਗਾਈਡ](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) ਪੰਨੇ 'ਤੇ ਜਾ ਕੇ ਇੰਡੈਕਸ ਬਣਾਓ, ਡਾਟਾ ਅੱਪਲੋਡ ਕਰੋ ਅਤੇ ਖੋਜ ਕਰੋ।

## ਪੜਾਅ 4: Azure AI Search ਟੂਲ ਵਰਤੋ

Azure AI Search ਤੁਹਾਡੀਆਂ ਖੋਜ ਸਮਰੱਥਾਵਾਂ ਨੂੰ ਬਿਹਤਰ ਬਣਾਉਣ ਲਈ ਕਈ ਟੂਲਾਂ ਨਾਲ ਏਕੀਕ੍ਰਿਤ ਹੁੰਦਾ ਹੈ। ਤੁਸੀਂ ਉੱਨਤ ਕੌਂਫਿਗਰੇਸ਼ਨਾਂ ਅਤੇ ਕਾਰਵਾਈਆਂ ਲਈ Azure CLI, Python SDK, .NET SDK ਅਤੇ ਹੋਰ ਟੂਲ ਵਰਤ ਸਕਦੇ ਹੋ।

### Azure CLI ਦੀ ਵਰਤੋਂ

1. ਇੱਥੇ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰਕੇ Azure CLI ਇੰਸਟਾਲ ਕਰੋ [Azure CLI ਇੰਸਟਾਲ ਕਰੋ](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. ਇਹ ਕਮਾਂਡ ਵਰਤ ਕੇ Azure CLI ਵਿੱਚ ਸਾਈਨ ਇਨ ਕਰੋ:

   ```bash
   az login
   ```
3. **(ਸਿਫ਼ਾਰਸ਼ੀ) Microsoft Entra ID ਨਾਲ ਕੁੰਜੀ-ਰਹਿਤ ਪਹੁੰਚ ਸਮਰੱਥ ਕਰੋ (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC ਸਮਰੱਥ ਹੋਣ 'ਤੇ, ਹੇਠਾਂ ਦਿੱਤੇ Python ਅਤੇ .NET SDK ਨਮੂਨੇ ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ ਵਰਤਦੇ ਹਨ `DefaultAzureCredential`, ਜੋ ਤੁਹਾਡੇ `az login` ਸੈਸ਼ਨ ਨੂੰ ਸਥਾਨਕ ਵਿਕਾਸ ਦੌਰਾਨ ਵਰਤਦਾ ਹੈ — ਐਡਮਿਨ ਕੁੰਜੀ ਦੀ ਲੋੜ ਨਹੀਂ। ਵੇਖੋ [ਭੂਮਿਕਾਵਾਂ ਵਰਤ ਕੇ Azure AI Search ਨਾਲ ਕਨੈਕਟ ਕਰੋ](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(ਵਿਕਲਪ) ਕੁੰਜੀ-ਅਧਾਰਿਤ ਪ੍ਰਮਾਣੀਕਰਨ** — ਸਿਰਫ਼ ਜੇ ਤੁਸੀਂ RBAC ਵਰਤ ਨਹੀਂ ਸਕਦੇ, ਤਾਂ ਐਡਮਿਨ ਕੁੰਜੀ ਵੀ ਸਟੋਰ ਕਰੋ:

#### Azure AI Search ਇੰਸਟੈਂਸ ਦੇ ਐਂਡਪੌਇੰਟ ਅਤੇ API ਕੁੰਜੀ ਦੋਵਾਂ ਨੂੰ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਵਿੱਚ ਸਟੋਰ ਕਰੋ।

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

### Python SDK ਦੀ ਵਰਤੋਂ

1. Python ਲਈ Azure Cognitive Search ਕਲਾਇੰਟ ਲਾਇਬ੍ਰੇਰੀ ਅਤੇ Azure Identity ਇੰਸਟਾਲ ਕਰੋ:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. ਇੰਡੈਕਸ ਬਣਾਉਣ ਅਤੇ ਦਸਤਾਵੇਜ਼ ਅੱਪਲੋਡ ਕਰਨ ਲਈ ਹੇਠਾਂ ਦਿੱਤਾ Python ਕੋਡ ਵਰਤੋ:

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

### .NET SDK ਦੀ ਵਰਤੋਂ

1. .NET 10 SDK ਨਾਲ, ਇੰਡੈਕਸ ਬਣਾਉਣ ਅਤੇ ਦਸਤਾਵੇਜ਼ ਅੱਪਲੋਡ ਕਰਨ ਲਈ ਇਹ ਕਮਾਂਡ ਚਲਾਓ:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET ਨਮੂਨਾ ਵਰਤਦਾ ਹੈ `DefaultAzureCredential`, ਜੋ ਤੁਹਾਡੇ Azure CLI ਸਾਈਨ-ਇਨ ਨੂੰ ਵਰਤ ਸਕਦਾ ਹੈ `az login` ਸਥਾਨਕ ਵਿਕਾਸ ਦੌਰਾਨ।

2. ਵੇਖੋ [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) ਪਿੰਨ ਕੀਤੇ ਪੈਕੇਜਾਂ, ਇੰਡੈਕਸ ਸਕੀਮਾ, ਦਸਤਾਵੇਜ਼ ਅੱਪਲੋਡ ਅਤੇ ਵਿਕਲਪਿਕ ਕੁੰਜੀ-ਅਧਾਰਿਤ ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ।

ਹੋਰ ਵਿਸਤ੍ਰਿਤ ਜਾਣਕਾਰੀ ਲਈ, ਹੇਠਾਂ ਦਿੱਤੇ ਦਸਤਾਵੇਜ਼ ਵੇਖੋ:

- [Foundry IQ ਬਣਾਓ (Azure AI Search) ਸੇਵਾ](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ ਨਾਲ ਸ਼ੁਰੂਆਤ ਕਰੋ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) ਏਜੰਟਾਂ ਲਈ ਟੂਲ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## ਸਿੱਟਾ

ਤੁਸੀਂ Azure ਪੋਰਟਲ ਦੀ ਵਰਤੋਂ ਕਰਕੇ Azure AI Search ਨੂੰ ਸਫਲਤਾਪੂਰਵਕ ਸੈੱਟ ਅੱਪ ਕੀਤਾ ਹੈ ਅਤੇ ਟੂਲਾਂ ਨਾਲ ਏਕੀਕ੍ਰਿਤ ਕੀਤਾ ਹੈ। ਹੁਣ ਤੁਸੀਂ ਆਪਣੇ ਖੋਜ ਹੱਲਾਂ ਨੂੰ ਬਿਹਤਰ ਬਣਾਉਣ ਲਈ Azure AI Search ਦੀਆਂ ਹੋਰ ਉੱਨਤ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਸਮਰੱਥਾਵਾਂ ਦੀ ਪੜਚੋਲ ਕਰ ਸਕਦੇ ਹੋ।

ਹੋਰ ਸਹਾਇਤਾ ਲਈ, ਵੇਖੋ [Foundry IQ (Azure AI Search) ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->