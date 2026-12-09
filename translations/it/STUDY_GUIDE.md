# Agenti IA per principianti - Guida allo studio

Usa questa guida come supporto pratico mentre segui il corso. Non è
pensata per sostituire le lezioni. Ti aiuta a decidere da dove iniziare, a cosa
prestare attenzione in ogni lezione e come collegare le idee in una piccola demo
funzionante di agente.

Se è la prima volta che sei qui, inizia con semplicità:

1. Leggi la [Configurazione del corso](./00-course-setup/README.md).
2. Completa le lezioni 01-06 in ordine.
3. Tieni a mente una piccola idea per una demo mentre impari.
4. Dopo ogni lezione, chiediti: "Che cosa può fare ora il mio agente che prima
   non poteva fare?"

## Una semplice demo da tenere a mente

Un buon modo per imparare a conoscere gli agenti è seguire un'idea di demo lungo tutto il corso.

Esempio di demo: **un agente assistente per il corso**.

L'utente chiede:

> "Voglio imparare come gli agenti usano gli strumenti. Trova le lezioni giuste, riassumi cosa
> dovrei leggere per prima cosa e assegnami un breve esercizio pratico."

Un chatbot normale può rispondere in base a ciò che già sa. Un agente può fare di più:

1. **Leggere o cercare nei file del corso** per trovare le lezioni giuste.
2. **Usare strumenti** per recuperare link alle lezioni, esempi o materiale di supporto.
3. **Pianificare** un breve percorso di apprendimento invece di fornire una sola risposta lunga.
4. **Usare il contesto** della conversazione in corso per restare concentrato sull'obiettivo
   di chi sta imparando.
5. **Ricordare preferenze utili** se l'applicazione supporta la memoria.
6. **Mostrare tracce, citazioni o log** in modo che l'utente possa capire cosa è successo.
7. **Applicare misure di sicurezza** prima di compiere azioni rischiose o usare dati sensibili.

Mentre studi ogni lezione, torna a questa demo e chiediti: quale nuova capacità
aggiungerebbe questa lezione?

## A cosa stai lavorando

Al termine del corso, dovresti essere in grado di spiegare e realizzare sistemi di agenti
che combinano queste componenti:

| Componente | Significato in parole semplici | Nella demo |
|------|------------------------|-------------|
| Modello | Il motore di ragionamento che interpreta la richiesta dell'utente | Capisce che chi sta imparando vuole seguire lezioni sull'uso degli strumenti |
| Strumenti | Funzioni, API, file, browser o servizi che l'agente può usare | Cerca nel repository o recupera i contenuti delle lezioni |
| Conoscenza | Documenti o dati usati per basare la risposta su fonti | File README del corso e materiale delle lezioni |
| Contesto | Informazioni incluse nella successiva chiamata al modello | L'obiettivo dell'utente e i risultati degli strumenti |
| Memoria | Informazioni salvate per un uso successivo | Chi sta imparando preferisce esempi pratici in Python |
| Pianificazione | Suddivisione di un obiettivo più ampio in passaggi più piccoli | Trova le lezioni, riassumile, suggerisci un esercizio |
| Orchestrazione | Instradamento del lavoro tra strumenti, passaggi o agenti | Un pianificatore chiama uno strumento di ricerca, poi un sintetizzatore |
| Fiducia | Sicurezza, protezione, valutazione e osservabilità | Registra le chiamate agli strumenti e chiede conferma prima di azioni ad alto impatto |

## Modelli, provider e accesso

La maggior parte degli esempi Python nel cloud usa **Microsoft Agent Framework (MAF)** con
`FoundryChatClient` e una distribuzione del modello in un progetto **Microsoft Foundry**.
Il codice e gli strumenti dell'agente vengono eseguiti nell'applicazione o nel kernel del notebook; chiamare
`as_agent()` non crea un agente Foundry salvato. Alcune lezioni chiamano direttamente Azure
OpenAI tramite l'API Responses, mentre la lezione 17 viene eseguita localmente con
Foundry Local. Segui i prerequisiti di ogni lezione e la [Configurazione del corso](./00-course-setup/README.md).

Per Foundry, accedi con `az login` nello stesso ambiente del kernel
Jupyter. È supportato un account Microsoft personale con una sottoscrizione Azure;
non serve un account aziendale o scolastico né un nuovo tenant. Il progetto Foundry
deve trovarsi nel tenant e nella sottoscrizione selezionati e l'utente che ha effettuato l'accesso deve avere
il ruolo **Foundry User** (in precedenza **Azure AI User**) o autorizzazioni equivalenti per il piano dati
sul progetto. La Configurazione del corso spiega la selezione del tenant, l'opzionale
`AZURE_TENANT_ID`, l'assegnazione dei ruoli e la verifica della configurazione.

