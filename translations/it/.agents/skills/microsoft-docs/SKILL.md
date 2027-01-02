---
name: microsoft-docs
---
# Microsoft Docs

Competenze di ricerca per l’ecosistema tecnologico Microsoft. Include learn.microsoft.com e la documentazione disponibile al di fuori del sito (VS Code, GitHub, repository di Aspire e Agent Framework).

---

## Impostazione predefinita: Microsoft Learn MCP

Usa questi strumenti per **tutto ciò che si trova su learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows e altro. È lo strumento principale per la grande maggioranza delle richieste sulla documentazione Microsoft.

| Strumento | Scopo |
|------|---------|
| `microsoft_docs_search` | Cerca in learn.microsoft.com — concetti, guide, esercitazioni, configurazione |
| `microsoft_code_sample_search` | Trova frammenti di codice funzionanti dalla documentazione di Learn. Passa `language` (`python`, `csharp`, ecc.) per ottenere i migliori risultati |
| `microsoft_docs_fetch` | Ottieni il contenuto completo della pagina da un URL specifico (quando gli estratti della ricerca non bastano) |

Usa `microsoft_docs_fetch` dopo la ricerca quando ti servono esercitazioni complete, tutte le opzioni di configurazione o quando gli estratti della ricerca sono troncati.

---

## Eccezioni: quando usare altri strumenti

Le categorie seguenti si trovano **al di fuori di** learn.microsoft.com. Usa invece lo strumento indicato.

### Aspire — usa Aspire MCP Server (preferito) o Context7

La documentazione di Aspire si trova su **aspire.dev**, non su Learn. Lo strumento migliore dipende dalla versione della CLI di Aspire:

**CLI 13.2+** (consigliato) — Il server MCP di Aspire include strumenti integrati per la ricerca nella documentazione:

| Strumento MCP | Descrizione |
|----------|-------------|
| `list_docs` | Elenca tutta la documentazione disponibile su aspire.dev |
| `search_docs` | Ricerca lessicale ponderata nei contenuti di aspire.dev |
| `get_doc` | Recupera un documento specifico tramite slug |

Sono inclusi in Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Per aggiornare: `aspire update --self --channel daily`.

**CLI 13.1** — Il server MCP fornisce la ricerca delle integrazioni (`list_integrations`, `get_integration_docs`) ma **non** la ricerca della documentazione. In alternativa, usa Context7:

| ID libreria | Usa per |
|---|---|
| `/microsoft/aspire.dev` | Principale — guide, integrazioni, riferimento della CLI, distribuzione |
| `/microsoft/aspire` | Sorgente di runtime — dettagli interni delle API, dettagli di implementazione |
| `/communitytoolkit/aspire` | Integrazioni della community — Go, Java, Node.js, Ollama |

### VS Code — usa Context7

La documentazione di VS Code si trova su **code.visualstudio.com**, non su Learn.

| ID libreria | Usa per |
|---|---|
| `/websites/code_visualstudio` | Documentazione utente — impostazioni, funzionalità, debug, sviluppo remoto |
| `/websites/code_visualstudio_api` | API delle estensioni — webview, TreeView, comandi, punti di contribuzione |

### GitHub — usa Context7

La documentazione di GitHub si trova su **docs.github.com** e **cli.github.com**.

| ID libreria | Usa per |
|---|---|
| `/websites/github_en` | Actions, API, repository, sicurezza, amministrazione, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) comandi e flag |

### Agent Framework — usa Learn MCP + Context7

Le esercitazioni di Agent Framework si trovano su learn.microsoft.com ((usa `microsoft_docs_search`), ma il **repository GitHub** contiene dettagli a livello di API spesso più aggiornati rispetto alla documentazione pubblicata — in particolare il riferimento all’API REST di DevUI, le opzioni della CLI e l’integrazione .NET.

| ID libreria | Usa per |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Esercitazioni — guide di DevUI, tracciamento, orchestrazione dei flussi di lavoro |
| `/microsoft/agent-framework` | Dettagli API — endpoint REST di DevUI, flag della CLI, autenticazione, .NET `AddDevUI`/`MapDevUI` |

**Suggerimento su DevUI:** Consulta il codice sorgente del sito Learn per le guide pratiche, quindi il codice sorgente del repository per i dettagli specifici delle API (schemi degli endpoint, configurazione del proxy, token di autenticazione).

---

## Configurazione di Context7

Per qualsiasi query su Context7, risolvi prima l’ID della libreria (una volta per sessione):

1. Chiama `mcp_context7_resolve-library-id` con il nome della tecnologia
2. Chiama `mcp_context7_query-docs` con l’ID della libreria restituito e una query specifica

---

## Come formulare query efficaci

Sii specifico: includi versione, obiettivo e linguaggio:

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

Includi il contesto:
- **Versione** quando pertinente (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Obiettivo dell’attività** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Linguaggio** per documentazione multilingue (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->