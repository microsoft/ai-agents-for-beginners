---
name: microsoft-docs
---
# Microsoft Docs

Istraživačka vještina za Microsoftov tehnološki ekosustav. Obuhvaća learn.microsoft.com i dokumentaciju izvan njega (repozitoriji za VS Code, GitHub, Aspire i Agent Framework).

---

## Zadano: Microsoft Learn MCP

Ove alate koristite za **sve na learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows i drugo. Ovo je primarni alat za veliku većinu upita o Microsoftovoj dokumentaciji.

| Alat | Namjena |
|------|---------|
| `microsoft_docs_search` | Pretražuje learn.microsoft.com — koncepte, vodiče, upute i konfiguraciju |
| `microsoft_code_sample_search` | Pronađite funkcionalne isječke koda iz Learn dokumentacije. Navedite `language` (`python`, `csharp`, itd.) za najbolje rezultate |
| `microsoft_docs_fetch` | Dohvatite puni sadržaj stranice s određenog URL-a (kada isječci iz pretraživanja nisu dovoljni) |

Koristite `microsoft_docs_fetch` nakon pretraživanja kada su vam potrebni cjeloviti vodiči, sve mogućnosti konfiguracije ili kada su isječci iz pretraživanja skraćeni.

---

## Iznimke: kada koristiti druge alate

Sljedeće kategorije nalaze se **izvan** learn.microsoft.com. Umjesto toga koristite navedeni alat.

### Aspire — Koristite Aspire MCP Server (po mogućnosti) ili Context7

Dokumentacija za Aspire nalazi se na **aspire.dev**, a ne na Learn. Najbolji alat ovisi o verziji Aspire CLI-ja:

**CLI 13.2+** (preporučeno) — Aspire MCP server uključuje ugrađene alate za pretraživanje dokumentacije:

| MCP alat | Opis |
|----------|-------------|
| `list_docs` | Navodi svu dostupnu dokumentaciju s aspire.dev |
| `search_docs` | Ponderirano leksičko pretraživanje sadržaja aspire.dev |
| `get_doc` | Dohvaća određeni dokument prema slug-u |

Ovi alati dostupni su u Aspire CLI-ju 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Za ažuriranje: `aspire update --self --channel daily`.

**CLI 13.1** — MCP server omogućuje pronalaženje integracija (`list_integrations`, `get_integration_docs`) ali **ne** pretraživanje dokumentacije. Umjesto toga koristite Context7:

| ID biblioteke | Koristite za |
|---|---|
| `/microsoft/aspire.dev` | Primarno — vodiče, integracije, referencu za CLI i implementaciju |
| `/microsoft/aspire` | Izvor runtimea — unutarnje pojedinosti API-ja i pojedinosti implementacije |
| `/communitytoolkit/aspire` | Integracije zajednice — Go, Java, Node.js, Ollama |

### VS Code — Koristite Context7

Dokumentacija za VS Code nalazi se na **code.visualstudio.com**, a ne na Learn.

| ID biblioteke | Koristite za |
|---|---|
| `/websites/code_visualstudio` | Korisnička dokumentacija — postavke, značajke, otklanjanje poteškoća i udaljeni razvoj |
| `/websites/code_visualstudio_api` | API proširenja — web-prikazi, TreeViews, naredbe i točke doprinosa |

### GitHub — Koristite Context7

GitHubova dokumentacija nalazi se na **docs.github.com** i **cli.github.com**.

| ID biblioteke | Koristite za |
|---|---|
| `/websites/github_en` | Actions, API, repozitorije, sigurnost, administraciju i Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) naredbe i zastavice |

### Agent Framework — Koristite Learn MCP + Context7

Vodiči za Agent Framework nalaze se na learn.microsoft.com (koristite `microsoft_docs_search`), ali **GitHubov repozitorij** sadrži pojedinosti na razini API-ja koje su često ispred objavljene dokumentacije — osobito referencu za DevUI REST API, opcije CLI-ja i integraciju za .NET.

| ID biblioteke | Koristite za |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Vodiči — upute za DevUI, praćenje i orkestraciju tijeka rada |
| `/microsoft/agent-framework` | Pojedinosti API-ja — krajnje točke DevUI REST-a, zastavice CLI-ja, autentifikaciju i .NET `AddDevUI`/`MapDevUI` |

**Savjet za DevUI:** Upitajte izvor web-mjesta Learn za vodiče s uputama, a zatim izvor repozitorija za pojedinosti specifične za API (sheme krajnjih točaka, konfiguraciju proxyja i tokene za autentifikaciju).

---

## Postavljanje Context7

Za svaki upit Context7 najprije razriješite ID biblioteke (jednom po sesiji):

1. Pozovite `mcp_context7_resolve-library-id` s nazivom tehnologije
2. Pozovite `mcp_context7_query-docs` s vraćenim ID-jem biblioteke i konkretnim upitom

---

## Pisanje učinkovitih upita

Budite konkretni — navedite verziju, namjeru i jezik:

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

Uključite kontekst:
- **Verzija** kada je relevantna (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Namjera zadatka** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Jezik** za višejezičnu dokumentaciju (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->