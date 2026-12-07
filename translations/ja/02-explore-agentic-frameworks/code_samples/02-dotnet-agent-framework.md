# 🔍 Microsoft Agent Framework を探る - 基本エージェント (.NET)

## 📋 学習目標

この例では、.NET で基本的なエージェントを実装しながら、Microsoft Agent Framework の基本概念を探ります。エージェントの中核となるパターンを学び、C# と .NET エコシステムを使って、インテリジェント エージェントが内部でどのように動作するかを理解します。

### 学べること

- 🏗️ <strong>エージェントのアーキテクチャ</strong>: .NET における AI エージェントの基本構造を理解する
- 🛠️ <strong>ツールの統合</strong>: エージェントが外部関数を使って機能を拡張する方法  
- 💬 <strong>会話の流れ</strong>: セッション管理を使って複数ターンの会話とコンテキストを管理する
- 🔧 <strong>構成パターン</strong>: .NET でのエージェントのセットアップと管理に関するベスト プラクティス

## 🎯 対象となる主要概念

### エージェント フレームワークの原則

- <strong>自律性</strong>: .NET AI 抽象化を使ってエージェントが自律的に意思決定する方法
- <strong>反応性</strong>: 環境の変化やユーザー入力への応答
- <strong>積極性</strong>: 目標とコンテキストに基づいた自発的な行動
- <strong>社会的能力</strong>: エージェント セッションを通じた自然言語でのやり取り

### 技術コンポーネント

- **AIAgent**: エージェントの中核となるオーケストレーションと会話管理 (.NET)
- <strong>ツール関数</strong>: C# のメソッドと属性を使ったエージェント機能の拡張
- **Microsoft Foundry との統合**: Microsoft Foundry Responses API を通じた言語モデルの活用
- <strong>セキュアな構成</strong>: 環境に基づくエンドポイント管理

## 🔧 技術スタック

### コア技術

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) との統合
- Azure.AI.Projects クライアント パターン
- プロセス環境からの環境ベースの構成

### エージェントの機能

- 自然言語の理解と生成
- C# 属性を使った関数呼び出しとツールの使用
- 会話セッションを使ったコンテキストを考慮した応答
- 依存関係の注入パターンによる拡張可能なアーキテクチャ

## 📚 フレームワークの比較

この例では、Microsoft Agent Framework のアプローチを他のエージェント フレームワークと比較して紹介します。

| 機能 | Microsoft Agent Framework | その他のフレームワーク |
|---------|-------------------------|------------------|
| <strong>統合</strong> | Microsoft エコシステムとのネイティブな統合 | 互換性はさまざま |
| <strong>シンプルさ</strong> | すっきりとした直感的な API | セットアップが複雑なことが多い |
| <strong>拡張性</strong> | 簡単なツール統合 | フレームワークによって異なる |
| <strong>エンタープライズ対応</strong> | 本番環境向けに構築 | フレームワークによって異なる |

## 🚀 はじめに

このサンプルのエージェントはプロセス内で実行されます。モデル推論にはプロジェクトの Responses API を呼び出します。Foundry に登録されたエージェント バージョンではありません。固定された SDK パッケージでは、一部の Responses とツールの型が実験的としてマークされており、サンプルではこれらの診断を明示的にオプトインしています。

### 前提条件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 以降
- Microsoft Foundry プロジェクトと Responses 対応モデルのデプロイがある [Azure サブスクリプション](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login` を使ってサインイン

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

### サンプル コード

コード例を実行するには、

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

または dotnet CLI を使います。

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

完全なコードについては [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) を参照してください。

## 🎓 主なポイント

1. <strong>エージェントのアーキテクチャ</strong>: Microsoft Agent Framework は、.NET で AI エージェントを構築するための、明快で型安全なアプローチを提供します
2. <strong>ツールの統合</strong>: `[Description]` 属性で修飾された関数は、エージェントが利用できるツールになります
3. <strong>会話のコンテキスト</strong>: セッション管理により、コンテキストを完全に認識した複数ターンの会話が可能になります
4. <strong>構成管理</strong>: 環境変数とセキュアな認証情報の取り扱いは、.NET のベスト プラクティスに従います
5. **Microsoft Foundry Responses API**: エージェントは Azure.AI.Projects SDK を通じて Microsoft Foundry Responses API を使用します

## 🔗 その他のリソース

- [Microsoft Agent Framework のドキュメント](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET 単一ファイル アプリ](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->