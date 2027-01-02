# Ingegneria del contesto per agenti IA

[![Ingegneria del contesto](../../../translated_images/it/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Fai clic sull’immagine qui sopra per guardare il video di questa lezione)_

Comprendere la complessità dell’applicazione per cui stai creando un agente IA è importante per renderlo affidabile. Dobbiamo creare agenti IA che gestiscano le informazioni in modo efficace per soddisfare esigenze complesse, andando oltre il prompt engineering.

In questa lezione vedremo cos’è l’ingegneria del contesto e qual è il suo ruolo nella creazione di agenti IA.

## Introduzione

In questa lezione parleremo di:

• **Cos’è l’ingegneria del contesto** e perché è diversa dal prompt engineering.

• **Strategie per un’ingegneria del contesto efficace**, incluso come scrivere, selezionare, comprimere e isolare le informazioni.

• **Errori comuni nella gestione del contesto** che possono compromettere il tuo agente IA e come correggerli.

## Obiettivi di apprendimento

Al termine di questa lezione, saprai comprendere come:

• **Definire l’ingegneria del contesto** e distinguerla dal prompt engineering.

• **Individuare i componenti chiave del contesto** nelle applicazioni basate su modelli linguistici di grandi dimensioni (LLM) .

• **Applicare strategie per scrivere, selezionare, comprimere e isolare il contesto** per migliorare le prestazioni dell’agente.

• **Riconoscere gli errori comuni nella gestione del contesto** come avvelenamento, distrazione, confusione e conflitto, e applicare tecniche di mitigazione.

## Che cos’è l’ingegneria del contesto?

Per gli agenti IA, il contesto è ciò che guida la pianificazione delle azioni. L’ingegneria del contesto consiste nell’assicurarsi che l’agente IA disponga delle informazioni giuste per completare il passaggio successivo dell’attività. La finestra di contesto ha dimensioni limitate, quindi, in quanto sviluppatori di agenti, dobbiamo creare sistemi e processi per gestire l’aggiunta, la rimozione e la condensazione delle informazioni al suo interno.

### Prompt engineering e ingegneria del contesto

Il prompt engineering si concentra su un singolo insieme statico di istruzioni per guidare efficacemente gli agenti IA con una serie di regole. L’ingegneria del contesto consiste nel gestire un insieme dinamico di informazioni, incluso il prompt iniziale, per assicurarsi che l’agente IA abbia ciò che gli serve nel tempo. L’idea centrale dell’ingegneria del contesto è rendere questo processo ripetibile e affidabile.

### Tipi di contesto

[![Tipi di contesto](../../../translated_images/it/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

È importante ricordare che il contesto non è una cosa sola. Le informazioni di cui l’agente IA ha bisogno possono provenire da diverse fonti, e spetta a noi assicurarci che possa accedervi:

I tipi di contesto che un agente IA potrebbe dover gestire includono:

• **Istruzioni:** Sono come le «regole» dell’agente: prompt, messaggi di sistema, esempi few-shot (che mostrano all’IA come svolgere un’attività), e descrizioni degli strumenti che può usare. È qui che il focus del prompt engineering si combina con l’ingegneria del contesto.

• **Conoscenze:** Comprendono fatti, informazioni recuperate da database o ricordi a lungo termine accumulati dall’agente. Ciò include l’integrazione di un sistema di generazione aumentata dal recupero (RAG) se l’agente deve accedere a diversi archivi di conoscenze e database.

• **Strumenti:** Sono le definizioni di funzioni esterne, API e server MCP che l’agente può richiamare, insieme ai riscontri (dei risultati) ottenuti usandoli.

• **Cronologia della conversazione:** Il dialogo in corso con un utente. Col tempo, queste conversazioni diventano più lunghe e complesse e occupano quindi spazio nella finestra di contesto.

• **Preferenze dell’utente:** Informazioni apprese nel tempo sulle preferenze e avversioni dell’utente. Possono essere memorizzate e consultate per aiutarlo a prendere decisioni importanti.

## Strategie per un’ingegneria del contesto efficace

### Strategie di pianificazione

[![Buone pratiche di ingegneria del contesto](../../../translated_images/it/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Una buona ingegneria del contesto inizia con una buona pianificazione. Ecco un approccio che ti aiuterà a iniziare a pensare a come applicare il concetto di ingegneria del contesto:

1. **Definisci risultati chiari** - I risultati delle attività assegnate agli agenti IA devono essere definiti chiaramente. Rispondi alla domanda: «Come sarà il mondo una volta che l’agente IA avrà completato la sua attività?». In altre parole, quale cambiamento, informazione o risposta dovrebbe ottenere l’utente dopo aver interagito con l’agente IA?
2. **Mappa il contesto** - Dopo aver definito i risultati dell’agente IA, devi rispondere alla domanda: «Di quali informazioni ha bisogno l’agente IA per completare questa attività?». In questo modo puoi iniziare a mappare dove si trovano tali informazioni.
3. **Crea pipeline di contesto** - Ora che sai dove si trovano le informazioni, devi rispondere alla domanda: «Come le otterrà l’agente?». È possibile farlo in vari modi, tra cui RAG, l’uso di server MCP e altri strumenti.

### Strategie pratiche

La pianificazione è importante, ma quando le informazioni iniziano a confluire nella finestra di contesto dell’agente, servono strategie pratiche per gestirle:

#### Gestione del contesto

Anche se alcune informazioni vengono aggiunte automaticamente alla finestra di contesto, l’ingegneria del contesto richiede un approccio più attivo alla loro gestione, che può basarsi su alcune strategie:

 1. **Blocco appunti dell’agente**
 Consente a un agente IA di annotare le informazioni rilevanti sulle attività in corso e sulle interazioni con l’utente durante una singola sessione. Le note dovrebbero essere conservate fuori dalla finestra di contesto, in un file o in un oggetto di runtime che l’agente possa recuperare in seguito, se necessario, durante la sessione.

 2. **Memorie**
 I blocchi appunti sono utili per gestire le informazioni al di fuori della finestra di contesto di una singola sessione. Le memorie consentono agli agenti di archiviare e recuperare informazioni pertinenti tra più sessioni. Possono includere riepiloghi, preferenze dell’utente e riscontri utili per miglioramenti futuri.

 3. **Compressione del contesto**
  Quando la finestra di contesto si espande e si avvicina al limite, si possono usare tecniche come la sintesi e il taglio. Ciò significa conservare solo le informazioni più pertinenti oppure rimuovere i messaggi meno recenti.
  
 4. **Sistemi multi-agente**
  Sviluppare un sistema multi-agente è una forma di ingegneria del contesto, perché ogni agente ha una propria finestra di contesto. Pianificare come condividere e passare il contesto da un agente all’altro è un altro aspetto da considerare quando si creano questi sistemi.
  
 5. **Ambienti sandbox**
  Se un agente deve eseguire del codice o elaborare grandi quantità di informazioni contenute in un documento, l’elaborazione dei risultati può richiedere molti token. Invece di conservare tutto nella finestra di contesto, l’agente può usare un ambiente sandbox per eseguire il codice e leggere solo i risultati e le altre informazioni pertinenti.
  
 6. **Oggetti di stato di runtime**
   Si creano contenitori di informazioni per gestire le situazioni in cui l’agente deve accedere a dati specifici. Per un’attività complessa, questo consente all’agente di archiviare passo dopo passo i risultati di ogni sottoattività, mantenendo il contesto collegato soltanto a quella specifica sottoattività.

#### Ispezione del contesto

Dopo aver applicato una di queste strategie, è utile controllare cosa ha effettivamente ricevuto la chiamata successiva al modello. Una domanda utile per il debug è:

> L’agente ha caricato troppo contesto, un contesto sbagliato o non ha incluso il contesto necessario?

Non è necessario registrare i prompt grezzi, gli output degli strumenti o il contenuto delle memorie per rispondere a questa domanda. In produzione, è preferibile usare piccoli record di ispezione del contesto che riportino conteggi, ID, hash ed etichette delle policy:

- **Selezione:** Tieni traccia di quanti blocchi, strumenti o ricordi candidati sono stati presi in considerazione, quanti sono stati selezionati e quale regola o punteggio ha causato l’esclusione degli altri.
- **Compressione:** Registra l’intervallo di origine o l’ID di tracciamento, l’ID del riepilogo, il numero stimato di token prima e dopo la compressione e se il contenuto grezzo è stato escluso dalla chiamata successiva.
- **Isolamento:** Indica quale sottoattività è stata eseguita da un agente, una sessione o una sandbox separati, quale riepilogo circoscritto è stato restituito e se l’output voluminoso dello strumento è rimasto fuori dal contesto dell’agente principale.
- **Memoria e RAG:** Memorizza gli ID dei documenti recuperati, gli ID delle memorie, i punteggi, gli ID selezionati e lo stato di oscuramento, invece del testo completo recuperato.
- **Sicurezza e privacy:** Preferisci hash, ID, fasce di token ed etichette delle policy al testo sensibile dei prompt, agli argomenti degli strumenti, ai risultati degli strumenti o ai contenuti delle memorie degli utenti.

L’obiettivo non è conservare più contesto. È lasciare prove sufficienti affinché uno sviluppatore possa capire quale strategia di contesto è stata applicata e se ha modificato la chiamata successiva al modello nel modo previsto.

### Esempio di ingegneria del contesto

Supponiamo di volere che un agente IA **"mi prenoti un viaggio a Parigi."**

• Un semplice agente che usa solo il prompt engineering potrebbe limitarsi a rispondere: **"Va bene, quando vorresti andare a Parigi?**". Ha elaborato solo la tua domanda diretta nel momento in cui l’hai posta.

• Un agente che usa le strategie di ingegneria del contesto illustrate farebbe molto di più. Prima ancora di rispondere, il suo sistema potrebbe:

  ◦ **Controllare il tuo calendario** per trovare date disponibili (recuperando dati in tempo reale).

 ◦ **Richiamare le tue preferenze di viaggio passate** (dalla memoria a lungo termine) come la compagnia aerea che preferisci, il tuo budget o la tua preferenza per i voli diretti.

 ◦ **Individuare gli strumenti disponibili** per prenotare voli e hotel.

- A quel punto, un esempio di risposta potrebbe essere: «Ciao [Your Name]! vedo che sei libero la prima settimana di ottobre. Vuoi che cerchi voli diretti per Parigi [Preferred Airline] entro il tuo budget abituale di [Budget]?». Questa risposta più ricca e consapevole del contesto dimostra la potenza dell’ingegneria del contesto.

## Errori comuni nella gestione del contesto

### Avvelenamento del contesto

**Che cos’è:** Quando un’allucinazione (informazione falsa generata dall’LLM) o un errore entra nel contesto e viene richiamato ripetutamente, inducendo l’agente a perseguire obiettivi impossibili o a sviluppare strategie senza senso.

**Cosa fare:** Implementa **la convalida del contesto** e la **messa in quarantena**. Convalida le informazioni prima di aggiungerle alla memoria a lungo termine. Se rilevi un possibile avvelenamento, avvia nuovi thread di contesto per impedire che le informazioni errate si diffondano.

**Esempio di prenotazione di un viaggio:** Il tuo agente allucina un **volo diretto da un piccolo aeroporto locale a una città internazionale lontana** che in realtà non offre voli internazionali. Questo dettaglio inesistente viene salvato nel contesto. In seguito, quando chiedi all’agente di prenotare, continua a cercare biglietti per questa tratta impossibile, causando errori ripetuti.

**Soluzione:** Implementa un passaggio che **verifichi l’esistenza del volo e la rotta tramite un’API in tempo reale** _prima di_ aggiungere il dettaglio del volo al contesto operativo dell’agente. Se la convalida fallisce, l’informazione errata viene «messa in quarantena» e non viene più utilizzata.

### Distrazione del contesto

**Che cos’è:** Quando il contesto diventa così ampio che il modello si concentra troppo sulla cronologia accumulata invece di usare ciò che ha appreso durante l’addestramento, dando luogo ad azioni ripetitive o poco utili. I modelli possono iniziare a commettere errori anche prima che la finestra di contesto sia piena.

**Cosa fare:** Usa **la sintesi del contesto**. Comprimi periodicamente le informazioni accumulate in riepiloghi più brevi, conservando i dettagli importanti e rimuovendo la cronologia ridondante. Questo aiuta a «ripristinare» la concentrazione.

**Esempio di prenotazione di un viaggio:** Da molto tempo parli di varie destinazioni di viaggio da sogno, raccontando nei dettagli il tuo viaggio con lo zaino in spalla di due anni fa. Quando finalmente chiedi di **"trovami un volo economico per** **il mese prossimo****,"** l’agente si perde nei vecchi dettagli irrilevanti e continua a chiederti dell’attrezzatura da campeggio o dei tuoi itinerari passati, trascurando la richiesta attuale.

**Soluzione:** Dopo un certo numero di turni o quando il contesto diventa troppo ampio, l’agente dovrebbe **riassumere le parti più recenti e pertinenti della conversazione** — concentrandosi sulle date e sulla destinazione del viaggio attuale — e usare quel riepilogo condensato per la chiamata successiva all’LLM, scartando la cronologia meno pertinente.

### Confusione del contesto

**Che cos’è:** Quando un contesto non necessario, spesso sotto forma di un numero eccessivo di strumenti disponibili, induce il modello a generare risposte inadeguate o a richiamare strumenti irrilevanti. I modelli più piccoli sono particolarmente soggetti a questo problema.

**Cosa fare:** Implementa **la gestione degli strumenti disponibili** usando tecniche RAG. Memorizza le descrizioni degli strumenti in un database vettoriale e seleziona _solo_ gli strumenti più pertinenti per ogni attività specifica. Le ricerche dimostrano che è meglio limitare la selezione degli strumenti a meno di 30.

**Esempio di prenotazione di un viaggio:** Il tuo agente ha accesso a decine di strumenti: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, ecc. Tu chiedi: **"Qual è il modo migliore per spostarsi a Parigi?"** A causa dell’enorme numero di strumenti, l’agente si confonde e prova a richiamare `book_flight` _all’interno di_ Parigi, oppure `rent_car` anche se preferisci i trasporti pubblici, perché le descrizioni degli strumenti potrebbero sovrapporsi o l’agente potrebbe semplicemente non riuscire a individuare quello più adatto.

**Soluzione:** Usa **RAG sulle descrizioni degli strumenti**. Quando chiedi come spostarti a Parigi, il sistema recupera dinamicamente _solo_ gli strumenti più pertinenti, come `rent_car` oppure `public_transport_info` in base alla tua richiesta, presentando all’LLM un insieme mirato di strumenti.

### Conflitto nel contesto

**Che cos’è:** Quando nel contesto sono presenti informazioni contraddittorie, causando ragionamenti incoerenti o risposte finali inadeguate. Succede spesso quando le informazioni arrivano in più fasi e nel contesto rimangono supposizioni iniziali errate.

**Cosa fare:** Usa **la potatura del contesto** e lo **spostamento all’esterno**. La potatura consiste nel rimuovere le informazioni obsolete o contraddittorie man mano che arrivano nuovi dettagli. Lo spostamento all’esterno offre al modello uno spazio di lavoro separato, come un «blocco appunti», per elaborare le informazioni senza ingombrare il contesto principale.

**Esempio di prenotazione di viaggio:** Inizialmente dici al tuo agente, **"Vorrei volare in classe economica."** Più avanti nella conversazione, cambi idea e dici, **"In realtà, per questo viaggio, scegliamo la classe business."** Se entrambe le istruzioni rimangono nel contesto, l'agente potrebbe ricevere risultati di ricerca contrastanti o confondersi su quale preferenza debba avere la priorità.

**Soluzione:** Implementa **la riduzione del contesto**. Quando una nuova istruzione contraddice una precedente, quella più vecchia viene rimossa o esplicitamente sovrascritta nel contesto. In alternativa, l'agente può usare un **taccuino di lavoro** per conciliare le preferenze contrastanti prima di decidere, assicurandosi che solo l'istruzione finale e coerente guidi le sue azioni.

## Hai altre domande sull'ingegneria del contesto?

Unisciti a [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle sessioni di ricevimento e ricevere risposte alle tue domande sugli agenti IA.
## Lezione precedente

[Protocolli per agenti](../11-agentic-protocols/README.md)

## Lezione successiva

[Memoria per agenti IA](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->