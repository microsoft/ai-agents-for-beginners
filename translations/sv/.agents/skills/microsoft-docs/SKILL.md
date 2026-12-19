---
name: microsoft-docs
---
# Microsoft Docs

Researchfärdighet för Microsofts teknikekosystem. Täcker learn.microsoft.com och dokumentation som finns utanför den (VS Code-, GitHub- och Aspire-repon samt Agent Framework-repon).

---

## Standard: Microsoft Learn MCP

Använd dessa verktyg för **allt på learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows och mer. Det här är det primära verktyget för de allra flesta frågor om Microsoft-dokumentation.

| Verktyg | Syfte |
|------|---------|
| `microsoft_docs_search` | Sök på learn.microsoft.com — begrepp, guider, självstudier och konfiguration |
| `microsoft_code_sample_search` | Hitta fungerande kodexempel från Learn-dokumentationen. Ange `language` (`python`, `csharp`, osv.) för bästa resultat |
| `microsoft_docs_fetch` | Hämta hela sidinnehållet från en specifik URL (när sökutdragen inte räcker) |

Använd `microsoft_docs_fetch` efter sökningen när du behöver fullständiga självstudier, alla konfigurationsalternativ eller när sökutdragen är avkortade.

---

## Undantag: När du ska använda andra verktyg

Följande kategorier finns **utanför** learn.microsoft.com. Använd det angivna verktyget i stället.

### Aspire — Använd Aspire MCP Server (föredras) eller Context7

Aspire-dokumentationen finns på **aspire.dev**, inte Learn. Vilket verktyg som passar bäst beror på din version av Aspire CLI:

**CLI 13.2+** (rekommenderas) — Aspire MCP-servern innehåller inbyggda verktyg för dokumentsökning:

| MCP-verktyg | Beskrivning |
|----------|-------------|
| `list_docs` | Visar all tillgänglig dokumentation från aspire.dev |
| `search_docs` | Viktad lexikal sökning i innehåll på aspire.dev |
| `get_doc` | Hämtar ett specifikt dokument utifrån dess slug |

Dessa ingår i Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Så här uppdaterar du: `aspire update --self --channel daily`.

**CLI 13.1** — MCP-servern erbjuder uppslagning av integrationer (`list_integrations`, `get_integration_docs`) men **inte** dokumentsökning. Använd Context7 i stället:

| Biblioteks-ID | Används för |
|---|---|
| `/microsoft/aspire.dev` | Primärt — guider, integrationer, CLI-referens och distribution |
| `/microsoft/aspire` | Källkod för körmiljön — API-interna delar och implementeringsdetaljer |
| `/communitytoolkit/aspire` | Community-integrationer — Go, Java, Node.js, Ollama |

### VS Code — Använd Context7

VS Code-dokumentationen finns på **code.visualstudio.com**, inte Learn.

| Biblioteks-ID | Används för |
|---|---|
| `/websites/code_visualstudio` | Användardokumentation — inställningar, funktioner, felsökning och fjärrutveckling |
| `/websites/code_visualstudio_api` | Tilläggs-API — webbvyer, TreeViews, kommandon och utökningspunkter |

### GitHub — Använd Context7

GitHub-dokumentationen finns på **docs.github.com** och **cli.github.com**.

| Biblioteks-ID | Används för |
|---|---|
| `/websites/github_en` | Actions, API, repon, säkerhet, administration och Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) kommandon och flaggor |

### Agent Framework — Använd Learn MCP + Context7

Självstudier för Agent Framework finns på learn.microsoft.com (använd `microsoft_docs_search`), men **GitHub-repot** innehåller API-detaljer som ofta är mer aktuella än den publicerade dokumentationen — särskilt referensen för DevUI REST API, CLI-alternativ och .NET-integrering.

| Biblioteks-ID | Används för |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Självstudier — DevUI-guider, spårning och arbetsflödesorkestrering |
| `/microsoft/agent-framework` | API-detaljer — DevUI REST-slutpunkter, CLI-flaggor, autentisering och .NET `AddDevUI`/`MapDevUI` |

**DevUI-tips:** Fråga Learn-webbplatsens källa om guider med instruktioner och därefter repots källa om API-detaljer (slutpunktsscheman, proxykonfiguration och autentiseringstoken).

---

## Konfigurera Context7

För alla Context7-frågor måste du först slå upp biblioteks-ID:t (en gång per session):

1. Anropa `mcp_context7_resolve-library-id` med teknikens namn
2. Anropa `mcp_context7_query-docs` med det returnerade biblioteks-ID:t och en specifik fråga

---

## Skriv effektiva frågor

Var specifik — ange version, avsikt och språk:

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

Ta med sammanhang:
- **Version** när det är relevant (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Uppgiftens avsikt** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Språk** för dokumentation på flera språk (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->