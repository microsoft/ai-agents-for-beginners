# 🎯 使用 Azure OpenAI (Responses API) 進行規劃與設計模式 (.NET)

## 📋 學習目標

本筆記本演示了使用 .NET 和 Azure OpenAI (Responses API) 以及 Microsoft Agent Framework 建構智能代理的企業級規劃與設計模式。您將學習如何建立能分解複雜問題、規劃多步驟解決方案，並利用 .NET 企業功能執行複雜工作流程的代理。

## ⚙️ 先決條件與設定

**開發環境：**
- .NET 9.0 SDK 或更高版本
- Visual Studio 2022 或附有 C# 擴充功能的 VS Code
- 具有 Azure OpenAI 資源及模型部署的 Azure 訂閱
- Azure CLI — 使用 `az login` 登入

**必要相依套件：**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**環境設定 (.env 檔案)：**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## 執行程式碼

本課程包含 .NET 單一檔案應用程式實作。執行方法：

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

或使用 dotnet run 指令：

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## 程式碼實作

完整實作位於 `07-dotnet-agent-framework.cs`，示範了：

- 使用 DotNetEnv 載入環境設定
- 設定 Azure OpenAI 客戶端並利用 `GetChatClient().AsAIAgent()` 建立 AI 代理
- 以 JSON 序列化定義結構化資料模型（Plan 和 TravelPlan）
- 使用 JSON Schema 建立具結構化輸出的 AI 代理
- 執行具有型別安全回應的規劃請求

## 重要概念

### 使用型別安全模型進行結構化規劃

代理使用 C# 類別定義規劃輸出的結構：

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

代理配置為回傳符合 TravelPlan 架構的回應：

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

### 規劃代理指示

規劃者透過 `ChatOptions.Instructions` 接收路由指示，並用以分派子任務給以下代理：

- FlightBooking：負責訂機票及提供航班資訊
- HotelBooking：負責訂飯店及提供飯店資訊
- CarRental：負責訂租車及提供租車資訊
- ActivitiesBooking：負責訂活動及提供活動資訊
- DestinationInfo：負責提供目的地資訊
- DefaultAgent：負責處理一般請求

## 預期輸出

執行代理處理旅遊規劃請求時，代理會分析請求並產生結構化規劃，將適當任務分派給專門代理，並以符合 TravelPlan 架構的 JSON 格式返回。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->