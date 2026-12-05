# 🎯 使用 Azure OpenAI (Responses API) (.NET) 進行規劃與設計模式

## 📋 學習目標

本筆記展示如何使用 Microsoft Agent Framework 搭配 .NET 及 Azure OpenAI (Responses API) 建立企業級的智慧代理的規劃與設計模式。您將學習如何創建能夠分解複雜問題、規劃多步驟解決方案並使用 .NET 企業功能執行複雜工作流程的代理。

## ⚙️ 前置條件與設定

**開發環境：**
- .NET 9.0 SDK 或更高版本
- Visual Studio 2022 或安裝 C# 擴充功能的 VS Code
- 具備 Azure OpenAI 資源與模型部署的 Azure 訂閱
- Azure CLI — 使用 `az login` 登入

**所需依賴：**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**環境配置 (.env 檔案)：**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## 執行程式碼

本課程包含一個 .NET 單一檔案應用程式實作。執行方式：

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

完整實作位於 `07-dotnet-agent-framework.cs`，示範：

- 使用 DotNetEnv 載入環境配置
- 配置 Azure OpenAI 用戶端並使用 `GetChatClient().AsAIAgent()` 建立 AI 代理
- 使用 JSON 序列化定義結構化資料模型 (Plan 與 TravelPlan)
- 使用 JSON 架構建立具結構化輸出的 AI 代理
- 執行具型別安全回應的規劃請求

## 主要概念

### 使用型別安全模型的結構化規劃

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

### 結構化輸出的 JSON 架構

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

### 規劃代理指令

規劃者透過 `ChatOptions.Instructions` 接收其路由指令，並用以指派以下代理的子任務。

- FlightBooking：負責訂機票與提供航班資訊
- HotelBooking：負責訂酒店與提供酒店資訊
- CarRental：負責租車與提供租車資訊
- ActivitiesBooking：負責預訂活動與提供活動資訊
- DestinationInfo：負責提供目的地資訊
- DefaultAgent：負責處理一般請求

## 預期輸出

當您使用旅遊規劃請求執行代理時，代理會分析請求並產生符合 TravelPlan 架構的 JSON 格式結構化計畫，且將適當任務指派至各專門代理。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->