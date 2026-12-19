---
name: microsoft-docs
---
# Microsoft Docs

Competențe de cercetare pentru ecosistemul de tehnologii Microsoft. Acoperă learn.microsoft.com și documentația găzduită în afara acestuia (VS Code, GitHub, depozitele Aspire și Agent Framework).

---

## Implicit: Microsoft Learn MCP

Folosiți aceste instrumente pentru **tot ce se află pe learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows și altele. Acesta este instrumentul principal pentru marea majoritate a solicitărilor privind documentația Microsoft.

| Instrument | Scop |
|------|---------|
| `microsoft_docs_search` | Căutați pe learn.microsoft.com — concepte, ghiduri, tutoriale, configurare |
| `microsoft_code_sample_search` | Găsiți fragmente de cod funcționale din documentația Learn. Transmiteți `language` (`python`, `csharp`, etc.) pentru rezultate optime |
| `microsoft_docs_fetch` | Obțineți conținutul complet al unei pagini de la un anumit URL (când fragmentele din rezultatele căutării nu sunt suficiente) |

Folosiți `microsoft_docs_fetch` după căutare când aveți nevoie de tutoriale complete, de toate opțiunile de configurare sau când fragmentele din rezultatele căutării sunt trunchiate.

---

## Excepții: când să folosiți alte instrumente

Următoarele categorii se găsesc **în afara** learn.microsoft.com. Folosiți în schimb instrumentul specificat.

### Aspire — Folosiți Aspire MCP Server (recomandat) sau Context7

Documentația Aspire se găsește pe **aspire.dev**, nu pe Learn. Cel mai bun instrument depinde de versiunea CLI Aspire:

**CLI 13.2+** (recomandat) — Serverul MCP Aspire include instrumente de căutare în documentație:

| Instrument MCP | Descriere |
|----------|-------------|
| `list_docs` | Listează toată documentația disponibilă pe aspire.dev |
| `search_docs` | Căutare lexicală ponderată în conținutul aspire.dev |
| `get_doc` | Preia un anumit document după slug |

Acestea sunt incluse în Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Pentru actualizare: `aspire update --self --channel daily`.

**CLI 13.1** — Serverul MCP oferă căutarea integrărilor (`list_integrations`, `get_integration_docs`) dar **nu** căutarea în documentație. Folosiți Context7 ca alternativă:

| ID bibliotecă | Utilizare |
|---|---|
| `/microsoft/aspire.dev` | Principal — ghiduri, integrări, referință CLI, implementare |
| `/microsoft/aspire` | Codul sursă al runtime-ului — elemente interne ale API-ului, detalii de implementare |
| `/communitytoolkit/aspire` | Integrări comunitare — Go, Java, Node.js, Ollama |

### VS Code — Folosiți Context7

Documentația VS Code se găsește pe **code.visualstudio.com**, nu pe Learn.

| ID bibliotecă | Utilizare |
|---|---|
| `/websites/code_visualstudio` | Documentația pentru utilizatori — setări, funcționalități, depanare, dezvoltare la distanță |
| `/websites/code_visualstudio_api` | API-ul extensiilor — webviews, TreeViews, comenzi, puncte de extensie |

### GitHub — Folosiți Context7

Documentația GitHub se găsește pe **docs.github.com** și **cli.github.com**.

| ID bibliotecă | Utilizare |
|---|---|
| `/websites/github_en` | Actions, API, depozite, securitate, administrare, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) comenzi și opțiuni |

### Agent Framework — Folosiți Learn MCP + Context7

Tutorialele Agent Framework sunt pe learn.microsoft.com (utilizați `microsoft_docs_search`), însă **depozitul GitHub** conține detalii la nivel de API, adesea mai actuale decât documentația publicată — în special referința API REST DevUI, opțiunile CLI și integrarea .NET.

| ID bibliotecă | Utilizare |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Tutoriale — ghiduri DevUI, urmărire, orchestrarea fluxurilor de lucru |
| `/microsoft/agent-framework` | Detalii API — endpointuri REST DevUI, opțiuni CLI, autentificare, .NET `AddDevUI`/`MapDevUI` |

**Sfat DevUI:** Interogați sursa site-ului Learn pentru ghiduri practice, apoi sursa depozitului pentru detalii specifice la nivel de API (scheme de endpointuri, configurarea proxy-ului, tokenuri de autentificare).

---

## Configurarea Context7

Pentru orice interogare Context7, rezolvați mai întâi ID-ul bibliotecii (o singură dată pentru fiecare sesiune):

1. Apelați `mcp_context7_resolve-library-id` cu numele tehnologiei
2. Apelați `mcp_context7_query-docs` cu ID-ul bibliotecii returnat și o interogare specifică

---

## Formularea unor interogări eficiente

Fiți specifici — includeți versiunea, intenția și limbajul:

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

Includeți contextul:
- **Versiune** când este relevantă (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Intenția sarcinii** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Limbaj** pentru documentație multilingvă (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->