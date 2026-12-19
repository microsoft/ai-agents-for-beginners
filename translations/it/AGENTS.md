# AGENTS.md

## Panoramica del progetto

Questo repository contiene "AI Agents for Beginners", un corso didattico completo che insegna tutto ciò che serve per creare agenti IA. Il corso è composto da 18 lezioni (numerate da 00 a 18) che trattano i fondamenti, i modelli di progettazione, i framework, la distribuzione in produzione, gli agenti locali/sul dispositivo e la sicurezza degli agenti IA.

**Tecnologie principali:**
- Python 3.12+
- Notebook Jupyter per l'apprendimento interattivo
- Framework di IA: Microsoft Agent Framework (MAF)
- Piattaforma cloud: Microsoft Foundry e Microsoft Foundry Agent Service

**Architettura:**
- Struttura basata sulle lezioni (directory da 00 a 18)
- Ogni lezione contiene: documentazione README, esempi di codice (notebook Jupyter)e immagini
- Supporto multilingue tramite sistema di traduzione automatizzato
- Notebook Python distribuiti nelle lezioni, che utilizzano principalmente Microsoft Agent Framework per gli esempi cloud, con eccezioni specifiche per provider e runtime locale

## Comandi di configurazione

### Prerequisiti
- Python 3.12 o versione successiva
- Abbonamento Azure (per Microsoft Foundry)
- Azure CLI installata e autenticata (`az login`)

### Configurazione iniziale

1. **Clona o crea un fork del repository:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Crea e attiva un ambiente virtuale Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Installa le dipendenze:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configura le variabili d'ambiente:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Variabili d'ambiente richieste

Per **Microsoft Foundry** (Obbligatorie):
- `AZURE_AI_PROJECT_ENDPOINT` Endpoint del progetto Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` Nome della distribuzione del modello (ad es. gpt-5-mini)

Per l'integrazione di ricerca **facoltativa nella lezione 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` Foundry IQ (Azure AI Search) endpoint del servizio
- `AZURE_SEARCH_API_KEY` Chiave di query per un indice esistente. Il notebook Python della lezione 05 usa dati in memoria.

Autenticazione: esegui `az login` prima di avviare i notebook (utilizza `AzureCliCredential`).

## Flusso di lavoro di sviluppo

### Esecuzione dei notebook Jupyter

Ogni lezione contiene diversi notebook Jupyter per framework differenti:

1. **Avvia Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Vai alla directory di una lezione** (ad es. `01-intro-to-ai-agents/code_samples/`)

3. **Apri ed esegui i notebook:**
   - `*-python-agent-framework.ipynb` - Con Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Con Microsoft Agent Framework (.NET)

### Utilizzo di Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Richiede un abbonamento Azure
- Usa `FoundryChatClient` per l'API Responses del progetto; `as_agent()` crea un agente in-process, non una risorsa nel portale.
- Pronto per la produzione, con osservabilità integrata
- Modello di file: `*-python-agent-framework.ipynb`

## Istruzioni per i test

Questo è un repository didattico con codice di esempio, non codice di produzione corredato di test automatizzati. Per verificare la configurazione e le modifiche:

### Test manuali

1. **Verifica l'ambiente Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Verifica l'esecuzione dei notebook:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Verifica le variabili d'ambiente:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Esecuzione di singoli notebook

Apri i notebook in Jupyter ed esegui le celle in sequenza. Ogni notebook è autonomo e include:
- Istruzioni di importazione
- Caricamento della configurazione
- Implementazioni di esempio degli agenti
- Output previsti nelle celle Markdown

### Test preliminari degli agenti distribuiti

Per le lezioni in cui un agente viene distribuito come agente ospitato in Microsoft Foundry (01, 04, 05, 16), il repository fornisce cataloghi di test preliminari in `tests/` che vengono eseguiti dal `.github/workflows/smoke-test.yml` workflow tramite l'azione [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Si tratta di un controllo leggero dopo la distribuzione (per verificare se l'agente è raggiungibile e rispetta le aspettative di base del prompt), a integrazione della pipeline di valutazione nelle lezioni 10 e 16. Vedi [tests/README.md](./tests/README.md) per la mappatura tra catalogo, lezione e agente. La lezione 17 viene eseguita localmente con Foundry Local e non ha un endpoint ospitato, quindi viene convalidata eseguendo direttamente il relativo notebook.

## Stile del codice

### Convenzioni Python

- **Versione di Python**: 3.12+
- **Stile del codice**: Segui le convenzioni standard di Python PEP 8
- **Notebook**: Usa celle Markdown chiare per spiegare i concetti
- **Importazioni**: Raggruppa le importazioni per libreria standard, librerie di terze parti e importazioni locali

### Convenzioni per i notebook Jupyter

- Inserisci celle Markdown descrittive prima delle celle di codice
- Aggiungi esempi di output nei notebook come riferimento
- Usa nomi di variabili chiari e coerenti con i concetti della lezione
- Mantieni lineare l'ordine di esecuzione del notebook (cella 1 → 2 → 3...)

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

### Compilazione della documentazione

Questo repository usa Markdown per la documentazione:
- File README.md in ogni cartella delle lezioni
- README.md principale nella radice del repository
- Sistema di traduzione automatizzato tramite GitHub Actions

### Pipeline CI/CD

Situata in `.github/workflows/`:

1. **co-op-translator.yml** - Traduzione automatica in oltre 50 lingue
2. **welcome-issue.yml** - Dà il benvenuto a chi apre nuove segnalazioni
3. **welcome-pr.yml** - Dà il benvenuto a chi contribuisce con nuove pull request

