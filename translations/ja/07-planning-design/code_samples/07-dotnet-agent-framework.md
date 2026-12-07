# 🎯 Microsoft Foundry (Responses API) を使用した計画と設計パターン (.NET)

## 📋 学習目標

このノートブックでは、Microsoft Foundry (Responses API) と .NET の Microsoft Agent Framework を使用してインテリジェント エージェントを構築するための、エンタープライズ グレードの計画および設計パターンを紹介します。複雑な問題を分解し、複数ステップのソリューションを計画し、.NET のエンタープライズ機能を活用して高度なワークフローを実行できるエージェントの作成方法を学びます。

## ⚙️ 前提条件とセットアップ

このサンプルのエージェントはプロセス内で実行されます。モデル推論にはプロジェクトの Responses API を呼び出します。これらは Foundry に登録されたエージェントのバージョンではありません。固定された SDK パッケージでは、一部の Responses 型とツール型が実験的なものとして指定されています。サンプルでは、これらの診断へのオプトインを明示的に行っています。

**開発環境:**
- .NET 10 SDK 以降
- .NET 10 をサポートする Visual Studio、または C# 拡張機能を備えた VS Code
- Microsoft Foundry プロジェクトと Responses 対応モデルのデプロイがある Azure サブスクリプション
- Azure CLI — `az login` を使用してサインインします

**必要な依存関係:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**環境構成 (.env ファイル):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## コードの実行

このレッスンには、.NET Single File App の実装が含まれています。実行するには:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

または、dotnet run コマンドを使用します:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## コードの実装

完全な実装は `07-dotnet-agent-framework.cs` で確認できます。次の内容を紹介しています:

- DotNetEnv を使用した環境構成の読み込み
- Microsoft Foundry クライアントの構成と、`GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()` を使用した AI エージェントの作成
- 構造化データモデル (Plan と TravelPlan) の JSON シリアル化による定義
- JSON スキーマを使用した構造化出力を返す AI エージェントの作成
- 型安全な応答による計画リクエストの実行

## 主要な概念

### 型安全なモデルによる構造化計画

エージェントは C# クラスを使用して、計画出力の構造を定義します:

```csharp
public class Plan
{
    [JsonPropertyName("assigned_agent")]
    public string? Assigned_agent { get; set; }

    [JsonPropertyName("task_details")]
    public string? Task_details { get; set; }
}

public class TravelPlan
{
    [JsonPropertyName("main_task")]
    public string? Main_task { get; set; }

    [JsonPropertyName("subtasks")]
    public IList<Plan> Subtasks { get; set; }
}
```

### 構造化出力のための JSON スキーマ

エージェントは、TravelPlan スキーマに一致する応答を返すように構成されています:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan), inferenceOptions: new()
            {
                TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
            }),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### 計画エージェントへの指示

プランナーは `ChatOptions.Instructions` を通じてルーティング指示を受け取り、それらを使用して、以下に列挙されたエージェントにサブタスクを割り当てます。

- FlightBooking: フライトの予約とフライト情報の提供
- HotelBooking: ホテルの予約とホテル情報の提供
- CarRental: 車の予約とレンタカー情報の提供
- ActivitiesBooking: アクティビティの予約とアクティビティ情報の提供
- DestinationInfo: 目的地に関する情報の提供
- DefaultAgent: 一般的なリクエストへの対応

## 予想される出力

旅行計画のリクエストをエージェントに渡して実行すると、リクエストを分析し、適切なタスクを専門エージェントに割り当てた構造化計画を生成します。出力は TravelPlan スキーマに準拠した JSON 形式です。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->