---
name: microsoft-docs
---
# Microsoft Docs

Microsoft ਤਕਨਾਲੋਜੀ ਇਕੋਸਿਸਟਮ ਲਈ ਖੋਜ ਹੁਨਰ। learn.microsoft.com ਅਤੇ ਇਸ ਤੋਂ ਬਾਹਰ ਮੌਜੂਦ ਦਸਤਾਵੇਜ਼ਾਂ ਨੂੰ ਕਵਰ ਕਰਦਾ ਹੈ (VS Code, GitHub, Aspire, Agent Framework ਰਿਪੋਜ਼).

---

## ਮੂਲ ਰੂਪ ਵਿੱਚ: Microsoft Learn MCP

ਇਹ ਟੂਲ ਵਰਤੋ **learn.microsoft.com ਉੱਤੇ ਮੌਜੂਦ ਹਰ ਚੀਜ਼ ਲਈ** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows ਅਤੇ ਹੋਰ ਬਹੁਤ ਕੁਝ। Microsoft ਦਸਤਾਵੇਜ਼ਾਂ ਬਾਰੇ ਜ਼ਿਆਦਾਤਰ ਸਵਾਲਾਂ ਲਈ ਇਹ ਮੁੱਖ ਟੂਲ ਹੈ।

| ਟੂਲ | ਉਦੇਸ਼ |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.com ਉੱਤੇ ਖੋਜ ਕਰੋ — ਧਾਰਨਾਵਾਂ, ਗਾਈਡਾਂ, ਟਿਊਟੋਰਿਅਲ ਅਤੇ ਸੰਰਚਨਾ |
| `microsoft_code_sample_search` | Learn ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚੋਂ ਕੰਮ ਕਰਨ ਵਾਲੇ ਕੋਡ ਸਨਿੱਪਟ ਲੱਭੋ। ਇਹ ਦਿਓ `language` (`python`, `csharp`, ਆਦਿ) ਬਿਹਤਰ ਨਤੀਜਿਆਂ ਲਈ |
| `microsoft_docs_fetch` | ਕਿਸੇ ਖਾਸ URL ਤੋਂ ਪੰਨੇ ਦੀ ਪੂਰੀ ਸਮੱਗਰੀ ਪ੍ਰਾਪਤ ਕਰੋ (ਜਦੋਂ ਖੋਜ ਦੇ ਅੰਸ਼ ਕਾਫ਼ੀ ਨਾ ਹੋਣ) |

ਵਰਤੋ `microsoft_docs_fetch` ਖੋਜ ਤੋਂ ਬਾਅਦ, ਜਦੋਂ ਤੁਹਾਨੂੰ ਪੂਰੇ ਟਿਊਟੋਰਿਅਲ, ਸੰਰਚਨਾ ਦੇ ਸਾਰੇ ਵਿਕਲਪ ਚਾਹੀਦੇ ਹੋਣ ਜਾਂ ਖੋਜ ਦੇ ਅੰਸ਼ ਕੱਟੇ ਹੋਏ ਹੋਣ।

---

## ਅਪਵਾਦ: ਹੋਰ ਟੂਲ ਕਦੋਂ ਵਰਤਣੇ ਹਨ

ਹੇਠ ਲਿਖੀਆਂ ਸ਼੍ਰੇਣੀਆਂ **ਤੋਂ ਬਾਹਰ** learn.microsoft.com ਉੱਤੇ ਮੌਜੂਦ ਹਨ। ਇਸ ਦੀ ਬਜਾਏ ਦੱਸਿਆ ਗਿਆ ਟੂਲ ਵਰਤੋ।

### Aspire — Aspire MCP Server ਵਰਤੋ (ਤਰਜੀਹੀ) ਜਾਂ Context7

Aspire ਦਸਤਾਵੇਜ਼ ਇੱਥੇ ਹਨ **aspire.dev**, Learn ਉੱਤੇ ਨਹੀਂ। ਸਭ ਤੋਂ ਵਧੀਆ ਟੂਲ ਤੁਹਾਡੇ Aspire CLI ਵਰਜਨ ਉੱਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ:

