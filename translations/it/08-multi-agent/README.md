[![Progettazione multi-agente](../../../translated_images/it/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Fai clic sull’immagine qui sopra per guardare il video di questa lezione)_

# Modelli di progettazione multi-agente

Non appena inizi a lavorare a un progetto che coinvolge più agenti, dovrai prendere in considerazione il modello di progettazione multi-agente. Tuttavia, potrebbe non essere subito chiaro quando passare a più agenti e quali siano i vantaggi.

## Introduzione

Il [notebook multi-agente](./code_samples/08-python-agent-framework.ipynb) utilizza una distribuzione Foundry per tutti gli agenti. Completa la [configurazione del corso](../00-course-setup/README.md#verify-your-setup); per questo notebook non è necessaria una connessione a Bing.

In questa lezione cercheremo di rispondere alle seguenti domande:

- In quali scenari è opportuno usare più agenti?
- Quali sono i vantaggi dell’uso di più agenti rispetto a un unico agente che svolge più attività?
- Quali sono i componenti fondamentali per implementare il modello di progettazione multi-agente?
- Come possiamo tenere traccia delle interazioni tra i diversi agenti?

## Obiettivi di apprendimento

Al termine di questa lezione, dovresti essere in grado di:

- Individuare gli scenari in cui è opportuno usare più agenti
- Riconoscere i vantaggi dell’uso di più agenti rispetto a un singolo agente.
- Comprendere i componenti fondamentali per implementare il modello di progettazione multi-agente.

Qual è il quadro generale?

*I sistemi multi-agente sono un modello di progettazione che consente a più agenti di collaborare per raggiungere un obiettivo comune*.

Questo modello è ampiamente utilizzato in diversi ambiti, tra cui la robotica, i sistemi autonomi e il calcolo distribuito.

## Scenari in cui è opportuno usare più agenti

In quali scenari è opportuno usare più agenti? La risposta è che sono molti gli scenari in cui l’impiego di più agenti è vantaggioso, soprattutto nei casi seguenti:

- **Carichi di lavoro elevati**: I carichi di lavoro elevati possono essere suddivisi in attività più piccole e assegnati ad agenti diversi, consentendo l’elaborazione parallela e un completamento più rapido. Un esempio è l’elaborazione di una grande quantità di dati.
- **Attività complesse**: Le attività complesse, come i carichi di lavoro elevati, possono essere suddivise in sottoattività più piccole e assegnate ad agenti diversi, ciascuno specializzato in un aspetto specifico dell’attività. Un buon esempio sono i veicoli autonomi, in cui agenti diversi gestiscono la navigazione, il rilevamento degli ostacoli e la comunicazione con altri veicoli.
- **Competenze diversificate**: Agenti diversi possono avere competenze diversificate, che consentono loro di gestire i vari aspetti di un’attività in modo più efficace rispetto a un singolo agente. Un buon esempio è il settore sanitario, in cui gli agenti possono gestire la diagnostica, i piani terapeutici e il monitoraggio dei pazienti.

## Vantaggi dell’uso di più agenti rispetto a un singolo agente

Un sistema con un singolo agente può funzionare bene per le attività semplici, ma per quelle più complesse l’uso di più agenti offre diversi vantaggi:

- **Specializzazione**: Ogni agente può essere specializzato in un’attività specifica. Se un singolo agente non è specializzato, può essere in grado di fare tutto, ma potrebbe confondersi su cosa fare di fronte a un’attività complessa. Ad esempio, potrebbe finire per svolgere un’attività per la quale non è il più adatto.
- **Scalabilità**: È più facile ampliare i sistemi aggiungendo altri agenti, anziché sovraccaricare un singolo agente.
- **Tolleranza ai guasti**: Se un agente si guasta, gli altri possono continuare a funzionare, garantendo l’affidabilità del sistema.

Facciamo un esempio: prenotiamo un viaggio per un utente. Un sistema con un singolo agente dovrebbe gestire ogni aspetto del processo di prenotazione, dalla ricerca dei voli alla prenotazione degli hotel e delle auto a noleggio. Per farlo, l’agente dovrebbe disporre di strumenti per gestire tutte queste attività. Ne potrebbe derivare un sistema complesso e monolitico, difficile da gestire e scalare. Un sistema multi-agente, invece, potrebbe avere agenti diversi specializzati nella ricerca dei voli e nella prenotazione degli hotel e delle auto a noleggio. Il sistema sarebbe così più modulare, facile da gestire e scalabile.

Facciamo un confronto: un’agenzia di viaggi a conduzione familiare e una gestita come una catena in franchising. Nell’agenzia a conduzione familiare, un singolo agente gestirebbe ogni aspetto del processo di prenotazione del viaggio, mentre nella catena in franchising agenti diversi si occuperebbero dei vari aspetti.

## Componenti fondamentali per implementare il modello di progettazione multi-agente

Prima di poter implementare il modello di progettazione multi-agente, è necessario comprenderne i componenti fondamentali.

Rendiamo il concetto più concreto riprendendo l’esempio della prenotazione di un viaggio per un utente. In questo caso, i componenti fondamentali includerebbero:

- **Comunicazione tra agenti**: Gli agenti che cercano voli e prenotano hotel e auto a noleggio devono comunicare e condividere informazioni sulle preferenze e sui vincoli dell’utente. È necessario decidere quali protocolli e metodi usare per questa comunicazione. In concreto, l’agente che cerca i voli deve comunicare con quello che prenota gli hotel per assicurarsi che l’hotel venga prenotato per le stesse date del volo. Ciò significa che gli agenti devono condividere le informazioni sulle date del viaggio dell’utente, quindi è necessario decidere *quali agenti condividono le informazioni e in che modo*.
- **Meccanismi di coordinamento**: Gli agenti devono coordinare le proprie azioni per assicurarsi che vengano rispettate le preferenze e i vincoli dell’utente. Una preferenza dell’utente potrebbe essere quella di soggiornare in un hotel vicino all’aeroporto, mentre un vincolo potrebbe essere che le auto a noleggio siano disponibili solo in aeroporto. Ciò significa che l’agente che prenota gli hotel deve coordinarsi con quello che prenota le auto a noleggio per rispettare le preferenze e i vincoli dell’utente. È quindi necessario decidere *in che modo gli agenti coordinano le proprie azioni*.
- **Architettura degli agenti**: Gli agenti devono avere una struttura interna che consenta loro di prendere decisioni e imparare dalle interazioni con l’utente. Ciò significa che l’agente che cerca i voli deve avere una struttura interna che gli permetta di decidere quali voli consigliare all’utente. È quindi necessario decidere *in che modo gli agenti prendono decisioni e imparano dalle interazioni con l’utente*. Un esempio di apprendimento e miglioramento di un agente è l’uso, da parte dell’agente che cerca i voli, di un modello di machine learning per consigliare all’utente dei voli in base alle sue preferenze passate.
- **Visibilità sulle interazioni tra agenti**: È necessario poter vedere come interagiscono i diversi agenti. A tal fine, servono strumenti e tecniche per monitorare le attività e le interazioni degli agenti. Si possono usare strumenti di registrazione e monitoraggio, strumenti di visualizzazione e metriche delle prestazioni.
- **Modelli multi-agente**: Esistono diversi modelli per implementare sistemi multi-agente, come le architetture centralizzate, decentralizzate e ibride. È necessario scegliere il modello più adatto al proprio caso d’uso.
- **Intervento umano**: Nella maggior parte dei casi, è previsto l’intervento umano e occorre indicare agli agenti quando richiederlo. Ad esempio, un utente potrebbe chiedere un hotel o un volo specifico che gli agenti non hanno consigliato, oppure chiedere una conferma prima di prenotare un volo o un hotel.

## Visibilità sulle interazioni tra agenti

È importante poter vedere come interagiscono i diversi agenti. Questa visibilità è essenziale per eseguire il debug, ottimizzare il sistema e garantirne l’efficacia complessiva. A tal fine, servono strumenti e tecniche per monitorare le attività e le interazioni degli agenti. Si possono usare strumenti di registrazione e monitoraggio, strumenti di visualizzazione e metriche delle prestazioni.

Ad esempio, per la prenotazione di un viaggio, potresti avere un dashboard che mostra lo stato di ciascun agente, le preferenze e i vincoli dell’utente e le interazioni tra gli agenti. Il dashboard potrebbe mostrare le date del viaggio dell’utente, i voli consigliati dall’agente addetto ai voli, gli hotel consigliati dall’agente addetto agli hotel e le auto a noleggio consigliate dall’agente addetto al noleggio. In questo modo, avresti una visione chiara delle interazioni tra gli agenti e sapresti se le preferenze e i vincoli dell’utente vengono rispettati.

Esaminiamo più nel dettaglio ciascuno di questi aspetti.

- **Strumenti di registrazione e monitoraggio**: È opportuno registrare ogni azione eseguita da un agente. Una voce di registro potrebbe contenere informazioni sull’agente che ha eseguito l’azione, sull’azione compiuta, sull’ora in cui è stata eseguita e sul suo esito. Queste informazioni possono poi essere utilizzate per il debug, l’ottimizzazione e altro ancora.

- **Strumenti di visualizzazione**: Gli strumenti di visualizzazione possono aiutarti a comprendere in modo più intuitivo le interazioni tra gli agenti. Ad esempio, potresti avere un grafico che mostra il flusso di informazioni tra gli agenti. Questo potrebbe aiutarti a individuare colli di bottiglia, inefficienze e altri problemi nel sistema.

- **Metriche delle prestazioni**: Le metriche delle prestazioni possono aiutarti a monitorare l’efficacia del sistema multi-agente. Ad esempio, potresti misurare il tempo necessario per completare un’attività, il numero di attività completate per unità di tempo e la precisione dei consigli forniti dagli agenti. Queste informazioni possono aiutarti a individuare le aree da migliorare e a ottimizzare il sistema.

## Modelli multi-agente

Esaminiamo alcuni modelli concreti che possiamo usare per creare app multi-agente. Ecco alcuni modelli interessanti da prendere in considerazione:

### Chat di gruppo

Questo modello è utile quando vuoi creare un’applicazione di chat di gruppo in cui più agenti possano comunicare tra loro. Tra i casi d’uso tipici di questo modello rientrano la collaborazione in team, l’assistenza clienti e i social network.

In questo modello, ogni agente rappresenta un utente della chat di gruppo e i messaggi vengono scambiati tra gli agenti tramite un protocollo di messaggistica. Gli agenti possono inviare messaggi alla chat di gruppo, riceverli e rispondere ai messaggi degli altri agenti.

Questo modello può essere implementato con un’architettura centralizzata, in cui tutti i messaggi vengono instradati attraverso un server centrale, oppure con un’architettura decentralizzata, in cui i messaggi vengono scambiati direttamente.

![Chat di gruppo](../../../translated_images/it/multi-agent-group-chat.ec10f4cde556babd.webp)

### Passaggio di consegne

Questo modello è utile quando vuoi creare un’applicazione in cui più agenti possano passarsi le attività a vicenda.

Tra i casi d’uso tipici di questo modello rientrano l’assistenza clienti, la gestione delle attività e l’automazione dei flussi di lavoro.

In questo modello, ogni agente rappresenta un’attività o una fase di un flusso di lavoro e gli agenti possono passarsi le attività in base a regole predefinite.

![Passaggio di consegne](../../../translated_images/it/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Filtraggio collaborativo

Questo modello è utile quando vuoi creare un’applicazione in cui più agenti possano collaborare per offrire consigli agli utenti.

La collaborazione tra più agenti è utile perché ciascuno può avere competenze diverse e contribuire in modo differente al processo di raccomandazione.

Consideriamo un esempio: un utente vuole un consiglio sulle migliori azioni da acquistare in borsa.

- **Esperto del settore**:. Un agente potrebbe essere esperto di un settore specifico.
- **Analisi tecnica**: Un altro agente potrebbe essere esperto di analisi tecnica.
- **Analisi fondamentale**: e un altro ancora potrebbe essere esperto di analisi fondamentale. Collaborando, questi agenti possono fornire all’utente un consiglio più completo.

![Raccomandazione](../../../translated_images/it/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenario: procedura di rimborso

Consideriamo lo scenario in cui un cliente cerca di ottenere il rimborso di un prodotto. In questo processo possono essere coinvolti parecchi agenti, ma suddividiamoli in agenti specifici per questa procedura e agenti generici riutilizzabili in altri processi.

**Agenti specifici per la procedura di rimborso**:

Ecco alcuni agenti che potrebbero essere coinvolti nella procedura di rimborso:

- **Agente del cliente**: Questo agente rappresenta il cliente ed è responsabile dell’avvio della procedura di rimborso.
- **Agente del venditore**: Questo agente rappresenta il venditore ed è responsabile dell’elaborazione del rimborso.
- **Agente dei pagamenti**: Questo agente rappresenta il processo di pagamento ed è responsabile del rimborso del pagamento effettuato dal cliente.
- **Agente addetto alla risoluzione**: Questo agente rappresenta il processo di risoluzione ed è responsabile di risolvere eventuali problemi che si verificano durante la procedura di rimborso.
- **Agente addetto alla conformità**: Questo agente rappresenta il processo di conformità ed è responsabile di garantire che la procedura di rimborso rispetti le normative e le politiche.

**Agenti generici**:

Questi agenti possono essere utilizzati da altre aree della tua azienda.

- **Agente addetto alle spedizioni**: Questo agente rappresenta il processo di spedizione ed è responsabile di rispedire il prodotto al venditore. Può essere utilizzato sia per la procedura di rimborso sia, ad esempio, per le spedizioni ordinarie di un prodotto acquistato.
- **Agente addetto ai feedback**: Questo agente rappresenta il processo di raccolta dei feedback ed è responsabile di raccogliere i commenti dei clienti. Il feedback può essere raccolto in qualsiasi momento, non solo durante la procedura di rimborso.
- **Agente addetto all’escalation**: Questo agente rappresenta il processo di escalation ed è responsabile di inoltrare i problemi a un livello di assistenza superiore. Puoi usare questo tipo di agente in qualsiasi processo in cui sia necessario inoltrare un problema.
- **Agente addetto alle notifiche**: Questo agente rappresenta il processo di notifica ed è responsabile di inviare notifiche al cliente nelle varie fasi della procedura di rimborso.
- **Agente di analisi**: Questo agente rappresenta il processo di analisi ed è responsabile di analizzare i dati relativi alla procedura di rimborso.
- **Agente addetto alle verifiche**: Questo agente rappresenta il processo di verifica ed è responsabile di controllare la procedura di rimborso per assicurarsi che venga eseguita correttamente.
- **Agente addetto alla reportistica**: Questo agente rappresenta il processo di reportistica ed è responsabile di generare report sulla procedura di rimborso.
- **Agente della conoscenza**: Questo agente rappresenta il processo di gestione della conoscenza ed è responsabile di mantenere una base di conoscenze con informazioni relative alla procedura di rimborso. Può essere competente sia sui rimborsi sia su altri aspetti della tua azienda.
- **Agente addetto alla sicurezza**: Questo agente rappresenta il processo di sicurezza ed è responsabile di garantire la sicurezza della procedura di rimborso.
- **Agente addetto alla qualità**: Questo agente rappresenta il processo di qualità ed è responsabile di garantire la qualità della procedura di rimborso.

In precedenza abbiamo elencato parecchi agenti, sia specifici per la procedura di rimborso sia generici e riutilizzabili in altre aree della tua azienda. Ci auguriamo che questo esempio ti dia un’idea di come scegliere gli agenti da usare nel tuo sistema multi-agente.

## Esercitazione

Progetta un sistema multi-agente per un processo di assistenza clienti. Individua gli agenti coinvolti nel processo, i loro ruoli e le loro responsabilità e il modo in cui interagiscono tra loro. Considera sia gli agenti specifici del processo di assistenza clienti sia gli agenti generici che possono essere utilizzati in altre aree della tua attività.

> Rifletti un po' prima di leggere la soluzione seguente: potresti aver bisogno di più agenti di quanto pensi.

> SUGGERIMENTO: pensa alle diverse fasi del processo di assistenza clienti e considera anche gli agenti necessari per qualsiasi sistema.

## Soluzione

[Soluzione](./solution/solution.md)

## Verifiche delle conoscenze

### Domanda 1

Quale scenario è il più adatto a un sistema multi-agente?

- [ ] A1: Un bot di assistenza risponde alle domande più comuni usando un'unica base di conoscenze e un piccolo insieme di strumenti.
- [ ] A2: Un flusso di lavoro per i rimborsi richiede ruoli distinti per frodi, pagamenti e conformità, ciascuno con i propri strumenti, e i risultati devono essere coordinati.
- [ ] A3: La stessa semplice richiesta di classificazione arriva migliaia di volte all'ora.

### Domanda 2

Quando è in genere preferibile un singolo agente?

- [ ] A1: L'attività può essere gestita con un unico insieme di istruzioni e strumenti, senza passaggi tra specialisti.
- [ ] A2: L'agente ha accesso a più di uno strumento.
- [ ] A3: Il flusso di lavoro richiede ruoli distinti con autorizzazioni diverse e registri di controllo indipendenti.

[Soluzioni del quiz](./solution/solution-quiz.md)

## Riepilogo

In questa lezione abbiamo esaminato il modello di progettazione multi-agente, compresi gli scenari in cui è applicabile, i vantaggi dell'uso di più agenti rispetto a un singolo agente, gli elementi costitutivi per implementare questo modello e come monitorare le interazioni tra i diversi agenti.

### Hai altre domande sul modello di progettazione multi-agente?

Unisciti al [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle sessioni di ricevimento e ricevere risposte alle tue domande sugli agenti IA.

## Risorse aggiuntive

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Documentazione di Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Pattern di progettazione agentica</a>


## Lezione precedente

[Progettazione della pianificazione](../07-planning-design/README.md)

## Lezione successiva

[Metacognizione negli agenti IA](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->