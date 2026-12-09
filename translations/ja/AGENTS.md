# AGENTS.md

## プロジェクト概要

このリポジトリには、AIエージェントの構築に必要なすべてを教える包括的な教育コース「AI Agents for Beginners」が収録されています。コースは18のレッスンで構成され (番号は00～18) 基礎、設計パターン、フレームワーク、本番環境へのデプロイ、ローカル/デバイス上のエージェント、AIエージェントのセキュリティを扱います。

**主要技術:**
- Python 3.12以上
- 対話型学習のためのJupyter Notebooks
- AIフレームワーク：Microsoft Agent Framework (MAF)
- クラウドプラットフォーム：Microsoft FoundryおよびMicrosoft Foundry Agent Service

**アーキテクチャ:**
- レッスン単位の構成 (00～18のディレクトリ)
- 各レッスンにはREADMEドキュメント、コードサンプル (Jupyterノートブック)、画像が含まれます
- 自動翻訳システムによる多言語対応
- 各レッスンのPythonノートブックでは、クラウドの例に主にMicrosoft Agent Frameworkを使用しますが、プロバイダー固有の例やローカルランタイムの例もあります

## セットアップコマンド

### 前提条件
- Python 3.12以上
- Azureサブスクリプション (Microsoft Foundry用)
- Azure CLIがインストール済みで認証されていること (`az login`)

### 初期セットアップ

1. **リポジトリをクローンまたはフォークする:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python仮想環境を作成して有効化する:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **依存関係をインストールする:**
   ```bash
   pip install -r requirements.txt
   ```

4. **環境変数を設定する:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### 必要な環境変数

対象： **Microsoft Foundry** (必須):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundryプロジェクトのエンドポイント
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - モデルのデプロイ名 (例：gpt-5-mini)

対象： **レッスン16のオプションの検索統合**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) サービスのエンドポイント
- `AZURE_SEARCH_API_KEY` - 既存のインデックスのクエリキー。レッスン05のPythonノートブックはインメモリデータを使用します。

認証：次を実行します： `az login` ノートブックを実行する前に (使用するもの： `AzureCliCredential`).

## 開発ワークフロー

### Jupyterノートブックの実行

各レッスンには、さまざまなフレームワーク向けのJupyterノートブックが複数含まれています。

1. **Jupyterを起動する:**
   ```bash
   jupyter notebook
   ```

2. <strong>レッスンのディレクトリに移動する</strong> (例： `01-intro-to-ai-agents/code_samples/`)

