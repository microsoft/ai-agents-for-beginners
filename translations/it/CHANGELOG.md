# Registro delle modifiche

Tutte le modifiche significative al corso **Agenti IA per principianti** sono documentate in questo file.

## [Rilasciato] — 2026-12-07

### Aggiunto

- **Indicazioni per accedere con un account personale Azure** in [Configurazione del corso](./00-course-setup/README.md), inclusi la selezione del tenant, il blocco facoltativo del tenant, l'accesso al progetto Foundry, la verifica della configurazione e la risoluzione dei problemi di autenticazione.
- **Esempi eseguibili di agenti prompt Foundry e harness Copilot** nella Lezione 02, insieme a indicazioni che confrontano i tipi di agenti prompt, hosted e altri agenti Microsoft.
- **Dipendenze A2A remote facoltative** nella [Lezione 11](./11-agentic-protocols/README.md), separate dall'installazione predefinita del corso perché il notebook del flusso di lavoro illustra la collaborazione in-process.
- **Corretto l'esempio di viaggio concorrente della Lezione 08** in modo che il pianificatore funzioni in modo indipendente, ogni risposta trasmessa in streaming sia etichettata con l'ID dell'esecutore e la guida corrisponda al grafo fan-out del notebook, spiegando quando usare una dipendenza sequenziale.

### Modificato

- **Aggiornate la panoramica del corso e le indicazioni per l'apprendimento** nel README principale e nella [Guida allo studio](./STUDY_GUIDE.md), chiarendo i percorsi Foundry, Azure OpenAI diretto e provider locale e collegando i prerequisiti delle lezioni.
- **Standardizzata l'autenticazione per i notebook Python Agent Framework basati su Foundry**, usando le credenziali di Azure CLI con selezione facoltativa del tenant e controlli preliminari utili. Non sono incluse impostazioni o credenziali Azure reali.
- **Aggiornate le versioni bloccate predefinite delle dipendenze SDK** e documentati separatamente l'adattatore A2A facoltativo e il relativo SDK in `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Migrato il server MCP della Lezione 11 all'API MCP SDK 2.x `MCPServer`**, aggiornato il client diretto per `streamable_http_client` e isolato il set di dipendenze MCP 1.x della demo Chainlit. L'esempio di protocollo illustra l'avanzamento e l'elicitation senza notifiche deprecate di campionamento o registrazione avviate dal server.
- **Corrette le indicazioni di autorizzazione dei test di verifica**, per usare Foundry Agent Consumer per l'identità del carico di lavoro invece del ruolo Foundry User dello sviluppatore.

### Convalida e limitazioni

- Gli attuali set di dipendenze root e Chainlit isolato sono stati risolti correttamente con `pip install --dry-run`; gli indici dei pacchetti pubblicati hanno confermato che le versioni bloccate di Agent Framework, Azure e MCP sono aggiornate.
- Sei test dell'archivio eventi MCP sono stati superati. Un'esecuzione di integrazione loopback con MCP SDK 2.3.0 ha elencato gli strumenti, accettato l'elicitation, eseguito tutti e tre gli strumenti del server e ricevuto le callback di avanzamento; anche il grafo di viaggio concorrente è stato superato con Agent Framework Core 1.26.0 usando agenti di test locali.
- Una convalida live precedente ha riguardato dieci notebook Python Agent Framework fondamentali e gli esempi di agente prompt e harness della Lezione 02, con il superamento di cinque test mirati di autenticazione. È precedente all'attuale aggiornamento delle dipendenze e non dimostra che tutti i notebook funzionino con le versioni bloccate attuali.
- La coppia di pacchetti A2A facoltativa ha superato i controlli delle dipendenze e la creazione locale del client. L'interoperabilità A2A remota non è stata testata.
- L'accesso con account personale, l'esecuzione di Foundry hosted, le esecuzioni dei notebook basate su Azure, il flusso di lavoro di connessione Bing della Lezione 08 e la distribuzione di agenti hosted non sono stati testati live; il flusso di lavoro della Lezione 08 è stato provato con agenti di test locali.
- Non sono state aggiunte impostazioni o credenziali di progetto reali e i file di traduzione non sono stati modificati.

## [Rilasciato] — 2026-12-02

### Aggiunto

