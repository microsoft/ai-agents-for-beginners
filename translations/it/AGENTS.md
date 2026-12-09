# AGENTS.md

## Panoramica del progetto

Questo repository contiene "AI Agents for Beginners", un corso didattico completo che insegna tutto ciò che serve per creare agenti IA. Il corso è composto da 18 lezioni (numerate da 00 a 18) che trattano i fondamenti, i modelli di progettazione, i framework, la distribuzione in produzione, gli agenti locali/sul dispositivo e la sicurezza degli agenti IA.

**Tecnologie principali:**
- Python 3.12+
- Notebook Jupyter per l’apprendimento interattivo
- Framework IA: Microsoft Agent Framework (MAF)
- Piattaforma cloud: Microsoft Foundry e Microsoft Foundry Agent Service

**Architettura:**
- Struttura basata sulle lezioni (directory 00-18)
- Ogni lezione contiene: documentazione README, esempi di codice (notebook Jupyter)e immagini
- Supporto multilingue tramite un sistema di traduzione automatizzato
- Notebook Python nelle varie lezioni, che usano principalmente Microsoft Agent Framework per gli esempi cloud, con eccezioni specifiche per provider e runtime locale

## Comandi di configurazione

### Prerequisiti
- Python 3.12 o versione successiva
- Abbonamento Azure (per Microsoft Foundry)
- Azure CLI installata e autenticata (`az login`)

### Configurazione iniziale

1. **Clonare o creare un fork del repository:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Creare e attivare un ambiente virtuale Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Installare le dipendenze:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurare le variabili d’ambiente:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Variabili d’ambiente obbligatorie

Per **Microsoft Foundry** (obbligatorio):
- `AZURE_AI_PROJECT_ENDPOINT` - Endpoint del progetto Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Nome della distribuzione del modello (ad es., gpt-5-mini)

Per **l’integrazione di ricerca facoltativa nella lezione 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) endpoint del servizio
- `AZURE_SEARCH_API_KEY` - Chiave di query per un indice esistente. Il notebook Python della lezione 05 usa dati in memoria.

Autenticazione: eseguire `az login` prima di avviare i notebook (usa `AzureCliCredential`).

## Flusso di lavoro di sviluppo

### Esecuzione dei notebook Jupyter

Ogni lezione contiene diversi notebook Jupyter per framework differenti:

1. **Avviare Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Accedere alla directory della lezione** (ad es., `01-intro-to-ai-agents/code_samples/`)

3. **Aprire ed eseguire i notebook:**
   - `*-python-agent-framework.ipynb` - Con Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Con Microsoft Agent Framework (.NET)

### Uso di Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Richiede un abbonamento Azure
- Usa `FoundryChatClient` per l’API Responses del progetto; `as_agent()` crea un agente in-process, non una risorsa nel portale.
- Pronto per la produzione, con osservabilità integrata
- Schema dei file: `*-python-agent-framework.ipynb`

## Istruzioni per i test

Questo è un repository didattico con codice di esempio, non codice di produzione corredato di test automatizzati. Per verificare la configurazione e le modifiche:

### Test manuali

1. **Testare l’ambiente Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Testare l’esecuzione dei notebook:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Verificare le variabili d’ambiente:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Esecuzione di singoli notebook

Aprire i notebook in Jupyter ed eseguire le celle in sequenza. Ogni notebook è autonomo e include:
- Istruzioni di importazione
- Caricamento della configurazione
- Esempi di implementazioni di agenti
- Risultati previsti nelle celle Markdown

### Test rapido degli agenti distribuiti

