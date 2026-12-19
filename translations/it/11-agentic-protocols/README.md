# Uso dei protocolli agentici (MCP, A2A e NLWeb)

[![Protocolli agentici](../../../translated_images/it/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Fai clic sull'immagine sopra per guardare il video di questa lezione)_

Con la crescita dell'uso degli agenti IA, aumenta anche la necessità di protocolli che garantiscano la standardizzazione e la sicurezza e supportino l'innovazione aperta. In questa lezione tratteremo 3 protocolli che mirano a soddisfare questa esigenza: Model Context Protocol (MCP), Agent to Agent (A2A) e Natural Language Web (NLWeb).

## Introduzione

In questa lezione tratteremo:

• In che modo **MCP** consente agli agenti IA di accedere a strumenti e dati esterni per completare le attività degli utenti.

• In che modo **A2A** consente la comunicazione e la collaborazione tra diversi agenti IA.

• In che modo **NLWeb** porta le interfacce in linguaggio naturale su qualsiasi sito web, consentendo agli agenti IA di scoprire e interagire con i contenuti.

## Obiettivi di apprendimento

• **Individuare** lo scopo fondamentale e i vantaggi di MCP, A2A e NLWeb nel contesto degli agenti IA.

• **Spiegare** in che modo ciascun protocollo facilita la comunicazione e l'interazione tra LLM, strumenti e altri agenti.

• **Riconoscere** i ruoli distinti che ciascun protocollo svolge nella creazione di sistemi agentici complessi.

## Model Context Protocol

Il **Model Context Protocol (MCP)** è uno standard aperto che fornisce un modo standardizzato alle applicazioni per fornire contesto e strumenti agli LLM. Ciò consente di usare un «adattatore universale» per diverse origini dati e strumenti, a cui gli agenti IA possono connettersi in modo coerente.

Esaminiamo i componenti di MCP, i vantaggi rispetto all'uso diretto delle API e un esempio di come gli agenti IA potrebbero usare un server MCP.

### Componenti fondamentali di MCP

MCP si basa su un' **architettura client-server** e i componenti fondamentali sono:

• **Host** sono applicazioni LLM (ad esempio un editor di codice come VSCode) che avviano le connessioni a un server MCP.

• **Client** sono componenti all'interno dell'applicazione host che mantengono connessioni uno-a-uno con i server.

• **Server** sono programmi leggeri che espongono funzionalità specifiche.

Il protocollo include tre primitive fondamentali, ovvero le funzionalità di un server MCP:

• **Strumenti**: Sono azioni o funzioni discrete che un agente IA può richiamare per eseguire un'azione. Ad esempio, un servizio meteo potrebbe esporre uno strumento «get weather» oppure un server di e-commerce potrebbe esporre uno strumento «purchase product». I server MCP pubblicano il nome, la descrizione e lo schema di input/e output di ogni strumento nell'elenco delle funzionalità disponibili.

• **Risorse**: Sono elementi di dati o documenti di sola lettura che un server MCP può fornire e che i client possono recuperare su richiesta. Tra gli esempi ci sono contenuti di file, record di database o file di log. Le risorse possono essere di testo (come codice o JSON) oppure binarie (come immagini o PDF).

• **Prompt**: Sono modelli predefiniti che forniscono prompt suggeriti e consentono flussi di lavoro più complessi.

### Vantaggi di MCP

MCP offre notevoli vantaggi agli agenti IA:

• **Rilevamento dinamico degli strumenti**: Gli agenti possono ricevere dinamicamente da un server un elenco degli strumenti disponibili, insieme alle descrizioni delle relative funzioni. Ciò si distingue dalle API tradizionali, che spesso richiedono la codifica statica delle integrazioni: ogni modifica all'API rende quindi necessario aggiornare il codice. MCP offre un approccio «integra una volta», che garantisce una maggiore adattabilità.

• **Interoperabilità tra LLM**: MCP funziona con diversi LLM e offre la flessibilità di cambiare i modelli fondamentali per valutarne le prestazioni e individuare quelli migliori.

• **Sicurezza standardizzata**: MCP include un metodo di autenticazione standard, che migliora la scalabilità quando si aggiunge l'accesso ad altri server MCP. È più semplice che gestire chiavi e tipi di autenticazione diversi per le varie API tradizionali.

### Esempio di MCP

![Diagramma di MCP](../../../translated_images/it/mcp-diagram.e4ca1cbd551444a1.webp)

Immagina che un utente voglia prenotare un volo usando un assistente IA basato su MCP.

1. **Connessione**: L'assistente IA (il client MCP) si connette a un server MCP fornito da una compagnia aerea.

2. **Rilevamento degli strumenti**: Il client chiede al server MCP della compagnia aerea: «Quali strumenti sono disponibili?». Il server risponde con strumenti come «search flights» e «book flights».

3. **Richiamo dello strumento**: A questo punto chiedi all'assistente IA: «Cerca un volo da Portland a Honolulu». L'assistente IA, usando il proprio LLM, individua la necessità di richiamare lo strumento «search flights» e passa i parametri pertinenti (origine, destinazione) al server MCP.

4. **Esecuzione e risposta**: Il server MCP, fungendo da wrapper, effettua la chiamata effettiva all'API interna di prenotazione della compagnia aerea. Quindi riceve le informazioni sul volo (ad es., dati JSON) e le invia all'assistente IA.

5. **Ulteriore interazione**: L'assistente IA presenta le opzioni di volo. Dopo che hai scelto un volo, l'assistente potrebbe richiamare lo strumento «book flight» sullo stesso server MCP, completando la prenotazione.

## Protocollo da agente ad agente (A2A)

Mentre MCP si concentra sulla connessione degli LLM agli strumenti, il protocollo **Agent-to-Agent (A2A) va oltre,** consentendo la comunicazione e la collaborazione tra diversi agenti IA. A2A connette agenti IA di organizzazioni, ambienti e stack tecnologici diversi per completare un'attività condivisa.

Esamineremo i componenti e i vantaggi di A2A, oltre a un esempio di come potrebbe essere applicato alla nostra applicazione di viaggio.

Il [notebook dell'agente di viaggio](./code_samples/11-a2a-agent-framework.ipynb) scambia messaggi tra agenti all'interno di un unico processo Python. Usa la [configurazione standard del corso](../00-course-setup/README.md), non un client o server A2A.

Per connetterti invece a un agente A2A remoto, installa i [requisiti A2A facoltativi](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) nello stesso ambiente. Dalla radice del repository, esegui `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. In questo modo si installa l'anteprima di Microsoft `agent-framework-a2a` dell'adattatore e la libreria di protocollo compatibile. Consulta `a2a-sdk` la pagina [Connettersi a un agente A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) per un esempio di client.

### Componenti fondamentali di A2A

A2A si concentra sulla comunicazione tra agenti e sulla loro collaborazione per completare una sottoattività dell'utente. Ogni componente del protocollo contribuisce a questo obiettivo:

#### Scheda agente

Analogamente a come un server MCP condivide un elenco di strumenti, una scheda agente contiene:
- Il nome dell'agente.
- Una **descrizione delle attività generali** che svolge.
- Un **elenco di competenze specifiche** con descrizioni che aiutano gli altri agenti (o anche gli utenti umani) a capire quando e perché potrebbero voler richiamare quell'agente.
- L' **URL dell'endpoint attuale** dell'agente
- La **versione** e le **funzionalità** dell'agente, come le risposte in streaming e le notifiche push.

#### Executor dell'agente

L'Executor dell'agente è responsabile di **trasmettere il contesto della chat dell'utente all'agente remoto**, che ne ha bisogno per comprendere l'attività da completare. In un server A2A, un agente usa il proprio modello linguistico di grandi dimensioni (LLM) per analizzare le richieste in arrivo ed eseguire attività usando i propri strumenti interni.

#### Artefatto

Quando un agente remoto ha completato l'attività richiesta, il risultato del suo lavoro viene creato come artefatto. Un artefatto **contiene il risultato del lavoro dell'agente**, una **descrizione di quanto è stato completato**, e il **contesto testuale** trasmesso tramite il protocollo. Dopo l'invio dell'artefatto, la connessione con l'agente remoto viene chiusa finché non serve di nuovo.

#### Coda degli eventi

Questo componente viene usato per **gestire gli aggiornamenti e trasmettere messaggi**. È particolarmente importante negli ambienti di produzione dei sistemi agentici, per evitare che la connessione tra gli agenti venga chiusa prima del completamento di un'attività, soprattutto quando il completamento può richiedere molto tempo.

### Vantaggi di A2A

• **Collaborazione potenziata**: Consente agli agenti di fornitori e piattaforme diversi di interagire, condividere il contesto e collaborare, agevolando un'automazione fluida tra sistemi che tradizionalmente non sono connessi.

• **Flessibilità nella scelta del modello**: Ogni agente A2A può decidere quale LLM usare per gestire le proprie richieste, consentendo di ottimizzare o perfezionare i modelli per ciascun agente, a differenza di una singola connessione LLM in alcuni scenari MCP.

• **Autenticazione integrata**: L'autenticazione è integrata direttamente nel protocollo A2A e fornisce un solido framework di sicurezza per le interazioni tra agenti.

### Esempio di A2A

![Diagramma di A2A](../../../translated_images/it/A2A-Diagram.8666928d648acc26.webp)

Approfondiamo lo scenario della prenotazione di un viaggio, ma questa volta usando A2A.

1. **Richiesta dell'utente a più agenti**: Un utente interagisce con un client A2A «Agente di viaggio»/ovvero un agente, magari dicendo: «Prenota un intero viaggio a Honolulu per la prossima settimana, includendo voli, hotel e auto a noleggio».

2. **Orchestrazione da parte dell'agente di viaggio**: L'agente di viaggio riceve questa richiesta complessa. Usa il proprio LLM per ragionare sull'attività e determinare che deve interagire con altri agenti specializzati.

3. **Comunicazione tra agenti**: L'agente di viaggio usa quindi il protocollo A2A per connettersi agli agenti a valle, come un «Agente della compagnia aerea», un «Agente dell'hotel» e un «Agente di autonoleggio», creati da aziende diverse.

4. **Esecuzione delle attività delegate**: L'agente di viaggio invia attività specifiche a questi agenti specializzati (ad es., «Trova voli per Honolulu», «Prenota un hotel», «Noleggia un'auto»). Ciascuno di questi agenti specializzati, che esegue i propri LLM e usa i propri strumenti (che potrebbero essere essi stessi server MCP), svolge la parte specifica della prenotazione che gli compete.

5. **Risposta riepilogativa**: Quando tutti gli agenti a valle hanno completato le rispettive attività, l'agente di viaggio riunisce i risultati (dettagli dei voli, conferma dell'hotel, prenotazione dell'auto a noleggio) e invia all'utente una risposta completa, in stile chat.

## Web in linguaggio naturale (NLWeb)

Da tempo i siti web sono il mezzo principale con cui gli utenti accedono alle informazioni e ai dati su Internet.

Esaminiamo i diversi componenti e i vantaggi di NLWeb, oltre a un esempio di funzionamento di NLWeb nella nostra applicazione di viaggio.

### Componenti di NLWeb

- **Applicazione NLWeb (Codice del servizio principale)**: Il sistema che elabora le domande in linguaggio naturale. Collega le diverse parti della piattaforma per generare risposte. Puoi considerarlo il **motore che alimenta le funzionalità in linguaggio naturale** di un sito web.

- **Protocollo NLWeb**: È un **insieme fondamentale di regole per l'interazione in linguaggio naturale** con un sito web. Restituisce le risposte in formato JSON (spesso usando Schema.org). Il suo scopo è creare una base semplice per il «Web IA», così come HTML ha reso possibile condividere documenti online.

- **Server MCP (Endpoint del Model Context Protocol)**: Ogni implementazione di NLWeb funge anche da **server MCP**. Ciò significa che può **condividere strumenti (come un metodo «ask») e dati** con altri sistemi IA. In pratica, questo rende i contenuti e le funzionalità del sito web utilizzabili dagli agenti IA, consentendo al sito di entrare a far parte del più ampio «ecosistema agentico».

- **Modelli di embedding**: Questi modelli vengono usati per **convertire i contenuti del sito web in rappresentazioni numeriche chiamate vettori** (embedding). Questi vettori codificano il significato in un formato che i computer possono confrontare e cercare. Sono archiviati in un database speciale e gli utenti possono scegliere quale modello di embedding usare.

- **Database vettoriale (Meccanismo di recupero)**: Questo database **archivia gli embedding dei contenuti del sito web**. Quando qualcuno pone una domanda, NLWeb consulta il database vettoriale per trovare rapidamente le informazioni più pertinenti. Fornisce un elenco rapido di possibili risposte, ordinate per somiglianza. NLWeb funziona con diversi sistemi di archiviazione vettoriale, come Qdrant, Snowflake, Milvus, Azure AI Search ed Elasticsearch.

### NLWeb: un esempio

![NLWeb](../../../translated_images/it/nlweb-diagram.c1e2390b310e5fe4.webp)

Consideriamo di nuovo il nostro sito web di prenotazione viaggi, questa volta basato su NLWeb.

1. **Acquisizione dei dati**: I cataloghi di prodotti già esistenti del sito web di viaggi (ad es., elenchi di voli, descrizioni di hotel, pacchetti turistici) sono formattati usando Schema.org o caricati tramite feed RSS. Gli strumenti di NLWeb acquisiscono questi dati strutturati, creano embedding e li archiviano in un database vettoriale locale o remoto.

2. **Query in linguaggio naturale (Utente)**: Un utente visita il sito web e, invece di navigare tra i menu, digita in un'interfaccia chat: «Trovami un hotel a Honolulu adatto alle famiglie, con piscina, per la prossima settimana».

3. **Elaborazione di NLWeb**: L'applicazione NLWeb riceve la query. La invia a un LLM per interpretarla e, contemporaneamente, cerca nel database vettoriale gli annunci pertinenti di hotel.

4. **Risultati accurati**: L'LLM aiuta a interpretare i risultati di ricerca del database, individuare le corrispondenze migliori in base ai criteri «adatto alle famiglie», «piscina» e «Honolulu» e poi formulare una risposta in linguaggio naturale. È importante che la risposta faccia riferimento a hotel realmente presenti nel catalogo del sito, evitando informazioni inventate.

5. **Interazione con gli agenti IA**: Poiché NLWeb funge da server MCP, anche un agente IA esterno per i viaggi potrebbe connettersi all'istanza NLWeb di questo sito web. L'agente IA potrebbe quindi usare il `ask` metodo MCP per interrogare direttamente il sito web: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. L'istanza NLWeb elaborerebbe la richiesta, usando il proprio database di informazioni sui ristoranti (se caricate), e restituirebbe una risposta JSON strutturata.

### Hai altre domande su MCP/A2A/o NLWeb?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle ore di ricevimento e ottenere risposte alle tue domande sugli agenti IA.

## Risorse

- [MCP per principianti](https://aka.ms/mcp-for-beginners)  
- [Strumenti MCP di Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrare a MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repository NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Lezione precedente

[Agenti IA in produzione](../10-ai-agents-production/README.md)

## Lezione successiva

[Progettazione del contesto per gli agenti IA](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->