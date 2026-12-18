---
name: microsoft-docs
---
# Microsoft Docs

Microsoft ತಂತ್ರಜ್ಞಾನ ಪರಿಸರ ವ್ಯವಸ್ಥೆಗಾಗಿ ಸಂಶೋಧನಾ ಕೌಶಲ್ಯ. learn.microsoft.com ಮತ್ತು ಅದರ ಹೊರಗೆ ಇರುವ ದಸ್ತಾವೇಜುಗಳನ್ನು ಒಳಗೊಂಡಿದೆ (VS Code, GitHub, Aspire, Agent Framework ರೆಪೊಗಳು).

---

## ಡೀಫಾಲ್ಟ್: Microsoft Learn MCP

ಇವುಗಳನ್ನು ಬಳಸಿ **learn.microsoft.com ನಲ್ಲಿರುವ ಎಲ್ಲ ವಿಷಯಗಳಿಗಾಗಿ** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows ಮತ್ತು ಇನ್ನಷ್ಟು. Microsoft ದಸ್ತಾವೇಜುಗಳ ಬಹುತೇಕ ಎಲ್ಲ ಪ್ರಶ್ನೆಗಳಿಗೆ ಇದೇ ಪ್ರಾಥಮಿಕ ಸಾಧನವಾಗಿದೆ.

| ಸಾಧನ | ಉದ್ದೇಶ |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.com ನಲ್ಲಿ ಪರಿಕಲ್ಪನೆಗಳು, ಮಾರ್ಗದರ್ಶಿಗಳು, ಟ್ಯುಟೋರಿಯಲ್‌ಗಳು ಮತ್ತು ಕಾನ್ಫಿಗರೇಶನ್‌ಗಳನ್ನು ಹುಡುಕಿ |
| `microsoft_code_sample_search` | Learn ದಸ್ತಾವೇಜುಗಳಿಂದ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಕೋಡ್ ತುಣುಕುಗಳನ್ನು ಹುಡುಕಿ. ಉತ್ತಮ ಫಲಿತಾಂಶಗಳಿಗಾಗಿ `language` (`python`, `csharp`, ಇತ್ಯಾದಿ.) ಉತ್ತಮ ಫಲಿತಾಂಶಗಳಿಗಾಗಿ |
| `microsoft_docs_fetch` | ನಿರ್ದಿಷ್ಟ URL ನಿಂದ ಪೂರ್ಣ ಪುಟದ ವಿಷಯವನ್ನು ಪಡೆಯಿರಿ (ಹುಡುಕಾಟದ ಸಾರಾಂಶಗಳು ಸಾಕಾಗದಿದ್ದಾಗ) |

ಬಳಸಿ `microsoft_docs_fetch` ಪೂರ್ಣ ಟ್ಯುಟೋರಿಯಲ್‌ಗಳು ಅಥವಾ ಎಲ್ಲಾ ಕಾನ್ಫಿಗರೇಶನ್ ಆಯ್ಕೆಗಳು ಬೇಕಾದಾಗ, ಇಲ್ಲವೇ ಹುಡುಕಾಟದ ಸಾರಾಂಶಗಳು ಮೊಟಕುಗೊಂಡಾಗ ಹುಡುಕಾಟದ ನಂತರ ಬಳಸಿ.

---

## ವಿನಾಯಿತಿಗಳು: ಇತರ ಸಾಧನಗಳನ್ನು ಯಾವಾಗ ಬಳಸಬೇಕು

ಕೆಳಗಿನ ವರ್ಗಗಳು **ಹೊರಗೆ** ಇರುತ್ತವೆ. ಬದಲಿಗೆ ಸೂಚಿಸಿದ ಸಾಧನವನ್ನು ಬಳಸಿ.

### Aspire — Aspire MCP Server ಬಳಸಿ (ಆದ್ಯತೆಯ) ಅಥವಾ Context7

Aspire ದಸ್ತಾವೇಜುಗಳು **aspire.dev ನಲ್ಲಿ**, ಇವೆ; ಉತ್ತಮ ಸಾಧನವು ನಿಮ್ಮ Aspire CLI ಆವೃತ್ತಿಯನ್ನು ಅವಲಂಬಿಸಿರುತ್ತದೆ:

