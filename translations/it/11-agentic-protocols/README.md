# Uso dei protocolli agentici (MCP, A2A e NLWeb)

[![Protocolli agentici](../../../translated_images/it/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Fai clic sull'immagine qui sopra per guardare il video di questa lezione)_

Con la crescente diffusione degli agenti IA, aumenta anche la necessità di protocolli che garantiscano standardizzazione, sicurezza e supporto all'innovazione aperta. In questa lezione esamineremo 3 protocolli pensati per soddisfare questa esigenza: Model Context Protocol (MCP), Agent to Agent (A2A) e Natural Language Web (NLWeb).

## Introduzione

In questa lezione tratteremo:

• In che modo **MCP** consente agli agenti IA di accedere a strumenti e dati esterni per completare le attività degli utenti.

•  In che modo **A2A** consente la comunicazione e la collaborazione tra diversi agenti IA.

• In che modo **NLWeb** porta interfacce in linguaggio naturale su qualsiasi sito web, consentendo agli agenti IA di trovare e interagire con i contenuti.

## Obiettivi di apprendimento

• **Identificare** lo scopo principale e i vantaggi di MCP, A2A e NLWeb nel contesto degli agenti IA.

• **Spiegare** in che modo ciascun protocollo facilita la comunicazione e l'interazione tra LLM, strumenti e altri agenti.

• **Riconoscere** i ruoli distinti che ciascun protocollo svolge nella creazione di sistemi agentici complessi.

## Model Context Protocol

Il **Model Context Protocol (MCP)** è uno standard aperto che offre alle applicazioni un modo standardizzato per fornire contesto e strumenti agli LLM. Questo consente di utilizzare un "adattatore universale" per diverse origini dati e strumenti a cui gli agenti IA possono connettersi in modo coerente.

Esaminiamo i componenti di MCP, i vantaggi rispetto all'uso diretto delle API e un esempio di come gli agenti IA potrebbero utilizzare un server MCP.

### Componenti principali di MCP

MCP si basa su un'**architettura client-server** e i componenti principali sono:

• Gli **host** sono applicazioni LLM (ad esempio un editor di codice come VSCode) che avviano le connessioni a un server MCP.

• I **client** sono componenti all'interno dell'applicazione host che mantengono connessioni individuali con i server.

• I **server** sono programmi leggeri che espongono funzionalità specifiche.

Il protocollo include tre primitive principali, ovvero le funzionalità di un server MCP:

• **Strumenti**: sono azioni o funzioni specifiche che un agente IA può richiamare per eseguire un'azione. Ad esempio, un servizio meteorologico potrebbe esporre uno strumento "get weather", oppure un server di e-commerce potrebbe esporre uno strumento "purchase product". I server MCP pubblicizzano il nome e la descrizione di ogni strumento, oltre allo schema di input/output, nell'elenco delle proprie funzionalità.

• **Risorse**: sono elementi di dati o documenti di sola lettura che un server MCP può fornire e che i client possono recuperare su richiesta. Tra gli esempi ci sono contenuti di file, record di database o file di log. Le risorse possono essere testuali (come codice o JSON) o binarie (come immagini o PDF).

• **Prompt**: sono modelli predefiniti che forniscono prompt suggeriti e consentono flussi di lavoro più complessi.

### Vantaggi di MCP

MCP offre vantaggi significativi agli agenti IA:

• **Individuazione dinamica degli strumenti**: gli agenti possono ricevere dinamicamente da un server un elenco degli strumenti disponibili, con la descrizione delle relative funzioni. Questo è diverso dalle API tradizionali, che spesso richiedono codice statico per le integrazioni: qualsiasi modifica all'API comporta quindi la necessità di aggiornare il codice. MCP offre un approccio "integra una volta", che garantisce una maggiore adattabilità.

• **Interoperabilità tra LLM**: MCP funziona con diversi LLM e offre la flessibilità di sostituire i modelli principali per valutarne le prestazioni.

• **Sicurezza standardizzata**: MCP include un metodo di autenticazione standard, migliorando la scalabilità quando si aggiunge l'accesso ad altri server MCP. È più semplice che gestire chiavi e tipi di autenticazione diversi per varie API tradizionali.

### Esempio di MCP

![Diagramma MCP](../../../translated_images/it/mcp-diagram.e4ca1cbd551444a1.webp)

Immagina che un utente voglia prenotare un volo usando un assistente IA basato su MCP.

1. **Connessione**: l'assistente IA (il client MCP) si connette a un server MCP fornito da una compagnia aerea.

2. **Individuazione degli strumenti**: il client chiede al server MCP della compagnia aerea: "Quali strumenti sono disponibili?" Il server risponde con strumenti come "search flights" e "book flights".

3. **Richiamo degli strumenti**: chiedi quindi all'assistente IA: "Cerca un volo da Portland a Honolulu". L'assistente IA, utilizzando il proprio LLM, individua la necessità di richiamare lo strumento "search flights" e passa i parametri pertinenti (origine, destinazione) al server MCP.

4. **Esecuzione e risposta**: il server MCP, agendo da wrapper, effettua la chiamata effettiva all'API interna di prenotazione della compagnia aerea. Riceve quindi le informazioni sul volo (ad esempio dati JSON) e le invia all'assistente IA.

5. **Ulteriore interazione**: l'assistente IA presenta le opzioni di volo. Una volta selezionato un volo, l'assistente potrebbe richiamare lo strumento "book flight" sullo stesso server MCP, completando la prenotazione.

## Protocollo Agent-to-Agent (A2A)

Mentre MCP si concentra sulla connessione degli LLM agli strumenti, il **protocollo Agent-to-Agent (A2A)** fa un passo ulteriore, consentendo la comunicazione e la collaborazione tra diversi agenti IA. A2A connette agenti IA di diverse organizzazioni, ambienti e stack tecnologici per completare un'attività condivisa.

Esamineremo i componenti e i vantaggi di A2A, insieme a un esempio di come potrebbe essere applicato alla nostra applicazione di viaggi.

Il [notebook dell'agente di viaggio](./code_samples/11-a2a-agent-framework.ipynb) scambia messaggi tra agenti all'interno di un singolo processo Python. Usa la [configurazione standard del corso](../00-course-setup/README.md), non un client o un server A2A.

Per connettersi invece a un agente A2A remoto, installa i [requisiti A2A facoltativi](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) nello stesso ambiente. Dalla radice del repository, esegui `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Questo installa l'adattatore `agent-framework-a2a` in anteprima di Microsoft e la libreria di protocollo compatibile `a2a-sdk`. Consulta [Connettersi a un agente A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) per un esempio di client.

### Componenti principali di A2A

A2A si concentra sulla comunicazione tra agenti e sulla loro collaborazione per completare un sottoinsieme dell'attività dell'utente. Ogni componente del protocollo contribuisce a questo obiettivo:

#### Scheda dell'agente

Analogamente a come un server MCP condivide un elenco di strumenti, una scheda dell'agente contiene:
- Il nome dell'agente.
- Una **descrizione delle attività generali** che svolge.
- Un **elenco di competenze specifiche** con descrizioni che aiutano gli altri agenti (o persino gli utenti umani) a capire quando e perché dovrebbero richiamare quell'agente.
- L'**URL dell'endpoint attuale** dell'agente
- La **versione** e le **funzionalità** dell'agente, come le risposte in streaming e le notifiche push.

#### Esecutore dell'agente

L'esecutore dell'agente è responsabile del **passaggio del contesto della chat dell'utente all'agente remoto**; l'agente remoto ne ha bisogno per comprendere l'attività da completare. In un server A2A, un agente usa il proprio modello linguistico di grandi dimensioni (LLM) per analizzare le richieste in arrivo ed eseguire attività con i propri strumenti interni.

#### Artefatto

Una volta completata l'attività richiesta, l'agente remoto crea un artefatto con il risultato del proprio lavoro. Un artefatto **contiene il risultato del lavoro dell'agente**, una **descrizione di ciò che è stato completato** e il **contesto testuale** inviato tramite il protocollo. Dopo l'invio dell'artefatto, la connessione con l'agente remoto viene chiusa fino a quando non sarà nuovamente necessaria.

#### Coda degli eventi

Questo componente viene usato per **gestire gli aggiornamenti e passare i messaggi**. È particolarmente importante nei sistemi agentici in produzione per evitare che la connessione tra gli agenti venga chiusa prima del completamento di un'attività, soprattutto quando il completamento può richiedere più tempo.

### Vantaggi di A2A

• **Collaborazione avanzata**: consente ad agenti di fornitori e piattaforme diversi di interagire, condividere il contesto e collaborare, facilitando un'automazione fluida tra sistemi tradizionalmente non connessi.

• **Flessibilità nella scelta del modello**: ogni agente A2A può decidere quale LLM usare per gestire le proprie richieste, consentendo di ottimizzare o perfezionare i modelli per ciascun agente, a differenza di una singola connessione LLM in alcuni scenari MCP.

• **Autenticazione integrata**: l'autenticazione è integrata direttamente nel protocollo A2A e fornisce un solido framework di sicurezza per le interazioni tra agenti.

### Esempio di A2A

![Diagramma A2A](../../../translated_images/it/A2A-Diagram.8666928d648acc26.webp)

Approfondiamo il nostro scenario di prenotazione di viaggi, questa volta usando A2A.

1. **Richiesta dell'utente a più agenti**: un utente interagisce con un client/agente A2A "Agente di viaggio", ad esempio dicendo: "Prenota un intero viaggio a Honolulu per la prossima settimana, compresi i voli, un hotel e un'auto a noleggio".

2. **Coordinamento da parte dell'agente di viaggio**: l'agente di viaggio riceve questa richiesta complessa. Usa il proprio LLM per ragionare sull'attività e determinare che deve interagire con altri agenti specializzati.

3. **Comunicazione tra agenti**: l'agente di viaggio usa quindi il protocollo A2A per connettersi agli agenti a valle, come un "Agente della compagnia aerea", un "Agente dell'hotel" e un "Agente di autonoleggio", creati da aziende diverse.

4. **Esecuzione delle attività delegate**: l'agente di viaggio invia attività specifiche a questi agenti specializzati (ad esempio, "Trova voli per Honolulu", "Prenota un hotel", "Noleggia un'auto"). Ognuno di questi agenti specializzati, che esegue il proprio LLM e utilizza i propri strumenti (che potrebbero essere essi stessi server MCP), svolge la propria parte della prenotazione.

5. **Risposta consolidata**: una volta che tutti gli agenti a valle hanno completato le proprie attività, l'agente di viaggio raccoglie i risultati (dettagli del volo, conferma dell'hotel, prenotazione dell'auto a noleggio) e invia all'utente una risposta completa in stile chat.

## Natural Language Web (NLWeb)

Da tempo i siti web sono il principale mezzo con cui gli utenti accedono a informazioni e dati su Internet.

Esaminiamo i diversi componenti di NLWeb, i vantaggi di NLWeb e un esempio di funzionamento di NLWeb basato sulla nostra applicazione di viaggi.

### Componenti di NLWeb

- **Applicazione NLWeb (codice del servizio principale)**: il sistema che elabora le domande in linguaggio naturale. Collega le diverse parti della piattaforma per generare risposte. Puoi considerarlo il **motore che alimenta le funzionalità in linguaggio naturale** di un sito web.

- **Protocollo NLWeb**: un **insieme di regole di base per l'interazione in linguaggio naturale** con un sito web. Restituisce le risposte in formato JSON (spesso usando Schema.org). Il suo scopo è creare una base semplice per il "Web IA", così come HTML ha reso possibile condividere documenti online.

- **Server MCP (endpoint Model Context Protocol)**: ogni configurazione di NLWeb funziona anche come **server MCP**. Ciò significa che può **condividere strumenti (come un metodo "ask") e dati** con altri sistemi IA. In pratica, i contenuti e le funzionalità del sito web diventano utilizzabili dagli agenti IA, consentendo al sito di entrare a far parte del più ampio "ecosistema degli agenti".

- **Modelli di embedding**: questi modelli vengono usati per **convertire i contenuti del sito web in rappresentazioni numeriche chiamate vettori** (embedding). Questi vettori acquisiscono il significato in un formato che i computer possono confrontare e cercare. Sono archiviati in un database speciale e gli utenti possono scegliere quale modello di embedding usare.

- **Database vettoriale (meccanismo di recupero)**: questo database **archivia gli embedding dei contenuti del sito web**. Quando qualcuno pone una domanda, NLWeb consulta il database vettoriale per trovare rapidamente le informazioni più pertinenti. Restituisce un elenco rapido di possibili risposte, classificate in base alla somiglianza. NLWeb funziona con diversi sistemi di archiviazione vettoriale, come Qdrant, Snowflake, Milvus, Azure AI Search ed Elasticsearch.

### NLWeb in pratica

![NLWeb](../../../translated_images/it/nlweb-diagram.c1e2390b310e5fe4.webp)

Consideriamo di nuovo il nostro sito web di prenotazione viaggi, questa volta basato su NLWeb.

1. **Acquisizione dei dati**: i cataloghi di prodotti esistenti del sito web di viaggi (ad esempio, elenchi di voli, descrizioni di hotel e pacchetti turistici) sono formattati usando Schema.org o caricati tramite feed RSS. Gli strumenti di NLWeb acquisiscono questi dati strutturati, creano embedding e li archiviano in un database vettoriale locale o remoto.

2. **Query in linguaggio naturale (umana)**: un utente visita il sito web e, invece di navigare nei menu, scrive nell'interfaccia di chat: "Trovami un hotel adatto alle famiglie a Honolulu con piscina per la prossima settimana".

3. **Elaborazione NLWeb**: l'applicazione NLWeb riceve questa query. La invia a un LLM per comprenderla e, contemporaneamente, cerca nel proprio database vettoriale gli annunci di hotel pertinenti.

4. **Risultati accurati**: l'LLM aiuta a interpretare i risultati della ricerca nel database, individuare le corrispondenze migliori in base ai criteri "adatto alle famiglie", "piscina" e "Honolulu" e quindi formulare una risposta in linguaggio naturale. È importante sottolineare che la risposta fa riferimento a hotel realmente presenti nel catalogo del sito web, evitando informazioni inventate.

5. **Interazione con gli agenti IA**: poiché NLWeb funge da server MCP, anche un agente IA di viaggio esterno potrebbe connettersi a questa istanza di NLWeb del sito web. L'agente IA potrebbe quindi usare il metodo MCP `ask` per interrogare direttamente il sito web: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. L'istanza di NLWeb elaborerebbe la richiesta usando il proprio database di informazioni sui ristoranti (se caricato) e restituirebbe una risposta JSON strutturata.

### Altre domande su MCP/A2A/NLWeb?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle sessioni di ricevimento e ricevere risposte alle tue domande sugli agenti IA.

## Risorse

- [MCP per principianti](https://aka.ms/mcp-for-beginners)  
- [Strumenti MCP di Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrare a MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repository NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Lezione precedente

[Agenti IA in produzione](../10-ai-agents-production/README.md)

## Lezione successiva

[Ingegneria del contesto per agenti IA](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->