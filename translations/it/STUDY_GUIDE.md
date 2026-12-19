# Agenti IA per principianti - Guida allo studio

Usa questa guida come supporto pratico mentre segui il corso. Non
vuole sostituire le lezioni. Ti aiuta a decidere da dove iniziare, cosa
cercare in ogni lezione e come collegare le idee in una piccola demo di agente
.

Se è la prima volta che sei qui, inizia dalle basi:

1. Leggi [Configurazione del corso](./00-course-setup/README.md).
2. Completa le lezioni dalla 01 alla 06 in ordine.
3. Tieni a mente una piccola idea per una demo mentre impari.
4. Dopo ogni lezione, chiediti: «Che cosa può fare ora il mio agente che prima non
   poteva fare?»

## Una semplice demo da tenere a mente

Un buon modo per imparare a creare agenti è seguire un'idea per una demo lungo tutto il corso.

Esempio di demo: **un agente assistente per il corso**.

L'utente chiede:

> «Voglio imparare come gli agenti usano gli strumenti. Trova le lezioni giuste, riassumi cosa
> dovrei leggere per prima cosa e assegnami un breve esercizio pratico.»

Un normale chatbot può rispondere in base a ciò che già sa. Un agente può fare di più:

1. **Leggere o cercare nei file del corso** per trovare le lezioni giuste.
2. **Usare strumenti** per recuperare link alle lezioni, esempi o materiale di supporto.
3. **Pianificare** un breve percorso di apprendimento invece di fornire un'unica risposta lunga.
4. **Usare il contesto** della conversazione in corso per mantenere l'attenzione sull'
   obiettivo dell'allievo.
5. **Ricordare le preferenze utili** se l'applicazione supporta la memoria.
6. **Mostrare tracce, citazioni o log** in modo che l'utente possa capire cosa è successo.
7. **Applicare misure di protezione** prima di eseguire azioni rischiose o usare dati sensibili.

Mentre studi ogni lezione, torna a questa demo e chiediti: quale nuova capacità
aggiungerebbe questa lezione?

## A cosa stai lavorando

Alla fine del corso, dovresti saper spiegare e creare sistemi di agenti
che combinano questi elementi:

| Elemento | Significato in parole semplici | Nella demo |
|------|------------------------|-------------|
| Modello | Il motore di ragionamento che interpreta la richiesta dell'utente | Capisce che l'allievo vuole lezioni sull'uso degli strumenti |
| Strumenti | Funzioni, API, file, browser o servizi che l'agente può usare | Cerca nel repository o recupera i contenuti delle lezioni |
| Conoscenza | Documenti o dati usati per fondare la risposta | File README del corso e materiale delle lezioni |
| Contesto | Informazioni incluse nella successiva chiamata al modello | L'obiettivo dell'utente e i risultati degli strumenti |
| Memoria | Informazioni salvate per un uso futuro | L'allievo preferisce esempi pratici in Python |
| Pianificazione | Suddivisione di un obiettivo più ampio in passaggi più piccoli | Trovare le lezioni, riassumerle, suggerire un esercizio |
| Orchestrazione | Distribuzione del lavoro tra strumenti, passaggi o agenti | Un pianificatore chiama uno strumento di ricerca, poi un riepilogatore |
| Affidabilità | Sicurezza, protezione, valutazione e osservabilità | Registra le chiamate agli strumenti e chiede conferma prima di azioni ad alto impatto |

## Modelli, provider e accesso

La maggior parte degli esempi cloud in Python usa **Microsoft Agent Framework (MAF)** con
`FoundryChatClient` e una distribuzione del modello in un progetto **Microsoft Foundry** .
Il codice dell'agente e gli strumenti vengono eseguiti nell'applicazione o nel kernel del notebook; la chiamata a
`as_agent()` non crea un agente Foundry salvato. Alcune lezioni chiamano direttamente Azure
OpenAI tramite l'API Responses, mentre la lezione 17 viene eseguita localmente con
Foundry Local. Segui i prerequisiti di ogni lezione e la [Configurazione del corso](./00-course-setup/README.md).

Per Foundry, accedi con `az login` nello stesso ambiente del kernel
Jupyter. È supportato un account Microsoft personale con un abbonamento Azure;
non serve un account aziendale o scolastico né un nuovo tenant. Il progetto Foundry
deve trovarsi nel tenant e nell'abbonamento selezionati e l'utente che ha effettuato l'accesso deve avere il ruolo
di **Utente Foundry** che in precedenza si chiamava (in precedenza **Utente Azure AI**) o autorizzazioni equivalenti sul piano dati
del progetto. Configurazione del corso spiega la selezione del tenant, l'assegnazione facoltativa
`AZURE_TENANT_ID`, l'assegnazione del ruolo e la verifica della configurazione.

