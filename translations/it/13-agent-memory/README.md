# Memoria per gli agenti IA 
[![Memoria degli agenti](../../../translated_images/it/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Quando si parla dei vantaggi esclusivi della creazione di agenti IA, si discutono principalmente due aspetti: la capacità di chiamare strumenti per completare attività e quella di migliorare nel tempo. La memoria è alla base della creazione di agenti capaci di migliorare autonomamente e offrire esperienze migliori ai nostri utenti.

In questa lezione vedremo cos'è la memoria per gli agenti IA, come gestirla e come utilizzarla a vantaggio delle nostre applicazioni.

## Introduzione

In questa lezione vedremo:

• **Comprendere la memoria degli agenti IA**: Cos'è la memoria e perché è essenziale per gli agenti.

• **Implementare e archiviare la memoria**: Metodi pratici per aggiungere funzionalità di memoria agli agenti IA, con particolare attenzione alla memoria a breve e a lungo termine.

• **Rendere gli agenti IA capaci di migliorarsi autonomamente**: In che modo la memoria consente agli agenti di apprendere dalle interazioni passate e migliorare nel tempo.

## Implementazioni disponibili

Questa lezione include due tutorial completi in formato notebook:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Implementa la memoria usando Mem0 e Azure AI Search con Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Implementa una memoria strutturata usando Cognee, creando automaticamente un grafo della conoscenza basato su embedding, visualizzando il grafo e recuperando informazioni in modo intelligente

## Obiettivi di apprendimento

Al termine di questa lezione saprai:

• **Distinguere i diversi tipi di memoria degli agenti IA**, incluse la memoria di lavoro, a breve e a lungo termine, nonché forme specializzate come la memoria della persona e quella episodica.

• **Implementare e gestire la memoria a breve e a lungo termine per gli agenti IA** usando Microsoft Agent Framework, con strumenti come Mem0, Cognee e Whiteboard memory e l'integrazione con Azure AI Search.

• **Comprendere i principi alla base degli agenti IA capaci di migliorarsi autonomamente** e il modo in cui solidi sistemi di gestione della memoria contribuiscono all'apprendimento e all'adattamento continui.

## Comprendere la memoria degli agenti IA

In sostanza, **la memoria degli agenti IA si riferisce ai meccanismi che consentono loro di conservare e richiamare informazioni**. Queste informazioni possono riguardare dettagli specifici di una conversazione, preferenze dell'utente, azioni passate o persino schemi appresi.

Senza memoria, le applicazioni IA sono spesso prive di stato, il che significa che ogni interazione ricomincia da zero. Ne deriva un'esperienza utente ripetitiva e frustrante, in cui l'agente «dimentica» il contesto o le preferenze precedenti.

### Perché la memoria è importante?

l'intelligenza di un agente è strettamente legata alla sua capacità di richiamare e utilizzare informazioni passate. La memoria consente agli agenti di essere:

• **Riflessivi**: Imparare dalle azioni e dai risultati passati.

• **Interattivi**: Mantenere il contesto nel corso di una conversazione.

• **Proattivi e reattivi**: Anticipare le esigenze o rispondere in modo appropriato sulla base dei dati storici.

• **Autonomi**: Operare con maggiore indipendenza attingendo alle conoscenze archiviate.

L'obiettivo dell'implementazione della memoria è rendere gli agenti più **affidabili e capaci**.

### Tipi di memoria

#### Memoria di lavoro

Immaginala come un foglio di brutta copia che un agente usa durante una singola attività o un processo di ragionamento in corso. Contiene le informazioni immediate necessarie per calcolare il passaggio successivo.

Per gli agenti IA, la memoria di lavoro spesso raccoglie le informazioni più rilevanti di una conversazione, anche quando la cronologia completa della chat è lunga o troncata. Si concentra sull'estrazione degli elementi chiave, come requisiti, proposte, decisioni e azioni.

**Esempio di memoria di lavoro**

In un agente per la prenotazione di viaggi, la memoria di lavoro potrebbe raccogliere la richiesta attuale dell'utente, ad esempio «Vorrei prenotare un viaggio a Parigi». Questo requisito specifico viene mantenuto nel contesto immediato dell'agente per guidare l'interazione in corso.

#### Memoria a breve termine

Questo tipo di memoria conserva le informazioni per la durata di una singola conversazione o sessione. Costituisce il contesto della chat corrente e permette all'agente di fare riferimento ai turni precedenti del dialogo.

Negli esempi di [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) dell'SDK Python, questo corrisponde a `AgentSession`creata con `agent.create_session()`. La sessione è la memoria a breve termine integrata nel framework: mantiene disponibile il contesto della conversazione finché si riutilizza la stessa sessione, ma tale contesto non viene salvato quando la sessione termina o l'applicazione si riavvia. Per i fatti e le preferenze che devono essere conservati tra una sessione e l'altra, usa la memoria a lungo termine, in genere tramite un database, un indice vettoriale o un altro archivio persistente.

**Esempio di memoria a breve termine**

Se un utente chiede «Quanto costerebbe un volo per Parigi?» e poi aggiunge «E l'alloggio lì?», la memoria a breve termine consente all'agente di capire che «lì» si riferisce a «Parigi» all'interno della stessa conversazione.

#### Memoria a lungo termine

Sono informazioni che persistono tra più conversazioni o sessioni. Consentono agli agenti di ricordare le preferenze dell'utente, le interazioni passate o conoscenze generali per periodi prolungati. Questo è importante per la personalizzazione.

**Esempio di memoria a lungo termine**

Una memoria a lungo termine potrebbe conservare il fatto che «Ben ama lo sci e le attività all'aria aperta, gli piace bere caffè con vista sulle montagne e vuole evitare le piste da sci per esperti a causa di un infortunio passato». Queste informazioni, apprese dalle interazioni precedenti, influenzano i consigli nelle future sessioni di pianificazione dei viaggi, rendendoli altamente personalizzati.

#### Memoria della persona

Questo tipo di memoria specializzato aiuta un agente a sviluppare una «personalità» o una «persona» coerente. Permette all'agente di ricordare dettagli su di sé o sul ruolo che gli è stato assegnato, rendendo le interazioni più fluide e mirate.

**Esempio di memoria della persona**
Se l'agente di viaggio è progettato per essere un «esperto nella pianificazione di viaggi sulla neve», la memoria della persona può rafforzare questo ruolo e orientare le risposte verso il tono e le conoscenze di un esperto.

#### Flusso di lavoro/Memoria episodica

Questa memoria registra la sequenza di passaggi che un agente compie durante un'attività complessa, inclusi successi e insuccessi. È come ricordare specifici «episodi» o esperienze passate per imparare da essi.

**Esempio di memoria episodica**

Se l'agente ha provato a prenotare un determinato volo ma non ci è riuscito perché non era disponibile, la memoria episodica può registrare l'insuccesso, consentendo all'agente di provare voli alternativi o di informare l'utente del problema in modo più consapevole al tentativo successivo.

#### Memoria delle entità

Consiste nell'estrarre e ricordare entità specifiche, (come persone, luoghi o cose,) ed eventi dalle conversazioni. Permette all'agente di costruire una comprensione strutturata degli elementi chiave discussi.

**Esempio di memoria delle entità**

Da una conversazione su un viaggio passato, l'agente potrebbe estrarre «Parigi», «Torre Eiffel» e «cena al ristorante Le Chat Noir» come entità. In un'interazione futura, potrebbe ricordare «Le Chat Noir» e proporre di effettuare una nuova prenotazione.

#### RAG strutturato (generazione aumentata dal recupero)

Sebbene la RAG sia una tecnica più ampia, la «RAG strutturata» è considerata una potente tecnologia di memoria. Estrae informazioni dense e strutturate da varie fonti, (come conversazioni, email e immagini,) e le usa per migliorare la precisione, il richiamo e la velocità delle risposte. A differenza della RAG classica, che si basa esclusivamente sulla similarità semantica, la RAG strutturata opera sulla struttura intrinseca delle informazioni.

**Esempio di RAG strutturata**

Invece di limitarsi a trovare parole chiave corrispondenti, la RAG strutturata potrebbe analizzare i dettagli di un volo (come destinazione, data, ora e compagnia aerea,) estratti da un'email e archiviarli in modo strutturato. Ciò consente interrogazioni precise come «Quale volo per Parigi ho prenotato martedì?».

## Implementare e archiviare la memoria

L'implementazione della memoria per gli agenti IA prevede un processo sistematico di **gestione della memoria,**, che comprende la generazione, l'archiviazione, il recupero, l'integrazione, l'aggiornamento e persino l'«oblio» (o l'eliminazione) delle informazioni. Il recupero è un aspetto particolarmente importante.

### Strumenti di memoria specializzati

#### Mem0

Un modo per archiviare e gestire la memoria degli agenti è usare strumenti specializzati come Mem0. Mem0 funge da livello di memoria persistente, consentendo agli agenti di richiamare interazioni pertinenti, archiviare preferenze dell'utente e contesto fattuale e imparare dai successi e dagli insuccessi nel tempo. L'idea è trasformare gli agenti senza stato in agenti con stato.

Funziona attraverso una **pipeline di memoria in due fasi: estrazione e aggiornamento**. Per prima cosa, i messaggi aggiunti al thread di un agente vengono inviati al servizio Mem0, che usa un modello linguistico di grandi dimensioni (LLM) per riassumere la cronologia della conversazione ed estrarre nuove memorie. Successivamente, una fase di aggiornamento guidata da un LLM stabilisce se aggiungere, modificare o eliminare queste memorie e le archivia in un archivio dati ibrido che può includere database vettoriali, a grafo e chiave-valore. Il sistema supporta inoltre vari tipi di memoria e può integrare una memoria a grafo per gestire le relazioni tra le entità.

#### Cognee

Un altro approccio efficace consiste nell'usare **Cognee,**, una memoria semantica open source per gli agenti IA che trasforma dati strutturati e non strutturati in grafi della conoscenza interrogabili, basati su embedding. Cognee offre un' **architettura a doppio archivio,** che combina la ricerca per similarità vettoriale con le relazioni del grafo, consentendo agli agenti di comprendere non solo quali informazioni sono simili, ma anche come i concetti sono correlati tra loro.

Eccelle nel **recupero ibrido,** che combina similarità vettoriale, struttura del grafo e ragionamento LLM, dalla ricerca di frammenti grezzi alle risposte a domande basate sul grafo. Il sistema mantiene una **memoria dinamica** che si evolve e si arricchisce, pur rimanendo interrogabile come un unico grafo connesso, e supporta sia il contesto di sessione a breve termine sia la memoria persistente a lungo termine.

Il tutorial in formato notebook su Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) mostra come creare questo livello di memoria unificato, con esempi pratici di acquisizione di diverse fonti di dati, visualizzazione del grafo della conoscenza e interrogazione con varie strategie di ricerca adattate alle esigenze specifiche degli agenti.

