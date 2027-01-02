# 🔍 Microsoft Agent Frameworkを探る - 基本的なエージェント (.NET)

## 📋 学習目標

この例では、.NETで基本的なエージェントを実装し、Cを使ってMicrosoft Agent Frameworkの基本概念を探ります。# と.NETエコシステムについて学びます。

### この例で学べること

- 🏗️ <strong>エージェントのアーキテクチャ</strong>: .NETにおけるAIエージェントの基本構造を理解する
- 🛠️ <strong>ツールの統合</strong>: エージェントが外部関数を使って機能を拡張する方法  
- 💬 <strong>会話のフロー</strong>: セッション管理を使って複数ターンの会話とコンテキストを管理する
- 🔧 <strong>構成パターン</strong>: .NETでエージェントをセットアップおよび管理するためのベストプラクティス

## 🎯 対象となる主な概念

### エージェント型フレームワークの原則

- <strong>自律性</strong>: .NET AI抽象化を使って、エージェントが独自に判断する方法
- <strong>反応性</strong>: 環境の変化やユーザー入力への応答
- <strong>能動性</strong>: 目標とコンテキストに基づいて率先して行動すること
- <strong>社会的能力</strong>: エージェントセッションを通じた自然言語でのやり取り

### 技術コンポーネント

- **AIAgent**: エージェントの中核となるオーケストレーションと会話管理 (.NET)
- <strong>ツール関数</strong>: Cを使ってエージェントの機能を拡張する# メソッドと属性
- **Microsoft Foundryとの統合**: Microsoft Foundry Responses APIを通じて言語モデルを活用する
- <strong>セキュアな構成</strong>: 環境に基づくエンドポイント管理

## 🔧 技術スタック

### 中核となるテクノロジー

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) との統合
- Azure.AI.Projectsクライアントのパターン
- プロセス環境からの環境ベース構成

### エージェントの機能

- 自然言語の理解と生成
- Cを使った関数呼び出しとツールの使用# 属性
- 会話セッションを使ったコンテキストを考慮した応答
- 依存性注入パターンによる拡張可能なアーキテクチャ

## 📚 フレームワークの比較

この例では、他のエージェント型フレームワークと比較しながら、Microsoft Agent Frameworkのアプローチを紹介します。

| 機能 | Microsoft Agent Framework | その他のフレームワーク |
|---------|-------------------------|------------------|
| <strong>統合</strong> | Microsoftエコシステムとのネイティブな統合 | 互換性はさまざま |
| <strong>シンプルさ</strong> | すっきりとした直感的なAPI | セットアップが複雑なことが多い |
| <strong>拡張性</strong> | 簡単なツール統合 | フレームワークに依存 |
| <strong>エンタープライズ対応</strong> | 本番環境向けに構築 | フレームワークによって異なる |

## 🚀 はじめに

このサンプルのエージェントはプロセス内で実行されます。モデル推論にはプロジェクトのResponses APIを呼び出します。Foundryに登録されたエージェントのバージョンではありません。固定されたSDKパッケージでは、Responsesと一部のツール型が実験的扱いとなっており、各例ではこれらの診断を明示的にオプトインしています。

### 前提条件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 以降
- Microsoft FoundryプロジェクトとResponses対応モデルのデプロイがある [Azureサブスクリプション](https://azure.microsoft.com/free/) が必要です
- 「 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) にサインインします `az login`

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

またはdotnet CLIを使います：

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

完全なコードは [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) をご覧ください。

## 🎓 主なポイント

1. <strong>エージェントのアーキテクチャ</strong>: Microsoft Agent Frameworkは、.NETでAIエージェントを構築するための、明快で型安全なアプローチを提供します
2. <strong>ツールの統合</strong>: 次の属性で修飾された関数は、 `[Description]` エージェントが利用できるツールになります
3. <strong>会話のコンテキスト</strong>: セッション管理により、コンテキストを完全に認識した複数ターンの会話が可能になります
4. <strong>構成管理</strong>: 環境変数と安全な認証情報の取り扱いは、.NETのベストプラクティスに準拠しています
5. **Microsoft Foundry Responses API**: エージェントはAzure.AI.Projects SDKを通じてMicrosoft Foundry Responses APIを使用します

## 🔗 追加リソース

- [Microsoft Agent Frameworkのドキュメント](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->