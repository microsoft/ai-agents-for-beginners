---
name: microsoft-docs
---
# Microsoft Docs

Uurimisoskus Microsofti tehnoloogiaökosüsteemi jaoks. Hõlmab learn.microsoft.com-i ja väljaspool seda asuvat dokumentatsiooni (VS Code'i, GitHubi, Aspire'i ja Agent Frameworki repositooriumid).

---

## Vaikimisi: Microsoft Learn MCP

Kasuta neid tööriistu **kõigeks aadressil learn.microsoft.com** — Azure'i, .NET-i, M365, Power Platformi, Agent Frameworki, Semantic Kerneli, Windowsi ja muu jaoks. See on enamiku Microsofti dokumentatsiooni puudutavate päringute puhul peamine tööriist.

| Tööriist | Eesmärk |
|------|---------|
| `microsoft_docs_search` | Otsi learn.microsoft.com-ist — mõisted, juhendid, õpetused, seadistamine |
| `microsoft_code_sample_search` | Leia Learn'i dokumentatsioonist töötavaid koodinäiteid. Edasta `language` (`python`, `csharp`, jne.) parimate tulemuste saamiseks |
| `microsoft_docs_fetch` | Hangi konkreetse URL-i täielik lehesisu (kui otsingukatkenditest ei piisa) |

Kasuta `microsoft_docs_fetch` pärast otsingut, kui vajad täielikke õpetusi, kõiki seadistusvalikuid või kui otsingukatkendid on kärbitud.

---

## Erandid: millal kasutada muid tööriistu

Järgmised kategooriad asuvad **väljaspool** learn.microsoft.com-i. Kasuta selle asemel määratud tööriista.

### Aspire — kasuta Aspire MCP Serverit (eelistatult) või Context7-t

Aspire'i dokumentatsioon asub aadressil **aspire.dev**, mitte Learnis. Parim tööriist sõltub sinu Aspire CLI versioonist:

**CLI 13.2+** (soovitatav) — Aspire MCP server sisaldab sisseehitatud dokumentatsiooniotsingu tööriistu:

| MCP-tööriist | Kirjeldus |
|----------|-------------|
| `list_docs` | Loetleb kogu aspire.dev-is saadaoleva dokumentatsiooni |
| `search_docs` | Kaalutud leksikaalne otsing aspire.dev-i sisu seast |
| `get_doc` | Toob slug'i järgi konkreetse dokumendi |

Need kuuluvad Aspire CLI 13.2 juurde ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Värskendamiseks: `aspire update --self --channel daily`.

**CLI 13.1** — MCP-server pakub integratsiooniotsingut (`list_integrations`, `get_integration_docs`) kuid **mitte** dokumentatsiooniotsingut. Kasuta selle asemel Context7-t:

| Teegi ID | Kasutus |
|---|---|
| `/microsoft/aspire.dev` | Peamine — juhendid, integratsioonid, CLI viide, juurutamine |
| `/microsoft/aspire` | Käitusaja lähtekood — API sisemised üksikasjad, teostus |
| `/communitytoolkit/aspire` | Kogukonna integratsioonid — Go, Java, Node.js, Ollama |

### VS Code — kasuta Context7-t

VS Code'i dokumentatsioon asub aadressil **code.visualstudio.com**, mitte Learnis.

| Teegi ID | Kasutus |
|---|---|
| `/websites/code_visualstudio` | Kasutaja dokumentatsioon — sätted, funktsioonid, silumine, kaugseadistus |
| `/websites/code_visualstudio_api` | Laienduse API — veebivaated, TreeView'd, käsud, laienduste arenduspunktid |

### GitHub — kasuta Context7-t

GitHubi dokumentatsioon asub aadressil **docs.github.com** ja **cli.github.com**.

| Teegi ID | Kasutus |
|---|---|
| `/websites/github_en` | Actions, API, repositooriumid, turvalisus, haldus, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) käsud ja lipud |

### Agent Framework — kasuta Learn MCP-d + Context7-t

Agent Frameworki õpetused on aadressil learn.microsoft.com (kasuta `microsoft_docs_search`), kuid **GitHubi repositoorium** sisaldab API-taseme üksikasju, mis on sageli avaldatud dokumentatsioonist ees — eriti DevUI REST API viidet, CLI valikuid ja .NET-i integratsiooni.

| Teegi ID | Kasutus |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Õpetused — DevUI juhendid, jälgimine, töövoo orkestreerimine |
| `/microsoft/agent-framework` | API üksikasjad — DevUI REST-i lõpp-punktid, CLI lipud, autentimine, .NET `AddDevUI`/`MapDevUI` |

**DevUI nipp:** Küsi Learn'i veebisaidi lähtekoodist juhiseid, seejärel repositooriumi lähtekoodist API-taseme üksikasju (lõpp-punktide skeemid, puhverserveri seadistus, autentimistõendid).

---

## Context7 seadistamine

Mis tahes Context7 päringu puhul lahenda esmalt teegi ID (üks kord seansi jooksul):

1. Kutsu `mcp_context7_resolve-library-id` koos tehnoloogia nimega
2. Kutsu `mcp_context7_query-docs` tagastatud teegi ID ja konkreetse päringuga

---

## Tõhusate päringute koostamine

Ole konkreetne — lisa versioon, eesmärk ja programmeerimiskeel:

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

Lisa kontekst:
- **Versioon** kui see on asjakohane (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Ülesande eesmärk** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Keel** mitmekeelse dokumentatsiooni puhul (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->