# 🎯 使用 Azure OpenAI (Responses API) 進行規劃與設計模式 (.NET)

## 📋 學習目標

此筆記本演示如何使用 Microsoft Agent Framework 結合 .NET 和 Azure OpenAI (Responses API)，建立企業級的智能代理進行規劃與設計模式。您將學習如何建立可以分解複雜問題、多步驟規劃解決方案，並利用 .NET 的企業功能執行複雜工作流程的代理。

## ⚙️ 前置條件與設定

**開發環境：**
- .NET 9.0 SDK 或更高版本
- Visual Studio 2022 或帶有 C# 擴充功能的 VS Code
- 擁有 Azure 訂閱及 Azure OpenAI 資源與模型部署
- Azure CLI — 使用 `az login` 登入

**所需相依套件：**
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

本課程包含 .NET 單檔應用程式實作。執行方式：

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

或者使用 dotnet run 指令：

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## 程式碼實作

完整實作位於 `07-dotnet-agent-framework.cs`，說明：

- 使用 DotNetEnv 載入環境設定
- 設定 Azure OpenAI 用戶端並利用 `GetChatClient().AsAIAgent()` 建置 AI 代理
- 定義結構化資料模型（Plan 與 TravelPlan）及其 JSON 序列化
- 建立具結構化輸出且符合 JSON schema 的 AI 代理
- 執行具類型安全回應的規劃請求

## 主要概念

### 使用類型安全模型進行結構化規劃

代理使用 C# 類別定義規劃輸出結構：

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

代理被設定為回傳符合 TravelPlan schema 的回應：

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

### 規劃代理指令

規劃者透過 `ChatOptions.Instructions` 接收路由指令，並依此指派下列代理子任務。

- FlightBooking：負責訂票及提供航班資訊
- HotelBooking：負責訂房及提供飯店資訊
- CarRental：負責租車及提供車輛租賃資訊
- ActivitiesBooking：負責預訂活動及提供活動資訊
- DestinationInfo：負責提供目的地資訊
- DefaultAgent：負責處理一般請求

## 預期輸出

執行代理並提交旅遊規劃請求時，代理會分析請求並產生具結構化的計劃，將適當任務分派給專業代理，輸出為符合 TravelPlan schema 的 JSON 格式。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->