# Foundry IQ (Azure AI Search) セットアップガイド

このガイドでは、コースの直接検索の例で使用する Azure AI Search サービスとインデックスを構成します。現在の製品名は **Foundry IQ (Azure AI Search)** です。インデックスをマネージド Foundry エージェントツールとして接続する方法は別の統合です。[Foundry IQ ツールガイド](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)を参照してください。

## 前提条件

始める前に、次のものがあることを確認してください。

- Azure サブスクリプション。Azure サブスクリプションをお持ちでない場合は、[Azure 無料アカウント](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691)で無料アカウントを作成できます。

## 手順 1: Azure Storage アカウントを作成する

1. [Azure ストレージ アカウントを作成する](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)の手順に従って、新しい Azure Storage アカウントを作成します。
   <strong>注</strong>: Storage アカウントの種類が Standard General Purpose V2 であることを確認してください。

## 手順 2: Foundry IQ (Azure AI Search) サービスを作成する

1. [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691)にサインインします。
2. 左側のナビゲーション ウィンドウで、<strong>リソースの作成</strong>をクリックします。
3. 検索ボックスに「Azure AI Search」と入力し、検索結果の一覧から **Azure AI Search** を選択します。
4. <strong>作成</strong>ボタンをクリックします。
5. <strong>基本</strong>タブで、次の情報を入力します。
   - <strong>サブスクリプション</strong>: Azure サブスクリプションを選択します。
   - **リソース グループ**: 新しいリソース グループを作成するか、既存のものを選択します。
   - <strong>リソース名</strong>: 検索サービスの一意の名前を入力します。
   - <strong>リージョン</strong>: ユーザーに最も近いリージョンを選択します。
   - <strong>価格レベル</strong>: 要件に合った価格レベルを選択します。テストには無料レベルから始めることができます。
6. <strong>確認と作成</strong>をクリックします。
7. 設定を確認し、<strong>作成</strong>をクリックして検索サービスを作成します。

## 手順 3: Foundry IQ (Azure AI Search) を使い始める

1. デプロイが完了したら、Azure portal で検索サービスに移動します。
2. 検索サービスの概要ウィンドウで、URL をコピーします。次のような形式です: `https://<service-name>.search.windows.net`。
3. **(推奨)** 以下の手順 4 に示すように、Microsoft Entra ID (RBAC) を使用したキーなしアクセスを有効にします — キーは不要です。このガイドのサンプルでは、インデックスの作成/更新とドキュメントのアップロードを行うため、**Search Service Contributor** および **Search Index Data Contributor** ロール（またはキー ベース認証の場合は、クエリ キーではなく **primary admin key**）が必要です。RBAC を使用できない場合に限り、**設定 > キー** ウィンドウを開き、**primary admin key** をコピーします。
4. [クイックスタート ガイド](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new)の手順に従って、インデックスを作成し、データをアップロードして、検索を実行します。

## 手順 4: Azure AI Search ツールを使用する

Azure AI Search はさまざまなツールと統合して、検索機能を強化できます。高度な構成や操作には、Azure CLI、Python SDK、.NET SDK などのツールを使用できます。

### Azure CLI の使用

1. [Azure CLI のインストール](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691)の手順に従って、Azure CLI をインストールします。
2. 次のコマンドを使用して Azure CLI にサインインします:

   ```bash
   az login
   ```
3. **(推奨) Microsoft Entra ID (RBAC) を使用したキーなしアクセスを有効にする:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC を有効にすると、以下の Python および .NET SDK サンプルは `DefaultAzureCredential` で認証します。ローカル開発中は `az login` セッションが使用されるため、管理者キーは不要です。[ロールを使用して Azure AI Search に接続する](https://learn.microsoft.com/azure/search/search-security-rbac)を参照してください。

4. **(代替手段) キー ベース認証** — RBAC を使用できない場合に限り、管理者キーも保存します:

#### Azure AI Search インスタンスのエンドポイントと API キーの両方を環境変数に保存する。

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

### Python SDK の使用

1. Azure Cognitive Search クライアント ライブラリと Azure Identity for Python をインストールします:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. 次の Python コードを使用して、インデックスを作成し、ドキュメントをアップロードします:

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

### .NET SDK の使用

1. .NET 10 SDK で次のコマンドを実行して、インデックスを作成し、ドキュメントをアップロードします:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET サンプルでは `DefaultAzureCredential` を使用します。ローカル開発中は、`az login` から Azure CLI のサインインを使用できます。

2. 固定されたパッケージ、インデックス スキーマ、ドキュメントのアップロード、およびオプションのキー ベース認証については、[AzureSearch.cs](../../../00-course-setup/AzureSearch.cs)を参照してください。

詳細については、次のドキュメントを参照してください:

- [Foundry IQ (Azure AI Search) サービスを作成する](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search) を使い始める](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [エージェント向け Foundry IQ (Azure AI Search) ツール](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## まとめ

Azure portal と統合ツールを使用して Azure AI Search を正常にセットアップしました。検索ソリューションを強化するために、Azure AI Search のより高度な機能や性能をさらに活用できます。

さらにサポートが必要な場合は、[Foundry IQ (Azure AI Search) のドキュメント](https://learn.microsoft.com/azure/search/)をご覧ください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->