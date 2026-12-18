---
name: microsoft-docs
---
# Microsoft 文件

Microsoft 技術生態系的研究技能。涵蓋 learn.microsoft.com 及其外部的文件 (VS Code、GitHub、Aspire、Agent Framework 存放庫).

---

## 預設：Microsoft Learn MCP

使用這些工具處理 **learn.microsoft.com 上的所有內容** — Azure、.NET、M365、Power Platform、Agent Framework、Semantic Kernel、Windows 等。這是絕大多數 Microsoft 文件查詢的主要工具。

| 工具 | 用途 |
|------|---------|
| `microsoft_docs_search` | 搜尋 learn.microsoft.com — 概念、指南、教學課程、設定 |
| `microsoft_code_sample_search` | 尋找 Learn 文件中的可用程式碼片段。傳入 `language` (`python`, `csharp`等) 以獲得最佳結果 |
| `microsoft_docs_fetch` | 取得特定 URL 的完整頁面內容 (當搜尋摘要不足以提供所需資訊時) |

使用 `microsoft_docs_fetch` 在搜尋後使用，取得完整教學課程、所有設定選項，或在搜尋摘要遭截斷時使用。

---

## 例外情況：何時使用其他工具

下列類別的內容位於 **learn.microsoft.com 之外** 請改用指定的工具。

### Aspire — 使用 Aspire MCP Server (優先選用) 或 Context7

Aspire 文件位於 **aspire.dev**, 而非 Learn。最適合的工具取決於 Aspire CLI 版本：

**CLI 13.2+** (建議) — Aspire MCP server 內建文件搜尋工具：

| MCP 工具 | 說明 |
|----------|-------------|
| `list_docs` | 列出 aspire.dev 上所有可用的文件 |
| `search_docs` | 對 aspire.dev 內容進行加權詞彙搜尋 |
| `get_doc` | 依照 slug 擷取特定文件 |

這些工具隨 Aspire CLI 13.2 一同提供 ([PR #14028](https://github.com/microsoft/aspire/pull/14028))。更新方式： `aspire update --self --channel daily`.

**CLI 13.1** — MCP server 提供整合項目查詢功能 (`list_integrations`, `get_integration_docs`) 但 <strong>不提供</strong> 文件搜尋。請改用 Context7：

| 程式庫 ID | 用途 |
|---|---|
| `/microsoft/aspire.dev` | 主要內容 — 指南、整合、CLI 參考、部署 |
| `/microsoft/aspire` | 執行階段原始碼 — API 內部細節、實作細節 |
| `/communitytoolkit/aspire` | 社群整合 — Go、Java、Node.js、Ollama |

### VS Code — 使用 Context7

VS Code 文件位於 **code.visualstudio.com**, 而非 Learn。

| 程式庫 ID | 用途 |
|---|---|
| `/websites/code_visualstudio` | 使用者文件 — 設定、功能、偵錯、遠端開發 |
| `/websites/code_visualstudio_api` | 擴充功能 API — webview、TreeView、命令、擴充點 |

### GitHub — 使用 Context7

GitHub 文件位於 **docs.github.com** 以及 **cli.github.com**.

| 程式庫 ID | 用途 |
|---|---|
| `/websites/github_en` | Actions、API、存放庫、安全性、管理、Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) 命令和旗標 |

### Agent Framework — 使用 Learn MCP + Context7

Agent Framework 教學課程位於 learn.microsoft.com (使用 `microsoft_docs_search`)），但 **GitHub 存放庫** 包含 API 層級的詳細資訊，通常比已發布的文件更新 — 特別是 DevUI REST API 參考、CLI 選項及 .NET 整合。

| 程式庫 ID | 用途 |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | 教學課程 — DevUI 指南、追蹤、工作流程協調 |
| `/microsoft/agent-framework` | API 詳細資訊 — DevUI REST 端點、CLI 旗標、驗證、.NET `AddDevUI`/`MapDevUI` |

**DevUI 提示:** 查詢 Learn 網站的來源，取得操作指南；接著查詢存放庫來源，取得 API 層級的詳細資訊 (端點結構描述、Proxy 設定、驗證權杖).

---

## Context7 設定

進行任何 Context7 查詢前，請先解析程式庫 ID (每個工作階段只需執行一次):

1. 呼叫 `mcp_context7_resolve-library-id` 並提供技術名稱
2. 呼叫 `mcp_context7_query-docs` 並提供取得的程式庫 ID 和具體查詢內容

---

## 撰寫有效的查詢

請具體說明 — 包含版本、意圖和語言：

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

包含上下文：
- <strong>版本</strong> （如相關） (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- <strong>任務意圖</strong> (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- <strong>語言</strong> （適用於多語言文件） (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->