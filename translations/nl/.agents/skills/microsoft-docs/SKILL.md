---
name: microsoft-docs
---
# Microsoft Docs

Onderzoeksvaardigheid voor het Microsoft-technologie-ecosysteem. Omvat learn.microsoft.com en documentatie die daarbuiten staat (VS Code-, GitHub-, Aspire- en Agent Framework-repo's).

---

## Standaard: Microsoft Learn MCP

Gebruik deze tools voor **alles op learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows en meer. Dit is de belangrijkste tool voor het overgrote deel van de vragen over Microsoft-documentatie.

| Tool | Doel |
|------|---------|
| `microsoft_docs_search` | Zoek op learn.microsoft.com — concepten, handleidingen, zelfstudies, configuratie |
| `microsoft_code_sample_search` | Vind werkende codefragmenten uit Learn-documentatie. Geef door `language` (`python`, `csharp`, enz.) voor de beste resultaten |
| `microsoft_docs_fetch` | Haal de volledige inhoud van een specifieke URL op (wanneer zoekfragmenten niet volstaan) |

Gebruik `microsoft_docs_fetch` na het zoeken wanneer je volledige zelfstudies of alle configuratieopties nodig hebt, of wanneer zoekfragmenten zijn afgekapt.

---

## Uitzonderingen: wanneer je andere tools gebruikt

De volgende categorieën staan **buiten** learn.microsoft.com. Gebruik in plaats daarvan de opgegeven tool.

### Aspire — gebruik Aspire MCP Server (aanbevolen) of Context7

De Aspire-documentatie staat op **aspire.dev**, en niet op Learn. De beste tool hangt af van je Aspire CLI-versie:

**CLI 13.2+** (aanbevolen) — De Aspire MCP-server heeft ingebouwde tools om documentatie te doorzoeken:

| MCP-tool | Beschrijving |
|----------|-------------|
| `list_docs` | Geeft een overzicht van alle beschikbare documentatie op aspire.dev |
| `search_docs` | Gewogen lexicaal zoeken in de inhoud van aspire.dev |
| `get_doc` | Haalt een specifiek document op aan de hand van de slug |

Deze zijn beschikbaar vanaf Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Bijwerken: `aspire update --self --channel daily`.

**CLI 13.1** — De MCP-server biedt integratie-opzoekfunctionaliteit (`list_integrations`, `get_integration_docs`) maar **geen** zoekfunctie voor documentatie. Gebruik in plaats daarvan Context7:

| Bibliotheek-ID | Gebruik voor |
|---|---|
| `/microsoft/aspire.dev` | Primair — handleidingen, integraties, CLI-referentie, implementatie |
| `/microsoft/aspire` | Runtimebron — API-internals, implementatiedetails |
| `/communitytoolkit/aspire` | Community-integraties — Go, Java, Node.js, Ollama |

### VS Code — gebruik Context7

De VS Code-documentatie staat op **code.visualstudio.com**, en niet op Learn.

| Bibliotheek-ID | Gebruik voor |
|---|---|
| `/websites/code_visualstudio` | Gebruikersdocumentatie — instellingen, functies, foutopsporing, externe ontwikkeling |
| `/websites/code_visualstudio_api` | Extensie-API — webviews, TreeViews, opdrachten, uitbreidingspunten |

### GitHub — gebruik Context7

De GitHub-documentatie staat op **docs.github.com** en **cli.github.com**.

| Bibliotheek-ID | Gebruik voor |
|---|---|
| `/websites/github_en` | Actions, API, repo's, beveiliging, beheer, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) opdrachten en vlaggen |

### Agent Framework — gebruik Learn MCP + Context7

Zelfstudies over Agent Framework staan op learn.microsoft.com (gebruik `microsoft_docs_search`), maar de **GitHub-repo** bevat API-details die vaak actueler zijn dan de gepubliceerde documentatie — met name de DevUI REST API-referentie, CLI-opties en .NET-integratie.

| Bibliotheek-ID | Gebruik voor |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Zelfstudies — DevUI-handleidingen, tracing, workfloworkestratie |
| `/microsoft/agent-framework` | API-details — DevUI REST-eindpunten, CLI-vlaggen, verificatie, .NET `AddDevUI`/`MapDevUI` |

**DevUI-tip:** Doorzoek de bron van de Learn-website voor handleidingen en daarna de bron van de repo voor API-details (eindpuntschema's, proxyconfiguratie, verificatietokens).

---

## Context7 instellen

Los voor elke Context7-query eerst de bibliotheek-ID op (eenmalig per sessie):

1. Roep `mcp_context7_resolve-library-id` aan met de technologienaam
2. Roep `mcp_context7_query-docs` aan met de geretourneerde bibliotheek-ID en een specifieke query

---

## Effectieve queries schrijven

Wees specifiek — vermeld de versie, intentie en programmeertaal:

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

Vermeld de context:
- **Versie** indien relevant (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Taakintentie** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Programmeertaal** voor documentatie met meerdere programmeertalen (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->