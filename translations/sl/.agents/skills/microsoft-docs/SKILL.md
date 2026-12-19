---
name: microsoft-docs
---
# Microsoftova dokumentacija

Raziskovalna veščina za Microsoftov tehnološki ekosistem. Zajema learn.microsoft.com in dokumentacijo zunaj njega (repozitoriji VS Code, GitHub, Aspire in Agent Framework).

---

## Privzeto: Microsoft Learn MCP

Ta orodja uporabite za **vse na learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows in drugo. To je primarno orodje za veliko večino poizvedb o Microsoftovi dokumentaciji.

| Orodje | Namen |
|------|---------|
| `microsoft_docs_search` | Iskanje po learn.microsoft.com — koncepti, vodniki, vadnice, konfiguracija |
| `microsoft_code_sample_search` | Iskanje delujočih delčkov kode v dokumentaciji Learn. Podajte `language` (`python`, `csharp`, itd.) za najboljše rezultate |
| `microsoft_docs_fetch` | Pridobivanje celotne vsebine strani z določenega URL-ja (ko izvlečki iz iskanja ne zadoščajo) |

Uporabite `microsoft_docs_fetch` po iskanju, ko potrebujete celotne vadnice, vse možnosti konfiguracije ali ko so izvlečki iz iskanja odrezani.

---

## Izjeme: kdaj uporabiti druga orodja

Naslednje kategorije so **zunaj** learn.microsoft.com. Namesto tega uporabite navedeno orodje.

### Aspire — uporabite Aspire MCP Server (priporočeno) ali Context7

Dokumentacija Aspire je na spletnem mestu **aspire.dev**, ne na Learn. Najboljše orodje je odvisno od različice Aspire CLI:

**CLI 13.2+** (priporočeno) — Aspire MCP Server vključuje vgrajena orodja za iskanje po dokumentaciji:

| Orodje MCP | Opis |
|----------|-------------|
| `list_docs` | Prikaže seznam vse razpoložljive dokumentacije na aspire.dev |
| `search_docs` | Uteženo leksikalno iskanje po vsebini na aspire.dev |
| `get_doc` | Pridobi določen dokument glede na njegov polž |

Ta orodja so vključena v Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Za posodobitev: `aspire update --self --channel daily`.

**CLI 13.1** — Strežnik MCP omogoča iskanje integracij (`list_integrations`, `get_integration_docs`) vendar **ne** iskanja po dokumentaciji. Namesto tega uporabite Context7:

| ID knjižnice | Uporaba |
|---|---|
| `/microsoft/aspire.dev` | Primarno — vodniki, integracije, referenca CLI, uvajanje |
| `/microsoft/aspire` | Izvorna koda izvajalnega okolja — notranjost API-ja, podrobnosti izvedbe |
| `/communitytoolkit/aspire` | Integracije skupnosti — Go, Java, Node.js, Ollama |

### VS Code — uporabite Context7

Dokumentacija VS Code je na spletnem mestu **code.visualstudio.com**, ne na Learn.

| ID knjižnice | Uporaba |
|---|---|
| `/websites/code_visualstudio` | Uporabniška dokumentacija — nastavitve, funkcije, odpravljanje težav, oddaljeni razvoj |
| `/websites/code_visualstudio_api` | API razširitev — spletni pogledi, drevesni pogledi, ukazi, točke za prispevke |

### GitHub — uporabite Context7

Dokumentacija GitHub je na spletnem mestu **docs.github.com** in **cli.github.com**.

| ID knjižnice | Uporaba |
|---|---|
| `/websites/github_en` | Actions, API, repozitoriji, varnost, skrbništvo, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) ukazi in zastavice |

### Agent Framework — uporabite Learn MCP + Context7

Vadnice za Agent Framework so na learn.microsoft.com (uporabite `microsoft_docs_search`), vendar ima **repozitorij GitHub** podrobnosti na ravni API-ja, ki pogosto presegajo objavljeno dokumentacijo — zlasti referenco za DevUI REST API, možnosti CLI in integracijo za .NET.

| ID knjižnice | Uporaba |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Vadnice — vodniki za DevUI, sledenje, orkestracija potekov dela |
| `/microsoft/agent-framework` | Podrobnosti API-ja — končne točke DevUI REST, zastavice CLI, preverjanje pristnosti, .NET `AddDevUI`/`MapDevUI` |

**Namig za DevUI:** V viru spletnega mesta Learn poiščite vodnike z navodili, nato pa v viru repozitorija podrobnosti na ravni API-ja (sheme končnih točk, konfiguracija posrednika, žetoni za preverjanje pristnosti).

---

## Nastavitev Context7

Pri vsaki poizvedbi Context7 najprej razrešite ID knjižnice (enkrat na sejo):

1. Pokličite `mcp_context7_resolve-library-id` z imenom tehnologije
2. Pokličite `mcp_context7_query-docs` z vrnjenim ID-jem knjižnice in določeno poizvedbo

---

## Učinkovito oblikovanje poizvedb

Bodite natančni — navedite različico, namen in jezik:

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

Vključite kontekst:
- **Različica** kadar je to ustrezno (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Namen opravila** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Jezik** za dokumentacijo v več jezikih (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->