### Distribuzione

Questo è un repository didattico: non è previsto alcun processo di distribuzione. Gli utenti possono:
1. Creare un fork o clonare il repository
2. Eseguire i notebook localmente o in GitHub Codespaces
3. Imparare modificando e sperimentando con gli esempi

## Linee guida per le pull request

### Prima dell'invio

1. **Verifica le modifiche:**
   - Esegui completamente i notebook interessati
   - Verifica che tutte le celle vengano eseguite senza errori
   - Controlla che gli output siano appropriati

2. **Aggiornamenti alla documentazione:**
   - Aggiorna README.md se aggiungi nuovi concetti
   - Aggiungi commenti nei notebook per il codice complesso
   - Assicurati che le celle Markdown ne spieghino lo scopo

3. **Modifiche ai file:**
   - Evita di eseguire il commit dei file `.env` file (usa `.env.example`)
   - Non eseguire il commit dei file `venv/` o delle `__pycache__/` directory
   - Mantieni gli output dei notebook quando illustrano i concetti
   - Rimuovi i file temporanei e i notebook di backup (`*-backup.ipynb`)

### Formato del titolo della PR

Usa titoli descrittivi:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Controlli obbligatori

- I notebook devono essere eseguiti senza errori
- I file README devono essere chiari e accurati
- Segui i modelli di codice esistenti nel repository
- Mantieni la coerenza con le altre lezioni

## Note aggiuntive

### Problemi comuni

1. **Incompatibilità della versione di Python:**
   - Assicurati di usare Python 3.12 o versione successiva
   - Alcuni pacchetti potrebbero non funzionare con versioni precedenti
   - Usa `python3 -m venv` per specificare esplicitamente la versione di Python

2. **Variabili d'ambiente:**
   - Crea sempre `.env` da `.env.example`
   - Non eseguire il commit del file `.env` file (si trova in `.gitignore`)
   - Accedi con `az login` per l'autenticazione Entra ID senza chiave

3. **Conflitti tra pacchetti:**
   - Usa un ambiente virtuale pulito
   - Installa da `requirements.txt` anziché installare singoli pacchetti
   - Alcuni notebook potrebbero richiedere pacchetti aggiuntivi indicati nelle relative celle Markdown

4. **Servizi Azure:**
   - I servizi Azure AI richiedono un abbonamento attivo
   - Alcune funzionalità sono specifiche di una determinata area geografica
   - Assicurati che la distribuzione del modello Azure OpenAI supporti l'API Responses

### Percorso di apprendimento

Percorso consigliato per le lezioni:
1. **00-course-setup** - Inizia qui per configurare l'ambiente
2. **01-intro-to-ai-agents** - Comprendi i fondamenti degli agenti IA
3. **02-explore-agentic-frameworks** - Scopri i diversi framework
4. **03-agentic-design-patterns** - Modelli di progettazione fondamentali
5. Prosegui seguendo in ordine le lezioni numerate

### Scelta del framework

Scegli framework e runtime in base ai tuoi obiettivi:
- **La maggior parte degli esempi cloud in Python**: Microsoft Agent Framework (MAF) con `FoundryChatClient`; `as_agent()` crea un agente in-process.
- **Eccezioni**: Alcuni esempi chiamano direttamente Azure OpenAI e la lezione 17 usa Foundry Local. Consulta il README della lezione per i relativi prerequisiti.
- **Agenti di prompt lato server** richiedono una chiamata esplicita per creare una versione dell'agente. L'hosting del codice del framework è un passaggio di distribuzione distinto; vedi le lezioni 02 e 16.

### Richiesta di aiuto

- Unisciti alla [community Microsoft Foundry su Discord](https://aka.ms/ai-agents/discord)
- Consulta i file README delle lezioni per indicazioni specifiche
- Consulta il [README.md](./README.md) principale per una panoramica del corso
- Consulta [Configurazione del corso](./00-course-setup/README.md) per istruzioni dettagliate sulla configurazione

### Contribuire

Questo è un progetto didattico aperto. I contributi sono benvenuti:
- Migliorare gli esempi di codice
- Correggere refusi o errori
- Aggiungere commenti esplicativi
- Proporre nuovi argomenti per le lezioni
- Tradurre in altre lingue

Consulta [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) per le esigenze attuali.

## Contesto specifico del progetto

### Supporto multilingue

Questo repository utilizza un sistema di traduzione automatizzato:
- Supporto per oltre 50 lingue
- Traduzioni nelle `/translations/<lang-code>/` directory
- Il workflow di GitHub Actions gestisce gli aggiornamenti delle traduzioni
- I file sorgente sono in inglese nella radice del repository

### Struttura delle lezioni

Ogni lezione segue uno schema coerente:
1. Miniatura del video con collegamento
2. Contenuto scritto della lezione (README.md)
3. Esempi di codice con framework diversi
4. Obiettivi di apprendimento e prerequisiti
5. Collegamenti a risorse aggiuntive per l'apprendimento

### Convenzione di denominazione degli esempi di codice

Formato: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lezione 1, MAF Python
- `14-sequential.ipynb` - Lezione 14, modelli avanzati MAF
- `16-python-agent-framework.ipynb` - Lezione 16, agente di assistenza clienti in produzione
- `17-local-agent-foundry-local.ipynb` - Lezione 17, agente locale con Foundry Local + Qwen

### Directory speciali

- `translated_images/` - Immagini localizzate per le traduzioni
- `images/` - Immagini originali per i contenuti in inglese
- `.devcontainer/` - Configurazione del container di sviluppo di VS Code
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