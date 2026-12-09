# 🛠️ 使用 Microsoft Foundry (Responses API) 進行進階工具操作 (.NET)

## 📋 學習目標

本筆記本示範如何使用 .NET 中的 Microsoft Agent Framework，配合 Microsoft Foundry (Responses API) 實現企業級工具整合模式。您將學習如何建構具備多種專用工具的複雜代理程式，並善用 C# 的強型別功能及 .NET 的企業級特性。

### 您將掌握的進階工具功能

- 🔧 <strong>多工具架構</strong>：建構具備多種專用功能的代理程式
- 🎯 <strong>型別安全的工具執行</strong>：善用 C# 的編譯時期驗證
- 📊 <strong>企業級工具模式</strong>：適用於正式環境的工具設計及錯誤處理
- 🔗 <strong>工具組合</strong>：組合各種工具以處理複雜的業務工作流程

## 🎯 .NET 工具架構的優勢

### 企業級工具功能

- <strong>編譯時期驗證</strong>：強型別確保工具參數正確
- <strong>相依性注入</strong>：整合 IoC 容器以管理工具
- **Async/Await 模式**：以非阻塞方式執行工具，並妥善管理資源
- <strong>結構化記錄</strong>：內置記錄整合功能，監察工具執行狀況

### 適用於正式環境的模式

- <strong>例外處理</strong>：使用具型別的例外進行全面錯誤管理
- <strong>資源管理</strong>：妥善的釋放模式及記憶體管理
- <strong>效能監察</strong>：內置指標及效能計數器
- <strong>設定管理</strong>：具驗證功能的型別安全設定

## 🔧 技術架構

### 核心 .NET 工具元件

- **Microsoft.Extensions.AI**：統一的工具抽象層
- **Microsoft.Agents.AI**：企業級工具協調
- **Microsoft Foundry (Responses API)**：具備連線集區的高效能 API 用戶端

### 工具執行管道

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ 工具類別及模式

### 1. <strong>資料處理工具</strong>

- <strong>輸入驗證</strong>：使用資料註釋實現強型別
- <strong>轉換操作</strong>：型別安全的資料轉換及格式設定
- <strong>業務邏輯</strong>：特定領域的計算及分析工具
- <strong>輸出格式設定</strong>：產生結構化回應

### 2. <strong>整合工具</strong> 

- **API 連接器**：使用 HttpClient 整合 RESTful 服務
- <strong>資料庫工具</strong>：整合 Entity Framework 以存取資料
- <strong>檔案操作</strong>：具驗證功能的安全檔案系統操作
- <strong>外部服務</strong>：第三方服務整合模式

### 3. <strong>實用工具</strong>

- <strong>文字處理</strong>：字串操作及格式設定實用工具
- **日期/時間操作**：符合文化特性的日期/時間計算
- <strong>數學工具</strong>：精確計算及統計操作
- <strong>驗證工具</strong>：業務規則驗證及資料核實

準備好在 .NET 中使用強大且型別安全的工具功能，建構企業級代理程式了嗎？讓我們一起設計一些專業級方案吧！🏢⚡

## 🚀 開始使用

此範例中的代理程式會在處理程序內執行。它們會呼叫專案 Responses API 進行模型推論；它們並非 Foundry 中已註冊的代理程式版本。指定版本的 SDK 套件會將部分 Responses 及工具型別標記為實驗性；範例會明確選擇加入這些診斷。

### 先決條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更新版本
- 具備 Microsoft Foundry 專案及支援 Responses 的模型部署的 [Azure 訂用帳戶](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 使用 `az login` 登入

### 所需的環境變數

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### 範例程式碼

若要執行程式碼範例，

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

或使用 dotnet CLI：

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

完整程式碼請參閱 [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->