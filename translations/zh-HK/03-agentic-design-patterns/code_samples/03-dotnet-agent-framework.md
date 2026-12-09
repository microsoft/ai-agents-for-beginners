# 🎨 使用 Microsoft Foundry (Responses API) 的代理式設計模式 (.NET)

## 📋 學習目標

此範例示範如何在 .NET 中使用 Microsoft Agent Framework，並整合 Microsoft Foundry (Responses API)，以建立智能代理的企業級設計模式。你將學習專業模式和架構方法，令代理可投入生產環境使用、易於維護，並具備擴展能力。

### 企業級設計模式

- 🏭 <strong>工廠模式</strong>：透過相依性注入標準化代理建立流程
- 🔧 <strong>建造者模式</strong>：以流暢方式設定及配置代理
- 🧵 <strong>執行緒安全模式</strong>：並行對話管理
- 📋 <strong>儲存庫模式</strong>：有條理地管理工具和功能

## 🎯 .NET 專屬架構優勢

### 企業功能

- <strong>強型別</strong>：編譯時驗證和 IntelliSense 支援
- <strong>相依性注入</strong>：內建 DI 容器整合
- <strong>設定管理</strong>：IConfiguration 和 Options 模式
- **Async/Await**：一流的非同步程式設計支援

### 可投入生產環境使用的模式

- <strong>記錄整合</strong>：ILogger 和結構化記錄支援
- <strong>健康狀態檢查</strong>：內建監察和診斷功能
- <strong>設定驗證</strong>：透過資料註釋實現強型別
- <strong>錯誤處理</strong>：結構化例外狀況管理

## 🔧 技術架構

### .NET 核心元件

- **Microsoft.Extensions.AI**：統一的 AI 服務抽象
- **Microsoft.Agents.AI**：企業級代理協調框架
- **Microsoft Foundry (Responses API)**：高效能 API 用戶端模式
- <strong>設定系統</strong>：appsettings.json 和環境整合

### 設計模式實作

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ 示範的企業級模式

### 1. <strong>建立型模式</strong>

- <strong>代理工廠</strong>：集中建立代理並統一設定
- <strong>建造者模式</strong>：用於複雜代理設定的流暢 API
- <strong>單例模式</strong>：共用資源和設定管理
- <strong>相依性注入</strong>：鬆散耦合和可測試性

### 2. <strong>行為型模式</strong>

- <strong>策略模式</strong>：可互換的工具執行策略
- <strong>命令模式</strong>：封裝代理操作，並支援復原/重做
- <strong>觀察者模式</strong>：以事件為導向的代理生命週期管理
- <strong>範本方法</strong>：標準化代理執行工作流程

### 3. <strong>結構型模式</strong>

- <strong>介面卡模式</strong>：Microsoft Foundry (Responses API) 整合層
- <strong>裝飾者模式</strong>：增強代理功能
- <strong>外觀模式</strong>：簡化代理互動介面
- <strong>代理模式</strong>：透過延遲載入和快取提升效能

## 📚 .NET 設計原則

### SOLID 原則

- <strong>單一職責</strong>：每個元件都有一個明確用途
- **開放/封閉**：可擴充而無需修改
- <strong>里氏替換</strong>：以介面為基礎的工具實作
- <strong>介面隔離</strong>：專注且內聚的介面
- <strong>相依性反轉</strong>：依賴抽象，而非具體實作

### 整潔架構

- <strong>網域層</strong>：核心代理和工具抽象
- <strong>應用程式層</strong>：代理協調和工作流程
- <strong>基礎結構層</strong>：Microsoft Foundry (Responses API) 整合和外部服務
- <strong>表示層</strong>：使用者互動和回應格式設定

## 🔒 企業考量

### 安全性

- <strong>認證資料管理</strong>：透過 IConfiguration 安全地處理 API 金鑰
- <strong>輸入驗證</strong>：強型別和資料註釋驗證
- <strong>輸出淨化</strong>：安全的回應處理和篩選
- <strong>稽核記錄</strong>：全面追蹤操作

### 效能

- <strong>非同步模式</strong>：非封鎖 I/O 操作
- <strong>連線集區</strong>：有效管理 HTTP 用戶端
- <strong>快取</strong>：快取回應以提升效能
- <strong>資源管理</strong>：妥善處置及清理模式

### 延展性

- <strong>執行緒安全</strong>：支援並行執行代理
- <strong>資源集區</strong>：有效運用資源
- <strong>負載管理</strong>：速率限制和背壓處理
- <strong>監察</strong>：效能指標和健康狀態檢查

## 🚀 生產環境部署

- <strong>設定管理</strong>：環境專屬設定
- <strong>記錄策略</strong>：使用關聯 ID 的結構化記錄
- <strong>錯誤處理</strong>：全域例外狀況處理，並妥善復原
- <strong>監察</strong>：Application Insights 和效能計數器
- <strong>測試</strong>：單元測試、整合測試和負載測試模式

準備好使用 .NET 建立企業級智能代理了嗎？讓我們設計穩健的方案吧！🏢✨

## 🚀 開始使用

此範例中的代理會在處理序內執行。它們會呼叫專案 Responses API 進行模型推斷；它們並非 Foundry 中已註冊的代理版本。固定版本的 SDK 套件將部分 Responses 和工具類型標示為實驗性功能；範例會明確選擇啟用這些診斷。

### 先決條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更新版本
- 一個具備 Microsoft Foundry 專案和支援 Responses 的模型部署的 [Azure 訂用帳戶](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 使用 `az login` 登入

### 所需環境變數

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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

或使用 dotnet CLI：

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

如需完整程式碼，請參閱 [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->