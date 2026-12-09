# 🌍 使用 Microsoft Agent Framework 的 AI 旅遊代理程式 (.NET)

## 📋 情境概觀

此範例示範如何使用 Microsoft Agent Framework for .NET 建立智慧旅遊規劃代理程式。代理程式可以自動為世界各地隨機選出的目的地產生個人化的一日遊行程。

### 主要功能：

- 🎲 <strong>隨機選擇目的地</strong>: 使用自訂工具挑選度假地點
- 🗺️ <strong>智慧行程規劃</strong>: 建立詳細的逐日行程
- 🔄 <strong>即時串流</strong>: 支援即時回應和串流回應
- 🛠️ <strong>自訂工具整合</strong>: 示範如何擴充代理程式的功能

## 🔧 技術架構

### 核心技術

- **Microsoft Agent Framework**: 用於開發 AI 代理程式的最新 .NET 實作
- **Microsoft Foundry (Responses API)**: 使用 Microsoft Foundry Responses API 進行模型推論
- **Azure Identity**: 透過以下方式安全登入： `AzureCliCredential` (`az login`)
- <strong>安全組態</strong>: 根據環境管理端點

### 主要元件

1. **AIAgent**: 處理對話流程的主要代理程式協調元件
2. <strong>自訂工具</strong>: `GetRandomDestination()` 供代理程式使用的函式
3. **Responses 用戶端**: 以 Microsoft Foundry Responses 為基礎的對話介面
4. <strong>串流支援</strong>: 即時產生回應的功能

### 整合模式

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 開始使用

此範例中的代理程式在程序內執行。它們會呼叫專案的 Responses API 進行模型推論，並非在 Foundry 中註冊的代理程式版本。固定版本的 SDK 套件將部分 Responses 和工具類型標記為實驗性；這些範例會明確啟用相關診斷。

### 先決條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更新版本
- 一個 [Azure 訂用帳戶](https://azure.microsoft.com/free/) ，其中包含 Microsoft Foundry 專案及支援 Responses 的模型部署
- 使用 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 執行以下命令登入： `az login`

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

若要執行程式碼範例：

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

或使用 dotnet CLI：

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

請參閱 [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) 以取得完整程式碼。

## 🎓 重點摘要

1. <strong>代理程式架構</strong>: Microsoft Agent Framework 提供簡潔且具型別安全性的方法，讓您在 .NET 中建立 AI 代理程式
2. <strong>工具整合</strong>: 函式若以 `[Description]` 屬性標註，便會成為代理程式可用的工具
3. <strong>組態管理</strong>: 環境變數和安全認證處理遵循 .NET 最佳做法
4. **Microsoft Foundry Responses API**: 代理程式透過 Azure.AI.Projects SDK 使用 Microsoft Foundry Responses API

## 🔗 其他資源

- [Microsoft Agent Framework 文件](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET 單一檔案應用程式](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->