Il corso blocca le versioni delle dipendenze SDK principali in [`requirements.txt`](../../requirements.txt).
Alcune lezioni hanno prerequisiti specifici. Ad esempio, il flusso di lavoro della lezione 11
mostra la collaborazione in-process e non richiede l'SDK A2A; installa
i [requisiti A2A opzionali](../../11-agentic-protocols/code_samples/requirements-a2a.txt) bloccati separatamente
solo quando ti connetti a un agente A2A remoto.

Scegli un provider in base alla lezione e al tuo ambiente:

- **Microsoft Foundry** — il percorso cloud principale per i notebook agent-framework.
- **Azure OpenAI** — usato direttamente da esempi specifici; le impostazioni dell'endpoint e della distribuzione
  sono separate da quelle del progetto Foundry.
- **Foundry Local** — esegue modelli sul dispositivo tramite un'API compatibile con OpenAI,
  senza un progetto cloud. Vedi [Configurazione del corso](./00-course-setup/README.md).
- **MiniMax** — un provider opzionale compatibile con OpenAI per alcuni esempi.

Gli esempi del corso non usano più GitHub Models, ritirato a luglio 2026 e
incompatibile con l'API Responses. Le note di rilascio storiche potrebbero comunque menzionare
la migrazione.

Per confrontare gli **agenti prompt di Foundry**, gli **agenti ospitati** e il runtime opzionale
**Microsoft Copilot harness**, inizia dalla [panoramica sui tipi di agente della lezione
02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
L'harness è una scelta di runtime per un agente prompt, non un tipo di agente a sé stante;
è ancora in anteprima e non è consigliato per carichi di lavoro di produzione.

## Scegli il tuo percorso di apprendimento

Puoi seguire l'intero corso in ordine oppure passare a un percorso in base a ciò che vuoi
realizzare.

| Se il tuo obiettivo è... | Inizia con | Poi studia |
|-----------------------|------------|------------|
| Capire cosa sono gli agenti | 01, 02, 03 | 04, 05, 06 |
| Realizzare un agente che usa strumenti | 04 | 05, 07, 14 |
| Realizzare un agente basato su RAG | 05 | 04, 06, 12 |
| Progettare flussi di lavoro a più passaggi | 07 | 08, 09, 14 |
| Capire i sistemi multi-agente | 08 | 07, 09, 11 |
| Preparare gli agenti per la produzione | 06, 10 | 12, 13, 16, 18 |
| Distribuire e scalare agenti su Foundry | 10, 16 | 06, 13, 18 |
| Realizzare agenti locali / offline-first | 17 | 04, 05, 11 |
| Esplorare protocolli e automazione del browser | 11, 15 | 10, 18 |

Consiglio: se sei alle prime armi con gli agenti, non saltare le lezioni 01-06. Ti forniscono il
vocabolario che ti servirà per il resto del corso.

## Guida lezione per lezione

| Lezione | Cosa impari | Prova a fare questo dopo la lezione |
|--------|----------------|---------------------------|
| [01 - Introduzione agli agenti IA](./01-intro-to-ai-agents/README.md) | Cosa distingue un agente da un chatbot di base. | Spiega la tua idea per la demo come agente, non come semplice app di chat. |
| [02 - Framework agentici](./02-explore-agentic-frameworks/README.md) | In che modo i framework aiutano con modelli, strumenti, stato e flussi di lavoro, e quali sono le differenze tra i tipi di agente Microsoft. | Scegli se la tua demo richiede un agente in-process, un agente prompt salvato, il runtime harness in anteprima o un agente ospitato. |
| [03 - Modelli di progettazione agentica](./03-agentic-design-patterns/README.md) | Modelli comuni per progettare il comportamento degli agenti. | Abbozza il percorso dell'utente prima di scrivere codice. |
| [04 - Uso degli strumenti](./04-tool-use/README.md) | Come gli agenti chiamano gli strumenti per ottenere dati o compiere azioni. | Definisci uno strumento di cui avrebbe bisogno il tuo agente demo. |
| [05 - RAG agentico](./05-agentic-rag/README.md) | Come il recupero di informazioni basa le risposte degli agenti su documenti o dati. | Decidi quale fonte di conoscenza dovrebbe consultare la tua demo. |
| [06 - Agenti affidabili](./06-building-trustworthy-agents/README.md) | Come aggiungere misure di sicurezza, supervisione e comportamenti più sicuri. | Aggiungi una regola che stabilisca quando l'agente dovrebbe prima chiedere all'utente. |
| [07 - Progettazione della pianificazione](./07-planning-design/README.md) | Come gli agenti suddividono obiettivi più ampi in passaggi più piccoli. | Scrivi un piano in tre passaggi per la richiesta della tua demo. |
| [08 - Progettazione multi-agente](./08-multi-agent/README.md) | Come le dipendenze sequenziali e i flussi di lavoro concorrenti fan-out/fan-in coordinano agenti specializzati. | Decidi se gli agenti possono lavorare in modo indipendente o se uno deve ricevere l'output di un altro. |
| [09 - Metacognizione](./09-metacognition/README.md) | Come gli agenti possono esaminare e migliorare il proprio output. | Aggiungi un controllo finale prima che l'agente risponda. |
| [10 - Agenti IA in produzione](./10-ai-agents-production/README.md) | Cosa cambia quando un agente passa dalla demo alla produzione. | Elenca cosa monitoreresti: qualità, costi, latenza, errori. |
| [11 - Protocolli agentici](./11-agentic-protocols/README.md) | Come MCP, A2A e NLWeb collegano gli agenti a strumenti, dati e altri agenti. Gli esempi MCP usano l'attuale SDK Python 2.x; il flusso di lavoro del notebook è in-process e le dipendenze A2A remote sono opzionali. | Individua dove un protocollo standard potrebbe semplificare l'integrazione e distingui la collaborazione locale dalla comunicazione A2A remota. |
| [12 - Progettazione del contesto](./12-context-engineering/README.md) | Come selezionare, ridurre, isolare e gestire il contesto. | Decidi cosa includere nel prompt e cosa lasciare fuori. |
| [13 - Memoria degli agenti](./13-agent-memory/README.md) | Come gli agenti possono salvare informazioni utili tra un'interazione e l'altra. | Scegli una preferenza sicura che la tua demo potrebbe ricordare. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Componenti specifici del framework per agenti e flussi di lavoro, oltre all'hosting di agenti LangChain/LangGraph su Microsoft Foundry. | Associa i passaggi della tua demo ai concetti del framework. |
| [15 - Agenti per l'uso del computer](./15-browser-use/README.md) | Come gli agenti possono interagire con browser o interfacce utente, anche con esempi reali come Microsoft Project Opal. | Scegli un'attività nel browser che dovrebbe comunque richiedere la conferma dell'utente. |
| [16 - Distribuzione di agenti scalabili](./16-deploying-scalable-agents/README.md) | Come portare un agente dal prototipo a una distribuzione di produzione scalabile e osservabile su Microsoft Foundry (agenti ospitati, instradamento dei modelli, memorizzazione nella cache, controlli di valutazione, test di verifica rapida). | Elenca gli aspetti di produzione ancora da affrontare per la tua demo: hosting, instradamento, costi, valutazione. |
| [17 - Creazione di agenti IA locali](./17-creating-local-ai-agents/README.md) | Come realizzare agenti locali che vengono eseguiti interamente sul tuo computer con Foundry Local e Qwen (strumenti locali, RAG locale, MCP locale). | Decidi quali parti della tua demo dovrebbero rimanere private ed essere eseguite localmente. |
| [18 - Protezione degli agenti IA](./18-securing-ai-agents/README.md) | Come rendere le azioni degli agenti più verificabili e a prova di manomissione. | Decidi quali azioni della tua demo dovrebbero essere registrate o accompagnate da una ricevuta. |

## Convalida degli agenti distribuiti con test di verifica rapida

Quando distribuisci un agente (lezione 16), un **test di verifica rapida** è il controllo iniziale
meno costoso per verificare che la distribuzione risponda davvero. Questo repository include cataloghi pronti all'uso
in [tests/](./tests/README.md) per gli agenti distribuibili delle lezioni
01, 04, 05 e 16, collegati all'azione GitHub
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test).
Eseguili dalla scheda **Actions** dopo aver distribuito l'agente della lezione.
I test di verifica rapida sono un primo controllo: le valutazioni offline e online (lezioni 10 e 16)
ti dicono quanto è *valido* l'agente.

## Concetti chiave spiegati in modo semplice

### Strumenti

Uno strumento è qualcosa che l'agente può chiamare per svolgere attività al di fuori del modello. Un buon strumento
ha un nome chiaro, uno scopo circoscritto, input tipizzati, un output prevedibile e un modo sicuro
per gestire gli errori.

Per la demo dell'assistente del corso, uno strumento potrebbe essere:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG e conoscenza

RAG aiuta l'agente a rispondere usando materiale di origine invece di tirare a indovinare. In questo
corso, tale materiale potrebbe comprendere i file README delle lezioni, esempi di codice o risorse esterne
collegate nelle lezioni.

Usa RAG quando la risposta dovrebbe basarsi su documenti, dati o file
aggiornati del progetto.

### Pianificazione

La pianificazione è utile quando una richiesta prevede più di un passaggio. Mantieni i piani brevi e
abbastanza chiari da poter essere esaminati da uno sviluppatore o da un utente.

Per la demo, un piano potrebbe essere:

1. Trova le lezioni relative all'uso degli strumenti.
2. Riassumi le lezioni più pertinenti.
3. Consiglia un esercizio pratico.

### Contesto

Il contesto è ciò che il modello vede in questo momento. Un contesto troppo limitato può far sì che l'agente
perda dettagli importanti. Un contesto eccessivo può rendere l'agente più lento, più costoso
o più facile da confondere.

Una buona progettazione del contesto consiste nello scegliere le informazioni giuste per la successiva
chiamata al modello.

### Memoria

La memoria è costituita da informazioni salvate per un uso successivo. Non salvare tutto. Salva le informazioni
solo quando sono utili, sicure e facili da aggiornare o eliminare.

Per esempio, può essere utile ricordare che "chi sta imparando preferisce esempi in Python".
Di solito, ricordare dati personali sensibili non lo è.

### Valutazione e osservabilità

La valutazione si chiede: l'agente ha fatto la cosa giusta?

L'osservabilità si chiede: possiamo vedere come è successo?

Per gli agenti in produzione, tieni traccia delle chiamate al modello, delle chiamate agli strumenti, del contesto recuperato,
della latenza, dei costi, degli errori e del feedback degli utenti.

### Affidabilità e sicurezza

Gli agenti affidabili hanno bisogno di più di un prompt utile. Usa strumenti con privilegi minimi,
approvazione umana per le azioni ad alto impatto, oscuramento dei dati quando necessario e log o
ricevute per le azioni che devono essere sottoposte a verifica.

## Una routine di revisione di 15 minuti

Segui questa routine dopo ogni lezione:

1. **Riassumi la lezione in una frase.**
2. **Indica la nuova capacità dell'agente.** Per esempio: uso degli strumenti, recupero,
   pianificazione, memoria, osservabilità o sicurezza.
3. **Aggiungila alla demo dell'assistente del corso.** Cosa cambia ora nella demo?
4. **Individua il rischio.** Cosa potrebbe andare storto se questa capacità venisse usata impropriamente?
5. **Scrivi una domanda di verifica.** Come controlleresti che l'agente si comporti bene?

## Autoverifica rapida

Prima di proseguire, prova a rispondere a queste domande:

1. Cosa può fare un agente che un normale chatbot non può fare da solo?
2. Di quale strumento avrebbe bisogno per primo il tuo agente e perché?
3. Quale fonte di conoscenza dovrebbe fornire un fondamento alla risposta dell'agente?
4. Quale contesto dovrebbe essere incluso nella prossima chiamata al modello?
5. Cosa dovrebbe ricordare l'agente e cosa dovrebbe evitare di memorizzare?
6. Quando dovrebbe chiedere l'approvazione umana?
7. Quali log, tracce o ricevute ti aiuterebbero a eseguire il debug dell'agente o a verificarne le azioni in seguito?

## Esercizio finale suggerito

Al termine del corso, crea un piccolo agente che aiuti uno studente a orientarsi in questo
repository.

Versione minima:

- Accetta un argomento dall'utente.
- Trova le lezioni più pertinenti.
- Riassumi cosa leggere per primo.
- Suggerisci un'attività pratica.
- Mostra quali file delle lezioni o link sono stati usati.

Versione avanzata:

- Ricorda il linguaggio di programmazione preferito dello studente.
- Usa un piano semplice prima di rispondere.
- Aggiungi un passaggio di autoverifica prima della risposta finale.
- Registra le chiamate agli strumenti e le fonti recuperate.
- Chiedi conferma prima di avviare attività di navigazione o di automazione dell'interfaccia utente.

Questo ti offre un modo semplice ma realistico per esercitarti con strumenti, RAG, pianificazione,
contesto, memoria, osservabilità e affidabilità in un unico progetto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->