Il corso fissa le versioni delle dipendenze SDK principali in [`requirements.txt`](../../requirements.txt).
Alcune lezioni hanno prerequisiti separati. Per esempio, il flusso di lavoro della lezione 11
mostra una collaborazione in-process e non richiede l'SDK A2A; installa
i requisiti A2A facoltativi, fissati separatamente [facoltativi per A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
solo quando ti connetti a un agente A2A remoto.

Scegli un provider in base alla lezione e al tuo ambiente:

- **Microsoft Foundry** — il percorso cloud principale per i notebook agent-framework.
- **Azure OpenAI** — usato direttamente da esempi specifici; l'endpoint e le impostazioni di distribuzione
  sono separate dalle impostazioni del progetto Foundry.
- **Foundry Local** — esegue modelli sul dispositivo tramite un'API compatibile con OpenAI,
  senza un progetto cloud. Consulta [Configurazione del corso](./00-course-setup/README.md).
- **MiniMax** — un provider facoltativo compatibile con OpenAI per alcuni esempi.

Gli esempi del corso non usano più GitHub Models, ritirato a luglio 2026 e
non compatibile con l'API Responses. Le note delle versioni precedenti potrebbero ancora menzionare
la migrazione.

Per confrontare gli **agenti prompt di Foundry**, **con gli agenti ospitati**, e il runtime facoltativo dell'
**ambiente Microsoft Copilot** , inizia dalla [panoramica dei tipi di agenti della lezione 02
sui tipi di agenti](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
L'ambiente è una scelta di runtime per un agente prompt, non un tipo di agente a sé stante;
è ancora in anteprima e non è consigliato per i carichi di lavoro di produzione.

## Scegli il tuo percorso di apprendimento

Puoi seguire l'intero corso in ordine oppure passare a un percorso in base a ciò che vuoi
creare.

| Se il tuo obiettivo è... | Inizia da | Poi studia |
|-----------------------|------------|------------|
| Capire cosa sono gli agenti | 01, 02, 03 | 04, 05, 06 |
| Creare un agente che usa strumenti | 04 | 05, 07, 14 |
| Creare un agente basato su RAG | 05 | 04, 06, 12 |
| Progettare flussi di lavoro in più passaggi | 07 | 08, 09, 14 |
| Capire i sistemi multi-agente | 08 | 07, 09, 11 |
| Preparare gli agenti per la produzione | 06, 10 | 12, 13, 16, 18 |
| Distribuire e scalare gli agenti su Foundry | 10, 16 | 06, 13, 18 |
| Creare agenti locali / che funzionano prima di tutto offline | 17 | 04, 05, 11 |
| Esplorare protocolli e automazione del browser | 11, 15 | 10, 18 |

Suggerimento: se non hai mai lavorato con gli agenti, non saltare le lezioni dalla 01 alla 06. Ti forniscono il
vocabolario necessario per il resto del corso.

## Guida lezione per lezione

| Lezione | Cosa impari | Prova a fare questo dopo la lezione |
|--------|----------------|---------------------------|
| [01 - Introduzione agli agenti IA](./01-intro-to-ai-agents/README.md) | Cosa distingue un agente da un chatbot di base. | Descrivi la tua idea per la demo come un agente, non come una semplice app di chat. |
| [02 - Framework agentici](./02-explore-agentic-frameworks/README.md) | Come i framework aiutano a gestire modelli, strumenti, stato e flussi di lavoro, e le differenze tra i tipi di agenti Microsoft. | Scegli se la tua demo richiede un agente in-process, un agente prompt salvato, il runtime di anteprima dell'ambiente o un agente ospitato. |
| [03 - Modelli di progettazione agentica](./03-agentic-design-patterns/README.md) | Modelli comuni per progettare il comportamento degli agenti. | Abbozza il percorso dell'utente prima di scrivere codice. |
| [04 - Uso degli strumenti](./04-tool-use/README.md) | Come gli agenti chiamano gli strumenti per ottenere dati o eseguire azioni. | Definisci uno strumento di cui avrebbe bisogno il tuo agente demo. |
| [05 - RAG agentico](./05-agentic-rag/README.md) | Come il recupero di informazioni ancora le risposte degli agenti a documenti o dati. | Decidi quale fonte di conoscenza dovrebbe cercare la tua demo. |
| [06 - Agenti affidabili](./06-building-trustworthy-agents/README.md) | Come aggiungere misure di protezione, supervisione e comportamenti più sicuri. | Aggiungi una regola che stabilisca quando l'agente dovrebbe prima chiedere all'utente. |
| [07 - Progettazione della pianificazione](./07-planning-design/README.md) | Come gli agenti suddividono obiettivi più ampi in passaggi più piccoli. | Scrivi un piano in tre passaggi per la richiesta della tua demo. |
| [08 - Progettazione multi-agente](./08-multi-agent/README.md) | Come le dipendenze sequenziali e i flussi paralleli a ventaglio/e di ricongiungimento coordinano agenti specializzati. | Decidi se gli agenti possono lavorare in modo indipendente o se uno deve ricevere il risultato di un altro. |
| [09 - Metacognizione](./09-metacognition/README.md) | Come gli agenti possono rivedere e migliorare i propri risultati. | Aggiungi un controllo finale prima che l'agente risponda. |
| [10 - Agenti IA in produzione](./10-ai-agents-production/README.md) | Cosa cambia quando un agente passa dalla demo alla produzione. | Elenca cosa monitoreresti: qualità, costi, latenza, errori. |
| [11 - Protocolli agentici](./11-agentic-protocols/README.md) | Come MCP, A2A e NLWeb collegano gli agenti a strumenti, dati e altri agenti. Gli esempi MCP usano l'attuale SDK Python 2.x; il flusso di lavoro del notebook è in-process e le dipendenze per A2A remoto sono facoltative. | Individua dove un protocollo standard potrebbe semplificare l'integrazione e distingui la collaborazione locale dalla comunicazione A2A remota. |
| [12 - Ingegneria del contesto](./12-context-engineering/README.md) | Come selezionare, ridurre, isolare e gestire il contesto. | Decidi cosa includere nel prompt e cosa lasciarne fuori. |
| [13 - Memoria degli agenti](./13-agent-memory/README.md) | Come gli agenti possono salvare informazioni utili tra un'interazione e l'altra. | Scegli una preferenza sicura che la tua demo potrebbe ricordare. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Componenti specifici del framework per agenti e flussi di lavoro, oltre all'hosting di agenti LangChain e/LangGraph su Microsoft Foundry. | Associa i passaggi della tua demo ai concetti del framework. |
| [15 - Agenti per l'uso del computer](./15-browser-use/README.md) | Come gli agenti possono interagire con browser o interfacce utente, inclusi esempi concreti come Microsoft Project Opal. | Scegli un'attività del browser per cui dovrebbe comunque essere richiesta la conferma dell'utente. |
| [16 - Distribuzione di agenti scalabili](./16-deploying-scalable-agents/README.md) | Come portare un agente dal prototipo a una distribuzione di produzione scalabile e osservabile su Microsoft Foundry (agenti ospitati, instradamento dei modelli, memorizzazione nella cache, criteri di valutazione, test di verifica). | Elenca gli aspetti di produzione ancora da affrontare nella tua demo: hosting, instradamento, costi, valutazione. |
| [17 - Creazione di agenti IA locali](./17-creating-local-ai-agents/README.md) | Come creare agenti che privilegiano l'esecuzione locale e funzionano interamente sul tuo computer con Foundry Local e Qwen (strumenti locali, RAG locale, MCP locale). | Decidi quali parti della tua demo dovrebbero restare private ed essere eseguite localmente. |
| [18 - Protezione degli agenti IA](./18-securing-ai-agents/README.md) | Come rendere le azioni degli agenti più verificabili e a prova di manomissione. | Decidi quali azioni della tua demo dovrebbero essere registrate o accompagnate da una ricevuta. |

## Convalidare gli agenti distribuiti con test di verifica

Quando distribuisci un agente (lezione 16), un **test di verifica** è il controllo iniziale più economico per
verificare che la distribuzione risponda davvero. Questo repository include cataloghi pronti all'uso
in [tests/](./tests/README.md) per gli agenti distribuibili delle lezioni
01, 04, 05 e 16, collegati all'
[azione GitHub](https://github.com/marketplace/actions/ai-smoke-test) AI Smoke Test
. Eseguili dalla scheda **Actions** dopo aver distribuito l'agente della lezione.
I test di verifica sono un primo controllo: la valutazione offline e online delle (lezioni 10 e 16)
ti dice quanto è *valido* l'agente.

## Concetti chiave in parole semplici

### Strumenti

Uno strumento è qualcosa che l'agente può chiamare per svolgere attività al di fuori del modello. Un buon strumento
ha un nome chiaro, una funzione circoscritta, input tipizzati, output prevedibili e un modo sicuro
di gestire gli errori.

Per la demo dell'assistente del corso, uno strumento potrebbe essere:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG e conoscenza

RAG aiuta l'agente a rispondere basandosi sulle fonti invece di tirare a indovinare. In questo
corso, queste fonti potrebbero essere i file README delle lezioni, gli esempi di codice o risorse esterne
collegate nelle lezioni.

Usa RAG quando la risposta deve basarsi su documenti, dati o file di progetto
aggiornati.

### Pianificazione

La pianificazione è utile quando una richiesta prevede più passaggi. Mantieni i piani brevi e
abbastanza chiari da poter essere esaminati da uno sviluppatore o da un utente.

Per la demo, un piano potrebbe essere:

1. Trova le lezioni relative all'uso degli strumenti.
2. Riassumi le lezioni più pertinenti.
3. Consiglia un esercizio pratico.

### Contesto

Il contesto è ciò che il modello vede in questo momento. Un contesto insufficiente può far sì che l'agente
trascuri dettagli importanti. Un contesto eccessivo può rendere l'agente più lento, più costoso
o più facile da confondere.

Una buona ingegneria del contesto consiste nello scegliere le informazioni giuste per la successiva
chiamata al modello.

### Memoria

La memoria è costituita da informazioni salvate per un uso futuro. Non salvare tutto. Salva le informazioni
solo quando sono utili, sicure e facili da aggiornare o eliminare.

Per esempio, può essere utile ricordare «l'allievo preferisce esempi in Python».
Di solito, non è opportuno ricordare dati personali sensibili.

### Valutazione e osservabilità

La valutazione si chiede: l'agente ha fatto la cosa giusta?

L'osservabilità si chiede: possiamo vedere come è successo?

Per gli agenti in produzione, tieni traccia delle chiamate al modello, delle chiamate agli strumenti, del contesto recuperato,
della latenza, dei costi, degli errori e del feedback degli utenti.

### Fiducia e sicurezza

Per essere affidabili, gli agenti hanno bisogno di più di un prompt efficace. Usa strumenti con privilegi minimi,
l'approvazione umana per le azioni ad alto impatto, la rimozione dei dati sensibili quando necessario e registri o
ricevute per le azioni che devono essere sottoposte a verifica.

## Una routine di revisione di 15 minuti

Segui questa routine dopo ogni lezione:

1. **Riassumi la lezione in una frase.**
2. **Indica la nuova capacità dell'agente.** Per esempio: uso degli strumenti, recupero,
   pianificazione, memoria, osservabilità o sicurezza.
3. **Aggiungila alla demo dell'assistente del corso.** Cosa cambia ora nella demo?
4. **Individua il rischio.** Cosa potrebbe andare storto se questa capacità venisse usata in modo improprio?
5. **Scrivi una domanda di verifica.** Come verificheresti che l'agente si comporti correttamente?

## Autoverifica rapida

Prima di proseguire, prova a rispondere a queste domande:

1. Cosa può fare un agente che un normale chatbot non può fare da solo?
2. Di quale strumento avrebbe bisogno per prima cosa il tuo agente, e perché?
3. Quale fonte di conoscenza dovrebbe fornire le basi per la risposta dell'agente?
4. Quale contesto dovrebbe essere incluso nella chiamata successiva al modello?
5. Cosa dovrebbe ricordare l'agente e cosa dovrebbe evitare di memorizzare?
6. Quando dovrebbe chiedere l'approvazione di una persona?
7. Quali registri, tracce o ricevute ti aiuterebbero in seguito a eseguire il debug o a verificare l'agente?

## Esercizio finale suggerito

Al termine del corso, crea un piccolo agente che aiuti chi apprende a orientarsi in questo
repository.

Versione minima:

- Accetta un argomento dall'utente.
- Trova le lezioni più pertinenti.
- Riassumi cosa leggere per prima cosa.
- Suggerisci un'attività pratica da svolgere.
- Mostra quali file delle lezioni o link sono stati usati.

Versione avanzata:

- Ricorda il linguaggio di programmazione preferito da chi apprende.
- Usa un piano semplice prima di rispondere.
- Aggiungi un passaggio di autoverifica prima della risposta finale.
- Registra le chiamate agli strumenti e le fonti recuperate.
- Chiedi conferma prima di avviare attività di automazione del browser o dell'interfaccia utente.

Questo ti offre un modo semplice ma realistico per fare pratica con strumenti, RAG, pianificazione,
contesto, memoria, osservabilità e fiducia, tutto in un unico progetto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->