# 🤝 企業級多代理人工作流程系統 (.NET)

## 📋 學習目標

本筆記本示範如何使用 .NET 中的 Microsoft Agent Framework 和 Microsoft Foundry (Responses API)，建置複雜的企業級多代理人系統。你將學習如何透過結構化工作流程協調多個專業代理人協同工作，並運用 .NET 的企業級功能，打造可供正式環境使用的解決方案。

**你將建置的企業級多代理人功能:**
- 👥 <strong>代理人協作</strong>: 具備編譯時驗證的型別安全代理人協調
- 🔄 <strong>工作流程協調</strong>: 使用 .NET 非同步模式以宣告方式定義工作流程
- 🎭 <strong>角色專門化</strong>: 強型別代理人個性與專業領域
- 🏢 <strong>企業級整合</strong>: 具備監控與錯誤處理的正式環境就緒模式

## ⚙️ 先決條件與設定

此範例中的代理人在處理程序內執行，並呼叫專案的 Responses API 進行模型推論；它們並非 Foundry 中已註冊的代理人版本。固定版本的 SDK 套件將部分 Responses 和工具類型標示為實驗性；範例會明確啟用這些診斷項目。

**開發環境:**
- .NET 10 SDK 或以上版本
- 支援 .NET 10 的 Visual Studio，或搭配 C# 擴充功能
- 具備支援 Responses 的模型部署項目的 Microsoft Foundry 專案；使用以下方式登入 `az login`

**所需的 NuGet 套件:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

<strong>環境設定</strong> (shell 變數或未納入版本控制的 `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## 程式碼範例

本課程的完整可執行程式碼可在隨附的 C# 檔案： [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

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

此多代理人工作流程系統會建立酒店旅遊推薦服務，並使用兩個專業代理人：

1. **FrontDesk 代理人**: 提供活動與地點推薦的旅遊代理人
2. **Concierge 代理人**: 檢視推薦內容，確保體驗真實且不流於觀光客路線

代理人會在以下工作流程中協同工作：
- FrontDesk 代理人接收初始旅遊需求
- Concierge 代理人檢視並完善推薦內容
- 工作流程會即時串流回應

## 重要概念

### 代理人協調
此範例示範如何使用 Microsoft Agent Framework 進行型別安全的代理人協調，並透過編譯時驗證確保安全。

### 工作流程協調
使用 .NET 非同步模式以宣告方式定義工作流程，將多個代理人串連成管線。

### 串流回應
使用非同步可列舉項目和事件驅動架構，實作代理人回應的即時串流。

### 企業級整合
展示正式環境就緒模式，包括：
- 環境變數設定
- 安全的認證管理
- 錯誤處理
- 非同步事件處理

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->