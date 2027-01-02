# 🌍 Microsoft Agent FrameworkによるAI旅行エージェント (.NET)

## 📋 シナリオの概要

この例では、Microsoft Agent Framework for .NETを使用して、インテリジェントな旅行計画エージェントを構築する方法を紹介します。このエージェントは、世界中のランダムな目的地への、パーソナライズされた日帰り旅行の旅程を自動で作成できます。

### 主な機能：

- 🎲 <strong>目的地のランダム選択</strong>: カスタムツールを使って旅行先を選択
- 🗺️ <strong>インテリジェントな旅行計画</strong>: 日ごとの詳細な旅程を作成
- 🔄 <strong>リアルタイムストリーミング</strong>: 即時応答とストリーミング応答の両方に対応
- 🛠️ <strong>カスタムツールの統合</strong>: エージェントの機能を拡張する方法を紹介

## 🔧 技術アーキテクチャ

### 主要なテクノロジー

- **Microsoft Agent Framework**: AIエージェント開発のための最新の.NET実装
- **Microsoft Foundry (Responses API)**: モデル推論にMicrosoft Foundry Responses APIを使用
- **Azure Identity**: 次を使用したセキュアなサインイン `AzureCliCredential` (`az login`)
- <strong>セキュアな構成</strong>: 環境変数によるエンドポイント管理

### 主要なコンポーネント

1. **AIAgent**: 会話の流れを管理する主要なエージェントオーケストレーター
2. <strong>カスタムツール</strong>: `GetRandomDestination()` エージェントが利用できる関数
3. **Responsesクライアント**: Microsoft Foundry Responsesをベースとした会話インターフェイス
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

このサンプルのエージェントはプロセス内で実行されます。モデル推論にはプロジェクトのResponses APIを呼び出します。Foundryに登録されたエージェントのバージョンではありません。固定されたSDKパッケージでは、一部のResponsesおよびツールの型が試験的なものとして指定されています。各例では、これらの診断へのオプトインを明示的に行っています。

### 前提条件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 以降
- 次のもの [Azureサブスクリプション](https://azure.microsoft.com/free/) Microsoft FoundryプロジェクトとResponses対応モデルのデプロイを含むもの
- 次のもの [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 次のコマンドでサインインします `az login`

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

またはdotnet CLIを使用する場合：

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

完全なコードについては [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) をご覧ください。

## 🎓 主なポイント

1. <strong>エージェントアーキテクチャ</strong>: Microsoft Agent Frameworkは、.NETでAIエージェントを構築するための、明快で型安全なアプローチを提供します
2. <strong>ツールの統合</strong>: 次の属性が付与された関数は `[Description]` エージェントが利用できるツールになります
3. <strong>構成管理</strong>: 環境変数とセキュアな資格情報の取り扱いは、.NETのベストプラクティスに従います
4. **Microsoft Foundry Responses API**: エージェントはAzure.AI.Projects SDKを通じてMicrosoft Foundry Responses APIを使用します

## 🔗 関連リソース

- [Microsoft Agent Frameworkのドキュメント](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NETシングルファイルアプリ](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->