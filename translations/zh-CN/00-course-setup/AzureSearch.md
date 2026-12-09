# Foundry IQ (Azure AI Search) 设置指南

本指南将为课程中的直接搜索示例配置 Azure AI Search 服务和索引。当前产品名称为 **Foundry IQ (Azure AI Search)**。将索引连接为托管 Foundry 代理工具属于单独的集成；请参阅 [Foundry IQ 工具指南](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)。

## 先决条件

开始之前，请确保具备以下条件：

- Azure 订阅。如果你没有 Azure 订阅，可以在 [Azure 免费帐户](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691)创建一个免费帐户。

## 步骤 1：创建 Azure 存储帐户

1. 按照此说明 [创建 Azure 存储帐户](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)，创建一个新的 Azure 存储帐户。
   <strong>注意</strong>：确保存储帐户类型为 Standard General Purpose V2。

## 步骤 2：创建 Foundry IQ (Azure AI Search) 服务

1. 登录 [Azure 门户](https://portal.azure.com/?wt.mc_id=studentamb_258691)。
2. 在左侧导航窗格中，单击 <strong>创建资源</strong>。
3. 在搜索框中输入“Azure AI Search”，然后从结果列表中选择 **Azure AI Search**。
4. 单击 <strong>创建</strong> 按钮。
5. 在 <strong>基本信息</strong> 选项卡中，提供以下信息：
   - <strong>订阅</strong>：选择你的 Azure 订阅。
   - <strong>资源组</strong>：创建新的资源组或选择现有资源组。
   - <strong>资源名称</strong>：为你的搜索服务输入一个唯一名称。
   - <strong>区域</strong>：选择离用户最近的区域。
   - <strong>定价层</strong>：选择符合你需求的定价层。你可以先使用免费层进行测试。
6. 单击 **查看 + 创建**。
7. 检查设置，然后单击 <strong>创建</strong> 以创建搜索服务。

## 步骤 3：开始使用 Foundry IQ (Azure AI Search)

1. 部署完成后，在 Azure 门户中导航到你的搜索服务。
2. 在搜索服务概述窗格中，复制 URL。其格式应类似于 `https://<service-name>.search.windows.net`。
3. **（推荐）** 按照下方步骤 4 所示，使用 Microsoft Entra ID (RBAC) 启用无密钥访问——无需密钥。本指南中的示例会创建/更新索引并上传文档，因此需要 **Search Service Contributor** 和 **Search Index Data Contributor** 角色（或者，对于基于密钥的身份验证，需要 **primary admin key**，而不是查询密钥）。只有在无法使用 RBAC 时，才打开 **设置 > 密钥** 窗格并复制 **primary admin key**。
4. 按照[快速入门指南](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new)页面中的步骤创建索引、上传数据并执行搜索。

## 步骤 4：使用 Azure AI Search 工具

Azure AI Search 可与各种工具集成，以增强搜索功能。你可以使用 Azure CLI、Python SDK、.NET SDK 及其他工具进行高级配置和操作。

### 使用 Azure CLI

1. 按照 [安装 Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691) 中的说明安装 Azure CLI。
2. 使用以下命令登录 Azure CLI：

   ```bash
   az login
   ```
3. **（推荐）使用 Microsoft Entra ID (RBAC) 启用无密钥访问：**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    启用 RBAC 后，下面的 Python 和 .NET SDK 示例将使用 `DefaultAzureCredential` 进行身份验证；在本地开发期间，它会使用你的 `az login` 会话——无需管理员密钥。请参阅[使用角色连接到 Azure AI Search](https://learn.microsoft.com/azure/search/search-security-rbac)。

4. **（备用方案）基于密钥的身份验证**——仅当你无法使用 RBAC 时，才同时存储管理员密钥：

#### 将 Azure AI Search 实例的终结点和 API 密钥都存储为环境变量。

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

1. 安装 Azure Cognitive Search 客户端库和适用于 Python 的 Azure Identity：

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. 使用以下 Python 代码创建索引并上传文档：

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

1. 使用 .NET 10 SDK，运行以下命令创建索引并上传文档：

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET 示例使用 `DefaultAzureCredential`，在本地开发期间可以通过 `az login` 使用你的 Azure CLI 登录信息。

2. 请参阅 [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs)，了解固定版本的软件包、索引架构、文档上传以及可选的基于密钥的身份验证。

如需了解更多详细信息，请参阅以下文档：

- [创建 Foundry IQ (Azure AI Search) 服务](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [开始使用 Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [面向代理的 Foundry IQ (Azure AI Search) 工具](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## 结论

你已成功使用 Azure 门户设置 Azure AI Search 并集成相关工具。现在，你可以探索 Azure AI Search 更高级的功能和特性，以增强搜索解决方案。

如需进一步帮助，请访问 [Foundry IQ (Azure AI Search) 文档](https://learn.microsoft.com/azure/search/)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->