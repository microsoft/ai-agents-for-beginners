# 🔍 Microsoft Foundry を使用したエンタープライズ RAG (.NET)

## 📋 学習目標

Microsoft Agent Framework とバージョン管理された Microsoft Foundry エージェントを使用して、提供された `document.md`.

- ドキュメントをアップロードし、ベクトルストアでのインデックス作成が完了するまで待ちます。
- そのストアに対象を限定した File Search ツールをエージェントに設定します。
- 引用付きの回答を求めます。無関係な質問をして、エージェントが回答を拒否するよう指示に従うか確認します。
- 演習後、アップロードしたファイル、ストア、エージェントのバージョンを削除します。

## 🎯 エンタープライズ RAG アーキテクチャ

### エンタープライズの主要コンポーネント
- **Microsoft Foundry**: セキュリティとコンプライアンスを備えた、管理されたエンタープライズ AI プラットフォーム
- <strong>バージョン管理されたエージェント</strong>: 宣言型の Foundry エージェント定義によって、File Search がこの実行のベクトルストアに関連付けられます
- <strong>ベクトルストアの管理</strong>: エンタープライズ向けのドキュメントのインデックス作成と検索
- **ID 統合**: Microsoft Entra ID 認証とロールベースのアクセス制御

### .NET のエンタープライズ向け利点
- <strong>型安全性</strong>: RAG 操作とデータ構造のコンパイル時検証
- <strong>非同期パフォーマンス</strong>: ドキュメント処理と検索操作のノンブロッキング実行
- <strong>メモリ管理</strong>: 大規模なドキュメントコレクションでの効率的なリソース利用
- <strong>統合パターン</strong>: 依存性注入による Azure サービスとのネイティブ統合

## 🏗️ 技術アーキテクチャ

### エンタープライズ RAG パイプライン
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### .NET の主要コンポーネント
- **Azure.AI.Projects**: バージョン管理されたエージェントを作成し、プロジェクトスコープのファイル、ベクトルストア、Responses クライアントを取得します。
- **Azure.Identity**: を使用して、 `AzureCliCredential` の後に `az login`.
- **Microsoft Agent Framework**: バージョンに紐付けられた Responses クライアントを `AIAgent` に適合させ、質問を `AgentSession`.

## 🔧 エンタープライズ機能と利点

セキュリティ、スケーリング、デプロイに関する各セクションでは、このサンプルを拡張する際の考慮事項を説明しています。デモで実装されている制御機能ではありません。

### セキュリティとコンプライアンス
- **Microsoft Entra ID との統合**: エンタープライズ ID 管理と認証
- <strong>ロールベースのアクセス</strong>: ドキュメントへのアクセスと操作に対するきめ細かな権限
- <strong>データ保護</strong>: 機密ドキュメントの保存時および転送時の暗号化
- <strong>監査ログ</strong>: コンプライアンス要件に対応する包括的なアクティビティ追跡

### パフォーマンスとスケーラビリティ
- <strong>接続プール</strong>: Azure サービス接続の効率的な管理
- <strong>非同期処理</strong>: 高スループットのシナリオに対応するノンブロッキング操作
- <strong>キャッシュ戦略</strong>: 頻繁にアクセスされるドキュメントを対象としたインテリジェントなキャッシュ
- <strong>負荷分散</strong>: 大規模デプロイ向けの分散処理

### 管理と監視
- <strong>ヘルスチェック</strong>: RAG システムコンポーネントの組み込み監視
- <strong>パフォーマンス指標</strong>: 検索品質と応答時間に関する詳細な分析
- <strong>エラー処理</strong>: 再試行ポリシーを備えた包括的な例外管理
- <strong>構成管理</strong>: 検証機能を備えた環境固有の設定

## ⚙️ 前提条件とセットアップ

次の場所から実行し `05-agentic-rag/code_samples` が `document.md` 解決されるようにします。ノートブックには C# (.NET Interactive) カーネルを使用します。固定された SDK パッケージでは、一部の Responses 型とツール型が試験段階として指定されています。サンプルでは、それらの診断を明示的にオプトインしています。

**開発環境:**
- .NET 10 SDK 以降
- .NET 10 に対応した Visual Studio、または C を使用する VS Code# 拡張機能
- Microsoft Foundry にアクセスできる Azure サブスクリプション

