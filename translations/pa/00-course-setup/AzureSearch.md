# Foundry IQ (Azure AI Search) ਸੈੱਟਅੱਪ ਗਾਈਡ

ਇਹ ਗਾਈਡ ਕੋਰਸ ਦੀਆਂ ਸਿੱਧੀ-ਖੋਜ ਉਦਾਹਰਨਾਂ ਲਈ Azure AI Search ਸੇਵਾ ਅਤੇ ਇੰਡੈਕਸ ਕੌਂਫਿਗਰ ਕਰਦੀ ਹੈ। ਮੌਜੂਦਾ ਉਤਪਾਦ ਦਾ ਨਾਮ **Foundry IQ (Azure AI Search)** ਹੈ। ਕਿਸੇ ਇੰਡੈਕਸ ਨੂੰ ਪ੍ਰਬੰਧਿਤ Foundry ਏਜੰਟ ਟੂਲ ਵਜੋਂ ਕਨੈਕਟ ਕਰਨਾ ਇੱਕ ਵੱਖਰਾ ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਹੈ; [Foundry IQ ਟੂਲ ਗਾਈਡ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search) ਵੇਖੋ।

## ਪੂਰਵ-ਲੋੜਾਂ

ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡੇ ਕੋਲ ਇਹ ਚੀਜ਼ਾਂ ਹਨ:

- ਇੱਕ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ। ਜੇ ਤੁਹਾਡੇ ਕੋਲ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਨਹੀਂ ਹੈ, ਤਾਂ ਤੁਸੀਂ [Azure ਮੁਫ਼ਤ ਖਾਤਾ](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691) 'ਤੇ ਇੱਕ ਮੁਫ਼ਤ ਖਾਤਾ ਬਣਾ ਸਕਦੇ ਹੋ।

## ਕਦਮ 1: Azure ਸਟੋਰੇਜ ਖਾਤਾ ਬਣਾਓ

1. ਨਵਾਂ Azure ਸਟੋਰੇਜ ਖਾਤਾ ਬਣਾਉਣ ਲਈ, ਇਸ ਹਦਾਇਤ ਦੀ ਪਾਲਣਾ ਕਰੋ: [Azure ਸਟੋਰੇਜ ਖਾਤਾ ਬਣਾਓ](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)।
   **ਨੋਟ**: ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਸਟੋਰੇਜ ਖਾਤੇ ਦੀ ਕਿਸਮ Standard General Purpose V2 ਹੈ।

## ਕਦਮ 2: Foundry IQ (Azure AI Search) ਸੇਵਾ ਬਣਾਓ

