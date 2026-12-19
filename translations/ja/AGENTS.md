# AGENTS.md

## プロジェクト概要

このリポジトリには「AI Agents for Beginners」が含まれています。AIエージェントの構築に必要なすべてを学ぶための包括的な教育コースです。このコースは18のレッスンで構成されており (00～18の番号が付けられています) 基礎、設計パターン、フレームワーク、本番環境へのデプロイ、ローカル/デバイス上で動作するエージェント、AIエージェントのセキュリティを扱います。

**主なテクノロジー:**
- Python 3.12以降
- 対話型学習のためのJupyter Notebook
- AIフレームワーク：Microsoft Agent Framework (MAF)
- クラウドプラットフォーム：Microsoft FoundryおよびMicrosoft Foundry Agent Service

**アーキテクチャ:**
- レッスン形式の構成 (00～18のディレクトリ)
- 各レッスンには、READMEドキュメント、コードサンプル (Jupyter Notebook)、画像が含まれます
- 自動翻訳システムによる多言語対応
- 各レッスンにPythonノートブックがあり、クラウドの例では主にMicrosoft Agent Frameworkを使用します。ただし、プロバイダー固有の例やローカルランタイムの例は除きます

## セットアップコマンド

### 前提条件
- Python 3.12以降
- Azureサブスクリプション (Microsoft Foundry用)
- Azure CLIをインストールし、認証を完了していること (`az login`)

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

以下を利用する場合 **Microsoft Foundry** (必須):
- `AZURE_AI_PROJECT_ENDPOINT` Microsoft Foundryプロジェクトのエンドポイント
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` モデルのデプロイ名 (例：gpt-5-mini)

以下の **レッスン16のオプションの検索連携**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` Foundry IQ (Azure AI Search) サービスのエンドポイント
- `AZURE_SEARCH_API_KEY` 既存のインデックスのクエリキー。レッスン05のPythonノートブックではインメモリデータを使用します。

認証：実行します `az login` ノートブックを実行する前に (使用します `AzureCliCredential`).

## 開発ワークフロー

### Jupyter Notebookの実行

各レッスンには、さまざまなフレームワーク用のJupyter Notebookが複数含まれています：

1. **Jupyterを起動:**
   ```bash
   jupyter notebook
   ```

2. <strong>レッスンのディレクトリに移動</strong> (例： `01-intro-to-ai-agents/code_samples/`)

3. **ノートブックを開いて実行:**
   - `*-python-agent-framework.ipynb` Microsoft Agent Frameworkを使用 (Python)
   - `*-dotnet-agent-framework.ipynb` Microsoft Agent Frameworkを使用 (.NET)

### Microsoft Agent Frameworkを使用する

**Microsoft Agent Framework + Microsoft Foundry:**
- Azureサブスクリプションが必要
- 使用する `FoundryChatClient` プロジェクトのResponses API用。 `as_agent()` ポータルリソースではなく、プロセス内エージェントを作成します。
- 可観測性を標準搭載した、本番環境対応の構成
- ファイルパターン： `*-python-agent-framework.ipynb`

## テスト手順

このリポジトリは、テストを自動化した本番コードではなく、サンプルコードを含む教育用リポジトリです。セットアップや変更を確認するには、次の手順を実行してください：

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

### 個別のノートブックを実行する

Jupyterでノートブックを開き、セルを順番に実行します。各ノートブックは単独で実行でき、次の内容が含まれています：
- インポート文
- 設定の読み込み
- エージェントの実装例
- Markdownセル内の想定出力

### デプロイ済みエージェントのスモークテスト

エージェントをMicrosoft Foundryホスト型エージェントとしてデプロイするレッスン (01, 04, 05, 16)では、リポジトリにスモークテストカタログが用意されており、 `tests/` ワークフローによって実行されます。このワークフローは `.github/workflows/smoke-test.yml` を介して [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) アクションを実行します。これはデプロイ後の簡易チェックです。 (エージェントに到達でき、基本的なプロンプト要件に従っているかを確認します。)。レッスン10および16の評価パイプラインを補完します。詳細は [tests/README.md](./tests/README.md) を参照し、カタログ、レッスン、エージェントの対応関係を確認してください。レッスン17はFoundry Localを使用してローカルで実行し、ホスト型エンドポイントはありません。そのため、ノートブックを直接実行して検証します。

## コードスタイル

### Pythonの規約

- **Pythonバージョン**: 3.12+
- <strong>コードスタイル</strong>: 標準的なPython PEP 8の規約に従う
- <strong>ノートブック</strong>: 概念を説明する、わかりやすいMarkdownセルを使用する
- <strong>インポート</strong>: 標準ライブラリ、サードパーティ、ローカルのインポートをグループ化する

### Jupyter Notebookの規約

- コードセルの前に説明的なMarkdownセルを含める
- 参考用にノートブックへ出力例を追加する
- レッスンの概念に合った、わかりやすい変数名を使用する
- ノートブックの実行順序を直線的に保つ (セル1 → 2 → 3...)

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

### ドキュメントの作成

このリポジトリでは、ドキュメントにMarkdownを使用しています：
- 各レッスンフォルダー内のREADME.mdファイル
- リポジトリのルートにあるメインのREADME.md
- GitHub Actionsによる自動翻訳システム

### CI/CDパイプライン

配置場所： `.github/workflows/`:

1. **co-op-translator.yml** 50以上の言語への自動翻訳
2. **welcome-issue.yml** 新しいIssueの作成者を歓迎
3. **welcome-pr.yml** 新しいプルリクエストの投稿者を歓迎

