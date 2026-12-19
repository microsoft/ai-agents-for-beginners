# 🎯 使用 Microsoft Foundry 規劃與設計模式 (Responses API) (.NET)

## 📋 學習目標

本筆記本示範如何使用 Microsoft Agent Framework 搭配 .NET 和 Microsoft Foundry，建置智慧代理程式的企業級規劃與設計模式 (Responses API)。您將學習如何建立代理程式，讓它們能拆解複雜問題、規劃多步驟解決方案，並運用 .NET 的企業級功能執行複雜工作流程。

## ⚙️ 先決條件與設定

此範例中的代理程式會在處理程序內執行。它們會呼叫專案的 Responses API 進行模型推論；它們並非在 Foundry 中註冊的代理程式版本。固定版本的 SDK 套件將部分 Responses 和工具類型標示為實驗性功能；範例會明確選擇啟用這些診斷。

**開發環境:**
- .NET 10 SDK 或更新版本
- 支援 .NET 10 的 Visual Studio，或搭配 C# 擴充功能
- 具備 Microsoft Foundry 專案和支援 Responses 的模型部署的 Azure 訂用帳戶
- Azure CLI — 使用以下命令登入 `az login`

**必要相依性:**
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

本課程包含 .NET 單一檔案應用程式實作。若要執行：

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

或者使用 dotnet run 命令：

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## 程式碼實作

完整實作位於 `07-dotnet-agent-framework.cs`，其中示範了：

- 使用 DotNetEnv 載入環境設定
- 設定 Microsoft Foundry 用戶端，並使用 `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- 定義結構化資料模型 (Plan 和 TravelPlan) 搭配 JSON 序列化
- 使用 JSON 結構描述建立具有結構化輸出的 AI 代理程式
- 以型別安全的回應執行規劃請求

## 重要概念

### 使用型別安全模型進行結構化規劃

代理程式使用 C# 類別來定義規劃輸出的結構：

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

### 用於結構化輸出的 JSON 結構描述

代理程式設定為傳回符合 TravelPlan 結構描述的回應：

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

規劃器透過 `ChatOptions.Instructions` 取得路由指示，並使用這些指示將子任務指派給下列代理程式。

- FlightBooking：負責預訂航班並提供航班資訊
- HotelBooking：負責預訂飯店並提供飯店資訊
- CarRental：負責預訂車輛並提供租車資訊
- ActivitiesBooking：負責預訂活動並提供活動資訊
- DestinationInfo：負責提供目的地資訊
- DefaultAgent：負責處理一般請求

## 預期輸出

使用旅遊規劃請求執行代理程式時，它會分析該請求並產生結構化計畫，將適當的任務指派給專門的代理程式，並以符合 TravelPlan 結構描述的 JSON 格式呈現。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->