---
name: microsoft-docs
---
# Microsoft Docs

Researchfærdighed for Microsoft-teknologiøkosystemet. Dækker learn.microsoft.com og dokumentation, der findes uden for webstedet (VS Code-, GitHub-, Aspire- og Agent Framework-repositorier).

---

## Standard: Microsoft Learn MCP

Brug disse værktøjer til **alt på learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows og mere. Dette er det primære værktøj til langt de fleste forespørgsler om Microsoft-dokumentation.

| Værktøj | Formål |
|------|---------|
| `microsoft_docs_search` | Søg på learn.microsoft.com — koncepter, vejledninger, selvstudier og konfiguration |
| `microsoft_code_sample_search` | Find fungerende kodestykker fra Learn-dokumentation. Send `language` (`python`, `csharp`, osv.) for at få de bedste resultater |
| `microsoft_docs_fetch` | Hent hele sideindholdet fra en bestemt URL (når søgeresuméerne ikke er tilstrækkelige) |

Brug `microsoft_docs_fetch` efter søgningen, når du har brug for komplette selvstudier, alle konfigurationsmuligheder, eller når søgeresuméerne er afkortet.

---

## Undtagelser: Hvornår du skal bruge andre værktøjer

Følgende kategorier findes **uden for** learn.microsoft.com. Brug i stedet det angivne værktøj.

### Aspire — Brug Aspire MCP Server (foretrukket) eller Context7

Aspire-dokumentationen findes på **aspire.dev**, ikke Learn. Det bedste værktøj afhænger af din Aspire CLI-version:

**CLI 13.2+** (anbefalet) — Aspire MCP-serveren har indbyggede værktøjer til dokumentsøgning:

| MCP-værktøj | Beskrivelse |
|----------|-------------|
| `list_docs` | Viser al tilgængelig dokumentation fra aspire.dev |
| `search_docs` | Vægtet leksikalsk søgning på tværs af indholdet på aspire.dev |
| `get_doc` | Henter et bestemt dokument ud fra dets slug |

Disse følger med Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Sådan opdaterer du: `aspire update --self --channel daily`.

**CLI 13.1** — MCP-serveren tilbyder opslag af integrationer (`list_integrations`, `get_integration_docs`) men **ikke** dokumentsøgning. Brug Context7 i stedet:

| Biblioteks-id | Bruges til |
|---|---|
| `/microsoft/aspire.dev` | Primær — vejledninger, integrationer, CLI-reference, udrulning |
| `/microsoft/aspire` | Kildetekst for runtime — API-internals, implementeringsdetaljer |
| `/communitytoolkit/aspire` | Community-integrationer — Go, Java, Node.js, Ollama |

### VS Code — Brug Context7

VS Code-dokumentationen findes på **code.visualstudio.com**, ikke Learn.

| Biblioteks-id | Bruges til |
|---|---|
| `/websites/code_visualstudio` | Brugerdokumentation — indstillinger, funktioner, fejlfinding, fjernudvikling |
| `/websites/code_visualstudio_api` | Udvidelses-API — webvisninger, TreeViews, kommandoer, bidragspunkter |

### GitHub — Brug Context7

GitHub-dokumentationen findes på **docs.github.com** og **cli.github.com**.

| Biblioteks-id | Bruges til |
|---|---|
| `/websites/github_en` | Actions, API, repositorier, sikkerhed, administration, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) kommandoer og flag |

### Agent Framework — Brug Learn MCP + Context7

Selvstudier om Agent Framework findes på learn.microsoft.com (brug `microsoft_docs_search`), men **GitHub-repositoriet** indeholder API-detaljer, der ofte er mere opdaterede end den offentliggjorte dokumentation — især DevUI REST API-referencen, CLI-indstillinger og .NET-integration.

| Biblioteks-id | Bruges til |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Selvstudier — DevUI-vejledninger, sporing, orkestrering af arbejdsgange |
| `/microsoft/agent-framework` | API-detaljer — DevUI REST-slutpunkter, CLI-flag, godkendelse, .NET `AddDevUI`/`MapDevUI` |

**Tip til DevUI:** Forespørg på Learn-webstedets kilde for vejledninger og derefter repoets kilde for API-specifikke detaljer (slutpunktsskemaer, proxykonfiguration, godkendelsestokens).

---

## Konfiguration af Context7

For enhver Context7-forespørgsel skal du først finde biblioteks-id'et (én gang pr. session):

1. Kør `mcp_context7_resolve-library-id` med teknologiens navn
2. Kør `mcp_context7_query-docs` med det returnerede biblioteks-id og en specifik forespørgsel

---

## Sådan skriver du effektive forespørgsler

Vær specifik — angiv version, hensigt og sprog:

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

Medtag kontekst:
- **Version** når det er relevant (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Opgavens hensigt** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Sprog** for dokumentation på flere sprog (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->