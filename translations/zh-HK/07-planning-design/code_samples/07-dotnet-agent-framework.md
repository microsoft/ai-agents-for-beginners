# 🎯 使用 Microsoft Foundry（Responses API）進行規劃與設計模式（.NET）

## 📋 學習目標

本筆記本示範如何在 .NET 中使用 Microsoft Agent Framework 和 Microsoft Foundry（Responses API），建置智能代理程式所需的企業級規劃與設計模式。你將學習如何建立能夠拆解複雜問題、規劃多步驟解決方案，以及運用 .NET 企業級功能執行複雜工作流程的代理程式。

## ⚙️ 先決條件與設定

此範例中的代理程式會在處理序內執行。它們會呼叫專案的 Responses API 進行模型推理；它們並非 Foundry 中已註冊的代理程式版本。釘選的 SDK 套件將部分 Responses 和工具類型標記為實驗性；範例會明確選擇啟用這些診斷。

**開發環境：**
- .NET 10 SDK 或更高版本
- 支援 .NET 10 的 Visual Studio，或配備 C# 擴充功能的 VS Code
- 設有 Microsoft Foundry 專案及支援 Responses 的模型部署項目的 Azure 訂用帳戶
- Azure CLI — 使用 `az login` 登入

**必要相依性：**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**環境設定（.env 檔案）：**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## 執行程式碼

本課程包含 .NET 單一檔案應用程式實作。執行方法如下：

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

完整實作可在 `07-dotnet-agent-framework.cs` 中找到，當中示範：

- 使用 DotNetEnv 載入環境設定
- 設定 Microsoft Foundry 用戶端，並使用 `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()` 建立 AI 代理程式
- 使用 JSON 序列化定義結構化資料模型（Plan 和 TravelPlan）
- 建立使用 JSON 結構描述輸出結構化內容的 AI 代理程式
- 使用型別安全的回應執行規劃請求

## 重要概念

### 使用型別安全模型進行結構化規劃

代理程式使用 C# 類別定義規劃輸出的結構：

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

### 結構化輸出的 JSON 結構描述

代理程式已設定為傳回符合 TravelPlan 結構描述的回應：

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

### 規劃代理程式指示

規劃器會透過 `ChatOptions.Instructions` 接收路由指示，並據此將子工作指派給下方列出的代理程式。

- FlightBooking：用於預訂航班及提供航班資訊
- HotelBooking：用於預訂酒店及提供酒店資訊
- CarRental：用於租車及提供租車資訊
- ActivitiesBooking：用於預訂活動及提供活動資訊
- DestinationInfo：用於提供目的地資訊
- DefaultAgent：用於處理一般請求

## 預期輸出

使用旅遊規劃請求執行代理程式時，它會分析該請求，並產生一份結構化計劃，將任務適當地指派給專門代理程式；輸出格式為符合 TravelPlan 結構描述的 JSON。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->