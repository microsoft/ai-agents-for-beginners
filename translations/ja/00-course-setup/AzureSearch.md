# Foundry IQ (Azure AI Search) セットアップガイド

このガイドでは、コースの直接検索の例で使用する Azure AI Search サービスとインデックスを構成します。現在の製品名は **Foundry IQ (Azure AI Search)**. インデックスを管理対象の Foundry エージェント ツールとして接続する方法は別の統合です。詳しくは、 [Foundry IQ ツールガイド](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## 前提条件

始める前に、以下を用意してください。

- Azure サブスクリプション。お持ちでない場合は、こちらから無料アカウントを作成できます。 [Azure 無料アカウント](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## 手順 1: Azure Storage アカウントを作成する

1. 以下の手順に従って、 [Azure Storage アカウントを作成する](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)と、新しい Azure Storage アカウントを作成できます。
   <strong>注</strong>: Storage アカウントの種類が Standard General Purpose V2 であることを確認してください。

## 手順 2: Foundry IQ を作成する (Azure AI Search) サービス

1. にサインインします。 [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. 左側のナビゲーション ウィンドウで、 <strong>リソースの作成</strong>.
3. 検索ボックスに「Azure AI Search」と入力し、 **Azure AI Search** を検索結果から選択します。
4. をクリックして <strong>作成</strong> ボタンをクリックします。
5. の <strong>基本</strong> タブで、以下の情報を入力します。
   - <strong>サブスクリプション</strong>: Azure サブスクリプションを選択します。
   - **リソース グループ**: 新しいリソース グループを作成するか、既存のものを選択します。
   - <strong>リソース名</strong>: 検索サービスの一意の名前を入力します。
   - <strong>リージョン</strong>: ユーザーに最も近いリージョンを選択します。
   - <strong>価格レベル</strong>: 要件に合った価格レベルを選択します。テストには Free レベルから始めることができます。
6. をクリックして <strong>確認と作成</strong>.
7. 設定を確認し、 <strong>作成</strong> をクリックして検索サービスを作成します。

## 手順 3: Foundry IQ を使い始める (Azure AI Search)

1. デプロイが完了したら、Azure portal で検索サービスに移動します。
2. 検索サービスの概要ウィンドウで URL をコピーします。形式は次のようになります。 `https://<service-name>.search.windows.net`.
3. **(推奨)** Microsoft Entra ID を使用したキー不要のアクセスを有効にする (RBAC) を有効にします（以下の手順 4 を参照）。キーは不要です。このガイドのサンプルでは、/インデックスを更新してドキュメントをアップロードします。これには、 **Search Service Contributor** と **Search Index Data Contributor** ロールが必要です。 (キー ベースの認証を使う場合は、 <strong>プライマリ管理者キー</strong> を使用します。クエリ キーではありません)。RBAC を使用できない場合に限り、 **設定 > キー** ウィンドウを開いて、 <strong>プライマリ管理者キー</strong>.
4. 次の手順に従って [クイックスタート ガイド](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) のページでインデックスを作成し、データをアップロードして検索を実行します。

## 手順 4: Azure AI Search ツールを使用する

Azure AI Search はさまざまなツールと統合でき、検索機能を強化できます。高度な構成や操作には、Azure CLI、Python SDK、.NET SDK などのツールを使用できます。

### Azure CLI の使用

1. 次の手順に従って Azure CLI をインストールします。 [Azure CLI のインストール](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. 次のコマンドを使用して Azure CLI にサインインします。

   ```bash
   az login
   ```
3. **(推奨) Microsoft Entra ID を使用したキー不要のアクセスを有効にする (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC を有効にすると、以下の Python および .NET SDK サンプルは、 `DefaultAzureCredential`を使用して認証します。これは、 `az login` を使用するため、ローカル開発時に管理者キーは必要ありません。詳しくは、 [ロールを使用して Azure AI Search に接続する](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(代替手段) キー ベースの認証** — RBAC を使用できない場合に限り、管理者キーも保存します。

#### Azure AI Search インスタンスのエンドポイントと API キーの両方を環境変数に保存します。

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

1. Azure Cognitive Search クライアント ライブラリと Azure Identity for Python をインストールします。

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. 次の Python コードを使用してインデックスを作成し、ドキュメントをアップロードします。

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

1. .NET 10 SDK で、次のコマンドを実行してインデックスを作成し、ドキュメントをアップロードします。

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET サンプルでは `DefaultAzureCredential`を使用します。ローカル開発時には、 `az login` からの Azure CLI サインインを使用できます。

2. 詳しくは、 [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) を参照してください。固定されたパッケージ、インデックス スキーマ、ドキュメントのアップロード、および任意のキー ベース認証について説明しています。

詳しい情報については、以下のドキュメントを参照してください。

- [Foundry IQ を作成する (Azure AI Search) サービス](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ を使い始める (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) エージェント向けツール](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## まとめ

Azure portal と統合ツールを使用して、Azure AI Search を正常にセットアップできました。Azure AI Search の高度な機能をさらに確認し、検索ソリューションを強化できるようになりました。

さらにサポートが必要な場合は、 [Foundry IQ (Azure AI Search) ドキュメント](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->