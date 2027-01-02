---
name: microsoft-docs
---
# Microsoft Docs

Zručnosť na výskum v ekosystéme technológií Microsoft. Zahŕňa learn.microsoft.com aj dokumentáciu, ktorá sa nachádza mimo neho (VS Code, GitHub, repozitáre Aspire a Agent Framework).

---

## Predvolené: Microsoft Learn MCP

Tieto nástroje používajte na **všetko na learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows a ďalšie. Toto je hlavný nástroj pre väčšinu otázok týkajúcich sa dokumentácie Microsoftu.

| Nástroj | Účel |
|------|---------|
| `microsoft_docs_search` | Vyhľadávanie na learn.microsoft.com — koncepty, príručky, návody, konfigurácia |
| `microsoft_code_sample_search` | Vyhľadanie funkčných úryvkov kódu z dokumentácie Learn. Zadajte `language` (`python`, `csharp`, atď.) pre čo najlepšie výsledky |
| `microsoft_docs_fetch` | Získanie úplného obsahu stránky z konkrétnej URL (keď úryvky z vyhľadávania nestačia) |

Použite `microsoft_docs_fetch` po vyhľadávaní, keď potrebujete úplné návody, všetky možnosti konfigurácie alebo keď sú úryvky z vyhľadávania skrátené.

---

## Výnimky: Kedy použiť iné nástroje

Nasledujúce kategórie sa nachádzajú **mimo** learn.microsoft.com. Namiesto toho použite uvedený nástroj.

### Aspire — použite Aspire MCP Server (uprednostňované) alebo Context7

Dokumentácia Aspire sa nachádza na **aspire.dev**, nie na Learn. Najlepší nástroj závisí od verzie Aspire CLI:

**CLI 13.2+** (odporúčané) — Server Aspire MCP obsahuje vstavané nástroje na vyhľadávanie v dokumentácii:

| Nástroj MCP | Opis |
|----------|-------------|
| `list_docs` | Zobrazí zoznam všetkej dostupnej dokumentácie na aspire.dev |
| `search_docs` | Vážené lexikálne vyhľadávanie v obsahu aspire.dev |
| `get_doc` | Načíta konkrétny dokument podľa identifikátora slug |

Sú súčasťou Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Aktualizácia: `aspire update --self --channel daily`.

**CLI 13.1** — Server MCP poskytuje vyhľadávanie integrácií (`list_integrations`, `get_integration_docs`) ale **nie** vyhľadávanie v dokumentácii. Použite náhradné riešenie Context7:

| ID knižnice | Použitie |
|---|---|
| `/microsoft/aspire.dev` | Primárne — príručky, integrácie, referencia CLI, nasadenie |
| `/microsoft/aspire` | Zdrojový kód runtime — interné API, podrobnosti implementácie |
| `/communitytoolkit/aspire` | Komunitné integrácie — Go, Java, Node.js, Ollama |

### VS Code — použite Context7

Dokumentácia VS Code sa nachádza na **code.visualstudio.com**, nie na Learn.

| ID knižnice | Použitie |
|---|---|
| `/websites/code_visualstudio` | Dokumentácia pre používateľov — nastavenia, funkcie, ladenie, vzdialený vývoj |
| `/websites/code_visualstudio_api` | Rozhranie API rozšírení — webové zobrazenia, TreeViews, príkazy, body prispievania |

### GitHub — použite Context7

Dokumentácia GitHubu sa nachádza na **docs.github.com** a **cli.github.com**.

| ID knižnice | Použitie |
|---|---|
| `/websites/github_en` | Actions, API, repozitáre, zabezpečenie, správa, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) príkazy a príznaky |

### Agent Framework — použite Learn MCP + Context7

Návody k Agent Framework sú na learn.microsoft.com (použite `microsoft_docs_search`), ale **repozitár GitHub** obsahuje podrobnosti na úrovni API, ktoré často predbehnú publikovanú dokumentáciu — najmä referenciu REST API DevUI, možnosti CLI a integráciu .NET.

| ID knižnice | Použitie |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Návody — príručky DevUI, trasovanie, orchestrácia pracovných postupov |
| `/microsoft/agent-framework` | Podrobnosti API — koncové body REST DevUI, príznaky CLI, autentifikácia, .NET `AddDevUI`/`MapDevUI` |

**Tip pre DevUI:** V zdroji webu Learn vyhľadajte návody, potom v zdroji repozitára podrobnosti špecifické pre API (schémy koncových bodov, konfigurácia proxy, autentifikačné tokeny).

---

## Nastavenie Context7

Pri každom dopyte v Context7 najprv vyriešte ID knižnice (raz za reláciu):

1. Zavolajte `mcp_context7_resolve-library-id` s názvom technológie
2. Zavolajte `mcp_context7_query-docs` s vráteným ID knižnice a konkrétnym dopytom

---

## Ako písať efektívne dopyty

Buďte konkrétni — uveďte verziu, zámer a jazyk:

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
- **Verzia** ak je to relevantné (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Zámer úlohy** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Jazyk** pri viacjazyčnej dokumentácii (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->