**CLI 13.2+** (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ) — Aspire MCP server ನಲ್ಲಿ ಅಂತರ್ನಿರ್ಮಿತ ದಸ್ತಾವೇಜು ಹುಡುಕಾಟ ಸಾಧನಗಳಿವೆ:

| MCP ಸಾಧನ | ವಿವರಣೆ |
|----------|-------------|
| `list_docs` | aspire.dev ನಿಂದ ಲಭ್ಯವಿರುವ ಎಲ್ಲಾ ದಸ್ತಾವೇಜುಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ |
| `search_docs` | aspire.dev ವಿಷಯದಾದ್ಯಂತ ತೂಕಿತ ಲೆಕ್ಸಿಕಲ್ ಹುಡುಕಾಟ |
| `get_doc` | ಸ್ಲಗ್ ಮೂಲಕ ನಿರ್ದಿಷ್ಟ ದಸ್ತಾವೇಜನ್ನು ಹಿಂಪಡೆಯುತ್ತದೆ |

ಇವು Aspire CLI 13.2 ನಲ್ಲಿ ಸೇರಿವೆ ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). ನವೀಕರಿಸಲು: `aspire update --self --channel daily`.

**CLI 13.1** — MCP server ಏಕೀಕರಣ ಹುಡುಕಾಟವನ್ನು ಒದಗಿಸುತ್ತದೆ (`list_integrations`, `get_integration_docs`) ಆದರೆ **ದಸ್ತಾವೇಜು ಹುಡುಕಾಟವನ್ನು** ಒದಗಿಸುವುದಿಲ್ಲ. ಬದಲಿಗೆ Context7 ಬಳಸಿ:

| ಲೈಬ್ರರಿ ID | ಬಳಕೆ |
|---|---|
| `/microsoft/aspire.dev` | ಪ್ರಾಥಮಿಕ — ಮಾರ್ಗದರ್ಶಿಗಳು, ಏಕೀಕರಣಗಳು, CLI ಉಲ್ಲೇಖ, ನಿಯೋಜನೆ |
| `/microsoft/aspire` | ರನ್‌ಟೈಮ್ ಮೂಲ — API ಆಂತರಿಕ ವಿವರಗಳು, ಅನುಷ್ಠಾನದ ವಿವರಗಳು |
| `/communitytoolkit/aspire` | ಸಮುದಾಯದ ಏಕೀಕರಣಗಳು — Go, Java, Node.js, Ollama |

### VS Code — Context7 ಬಳಸಿ

VS Code ದಸ್ತಾವೇಜುಗಳು **code.visualstudio.com ನಲ್ಲಿ**, ಇವೆ, Learn ನಲ್ಲಿ ಅಲ್ಲ.

| ಲೈಬ್ರರಿ ID | ಬಳಕೆ |
|---|---|
| `/websites/code_visualstudio` | ಬಳಕೆದಾರರ ದಸ್ತಾವೇಜುಗಳು — ಸೆಟ್ಟಿಂಗ್‌ಗಳು, ವೈಶಿಷ್ಟ್ಯಗಳು, ಡೀಬಗ್ ಮಾಡುವುದು, ರಿಮೋಟ್ ಡೆವ್ |
| `/websites/code_visualstudio_api` | ವಿಸ್ತರಣೆ API — ವೆಬ್‌ವ್ಯೂಗಳು, TreeViews, ಕಮಾಂಡ್‌ಗಳು, ಕೊಡುಗೆ ಬಿಂದುಗಳು |

### GitHub — Context7 ಬಳಸಿ

GitHub ದಸ್ತಾವೇಜುಗಳು **docs.github.com ನಲ್ಲಿ** ಮತ್ತು **cli.github.com ನಲ್ಲಿ ಇವೆ**.

| ಲೈಬ್ರರಿ ID | ಬಳಕೆ |
|---|---|
| `/websites/github_en` | Actions, API, ರೆಪೊಗಳು, ಭದ್ರತೆ, ನಿರ್ವಹಣೆ, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) ಕಮಾಂಡ್‌ಗಳು ಮತ್ತು ಫ್ಲ್ಯಾಗ್‌ಗಳು |

