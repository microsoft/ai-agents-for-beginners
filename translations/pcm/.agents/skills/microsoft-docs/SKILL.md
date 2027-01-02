---
name: microsoft-docs
description: Search official Microsoft documentation make you find concepts, tutorials,
  and code examples for Azure, .NET, Agent Framework, Aspire, VS Code, GitHub, and
  more. E dey use Microsoft Learn MCP by default, plus Context7 and Aspire MCP for
  content wey dey outside learn.microsoft.com.
---
# Microsoft Docs

Research skill for Microsoft technology ecosystem. E cover learn.microsoft.com and documentation wey dey outside am (VS Code, GitHub, Aspire, Agent Framework repos).

---

## Wetin to use by default: Microsoft Learn MCP

Use dis tools for **everything wey dey learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows, and more. Na dis be di main tool for most Microsoft documentation questions.

| Tool | Purpose |
|------|---------|
| `microsoft_docs_search` | Search learn.microsoft.com — concepts, guides, tutorials, configuration |
| `microsoft_code_sample_search` | Find working code snippets from Learn docs. Pass `language` (`python`, `csharp`, and so on.) to get di best results |
| `microsoft_docs_fetch` | Get full page content from one specific URL (when search excerpts no reach) |

Use `microsoft_docs_fetch` after search when you need complete tutorials, all config options, or when search excerpts cut off.

---

## Exceptions: When to Use Other Tools

Di categories wey follow dey **outside** learn.microsoft.com. Use di tool wey dem specify instead.

### Aspire — Use Aspire MCP Server (wey dem prefer) or Context7

Aspire docs dey for **aspire.dev**, no be Learn. Di best tool depend on your Aspire CLI version:

**CLI 13.2+** (wey dem recommend) — Di Aspire MCP server get built-in docs search tools:

| MCP Tool | Description |
|----------|-------------|
| `list_docs` | E list all documentation wey dey available from aspire.dev |
| `search_docs` | Weighted lexical search across aspire.dev content |
| `get_doc` | E retrieve one specific document by slug |

Dem include dis ones for Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). To update: `aspire update --self --channel daily`.

**CLI 13.1** — Di MCP server dey provide integration lookup (`list_integrations`, `get_integration_docs`) but **e no get** docs search. Use Context7 instead:

| Library ID | Use for |
|---|---|
| `/microsoft/aspire.dev` | Main one — guides, integrations, CLI reference, deployment |
| `/microsoft/aspire` | Runtime source — API internals, implementation details |
| `/communitytoolkit/aspire` | Community integrations — Go, Java, Node.js, Ollama |

### VS Code — Use Context7

VS Code docs dey for **code.visualstudio.com**, no be Learn.

| Library ID | Use for |
|---|---|
| `/websites/code_visualstudio` | User docs — settings, features, debugging, remote dev |
| `/websites/code_visualstudio_api` | Extension API — webviews, TreeViews, commands, contribution points |

### GitHub — Use Context7

GitHub docs dey for **docs.github.com** and **cli.github.com**.

| Library ID | Use for |
|---|---|
| `/websites/github_en` | Actions, API, repos, security, admin, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) commands and flags |

### Agent Framework — Use Learn MCP + Context7

Agent Framework tutorials dey for learn.microsoft.com (use `microsoft_docs_search`), but di **GitHub repo** get API-level details wey dey often ahead of published docs — especially DevUI REST API reference, CLI options, and .NET integration.

| Library ID | Use for |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Tutorials — DevUI guides, tracing, workflow orchestration |
| `/microsoft/agent-framework` | API detail — DevUI REST endpoints, CLI flags, auth, .NET `AddDevUI`/`MapDevUI` |

**DevUI tip:** Ask di Learn website source for how-to guides, then ask di repo source for API-level details (endpoint schemas, proxy config, auth tokens).

---

## Context7 Setup

For any Context7 query, resolve di library ID first (once for each session):

1. Call `mcp_context7_resolve-library-id` with di technology name
2. Call `mcp_context7_query-docs` with di returned library ID and one specific query

---

## Writing Effective Queries

Make am specific — include version, intent, and language:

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

Include context:
- **Version** when e matter (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Task intent** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Language** for docs wey cover many programming languages (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->