# 🌍 Microsoft Agent Framework を使用した AI 旅行エージェント (.NET)

## 📋 シナリオの概要

この例では、Microsoft Agent Framework for .NET を使用して、インテリジェントな旅行計画エージェントを構築する方法を紹介します。このエージェントは、世界中のランダムな目的地への、個人に合わせた日帰り旅行の旅程を自動生成できます。

### 主な機能:

- 🎲 <strong>目的地のランダム選択</strong>: カスタムツールを使用して旅行先を選択
- 🗺️ <strong>インテリジェントな旅行計画</strong>: 日ごとの詳細な旅程を作成
- 🔄 <strong>リアルタイムのストリーミング</strong>: 即時応答とストリーミング応答の両方をサポート
- 🛠️ <strong>カスタムツールの統合</strong>: エージェントの機能を拡張する方法を紹介

## 🔧 技術アーキテクチャ

### 主要なテクノロジー

- **Microsoft Agent Framework**: AI エージェント開発向けの最新の .NET 実装
- **Microsoft Foundry (Responses API)**: モデル推論に Microsoft Foundry Responses API を使用
- **Azure Identity**: 安全なサインインに使用 `AzureCliCredential` (`az login`)
- <strong>安全な構成</strong>: 環境変数に基づくエンドポイント管理

### 主要コンポーネント

1. **AIAgent**: 会話の流れを処理するメインのエージェントオーケストレーター
2. <strong>カスタムツール</strong>: `GetRandomDestination()` エージェントで利用可能な関数
3. **Responses クライアント**: Microsoft Foundry Responses に基づく会話インターフェイス
4. <strong>ストリーミングのサポート</strong>: リアルタイムの応答生成機能

### 統合パターン

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 はじめに

このサンプルのエージェントはプロセス内で実行されます。モデル推論にはプロジェクトの Responses API を呼び出します。Foundry にエージェントのバージョンとして登録されるわけではありません。固定された SDK パッケージでは、一部の Responses 型とツール型が試験段階として指定されています。このサンプルでは、それらの診断に明示的にオプトインしています。

### 前提条件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 以上
- 次のものが必要です: [Azure サブスクリプション](https://azure.microsoft.com/free/) （Microsoft Foundry プロジェクトと Responses 対応モデルのデプロイを含む）
- 次の [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) を使ってサインインしてください: `az login`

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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

または dotnet CLI を使用する場合:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

完全なコードは [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) をご覧ください。

## 🎓 主なポイント

1. <strong>エージェントのアーキテクチャ</strong>: Microsoft Agent Framework は、.NET で AI エージェントを構築するための、シンプルで型安全なアプローチを提供します
2. <strong>ツールの統合</strong>: で装飾された関数は、 `[Description]` エージェントで利用可能なツールになります
3. <strong>構成管理</strong>: 環境変数と安全な認証情報の処理には、.NET のベストプラクティスが適用されています
4. **Microsoft Foundry Responses API**: エージェントは Azure.AI.Projects SDK を通じて Microsoft Foundry Responses API を使用します

## 🔗 その他のリソース

- [Microsoft Agent Framework のドキュメント](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->