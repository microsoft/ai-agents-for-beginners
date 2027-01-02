# 🔍 探索 Microsoft Agent Framework－基本代理程式 (.NET)

## 📋 學習目標

本範例透過在 .NET 中實作基本代理程式，探索 Microsoft Agent Framework 的基本概念。您將學習核心代理程式模式，並了解智慧代理程式如何在底層使用 C# 與 .NET 生態系運作。

### 您將了解

- 🏗️ <strong>代理程式架構</strong>: 了解 .NET 中 AI 代理程式的基本結構
- 🛠️ <strong>工具整合</strong>: 代理程式如何使用外部函式擴充功能  
- 💬 <strong>對話流程</strong>: 透過工作階段管理多輪對話與上下文
- 🔧 <strong>設定模式</strong>: 在 .NET 中設定與管理代理程式的最佳做法

## 🎯 涵蓋的核心概念

### 代理程式框架原則

- <strong>自主性</strong>: 代理程式如何使用 .NET AI 抽象概念自行做出決策
- <strong>反應性</strong>: 回應環境變化與使用者輸入
- <strong>主動性</strong>: 根據目標與上下文主動採取行動
- <strong>社交能力</strong>: 透過代理程式工作階段以自然語言互動

### 技術元件

- **AIAgent**: 核心代理程式協調與對話管理 (.NET)
- <strong>工具函式</strong>: 使用 C 擴充代理程式功能# 方法與屬性
- **Microsoft Foundry 整合**: 透過 Microsoft Foundry Responses API 運用語言模型
- <strong>安全設定</strong>: 以環境為基礎的端點管理

## 🔧 技術堆疊

### 核心技術

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) 整合
- Azure.AI.Projects 用戶端模式
- 從處理程序環境進行環境式設定

### 代理程式功能

- 自然語言理解與生成
- 使用 C 進行函式呼叫與工具使用# 屬性
- 透過對話工作階段提供具備上下文感知能力的回應
- 採用相依性插入模式的可擴充架構

## 📚 框架比較

本範例展示 Microsoft Agent Framework 的做法，並與其他代理程式框架進行比較：

| 功能 | Microsoft Agent Framework | 其他框架 |
|---------|-------------------------|------------------|
| <strong>整合</strong> | 原生 Microsoft 生態系 | 相容性不一 |
| <strong>簡易性</strong> | 簡潔直覺的 API | 設定通常較複雜 |
| <strong>可擴充性</strong> | 輕鬆整合工具 | 視框架而定 |
| <strong>適用於企業</strong> | 專為正式環境打造 | 依框架而異 |

## 🚀 開始使用

此範例中的代理程式會在處理程序內執行。它們會呼叫專案的 Responses API 進行模型推論；它們並非 Foundry 中已註冊的代理程式版本。指定版本的 SDK 套件將部分 Responses 與工具類型標示為實驗性功能；範例會明確啟用這些診斷。

### 必要條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更新版本
- 一個 [Azure 訂用帳戶](https://azure.microsoft.com/free/) 其中包含 Microsoft Foundry 專案，以及支援 Responses 的模型部署
- Azure [CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 請使用以下命令登入 `az login`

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

或使用 dotnet CLI：

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

請參閱 [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) 完整程式碼。

## 🎓 重點摘要

1. <strong>代理程式架構</strong>: Microsoft Agent Framework 提供簡潔且具型別安全性的方式，讓您在 .NET 中建置 AI 代理程式
2. <strong>工具整合</strong>: 以 `[Description]` 屬性修飾的函式會成為代理程式可用的工具
3. <strong>對話上下文</strong>: 工作階段管理可啟用具備完整上下文感知能力的多輪對話
4. <strong>設定管理</strong>: 環境變數與安全的認證處理遵循 .NET 最佳做法
5. **Microsoft Foundry Responses API**: 代理程式透過 Azure.AI.Projects SDK 使用 Microsoft Foundry Responses API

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