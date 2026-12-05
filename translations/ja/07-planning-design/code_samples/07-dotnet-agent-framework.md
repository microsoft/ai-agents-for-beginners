# 🎯 Azure OpenAI (Responses API) での計画とデザインパターン（.NET）

## 📋 学習目標

このノートブックでは、.NET の Microsoft Agent Framework と Azure OpenAI (Responses API) を使用してインテリジェントエージェントを構築するためのエンタープライズグレードの計画とデザインパターンを示します。複雑な問題を分解し、マルチステップのソリューションを計画し、.NET のエンタープライズ機能を活用して高度なワークフローを実行するエージェントの作成方法を学びます。

## ⚙️ 前提条件とセットアップ

**開発環境:**
- .NET 9.0 SDK 以上
- Visual Studio 2022 または C# 拡張機能を備えた VS Code
- Azure OpenAI リソースとモデルデプロイメントを持つ Azure サブスクリプション
- Azure CLI — `az login` でサインイン

**必要な依存関係:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**環境設定 (.env ファイル):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## コードの実行

このレッスンには .NET シングルファイルアプリの実装が含まれています。実行するには：

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

または dotnet run コマンドを使用してください：

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## コード実装

完全な実装は `07-dotnet-agent-framework.cs` で利用可能で、以下を示しています：

- DotNetEnv を使った環境設定の読み込み
- Azure OpenAI クライアントの設定と `GetChatClient().AsAIAgent()` を使った AI エージェントの作成
- JSON シリアライゼーションを用いた構造化データモデル（Plan と TravelPlan）の定義
- JSON スキーマを用いた構造化出力の AI エージェント作成
- 型安全なレスポンスでのプランニングリクエストの実行

## 重要な概念

### 型安全モデルによる構造化プランニング

エージェントは C# クラスを使ってプランニング出力の構造を定義します：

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

エージェントは TravelPlan スキーマに一致するレスポンスを返すよう設定されています：

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan)),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### プランニングエージェントの指示

プランナーは`ChatOptions.Instructions`を通じてルーティング指示を受け取り、これを使って以下に示す各エージェントにサブタスクを割り当てます。

- FlightBooking: 飛行機の予約と飛行情報の提供
- HotelBooking: ホテルの予約とホテル情報の提供
- CarRental: 車の予約とレンタカー情報の提供
- ActivitiesBooking: アクティビティの予約とアクティビティ情報の提供
- DestinationInfo: 目的地に関する情報提供
- DefaultAgent: 一般的なリクエストの処理

## 期待される出力

旅行計画リクエストでエージェントを実行すると、リクエストを解析し、専門化されたエージェントへの適切なタスク割り当てに基づいた構造化された計画を、TravelPlan スキーマに準拠した JSON 形式で生成します。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->