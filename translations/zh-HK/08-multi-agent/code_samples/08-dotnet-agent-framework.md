# 🤝 企業級多代理工作流程系統 (.NET)

## 📋 學習目標

本筆記本示範如何使用 .NET 中的 Microsoft Agent Framework 和 Microsoft Foundry（Responses API）建置複雜的企業級多代理系統。你將學習如何協調多個專門代理，透過結構化工作流程協同運作，並善用 .NET 的企業級功能，打造可供正式環境使用的解決方案。

**你將建置的企業級多代理功能：**
- 👥 <strong>代理協作</strong>：具備編譯時期驗證的型別安全代理協調
- 🔄 <strong>工作流程協調</strong>：使用 .NET 非同步模式宣告工作流程定義
- 🎭 <strong>角色專業化</strong>：強型別的代理個性及專業領域
- 🏢 <strong>企業整合</strong>：包含監控和錯誤處理的正式環境就緒模式

## ⚙️ 先決條件與設定

此範例中的代理會在處理序內執行。它們會呼叫專案 Responses API 進行模型推斷；它們並非 Foundry 中已註冊的代理版本。已固定版本的 SDK 套件將部分 Responses 和工具類型標示為實驗性；範例會明確選擇啟用這些診斷。

**開發環境：**
- .NET 10 SDK 或更高版本
- 支援 .NET 10 的 Visual Studio，或搭配 C# 擴充功能的 VS Code
- 具備支援 Responses 的模型部署項目的 Microsoft Foundry 專案；使用 `az login` 登入

**必要的 NuGet 套件：**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

<strong>環境設定</strong>（Shell 變數或未納入版本控制的 `.env`）：

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## 程式碼範例

本課程的完整可執行程式碼位於隨附的 C# 檔案中：[ `08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

執行範例：

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

或使用 .NET CLI：

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## 此範例的示範內容

此多代理工作流程系統會建立酒店旅遊推薦服務，內含兩個專門代理：

1. **FrontDesk 代理**：提供活動和地點推薦的旅遊代理
2. **Concierge 代理**：檢視推薦內容，確保體驗真實且不流於觀光客路線

代理會在以下工作流程中協同運作：
- FrontDesk 代理接收最初的旅遊要求
- Concierge 代理檢視並完善推薦內容
- 工作流程即時串流傳送回應

## 重要概念

### 代理協調
此範例示範如何使用 Microsoft Agent Framework，透過編譯時期驗證實現型別安全的代理協調。

### 工作流程協調
使用 .NET 非同步模式的宣告式工作流程定義，在管道中連接多個代理。

### 串流回應
使用非同步可列舉項目和事件驅動架構，實作代理回應的即時串流。

### 企業整合
展示正式環境就緒模式，包括：
- 環境變數設定
- 安全認證管理
- 錯誤處理
- 非同步事件處理

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->