---
name: microsoft-docs
---
# Microsoft Docs

Kutatási készség a Microsoft technológiai ökoszisztémájához. A learn.microsoft.com webhelyet és az azon kívüli dokumentációkat fedi le (VS Code-, GitHub-, Aspire- és Agent Framework-repozitóriumok).

---

## Alapértelmezett: Microsoft Learn MCP

Ezeket az eszközöket használd a **learn.microsoft.com teljes tartalmához** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows és mások. Ez az elsődleges eszköz a Microsoft dokumentációjával kapcsolatos lekérdezések túlnyomó többségéhez.

| Eszköz | Rendeltetés |
|------|---------|
| `microsoft_docs_search` | A learn.microsoft.com keresése — fogalmak, útmutatók, oktatóanyagok, konfiguráció |
| `microsoft_code_sample_search` | Működő kódrészletek keresése a Learn dokumentumaiban. Add meg a következőt: `language` (`python`, `csharp`, stb.) a legjobb eredményekért |
| `microsoft_docs_fetch` | Teljes oldal tartalmának lekérése egy adott URL-ről (ha a keresési kivonatok nem elegendők) |

Használd a következőt: `microsoft_docs_fetch` a keresés után, ha teljes oktatóanyagokra, az összes konfigurációs lehetőségre van szükséged, vagy ha a keresési kivonatok csonkák.

---

## Kivételek: mikor használj más eszközöket

A következő kategóriák dokumentációja **a learn.microsoft.com webhelyen kívül található** . Helyette a megadott eszközt használd.

### Aspire — használd az Aspire MCP Servert (előnyben részesített) vagy a Context7-et

Az Aspire dokumentációja az **aspire.dev**, webhelyen található, nem a Learnen. A legjobb eszköz az Aspire CLI-verziódtól függ:

**CLI 13.2+** (ajánlott) — Az Aspire MCP-kiszolgáló beépített dokumentációkereső eszközöket tartalmaz:

| MCP-eszköz | Leírás |
|----------|-------------|
| `list_docs` | Felsorolja az aspire.dev webhelyen elérhető összes dokumentációt |
| `search_docs` | Súlyozott lexikai keresés az aspire.dev tartalmaiban |
| `get_doc` | Egy adott dokumentum lekérése a slugja alapján |

Ezek az Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028))részeként érhetők el. Frissítésükhöz: `aspire update --self --channel daily`.

**CLI 13.1** — Az MCP-kiszolgáló integrációkeresést biztosít, (`list_integrations`, `get_integration_docs`) de **nem** dokumentációkeresést. Helyette használd a Context7-et:

| Könyvtárazonosító | Mire használd |
|---|---|
| `/microsoft/aspire.dev` | Elsődleges — útmutatók, integrációk, CLI-referencia, üzembe helyezés |
| `/microsoft/aspire` | Futásidejű forráskód — API-belső részletek, implementációs részletek |
| `/communitytoolkit/aspire` | Közösségi integrációk — Go, Java, Node.js, Ollama |

### VS Code — használd a Context7-et

A VS Code dokumentációja a **code.visualstudio.com**, webhelyen található, nem a Learnen.

| Könyvtárazonosító | Mire használd |
|---|---|
| `/websites/code_visualstudio` | Felhasználói dokumentáció — beállítások, funkciók, hibakeresés, távoli fejlesztés |
| `/websites/code_visualstudio_api` | Bővítmény-API — webnézetek, TreeView-k, parancsok, közreműködési pontok |

### GitHub — használd a Context7-et

A GitHub dokumentációja a **docs.github.com** és a **cli.github.com**.

| webhelyen található | Könyvtárazonosító |
|---|---|
| `/websites/github_en` | Mire használd |
| `/websites/cli_github` | Actions, API, repók, biztonság, adminisztráció, Copilot (`gh`) GitHub CLI |

### Agent Framework — használd a Learn MCP-t és a Context7-et

Az Agent Framework oktatóanyagai a learn.microsoft.com webhelyen találhatók; (használd `microsoft_docs_search`), de a **GitHub-repozitórium** API-szintű részleteket tartalmaz, amelyek gyakran naprakészebbek a közzétett dokumentációnál — különösen a DevUI REST API-referenciája, a CLI-beállítások és a .NET-integráció tekintetében.

| Könyvtárazonosító | Mire használd |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Oktatóanyagok — DevUI-útmutatók, nyomkövetés, munkafolyamatok összehangolása |
| `/microsoft/agent-framework` | API-részletek — DevUI REST-végpontok, CLI-jelzők, hitelesítés, .NET `AddDevUI`/`MapDevUI` |

**DevUI-tipp:** A hogyan útmutatókhoz kérdezd le a Learn webhelyének forrását, az API-szintű részletekhez pedig a repó forrását (végpont-sémák, proxykonfiguráció, hitelesítési tokenek).

---

## Context7 beállítása

Minden Context7-lekérdezés előtt először oldd fel a könyvtárazonosítót (munkamenetenként egyszer):

1. Hívd meg a `mcp_context7_resolve-library-id` a technológia nevével
2. Hívd meg a `mcp_context7_query-docs` a kapott könyvtárazonosítóval és egy konkrét lekérdezéssel

---

## Hatékony lekérdezések írása

Légy konkrét — add meg a verziót, a célt és a programozási nyelvet:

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

Adj meg kontextust:
- **Verzió** ha releváns (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **A feladat célja** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Nyelv** többnyelvű dokumentáció esetén (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->