### Agent Framework — Learn MCP + Context7 ಬಳಸಿ

Agent Framework ಟ್ಯುಟೋರಿಯಲ್‌ಗಳು learn.microsoft.com ನಲ್ಲಿ ಇವೆ (ಬಳಸಿ `microsoft_docs_search`), ಆದರೆ **GitHub ರೆಪೊದಲ್ಲಿ** API ಮಟ್ಟದ ವಿವರಗಳಿವೆ; ಅವು ಪ್ರಕಟಿತ ದಸ್ತಾವೇಜುಗಳಿಗಿಂತ ಹೆಚ್ಚಾಗಿ ಮುಂದುವರಿದಿರುತ್ತವೆ — ವಿಶೇಷವಾಗಿ DevUI REST API ಉಲ್ಲೇಖ, CLI ಆಯ್ಕೆಗಳು ಮತ್ತು .NET ಏಕೀಕರಣದ ವಿಷಯದಲ್ಲಿ.

| ಲೈಬ್ರರಿ ID | ಬಳಕೆ |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | ಟ್ಯುಟೋರಿಯಲ್‌ಗಳು — DevUI ಮಾರ್ಗದರ್ಶಿಗಳು, ಟ್ರೇಸಿಂಗ್, ವರ್ಕ್‌ಫ್ಲೋ ಸಂಯೋಜನೆ |
| `/microsoft/agent-framework` | API ವಿವರಗಳು — DevUI REST ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು, CLI ಫ್ಲ್ಯಾಗ್‌ಗಳು, ದೃಢೀಕರಣ, .NET `AddDevUI`/`MapDevUI` |

**DevUI ಸಲಹೆ:** ಹೇಗೆ ಮಾಡುವುದು ಎಂಬ ಮಾರ್ಗದರ್ಶಿಗಳಿಗಾಗಿ Learn ವೆಬ್‌ಸೈಟ್ ಮೂಲವನ್ನು, ನಂತರ API ಮಟ್ಟದ ನಿರ್ದಿಷ್ಟ ವಿವರಗಳಿಗಾಗಿ ರೆಪೊ ಮೂಲವನ್ನು ಪ್ರಶ್ನಿಸಿ (ಎಂಡ್‌ಪಾಯಿಂಟ್ ಸ್ಕೀಮಾಗಳು, ಪ್ರಾಕ್ಸಿ ಕಾನ್ಫಿಗರೇಶನ್, ದೃಢೀಕರಣ ಟೋಕನ್‌ಗಳು).

---

## Context7 ಸೆಟಪ್

ಯಾವುದೇ Context7 ಪ್ರಶ್ನೆಗಾಗಿ, ಮೊದಲು ಲೈಬ್ರರಿ ID ಅನ್ನು ಪರಿಹರಿಸಿ (ಪ್ರತಿ ಸೆಷನ್‌ಗೆ ಒಂದು ಬಾರಿ):

1. ಕರೆ ಮಾಡಿ `mcp_context7_resolve-library-id` ತಂತ್ರಜ್ಞಾನದ ಹೆಸರಿನೊಂದಿಗೆ
2. ಕರೆ ಮಾಡಿ `mcp_context7_query-docs` ಹಿಂತಿರುಗಿದ ಲೈಬ್ರರಿ ID ಮತ್ತು ನಿರ್ದಿಷ್ಟ ಪ್ರಶ್ನೆಯೊಂದಿಗೆ

---

## ಪರಿಣಾಮಕಾರಿ ಪ್ರಶ್ನೆಗಳನ್ನು ಬರೆಯುವುದು

ನಿರ್ದಿಷ್ಟವಾಗಿರಿ — ಆವೃತ್ತಿ, ಉದ್ದೇಶ ಮತ್ತು ಭಾಷೆಯನ್ನು ಸೇರಿಸಿ:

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

ಸಂದರ್ಭವನ್ನು ಸೇರಿಸಿ:
- **ಆವೃತ್ತಿ** ಸಂಬಂಧಿಸಿದಾಗ (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **ಕಾರ್ಯದ ಉದ್ದೇಶ** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **ಭಾಷೆ** ಬಹುಭಾಷಾ ದಸ್ತಾವೇಜುಗಳಿಗಾಗಿ (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->