**CLI 13.2+** (ਸਿਫ਼ਾਰਸ਼ੀ) — Aspire MCP ਸਰਵਰ ਵਿੱਚ ਦਸਤਾਵੇਜ਼ ਖੋਜਣ ਲਈ ਬਿਲਟ-ਇਨ ਟੂਲ ਹਨ:

| MCP ਟੂਲ | ਵੇਰਵਾ |
|----------|-------------|
| `list_docs` | aspire.dev ਤੋਂ ਸਾਰੇ ਉਪਲਬਧ ਦਸਤਾਵੇਜ਼ਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ |
| `search_docs` | aspire.dev ਦੀ ਸਮੱਗਰੀ ਵਿੱਚ ਭਾਰਿਤ ਸ਼ਬਦਾਵਲੀ ਖੋਜ |
| `get_doc` | ਸਲੱਗ ਦੇ ਆਧਾਰ ਉੱਤੇ ਕੋਈ ਖਾਸ ਦਸਤਾਵੇਜ਼ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ |

ਇਹ Aspire CLI 13.2 ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). ਅੱਪਡੇਟ ਕਰਨ ਲਈ: `aspire update --self --channel daily`.

**CLI 13.1** — MCP ਸਰਵਰ ਏਕੀਕਰਨ ਲੱਭਣ ਦੀ ਸਹੂਲਤ ਦਿੰਦਾ ਹੈ (`list_integrations`, `get_integration_docs`) ਪਰ **ਨਹੀਂ** ਦਸਤਾਵੇਜ਼ ਖੋਜ ਦੀ। Context7 ਨੂੰ ਵਿਕਲਪ ਵਜੋਂ ਵਰਤੋ:

| ਲਾਇਬ੍ਰੇਰੀ ID | ਇਸ ਲਈ ਵਰਤੋ |
|---|---|
| `/microsoft/aspire.dev` | ਮੁੱਖ — ਗਾਈਡਾਂ, ਏਕੀਕਰਨ, CLI ਹਵਾਲਾ, ਤੈਨਾਤੀ |
| `/microsoft/aspire` | ਰਨਟਾਈਮ ਸਰੋਤ — API ਦੇ ਅੰਦਰੂਨੀ ਵੇਰਵੇ, ਲਾਗੂਕਰਨ ਦੇ ਵੇਰਵੇ |
| `/communitytoolkit/aspire` | ਕਮਿਊਨਿਟੀ ਏਕੀਕਰਨ — Go, Java, Node.js, Ollama |

### VS Code — Context7 ਵਰਤੋ

VS Code ਦਸਤਾਵੇਜ਼ ਇੱਥੇ ਹਨ **code.visualstudio.com**, Learn ਉੱਤੇ ਨਹੀਂ।

| ਲਾਇਬ੍ਰੇਰੀ ID | ਇਸ ਲਈ ਵਰਤੋ |
|---|---|
| `/websites/code_visualstudio` | ਵਰਤੋਂਕਾਰ ਦਸਤਾਵੇਜ਼ — ਸੈਟਿੰਗਾਂ, ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ, ਡੀਬੱਗਿੰਗ, ਰਿਮੋਟ ਡਿਵੈਲਪਮੈਂਟ |
| `/websites/code_visualstudio_api` | ਐਕਸਟੈਂਸ਼ਨ API — ਵੈੱਬਵਿਊ, TreeViews, ਕਮਾਂਡਾਂ, ਯੋਗਦਾਨ ਦੇ ਬਿੰਦੂ |

### GitHub — Context7 ਵਰਤੋ

GitHub ਦਸਤਾਵੇਜ਼ ਇੱਥੇ ਹਨ **docs.github.com** ਅਤੇ **cli.github.com**.

| ਲਾਇਬ੍ਰੇਰੀ ID | ਇਸ ਲਈ ਵਰਤੋ |
|---|---|
| `/websites/github_en` | Actions, API, ਰਿਪੋਜ਼, ਸੁਰੱਖਿਆ, ਪ੍ਰਸ਼ਾਸਨ, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) ਕਮਾਂਡਾਂ ਅਤੇ ਫਲੈਗ |

