# コースのセットアップ

## はじめに

このレッスンでは、このコースのコードサンプルを実行する方法を説明します。

## 他の受講者とつながり、サポートを受ける

リポジトリをクローンする前に、 [AI Agents For Beginners Discord チャンネル](https://aka.ms/ai-agents/discord) に参加して、セットアップに関するサポートやコースについての質問をしたり、他の受講者と交流したりしましょう。

## このリポジトリをクローンまたはフォークする

まず、GitHub リポジトリをクローンまたはフォークしてください。これにより、コースの教材をご自身のバージョンとして用意でき、コードを実行、テスト、変更できます!

リンクをクリックして <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">リポジトリをフォーク</a>

すると、次のリンクからこのコースをご自身のフォークとして利用できるようになります:

![フォークしたリポジトリ](../../../translated_images/ja/forked-repo.33f27ca1901baa6a.webp)

### 浅いクローン (ワークショップにおすすめ / Codespaces)

  >リポジトリ全体はサイズが大きく (~3 GB) 履歴とすべてのファイルをダウンロードすると、その容量になります。ワークショップに参加するだけの場合や、いくつかのレッスンフォルダーだけが必要な場合は、浅いクローン (またはスパースクローン) を使うとダウンロード量を大幅に減らせます。

#### 手早く浅いクローン — 履歴を最小限にして、すべてのファイルを取得

以下のコマンドの `<your-username>` を、ご自身のフォークの URL (または upstream の URL（こちらを使いたい場合）).

最新のコミット履歴だけをクローンするには (ダウンロード容量が小さい):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

特定のブランチをクローンするには:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### 部分 (スパース) クローン — blob を最小限にし、選択したフォルダーだけを取得

部分クローンと sparse-checkout を使用します (Git 2.25 以降が必要です。部分クローンに対応した新しい Git の使用をおすすめします):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

リポジトリのフォルダーに移動します:

```bash
cd ai-agents-for-beginners
```

次に、必要なフォルダーを指定します (以下の例では2つのフォルダーを指定しています):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

クローンしてファイルを確認した後、ファイルだけが必要で空き容量を増やしたい場合 (Git の履歴は不要)は、リポジトリのメタデータを削除してください (💀取り消せません — Git の機能がすべて失われます):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces を使う (ローカルへの大容量ダウンロードを避けるのにおすすめ)

- このリポジトリ用の新しい Codespace を、 [GitHub UI](https://github.com/codespaces).  

- 新しく作成した Codespace のターミナルで、上記の浅いクローンまたは/スパースクローンのコマンドを実行し、必要なレッスンフォルダーだけを Codespace のワークスペースに取り込みます。
- 任意: Codespaces 内でクローンした後、.git を削除してさらに空き容量を確保できます (削除コマンドは上記を参照).
- 注: リポジトリを直接 Codespaces で開きたい場合は (追加のクローンを作成せずに)Codespaces が開発コンテナー環境を構築するため、必要以上のリソースが割り当てられる場合があることに注意してください。

#### ヒント

- 編集してコミットする場合は、クローン URL を必ずご自身のフォークの URL に置き換えてください。/してください。
- 後から履歴やファイルがさらに必要になった場合は、それらを取得するか、sparse-checkout を調整してフォルダーを追加できます。

## コードの実行

このコースでは、AI エージェントの構築を実際に体験できる一連の Jupyter Notebook を用意しています。

Foundry のノートブックは **Microsoft Agent Framework (MAF)**. `FoundryChatClient` を使って、Foundry プロジェクトの **Responses API**. エージェントとその Python ツールはカーネル内で実行されます。これを呼び出しても `as_agent()` ホストされたエージェントは公開されません。

以下の手順は、 `*-python-agent-framework.ipynb` ノートブックに適用されます。Azure OpenAI 用およびローカルモデル用の独立したノートブックを含む、その他の Python サンプルには、それぞれ独自の前提条件があります。

## 必要条件

- Python 3.12 以降
  - <strong>注意</strong>: Python3.12 がインストールされていない場合は、必ずインストールしてください。その後、requirements.txt に記載された正しいバージョンがインストールされるよう、python3.12 を使って venv を作成してください。
  
    >例

    Python の venv ディレクトリを作成します:

    ```bash
    python -m venv venv
    ```

    次に、以下の venv 環境を有効化します:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 以降: .NET を使うサンプルコードの場合は、 [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 以降をインストールしてください。次に、インストール済みの .NET SDK バージョンを確認します:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — 認証に必要です。次からインストールしてください: [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure サブスクリプション** — Microsoft Foundry と Microsoft Foundry Agent Service へのアクセスに必要です。
- **Microsoft Foundry プロジェクト** — モデルがデプロイされたプロジェクト (例: `gpt-5-mini`)以下の [ステップ 1](#step-1-create-a-microsoft-foundry-project) を参照してください。

このリポジトリのルートには、 `requirements.txt` コードサンプルの実行に必要なすべての Python パッケージを含むファイルがあります。

リポジトリのルートでターミナルから次のコマンドを実行すると、インストールできます:

```bash
pip install -r requirements.txt
```

競合や問題を避けるため、Python 仮想環境を作成することをおすすめします。

## VSCode のセットアップ

VSCode で適切なバージョンの Python を使用していることを確認してください。

![画像](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry と Microsoft Foundry Agent Service をセットアップする

### ステップ 1: Microsoft Foundry プロジェクトを作成する

ノートブックを実行するには、デプロイ済みモデルのある Microsoft Foundry <strong>プロジェクト</strong> が必要です。すでにアクセスできるプロジェクトがある場合は、ステップ 2 に進んでください。ない場合は、現在の Microsoft Foundry エクスペリエンスでプロジェクトを作成します。ハブは必要ありません。

1. 次にアクセスします: [ai.azure.com](https://ai.azure.com) Azure アカウントでサインインします。
2. 「 <strong>プロジェクトの作成</strong> 」を選択し、表示される手順に従ってプロジェクトを作成します。
3. プロジェクト内で **「ビルド」** → **「モデル」**, の順に開き、サポートされているモデルを選択してデプロイします。

### ステップ 2: プロジェクトのエンドポイントとモデルのデプロイ名を取得する

Microsoft Foundry ポータルでプロジェクトを開きます:

- <strong>プロジェクトのエンドポイント</strong> — 「 <strong>概要</strong> 」ページを開き、エンドポイント URL をコピーします。

![プロジェクトの接続文字列](../../../translated_images/ja/project-endpoint.8cf04c9975bbfbf1.webp)

- <strong>モデルのデプロイ名</strong> — 「 <strong>ビルド</strong> → <strong>モデル</strong>, 」を開き、デプロイ済みモデルを選択して、そのデプロイ名を控えます。

### ステップ 3: Azure にサインインするには `az login`

を `az login` ターミナルで実行します **Jupyter カーネルを実行するマシンまたは Codespace で**. ステップ 1 のプロジェクトが含まれるサブスクリプションを選択します。

#### 個人用 Microsoft アカウント

個人用 Microsoft アカウントは、 (などのアカウントで、 `@hotmail.com` または `@outlook.com`) Azure の無料サブスクリプションまたは従量課金制サブスクリプションを利用して、このノートブックを使用できます。職場または学校のアカウントや、新しいテナントは <strong>必要ありません</strong> 。お使いのサブスクリプションは、Microsoft Entra テナント（一般に **Default Directory**. と呼ばれます）にすでに関連付けられています。モデルのデプロイとクォータは別途必要です。モデルの呼び出しには料金が発生する場合があります。

Azure ポータルで、サブスクリプションが含まれるディレクトリに切り替え、 **Microsoft Entra ID → 概要 → テナント ID**. をコピーします。CLI で正しいサブスクリプションがすでに選択されている場合は、 `az account show --query tenantId -o tsv` でも同じ ID を取得できます。以下のプレースホルダーを置き換えてください (山かっこも含めて):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **なぜ `az login`?** このノートブックでは `AzureCliCredential` を使うため、エディターにキャッシュされた別のアカウントではなく、選択した CLI の ID が使われます。モデル API キーは不要です。通常、サービス用のトークンは SDK が要求するため、 <strong>を</strong> 渡す必要はありません `--scope`。CLI から Foundry のオーディエンスに対して再度サインインするよう明示的に求められた場合は、 `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`を使ってください。 `https://` のプレフィックスはそのままにしてください。

#### 受講者にプロジェクトへのアクセス権を付与する

既存のデプロイに対してこのノートブックを実行するには、 **Foundry User** (以前は **Azure AI User**) と呼ばれていたロールを、 **Foundry プロジェクト**, に割り当てます。または、親リソースから継承される同等のデータプレーン権限を付与してください。このロールは、プロジェクトでの推論とエージェントの構築をサポートします。Azure リソースの表示または管理権限だけでは、データプレーンへのアクセス権は付与されません。ステップ 1 でのプロジェクト作成とモデルのデプロイは、別個の管理タスクです。

プロジェクトの **アクセス制御 (（IAM）で)**, ロールを追加する前に、受講者のアクセス権を確認してください。必要な場合は、該当スコープでロールを割り当てる権限を持つ人に依頼してください (たとえば、 <strong>所有者</strong> である人に) 次のコマンドを実行してもらいます。受講者の **プロジェクトのテナント内にあるユーザー オブジェクト ID**, を使ってください。メールアドレス、テナント ID、サブスクリプション ID ではありません。受講者はサインイン後に `az ad signed-in-user show --query id -o tsv`を使ってこの ID を取得できます。プロジェクトの Azure **リソース ID** (は、 `/accounts/<account>/projects/<project>`) で終わる完全な ID です。ポータルのプロパティからコピーしてください。これは **HTTPS エンドポイントでは** ありません。

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

これは、次で推奨されている安定したロール ID です: [Microsoft Learn: Foundry のロールベースのアクセス制御](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)。新しい割り当てが有効になるまで数分かかる場合があります。

### ステップ 4: `.env` ファイルを作成する

サンプルファイルをコピーします:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

を開き、 `.env` 次の2つの値を入力します:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| 変数 | 確認場所 |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry ポータル → プロジェクト →「 <strong>概要</strong> 」ページ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry ポータル →「 <strong>ビルド</strong> → <strong>モデル</strong> 」→ デプロイ済みモデルのデプロイ名 |
| `AZURE_TENANT_ID` (任意) | ステップ 3 で取得したテナント ID を設定すると、トークン要求がプロジェクトのディレクトリに固定されます。現在アクティブな CLI ディレクトリを使う場合は、設定しないでください。 |

ほとんどのレッスンではこれで準備完了です! ノートブックは、お使いの `az login` セッションを通じて自動的に認証します。

### ステップ 5: Python の依存関係をインストールする

```bash
pip install -r requirements.txt
```

先ほど作成した仮想環境内で実行し、その環境をノートブックの Jupyter カーネルとして選択してください。

### セットアップを確認する

- [ ] をカーネル環境で実行します。 `az account show` とサブスクリプションを確認し、 `tenantId` Azure ポータルで Foundry プロジェクトに表示されているディレクトリとサブスクリプションと一致していることを確認します。 `id` 。
- [ ] を実行します。 `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`タイムスタンプが表示されれば、Entra が Foundry 用トークンを発行したことを意味します。このクエリはトークンそのものを出力しません。これはプロジェクトのアクセス許可を <strong>テストする</strong> ものではありません。
- [ ] そのサブスクリプションの Foundry リソースとプロジェクトを開き、 **「概要」→「プロジェクト エンドポイント」** と、 `AZURE_AI_PROJECT_ENDPOINT` にある `.env`アカウントのホスト名と `/api/projects/<project-name>`を含む値が一致するか確認します。同じプロジェクトでデプロイ名も確認してください。URL だけではサブスクリプションやテナントを特定できません。
- [ ] を実行した後、 `az login`, `az account set` または `.env` を編集した後は、Jupyter カーネルを再起動して、最初のセルからノートブックを実行してください。事前チェックでは構成とトークンの取得を確認し、最初のエージェント実行ではサービスへのアクセスを確認します。サポートを求める際に、トークンやアカウント情報がそのまま表示された出力を共有しないでください。

## 任意のセットアップ: Foundry IQ (Azure AI Search; レッスン 5 と 16)

レッスン 5 と 16 では、既定で <strong>インメモリのナレッジベース</strong> を使用します。レッスン 5 は Search サービスに接続しません。レッスン 16 で既存のインデックスを使用するのは、 <strong>両方</strong> `AZURE_SEARCH_SERVICE_ENDPOINT` と `AZURE_SEARCH_API_KEY` が設定されている場合のみです。インデックスへのクエリのみを行うため、 **クエリ キー**, を使い、管理者キーは使わないでください。 [レッスン 16 の前提条件](../16-deploying-scalable-agents/README.md#prerequisites) でインデックスのフィールドを確認してください。

以下の RBAC 手順は、別途用意されたインデックス作成ガイドと、ご自身のコードに適用されます。レッスンのノートブックでは不要です。また、レッスン 16 でキーを使わずに Search を利用する設定にはなりません。

1. <strong>ロールベースのアクセスを有効にする</strong> 検索サービスで

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. <strong>必要なロールを自分に割り当てる</strong> (作成/インデックスの読み込みとクエリ):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. <strong>エンドポイントを追加する</strong> ご自身の `.env` ファイルに:

| 変数 | 確認場所 |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure ポータル → ご自身の **Azure AI Search** リソース →「 <strong>概要</strong> 」→ URL |
| `AZURE_SEARCH_API_KEY` | 任意のレッスン 16 統合用: Azure ポータル → ご自身の検索サービス →「 <strong>設定</strong> → <strong>キー</strong> → **クエリ キーの管理** |

> **キーを使わない理由?** 管理者キーは検索サービスへの完全な書き込みアクセス権を持ち、 `.env` ファイルを通じて漏えいする可能性があります。RBAC を使うと、代わりに `az login` 自身の ID が使われます。これは、このコースのノートブックで使われている、キーを使わない Entra ID のパターンと同じです (を通じて `AzureCliCredential` / `DefaultAzureCredential`)。 [ロールを使って Azure AI Search に接続する](https://learn.microsoft.com/azure/search/search-security-rbac).

Python と .NET でインデックスを作成する完全なサンプルについては、 [Azure AI Search のセットアップガイド](./AzureSearch.md) を参照してください。

## Azure OpenAI を直接呼び出すノートブックの追加セットアップ

Lesson 2 の Azure OpenAI バリアントと Lesson 6 のシステムメッセージノートブックでは、 **Azure OpenAI** Foundry プロジェクトを介さずに直接呼び出します。以下の変数は、それらを使用するサンプルにのみ設定してください。これらは必須ではありません。 `*-python-agent-framework.ipynb`.

| 変数 | 確認場所 |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → お使いの **Azure OpenAI** リソース → **Keys and Endpoint** → Endpoint (例： `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | デプロイしたモデルの名前 (例： `gpt-5-mini`) Responses API をサポートするもの |
| `AZURE_OPENAI_API_KEY` | 任意 — `az login` / Entra ID |

> Responses API では安定版の `/openai/v1/` エンドポイントを使用するため、 `api-version` は不要です。 `az login` キーレスの Entra ID 認証を使用するには、でサインインしてください。

## 代替プロバイダー：MiniMax (OpenAI 互換)

[MiniMax](https://platform.minimaxi.com/) 大規模コンテキストモデルを提供しています (最大204Kトークン) OpenAI 互換 API 経由で利用できます。Microsoft Agent Framework の `OpenAIChatClient` はあらゆる OpenAI 互換エンドポイントで動作するため、 `OpenAIChatClient`.

次の変数を `.env` ファイルに追加してください：

| 変数 | 確認場所 |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | 使用する値 `https://api.minimax.io/v1` (デフォルト値) |
| `MINIMAX_MODEL_ID` | 使用するモデル名 (例： `MiniMax-M3`) |

<strong>モデルの例</strong>: `MiniMax-M3` (推奨), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (より高速な応答)。モデル名や利用可否は変更されることがあり、モデルへのアクセスはアカウントによって異なる場合があります。

を使用するコードサンプルでは、 `OpenAIChatClient` (例：Lesson 14 のホテル予約ワークフロー) が MiniMax の設定を自動的に検出して使用します。ただし、 `MINIMAX_API_KEY` が設定されている場合に限ります。

## 代替プロバイダー：Novita AI (OpenAI 互換)

[Novita AI](https://novita.ai/llm-api) は、オープンソースおよび最先端の LLM 向けに OpenAI 互換 API を提供しています (DeepSeek、Llama、Qwen など)。Microsoft Agent Framework の `OpenAIChatClient` はあらゆる OpenAI 互換エンドポイントで動作するため、Novita AI を Azure OpenAI や OpenAI の代わりにそのまま利用できます。

次の変数を `.env` ファイルに追加してください：

| 変数 | 確認場所 |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | 使用する値 `https://api.novita.ai/openai/v1` (デフォルト値) |
| `NOVITA_MODEL_ID` | 使用するモデル名 (例： `moonshotai/kimi-k3`) |

<strong>モデルの例</strong>: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`。Novita AI では、ほかにも多くのオープンソースモデルファミリーを提供しています (Llama、Qwen、GLM など) — 現在利用可能なモデルとモデル ID の一覧は、 [Novita AI model library](https://novita.ai/llm-api) で確認してください。

現在のサンプルでは `NOVITA_*` 変数は自動的に使用されません。Novita AI を使用するには、実行するサンプルで `OpenAIChatClient` を構築する際に、これらの値を明示的に渡してください。

## 代替プロバイダー：Foundry Local (モデルをデバイス上で実行)

[Foundry Local](https://foundrylocal.ai) は、言語モデルをダウンロード、管理、提供する軽量ランタイムです <strong>すべてお使いのマシン上で</strong> OpenAI 互換 API 経由で利用でき、クラウドは不要です。

Microsoft Agent Framework の `OpenAIChatClient` はあらゆる OpenAI 互換エンドポイントで動作するため、Foundry Local を Azure OpenAI の代わりとなるローカル環境としてそのまま利用できます。

**1. Foundry Local をインストールする**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. モデルをダウンロードして実行する** (これによりローカルサービスも起動します):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Python SDK をインストールする** モデルの読み込みとローカルエンドポイントの起動に使用します：

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Microsoft Agent Framework がローカルモデルを使用するように設定する:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **注意:** Foundry Local は OpenAI 互換の **Chat Completions** エンドポイントを公開します。ローカル開発やオフライン環境で使用してください。完全な **Responses API** 機能一式（ (ステートフルな会話など)）を使用するには、Azure OpenAI または Microsoft Foundry プロジェクトを利用してください。

## Lesson 8 の追加セットアップ (Bing Grounding ワークフロー)

Lesson 8 の条件付きワークフローのサンプルでは、 **Grounding with Bing Search**. を使用します。別途、有料の Bing リソースを Foundry プロジェクトに接続し、このツールをサポートするモデルをデプロイする必要があります。プロジェクト管理者にリソースのプロビジョニングと接続を依頼してください。日常的にノートブックを使用するユーザーに必要なのは、既存のプロジェクト接続を使用する権限のみです。現在のセットアップ手順については、 [Bing Search ツールを使った Grounding エージェント](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) を参照してください。

サンプルを実行する場合は、 `.env` でこの変数を設定してください：

| 変数 | 確認場所 |
|----------|-----------------|
| `BING_CONNECTION_ID` | Foundry プロジェクトで **Connections**, を開き、Bing Search 接続を選択して、プロジェクト接続 ID 全体をコピーします。詳しくは、 [Bing Search セットアップガイド](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## トラブルシューティング

### 「テナントに対する認証に失敗しました」または AADSTS エラー

プロジェクトのディレクトリを確認してから、 `az login --tenant "<tenant-id>"` を実行し、サブスクリプションを選び直してください。 `AZURE_TENANT_ID`を設定している場合は、一致している必要があります。対話型 MFA または同意のプロンプトが表示されたら完了してください。エラーが続く場合は、該当する AADSTS コードを使って原因を調べてください。新しいディレクトリを作成しても、既存のプロジェクトへのアクセス権は付与されません。

### 401 または 403 PermissionDenied

通常、 **401** サービスがトークンを受け付けなかったことを意味します。 [セットアップの確認](#verify-your-setup)でサインイン、テナント、プロジェクトのエンドポイント、トークンの対象者を確認してください。 **403** は、トークンの取得に成功している場合、サインインしたプリンシパルに **Foundry User** のロールが付与されていないことを示す場合があります。再試行する前に、実効的なロール割り当て、スコープ、反映までの時間を確認してください。Azure OpenAI モデルを直接呼び出せても、Foundry Agent Service へのアクセスがあるとは限りません。

### ターミナルでは動作するが、ノートブックでは動作しない

VS Code で <strong>カーネルの選択</strong> を使って、 `requirements.txt`をインストールした Python 環境を選択してください。不明な場合は、ノートブック内で `import sys; print(sys.executable)` を確認してください。ローカルターミナル、リモートカーネル、Codespace では、それぞれ異なる CLI セッションが使われることがあります。カーネルが実行されている環境でサインインし、 `.env`を上書きする古いシェル変数がないか確認してから、カーネルを再起動し、最初のセルから再実行してください。VS Code の Azure アカウントは `az account show`と異なる場合があります。このノートブックでは意図的に後者を使用します。

別のサンプルで `DefaultAzureCredential`, [その認証情報チェーンは、](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) CLI より先に、環境変数で設定されたサービスプリンシパル、マネージド ID、またはキャッシュ済みの VS Code ID を選択する場合があります。どの ID にプロジェクトのロールが付与されているか確認してください。ローカル CLI を使う演習では、意図しない ID に権限を付与するのではなく、 `AzureCliCredential` を使用してください。

### Windows でサインイン画面が失敗する、またはリモート環境で開けない

Windows Web Account Manager（ (WAM) ）のエラーが発生した場合は、ブラウザーでのサインインを試してください。 `az config set core.enable_broker_on_windows=false`を実行してから、 `az login --tenant "<tenant-id>"`を実行してください。WAM に戻すには、このオプションを `true` に設定します。Codespaces、SSH、またはブラウザーのない環境では、 `az login --tenant "<tenant-id>" --use-device-code` <strong>をリモートターミナルで実行</strong> し、表示される手順に従ってください。詳しくは、 [Azure CLI の対話型サインイン](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS での SSL 証明書検証エラー

macOS を使用していて、次のようなエラーが発生した場合：

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

これは、macOS 上の Python でシステムの SSL 証明書が自動的に信頼されない既知の問題です。次の解決策を順にお試しください：

**方法 1：Python の Install Certificates スクリプトを実行する (推奨)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**方法 2： `truststore`**

```bash
pip install truststore
```

をインストールして使用する

```python
import truststore
truststore.inject_into_ssl()
```

## どこで行き詰まりましたか？

このセットアップの実行で問題が発生した場合は、 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> に参加するか、 <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">問題を報告してください</a>.

## 次のレッスン

これで、このコースのコードを実行する準備ができました。AI エージェントの世界について、さらに楽しく学んでいきましょう! 

[AI エージェント入門とエージェントのユースケース](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->