- **Panoramica dei tipi di agenti Microsoft** nella [Lezione 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tabelle di confronto per gli agenti dichiarativi e con motore personalizzato di Microsoft 365 Copilot e gli agenti prompt, vocali basati su prompt e hosted di Microsoft Foundry; indicazioni sul runtime di Microsoft Copilot harness (anteprima); una guida alla scelta e tre domande di verifica delle conoscenze.
- **Collegamenti incrociati** dalla [Lezione 01](./01-intro-to-ai-agents/README.md), dalla [Lezione 14](./14-microsoft-agent-framework/README.md) e dalla [Lezione 16](./16-deploying-scalable-agents/README.md), oltre a collegamenti all'ingegneria del contesto e alla memoria nelle Lezioni 12 e 13.

### Modificato

- **Le indicazioni sui servizi della Lezione 02** ora usano Microsoft Foundry Agent Service (in precedenza Azure AI Agent Service), rimuovono l'affermazione generale sull'anteprima pubblica, distinguono lo stack V2 del corso dagli esempi legacy dell'SDK thread/run e rimandano alla documentazione aggiornata.
- **Le indicazioni sull'hosting della Lezione 16** distinguono ora la gestione dell'orchestrazione in un agente hosted dall'orchestrazione gestita da Foundry in un agente prompt. L'anteprima di Microsoft Copilot harness non è consigliata per i carichi di lavoro di produzione.
- **Le correzioni basate sulle fonti attuali** includono Work IQ Dev Tools come percorso pro-code consigliato per gli scenari supportati degli agenti dichiarativi Microsoft 365 e l'opzione di Copilot Studio per creare un agente basato su harness a partire da un agente con harness standard.

### Note e limitazioni note

- I flussi di lavoro dichiarativi di Foundry (anteprima) sono stati ritirati il **1 dicembre 2026**; la panoramica rimanda a Microsoft Agent Framework per l'orchestrazione basata sul codice e alle indicazioni sulla migrazione.
- Fonti verificate il **2 dicembre 2026**. Esempi di codice, notebook, dipendenze e CI non sono stati modificati. Le traduzioni e le immagini tradotte sono affidate a Co-op Translator dopo il merge.

## [Rilasciato] — 2026-07-14

Questa versione abbandona due modelli recentemente deprecati, migra i notebook rimanenti delle lezioni all'API stabile di Microsoft Agent Framework e convalida i notebook Python rispetto a una distribuzione Microsoft Foundry live.

### Modificato

- **Abbandono dei modelli deprecati (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Sia `gpt-4.1` sia `gpt-4.1-mini` sono ora deprecati (data di ritiro pubblicata: **14 ottobre 2026**). Ogni riferimento nel corso (documenti, `.env.example`, notebook ed esempi Python/.NET) è stato sostituito con `gpt-5-mini`, che non è deprecato. L'esempio di instradamento dei modelli della Lezione 16 mantiene il contrasto tra modello piccolo e grande usando `gpt-5-nano` (piccolo) e `gpt-5-mini` (grande). I file di terze parti incorporati ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), il testo storico di GitHub Models e le note sulle funzionalità della competenza `azure-openai-to-responses` sono stati lasciati invariati intenzionalmente.
- **Notebook sul passaggio di consegne della Lezione 14 migrato all'API stabile.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ora usa `agent_framework.orchestrations.HandoffBuilder` con `.with_start_agent(...)`, lo streaming basato su `HandoffAgentUserRequest.create_response(...)` e `event.type` e `FoundryChatClient` (in sostituzione dei simboli rimossi pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent`).
- **Notebook human-in-the-loop della Lezione 14 migrato all'API stabile.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) ora mette in pausa tramite `ctx.request_info(...)` + `@response_handler` (in sostituzione di `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`, rimossi), viene creato con `WorkflowBuilder(start_executor=..., output_executors=[...])`, gestisce l'output strutturato tramite `default_options={"response_format": ...}` e usa una risposta scriptata per consentire l'esecuzione del notebook senza supervisione (senza `input()` bloccante).
- **Configurazione dell'ambiente** ([.env.example](../../.env.example)): i nomi delle distribuzioni dei modelli sono stati cambiati in `gpt-5-mini`; sono stati aggiunti `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (instradamento della Lezione 16) e il parametro `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` precedentemente mancante (browser-use della Lezione 15).
- **Dipendenze** ([requirements.txt](../../requirements.txt)): `agent-framework`, `agent-framework-foundry` e `agent-framework-openai` sono stati bloccati alla versione `~=1.10.0` per ottenere un set coerente e convalidato (la versione 1.11.0 introduce modifiche sperimentali e incompatibili alle API usate da queste lezioni).

### Note e limitazioni note

- **Convalidato con Microsoft Foundry live.** I notebook Python sono stati eseguiti in modalità headless con `nbconvert` rispetto a un progetto Microsoft Foundry usando `gpt-5-mini` (e `gpt-5-nano` per l'instradamento della Lezione 16). Distribuisci nel tuo progetto modelli equivalenti non deprecati; i notebook leggono il nome della distribuzione da `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Alcune lezioni richiedono ancora risorse aggiuntive.** La Lezione 05 necessita di Azure AI Search; il flusso di lavoro Bing-grounding della Lezione 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) necessita di una connessione Bing e degli strumenti hosted di Microsoft Foundry Agent Service; la Lezione 13 (Cognee) e la Lezione 17 (Foundry Local) necessitano dei propri runtime.

## [Rilasciato] — 2026-07-13

Questa versione aggiunge due nuove lezioni che completano il percorso di distribuzione — portando gli agenti su larga scala fino a Microsoft Foundry e riducendoli fino a una singola workstation — oltre a una pipeline di test di verifica, una navigazione del corso aggiornata, nuove competenze per gli studenti e un marchio rinnovato.

### Aggiunto

- **Lezione 16 — Distribuzione di agenti scalabili con Microsoft Foundry.** Nuova lezione [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) e notebook eseguibile [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) per creare un agente di assistenza clienti per la produzione (strumenti, RAG, memoria, instradamento dei modelli, memorizzazione nella cache delle risposte, approvazione umana, un passaggio di valutazione e tracciamento OpenTelemetry), con diagrammi Mermaid di sviluppo/distribuzione/runtime, una verifica delle conoscenze, un compito e una sfida.
- **Lezione 17 — Creazione di agenti IA locali con Foundry Local e Qwen.** Nuova lezione [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) e notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) per creare un assistente tecnico interamente sul dispositivo (chiamate di funzioni Qwen tramite Foundry Local, strumenti file isolati in sandbox, RAG locale con Chroma, MCP locale facoltativo), con diagrammi solo locale / RAG locale / chiamata di strumenti, una verifica delle conoscenze, un compito e una sfida.
- **Pipeline di test di verifica.** Nuovo flusso di lavoro [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) e cataloghi per le singole lezioni in [tests/](./tests/README.md) per gli agenti distribuibili delle Lezioni 01, 04, 05 e 16, con un README indice che associa ciascun catalogo alla relativa lezione e al nome dell'agente hosted. Alla Lezione 16 è stata aggiunta una sezione "Convalida di un agente distribuito con test di verifica"; alle Lezioni 01/04/05 è stato aggiunto un rimando facoltativo ai test di verifica.
- **Competenze per gli studenti.** Nuove competenze Agent Skills in `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (raccolta delle indicazioni delle Lezioni 16 e 17) e [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (come convalidare gli esempi dei notebook rispetto a una configurazione Microsoft Foundry / Azure OpenAI live).
- **Runner per la convalida dei notebook.** Nuovo [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) che esegue ogni notebook Python in modalità headless con `nbconvert` e stampa una matrice PASS/FAIL (oltre a `results.json`). Rileva automaticamente la radice del repository e Python, esclude per impostazione predefinita i notebook non appartenenti al corso (`.venv`, `site-packages`, `translations`, risorse modello delle competenze) e i notebook `.NET`, e supporta `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` e `-Python`.
- **Navigazione del corso.** Aggiunti collegamenti alla lezione precedente/successiva per le Lezioni 11–15 (prima mancanti), in modo che l'intero corso sia collegato in entrambe le direzioni da 00 a 18.
- **Nuove miniature.** Miniature delle lezioni per le Lezioni 16 e 17, oltre a una nuova immagine social del repository [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (ora promuove le due nuove lezioni e l'URL `aka.ms/ai-agents-beginners`).
- **Dipendenze** ([requirements.txt](../../requirements.txt)): aggiunti `foundry-local-sdk` e `chromadb` per la Lezione 17.

### Modificato

- **Tabella delle lezioni del [README.md](./README.md) principale**: ora le Lezioni 16 e 17 rimandano ai relativi contenuti (prima indicati come "In arrivo"); immagine del repository aggiornata a `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: aggiunte le Lezioni 16 e 17 alla guida dettagliata delle lezioni e ai percorsi di apprendimento, oltre a una sezione "Convalida degli agenti distribuiti con test di verifica".
- **[AGENTS.md](./AGENTS.md)**: aggiornati il numero e la descrizione delle lezioni (00–18), aggiunta una sezione sulla convalida tramite test di verifica e aggiunti esempi di denominazione dei campioni delle Lezioni 16/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Lezione precedente" ora rimanda alla Lezione 17 (prima rimandava alla Lezione 15), completando la sequenza.
- **Riferimenti ai modelli standardizzati su modelli non deprecati.** Sostituiti tutti i riferimenti a `gpt-4o` / `gpt-4o-mini` nel corso (documentazione, `.env.example`, notebook e sample Python/.NET) con `gpt-4.1-mini` — `gpt-4o` (tutte le versioni) verrà ritirato nel 2026. L'esempio di routing dei modelli della Lezione 16 mantiene un contrasto tra modelli piccoli e grandi usando `gpt-4.1-mini` (piccolo) e `gpt-4.1` (grande). I notebook Python ora selezionano il modello dalle variabili d'ambiente (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) invece di specificare un nome di modello direttamente nel codice.

### Note e limitazioni note

- **Autorizzazione dei test di smoke.** Configurare i segreti OIDC di Azure (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) e assegnare l'identità del carico di lavoro **Foundry Agent Consumer** a ogni agente di destinazione, oppure a livello di progetto quando si testano più agenti. L'identità del flusso di lavoro non necessita del ruolo **Foundry User** dello sviluppatore. Vedere [tests/README.md](./tests/README.md).
- **La Lezione 17 è solo locale.** Non dispone di un endpoint Foundry Responses, quindi l'azione di test di smoke non è applicabile; convalidarla eseguendo il notebook sulla propria workstation.

## [Rilasciato] — 2026-07-06

Questa versione migra il corso all'**API Azure OpenAI Responses**, standardizza i nomi dei prodotti su **Microsoft Foundry** e **Microsoft Agent Framework (MAF)**, ritira GitHub Models, aggiorna le versioni degli SDK e aggiunge nuovi contenuti sui modelli locali e sull'hosting di altri framework su Foundry.

### Aggiunto

- **Skill di migrazione** — Installata la Agent Skill [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (da [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) in `.agents/skills/`, con i relativi riferimenti e lo script dello scanner.
- **Foundry Local (esecuzione dei modelli sul dispositivo)** — Nuova sezione "Provider alternativo: Foundry Local" in [00-course-setup/README.md](./00-course-setup/README.md) che illustra l'installazione (`winget` / `brew`), `foundry model run`, `foundry-local-sdk` e il collegamento di `FoundryLocalManager` a Microsoft Agent Framework tramite `OpenAIChatClient`.
- **Hosting di agenti LangChain / LangGraph su Microsoft Foundry** — Nuova sezione in [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) e sample eseguibile [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) che usa `langchain-azure-ai[hosting]` e `ResponsesHostServer` (il protocollo `/responses`), basato su [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nuova sezione "Esempio reale: Microsoft Project Opal" in [15-browser-use/README.md](./15-browser-use/README.md) che presenta Opal come agente aziendale per l'uso del computer e lo collega ai concetti del corso (human-in-the-loop, fiducia/sicurezza, pianificazione, Skills).
- **Secondo sample Python della Lezione 02** — Aggiunto [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (vedere "Modificato" — migrato dal precedente notebook Semantic Kernel) e inserito un collegamento nel README della lezione.
- Aggiunta la sezione **Modelli e provider** a [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Modificato

- **Chat Completions → Responses API (Python).** I sample che chiamavano direttamente il modello sono stati migrati da Chat Completions a Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), usando il client `OpenAI` con l'endpoint stabile Azure OpenAI `/openai/v1/` (senza `api_version`). I sample interessati includono:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — la guida completa all'uso delle funzioni (schema dello strumento convertito nel formato Responses, risultati dello strumento restituiti come `function_call_output`, `max_output_tokens` e così via).
- **GitHub Models → Azure OpenAI.** GitHub Models è deprecato (il ritiro è previsto per **luglio 2026**) e non supporta Responses API. Tutti i percorsi di codice di GitHub Models sono stati convertiti ad Azure OpenAI / Microsoft Foundry nei sample Python e .NET:
  - Python: notebook del flusso di lavoro della Lezione 08 (`01`–`03`), Lezione 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + documentazione complementare `.md`, e i notebook/`.md` del flusso di lavoro dotNET della Lezione 08 (`01`–`03`) ora usano `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` con `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Il precedente `02-semantic-kernel.ipynb` è stato riscritto per usare Microsoft Agent Framework con Azure OpenAI (Responses API) e rinominato in `02-python-agent-framework-azure-openai.ipynb`.
- **Standardizzazione su `FoundryChatClient` + `as_agent`.** Il codice nei README e nei notebook che faceva riferimento a `AzureAIProjectAgentProvider` è stato standardizzato sul modello canonico usato dalla Lezione 01 e dai sample del framework stesso: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` con `provider.as_agent(...)`. Aggiornato nei README e nei notebook delle Lezioni 02–14 (ad esempio, la memoria della Lezione 13, tutti i notebook della Lezione 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Nomi dei prodotti.** Rinominati in tutti i contenuti in inglese:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Invariati: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" e i nomi delle variabili d'ambiente.)
- **Dipendenze** ([requirements.txt](../../requirements.txt)):
  - Bloccate le versioni di `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Bloccata la versione di `openai>=1.108.1` (minima per Responses API).
  - Rimosso `azure-ai-inference` (usato solo dai sample GitHub Models migrati).
- **Configurazione dell'ambiente** ([.env.example](../../.env.example)): rimosse le variabili di GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); aggiunte `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` e `AZURE_OPENAI_API_KEY`, opzionale; aggiornati i nomi a Microsoft Foundry.
- **Documentazione** — Aggiornati [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) e [STUDY_GUIDE.md](./STUDY_GUIDE.md) in base a quanto sopra (variabili d'ambiente di configurazione, snippet di verifica, indicazioni sui provider, nomi).

### Rimosso

- Passaggi di onboarding e variabili d'ambiente di GitHub Models dalla documentazione di configurazione (sostituiti da Azure OpenAI / Microsoft Foundry).

### Sicurezza / Privacy (pulizia per la condivisione pubblica)

- Cancellati gli output di esecuzione dei notebook Jupyter che esponevano un vero **ID sottoscrizione Azure**, nomi di gruppi di risorse / risorse e ID di connessione Bing, oltre a **percorsi locali dei file e nomi utente** dello sviluppatore, in:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Verificato che nei contenuti in inglese tracciati non rimangano chiavi API, token, ID di sottoscrizione o percorsi personali (i riferimenti a `GITHUB_TOKEN` rimasti sono il token GitHub Actions nei flussi di lavoro e il PAT del server GitHub MCP nella configurazione della Lezione 11 — entrambi legittimi e non correlati a GitHub Models).

### Note e limitazioni note

- **Non eseguiti/compilati.** Si tratta di sample didattici aggiornati per garantire la correttezza delle API e dei nomi; non sono stati eseguiti su risorse Azure attive e i sample .NET non sono stati compilati in questo ambiente. Convalidarli sulla propria distribuzione Microsoft Foundry / Azure OpenAI.
- **La distribuzione del modello deve supportare Responses API.** Usare una distribuzione come `gpt-4.1-mini`, `gpt-4.1` o un modello `gpt-5.x`. I modelli più vecchi supportano le funzionalità principali di Responses, ma non tutte le funzionalità.
- **Versione di Agent Framework.** I sample sono destinati alla versione più recente di MAF (`>=1.10.0`). La chiamata canonica per la creazione dell'agente è `client.as_agent(...)`; le API sono state convalidate sulla documentazione pubblicata del framework e su una build installata. Se si specifica una versione diversa, verificare la disponibilità dei metodi (`as_agent` rispetto a `create_agent`).
- **Il notebook 04 del flusso di lavoro della Lezione 08** mantiene intenzionalmente `AzureAIAgentClient` (da `agent-framework-azure-ai`) perché usa strumenti ospitati da Microsoft Foundry Agent Service (Bing grounding, interprete di codice); è già basato su Responses.
- **Distribuzione predefinita .NET.** Due sample del flusso di lavoro dotNET della Lezione 08 specificavano in precedenza un modello specifico direttamente nel codice; ora usano per impostazione predefinita `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Se un sample si basa su input multimodali/visivi, impostare `AZURE_OPENAI_DEPLOYMENT` su un modello adatto.
- **Foundry Local** espone un endpoint **Chat Completions** compatibile con OpenAI ed è destinato allo sviluppo locale; per l'intero set di funzionalità di Responses API, usare Azure OpenAI / Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->