---
name: microsoft-docs
---
# Microsoft 文档

面向 Microsoft 技术生态系统的研究技能。涵盖 learn.microsoft.com 以及其外部的文档 (VS Code、GitHub、Aspire、Agent Framework 代码库).

---

## 默认：Microsoft Learn MCP

使用这些工具来查询 **learn.microsoft.com 上的所有内容** — Azure、.NET、M365、Power Platform、Agent Framework、Semantic Kernel、Windows 等。这是绝大多数 Microsoft 文档查询的首选工具。

| 工具 | 用途 |
|------|---------|
| `microsoft_docs_search` | 搜索 learn.microsoft.com — 概念、指南、教程、配置 |
| `microsoft_code_sample_search` | 查找 Learn 文档中的可用代码片段。传入 `language` (`python`, `csharp`等) 以获得最佳结果 |
| `microsoft_docs_fetch` | 获取指定 URL 的完整页面内容 (当搜索摘要不够用时) |

使用 `microsoft_docs_fetch` 在搜索后使用，以便获取完整教程、所有配置选项，或在搜索摘要被截断时使用。

---

## 例外情况：何时使用其他工具

以下类别的内容位于 <strong>之外</strong> 应改用指定的工具。

### Aspire — 使用 Aspire MCP Server (首选) 或 Context7

Aspire 文档位于 **aspire.dev**, 而非 Learn。最佳工具取决于你的 Aspire CLI 版本：

**CLI 13.2+** (推荐) — Aspire MCP 服务器内置了文档搜索工具：

| MCP 工具 | 描述 |
|----------|-------------|
| `list_docs` | 列出 aspire.dev 上所有可用文档 |
| `search_docs` | 对 aspire.dev 内容进行加权词汇搜索 |
| `get_doc` | 按 slug 获取指定文档 |

这些工具已随 Aspire CLI 13.2 一同发布 ([PR #14028](https://github.com/microsoft/aspire/pull/14028))。更新方法： `aspire update --self --channel daily`.

**CLI 13.1** — MCP 服务器提供集成查询功能 (`list_integrations`, `get_integration_docs`) 但 <strong>不提供</strong> 文档搜索。请改用 Context7：

| 库 ID | 用途 |
|---|---|
| `/microsoft/aspire.dev` | 主要内容 — 指南、集成、CLI 参考、部署 |
| `/microsoft/aspire` | 运行时源代码 — API 内部机制、实现细节 |
| `/communitytoolkit/aspire` | 社区集成 — Go、Java、Node.js、Ollama |

### VS Code — 使用 Context7

VS Code 文档位于 **code.visualstudio.com**, 而非 Learn。

| 库 ID | 用途 |
|---|---|
| `/websites/code_visualstudio` | 用户文档 — 设置、功能、调试、远程开发 |
| `/websites/code_visualstudio_api` | 扩展 API — Webview、TreeView、命令、贡献点 |

### GitHub — 使用 Context7

GitHub 文档位于 **docs.github.com** 和 **cli.github.com**.

| 库 ID | 用途 |
|---|---|
| `/websites/github_en` | Actions、API、仓库、安全、管理、Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) 命令和标志 |

### Agent Framework — 使用 Learn MCP + Context7

Agent Framework 教程位于 learn.microsoft.com (使用 `microsoft_docs_search`)，但 **GitHub 代码库** 包含 API 级别的详细信息，且往往比已发布的文档更新 — 尤其是 DevUI REST API 参考、CLI 选项和 .NET 集成。

| 库 ID | 用途 |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | 教程 — DevUI 指南、跟踪、工作流编排 |
| `/microsoft/agent-framework` | API 详细信息 — DevUI REST 端点、CLI 标志、身份验证、.NET `AddDevUI`/`MapDevUI` |

**DevUI 提示:** 查询 Learn 网站源以获取操作指南，再查询代码库源以了解 API 级别的具体信息 (端点架构、代理配置、身份验证令牌).

---

## Context7 设置

对于任何 Context7 查询，请先解析库 ID (每个会话只需一次):

1. 调用 `mcp_context7_resolve-library-id` 并提供技术名称
2. 调用 `mcp_context7_query-docs` 并提供返回的库 ID 和具体查询

---

## 编写有效查询

请具体说明 — 包括版本、意图和语言：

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

提供上下文：
- <strong>版本</strong> （如适用） (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- <strong>任务意图</strong> (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- <strong>语言</strong> （适用于多语言文档） (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->