### Archiviare la memoria con RAG

Oltre agli strumenti di memoria specializzati come Mem0, puoi utilizzare servizi di ricerca efficaci come **Azure AI Search come backend per archiviare e recuperare memorie,**, in particolare per la RAG strutturata.

Questo ti consente di basare le risposte dell'agente sui tuoi dati, garantendo risposte più pertinenti e accurate. Azure AI Search può essere usato per archiviare memorie di viaggio specifiche degli utenti, cataloghi di prodotti o qualsiasi altra conoscenza specifica del dominio.

Azure AI Search supporta funzionalità come la **RAG strutturata,**, che è particolarmente efficace nell'estrarre e recuperare informazioni dense e strutturate da grandi insiemi di dati, come cronologie di conversazioni, email o persino immagini. Rispetto ai tradizionali approcci basati sulla suddivisione del testo in frammenti e sugli embedding, offre una «precisione e un richiamo sovrumani».

## Rendere gli agenti IA capaci di migliorarsi autonomamente

Un approccio comune per gli agenti capaci di migliorarsi autonomamente consiste nell'introdurre un **"agente della conoscenza."**. Questo agente separato osserva la conversazione principale tra l'utente e l'agente primario. Il suo ruolo è:

1. **Individuare informazioni preziose**: Stabilire se una parte della conversazione merita di essere salvata come conoscenza generale o come preferenza specifica dell'utente.