3. **ノートブックを開いて実行する:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Frameworkを使用 (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Frameworkを使用 (.NET)

### Microsoft Agent Frameworkの使用

**Microsoft Agent FrameworkとMicrosoft Foundry:**
- Azureサブスクリプションが必要です
- 使用するもの： `FoundryChatClient` はプロジェクトのResponses API用です。 `as_agent()` はポータルのリソースではなく、インプロセスのエージェントを作成します。
- 組み込みの可観測性を備え、本番環境で使用可能です
- ファイルパターン： `*-python-agent-framework.ipynb`

## テスト手順

これは自動テストを備えた本番コードではなく、サンプルコードを収録した教育用リポジトリです。セットアップと変更を確認するには、次の手順に従ってください。

### 手動テスト

1. **Python環境をテストする:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **ノートブックの実行をテストする:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **環境変数を確認する:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### 個別のノートブックの実行

Jupyterでノートブックを開き、セルを順番に実行します。各ノートブックは単体で実行でき、次の内容を含みます。
- インポート文
- 設定の読み込み
- エージェントの実装例
- Markdownセル内の期待される出力

### デプロイ済みエージェントのスモークテスト

エージェントをMicrosoft Foundryのホスト型エージェントとしてデプロイするレッスン (01, 04, 05, 16)については、リポジトリにスモークテストのカタログが次の場所に用意されています： `tests/` これらは次のワークフローによって実行されます： `.github/workflows/smoke-test.yml` その際に使用するアクション： [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) 。これはデプロイ後の簡易的なチェックです (エージェントに接続でき、基本的なプロンプトの期待に従うか)。レッスン10と16の評価パイプラインを補完します。次を参照してください： [tests/README.md](./tests/README.md) 。カタログ、レッスン、エージェントの対応関係が記載されています。レッスン17はFoundry Localでローカルに実行され、ホスト型エンドポイントがないため、ノートブックを直接実行して検証します。

## コードスタイル

### Pythonの規約

- **Pythonバージョン**: 3.12+
- <strong>コードスタイル</strong>: 標準のPython PEP 8規約に従う
- <strong>ノートブック</strong>: 概念を説明する明確なMarkdownセルを使用する
- <strong>インポート</strong>: 標準ライブラリ、サードパーティ、ローカルのインポートをグループ分けする

### Jupyterノートブックの規約

- コードセルの前に説明的なMarkdownセルを含める
- 参考用にノートブックに出力例を追加する
- レッスンの概念に合った明確な変数名を使用する
- ノートブックの実行順序を一方向に保つ (セル1 → 2 → 3...)

### ファイル構成

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## ビルドとデプロイ

### ドキュメントのビルド

このリポジトリではドキュメントにMarkdownを使用しています。
- 各レッスンフォルダーのREADME.mdファイル
- リポジトリのルートにあるメインのREADME.md
- GitHub Actionsによる自動翻訳システム

### CI/CDパイプライン

配置場所： `.github/workflows/`:

1. **co-op-translator.yml** - 50以上の言語への自動翻訳
2. **welcome-issue.yml** - 新しいIssueの作成者を歓迎する
3. **welcome-pr.yml** - 新しいプルリクエストのコントリビューターを歓迎する

### デプロイ

これは教育用リポジトリのため、デプロイプロセスはありません。ユーザーは次のように利用します。
1. リポジトリをフォークまたはクローンする
2. ローカルまたはGitHub Codespacesでノートブックを実行する
3. サンプルを変更したり試したりして学ぶ

## プルリクエストのガイドライン

### 提出前に

1. **変更をテストする:**
   - 影響を受けるノートブックを最後まで実行する
   - すべてのセルがエラーなく実行されることを確認する
   - 出力が適切であることを確認する

2. **ドキュメントの更新:**
   - 新しい概念を追加する場合はREADME.mdを更新する
   - 複雑なコードについてはノートブックにコメントを追加する
   - Markdownセルで目的が説明されていることを確認する

3. **ファイルの変更:**
   - コミットを避ける対象： `.env` ファイル (使用するもの： `.env.example`)
   - コミットしない対象： `venv/` または `__pycache__/` ディレクトリ
   - 概念の説明に役立つノートブックの出力は残す
   - 一時ファイルとバックアップ用ノートブックを削除する (`*-backup.ipynb`)

### PRタイトルの形式

内容がわかるタイトルを使用してください。
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### 必須チェック

- ノートブックがエラーなく実行されること
- READMEファイルが明確で正確であること
- リポジトリ内の既存のコードパターンに従うこと
- 他のレッスンとの一貫性を保つこと

## 補足事項

### よくある落とし穴

1. **Pythonバージョンの不一致:**
   - Python 3.12以上を使用していることを確認する
   - 一部のパッケージは古いバージョンでは動作しない場合がある
   - 使用するもの： `python3 -m venv` 。Pythonのバージョンを明示的に指定する

2. **環境変数:**
   - 必ず次のファイルを作成する： `.env` 作成元： `.env.example`
   - コミットしない対象： `.env` ファイル (含まれる場所： `.gitignore`)
   - 次のコマンドでサインインする： `az login` 。キーを使用しないEntra ID認証のため

3. **パッケージの競合:**
   - 新しい仮想環境を使用する
   - インストール元： `requirements.txt` 。個別のパッケージではなくこちらを使用する
   - 一部のノートブックでは、Markdownセルに記載された追加パッケージが必要になる場合がある

4. **Azureサービス:**
   - Azure AIサービスには有効なサブスクリプションが必要
   - 一部の機能はリージョン固有
   - Azure OpenAIモデルのデプロイがResponses APIをサポートしていることを確認する

### 学習パス

推奨されるレッスンの進め方：
1. **00-course-setup** - ここから環境をセットアップする
2. **01-intro-to-ai-agents** - AIエージェントの基礎を理解する
3. **02-explore-agentic-frameworks** - さまざまなフレームワークについて学ぶ
4. **03-agentic-design-patterns** - 主要な設計パターン
5. 番号順にレッスンを進める

### フレームワークの選択

目的に応じてフレームワークとランタイムを選択してください。
- **ほとんどのクラウド向けPythonサンプル**: Microsoft Agent Framework (MAF) で使用するもの： `FoundryChatClient`; `as_agent()` はインプロセスのエージェントを作成します。
- <strong>例外</strong>: 一部のサンプルはAzure OpenAIを直接呼び出し、レッスン17はFoundry Localを使用します。前提条件は各レッスンのREADMEを確認してください。
- <strong>サーバー側のプロンプトエージェント</strong> には明示的なエージェントバージョンの作成呼び出しが必要です。フレームワークのコードのホスティングは別のデプロイ手順です。レッスン02と16を参照してください。

### ヘルプの入手

- 参加先： [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- 具体的なガイダンスについては各レッスンのREADMEファイルを確認する
- コースの概要についてはメインの [README.md](./README.md) を確認する
- 詳細なセットアップ手順については [コースのセットアップ](./00-course-setup/README.md) を参照する

### コントリビュート

これはオープンな教育プロジェクトです。次のような貢献を歓迎します。
- コード例の改善
- タイプミスやエラーの修正
- 説明を明確にするコメントの追加
- 新しいレッスントピックの提案
- 新たな言語への翻訳

現在必要とされている作業については [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) を参照してください。

## プロジェクト固有の情報

### 多言語対応

このリポジトリでは自動翻訳システムを使用しています。
- 50以上の言語に対応
- 翻訳の配置場所： `/translations/<lang-code>/` ディレクトリ
- GitHub Actionsワークフローが翻訳の更新を処理
- ソースファイルはリポジトリのルートに英語で配置

### レッスンの構成

各レッスンは共通のパターンに従います。
1. リンク付きの動画サムネイル
2. 文章によるレッスン内容 (README.md)
3. 複数のフレームワークを使用したコードサンプル
4. 学習目標と前提条件
5. 追加の学習リソースへのリンク

### コードサンプルの命名

形式： `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - レッスン1、MAF Python
- `14-sequential.ipynb` - レッスン14、MAFの高度なパターン
- `16-python-agent-framework.ipynb` - レッスン16、本番環境向けカスタマーサポートエージェント
- `17-local-agent-foundry-local.ipynb` - レッスン17、Foundry LocalとQwenを使用したローカルエージェント

### 特殊なディレクトリ

- `translated_images/` - 翻訳用にローカライズされた画像
- `images/` - 英語コンテンツ用の元画像
- `.devcontainer/` - VS Code開発コンテナーの設定
- `.github/` - GitHub Actionsのワークフローとテンプレート

### 依存関係

主要パッケージの取得元： `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Frameworkとコースの統合機能
- `azure-ai-projects` - Microsoft Foundryプロジェクトとエージェントバージョン
- `azure-identity` - Azure認証 (AzureCliCredential)
- `azure-search-documents` - Azure AI Search統合
- `mcp[cli]` - Model Context Protocolのサポート

オプションのリモートA2Aクライアントが使用するもの： `agent-framework-a2a` および `a2a-sdk`。これらは別途バージョンが固定されています。固定先： `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->