Per le lezioni in cui un agente viene distribuito come agente ospitato in Microsoft Foundry (01, 04, 05, 16), il repository include cataloghi di test rapido in `tests/` che vengono eseguiti dal `.github/workflows/smoke-test.yml` workflow tramite l’azione [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Si tratta di un controllo leggero dopo la distribuzione (per verificare se l’agente è raggiungibile e rispetta le aspettative di base dei prompt?), che integra la pipeline di valutazione delle lezioni 10 e 16. Vedere [tests/README.md](./tests/README.md) per la corrispondenza tra catalogo, lezione e agente. La lezione 17 viene eseguita localmente con Foundry Local e non dispone di un endpoint ospitato, quindi la convalida avviene eseguendo direttamente il notebook.

## Stile del codice

### Convenzioni Python

- **Versione di Python**: 3.12+
- **Stile del codice**: Seguire le convenzioni standard Python PEP 8
- **Notebook**: Usare celle Markdown chiare per spiegare i concetti
- **Importazioni**: Raggruppare le importazioni in libreria standard, di terze parti e locali

### Convenzioni per i notebook Jupyter

- Inserire celle Markdown descrittive prima delle celle di codice
- Aggiungere esempi di output nei notebook come riferimento
- Usare nomi di variabili chiari e coerenti con i concetti della lezione
- Mantenere lineare l’ordine di esecuzione del notebook (cella 1 → 2 → 3...)

### Organizzazione dei file

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Compilazione e distribuzione

### Creazione della documentazione

Questo repository usa Markdown per la documentazione:
- File README.md in ogni cartella delle lezioni
- README.md principale nella radice del repository
- Sistema di traduzione automatizzato tramite GitHub Actions

### CI/Pipeline CD

Si trova in `.github/workflows/`:

1. **co-op-translator.yml** - Traduzione automatica in oltre 50 lingue
2. **welcome-issue.yml** - Dà il benvenuto a chi crea nuove issue
3. **welcome-pr.yml** - Dà il benvenuto a chi contribuisce con nuove pull request

### Distribuzione

Questo è un repository didattico: non è previsto alcun processo di distribuzione. Gli utenti possono:
1. Creare un fork o clonare il repository
2. Eseguire i notebook in locale o in GitHub Codespaces
3. Imparare modificando e sperimentando con gli esempi

## Linee guida per le pull request

### Prima dell’invio

1. **Testare le modifiche:**
   - Eseguire completamente i notebook interessati
   - Verificare che tutte le celle vengano eseguite senza errori
   - Controllare che i risultati siano appropriati

2. **Aggiornamenti della documentazione:**
   - Aggiornare README.md se si aggiungono nuovi concetti
   - Aggiungere commenti ai notebook per il codice complesso
   - Assicurarsi che le celle Markdown ne spieghino lo scopo

3. **Modifiche ai file:**
   - Evitare di includere nel commit i file `.env` file (usare `.env.example`)
   - Non includere nel commit le directory `venv/` o `__pycache__/` directory
   - Mantenere gli output dei notebook quando illustrano i concetti
   - Rimuovere i file temporanei e i notebook di backup (`*-backup.ipynb`)

### Formato del titolo della PR

Usare titoli descrittivi:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Controlli obbligatori

- I notebook devono essere eseguiti senza errori
- I file README devono essere chiari e accurati
- Seguire gli schemi di codice già presenti nel repository
- Mantenere la coerenza con le altre lezioni

## Note aggiuntive

### Problemi comuni

1. **Versione di Python non corrispondente:**
   - Assicurarsi di usare Python 3.12 o versione successiva
   - Alcuni pacchetti potrebbero non funzionare con versioni precedenti
   - Usare `python3 -m venv` per specificare esplicitamente la versione di Python

2. **Variabili d’ambiente:**
   - Creare sempre `.env` da `.env.example`
   - Non includere nel commit il file `.env` file (si trova in `.gitignore`)
   - Accedere con `az login` per l’autenticazione Entra ID senza chiave

3. **Conflitti tra pacchetti:**
   - Usare un ambiente virtuale pulito
   - Installare da `requirements.txt` anziché installare i pacchetti singolarmente
   - Alcuni notebook potrebbero richiedere pacchetti aggiuntivi, indicati nelle relative celle Markdown

4. **Servizi Azure:**
   - I servizi Azure AI richiedono un abbonamento attivo
   - Alcune funzionalità dipendono dall’area geografica
   - Assicurarsi che la distribuzione del modello Azure OpenAI supporti l’API Responses

### Percorso di apprendimento

Percorso consigliato tra le lezioni:
1. **00-course-setup** - Iniziare qui per configurare l’ambiente
2. **01-intro-to-ai-agents** - Comprendere i fondamenti degli agenti IA
3. **02-explore-agentic-frameworks** - Scoprire i diversi framework
4. **03-agentic-design-patterns** - Modelli di progettazione fondamentali
5. Proseguire in sequenza con le lezioni numerate

### Scelta del framework

Scegliere il framework e il runtime in base ai propri obiettivi:
- **La maggior parte degli esempi cloud in Python**: Microsoft Agent Framework (MAF) con `FoundryChatClient`; `as_agent()` crea un agente in-process.
- **Eccezioni**: Alcuni esempi chiamano direttamente Azure OpenAI e la lezione 17 usa Foundry Local. Consultare il README della lezione per i prerequisiti.
- **Gli agenti prompt lato server** richiedono una chiamata esplicita per creare la versione dell’agente. L’hosting del codice del framework è un passaggio di distribuzione separato; vedere le lezioni 02 e 16.

### Come ottenere aiuto

- Unisciti al [server Discord della community Microsoft Foundry](https://aka.ms/ai-agents/discord)
- Consultare i file README delle lezioni per indicazioni specifiche
- Consultare il [README.md](./README.md) principale per una panoramica del corso
- Fare riferimento a [Configurazione del corso](./00-course-setup/README.md) per istruzioni dettagliate sulla configurazione

### Contribuire

Questo è un progetto didattico aperto. I contributi sono benvenuti:
- Migliorare gli esempi di codice
- Correggere refusi o errori
- Aggiungere commenti esplicativi
- Proporre nuovi argomenti per le lezioni
- Tradurre in altre lingue

Consulta [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) per vedere le esigenze attuali.

## Contesto specifico del progetto

### Supporto multilingue

Questo repository usa un sistema di traduzione automatizzato:
- Oltre 50 lingue supportate
- Traduzioni nelle `/translations/<lang-code>/` directory
- Il workflow di GitHub Actions gestisce gli aggiornamenti delle traduzioni
- I file sorgente in inglese si trovano nella radice del repository

### Struttura delle lezioni

Ogni lezione segue uno schema coerente:
1. Miniatura del video con collegamento
2. Contenuto scritto della lezione (README.md)
3. Esempi di codice in più framework
4. Obiettivi di apprendimento e prerequisiti
5. Collegamenti a risorse aggiuntive per l’apprendimento

### Convenzione di denominazione degli esempi di codice

Formato: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lezione 1, MAF Python
- `14-sequential.ipynb` - Lezione 14, modelli avanzati di MAF
- `16-python-agent-framework.ipynb` - Lezione 16, agente di supporto clienti per la produzione
- `17-local-agent-foundry-local.ipynb` - Lezione 17, agente locale con Foundry Local + Qwen

### Directory speciali

- `translated_images/` - Immagini localizzate per le traduzioni
- `images/` - Immagini originali per i contenuti in inglese
- `.devcontainer/` - Configurazione del contenitore di sviluppo di VS Code
- `.github/` - Workflow e modelli di GitHub Actions

### Dipendenze

Pacchetti principali da `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework e integrazioni del corso
- `azure-ai-projects` - Progetti Microsoft Foundry e versioni degli agenti
- `azure-identity` - Autenticazione Azure (AzureCliCredential)
- `azure-search-documents` - Integrazione con Azure AI Search
- `mcp[cli]` - Supporto per Model Context Protocol

I client A2A remoti facoltativi usano `agent-framework-a2a` e `a2a-sdk`, bloccati separatamente in `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->