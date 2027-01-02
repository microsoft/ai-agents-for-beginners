---
name: microsoft-docs
---
# Microsoft Docs

Kasanayan sa pananaliksik para sa ecosystem ng teknolohiya ng Microsoft. Saklaw nito ang learn.microsoft.com at dokumentasyong nasa labas nito (Mga repository ng VS Code, GitHub, Aspire, Agent Framework).

---

## Default: Microsoft Learn MCP

Gamitin ang mga tool na ito para sa **lahat ng nasa learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows, at iba pa. Ito ang pangunahing tool para sa karamihan ng mga tanong tungkol sa dokumentasyon ng Microsoft.

| Tool | Layunin |
|------|---------|
| `microsoft_docs_search` | Maghanap sa learn.microsoft.com — mga konsepto, gabay, tutorial, configuration |
| `microsoft_code_sample_search` | Maghanap ng gumaganang mga code snippet mula sa mga dokumento sa Learn. Ipasa ang `language` (`python`, `csharp`, at iba pa.) para sa pinakamagagandang resulta |
| `microsoft_docs_fetch` | Kunin ang buong nilalaman ng pahina mula sa isang partikular na URL (kapag hindi sapat ang mga sipi mula sa paghahanap) |

Gamitin ang `microsoft_docs_fetch` pagkatapos maghanap kapag kailangan mo ng kumpletong mga tutorial, lahat ng opsyon sa configuration, o kapag naputol ang mga sipi mula sa paghahanap.

---

## Mga Eksepsyon: Kailan Gagamit ng Iba Pang Tool

Ang mga sumusunod na kategorya ay nasa **labas ng** learn.microsoft.com. Sa halip, gamitin ang tinukoy na tool.

### Aspire — Gamitin ang Aspire MCP Server (mas gusto) o Context7

Nasa **aspire.dev**, ang mga dokumento ng Aspire, hindi sa Learn. Nakadepende sa bersyon ng Aspire CLI mo kung aling tool ang pinakamahusay:

**CLI 13.2+** (inirerekomenda) — May mga built-in na tool sa paghahanap ng dokumentasyon ang Aspire MCP server:

| MCP Tool | Paglalarawan |
|----------|-------------|
| `list_docs` | Inililista ang lahat ng dokumentasyong available sa aspire.dev |
| `search_docs` | May timbang na lexical search sa nilalaman ng aspire.dev |
| `get_doc` | Kinukuha ang partikular na dokumento batay sa slug nito |

Kasama ang mga ito sa Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Para mag-update: `aspire update --self --channel daily`.

**CLI 13.1** — Nagbibigay ang MCP server ng paghahanap ng integration (`list_integrations`, `get_integration_docs`) pero **hindi ng** paghahanap sa dokumentasyon. Gamitin ang Context7 bilang alternatibo:

| Library ID | Gamitin para sa |
|---|---|
| `/microsoft/aspire.dev` | Pangunahin — mga gabay, integration, sanggunian ng CLI, deployment |
| `/microsoft/aspire` | Source ng runtime — mga detalye ng API sa loob, detalye ng implementasyon |
| `/communitytoolkit/aspire` | Mga integration ng komunidad — Go, Java, Node.js, Ollama |

### VS Code — Gamitin ang Context7

Nasa **code.visualstudio.com**, ang mga dokumento ng VS Code, hindi sa Learn.

| Library ID | Gamitin para sa |
|---|---|
| `/websites/code_visualstudio` | Mga dokumento para sa user — mga setting, feature, pag-debug, remote development |
| `/websites/code_visualstudio_api` | Extension API — mga webview, TreeView, command, contribution point |

### GitHub — Gamitin ang Context7

Nasa **docs.github.com** at **cli.github.com**.

| Library ID | Gamitin para sa |
|---|---|
| `/websites/github_en` | Actions, API, mga repository, seguridad, administrasyon, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) mga command at flag |

### Agent Framework — Gamitin ang Learn MCP + Context7

Nasa learn.microsoft.com ang mga tutorial ng Agent Framework; (gamitin ang `microsoft_docs_search`), pero ang **GitHub repository** ay may mga detalyeng nasa antas ng API na kadalasang mas bago kaysa sa inilathalang dokumentasyon — lalo na ang sanggunian ng DevUI REST API, mga opsyon ng CLI, at integration sa .NET.

| Library ID | Gamitin para sa |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Mga tutorial — mga gabay ng DevUI, tracing, orkestrasyon ng workflow |
| `/microsoft/agent-framework` | Mga detalye ng API — mga endpoint ng DevUI REST, flag ng CLI, auth, .NET `AddDevUI`/`MapDevUI` |

**Tip tungkol sa DevUI:** Hanapin sa source ng website ng Learn ang mga gabay kung paano gawin, at pagkatapos ay sa source ng repository ang mga espesipikong detalye sa antas ng API (mga schema ng endpoint, configuration ng proxy, mga token ng auth).

---

## Pag-set up ng Context7

Para sa anumang query sa Context7, lutasin muna ang library ID (isang beses sa bawat session):

1. Tumawag sa `mcp_context7_resolve-library-id` kasama ang pangalan ng teknolohiya
2. Tumawag sa `mcp_context7_query-docs` kasama ang ibinalik na library ID at isang partikular na query

---

## Pagsulat ng Mabisang mga Query

Maging tiyak — isama ang bersyon, layunin, at wika:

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

Isama ang konteksto:
- **Bersyon** kapag may kaugnayan (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Layunin ng gawain** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Wika** para sa dokumentasyong may maraming wika (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->