# 🔍 探索 Microsoft Agent Framework - 基本代理程式 (.NET)

## 📋 學習目標

本範例透過在 .NET 中實作基本代理程式，探索 Microsoft Agent Framework 的基本概念。你將了解核心代理模式，並透過 C# 以及 .NET 生態系統，了解智能代理程式的內部運作方式。

### 你將了解的內容

- 🏗️ <strong>代理程式架構</strong>: 了解 .NET 中 AI 代理程式的基本結構
- 🛠️ <strong>工具整合</strong>: 代理程式如何使用外部函式擴展功能  
- 💬 <strong>對話流程</strong>: 使用工作階段管理多輪對話及其上下文
- 🔧 <strong>設定模式</strong>: .NET 中代理程式設定和管理的最佳做法

## 🎯 涵蓋的關鍵概念

### 代理框架原則

- <strong>自主性</strong>: 了解代理程式如何使用 .NET AI 抽象概念獨立作出決策
- <strong>反應能力</strong>: 回應環境變化和使用者輸入
- <strong>主動性</strong>: 根據目標和上下文主動採取行動
- <strong>社交能力</strong>: 透過代理程式工作階段以自然語言互動

### 技術元件

- **AIAgent**: 核心代理程式協調和對話管理 (.NET)
- <strong>工具函式</strong>: 擴展代理程式功能的方式包括 C# 方法和屬性
- **Microsoft Foundry 整合**: 透過 Microsoft Foundry Responses API 使用語言模型
- <strong>安全設定</strong>: 以環境為基礎的端點管理

## 🔧 技術堆疊

### 核心技術

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) 整合
- Azure.AI.Projects 用戶端模式
- 從程序環境進行以環境為基礎的設定

### 代理程式功能

- 自然語言理解和生成
- 函式呼叫和工具使用方式，包括 C# 屬性
- 透過對話工作階段提供具上下文感知能力的回應
- 採用相依性注入模式的可擴展架構

## 📚 框架比較

本範例展示 Microsoft Agent Framework 的做法，並與其他代理框架作比較：

| 功能 | Microsoft Agent Framework | 其他框架 |
|---------|-------------------------|------------------|
| <strong>整合</strong> | 原生 Microsoft 生態系統 | 相容性各異 |
| <strong>簡潔性</strong> | 簡潔直觀的 API | 設定通常較複雜 |
| <strong>可擴展性</strong> | 輕鬆整合工具 | 視乎框架而定 |
| <strong>適用於企業</strong> | 專為正式環境而建 | 因框架而異 |

## 🚀 開始使用

此範例中的代理程式會在程序內執行。它們會呼叫專案 Responses API 進行模型推論；它們並非 Foundry 中已註冊的代理程式版本。已固定版本的 SDK 套件將部分 Responses 和工具類型標示為實驗性功能；範例會明確選擇啟用相關診斷。

### 先決條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更新版本
- 一個 [Azure 訂用帳戶](https://azure.microsoft.com/free/) 其中包含 Microsoft Foundry 專案及支援 Responses 的模型部署
- 請 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 使用以下指令登入 `az login`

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

若要執行程式碼範例，

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

或使用 dotnet CLI：

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

請參閱 [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) 以查看完整程式碼。

## 🎓 重點摘要

1. <strong>代理程式架構</strong>: Microsoft Agent Framework 提供簡潔且具型別安全性的方式，讓你在 .NET 中建置 AI 代理程式
2. <strong>工具整合</strong>: 以以下項目裝飾的函式： `[Description]` 屬性會成為代理程式可用的工具
3. <strong>對話上下文</strong>: 工作階段管理可支援具備完整上下文感知能力的多輪對話
4. <strong>設定管理</strong>: 環境變數和安全憑證處理遵循 .NET 最佳做法
5. **Microsoft Foundry Responses API**: 代理程式透過 Azure.AI.Projects SDK 使用 Microsoft Foundry Responses API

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