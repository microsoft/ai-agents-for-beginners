# 🛠️ Microsoft Foundry (Responses API) での高度なツールの使用 (.NET)

## 📋 学習目標

このノートブックでは、Microsoft Foundry (Responses API) と .NET の Microsoft Agent Framework を使用した、エンタープライズグレードのツール統合パターンを紹介します。C# の強い型付けと .NET のエンタープライズ機能を活用して、複数の専用ツールを備えた高度なエージェントを構築する方法を学びます。

### 習得する高度なツール機能

- 🔧 <strong>マルチツールアーキテクチャ</strong>: 複数の専用機能を備えたエージェントの構築
- 🎯 <strong>型安全なツール実行</strong>: C# のコンパイル時検証を活用
- 📊 <strong>エンタープライズツールパターン</strong>: 本番環境に対応したツール設計とエラー処理
- 🔗 <strong>ツールの合成</strong>: 複雑なビジネスワークフローのためにツールを組み合わせる

## 🎯 .NET ツールアーキテクチャの利点

### エンタープライズ向けツール機能

- <strong>コンパイル時検証</strong>: 強い型付けにより、ツールのパラメーターの正確性を保証
- <strong>依存性注入</strong>: ツール管理のための IoC コンテナー統合
- **Async/Await パターン**: 適切なリソース管理によるノンブロッキングなツール実行
- <strong>構造化ログ</strong>: ツール実行の監視に対応した組み込みのログ統合

### 本番環境に対応したパターン

- <strong>例外処理</strong>: 型付き例外による包括的なエラー管理
- <strong>リソース管理</strong>: 適切な破棄パターンとメモリ管理
- <strong>パフォーマンス監視</strong>: 組み込みのメトリックとパフォーマンスカウンター
- <strong>構成管理</strong>: 検証機能を備えた型安全な構成

## 🔧 技術アーキテクチャ

### .NET の主要なツールコンポーネント

- **Microsoft.Extensions.AI**: 統合ツール抽象化レイヤー
- **Microsoft.Agents.AI**: エンタープライズグレードのツールオーケストレーション
- **Microsoft Foundry (Responses API)**: 接続プールを備えた高性能 API クライアント

### ツール実行パイプライン

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ ツールのカテゴリとパターン

### 1. <strong>データ処理ツール</strong>

- <strong>入力検証</strong>: データ注釈による強い型付け
- <strong>変換操作</strong>: 型安全なデータ変換と書式設定
- <strong>ビジネスロジック</strong>: ドメイン固有の計算および分析ツール
- <strong>出力書式設定</strong>: 構造化された応答の生成

### 2. <strong>統合ツール</strong> 

- **API コネクター**: HttpClient による RESTful サービスの統合
- <strong>データベースツール</strong>: データアクセスのための Entity Framework 統合
- <strong>ファイル操作</strong>: 検証機能を備えた安全なファイルシステム操作
- <strong>外部サービス</strong>: サードパーティサービス統合パターン

### 3. <strong>ユーティリティツール</strong>

- <strong>テキスト処理</strong>: 文字列の操作および書式設定ユーティリティ
- **日付/時刻操作**: 文化圏に対応した日付/時刻の計算
- <strong>数学ツール</strong>: 精度の高い計算および統計処理
- <strong>検証ツール</strong>: ビジネスルールの検証およびデータ確認

.NET で強力かつ型安全なツール機能を備えたエンタープライズグレードのエージェントを構築する準備はできましたか？ プロフェッショナルグレードのソリューションを設計しましょう！ 🏢⚡

## 🚀 はじめに

このサンプルのエージェントはプロセス内で実行されます。モデル推論にはプロジェクトの Responses API を呼び出します。Foundry に登録されたエージェントバージョンではありません。固定された SDK パッケージでは、一部の Responses およびツールの型が試験段階としてマークされているため、各例ではこれらの診断を明示的に許可しています。

### 前提条件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 以降
- Microsoft Foundry プロジェクトと Responses 対応のモデルデプロイを含む [Azure サブスクリプション](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login` でサインインします

### 必須の環境変数

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### サンプルコード

コード例を実行するには、

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

または dotnet CLI を使用します:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

完全なコードについては [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) を参照してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->