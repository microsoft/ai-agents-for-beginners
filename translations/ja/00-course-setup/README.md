# コースのセットアップ

## はじめに

このレッスンでは、このコースのコードサンプルの実行方法を説明します。

## 他の学習者と交流してサポートを受ける

リポジトリを複製する前に、 [AI Agents For Beginners Discord チャンネル](https://aka.ms/ai-agents/discord) に参加して、セットアップに関するサポートやコースについての質問をしたり、他の学習者と交流したりしましょう。

## このリポジトリを複製またはフォークする

まず、GitHub リポジトリを複製またはフォークしてください。これにより、コース教材の自分用コピーが作成され、コードを実行、テスト、調整できるようになります!

リンクをクリックすると <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">リポジトリをフォーク</a>

すると、次のリンクからこのコースの自分用フォークにアクセスできるようになります。

![フォークしたリポジトリ](../../../translated_images/ja/forked-repo.33f27ca1901baa6a.webp)

### 浅い複製 (ワークショップにおすすめ / Codespaces)

  >リポジトリ全体は容量が大きくなることがあります (~3 GB) 履歴全体とすべてのファイルをダウンロードすると、その容量になります。ワークショップへの参加だけが目的の場合や、一部のレッスンフォルダーだけが必要な場合は、浅い複製を使うと (または部分複製を使うと) ダウンロード量を大幅に減らせます。

#### 手早く浅い複製 — 履歴を最小限にしてすべてのファイルを取得

以下のコマンドの `<your-username>` を、自分のフォークの URL に置き換えてください (または、必要に応じて上流リポジトリの URL に置き換えてください).

最新のコミット履歴だけを複製するには (ダウンロード容量が小さい):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

特定のブランチを複製するには:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### 部分 (スパース) 複製 — blob を最小限にして選択したフォルダーだけを取得

部分複製と sparse-checkout を使用します (Git 2.25 以降が必要です。部分複製をサポートする新しいバージョンの Git を推奨します):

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

複製後にファイルを確認し、ファイルだけが必要でディスク容量を空けたい場合は (Git の履歴が不要なら)、リポジトリのメタデータを削除してください (💀取り消せません — Git の機能がすべて失われます):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces を使う (ローカルへの大容量ダウンロードを避けるにはこちらがおすすめ)

- 次の方法で、このリポジトリ用の新しい Codespace を作成します: [GitHub の UI](https://github.com/codespaces).  

- 新しく作成した Codespace のターミナルで、上記の浅い複製または/スパース複製のコマンドを実行し、必要なレッスンフォルダーだけを Codespace のワークスペースに取り込みます。
- 任意: Codespaces 内で複製した後、余分な容量を空けるために .git を削除します (削除コマンドは上記を参照).
- 注: 追加の複製をせずに、リポジトリを Codespaces で直接開く場合は (追加の複製をせずに)Codespaces が開発コンテナー環境を構築するため、必要以上のものがプロビジョニングされる場合があることに注意してください。

#### ヒント

- 編集してコミットする場合は、複製 URL を必ず自分のフォークの URL に置き換えてください。/してください。
- 後から履歴やファイルを追加で取得する必要がある場合は、フェッチするか、sparse-checkout を調整してフォルダーを追加できます。

## コードの実行

このコースでは、AI エージェントの構築を実際に体験できる、一連の Jupyter Notebook を用意しています。

Foundry のノートブックでは **Microsoft Agent Framework (MAF)**. `FoundryChatClient` にリクエストを送信します **Foundry プロジェクトの Responses API**. エージェントとその Python ツールはカーネル内で実行されます。これを呼び出しても `as_agent()` ホストされたエージェントは公開されません。

以下の手順は `*-python-agent-framework.ipynb` ノートブックに適用されます。Azure OpenAI 用やローカルモデル用の独立したノートブックなど、その他の Python サンプルにはそれぞれ独自の前提条件があります。

## 必要条件

- Python 3.12 以降
  - <strong>注</strong>: Python 3.12 がインストールされていない場合は、インストールしてください。その後、requirements.txt の正しいバージョンがインストールされるよう、python3.12 を使って仮想環境を作成します。
  
    >例

    Python の仮想環境用ディレクトリを作成します:

    ```bash
    python -m venv venv
    ```

    次に、以下の仮想環境を有効化します:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 以降: .NET を使用するサンプルコードでは、 [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 以降をインストールしてください。その後、インストール済みの .NET SDK のバージョンを確認します:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — 認証に必要です。次からインストールしてください: [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure サブスクリプション** — Microsoft Foundry と Microsoft Foundry Agent Service にアクセスするために必要です。
- **Microsoft Foundry プロジェクト** — モデルがデプロイ済みのプロジェクト (例: `gpt-5-mini`)。 [ステップ 1](#step-1-create-a-microsoft-foundry-project) を参照してください。

このリポジトリのルートには、 `requirements.txt` コードサンプルの実行に必要な Python パッケージがすべて記載されたファイルが含まれています。

リポジトリのルートでターミナルから次のコマンドを実行すると、パッケージをインストールできます:

```bash
pip install -r requirements.txt
```

競合や問題を避けるため、Python の仮想環境を作成することをおすすめします。

## VSCode のセットアップ

VSCode で適切なバージョンの Python が選択されていることを確認してください。

![画像](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry と Microsoft Foundry Agent Service のセットアップ

### ステップ 1: Microsoft Foundry プロジェクトを作成する

ノートブックを実行するには、デプロイ済みモデルを含む Microsoft Foundry の <strong>プロジェクト</strong> が必要です。すでに利用できるプロジェクトがある場合は、ステップ 2 に進んでください。ない場合は、現在の Microsoft Foundry のエクスペリエンスでプロジェクトを作成してください。ハブは必要ありません。

1. 次に移動します: [ai.azure.com](https://ai.azure.com) Azure アカウントでサインインします。
2. 選択します: <strong>プロジェクトの作成</strong> 画面の指示に従ってプロジェクトを作成します。
3. プロジェクトで、 **Build** → **Models**, に移動し、サポートされているモデルを選択してデプロイします。

### ステップ 2: プロジェクトのエンドポイントとモデルのデプロイ名を取得する

Microsoft Foundry ポータルでプロジェクトを開きます:

- <strong>プロジェクトのエンドポイント</strong> — **Overview** ページに移動して、エンドポイント URL をコピーします。

![プロジェクトの接続文字列](../../../translated_images/ja/project-endpoint.8cf04c9975bbfbf1.webp)

- <strong>モデルのデプロイ名</strong> — **Build** → **Models**, に移動し、デプロイ済みモデルを選択して、そのデプロイ名を控えます。

### ステップ 3: Azure にサインインする `az login`

実行します `az login` ターミナルで **Jupyter カーネルを実行するマシンまたは Codespace 上で**. ステップ 1 で作成したプロジェクトが含まれるサブスクリプションを選択します。

#### 個人用 Microsoft アカウント

個人用 Microsoft アカウントは (たとえば `@hotmail.com` や `@outlook.com`) Azure の無料サブスクリプションまたは従量課金制サブスクリプションであれば、これらのノートブックを使用できます。 <strong>必要</strong> なのは職場または学校のアカウントでも、新しいテナントでもありません。サブスクリプションはすでに Microsoft Entra テナントに関連付けられており、多くの場合、 **Default Directory**. と呼ばれています。利用可能なモデルのデプロイとクォータは引き続き必要です。モデル呼び出しには料金が発生する場合があります。

Azure ポータルで、サブスクリプションが含まれるディレクトリに切り替え、次をコピーします: **Microsoft Entra ID → Overview → Tenant ID**. CLI で正しいサブスクリプションがすでに選択されている場合は、 `az account show --query tenantId -o tsv` で同じ ID を取得できます。以下のプレースホルダーを置き換えてください (山括弧も含めて):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **理由 `az login`?** これらのノートブックでは `AzureCliCredential` を使用するため、エディターにキャッシュされた別のアカウントではなく、選択した CLI の ID が使われます。モデル API キーは必要ありません。通常、サービスのトークンは SDK が要求するため、 <strong>必要</strong> ありません `--scope`。CLI から Foundry のオーディエンスに対する再サインインを明示的に求められた場合は、 `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`を使用してください。 `https://` のプレフィックスはそのままにしてください。

#### 学習者にプロジェクトへのアクセス権を付与する

既存のデプロイに対してこれらのノートブックを実行するには、 **Foundry User** (以前の名称は **Azure AI User**) であり、 **Foundry プロジェクト**, に割り当てるか、親リソースから継承される同等のデータプレーン権限を付与します。このロールは、プロジェクトでの推論とエージェントの構築に対応します。Azure リソースを表示または管理する権限だけでは、データプレーンへのアクセス権は付与されません。ステップ 1 でのプロジェクト作成とモデルのデプロイは、別個の管理タスクです。

プロジェクトの **アクセス制御 (IAM)**, で、ロールを追加する前に学習者のアクセス権を確認してください。必要に応じて、そのスコープでロールを割り当てる権限のある人に依頼します (たとえば、 **Owner** 権限を持つ人に) 次のコマンドを実行してもらいます。学習者の **プロジェクトのテナント内にあるユーザー オブジェクト ID**, を指定します。メールアドレス、テナント ID、サブスクリプション ID ではありません。学習者はサインイン後に取得できます `az ad signed-in-user show --query id -o tsv`。プロジェクトの Azure **リソース ID** (をポータルのプロパティからコピーします。末尾は `/accounts/<account>/projects/<project>`) です。これは <strong>では</strong> なく、HTTPS エンドポイントです。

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
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry ポータル → プロジェクト → **Overview** ページ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry ポータル → **Build** → **Models** → デプロイ済みモデルのデプロイ名 |
| `AZURE_TENANT_ID` (任意) | ステップ 3 で取得したテナント ID を設定すると、トークン要求先をプロジェクトのディレクトリに固定できます。設定しない場合は、アクティブな CLI ディレクトリが使われます。 |

ほとんどのレッスンではこれで準備完了です! ノートブックは `az login` セッションを通じて自動的に認証されます。

### ステップ 5: Python の依存関係をインストールする

```bash
pip install -r requirements.txt
```

先ほど作成した仮想環境内で実行し、その環境をノートブックの Jupyter カーネルとして選択します。

### セットアップを確認する

- [ ] 実行します `az account show` カーネルの環境で実行します。 `tenantId` とサブスクリプションが `id` Azure ポータルに表示される Foundry プロジェクトのディレクトリおよびサブスクリプションと一致することを確認します。
- [ ] 実行します `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`。タイムスタンプが表示されれば、Entra が Foundry トークンを発行したことを示します。このクエリではトークン自体は出力されません。これは <strong>しません</strong> プロジェクトのアクセス許可はテストしません。
- [ ] そのサブスクリプションの Foundry リソースとプロジェクトを開き、 **Overview → Project endpoint** と、 `AZURE_AI_PROJECT_ENDPOINT` にある `.env`（アカウントのホスト名を含む）および `/api/projects/<project-name>`が一致することを確認します。同じプロジェクト内でデプロイ名も確認してください。URL だけではサブスクリプションやテナントを特定できません。
- [ ] 後で `az login`, `az account set` を実行するか、 `.env` を編集した場合は、Jupyter カーネルを再起動してから、最初のセルからノートブックを実行します。事前チェックでは構成とトークンの取得を確認し、最初のエージェント実行ではサービスへのアクセスを確認します。サポートを求める際に、トークンやアカウント情報を伏せずに共有しないでください。

## 任意のセットアップ: Foundry IQ (Azure AI Search; レッスン 5 と 16)

レッスン 5 と 16 では、デフォルトで <strong>メモリ内ナレッジベース</strong> を使用します。レッスン 5 は Search サービスに接続しません。レッスン 16 では、 <strong>両方</strong> `AZURE_SEARCH_SERVICE_ENDPOINT` と `AZURE_SEARCH_API_KEY` が設定されている場合にのみ既存のインデックスに切り替えます。インデックスへのクエリのみを行うため、 **クエリ キー**, を使用してください。管理者キーは使わないでください。 [レッスン 16 の前提条件](../16-deploying-scalable-agents/README.md#prerequisites) でインデックスのフィールドを確認してください。

以下の RBAC 手順は、別途用意されたインデックス作成ガイドと独自のコードに適用されます。レッスンのノートブックでは不要です。この手順によってレッスン 16 でキーを使わない Search が有効になるわけではありません。

1. <strong>ロールベースのアクセスを有効にする</strong> Search サービスで:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. <strong>必要なロールを自分に割り当てる</strong> (作成/インデックスの読み込みとクエリ):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. <strong>エンドポイントを追加する</strong> 次の `.env` ファイルに:

| 変数 | 確認場所 |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure ポータル → **Azure AI Search** リソース → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | 任意のレッスン 16 統合の場合: Azure ポータル → Search サービス → **Settings** → **Keys** → **Manage query keys** |

> **キーを使わない理由?** 管理者キーは Search サービスへの完全な書き込みアクセス権を持ち、 `.env` ファイル経由で漏えいする可能性があります。RBAC を使えば、代わりに `az login` ID が使用されます。これはコースのノートブックで使われている、Entra ID を使った同じキーレス認証方式です (次を使用します: `AzureCliCredential` / `DefaultAzureCredential`)。 [ロールを使って Azure AI Search に接続する](https://learn.microsoft.com/azure/search/search-security-rbac).

インデックス作成の Python および .NET サンプル全体については、 [Azure AI Search セットアップ ガイド](./AzureSearch.md) を参照してください。

## Azure OpenAI を直接呼び出すノートブックの追加セットアップ

レッスン2のAzure OpenAIバリアントとレッスン6のシステムメッセージノートブックは、次を直接呼び出します **Azure OpenAI** Foundryプロジェクトを経由せずに呼び出します。以下の変数は、それらを使用するサンプルでのみ設定してください。 `*-python-agent-framework.ipynb`.

| 変数 | 確認場所 |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → お使いの **Azure OpenAI** リソース → **Keys and Endpoint** → Endpoint (例： `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | デプロイ済みモデルの名前 (例： `gpt-5-mini`) Responses APIをサポートするもの |
| `AZURE_OPENAI_API_KEY` | オプション — `az login` / Entra ID |

> Responses APIは安定版の `/openai/v1/` エンドポイントを使用するため、 `api-version` は不要です。 `az login` を使って、キー不要のEntra ID認証でサインインしてください。

## 代替プロバイダー：MiniMax (OpenAI互換)

[MiniMax](https://platform.minimaxi.com/) は大規模コンテキストのモデルを提供します (最大204Kトークン) OpenAI互換API経由で利用できます。Microsoft Agent Frameworkの `OpenAIChatClient` は、OpenAI互換の任意のエンドポイントで動作するため、次を使用するレッスンではMiniMaxをそのまま代替として利用できます `OpenAIChatClient`.

次の変数を `.env` ファイルに追加します：

| 変数 | 確認場所 |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | 次を使用します `https://api.minimax.io/v1` (デフォルト値) |
| `MINIMAX_MODEL_ID` | 使用するモデル名 (例： `MiniMax-M3`) |

<strong>モデルの例</strong>: `MiniMax-M3` (推奨), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (より高速な応答)。モデル名や利用可否は時間とともに変わる可能性があり、特定のモデルを利用できるかどうかはアカウントによって異なる場合があります。

次を使用するコードサンプルは `OpenAIChatClient` (例：レッスン14のホテル予約ワークフロー) が設定されている場合、MiniMaxの構成を自動的に検出して使用します `MINIMAX_API_KEY` が設定されている場合。

## 代替プロバイダー：Novita AI (OpenAI互換)

[Novita AI](https://novita.ai/llm-api) は、オープンソースモデルや最先端LLM向けのOpenAI互換APIを提供します (DeepSeek、Llama、Qwenなど)。Microsoft Agent Frameworkの `OpenAIChatClient` はOpenAI互換の任意のエンドポイントで動作するため、Azure OpenAIやOpenAIの代替としてNovita AIをそのまま利用できます。

次の変数を `.env` ファイルに追加します：

| 変数 | 確認場所 |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | 次を使用します `https://api.novita.ai/openai/v1` (デフォルト値) |
| `NOVITA_MODEL_ID` | 使用するモデル名 (例： `moonshotai/kimi-k3`) |

<strong>モデルの例</strong>: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`。Novita AIでは、ほかにも多くのオープンソースモデルファミリーをホストしています (Llama、Qwen、GLMなど) — 現在利用可能なモデルとモデルIDの一覧は、 [Novita AIモデルライブラリ](https://novita.ai/llm-api) で確認してください。

現在のサンプルは `NOVITA_*` 変数を自動的に使用しません。Novita AIを使用するには、実行するサンプルで `OpenAIChatClient` を構築するときに、これらの値を明示的に渡してください。

## 代替プロバイダー：Foundry Local (モデルをデバイス上で実行)

[Foundry Local](https://foundrylocal.ai) は、言語モデルをダウンロード、管理し、提供する軽量ランタイムです <strong>完全にお使いのマシン上で</strong> OpenAI互換API経由で実行できます — クラウドは不要です。

Microsoft Agent Frameworkの `OpenAIChatClient` はOpenAI互換の任意のエンドポイントで動作するため、Foundry LocalはAzure OpenAIの代わりにそのまま使えるローカル環境です。

**1. Foundry Localをインストールする**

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

**3. Python SDKをインストールする** モデルの読み込みとローカルエンドポイントの起動に使用します：

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Microsoft Agent Frameworkがローカルモデルを参照するように設定する:**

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

> **注意:** Foundry LocalはOpenAI互換の **Chat Completions** エンドポイントを公開します。ローカル開発やオフラインでの利用に使用してください。完全な **Responses API** 機能セット（ (ステートフルな会話など)）を使用する場合は、Azure OpenAIまたはMicrosoft Foundryプロジェクトを利用してください。

## レッスン8の追加セットアップ (Bing Groundingワークフロー)

レッスン8の条件付きワークフローのサンプルは、 **Bing Searchによるグラウンディング**. を使用します。Foundryプロジェクトに接続された別途有料のBingリソースと、このツールをサポートするモデルのデプロイが必要です。プロジェクト管理者にリソースのプロビジョニングと接続を依頼してください。日常的にノートブックを使用するユーザーには、既存のプロジェクト接続を使用する権限のみが必要です。現在のセットアップ手順については、 [Bing Searchツールを使ったグラウンディングエージェント](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) を参照してください。

実行する場合は、 `.env` にこの変数を設定してください：

| 変数 | 確認場所 |
|----------|-----------------|
| `BING_CONNECTION_ID` | Foundryプロジェクトで **Connections**, を開き、Bing Search接続を選択して、プロジェクト接続ID全体をコピーします。 [Bing Searchセットアップガイド](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## トラブルシューティング

### 「テナントに対する認証に失敗しました」またはAADSTSエラー

プロジェクトのディレクトリを確認してから、 `az login --tenant "<tenant-id>"` を実行し、サブスクリプションを選び直してください。 `AZURE_TENANT_ID`を設定した場合は、一致している必要があります。対話型のMFAまたは同意の確認を完了してください。エラーが解消しない場合は、該当するAADSTSコードを使って原因を特定してください。新しいディレクトリを作成しても、既存のプロジェクトへのアクセス権は付与されません。

### 401または403 PermissionDenied

通常、 **401** はサービスがトークンを受け入れなかったことを意味します。サインイン、テナント、プロジェクトのエンドポイント、トークンの対象者を [セットアップを確認](#verify-your-setup)で確認してください。 **403** トークン取得に成功した後のエラーは通常、サインインしているプリンシパルに、そのプロジェクトの **Foundry User** ロールがないことを意味します。再試行する前に、実効割り当て、スコープ、反映までの時間を確認してください。Azure OpenAIモデルを直接呼び出せても、Foundry Agent Serviceへのアクセスがあるとは限りません。

### ターミナルでは動作するが、ノートブックでは動作しない

VS Codeで <strong>カーネルの選択</strong> を使用し、 `requirements.txt`をインストールしたPython環境を選択してください。確信が持てない場合は、ノートブックで `import sys; print(sys.executable)` を確認してください。ローカルターミナル、リモートカーネル、Codespaceでは、それぞれ異なるCLIセッションが使われる場合があります。カーネルが実行されている環境でサインインし、 `.env`を上書きする古いシェル変数がないか確認してから、カーネルを再起動し、最初のセルから再実行してください。VS CodeのAzureアカウントは `az account show`と異なる場合があります。このノートブックでは意図的に後者を使用しています。

別のサンプルで `DefaultAzureCredential`, [その認証情報チェーン](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) を使用すると、CLIより先に、環境変数で設定されたサービスプリンシパル、マネージドID、またはキャッシュされたVS Code IDが選択される場合があります。どのIDにプロジェクトロールが割り当てられているか確認してください。ローカルCLIを使う演習では、 `AzureCliCredential` 意図しないIDに権限を割り当てるのではなく、こちらを使用してください。

### Windowsでサインインウィンドウが失敗する、またはリモートで開けない

Windows Web Account Manager（ (WAM) ）のエラーが発生した場合は、ブラウザーでサインインしてみてください。次を実行します `az config set core.enable_broker_on_windows=false`その後、 `az login --tenant "<tenant-id>"`に戻すとWAMが再び有効になります。Codespaces、SSH、またはブラウザーのない別の環境では、 `true` を実行してください `az login --tenant "<tenant-id>" --use-device-code` <strong>リモートターミナルで</strong> 指示に従います。 [対話型Azure CLIサインイン](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOSでのSSL証明書検証エラー

macOSを使用していて、次のようなエラーが発生した場合：

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

これは、システムのSSL証明書が自動的に信頼されない、macOS上のPythonで知られている問題です。次の解決策を上から順に試してください：

**方法1：PythonのInstall Certificatesスクリプトを実行する (推奨)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**方法2：次をインストールして使用する `truststore`**

```bash
pip install truststore
```

その後、ネットワーク呼び出しを行う前に、ノートブックまたはスクリプトの先頭に次を追加します：

```python
import truststore
truststore.inject_into_ssl()
```

## お困りですか？

このセットアップの実行で問題が発生した場合は、 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> に参加するか、 <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">Issueを作成してください</a>.

## 次のレッスン

これで、このコースのコードを実行する準備が整いました。AIエージェントの世界をさらに学んでいきましょう! 

[AIエージェントの概要とエージェントのユースケース](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->