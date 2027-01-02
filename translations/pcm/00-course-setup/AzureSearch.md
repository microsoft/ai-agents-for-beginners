# Foundry IQ (Azure AI Search) Setup Guide

Dis guide dey set up one Azure AI Search service and index for di course examples wey dey search directly. Di current product name na **Foundry IQ (Azure AI Search)**. To connect one index as managed Foundry agent tool na separate integration; see di [Foundry IQ tool guide](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Wetin You Need Before You Start

Before you start, make sure say you get dis things:

- One Azure subscription. If you no get Azure subscription, you fit create free account for [Azure Free Account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Step 1: Create Azure Storage Account

1. Follow dis instruction, [Create Azure storage account](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), to create new Azure Storage Account.
   **NOTE**: Make sure say di Storage Account type na Standard General Purpose V2.

## Step 2: Create Foundry IQ (Azure AI Search) service

1. Sign in to di [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. For di navigation pane for left side, click **Create a resource**.
3. For di search box, type "Azure AI Search" and choose **Azure AI Search** from di list of results.
4. Click di **Create** button.
5. For di **Basics** tab, enter dis information:
   - **Subscription**: Choose your Azure subscription.
   - **Resource group**: Create new resource group or choose one wey dey already.
   - **Resource name**: Enter unique name for your search service.
   - **Region**: Choose di region wey dey closest to your users.
   - **Pricing tier**: Choose pricing tier wey fit your needs. You fit start with Free tier to test am.
6. Click **Review + create**.
7. Check di settings and click **Create** to create di search service.

## Step 3: Get Started with Foundry IQ (Azure AI Search)

1. After deployment don finish, go your search service for Azure portal.
2. For di search service overview pane, copy di URL. E suppose look like `https://<service-name>.search.windows.net`.
3. **(Recommended)** Turn on keyless access with Microsoft Entra ID (RBAC) as dem show for Step 4 below — you no need key. Di samples for dis guide dey create/update indexes and upload documents, wey need di **Search Service Contributor** and **Search Index Data Contributor** roles (or, if you dey use key-based auth, di **primary admin key** — no be di query key). Na only if you no fit use RBAC, open di **Settings > Keys** pane and copy di **primary admin key**.
4. Follow di steps for di [Quickstart guide](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) page to create index, upload data, and do search.

## Step 4: Use Azure AI Search Tools

Azure AI Search dey work with different tools to improve wetin your search fit do. You fit use Azure CLI, Python SDK, .NET SDK and other tools for advanced settings and operations.

### Use Azure CLI

1. Install Azure CLI by following di instructions for [Install Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Sign in to Azure CLI with dis command:

   ```bash
   az login
   ```
3. **(Recommended) Turn on keyless access with Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    When RBAC dey enabled, di Python and .NET SDK samples wey dey below dey authenticate with `DefaultAzureCredential`, wey dey use your `az login` session during local development — no admin key needed. See [Connect to Azure AI Search using roles](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Fallback) Key-based auth** — only if you no fit use RBAC, store di admin key too:

#### Store both endpoint and API key for Azure AI Search instance inside environment variables.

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

### Use Python SDK

1. Install Azure Cognitive Search client library and Azure Identity for Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Use dis Python code to create index and upload documents:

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

### Use .NET SDK

1. With .NET 10 SDK, run dis command to create index and upload documents:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Di .NET sample dey use `DefaultAzureCredential`, wey fit use your Azure CLI sign-in from `az login` during local development.

2. See [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) for di fixed packages, index schema, document upload, and optional key-based authentication.

For more detailed information, refer to dis documentation:

- [Create Foundry IQ (Azure AI Search) service](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Get started with Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) tool for agents](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Conclusion

You don successfully set up Azure AI Search with Azure portal and connect am with tools. You fit now explore more advanced features and wetin Azure AI Search fit do to improve your search solutions.

If you need more help, visit di [Foundry IQ (Azure AI Search) documentation](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->