2. **Estrarre e riassumere**: Distillare dalla conversazione l'apprendimento o la preferenza essenziale.

3. **Archiviare in una base di conoscenza**: Salvare le informazioni estratte, spesso in un database vettoriale, affinché possano essere recuperate in seguito.

4. **Arricchire le query future**: Quando l'utente invia una nuova query, l'agente della conoscenza recupera le informazioni pertinenti archiviate e le aggiunge al prompt dell'utente, fornendo un contesto fondamentale all'agente primario (in modo simile alla RAG).

### Ottimizzazioni della memoria

• **Gestione della latenza**: Per evitare di rallentare le interazioni con gli utenti, inizialmente si può usare un modello più economico e veloce per verificare rapidamente se un'informazione merita di essere archiviata o recuperata, ricorrendo all'estrazione più complessa/o al recupero solo quando necessario.

• **Manutenzione della base di conoscenza**: Quando la base di conoscenza cresce, le informazioni usate meno di frequente possono essere spostate in un «archivio a freddo» per contenere i costi.

## Altre domande sulla memoria degli agenti?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per conoscere altri studenti, partecipare alle sessioni di ricevimento e ricevere risposte alle tue domande sugli agenti IA.
## Lezione precedente

[Ingegneria del contesto per gli agenti IA](../12-context-engineering/README.md)

## Lezione successiva

[Esplorare Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->