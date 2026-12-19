---
name: microsoft-docs
---
# Microsoft dokumentacija

Tyrimų įgūdis, skirtas Microsoft technologijų ekosistemai. Apima learn.microsoft.com ir už jos ribų esančią dokumentaciją (VS Code, GitHub, Aspire ir Agent Framework saugyklos).

---

## Numatytoji parinktis: Microsoft Learn MCP

Naudokite šiuos įrankius **viskam, kas yra learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows ir kt. Tai pagrindinis įrankis daugumai užklausų apie Microsoft dokumentaciją.

| Įrankis | Paskirtis |
|------|---------|
| `microsoft_docs_search` | Ieškoti learn.microsoft.com — sąvokų, vadovų, mokomųjų instrukcijų ir konfigūracijos |
| `microsoft_code_sample_search` | Rasti veikiančių kodo fragmentų iš Learn dokumentacijos. Nurodykite `language` (`python`, `csharp`, ir pan.) geriausiems rezultatams |
| `microsoft_docs_fetch` | Gauti visą konkretaus URL puslapio turinį (kai paieškos ištraukų nepakanka) |

Naudokite `microsoft_docs_fetch` po paieškos, kai reikia išsamių mokomųjų instrukcijų, visų konfigūracijos parinkčių arba kai paieškos ištraukos yra sutrumpintos.

---

## Išimtys: kada naudoti kitus įrankius

Toliau nurodytos kategorijos gyvuoja **už** learn.microsoft.com. Vietoj jo naudokite nurodytą įrankį.

### Aspire — naudokite Aspire MCP Server (pageidautina) arba Context7

Aspire dokumentacija pateikiama svetainėje **aspire.dev**, o ne Learn. Geriausias įrankis priklauso nuo Aspire CLI versijos:

**CLI 13.2+** (rekomenduojama) — Aspire MCP serveris turi integruotus dokumentacijos paieškos įrankius:

| MCP įrankis | Aprašas |
|----------|-------------|
| `list_docs` | Pateikia visos aspire.dev dokumentacijos sąrašą |
| `search_docs` | Svertinė leksinė paieška aspire.dev turinyje |
| `get_doc` | Pateikia konkretų dokumentą pagal jo slug |

Šie įrankiai įtraukti į Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Norėdami atnaujinti: `aspire update --self --channel daily`.

**CLI 13.1** — MCP serveris leidžia ieškoti integracijų (`list_integrations`, `get_integration_docs`) tačiau **ne** dokumentacijoje. Naudokite Context7:

| Bibliotekos ID | Naudojimo paskirtis |
|---|---|
| `/microsoft/aspire.dev` | Pagrindinė biblioteka — vadovai, integracijos, CLI nuoroda, diegimas |
| `/microsoft/aspire` | Vykdymo aplinkos šaltinio kodas — API vidinės detalės, įgyvendinimo ypatumai |
| `/communitytoolkit/aspire` | Bendruomenės integracijos — Go, Java, Node.js, Ollama |

### VS Code — naudokite Context7

VS Code dokumentacija pateikiama svetainėje **code.visualstudio.com**, o ne Learn.

| Bibliotekos ID | Naudojimo paskirtis |
|---|---|
| `/websites/code_visualstudio` | Naudotojų dokumentacija — parametrai, funkcijos, derinimas, nuotolinė kūrimo aplinka |
| `/websites/code_visualstudio_api` | Plėtinių API — žiniatinklio peržiūros sritys, TreeViews, komandos, plėtinių kūrimo galimybės |

### GitHub — naudokite Context7

GitHub dokumentacija pateikiama svetainėje **docs.github.com** ir **cli.github.com**.

| Bibliotekos ID | Naudojimo paskirtis |
|---|---|
| `/websites/github_en` | Actions, API, saugyklos, sauga, administravimas, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) komandos ir vėliavėlės |

### Agent Framework — naudokite Learn MCP ir Context7

Agent Framework mokomosios instrukcijos pateikiamos learn.microsoft.com (naudokite `microsoft_docs_search`), tačiau **GitHub saugykla** pateikia API lygmens detalių, kurių dažnai dar nėra paskelbtoje dokumentacijoje — ypač DevUI REST API nuorodą, CLI parinktis ir .NET integraciją.

| Bibliotekos ID | Naudojimo paskirtis |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Mokomosios instrukcijos — DevUI vadovai, sekimas, darbo eigos orkestravimas |
| `/microsoft/agent-framework` | API detalės — DevUI REST galiniai punktai, CLI vėliavėlės, autentifikavimas, .NET `AddDevUI`/`MapDevUI` |

**DevUI patarimas:** Kaip atlikti užduotis, ieškokite Learn svetainės šaltinyje, o konkrečios API informacijos — saugyklos šaltinyje (galinių punktų schemos, tarpinio serverio konfigūracija, autentifikavimo žetonai).

---

## Context7 sąranka

Prieš bet kokią Context7 užklausą pirmiausia nustatykite bibliotekos ID (kartą per sesiją):

1. Iškvieskite `mcp_context7_resolve-library-id` nurodydami technologijos pavadinimą
2. Iškvieskite `mcp_context7_query-docs` nurodydami gautą bibliotekos ID ir konkrečią užklausą

---

## Veiksmingų užklausų rašymas

Nurodykite konkrečiai — įtraukite versiją, tikslą ir kalbą:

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

Įtraukite kontekstą:
- **Versija** kai aktualu (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Užduoties tikslas** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Kalba** daugiakalbei dokumentacijai (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->