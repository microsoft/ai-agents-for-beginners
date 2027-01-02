---
name: microsoft-docs
---
# Microsoft Docs

Výzkumná dovednost pro ekosystém technologií Microsoft. Pokrývá learn.microsoft.com i dokumentaci mimo něj (VS Code, GitHub, repozitáře Aspire a Agent Framework).

---

## Výchozí: Microsoft Learn MCP

Tyto nástroje použijte pro **vše na learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows a další. Toto je hlavní nástroj pro naprostou většinu dotazů na dokumentaci Microsoftu.

| Nástroj | Účel |
|------|---------|
| `microsoft_docs_search` | Vyhledávání na learn.microsoft.com — koncepty, příručky, výukové materiály, konfigurace |
| `microsoft_code_sample_search` | Vyhledávejte funkční úryvky kódu z dokumentace Learn. Předejte `language` (`python`, `csharp`atd.) pro nejlepší výsledky |
| `microsoft_docs_fetch` | Získání celého obsahu stránky z konkrétní adresy URL (když úryvky z vyhledávání nestačí) |

Použijte `microsoft_docs_fetch` po vyhledávání, pokud potřebujete kompletní výukové materiály, všechny možnosti konfigurace nebo pokud jsou úryvky z vyhledávání zkrácené.

---

## Výjimky: kdy použít jiné nástroje

Následující kategorie se nacházejí **mimo** learn.microsoft.com. Místo toho použijte uvedený nástroj.

### Aspire — použijte Aspire MCP Server (preferovaným) nebo Context7

Dokumentace Aspire je na webu **aspire.dev**, nikoli na Learn. Nejlepší nástroj závisí na verzi Aspire CLI:

**CLI 13.2+** (doporučeno) — Server Aspire MCP obsahuje integrované nástroje pro vyhledávání v dokumentaci:

| Nástroj MCP | Popis |
|----------|-------------|
| `list_docs` | Vypíše veškerou dostupnou dokumentaci z aspire.dev |
| `search_docs` | Vážené lexikální vyhledávání v obsahu aspire.dev |
| `get_doc` | Načte konkrétní dokument podle slugu |

Tyto nástroje jsou součástí Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Aktualizace: `aspire update --self --channel daily`.

**CLI 13.1** — Server MCP poskytuje vyhledávání integrací (`list_integrations`, `get_integration_docs`) ale **nikoli** vyhledávání v dokumentaci. Použijte místo toho Context7:

| ID knihovny | Použití |
|---|---|
| `/microsoft/aspire.dev` | Primární zdroj — příručky, integrace, reference CLI, nasazení |
| `/microsoft/aspire` | Zdrojový kód runtime — interní API, podrobnosti implementace |
| `/communitytoolkit/aspire` | Komunitní integrace — Go, Java, Node.js, Ollama |

### VS Code — použijte Context7

Dokumentace VS Code je na webu **code.visualstudio.com**, nikoli na Learn.

| ID knihovny | Použití |
|---|---|
| `/websites/code_visualstudio` | Dokumentace pro uživatele — nastavení, funkce, ladění, vzdálený vývoj |
| `/websites/code_visualstudio_api` | API rozšíření — webview, TreeView, příkazy, body příspěvků |

### GitHub — použijte Context7

Dokumentace GitHubu je na webu **docs.github.com** a **cli.github.com**.

| ID knihovny | Použití |
|---|---|
| `/websites/github_en` | Actions, API, repozitáře, zabezpečení, správa, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) příkazy a příznaky |

### Agent Framework — použijte Learn MCP + Context7

Výukové materiály Agent Framework jsou na learn.microsoft.com (použijte `microsoft_docs_search`), ale **repozitář GitHubu** obsahuje podrobnosti na úrovni API, které často předbíhají publikovanou dokumentaci — zejména referenci REST API DevUI, možnosti CLI a integraci .NET.

| ID knihovny | Použití |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Výukové materiály — průvodci DevUI, trasování, orchestrace pracovních postupů |
| `/microsoft/agent-framework` | Podrobnosti API — koncové body REST DevUI, příznaky CLI, ověřování, .NET `AddDevUI`/`MapDevUI` |

**Tip pro DevUI:** Dotazujte se na zdroj webu Learn kvůli návodům a poté na zdroj repozitáře kvůli specifikům na úrovni API (schémata koncových bodů, konfigurace proxy, ověřovací tokeny).

---

## Nastavení Context7

U každého dotazu Context7 nejprve vyřešte ID knihovny (jednou za relaci):

1. Zavolejte `mcp_context7_resolve-library-id` s názvem technologie
2. Zavolejte `mcp_context7_query-docs` s vráceným ID knihovny a konkrétním dotazem

---

## Jak psát efektivní dotazy

Buďte konkrétní — uveďte verzi, záměr a jazyk:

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

Uveďte kontext:
- **Verzi** pokud je to relevantní (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Záměr úlohy** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Jazyk** u vícejazyčné dokumentace (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->