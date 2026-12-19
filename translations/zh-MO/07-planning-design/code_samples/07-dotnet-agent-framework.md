# 🎯 使用 Microsoft Foundry 的 Responses API 制定規劃及設計模式 (Responses API) (.NET)

## 📋 學習目標

本筆記本示範如何使用 .NET 中的 Microsoft Agent Framework，配合 Microsoft Foundry，建立智能代理，並採用企業級的規劃及設計模式 (Responses API)。您將學習如何建立智能代理，讓它們能夠分解複雜問題、規劃多步驟解決方案，並運用 .NET 的企業級功能執行複雜工作流程。

## ⚙️ 先決條件及設定

此範例中的智能代理會在程序內執行。它們會呼叫專案的 Responses API 以進行模型推理；它們並非 Foundry 中已註冊的智能代理版本。指定版本的 SDK 套件將部分 Responses 和工具類型標記為實驗性；範例會明確選擇啟用這些診斷功能。

**開發環境:**
- .NET 10 SDK 或更新版本
- 支援 .NET 10 的 Visual Studio，或配備 C# # 擴充功能的 VS Code
- 具備 Microsoft Foundry 專案及支援 Responses 的模型部署的 Azure 訂用帳戶
- Azure CLI — 使用以下方式登入 `az login`

**所需相依項目:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**環境設定 (.env 檔案):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## 執行程式碼

本課程包含 .NET 單一檔案應用程式實作。執行方法：

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

或使用 dotnet run 命令：

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## 程式碼實作

完整實作可在 `07-dotnet-agent-framework.cs`中找到，示範了：

- 使用 DotNetEnv 載入環境設定
- 設定 Microsoft Foundry 用戶端，並使用 `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- 定義結構化資料模型 (Plan 和 TravelPlan) 並使用 JSON 序列化
- 使用 JSON schema 建立具備結構化輸出的智能代理
- 執行規劃請求，並取得具型別安全性的回應

## 重要概念

### 使用具型別安全性模型進行結構化規劃

智能代理使用 C# # 類別來定義規劃輸出的結構：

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

### 用於結構化輸出的 JSON Schema

智能代理已設定為傳回符合 TravelPlan schema 的回應：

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

### 規劃智能代理指示

規劃器透過 `ChatOptions.Instructions` 接收路由指示，並運用這些指示向下列智能代理分派子任務。

- FlightBooking：用於預訂航班及提供航班資訊
- HotelBooking：用於預訂酒店及提供酒店資訊
- CarRental：用於預訂汽車及提供租車資訊
- ActivitiesBooking：用於預訂活動及提供活動資訊
- DestinationInfo：用於提供目的地資訊
- DefaultAgent：用於處理一般請求

## 預期輸出

使用旅遊規劃請求執行智能代理時，它會分析該請求，並產生結構化計劃，將任務適當地分派給專門的智能代理；輸出格式為符合 TravelPlan schema 的 JSON。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->