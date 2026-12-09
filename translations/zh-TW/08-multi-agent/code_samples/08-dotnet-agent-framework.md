# 🤝 企業級多代理程式工作流程系統 (.NET)

## 📋 學習目標

本筆記本示範如何在 .NET 中使用 Microsoft Agent Framework 和 Microsoft Foundry (Responses API)打造精密的企業級多代理程式系統。您將學習如何透過結構化工作流程協調多個專業代理程式協同運作，並運用 .NET 的企業級功能，打造可用於正式環境的解決方案。

**您將建置的企業級多代理程式功能:**
- 👥 <strong>代理程式協作</strong>: 具備編譯時期驗證的型別安全代理程式協調
- 🔄 <strong>工作流程協調</strong>: 使用 .NET 非同步模式以宣告式方式定義工作流程
- 🎭 <strong>角色專精</strong>: 具備強型別的代理程式個性與專業領域
- 🏢 <strong>企業整合</strong>: 具備監控與錯誤處理功能的正式環境就緒模式

## ⚙️ 先決條件與設定

此範例中的代理程式會在處理序內執行。它們會呼叫專案的 Responses API 進行模型推論；它們並非在 Foundry 中註冊的代理程式版本。指定版本的 SDK 套件將部分 Responses 和工具類型標示為實驗性功能；範例會明確選擇啟用這些診斷。

**開發環境:**
- .NET 10 SDK 或更新版本
- 支援 .NET 10 的 Visual Studio，或搭配 C## 擴充功能的 VS Code
- 具有支援 Responses 的模型部署的 Microsoft Foundry 專案；請使用 `az login`

**必要的 NuGet 套件:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

<strong>環境設定</strong> (Shell 變數或未追蹤的 `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## 程式碼範例

本課程的完整可執行程式碼位於隨附的 C## 檔案： [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

若要執行範例：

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

## 此範例展示的內容

此多代理程式工作流程系統會建立飯店旅遊推薦服務，其中包含兩個專業代理程式：

1. **FrontDesk 代理程式**: 提供活動與地點推薦的旅遊代理程式
2. **Concierge 代理程式**: 審核推薦內容，確保體驗道地且不流於觀光客行程

這些代理程式會在以下工作流程中協同運作：
- FrontDesk 代理程式接收初始旅遊需求
- Concierge 代理程式審核並完善推薦內容
- 工作流程會即時串流回應

## 重要概念

### 代理程式協調
此範例示範如何使用 Microsoft Agent Framework，以具備編譯時期驗證的型別安全方式協調代理程式。

### 工作流程協調
使用 .NET 的非同步模式，以宣告式方式定義工作流程，將多個代理程式串接成管線。

### 串流回應
使用非同步可列舉項目與事件驅動架構，實作代理程式回應的即時串流。

### 企業整合
展示正式環境就緒模式，包括：
- 環境變數設定
- 安全的認證管理
- 錯誤處理
- 非同步事件處理

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->