1. [Azure ਪੋਰਟਲ](https://portal.azure.com/?wt.mc_id=studentamb_258691) ਵਿੱਚ ਸਾਈਨ ਇਨ ਕਰੋ।
2. ਖੱਬੇ ਪਾਸੇ ਵਾਲੇ ਨੈਵੀਗੇਸ਼ਨ ਪੈਨ ਵਿੱਚ, **ਇੱਕ ਸਰੋਤ ਬਣਾਓ** 'ਤੇ ਕਲਿੱਕ ਕਰੋ।
3. ਖੋਜ ਬਾਕਸ ਵਿੱਚ "Azure AI Search" ਲਿਖੋ ਅਤੇ ਨਤੀਜਿਆਂ ਦੀ ਸੂਚੀ ਵਿੱਚੋਂ **Azure AI Search** ਚੁਣੋ।
4. **ਬਣਾਓ** ਬਟਨ 'ਤੇ ਕਲਿੱਕ ਕਰੋ।
5. **ਮੂਲ ਜਾਣਕਾਰੀ** ਟੈਬ ਵਿੱਚ, ਇਹ ਜਾਣਕਾਰੀ ਦਿਓ:
   - **ਸਬਸਕ੍ਰਿਪਸ਼ਨ**: ਆਪਣੀ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਚੁਣੋ।
   - **ਸਰੋਤ ਸਮੂਹ**: ਨਵਾਂ ਸਰੋਤ ਸਮੂਹ ਬਣਾਓ ਜਾਂ ਮੌਜੂਦਾ ਸਮੂਹ ਚੁਣੋ।
   - **ਸਰੋਤ ਦਾ ਨਾਮ**: ਆਪਣੀ ਖੋਜ ਸੇਵਾ ਲਈ ਇੱਕ ਵਿਲੱਖਣ ਨਾਮ ਦਿਓ।
   - **ਖੇਤਰ**: ਆਪਣੇ ਵਰਤੋਂਕਾਰਾਂ ਦੇ ਸਭ ਤੋਂ ਨੇੜੇ ਵਾਲਾ ਖੇਤਰ ਚੁਣੋ।
   - **ਕੀਮਤ ਪੱਧਰ**: ਆਪਣੀਆਂ ਲੋੜਾਂ ਮੁਤਾਬਕ ਕੀਮਤ ਪੱਧਰ ਚੁਣੋ। ਜਾਂਚ ਲਈ ਤੁਸੀਂ ਮੁਫ਼ਤ ਪੱਧਰ ਨਾਲ ਸ਼ੁਰੂ ਕਰ ਸਕਦੇ ਹੋ।
6. **ਸਮੀਖਿਆ ਕਰੋ + ਬਣਾਓ** 'ਤੇ ਕਲਿੱਕ ਕਰੋ।
7. ਸੈਟਿੰਗਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਖੋਜ ਸੇਵਾ ਬਣਾਉਣ ਲਈ **ਬਣਾਓ** 'ਤੇ ਕਲਿੱਕ ਕਰੋ।

## ਕਦਮ 3: Foundry IQ (Azure AI Search) ਨਾਲ ਸ਼ੁਰੂਆਤ ਕਰੋ

1. ਡਿਪਲੌਇਮੈਂਟ ਪੂਰਾ ਹੋਣ ਤੋਂ ਬਾਅਦ, Azure ਪੋਰਟਲ ਵਿੱਚ ਆਪਣੀ ਖੋਜ ਸੇਵਾ 'ਤੇ ਜਾਓ।
2. ਖੋਜ ਸੇਵਾ ਦੇ ਝਲਕ ਪੈਨ ਵਿੱਚ, URL ਕਾਪੀ ਕਰੋ। ਇਹ `https://<service-name>.search.windows.net` ਵਰਗਾ ਦਿਖਣਾ ਚਾਹੀਦਾ ਹੈ।
3. **(ਸਿਫ਼ਾਰਸ਼ੀ)** ਹੇਠਾਂ ਦਿੱਤੇ ਕਦਮ 4 ਵਿੱਚ ਦਿਖਾਏ ਅਨੁਸਾਰ Microsoft Entra ID (RBAC) ਨਾਲ ਬਿਨਾਂ ਕੁੰਜੀ ਵਾਲੀ ਪਹੁੰਚ ਚਾਲੂ ਕਰੋ — ਕਿਸੇ ਕੁੰਜੀ ਦੀ ਲੋੜ ਨਹੀਂ। ਇਸ ਗਾਈਡ ਦੇ ਨਮੂਨੇ ਇੰਡੈਕਸ ਬਣਾਉਂਦੇ/ਅੱਪਡੇਟ ਕਰਦੇ ਹਨ ਅਤੇ ਦਸਤਾਵੇਜ਼ ਅੱਪਲੋਡ ਕਰਦੇ ਹਨ, ਜਿਸ ਲਈ **Search Service Contributor** ਅਤੇ **Search Index Data Contributor** ਭੂਮਿਕਾਵਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ (ਜਾਂ, ਕੁੰਜੀ-ਅਧਾਰਿਤ ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ, **primary admin key** ਦੀ — query key ਦੀ ਨਹੀਂ)। ਜੇ ਤੁਸੀਂ RBAC ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰ ਸਕਦੇ, ਤਾਂ ਹੀ **Settings > Keys** ਪੈਨ ਖੋਲ੍ਹੋ ਅਤੇ **primary admin key** ਕਾਪੀ ਕਰੋ।
4. ਇੰਡੈਕਸ ਬਣਾਉਣ, ਡਾਟਾ ਅੱਪਲੋਡ ਕਰਨ ਅਤੇ ਖੋਜ ਕਰਨ ਲਈ [ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ ਗਾਈਡ](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) ਪੰਨੇ ਦੇ ਕਦਮਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ।

## ਕਦਮ 4: Azure AI Search ਟੂਲ ਵਰਤੋ

Azure AI Search ਤੁਹਾਡੀ ਖੋਜ ਸਮਰੱਥਾ ਵਧਾਉਣ ਲਈ ਵੱਖ-ਵੱਖ ਟੂਲਾਂ ਨਾਲ ਇੰਟੀਗ੍ਰੇਟ ਹੁੰਦੀ ਹੈ। ਤੁਸੀਂ ਉੱਨਤ ਕੌਂਫਿਗਰੇਸ਼ਨਾਂ ਅਤੇ ਕਾਰਵਾਈਆਂ ਲਈ Azure CLI, Python SDK, .NET SDK ਅਤੇ ਹੋਰ ਟੂਲ ਵਰਤ ਸਕਦੇ ਹੋ।

### Azure CLI ਦੀ ਵਰਤੋਂ

1. [Azure CLI ਇੰਸਟਾਲ ਕਰੋ](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691) 'ਤੇ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰਕੇ Azure CLI ਇੰਸਟਾਲ ਕਰੋ।
2. ਇਸ ਕਮਾਂਡ ਦੀ ਵਰਤੋਂ ਕਰਕੇ Azure CLI ਵਿੱਚ ਸਾਈਨ ਇਨ ਕਰੋ:

   ```bash
   az login
   ```
3. **(ਸਿਫ਼ਾਰਸ਼ੀ) Microsoft Entra ID (RBAC) ਨਾਲ ਬਿਨਾਂ ਕੁੰਜੀ ਵਾਲੀ ਪਹੁੰਚ ਚਾਲੂ ਕਰੋ:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC ਚਾਲੂ ਹੋਣ 'ਤੇ, ਹੇਠਾਂ ਦਿੱਤੇ Python ਅਤੇ .NET SDK ਨਮੂਨੇ `DefaultAzureCredential` ਨਾਲ ਪ੍ਰਮਾਣਿਤ ਹੁੰਦੇ ਹਨ, ਜੋ ਸਥਾਨਕ ਵਿਕਾਸ ਦੌਰਾਨ ਤੁਹਾਡੇ `az login` ਸੈਸ਼ਨ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ — ਐਡਮਿਨ ਕੁੰਜੀ ਦੀ ਲੋੜ ਨਹੀਂ। [ਭੂਮਿਕਾਵਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ Azure AI Search ਨਾਲ ਕਨੈਕਟ ਕਰੋ](https://learn.microsoft.com/azure/search/search-security-rbac) ਵੇਖੋ।

4. **(ਵਿਕਲਪਕ ਤਰੀਕਾ) ਕੁੰਜੀ-ਅਧਾਰਿਤ ਪ੍ਰਮਾਣੀਕਰਨ** — ਸਿਰਫ਼ ਉਦੋਂ, ਜਦੋਂ ਤੁਸੀਂ RBAC ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰ ਸਕਦੇ; ਐਡਮਿਨ ਕੁੰਜੀ ਵੀ ਸਟੋਰ ਕਰੋ:

#### Azure AI Search ਇੰਸਟੈਂਸ ਲਈ ਐਂਡਪੌਇੰਟ ਅਤੇ API ਕੁੰਜੀ ਦੋਵੇਂ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਵਿੱਚ ਸਟੋਰ ਕਰੋ।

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

1. .NET 10 SDK ਨਾਲ, ਇੰਡੈਕਸ ਬਣਾਉਣ ਅਤੇ ਦਸਤਾਵੇਜ਼ ਅੱਪਲੋਡ ਕਰਨ ਲਈ ਹੇਠਾਂ ਦਿੱਤੀ ਕਮਾਂਡ ਚਲਾਓ:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET ਨਮੂਨਾ `DefaultAzureCredential` ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ, ਜੋ ਸਥਾਨਕ ਵਿਕਾਸ ਦੌਰਾਨ `az login` ਤੋਂ ਤੁਹਾਡੇ Azure CLI ਸਾਈਨ-ਇਨ ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦਾ ਹੈ।

ਪਿੰਨ ਕੀਤੇ ਪੈਕੇਜਾਂ, ਇੰਡੈਕਸ ਸਕੀਮਾ, ਦਸਤਾਵੇਜ਼ ਅੱਪਲੋਡ ਅਤੇ ਵਿਕਲਪਕ ਕੁੰਜੀ-ਅਧਾਰਿਤ ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) ਵੇਖੋ।

