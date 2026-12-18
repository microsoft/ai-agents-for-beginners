# 🎨 使用 Microsoft Foundry 的智能代理設計模式 (Responses API) (.NET)

## 📋 學習目標

此範例示範如何在 .NET 中使用 Microsoft Agent Framework 和 Microsoft Foundry，建構智能代理的企業級設計模式 (Responses API) 整合。你將學習可令智能代理具備正式環境所需的穩定性、易於維護及可擴展性的專業模式和架構方法。

### 企業設計模式

- 🏭 <strong>工廠模式</strong>: 透過相依性注入標準化智能代理建立流程
- 🔧 <strong>建構器模式</strong>: 以流暢方式設定及配置智能代理
- 🧵 <strong>執行緒安全模式</strong>: 並行對話管理
- 📋 <strong>儲存庫模式</strong>: 有條理地管理工具和功能

## 🎯 .NET 專屬的架構優勢

### 企業功能

- <strong>強型別</strong>: 編譯時驗證及 IntelliSense 支援
- <strong>相依性注入</strong>: 內置 DI 容器整合
- <strong>設定管理</strong>: IConfiguration 和 Options 模式
- **Async/Await**: 原生支援非同步程式設計

### 適用於正式環境的模式

- <strong>記錄整合</strong>: 支援 ILogger 和結構化記錄
- <strong>健康狀態檢查</strong>: 內置監察和診斷功能
- <strong>設定驗證</strong>: 透過資料註釋實現強型別
- <strong>錯誤處理</strong>: 結構化例外狀況管理

## 🔧 技術架構

### 核心 .NET 元件

- **Microsoft.Extensions.AI**: 統一的 AI 服務抽象
- **Microsoft.Agents.AI**: 企業級智能代理協調框架
- **Microsoft Foundry (Responses API)**: 高效能 API 用戶端模式
- <strong>設定系統</strong>: appsettings.json 和環境整合

### 設計模式實作

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ 示範的企業模式

### 1. <strong>建立型模式</strong>

- <strong>智能代理工廠</strong>: 集中建立智能代理，並套用一致的設定
- <strong>建構器模式</strong>: 用於複雜智能代理設定的流暢 API
- <strong>單例模式</strong>: 共用資源和設定管理
- <strong>相依性注入</strong>: 鬆散耦合，易於測試

### 2. <strong>行為型模式</strong>

- <strong>策略模式</strong>: 可互換的工具執行策略
- <strong>命令模式</strong>: 封裝智能代理操作，並支援復原/重做
- <strong>觀察者模式</strong>: 由事件驅動的智能代理生命週期管理
- <strong>範本方法</strong>: 標準化的智能代理執行工作流程

### 3. <strong>結構型模式</strong>

- <strong>轉接器模式</strong>: Microsoft Foundry (Responses API) 整合層
- <strong>裝飾器模式</strong>: 擴充智能代理功能
- <strong>外觀模式</strong>: 簡化的智能代理互動介面
- <strong>代理模式</strong>: 透過延遲載入和快取提升效能

## 📚 .NET 設計原則

### SOLID 原則

- <strong>單一責任</strong>: 每個元件都有一個明確用途
- **開放/封閉**: 無需修改即可擴充
- <strong>里氏替換</strong>: 以介面為基礎的工具實作
- <strong>介面隔離</strong>: 精簡且內聚的介面
- <strong>相依性反轉</strong>: 依賴抽象，而非具體實作

### 整潔架構

- <strong>領域層</strong>: 核心智能代理和工具抽象
- <strong>應用程式層</strong>: 智能代理協調和工作流程
- <strong>基礎架構層</strong>: Microsoft Foundry (Responses API) 整合及外部服務
- <strong>展示層</strong>: 使用者互動和回應格式設定

## 🔒 企業考量

### 安全性

- <strong>認證資料管理</strong>: 使用 IConfiguration 安全地處理 API 金鑰
- <strong>輸入驗證</strong>: 強型別及資料註釋驗證
- <strong>輸出清理</strong>: 安全地處理及篩選回應
- <strong>稽核記錄</strong>: 全面追蹤操作

### 效能

- <strong>非同步模式</strong>: 非阻塞 I/O 操作
- <strong>連線集區</strong>: 有效管理 HTTP 用戶端
- <strong>快取</strong>: 快取回應以提升效能
- <strong>資源管理</strong>: 妥善處置和清理模式

### 可擴展性

- <strong>執行緒安全</strong>: 支援並行執行智能代理
- <strong>資源集區</strong>: 有效運用資源
- <strong>負載管理</strong>: 速率限制和背壓處理
- <strong>監察</strong>: 效能指標和健康狀態檢查

## 🚀 正式環境部署

- <strong>設定管理</strong>: 特定環境的設定
- <strong>記錄策略</strong>: 使用關聯 ID 進行結構化記錄
- <strong>錯誤處理</strong>: 全域例外狀況處理及妥善復原
- <strong>監察</strong>: Application Insights 和效能計數器
- <strong>測試</strong>: 單元測試、整合測試和負載測試模式

準備好使用 .NET 建構企業級智能代理了嗎？讓我們設計一個穩健的架構! 🏢✨

## 🚀 開始使用

此範例中的智能代理會在處理程序內執行。它們會呼叫專案的 Responses API 進行模型推論；它們並非在 Foundry 中註冊的智能代理版本。指定版本的 SDK 套件會將部分 Responses 和工具類型標記為實驗性；範例會明確啟用這些診斷訊息。

### 先決條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更新版本
- 一個 [Azure 訂用帳戶](https://azure.microsoft.com/free/) 並有一個 Microsoft Foundry 專案及支援 Responses 的模型部署
- 使用 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 登入方式： `az login`

### 必要環境變數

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

如要執行程式碼範例，

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

或使用 dotnet CLI：

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

請參閱 [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) 以查看完整程式碼。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->