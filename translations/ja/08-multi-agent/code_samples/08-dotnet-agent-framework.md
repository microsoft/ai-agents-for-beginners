# 🤝 エンタープライズ向けマルチエージェントワークフローシステム (.NET)

## 📋 学習目標

このノートブックでは、Microsoft Agent Framework for .NET と Microsoft Foundry (Responses API)を使用して、高度なエンタープライズグレードのマルチエージェントシステムを構築する方法を紹介します。構造化されたワークフローを通じて複数の専門エージェントが連携するようにオーケストレーションし、.NET のエンタープライズ機能を活用して、本番環境に対応したソリューションを実現する方法を学びます。

**構築するエンタープライズ向けマルチエージェント機能:**
- 👥 <strong>エージェントの連携</strong>: コンパイル時検証による型安全なエージェント調整
- 🔄 <strong>ワークフローのオーケストレーション</strong>: .NET の非同期パターンを使った宣言的なワークフロー定義
- 🎭 <strong>役割の専門化</strong>: 厳密に型指定されたエージェントの個性と専門分野
- 🏢 <strong>エンタープライズ統合</strong>: 監視とエラー処理を備えた本番環境対応のパターン

## ⚙️ 前提条件とセットアップ

このサンプルのエージェントはプロセス内で実行されます。モデル推論にはプロジェクトの Responses API を呼び出しますが、Foundry に登録されたエージェントのバージョンではありません。固定された SDK パッケージでは、Responses と一部のツール型が実験的機能として指定されているため、サンプルではこれらの診断を明示的に許可しています。

**開発環境:**
- .NET 10 SDK 以上
- .NET 10 に対応した Visual Studio、または C# 拡張機能を備えた VS Code
- Responses 対応モデルのデプロイを含む Microsoft Foundry プロジェクト。次を使用してサインインします `az login`

**必要な NuGet パッケージ:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

<strong>環境設定</strong> (シェル変数、またはバージョン管理対象外の `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## コードサンプル

このレッスンの完全な動作コードは、付属の C# ファイル: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

サンプルを実行するには:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

または .NET CLI を使用します:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## このサンプルで紹介する内容

このマルチエージェントワークフローシステムは、2 つの専門エージェントを使って、ホテル旅行のおすすめサービスを作成します:

1. **FrontDesk エージェント**: アクティビティや場所をおすすめする旅行エージェント
2. **Concierge エージェント**: おすすめを確認し、地元らしさがあり、観光客向けに偏らない体験を保証します

エージェントは次のワークフローで連携します:
- FrontDesk エージェントが最初の旅行リクエストを受け取る
- Concierge エージェントがおすすめを確認し、改善する
- ワークフローが応答をリアルタイムでストリーミングする

## 主な概念

### エージェントの調整
このサンプルでは、Microsoft Agent Framework を使用した、コンパイル時検証による型安全なエージェント調整を紹介します。

### ワークフローのオーケストレーション
.NET の非同期パターンを使った宣言的なワークフロー定義により、複数のエージェントをパイプラインで接続します。

### 応答のストリーミング
非同期列挙とイベント駆動型アーキテクチャを使用して、エージェントの応答をリアルタイムでストリーミングします。

### エンタープライズ統合
次のような本番環境対応のパターンを紹介します:
- 環境変数による構成
- セキュアな認証情報管理
- エラー処理
- 非同期イベント処理

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->