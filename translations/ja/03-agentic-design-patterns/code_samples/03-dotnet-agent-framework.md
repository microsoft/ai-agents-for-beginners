# 🎨 Microsoft Foundry (Responses API) を使用したエージェント型設計パターン (.NET)

## 📋 学習目標

この例では、Microsoft Foundry (Responses API) との統合により、.NET の Microsoft Agent Framework を使用してインテリジェントエージェントを構築するためのエンタープライズグレードの設計パターンを紹介します。エージェントを本番環境に対応させ、保守しやすく、スケーラブルにするための、プロフェッショナルなパターンとアーキテクチャアプローチを学びます。

### エンタープライズ設計パターン

- 🏭 <strong>ファクトリーパターン</strong>: 依存関係の注入による標準化されたエージェントの作成
- 🔧 <strong>ビルダーパターン</strong>: 流暢なエージェントの構成とセットアップ
- 🧵 <strong>スレッドセーフパターン</strong>: 同時実行される会話の管理
- 📋 <strong>リポジトリパターン</strong>: ツールと機能の整理された管理

## 🎯 .NET 固有のアーキテクチャ上の利点

### エンタープライズ機能

- <strong>強い型付け</strong>: コンパイル時の検証と IntelliSense のサポート
- <strong>依存関係の注入</strong>: 組み込みの DI コンテナー統合
- <strong>構成管理</strong>: IConfiguration と Options パターン
- **Async/Await**: 第一級の非同期プログラミングサポート

### 本番環境対応のパターン

- <strong>ログ記録の統合</strong>: ILogger と構造化ログのサポート
- <strong>ヘルスチェック</strong>: 組み込みの監視と診断
- <strong>構成の検証</strong>: データ注釈を使用した強い型付け
- <strong>エラー処理</strong>: 構造化された例外管理

## 🔧 技術アーキテクチャ

### .NET の主要コンポーネント

- **Microsoft.Extensions.AI**: 統合された AI サービスの抽象化
- **Microsoft.Agents.AI**: エンタープライズ向けエージェント オーケストレーション フレームワーク
- **Microsoft Foundry (Responses API)**: 高パフォーマンス API クライアントのパターン
- <strong>構成システム</strong>: appsettings.json と環境の統合

### 設計パターンの実装

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ 実証するエンタープライズパターン

### 1. <strong>生成パターン</strong>

- <strong>エージェントファクトリー</strong>: 一貫した構成による一元化されたエージェントの作成
- <strong>ビルダーパターン</strong>: 複雑なエージェント構成のための流暢な API
- <strong>シングルトンパターン</strong>: 共有リソースと構成の管理
- <strong>依存関係の注入</strong>: 疎結合とテスト容易性

### 2. <strong>振る舞いパターン</strong>

- <strong>ストラテジーパターン</strong>: 交換可能なツール実行ストラテジー
- <strong>コマンドパターン</strong>: 元に戻す/やり直しが可能な、カプセル化されたエージェント操作
- <strong>オブザーバーパターン</strong>: イベント駆動型のエージェント ライフサイクル管理
- <strong>テンプレートメソッド</strong>: 標準化されたエージェント実行ワークフロー

### 3. <strong>構造パターン</strong>

- <strong>アダプターパターン</strong>: Microsoft Foundry (Responses API) 統合レイヤー
- <strong>デコレーターパターン</strong>: エージェント機能の拡張
- <strong>ファサードパターン</strong>: エージェントとのやり取りを簡素化するインターフェイス
- <strong>プロキシパターン</strong>: パフォーマンス向上のための遅延読み込みとキャッシュ

## 📚 .NET の設計原則

### SOLID 原則

- <strong>単一責任</strong>: 各コンポーネントが明確な目的を 1 つ持つ
- **開放/閉鎖**: 変更せずに拡張できる
- <strong>リスコフの置換</strong>: インターフェイスベースのツール実装
- <strong>インターフェイス分離</strong>: 目的が明確でまとまりのあるインターフェイス
- <strong>依存関係逆転</strong>: 具象ではなく抽象に依存する

### クリーンアーキテクチャ

- <strong>ドメイン層</strong>: エージェントとツールの中核となる抽象化
- <strong>アプリケーション層</strong>: エージェントのオーケストレーションとワークフロー
- <strong>インフラストラクチャ層</strong>: Microsoft Foundry (Responses API) との統合と外部サービス
- <strong>プレゼンテーション層</strong>: ユーザーとのやり取りと応答の書式設定

## 🔒 エンタープライズでの考慮事項

### セキュリティ

- <strong>資格情報の管理</strong>: IConfiguration を使用した安全な API キーの処理
- <strong>入力の検証</strong>: 強い型付けとデータ注釈による検証
- <strong>出力のサニタイズ</strong>: 安全な応答処理とフィルタリング
- <strong>監査ログ</strong>: 包括的な操作の追跡

### パフォーマンス

- <strong>非同期パターン</strong>: ノンブロッキング I/O 操作
- <strong>接続プール</strong>: 効率的な HTTP クライアント管理
- <strong>キャッシュ</strong>: パフォーマンス向上のための応答キャッシュ
- <strong>リソース管理</strong>: 適切な破棄とクリーンアップのパターン

### スケーラビリティ

- <strong>スレッドセーフ</strong>: 同時実行されるエージェントの実行をサポート
- <strong>リソースプール</strong>: 効率的なリソース利用
- <strong>負荷管理</strong>: レート制限とバックプレッシャーの処理
- <strong>監視</strong>: パフォーマンスメトリックとヘルスチェック

## 🚀 本番環境へのデプロイ

- <strong>構成管理</strong>: 環境固有の設定
- <strong>ログ記録の戦略</strong>: 相関 ID を使用した構造化ログ
- <strong>エラー処理</strong>: 適切な復旧処理を伴うグローバル例外処理
- <strong>監視</strong>: Application Insights とパフォーマンス カウンター
- <strong>テスト</strong>: 単体テスト、統合テスト、負荷テストのパターン

.NET でエンタープライズグレードのインテリジェントエージェントを構築する準備はできましたか？堅牢なアーキテクチャを設計しましょう！ 🏢✨

## 🚀 はじめに

このサンプルのエージェントはプロセス内で実行されます。モデル推論にはプロジェクトの Responses API を呼び出します。Foundry に登録されたエージェントのバージョンではありません。固定された SDK パッケージでは、一部の Responses 型とツール型が実験的としてマークされています。各例では、これらの診断を明示的にオプトインしています。

### 前提条件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 以降
- Microsoft Foundry プロジェクトと Responses 対応モデルのデプロイがある [Azure サブスクリプション](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login` でサインイン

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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

または dotnet CLI を使用します。

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

完全なコードについては、[`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) を参照してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->