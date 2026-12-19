# Registro delle modifiche

Tutte le modifiche degne di nota al **AI Agents for Beginners** corso sono documentate in questo file.

## [Released] — 2026-12-07

### Aggiunto

- **Indicazioni per l'accesso ad Azure con un account personale** in [Configurazione del corso](./00-course-setup/README.md), inclusi la selezione del tenant, l'associazione facoltativa a un tenant, l'accesso ai progetti Foundry, la verifica della configurazione e la risoluzione dei problemi di autenticazione.
- **Esempi eseguibili di agenti prompt di Foundry e di harness Copilot** nella Lezione 02, insieme a indicazioni che confrontano agenti prompt, hosted e altri tipi di agenti Microsoft.
- **Dipendenze A2A remote facoltative** nella [Lezione 11](./11-agentic-protocols/README.md), separate dall'installazione predefinita del corso poiché il notebook del flusso di lavoro dimostra la collaborazione in-process.
- **Corretto l'esempio di viaggio concorrente della Lezione 08** in modo che il pianificatore funzioni in modo indipendente, ogni risposta trasmessa in streaming sia contrassegnata con l'ID dell'executor e la guida corrisponda al grafo fan-out del notebook e spieghi quando usare una dipendenza sequenziale.

### Modificato

- **Aggiornati la panoramica del corso e i suggerimenti per l'apprendimento** nel README principale e nella [Guida allo studio](./STUDY_GUIDE.md), chiarendo i percorsi Foundry, Azure OpenAI diretto e provider locale e rimandando ai prerequisiti delle lezioni.
- **Standardizzata l'autenticazione per i notebook Python Agent Framework basati su Foundry** usando le credenziali di Azure CLI, con selezione facoltativa del tenant e controlli preliminari utili. Non sono incluse impostazioni Azure attive né credenziali.
- **Aggiornati i pin delle dipendenze SDK predefinite** e documentati separatamente l'adattatore A2A facoltativo e il relativo SDK in `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Migrato il server MCP della Lezione 11 a MCP SDK 2.x `MCPServer` API**, aggiornato il client diretto per `streamable_http_client`e isolato il set di dipendenze MCP 1.x della demo Chainlit. L'esempio di protocollo dimostra l'avanzamento e l'elicitazione senza notifiche obsolete di campionamento o registrazione avviate dal server.
- **Corrette le indicazioni di autorizzazione dei test smoke** per usare Foundry Agent Consumer per l'identità del carico di lavoro invece del ruolo Foundry User dello sviluppatore.

### Convalida e limitazioni

- Gli attuali set di dipendenze root e Chainlit isolato sono stati risolti correttamente con `pip install --dry-run`; gli indici dei pacchetti pubblicati hanno confermato che le versioni fissate di Agent Framework, Azure e MCP sono aggiornate.
- Sei test dell'event store MCP sono stati superati. Un'esecuzione d'integrazione loopback con MCP SDK 2.3.0 ha elencato gli strumenti, accettato l'elicitazione, eseguito tutti e tre gli strumenti del server e ricevuto callback di avanzamento; anche il grafo di viaggio concorrente è stato superato con Agent Framework Core 1.26.0 usando agenti di test locali.
- La convalida live precedente aveva coperto dieci notebook Python Agent Framework principali e gli esempi di agente prompt e harness della Lezione 02, con il superamento di cinque test mirati sull'autenticazione. È precedente all'attuale aggiornamento delle dipendenze e non dimostra che tutti i notebook siano eseguibili con i pin attuali.
- La coppia di pacchetti A2A facoltativi ha superato i controlli delle dipendenze e la creazione locale del client. L'interoperabilità A2A remota non è stata testata.
- L'accesso con account personale, l'esecuzione di Foundry hosted, le esecuzioni dei notebook basate su Azure, il flusso di connessione Bing della Lezione 08 e la distribuzione di agenti hosted non sono stati testati dal vivo; il flusso di lavoro della Lezione 08 è stato provato con agenti di test locali.
- Non sono state aggiunte impostazioni di progetto live né credenziali e i file di traduzione non sono stati modificati.

## [Released] — 2026-12-02

### Aggiunto

