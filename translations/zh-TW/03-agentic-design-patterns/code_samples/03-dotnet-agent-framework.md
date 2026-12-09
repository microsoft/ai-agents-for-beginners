# 🎨 使用 Microsoft Foundry (Responses API) 的代理式設計模式 (.NET)

## 📋 學習目標

此範例示範如何在 .NET 中使用 Microsoft Agent Framework，並整合 Microsoft Foundry (Responses API)，以建置智慧代理的企業級設計模式。您將了解專業模式與架構方法，讓代理具備正式環境所需的穩定性、易維護性與擴充性。

### 企業級設計模式

- 🏭 <strong>工廠模式</strong>：透過相依性插入標準化建立代理
- 🔧 <strong>建構器模式</strong>：以流暢介面設定與配置代理
- 🧵 <strong>執行緒安全模式</strong>：並行管理對話
- 📋 <strong>存放庫模式</strong>：有條理地管理工具與功能

## 🎯 .NET 專屬的架構優勢

### 企業功能

- <strong>強型別</strong>：編譯時期驗證與 IntelliSense 支援
- <strong>相依性插入</strong>：內建 DI 容器整合
- <strong>組態管理</strong>：IConfiguration 與 Options 模式
- **Async/Await**：一流的非同步程式設計支援

### 可供正式環境使用的模式

- <strong>記錄整合</strong>：支援 ILogger 與結構化記錄
- <strong>健康狀態檢查</strong>：內建監控與診斷功能
- <strong>組態驗證</strong>：透過資料註解實現強型別
- <strong>錯誤處理</strong>：結構化例外狀況管理

## 🔧 技術架構

### .NET 核心元件

- **Microsoft.Extensions.AI**：統一的 AI 服務抽象
- **Microsoft.Agents.AI**：企業級代理協調框架
- **Microsoft Foundry (Responses API)**：高效能 API 用戶端模式
- <strong>組態系統</strong>：appsettings.json 與環境整合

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

- <strong>代理工廠</strong>：集中建立代理並採用一致的組態
- <strong>建構器模式</strong>：以流暢 API 設定複雜的代理組態
- <strong>單例模式</strong>：管理共用資源與組態
- <strong>相依性插入</strong>：降低耦合並提升可測試性

### 2. <strong>行為型模式</strong>

- <strong>策略模式</strong>：可互換的工具執行策略
- <strong>命令模式</strong>：封裝代理操作並支援復原/重做
- <strong>觀察者模式</strong>：以事件為基礎管理代理生命週期
- <strong>樣板方法</strong>：標準化代理執行工作流程

### 3. <strong>結構型模式</strong>

- <strong>配接器模式</strong>：Microsoft Foundry (Responses API) 整合層
- <strong>裝飾者模式</strong>：增強代理功能
- <strong>外觀模式</strong>：簡化代理互動介面
- <strong>代理模式</strong>：透過延遲載入與快取提升效能

## 📚 .NET 設計原則

### SOLID 原則

- <strong>單一職責</strong>：每個元件都有明確的單一用途
- <strong>開放封閉</strong>：無須修改即可擴充
- <strong>里氏替換</strong>：以介面為基礎實作工具
- <strong>介面隔離</strong>：專注且內聚的介面
- <strong>相依性反轉</strong>：依賴抽象而非具體實作

### 整潔架構

- <strong>網域層</strong>：代理與工具的核心抽象
- <strong>應用程式層</strong>：代理協調與工作流程
- <strong>基礎結構層</strong>：Microsoft Foundry (Responses API) 整合與外部服務
- <strong>呈現層</strong>：使用者互動與回應格式設定

## 🔒 企業級考量

### 安全性

- <strong>認證資訊管理</strong>：使用 IConfiguration 安全處理 API 金鑰
- <strong>輸入驗證</strong>：強型別與資料註解驗證
- <strong>輸出清理</strong>：安全處理與篩選回應
- <strong>稽核記錄</strong>：全面追蹤作業

### 效能

- <strong>非同步模式</strong>：非阻塞 I/O 作業
- <strong>連線集區</strong>：有效管理 HTTP 用戶端
- <strong>快取</strong>：快取回應以提升效能
- <strong>資源管理</strong>：妥善處置與清除模式

### 擴充性

- <strong>執行緒安全</strong>：支援並行執行代理
- <strong>資源集區</strong>：有效運用資源
- <strong>負載管理</strong>：速率限制與反壓處理
- <strong>監控</strong>：效能指標與健康狀態檢查

## 🚀 正式環境部署

- <strong>組態管理</strong>：依環境設定不同組態
- <strong>記錄策略</strong>：使用關聯識別碼進行結構化記錄
- <strong>錯誤處理</strong>：透過適當的復原機制進行全域例外狀況處理
- <strong>監控</strong>：Application Insights 與效能計數器
- <strong>測試</strong>：單元測試、整合測試與負載測試模式

準備好使用 .NET 建置企業級智慧代理了嗎？讓我們設計出穩健的架構！🏢✨

## 🚀 開始使用

此範例中的代理會在處理序內執行。它們會呼叫專案 Responses API 進行模型推論；它們並非在 Foundry 中註冊的代理版本。釘選的 SDK 套件將部分 Responses 與工具類型標示為實驗性；範例會明確選擇啟用這些診斷項目。

### 先決條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更新版本
- 具備 Microsoft Foundry 專案及支援 Responses 的模型部署項目的 [Azure 訂用帳戶](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 使用 `az login` 登入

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

完整程式碼請參閱 [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->