### Agent Framework — Learn MCP + Context7 ਵਰਤੋ

Agent Framework ਟਿਊਟੋਰਿਅਲ learn.microsoft.com ਉੱਤੇ ਹਨ (ਵਰਤੋ `microsoft_docs_search`), ਪਰ **GitHub ਰਿਪੋ** ਵਿੱਚ API-ਪੱਧਰ ਦੇ ਵੇਰਵੇ ਹਨ ਜੋ ਅਕਸਰ ਪ੍ਰਕਾਸ਼ਿਤ ਦਸਤਾਵੇਜ਼ਾਂ ਨਾਲੋਂ ਵਧੇਰੇ ਨਵੇਂ ਹੁੰਦੇ ਹਨ — ਖ਼ਾਸ ਕਰਕੇ DevUI REST API ਹਵਾਲਾ, CLI ਵਿਕਲਪ ਅਤੇ .NET ਏਕੀਕਰਨ।

| ਲਾਇਬ੍ਰੇਰੀ ID | ਇਸ ਲਈ ਵਰਤੋ |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | ਟਿਊਟੋਰਿਅਲ — DevUI ਗਾਈਡਾਂ, ਟ੍ਰੇਸਿੰਗ, ਵਰਕਫ਼ਲੋ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ |
| `/microsoft/agent-framework` | API ਵੇਰਵੇ — DevUI REST ਐਂਡਪੁਆਇੰਟ, CLI ਫਲੈਗ, ਪ੍ਰਮਾਣੀਕਰਨ, .NET `AddDevUI`/`MapDevUI` |

**DevUI ਸੁਝਾਅ:** ਕਿਵੇਂ ਕਰਨਾ ਹੈ ਵਾਲੀਆਂ ਗਾਈਡਾਂ ਲਈ Learn ਵੈੱਬਸਾਈਟ ਸਰੋਤ ਅਤੇ ਫਿਰ API-ਪੱਧਰ ਦੀਆਂ ਖ਼ਾਸ ਜਾਣਕਾਰੀਆਂ ਲਈ ਰਿਪੋ ਸਰੋਤ ਪੁੱਛੋ (ਐਂਡਪੁਆਇੰਟ ਸਕੀਮਾ, ਪ੍ਰੌਕਸੀ ਸੰਰਚਨਾ, ਪ੍ਰਮਾਣੀਕਰਨ ਟੋਕਨ).

---

## Context7 ਸੈੱਟਅੱਪ

Context7 ਦੀ ਕਿਸੇ ਵੀ ਪੁੱਛਗਿੱਛ ਲਈ, ਪਹਿਲਾਂ ਲਾਇਬ੍ਰੇਰੀ ID ਲੱਭੋ (ਹਰ ਸੈਸ਼ਨ ਵਿੱਚ ਇੱਕ ਵਾਰ):

1. ਚਲਾਓ `mcp_context7_resolve-library-id` ਤਕਨਾਲੋਜੀ ਦੇ ਨਾਮ ਨਾਲ
2. ਚਲਾਓ `mcp_context7_query-docs` ਵਾਪਸ ਮਿਲੀ ਲਾਇਬ੍ਰੇਰੀ ID ਅਤੇ ਖਾਸ ਪੁੱਛਗਿੱਛ ਨਾਲ

---

## ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਪੁੱਛਗਿੱਛਾਂ ਲਿਖਣਾ

ਖਾਸ ਜਾਣਕਾਰੀ ਦਿਓ — ਵਰਜਨ, ਮਕਸਦ ਅਤੇ ਭਾਸ਼ਾ ਸ਼ਾਮਲ ਕਰੋ:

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

ਸੰਦਰਭ ਸ਼ਾਮਲ ਕਰੋ:
- **ਵਰਜਨ** ਜਿੱਥੇ ਲਾਗੂ ਹੋਵੇ (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **ਕੰਮ ਦਾ ਮਕਸਦ** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **ਭਾਸ਼ਾ** ਬਹੁ-ਭਾਸ਼ਾਈ ਦਸਤਾਵੇਜ਼ਾਂ ਲਈ (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->