- **Panoramica dei tipi di agenti Microsoft** nella [Lezione 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tabelle comparative per gli agenti declarative di Microsoft 365 Copilot/con motore personalizzato e gli agenti prompt, prompt vocali e hosted di Microsoft Foundry; indicazioni sul runtime dell'harness Copilot Microsoft (in anteprima) ; guida alla scelta e tre domande di verifica dell'apprendimento.
- **Rimandi incrociati** tra [Lezione 01](./01-intro-to-ai-agents/README.md), [Lezione 14](./14-microsoft-agent-framework/README.md), e [Lezione 16](./16-deploying-scalable-agents/README.md), oltre a collegamenti all'ingegneria del contesto e alla memoria nelle Lezioni 12 e 13.

### Modificato

- **Le indicazioni sui servizi della Lezione 02** ora usano Microsoft Foundry Agent Service (in precedenza Azure AI Agent Service), rimuovono l'affermazione generale che fosse in anteprima pubblica, distinguono lo stack V2 del corso dagli esempi legacy dell'SDK thread/run e rimandano alla documentazione aggiornata.
- **Le indicazioni di hosting della Lezione 16** ora distinguono l'orchestrazione gestita dal proprietario in un agente hosted da quella gestita da Foundry in un agente prompt. L'anteprima dell'harness Copilot Microsoft non è consigliata per carichi di lavoro di produzione.
- **Le correzioni basate sulle fonti attuali** includono Work IQ Dev Tools come percorso pro-code consigliato per gli scenari supportati di agenti declarative Microsoft 365 e l'opzione di Copilot Studio per creare un agente basato su harness a partire da un agente con harness standard.

### Note e limitazioni note

- I flussi di lavoro declarative di Foundry (in anteprima) sono stati ritirati il **1 dicembre 2026**; ; la panoramica rimanda al framework Microsoft Agent Framework per l'orchestrazione basata sul codice e alle indicazioni per la migrazione.
- Fonti verificate il **2 dicembre 2026**. Esempi di codice, notebook, dipendenze e CI non sono stati modificati. Le traduzioni e le immagini tradotte sono lasciate a Co-op Translator dopo il merge.

## [Released] — 2026-07-14

Questa versione abbandona due modelli appena deprecati, migra i notebook rimanenti delle lezioni all'API stabile di Microsoft Agent Framework e convalida i notebook Python rispetto a una distribuzione live di Microsoft Foundry.

### Modificato

- **Abbandonati i modelli deprecati (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Sia `gpt-4.1` sia `gpt-4.1-mini` sono ora deprecati (data di ritiro pubblicata **14 ottobre 2026**). Sono stati sostituiti tutti i riferimenti del corso (documentazione, `.env.example`e Python/notebook ed esempi .NET) con il modello non deprecato `gpt-5-mini`. L'esempio di instradamento dei modelli della Lezione 16 mantiene un piccolo/e un grande contrasto usando `gpt-5-nano` (small) e `gpt-5-mini` (large). I file di terze parti inclusi ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), il testo storico di GitHub Models e `azure-openai-to-responses` le note sulle funzionalità dello skill sono stati lasciati intenzionalmente invariati.
- **Notebook di handoff della Lezione 14 migrato all'API stabile.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ora usa `agent_framework.orchestrations.HandoffBuilder` con streaming basato su `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`e `FoundryChatClient` (sostituendo i simboli rimossi precedenti alla versione 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` simboli).
- **Notebook human-in-the-loop della Lezione 14 migrato all'API stabile.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) ora si mette in pausa tramite `ctx.request_info(...)` + `@response_handler` (sostituendo il `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)rimosso, si compila con `WorkflowBuilder(start_executor=..., output_executors=[...])`, gestisce l'output strutturato tramite `default_options={"response_format": ...}`, e usa una risposta programmata in modo che il notebook venga eseguito senza intervento (senza blocchi `input()`).
- **Configurazione dell'ambiente** ([.env.example](../../.env.example)): i nomi delle distribuzioni dei modelli sono stati sostituiti con `gpt-5-mini`; aggiunti `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (instradamento della Lezione 16) e il `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (uso del browser della Lezione 15).
- **Dipendenze** ([requirements.txt](../../requirements.txt)): fissati `agent-framework`, `agent-framework-foundry`, e `agent-framework-openai` a `~=1.10.0` per un set coerente e convalidato (la versione 1.11.0 include modifiche sperimentali incompatibili alle interfacce usate da queste lezioni).

### Note e limitazioni note

- **Convalidato con Microsoft Foundry live.** I notebook Python sono stati eseguiti senza interfaccia in modalità headless con `nbconvert` rispetto a un progetto Microsoft Foundry usando `gpt-5-mini` (e `gpt-5-nano` per l'instradamento della Lezione 16). Distribuite modelli equivalenti non deprecati nel vostro progetto; i notebook leggono il nome della distribuzione da `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Per alcune lezioni sono ancora necessarie risorse aggiuntive.** La Lezione 05 richiede Azure AI Search; il flusso di grounding Bing della Lezione 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) richiede una connessione Bing e strumenti hosted di Microsoft Foundry Agent Service; la Lezione 13 (Cognee) e la Lezione 17 (Foundry Local) richiedono i rispettivi runtime.

## [Released] — 2026-07-13

Questa versione aggiunge due nuove lezioni che completano il percorso di distribuzione — scalando gli agenti fino a Microsoft Foundry e riducendoli a una singola workstation — oltre a una pipeline di test smoke, una navigazione del corso aggiornata, nuove competenze per gli studenti e un branding rinnovato.

### Aggiunto

- **Lezione 16 — Distribuzione di agenti scalabili con Microsoft Foundry.** Nuova lezione [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) e notebook eseguibile [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) per creare un agente di assistenza clienti pronto per la produzione (strumenti, RAG, memoria, instradamento dei modelli, memorizzazione nella cache delle risposte, approvazione umana, un gate di valutazione e tracciamento OpenTelemetry), con diagrammi Mermaid per lo sviluppo/la distribuzione/e il runtime, una verifica dell'apprendimento, un compito e una sfida.
- **Lezione 17 — Creazione di agenti IA locali con Foundry Local e Qwen.** Nuova lezione [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) e notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) per creare un assistente di ingegneria interamente sul dispositivo (chiamata di funzioni Qwen tramite Foundry Local, strumenti per file in sandbox, RAG locale con Chroma, MCP locale facoltativo), con diagrammi esclusivamente locali / RAG locale / e chiamata degli strumenti, una verifica dell'apprendimento, un compito e una sfida.
- **Pipeline di test smoke.** Nuovo [test smoke IA](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) oltre a cataloghi per ogni lezione in [tests/](./tests/README.md) per gli agenti distribuibili delle Lezioni 01, 04, 05 e 16, con un README indice che associa ogni catalogo alla relativa lezione e al nome dell'agente hosted. La Lezione 16 aggiunge una sezione «Convalida di un agente distribuito con test smoke»; le Lezioni 01/04/e 05 aggiungono un rimando facoltativo ai test smoke.
- **Competenze per gli studenti.** Nuove Agent Skills in `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (che raccolgono le indicazioni delle Lezioni 16 e 17), e [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (per convalidare gli esempi dei notebook rispetto a Microsoft Foundry live / configurazione di Azure OpenAI).
- **Runner di convalida dei notebook.** Nuovo [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) che esegue ogni notebook Python senza interfaccia in modalità headless con `nbconvert` e stampa una matrice di SUPERAMENTO/FALLIMENTO (e `results.json`). Rileva automaticamente la root del repository e Python, esclude per impostazione predefinita i notebook non appartenenti al corso (`.venv`, `site-packages`, `translations`, le risorse dei modelli degli skill) e `.NET` notebook per impostazione predefinita, e supporta `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, e `-Python`.
- **Navigazione del corso.** Aggiunti collegamenti alle lezioni Precedente/e Successiva per le Lezioni 11–15 (che prima mancavano) così l'intero corso è collegato in entrambe le direzioni, dalla lezione 00 alla 18.
- **Nuove miniature.** Miniature delle Lezioni 16 e 17, oltre a un'immagine social del repository aggiornata [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (che ora promuove le due nuove lezioni e l'URL `aka.ms/ai-agents-beginners` URL).
- **Dipendenze** ([requirements.txt](../../requirements.txt)): aggiunti `foundry-local-sdk` e `chromadb` per la Lezione 17.

### Modificato

- **README [README.md](./README.md)** tabella delle lezioni: ora le Lezioni 16 e 17 rimandano ai rispettivi contenuti (in precedenza «In arrivo»); immagine del repository aggiornata a `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: aggiunte le Lezioni 16 e 17 alla guida lezione per lezione e ai percorsi di apprendimento, oltre a una sezione «Convalida degli agenti distribuiti con test smoke».
- **[AGENTS.md](./AGENTS.md)**: aggiornato il numero delle lezioni/descrizione (00–18), aggiunta una sezione sulla convalida con test smoke e aggiunti esempi di denominazione dei campioni per la Lezione 16/e la 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "La voce «Lezione precedente» ora rimanda alla Lezione 17 (prima rimandava alla Lezione 15), completando la catena.
- **Riferimenti ai modelli standardizzati su modelli non deprecati.** Sostituiti tutti i `gpt-4o` / `gpt-4o-mini` riferimenti in tutto il corso (documentazione, `.env.example`, notebook Python/e.NET e campioni) con `gpt-4.1-mini` — `gpt-4o` (tutte le versioni) verrà ritirato nel 2026. L'esempio di routing dei modelli della Lezione 16 mantiene un piccolo/contrasto con un modello `gpt-4.1-mini` (piccolo) e uno `gpt-4.1` (grande). Ora i notebook Python selezionano il modello dalle variabili d'ambiente (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) anziché specificare il nome di un modello nel codice.

### Note e limitazioni note

- **Test di autorizzazione.** Configura i segreti OIDC di Azure (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) e assegna l'identità del carico di lavoro **Foundry Agent Consumer** a ogni agente di destinazione oppure a livello di progetto quando si testano più agenti. L'identità del flusso di lavoro non ha bisogno del ruolo **Foundry User** . Consulta il [README dei test/README.md](./tests/README.md).
- **La Lezione 17 è solo locale.** Non dispone di un endpoint Foundry Responses, quindi l'azione di test non è applicabile; convalidala eseguendo il notebook sulla tua workstation.

## [Released] — 2026-07-06

Questa versione migra il corso all' **Azure OpenAI Responses API**, standardizza la denominazione dei prodotti su **Microsoft Foundry** e **Microsoft Agent Framework (MAF)**, ritira GitHub Models, aggiorna le versioni dell'SDK e aggiunge nuovi contenuti sui modelli locali e sull'hosting di altri framework su Foundry.

### Aggiunte

- **Skill di migrazione** — Installata la [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (da [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) in `.agents/skills/`, inclusi i relativi riferimenti e lo script di scansione.
- **Foundry Local (esegui modelli sul dispositivo)** — Nuova sezione "Provider alternativo: Foundry Local" in [00-course-setup/README.md](./00-course-setup/README.md) che illustra l'installazione (`winget` / `brew`), `foundry model run`, il `foundry-local-sdk`e il collegamento `FoundryLocalManager` a Microsoft Agent Framework tramite `OpenAIChatClient`.
- **Hosting di agenti LangChain / e LangGraph su Microsoft Foundry** — Nuova sezione in [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) oltre a un esempio eseguibile [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) che usa `langchain-azure-ai[hosting]` e `ResponsesHostServer` (il protocollo `/responses` protocol), basato su [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nuova sezione "Esempio reale: Microsoft Project Opal" in [15-browser-use/README.md](./15-browser-use/README.md) che presenta Opal come agente aziendale per l'uso del computer e lo collega ai concetti del corso (human-in-the-loop, fiducia/sicurezza, pianificazione, Skills).
- **Secondo esempio Python per la Lezione 02** — Aggiunto [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (vedi "Modifiche" — migrato dal precedente notebook Semantic Kernel) e collegato nel README della lezione.
- **Modelli e provider** sezione aggiunta a [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Modifiche

- **Da Chat Completions a Responses API (Python).** Gli esempi che chiamavano direttamente il modello sono stati migrati da Chat Completions a Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), usando il `OpenAI` client con l'endpoint stabile di Azure OpenAI `/openai/v1/` endpoint (nessun `api_version`). Gli esempi interessati includono:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — la guida completa alle chiamate di funzione (lo schema dello strumento è stato appiattito nel formato Responses e i risultati degli strumenti vengono restituiti come `function_call_output`, `max_output_tokens`, ecc.).
- **Da GitHub Models ad Azure OpenAI.** GitHub Models è deprecato (e verrà ritirato a **luglio 2026**) e non supporta Responses API. Tutti i percorsi del codice GitHub Models sono stati convertiti ad Azure OpenAI / Microsoft Foundry in tutti gli esempi Python e .NET:
  - Python: notebook del flusso di lavoro della Lezione 08 (`01`–`03`), Lezione 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + documentazione correlata `.md` e notebook del flusso di lavoro dotNET della Lezione 08/`.md` (`01`–`03`) ora usano `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` con `AzureCliCredential`.
- **Da Semantic Kernel a Microsoft Agent Framework.** Il precedente `02-semantic-kernel.ipynb` è stato riscritto per usare Microsoft Agent Framework con Azure OpenAI (Responses API) e rinominato in `02-python-agent-framework-azure-openai.ipynb`.
- **Standardizzazione su `FoundryChatClient` + `as_agent`.** Il codice dei README e dei notebook che faceva riferimento a `AzureAIProjectAgentProvider` è stato standardizzato secondo il modello canonico usato nella Lezione 01 e negli esempi del framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` con `provider.as_agent(...)`. Aggiornato nei README e nei notebook delle Lezioni 02–14 (ad es. memoria della Lezione 13, tutti i notebook della Lezione 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Denominazione dei prodotti.** Rinominati in tutti i contenuti in inglese:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Invariati: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" e i nomi delle variabili d'ambiente.)
- **Dipendenze** ([requirements.txt](../../requirements.txt)):
  - Versione bloccata `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Versione bloccata `openai>=1.108.1` (minima per Responses API).
  - Rimosso `azure-ai-inference` (era usato solo dagli esempi GitHub Models migrati).
- **Configurazione dell'ambiente** ([.env.example](../../.env.example)): rimosse le variabili di GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); aggiunte `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`e, facoltativamente, `AZURE_OPENAI_API_KEY`; aggiornata la denominazione a Microsoft Foundry.
- **Documentazione** — Aggiornati [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)e [STUDY_GUIDE.md](./STUDY_GUIDE.md) per quanto sopra (variabili d'ambiente di configurazione, frammento di verifica, indicazioni sui provider e denominazione).

### Rimosso

- Istruzioni di onboarding e variabili d'ambiente di GitHub Models dalla documentazione di configurazione (sostituiti da Azure OpenAI / e Microsoft Foundry).

### Sicurezza / Privacy (pulizia della condivisione pubblica)

- Rimossi dagli output di esecuzione dei notebook Jupyter i dati che esponevano un **ID sottoscrizione Azure**, nomi di gruppi di risorse / nomi di risorse e ID di connessione Bing, oltre ai **percorsi locali dei file e nomi utente degli sviluppatori**, in:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Verificato che nei contenuti inglesi tracciati non rimangano chiavi API, token, ID di sottoscrizione o percorsi personali (le `GITHUB_TOKEN` uniche occorrenze rimaste sono il token GitHub Actions nei flussi di lavoro e il PAT del server GitHub MCP nella configurazione della Lezione 11: entrambi legittimi e non correlati a GitHub Models).

### Note e limitazioni note

- **Non eseguiti/né compilati.** Questi sono esempi didattici aggiornati per la correttezza dell'API/e della denominazione; non sono stati eseguiti su risorse Azure reali e gli esempi .NET non sono stati compilati in questo ambiente. Convalidali con la tua distribuzione Microsoft Foundry / Azure OpenAI.
- **La distribuzione del modello deve supportare Responses API.** Usa una distribuzione come `gpt-4.1-mini`, `gpt-4.1`, oppure un `gpt-5.x` modello. I modelli più datati supportano le funzionalità principali di Responses, ma non tutte le funzionalità.
- **Versione del framework agent.** Gli esempi sono destinati all'ultima versione di MAF (`>=1.10.0`). La chiamata canonica per la creazione di un agente è `client.as_agent(...)`; le API sono state convalidate rispetto alla documentazione pubblicata del framework e a una build installata. Se specifichi una versione diversa, verifica la disponibilità dei metodi (`as_agent` rispetto a `create_agent`).
- **Notebook 04 del flusso di lavoro della Lezione 08** mantiene intenzionalmente `AzureAIAgentClient` (da `agent-framework-azure-ai`) perché usa gli strumenti ospitati di Microsoft Foundry Agent Service (Bing grounding, code interpreter); è già basato su Responses.
- **.Distribuzione predefinita .NET.** Due esempi .NET del flusso di lavoro della Lezione 08 specificavano in precedenza un modello; ora usano per impostazione predefinita `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Se un esempio usa input multimodali/vision `AZURE_OPENAI_DEPLOYMENT` per l'elaborazione delle immagini, imposta
- **Foundry Local** espone un endpoint compatibile con OpenAI **Chat Completions** ed è pensato per lo sviluppo locale; usa Azure OpenAI / Microsoft Foundry per l'intero set di funzionalità di Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->