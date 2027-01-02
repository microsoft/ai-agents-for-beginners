# 🎨 使用 Microsoft Foundry 的 Agentic 設計模式 (Responses API) (.NET)

## 📋 學習目標

此範例示範如何在 .NET 中使用 Microsoft Agent Framework，搭配 Microsoft Foundry (Responses API) 整合來建置智慧代理程式的企業級設計模式。您將學習可讓代理程式達到正式環境就緒、易於維護且可擴充的專業模式與架構方法。

### 企業設計模式

- 🏭 <strong>工廠模式</strong>: 透過相依性插入標準化代理程式建立流程
- 🔧 <strong>建構器模式</strong>: 流暢的代理程式設定與組態
- 🧵 <strong>執行緒安全模式</strong>: 並行對話管理
- 📋 <strong>存放庫模式</strong>: 有條理地管理工具與功能

## 🎯 .NET 專屬架構優勢

### 企業功能

- <strong>強型別</strong>: 編譯時驗證與 IntelliSense 支援
- <strong>相依性插入</strong>: 內建 DI 容器整合
- <strong>組態管理</strong>: IConfiguration 與 Options 模式
- **非同步/等待**: 一流的非同步程式設計支援

### 適用於正式環境的模式

- <strong>記錄整合</strong>: ILogger 與結構化記錄支援
- <strong>健康狀態檢查</strong>: 內建監控與診斷
- <strong>組態驗證</strong>: 使用資料註解進行強型別驗證
- <strong>錯誤處理</strong>: 結構化例外狀況管理

## 🔧 技術架構

### 核心 .NET 元件

- **Microsoft.Extensions.AI**: 統一的 AI 服務抽象
- **Microsoft.Agents.AI**: 企業級代理程式協調架構
- **Microsoft Foundry (Responses API)**: 高效能 API 用戶端模式
- <strong>組態系統</strong>: appsettings.json 與環境整合

### 設計模式實作

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ 展示的企業模式

### 1. <strong>建立型模式</strong>

- <strong>代理程式工廠</strong>: 集中建立代理程式並採用一致的組態
- <strong>建構器模式</strong>: 用於複雜代理程式組態的流暢 API
- <strong>單例模式</strong>: 共用資源與組態管理
- <strong>相依性插入</strong>: 鬆散耦合與可測試性

### 2. <strong>行為型模式</strong>

- <strong>策略模式</strong>: 可互換的工具執行策略
- <strong>命令模式</strong>: 封裝可復原的代理程式操作/重做
- <strong>觀察者模式</strong>: 以事件為基礎的代理程式生命週期管理
- <strong>樣板方法</strong>: 標準化的代理程式執行工作流程

### 3. <strong>結構型模式</strong>

- <strong>介面卡模式</strong>: Microsoft Foundry (Responses API) 整合層
- <strong>裝飾者模式</strong>: 擴充代理程式功能
- <strong>外觀模式</strong>: 簡化的代理程式互動介面
- <strong>代理模式</strong>: 透過延遲載入與快取提升效能

## 📚 .NET 設計原則

### SOLID 原則

- <strong>單一職責</strong>: 每個元件都有一個明確用途
- **開放/封閉**: 無須修改即可擴充
- <strong>里氏替換</strong>: 以介面為基礎的工具實作
- <strong>介面隔離</strong>: 精簡且內聚的介面
- <strong>相依性反轉</strong>: 依賴抽象，而非具體實作

### 整潔架構

- <strong>領域層</strong>: 核心代理程式與工具抽象
- <strong>應用程式層</strong>: 代理程式協調與工作流程
- <strong>基礎結構層</strong>: Microsoft Foundry (Responses API) 整合與外部服務
- <strong>展示層</strong>: 使用者互動與回應格式設定

## 🔒 企業級考量

### 安全性

- <strong>認證資料管理</strong>: 使用 IConfiguration 安全地處理 API 金鑰
- <strong>輸入驗證</strong>: 強型別與資料註解驗證
- <strong>輸出清理</strong>: 安全地處理及篩選回應
- <strong>稽核記錄</strong>: 全面追蹤作業

### 效能

- <strong>非同步模式</strong>: 非阻塞 I/O 作業
- <strong>連線集區</strong>: 有效管理 HTTP 用戶端
- <strong>快取</strong>: 快取回應以提升效能
- <strong>資源管理</strong>: 妥善處置與清理模式

### 可擴充性

- <strong>執行緒安全</strong>: 支援並行執行代理程式
- <strong>資源集區</strong>: 有效利用資源
- <strong>負載管理</strong>: 速率限制與背壓處理
- <strong>監控</strong>: 效能指標與健康狀態檢查

## 🚀 正式環境部署

- <strong>組態管理</strong>: 依環境設定的設定值
- <strong>記錄策略</strong>: 使用關聯識別碼進行結構化記錄
- <strong>錯誤處理</strong>: 全域例外狀況處理與適當復原
- <strong>監控</strong>: Application Insights 與效能計數器
- <strong>測試</strong>: 單元測試、整合測試與負載測試模式

準備好使用 .NET 建置企業級智慧代理程式了嗎？一起打造穩健的架構吧! 🏢✨

## 🚀 開始使用

此範例中的代理程式會在處理序內執行。它們會呼叫專案的 Responses API 進行模型推論；它們並非 Foundry 中已註冊的代理程式版本。固定版本的 SDK 套件將部分 Responses 與工具類型標示為實驗性功能；範例會明確選擇加入這些診斷。

### 必要條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更新版本
- 一個 [Azure 訂用帳戶](https://azure.microsoft.com/free/) 其中包含 Microsoft Foundry 專案與支援 Responses 的模型部署
- 以及 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 使用以下方式登入 `az login`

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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

或使用 dotnet CLI：

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

請參閱 [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) 以取得完整程式碼。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->