### デプロイ

これは教育用リポジトリであり、デプロイの手順はありません。ユーザーは次の操作を行えます：
1. リポジトリをフォークまたはクローンする
2. ノートブックをローカルまたはGitHub Codespacesで実行する
3. サンプルを変更・実験して学ぶ

## プルリクエストのガイドライン

### 提出前に

1. **変更をテストする:**
   - 影響を受けるノートブックを最後まで実行する
   - すべてのセルがエラーなく実行されることを確認する
   - 出力が適切であることを確認する

2. **ドキュメントの更新:**
   - 新しい概念を追加した場合はREADME.mdを更新する
   - 複雑なコードにはノートブック内でコメントを追加する
   - Markdownセルで目的を説明する

3. **ファイルの変更:**
   - コミットを避ける `.env` ファイル (使用する `.env.example`)
   - コミットしない `venv/` または `__pycache__/` ディレクトリ
   - 概念の説明に役立つノートブック出力は残す
   - 一時ファイルやバックアップノートブックを削除する (`*-backup.ipynb`)

### PRタイトルの形式

内容がわかるタイトルを使用する：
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

### よくある注意点

1. **Pythonのバージョン不一致:**
   - Python 3.12以降を使用していることを確認する
   - 古いバージョンでは動作しないパッケージがあります
   - 次を使用して `python3 -m venv` Pythonのバージョンを明示的に指定する

2. **環境変数:**
   - 必ず作成する `.env` を元に `.env.example`
   - コミットしない `.env` ファイル (これは次の場所にあります `.gitignore`)
   - 次を使ってサインインする `az login` キーレスのEntra ID認証を行う

3. **パッケージの競合:**
   - 新しい仮想環境を使用する
   - 次からインストールする `requirements.txt` 個別のパッケージをインストールするのではなく
   - ノートブックによっては、Markdownセルに記載された追加パッケージが必要な場合があります

4. **Azureサービス:**
   - Azure AIサービスには有効なサブスクリプションが必要です
   - 一部の機能はリージョンによって異なります
   - Azure OpenAIのモデルデプロイがResponses APIをサポートしていることを確認する

### 学習パス

推奨するレッスンの進め方：
1. **00-course-setup** 環境セットアップから始める
2. **01-intro-to-ai-agents** AIエージェントの基礎を理解する
3. **02-explore-agentic-frameworks** さまざまなフレームワークについて学ぶ
4. **03-agentic-design-patterns** 主要な設計パターン
5. 番号順にレッスンを進めてください

### フレームワークの選択

目標に応じてフレームワークとランタイムを選択してください：
- **クラウドでのPythonサンプルのほとんど**: Microsoft Agent Framework (MAF) を使用すると `FoundryChatClient`; `as_agent()` プロセス内エージェントが作成されます。
- <strong>例外</strong>: 一部のサンプルはAzure OpenAIを直接呼び出し、レッスン17ではFoundry Localを使用します。前提条件については各レッスンのREADMEを確認してください。
- <strong>サーバー側のプロンプトエージェント</strong> では、エージェントのバージョンを明示的に作成する呼び出しが必要です。フレームワークコードのホスティングは別途デプロイが必要です。レッスン02および16を参照してください。

### ヘルプを得る

- 参加する [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- 具体的なガイダンスについては、各レッスンのREADMEファイルを確認してください
- メインの [README.md](./README.md) でコースの概要を確認してください
- 次を参照してください [Course Setup](./00-course-setup/README.md) 詳細なセットアップ手順

### 貢献

これはオープンな教育プロジェクトです。次のような貢献を歓迎します：
- コードサンプルの改善
- 誤字や誤りの修正
- 説明コメントの追加
- 新しいレッショントピックの提案
- 対応言語の追加翻訳

参照先： [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) 現在必要な作業を確認できます。

## プロジェクト固有の情報

### 多言語対応

このリポジトリでは自動翻訳システムを使用しています：
- 50以上の言語に対応
- 翻訳は次の `/translations/<lang-code>/` ディレクトリにあります
- GitHub Actionsワークフローが翻訳の更新を処理
- 原文ファイルはリポジトリのルートにある英語のファイル

### レッスンの構成

各レッスンは一貫した形式に従っています：
1. リンク付きの動画サムネイル
2. レッスンの本文 (README.md)
3. 複数のフレームワークによるコードサンプル
4. 学習目標と前提条件
5. リンク付きの追加学習リソース

### コードサンプルの命名規則

形式： `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` レッスン1、MAF Python
- `14-sequential.ipynb` レッスン14、MAFの高度なパターン
- `16-python-agent-framework.ipynb` レッスン16、本番環境向けカスタマーサポートエージェント
- `17-local-agent-foundry-local.ipynb` レッスン17、Foundry Local + Qwenを使ったローカルエージェント

### 特別なディレクトリ

- `translated_images/` 翻訳版用のローカライズ画像
- `images/` 英語コンテンツ用の元画像
- `.devcontainer/` VS Code開発コンテナーの構成
- `.github/` GitHub Actionsのワークフローとテンプレート

### 依存関係

主なパッケージ（ `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` Microsoft Agent Frameworkとコース用連携機能
- `azure-ai-projects` Microsoft Foundryのプロジェクトとエージェントのバージョン
- `azure-identity` Azure認証 (AzureCliCredential)
- `azure-search-documents` Azure AI Searchとの連携
- `mcp[cli]` Model Context Protocolのサポート

オプションのリモートA2Aクライアントでは `agent-framework-a2a` および `a2a-sdk`を個別にバージョン固定します `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->