**必須の NuGet パッケージ:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**環境とアクセス許可:** 次の方法でサインインします `az login`。エージェントのバージョンを作成し、File Search を使用するには、ユーザー ID にプロジェクトの **Foundry User** ロールが必要です。プロジェクトへのアクセスを確認するには、 [コースのセットアップ](../../00-course-setup/README.md) に従ってください。これらのシェル変数を設定するか、追跡対象外の `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

デプロイは Responses と File Search をサポートしている必要があります。アプリがアップロードするのは、提供された `document.md`のみです。インデックス作成を待ってから、作成したバージョンにクエリを実行します。アプリは実行の `finally`中に、そのバージョン、ベクトルストア、アップロードしたファイルの削除を試みます。実行が中断された場合は、プロジェクトに不要なリソースが残っていないか確認してください。

## 📊 エンタープライズ RAG パターン

### ドキュメント管理パターン
- <strong>一括アップロード</strong>: 大規模なドキュメントコレクションを効率的に処理
- <strong>差分更新</strong>: ドキュメントのリアルタイムでの追加と変更
- <strong>バージョン管理</strong>: ドキュメントのバージョン管理と変更追跡
- <strong>メタデータ管理</strong>: 豊富なドキュメント属性と分類体系

### 検索と取得のパターン
- <strong>ハイブリッド検索</strong>: セマンティック検索とキーワード検索を組み合わせ、最適な結果を実現
- <strong>ファセット検索</strong>: 多次元のフィルタリングと分類
- <strong>関連性の調整</strong>: ドメイン固有のニーズに合わせたカスタムスコアリングアルゴリズム
- <strong>結果のランキング</strong>: ビジネスロジックとの統合による高度なランキング

### セキュリティパターン
- <strong>ドキュメント単位のセキュリティ</strong>: ドキュメントごとのきめ細かなアクセス制御
- <strong>データ分類</strong>: 機密度ラベルの自動付与と保護
- <strong>監査証跡</strong>: すべての RAG 操作の包括的なログ記録
- <strong>プライバシー保護</strong>: 個人を特定できる情報の検出とマスキング機能

## 🔒 エンタープライズセキュリティ機能

### 認証と認可
`AIProjectClient` では Azure CLI の ID を使用します。エージェントの作成やアップロードしたファイルの読み取りを制御するのは、プロンプト内の指示ではなく、プロジェクトのロール割り当てです。

### データ保護
- <strong>暗号化</strong>: ドキュメントと検索インデックスのエンドツーエンド暗号化
- <strong>アクセス制御</strong>: ユーザーとグループのアクセス許可を Microsoft Entra ID と統合
- <strong>データ所在地</strong>: コンプライアンスに対応する地理的なデータ保存場所の制御
- <strong>バックアップと復旧</strong>: 自動バックアップと災害復旧機能

## 📈 パフォーマンスの最適化

### 非同期処理パターン
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### メモリ管理
- <strong>ストリーミング処理</strong>: メモリの問題を発生させずに大きなドキュメントを処理
- <strong>リソースプール</strong>: コストの高いリソースを効率的に再利用
- <strong>ガベージコレクション</strong>: 最適化されたメモリ割り当てパターン
- <strong>接続管理</strong>: Azure サービス接続の適切なライフサイクル管理

### キャッシュ戦略
- <strong>クエリキャッシュ</strong>: 頻繁に実行される検索をキャッシュ
- <strong>ドキュメントキャッシュ</strong>: 頻繁に利用されるドキュメントをメモリ内にキャッシュ
- <strong>インデックスキャッシュ</strong>: 最適化されたベクトルインデックスのキャッシュ
- <strong>結果キャッシュ</strong>: 生成された応答をインテリジェントにキャッシュ

## 📊 エンタープライズのユースケース

### ナレッジ管理
- **社内 Wiki**: 社内ナレッジベース全体を対象としたインテリジェント検索
- <strong>ポリシーと手順</strong>: コンプライアンスおよび手順に関するガイダンスの自動化
- <strong>トレーニング教材</strong>: 学習と能力開発を支援するインテリジェントなサポート
- <strong>研究データベース</strong>: 学術論文や研究論文の分析システム

### カスタマーサポート
- <strong>サポートナレッジベース</strong>: カスタマーサービスの応答を自動化
- <strong>製品ドキュメント</strong>: 製品情報のインテリジェントな検索
- <strong>トラブルシューティングガイド</strong>: 状況に応じた問題解決支援
- **FAQ システム**: ドキュメントコレクションから FAQ を動的に生成

### 規制コンプライアンス
- <strong>法務文書の分析</strong>: 契約書や法務文書のインテリジェントな分析
- <strong>コンプライアンス監視</strong>: 規制コンプライアンスの自動確認
- <strong>リスク評価</strong>: ドキュメントに基づくリスク分析と報告
- <strong>監査支援</strong>: 監査に向けたインテリジェントなドキュメント検索

## 🚀 本番環境へのデプロイ

### 監視と可観測性
- **Application Insights**: 詳細なテレメトリとパフォーマンス監視
- <strong>カスタム指標</strong>: ビジネス固有の KPI の追跡とアラート
- <strong>分散トレース</strong>: サービス間のエンドツーエンドのリクエスト追跡
- <strong>ヘルスダッシュボード</strong>: システムの稼働状況とパフォーマンスをリアルタイムに可視化

### スケーラビリティと信頼性
- <strong>自動スケーリング</strong>: 負荷とパフォーマンス指標に基づく自動スケーリング
- <strong>高可用性</strong>: フェールオーバー機能を備えたマルチリージョンデプロイ
- <strong>負荷テスト</strong>: エンタープライズ規模の負荷条件下でパフォーマンスを検証
- <strong>災害復旧</strong>: バックアップと復旧の手順を自動化

大規模な機密文書を扱える、エンタープライズ品質の RAG システムを構築する準備はできていますか？エンタープライズ向けのインテリジェントなナレッジシステムを設計しましょう! 🏢📖✨

## コードの実装

[ノートブック版](./05-dotnet-agent-framework.ipynb) · [ファイルベースのアプリ](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

サンプルを実行するには:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

または `dotnet run` を直接使用します:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

このコードでは、次のことを示します:

1. <strong>パッケージのインストール</strong>: Azure AI Agents に必要な NuGet パッケージをインストールする
2. <strong>環境の構成</strong>: Microsoft Foundry のエンドポイントとモデルの設定を読み込む
3. <strong>ドキュメントのアップロード</strong>: RAG 処理用のドキュメントをアップロードする
4. <strong>ベクトルストアの作成</strong>: セマンティック検索用のベクトルストアを作成する
5. <strong>エージェントの構成</strong>: ファイル検索機能を備えた AI エージェントをセットアップする
6. <strong>クエリの実行</strong>: アップロードしたドキュメントに対してクエリを実行する

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->