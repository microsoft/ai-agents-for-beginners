# 🌍 使用 Microsoft Agent Framework 的 AI 旅行代理程式 (.NET)

## 📋 情境概覽

此範例示範如何使用 Microsoft Agent Framework for .NET 建立智能旅行規劃代理程式。此代理程式可自動為世界各地的隨機目的地產生個人化一日遊行程。

### 主要功能：

- 🎲 <strong>隨機選擇目的地</strong>: 使用自訂工具挑選度假地點
- 🗺️ <strong>智能行程規劃</strong>: 建立詳細的逐日行程
- 🔄 <strong>即時串流</strong>: 同時支援即時及串流回應
- 🛠️ <strong>自訂工具整合</strong>: 示範如何擴展代理程式的功能

## 🔧 技術架構

### 核心技術

- **Microsoft Agent Framework**: 用於 AI 代理程式開發的最新 .NET 實作
- **Microsoft Foundry (Responses API)**: 使用 Microsoft Foundry Responses API 進行模型推論
- **Azure Identity**: 透過以下方式安全登入 `AzureCliCredential` (`az login`)
- <strong>安全組態</strong>: 根據環境管理端點

### 主要元件

1. **AIAgent**: 負責處理對話流程的主要代理程式協調器
2. <strong>自訂工具</strong>: `GetRandomDestination()` 可供代理程式使用的 function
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

此範例中的代理程式會在程序內執行。它們會呼叫專案的 Responses API 進行模型推論；它們並非在 Foundry 中註冊的代理程式版本。固定版本的 SDK 套件將部分 Responses 和工具類型標示為實驗性；範例會明確啟用這些診斷訊息。

### 必要條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更新版本
- 一個 [Azure 訂用帳戶](https://azure.microsoft.com/free/) 其中包含 Microsoft Foundry 專案及支援 Responses 的模型部署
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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

或使用 dotnet CLI：

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

請參閱 [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) 以查看完整程式碼。

## 🎓 重點摘要

1. <strong>代理程式架構</strong>: Microsoft Agent Framework 提供簡潔且具型別安全性的方式，讓您在 .NET 中建立 AI 代理程式
2. <strong>工具整合</strong>: 以 `[Description]` 屬性裝飾的函式會成為代理程式可用的工具
3. <strong>組態管理</strong>: 環境變數和安全憑證處理遵循 .NET 最佳做法
4. **Microsoft Foundry Responses API**: 代理程式透過 Azure.AI.Projects SDK 使用 Microsoft Foundry Responses API

## 🔗 其他資源

- [Microsoft Agent Framework 文件](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET 單一檔案應用程式](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->