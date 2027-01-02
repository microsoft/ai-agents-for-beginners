# Microsoft Foundry を使ったエージェント設計パターン (Responses API) (.NET)

## 📋 学習目標

この例では、Microsoft Foundry (Responses API) と統合した .NET の Microsoft Agent Framework を使用して、インテリジェントエージェントを構築するためのエンタープライズグレードの設計パターンを紹介します。エージェントを本番環境で使用でき、保守しやすく、スケーラブルにするための実践的なパターンとアーキテクチャアプローチを学びます。

### エンタープライズ設計パターン

- 🏭 <strong>ファクトリーパターン</strong>: 依存性注入を用いた標準化されたエージェント作成
- 🔧 <strong>ビルダーパターン</strong>: 流れるようなエージェントの構成とセットアップ
- 🧵 <strong>スレッドセーフなパターン</strong>: 並行する会話の管理
- 📋 <strong>リポジトリパターン</strong>: ツールと機能の整理された管理

## 🎯 .NET 固有のアーキテクチャ上の利点

### エンタープライズ機能

- <strong>強い型付け</strong>: コンパイル時の検証と IntelliSense のサポート
- <strong>依存性注入</strong>: 組み込み DI コンテナーとの統合
- <strong>構成管理</strong>: IConfiguration と Options パターン
- **非同期/待機**: 第一級の非同期プログラミングサポート

### 本番環境対応のパターン

- <strong>ロギングとの統合</strong>: ILogger と構造化ログのサポート
- <strong>ヘルスチェック</strong>: 組み込みの監視と診断
- <strong>構成の検証</strong>: データ注釈による強い型付け
- <strong>エラー処理</strong>: 構造化された例外管理

## 🔧 技術アーキテクチャ

### 中核となる .NET コンポーネント

- **Microsoft.Extensions.AI**: 統一された AI サービスの抽象化
- **Microsoft.Agents.AI**: エンタープライズ向けエージェント オーケストレーション フレームワーク
- **Microsoft Foundry (Responses API)**: 高性能な API クライアントのパターン
- <strong>構成システム</strong>: appsettings.json と環境変数との統合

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

- <strong>エージェントファクトリー</strong>: 一貫した構成によるエージェント作成の一元化
- <strong>ビルダーパターン</strong>: 複雑なエージェント構成のための流れるような API
- <strong>シングルトンパターン</strong>: 共有リソースと構成の管理
- <strong>依存性注入</strong>: 疎結合とテスト容易性

### 2. <strong>振る舞いパターン</strong>

- <strong>ストラテジーパターン</strong>: 切り替え可能なツール実行戦略
- <strong>コマンドパターン</strong>: 取り消し可能なエージェント操作のカプセル化/やり直し
- <strong>オブザーバーパターン</strong>: イベント駆動型のエージェント ライフサイクル管理
- <strong>テンプレートメソッド</strong>: 標準化されたエージェント実行ワークフロー

### 3. <strong>構造パターン</strong>

- <strong>アダプターパターン</strong>: Microsoft Foundry (Responses API) 統合レイヤー
- <strong>デコレーターパターン</strong>: エージェント機能の拡張
- <strong>ファサードパターン</strong>: 簡素化されたエージェント操作インターフェイス
- <strong>プロキシパターン</strong>: パフォーマンス向上のための遅延読み込みとキャッシュ

## 📚 .NET の設計原則

### SOLID 原則

- <strong>単一責任</strong>: 各コンポーネントには明確な目的が1つある
- **開放/閉鎖**: 変更せずに拡張可能
- <strong>リスコフの置換</strong>: インターフェイスベースのツール実装
- <strong>インターフェイス分離</strong>: 目的が明確で凝集度の高いインターフェイス
- <strong>依存性逆転</strong>: 具象ではなく抽象に依存する

### クリーンアーキテクチャ

- <strong>ドメイン層</strong>: 中核となるエージェントとツールの抽象化
- <strong>アプリケーション層</strong>: エージェントのオーケストレーションとワークフロー
- <strong>インフラストラクチャ層</strong>: Microsoft Foundry (Responses API) との統合および外部サービス
- <strong>プレゼンテーション層</strong>: ユーザーとのやり取りと応答の書式設定

## 🔒 エンタープライズでの考慮事項

### セキュリティ

- <strong>資格情報の管理</strong>: IConfiguration を使用した API キーの安全な取り扱い
- <strong>入力の検証</strong>: 強い型付けとデータ注釈による検証
- <strong>出力のサニタイズ</strong>: 応答の安全な処理とフィルタリング
- <strong>監査ログ</strong>: 操作の包括的な追跡

### パフォーマンス

- <strong>非同期パターン</strong>: 非ブロッキングI/O操作
- <strong>接続プーリング</strong>: 効率的な HTTP クライアント管理
- <strong>キャッシュ</strong>: パフォーマンス向上のための応答キャッシュ
- <strong>リソース管理</strong>: 適切な破棄とクリーンアップのパターン

### スケーラビリティ

- <strong>スレッドセーフ</strong>: 並行エージェント実行のサポート
- <strong>リソースプーリング</strong>: 効率的なリソース利用
- <strong>負荷管理</strong>: レート制限とバックプレッシャーへの対応
- <strong>監視</strong>: パフォーマンスメトリックとヘルスチェック

## 🚀 本番環境へのデプロイ

- <strong>構成管理</strong>: 環境ごとの設定
- <strong>ロギング戦略</strong>: 相関 ID を使用した構造化ログ
- <strong>エラー処理</strong>: 適切な回復処理を伴うグローバルな例外処理
- <strong>監視</strong>: Application Insights とパフォーマンスカウンター
- <strong>テスト</strong>: ユニットテスト、統合テスト、負荷テストのパターン

.NET でエンタープライズグレードのインテリジェントエージェントを構築する準備はできましたか？堅牢なアーキテクチャを設計しましょう! 🏢✨

## 🚀 はじめに

このサンプルのエージェントはプロセス内で実行されます。モデル推論にはプロジェクトの Responses API を呼び出しますが、Foundry に登録されたエージェントのバージョンではありません。固定された SDK パッケージでは、一部の Responses とツールの型が実験的としてマークされています。各サンプルでは、これらの診断を明示的に許可しています。

### 前提条件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 以降
- 次の要件を満たす [Azure サブスクリプション](https://azure.microsoft.com/free/) （Microsoft Foundry プロジェクトと Responses 対応モデルのデプロイを含む）
- 次の [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) でサインインしてください `az login`

### 必要な環境変数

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

または dotnet CLI を使用します：

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

完全なコードについては、 [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) をご覧ください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->