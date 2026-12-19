# 🛠️ 使用 Microsoft Foundry 進階工具 (Responses API) (.NET)

## 📋 學習目標

本筆記本示範如何在 .NET 中使用 Microsoft Agent Framework 和 Microsoft Foundry，實作適用於企業級的工具整合模式 (Responses API)。你將學習如何運用 C#的強型別功能和 .NET 的企業級特性，建構具備多種專用工具的進階代理程式。

### 你將掌握的進階工具功能

- 🔧 <strong>多工具架構</strong>: 建構具備多種專用功能的代理程式
- 🎯 <strong>型別安全的工具執行</strong>: 運用 C#的編譯時驗證
- 📊 <strong>企業級工具模式</strong>: 適用於正式環境的工具設計和錯誤處理
- 🔗 <strong>工具組合</strong>: 組合工具以處理複雜的業務工作流程

## 🎯 .NET 工具架構的優勢

### 企業級工具功能

- <strong>編譯時驗證</strong>: 強型別可確保工具參數正確無誤
- <strong>相依性插入</strong>: 整合 IoC 容器以管理工具
- **非同步/Await 模式**: 透過適當的資源管理，實現非阻塞式工具執行
- <strong>結構化記錄</strong>: 內建記錄整合，監察工具執行情況

### 適用於正式環境的模式

- <strong>例外狀況處理</strong>: 透過型別化例外狀況全面管理錯誤
- <strong>資源管理</strong>: 適當的釋放模式和記憶體管理
- <strong>效能監察</strong>: 內建度量指標和效能計數器
- <strong>組態管理</strong>: 具備驗證功能的型別安全組態

## 🔧 技術架構

### 核心 .NET 工具元件

- **Microsoft.Extensions.AI**: 統一的工具抽象層
- **Microsoft.Agents.AI**: 企業級工具協調
- **Microsoft Foundry (Responses API)**: 具備連線集區功能的高效能 API 用戶端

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

## 🛠️ 工具類別與模式

### 1. <strong>資料處理工具</strong>

- <strong>輸入驗證</strong>: 使用資料註釋實現強型別
- <strong>轉換操作</strong>: 型別安全的資料轉換和格式設定
- <strong>業務邏輯</strong>: 特定領域的計算和分析工具
- <strong>輸出格式設定</strong>: 產生結構化回應

### 2. <strong>整合工具</strong> 

- **API 連接器**: 使用 HttpClient 整合 RESTful 服務
- <strong>資料庫工具</strong>: 透過 Entity Framework 整合資料存取
- <strong>檔案操作</strong>: 具備驗證功能的安全檔案系統操作
- <strong>外部服務</strong>: 第三方服務整合模式

### 3. <strong>公用工具</strong>

- <strong>文字處理</strong>: 字串操作和格式設定公用程式
- **日期/時間操作**: 符合文化特性的日期/時間計算
- <strong>數學工具</strong>: 精確計算和統計操作
- <strong>驗證工具</strong>: 業務規則驗證和資料核實

準備好在 .NET 中運用強大的型別安全工具功能，建構企業級代理程式了嗎？讓我們一起設計專業級解決方案! 🏢⚡

## 🚀 開始使用

此範例中的代理程式會在處理程序內執行。它們會呼叫專案的 Responses API 進行模型推論；它們並非在 Foundry 中註冊的代理程式版本。固定版本的 SDK 套件會將部分 Responses 和工具類型標示為實驗性功能；範例會明確選擇加入這些診斷項目。

### 先決條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更新版本
- 一個 [Azure 訂用帳戶](https://azure.microsoft.com/free/) 並設有 Microsoft Foundry 專案及支援 Responses 的模型部署
- Azure [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 使用以下命令登入 `az login`

### 必要的環境變數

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

請參閱 [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) 以取得完整程式碼。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->