# Foundry IQ (Azure AI Search) 設定指南

本指南會設定 Azure AI Search 服務和索引，以供課程中的直接搜尋範例使用。目前的產品名稱是 **Foundry IQ (Azure AI Search)**. 將索引連線為受管理的 Foundry 代理程式工具屬於另一種整合方式；請參閱 [Foundry IQ 工具指南](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## 先決條件

開始之前，請確保您具備以下項目：

- Azure 訂用帳戶。如果您沒有 Azure 訂用帳戶，可以在此建立免費帳戶： [Azure 免費帳戶](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## 步驟 1：建立 Azure 儲存體帳戶

1. 按照此指示， [建立 Azure 儲存體帳戶](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)以建立新的 Azure 儲存體帳戶。
   <strong>注意</strong>: 請確保儲存體帳戶類型為 Standard General Purpose V2。

## 步驟 2：建立 Foundry IQ (Azure AI Search) 服務

1. 登入 [Azure 入口網站](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. 在左側導覽窗格中，按一下 <strong>建立資源</strong>.
3. 在搜尋方塊中輸入「Azure AI Search」，然後從搜尋結果清單中選取 **Azure AI Search** 。
4. 按一下 <strong>建立</strong> 按鈕。
5. 在 <strong>基本資料</strong> 索引標籤中，提供以下資訊：
   - <strong>訂用帳戶</strong>: 選取您的 Azure 訂用帳戶。
   - <strong>資源群組</strong>: 建立新的資源群組，或選取現有的資源群組。
   - <strong>資源名稱</strong>: 輸入搜尋服務的唯一名稱。
   - <strong>區域</strong>: 選取最接近使用者的區域。
   - <strong>定價層</strong>: 選擇符合您需求的定價層。您可以先使用免費層進行測試。
6. 按一下 **檢閱 + 建立**.
7. 檢閱設定，然後按一下 <strong>建立</strong> 以建立搜尋服務。

## 步驟 3：開始使用 Foundry IQ (Azure AI Search)

1. 部署完成後，請在 Azure 入口網站中前往您的搜尋服務。
2. 在搜尋服務概觀窗格中，複製 URL。其格式應如下 `https://<service-name>.search.windows.net`.
3. **(建議)** 使用 Microsoft Entra ID 啟用無金鑰存取 (RBAC) （如以下步驟 4 所示）— 無需金鑰。本指南中的範例會建立、/更新索引並上載文件，這需要具備 **Search Service Contributor** 和 **Search Index Data Contributor** 角色 (；如果使用以金鑰為基礎的驗證，則需要 <strong>主要管理員金鑰</strong> — 而非查詢金鑰)。只有在無法使用 RBAC 時，才開啟 **設定 > 金鑰** 窗格並複製 <strong>主要管理員金鑰</strong>.
4. 按照 [快速入門指南](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) 頁面中的步驟建立索引、上載資料並執行搜尋。

## 步驟 4：使用 Azure AI Search 工具

Azure AI Search 可與各種工具整合，以提升搜尋功能。您可以使用 Azure CLI、Python SDK、.NET SDK 及其他工具進行進階設定和操作。

### 使用 Azure CLI

1. 按照以下指示安裝 Azure CLI： [安裝 Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. 使用以下命令登入 Azure CLI：

   ```bash
   az login
   ```
3. **(建議) 使用 Microsoft Entra ID 啟用無金鑰存取 (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    啟用 RBAC 後，以下的 Python 和 .NET SDK 範例會使用 `DefaultAzureCredential`進行驗證；它會在本機開發期間使用您的 `az login` 工作階段 — 無需管理員金鑰。請參閱 [使用角色連線至 Azure AI Search](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(備用方案) 以金鑰為基礎的驗證** — 只有在無法使用 RBAC 時，才同時儲存管理員金鑰：

#### 將 Azure AI Search 執行個體的端點和 API 金鑰儲存為環境變數。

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

### 使用 Python SDK

1. 安裝適用於 Python 的 Azure Cognitive Search 用戶端程式庫和 Azure Identity：

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. 使用以下 Python 程式碼建立索引並上載文件：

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

### 使用 .NET SDK

1. 使用 .NET 10 SDK，執行以下命令以建立索引並上載文件：

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET 範例使用 `DefaultAzureCredential`，它可以在本機開發期間使用您透過 Azure CLI 登入所取得的 `az login` 。

2. 請參閱 [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) 以了解固定版本的套件、索引結構描述、文件上載，以及選用的以金鑰為基礎的驗證。

如需更詳細的資訊，請參閱以下文件：

- [建立 Foundry IQ (Azure AI Search) 服務](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [開始使用 Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) 代理程式工具](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## 結論

您已成功使用 Azure 入口網站設定 Azure AI Search，並整合相關工具。現在，您可以探索 Azure AI Search 的更多進階功能和能力，以提升您的搜尋方案。

如需進一步協助，請瀏覽 [Foundry IQ (Azure AI Search) 文件](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->