ਹੋਰ ਵਿਸਤ੍ਰਿਤ ਜਾਣਕਾਰੀ ਲਈ, ਹੇਠਾਂ ਦਿੱਤੇ ਦਸਤਾਵੇਜ਼ ਵੇਖੋ:

- [Foundry IQ (Azure AI Search) ਸੇਵਾ ਬਣਾਓ](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search) ਨਾਲ ਸ਼ੁਰੂਆਤ ਕਰੋ](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [ਏਜੰਟਾਂ ਲਈ Foundry IQ (Azure AI Search) ਟੂਲ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## ਨਤੀਜਾ

ਤੁਸੀਂ Azure ਪੋਰਟਲ ਅਤੇ ਇੰਟੀਗ੍ਰੇਟ ਕੀਤੇ ਟੂਲਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ Azure AI Search ਸਫਲਤਾਪੂਰਵਕ ਸੈੱਟ ਅੱਪ ਕਰ ਲਿਆ ਹੈ। ਹੁਣ ਤੁਸੀਂ ਆਪਣੇ ਖੋਜ ਹੱਲਾਂ ਨੂੰ ਬਿਹਤਰ ਬਣਾਉਣ ਲਈ Azure AI Search ਦੀਆਂ ਹੋਰ ਉੱਨਤ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਸਮਰੱਥਾਵਾਂ ਦੀ ਪੜਚੋਲ ਕਰ ਸਕਦੇ ਹੋ।

ਹੋਰ ਮਦਦ ਲਈ, [Foundry IQ (Azure AI Search) ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/search/) ਵੇਖੋ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->