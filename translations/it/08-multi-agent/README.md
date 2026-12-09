[![Progettazione multi-agente](../../../translated_images/it/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Fai clic sull'immagine qui sopra per guardare il video di questa lezione)_

# Modelli di progettazione multi-agente

Non appena inizi a lavorare a un progetto che coinvolge più agenti, dovrai considerare il modello di progettazione multi-agente. Tuttavia, potrebbe non essere subito chiaro quando passare a più agenti e quali siano i vantaggi.

## Introduzione

Il [notebook multi-agente](./code_samples/08-python-agent-framework.ipynb) usa una distribuzione Foundry per tutti gli agenti. Completa la [configurazione del corso](../00-course-setup/README.md#verify-your-setup); per questo notebook non è necessaria una connessione Bing.

In questa lezione cercheremo di rispondere alle seguenti domande:

- In quali scenari è possibile applicare gli agenti multipli?
- Quali sono i vantaggi dell'utilizzo di più agenti rispetto a un singolo agente che svolge più attività?
- Quali sono gli elementi costitutivi dell'implementazione del modello di progettazione multi-agente?
- Come possiamo sapere in che modo i diversi agenti interagiscono tra loro?

## Obiettivi di apprendimento

Al termine di questa lezione, dovresti essere in grado di:

- Individuare gli scenari in cui è possibile applicare gli agenti multipli
- Riconoscere i vantaggi dell'utilizzo di più agenti rispetto a un singolo agente.
- Comprendere gli elementi costitutivi dell'implementazione del modello di progettazione multi-agente.

Qual è il quadro generale?

*Gli agenti multipli sono un modello di progettazione che consente a più agenti di collaborare per raggiungere un obiettivo comune*.

Questo modello è ampiamente utilizzato in vari ambiti, tra cui la robotica, i sistemi autonomi e il calcolo distribuito.

## Scenari in cui è possibile applicare gli agenti multipli

Quali scenari si prestano all'uso di più agenti? La risposta è che ci sono molti scenari in cui è vantaggioso impiegare più agenti, in particolare nei seguenti casi:

- **Carichi di lavoro elevati**: i carichi di lavoro elevati possono essere suddivisi in attività più piccole e assegnati ad agenti diversi, consentendo l'elaborazione parallela e un completamento più rapido. Un esempio è un'attività di elaborazione di grandi quantità di dati.
- **Attività complesse**: le attività complesse, come i carichi di lavoro elevati, possono essere suddivise in sottoattività più piccole e assegnate ad agenti diversi, ciascuno specializzato in un aspetto specifico dell'attività. Un buon esempio sono i veicoli autonomi, in cui agenti diversi gestiscono la navigazione, il rilevamento degli ostacoli e la comunicazione con altri veicoli.
- **Competenze diverse**: agenti diversi possono avere competenze diverse, consentendo loro di gestire i vari aspetti di un'attività in modo più efficace rispetto a un singolo agente. Un buon esempio è l'assistenza sanitaria, in cui gli agenti possono gestire diagnosi, piani di trattamento e monitoraggio dei pazienti.

## Vantaggi dell'utilizzo di più agenti rispetto a un singolo agente

Un sistema con un singolo agente può funzionare bene per attività semplici, ma per quelle più complesse l'utilizzo di più agenti può offrire diversi vantaggi:

- **Specializzazione**: ogni agente può essere specializzato in un'attività specifica. La mancanza di specializzazione in un singolo agente significa che si ha un agente in grado di fare tutto, ma che potrebbe confondersi su cosa fare di fronte a un'attività complessa. Ad esempio, potrebbe finire per svolgere un'attività per cui non è il più adatto.
- **Scalabilità**: è più facile scalare i sistemi aggiungendo altri agenti invece di sovraccaricarne uno solo.
- **Tolleranza ai guasti**: se un agente si guasta, gli altri possono continuare a funzionare, garantendo l'affidabilità del sistema.

Facciamo un esempio: prenotare un viaggio per un utente. Un sistema con un singolo agente dovrebbe gestire tutti gli aspetti del processo di prenotazione, dalla ricerca dei voli alla prenotazione di hotel e auto a noleggio. Per riuscirci con un singolo agente, quest'ultimo dovrebbe disporre di strumenti per gestire tutte queste attività. Ciò potrebbe portare a un sistema complesso e monolitico, difficile da mantenere e scalare. Un sistema multi-agente, invece, potrebbe avere agenti diversi specializzati nella ricerca dei voli e nella prenotazione di hotel e auto a noleggio. Il sistema sarebbe così più modulare, più facile da mantenere e scalabile.

Confrontiamo questo esempio con un'agenzia di viaggi a conduzione familiare e un'agenzia gestita in franchising. L'agenzia a conduzione familiare avrebbe un singolo agente che gestisce tutti gli aspetti del processo di prenotazione, mentre l'agenzia in franchising avrebbe agenti diversi che gestiscono aspetti diversi del processo.

## Elementi costitutivi dell'implementazione del modello di progettazione multi-agente

Prima di poter implementare il modello di progettazione multi-agente, è necessario comprendere gli elementi costitutivi che lo compongono.

Rendiamo il concetto più concreto tornando all'esempio della prenotazione di un viaggio per un utente. In questo caso, gli elementi costitutivi includerebbero:

- **Comunicazione tra agenti**: gli agenti che cercano voli e prenotano hotel e auto a noleggio devono comunicare e condividere informazioni sulle preferenze e sui vincoli dell'utente. È necessario decidere i protocolli e i metodi per questa comunicazione. In concreto, ciò significa che l'agente che cerca i voli deve comunicare con l'agente che prenota gli hotel per assicurarsi che l'hotel venga prenotato per le stesse date del volo. Ciò significa che gli agenti devono condividere informazioni sulle date del viaggio dell'utente: occorre quindi decidere *quali agenti condividono le informazioni e come le condividono*.
- **Meccanismi di coordinamento**: gli agenti devono coordinare le proprie azioni per assicurarsi che vengano rispettate le preferenze e i vincoli dell'utente. Una preferenza dell'utente potrebbe essere quella di volere un hotel vicino all'aeroporto, mentre un vincolo potrebbe essere che le auto a noleggio siano disponibili solo in aeroporto. Ciò significa che l'agente che prenota gli hotel deve coordinarsi con l'agente che prenota le auto a noleggio per assicurarsi che vengano rispettate le preferenze e i vincoli dell'utente. Ciò significa che è necessario decidere *come gli agenti coordinano le proprie azioni*.
- **Architettura degli agenti**: gli agenti devono avere una struttura interna che consenta loro di prendere decisioni e imparare dalle interazioni con l'utente. Ciò significa che l'agente che cerca i voli deve avere una struttura interna che gli permetta di decidere quali voli consigliare all'utente. È quindi necessario decidere *come gli agenti prendono decisioni e imparano dalle interazioni con l'utente*. Un esempio di come un agente può imparare e migliorare è l'utilizzo, da parte dell'agente che cerca i voli, di un modello di apprendimento automatico per consigliare all'utente dei voli in base alle sue preferenze passate.
- **Visibilità sulle interazioni tra agenti**: è necessario poter vedere come i diversi agenti interagiscono tra loro. Ciò significa che servono strumenti e tecniche per monitorare le attività e le interazioni degli agenti. Potrebbero essere strumenti di registrazione e monitoraggio, strumenti di visualizzazione e metriche delle prestazioni.
- **Modelli multi-agente**: esistono diversi modelli per implementare sistemi multi-agente, come le architetture centralizzate, decentralizzate e ibride. È necessario scegliere il modello più adatto al proprio caso d'uso.
- **Intervento umano**: nella maggior parte dei casi, sarà previsto l'intervento di una persona e dovrai indicare agli agenti quando chiedere l'intervento umano. Ad esempio, un utente potrebbe chiedere un hotel o un volo specifico che gli agenti non hanno consigliato, oppure chiedere una conferma prima di prenotare un volo o un hotel.

## Visibilità sulle interazioni tra agenti

È importante poter vedere come i diversi agenti interagiscono tra loro. Questa visibilità è essenziale per eseguire il debug, ottimizzare e garantire l'efficacia complessiva del sistema. Per ottenerla, servono strumenti e tecniche per monitorare le attività e le interazioni degli agenti. Potrebbero essere strumenti di registrazione e monitoraggio, strumenti di visualizzazione e metriche delle prestazioni.

Ad esempio, per la prenotazione di un viaggio per un utente, si potrebbe avere un dashboard che mostra lo stato di ogni agente, le preferenze e i vincoli dell'utente e le interazioni tra gli agenti. Il dashboard potrebbe mostrare le date del viaggio dell'utente, i voli consigliati dall'agente dei voli, gli hotel consigliati dall'agente degli hotel e le auto a noleggio consigliate dall'agente delle auto a noleggio. In questo modo si avrebbe una visione chiara di come gli agenti interagiscono tra loro e di quanto vengano rispettate le preferenze e i vincoli dell'utente.

Esaminiamo più nel dettaglio ciascuno di questi aspetti.

- **Strumenti di registrazione e monitoraggio**: è opportuno registrare ogni azione compiuta da un agente. Una voce del registro potrebbe contenere informazioni sull'agente che ha compiuto l'azione, sull'azione svolta, sull'ora in cui è stata svolta e sul suo esito. Queste informazioni possono poi essere utilizzate per eseguire il debug, ottimizzare e altro ancora.

- **Strumenti di visualizzazione**: gli strumenti di visualizzazione possono aiutare a vedere le interazioni tra gli agenti in modo più intuitivo. Ad esempio, si potrebbe avere un grafico che mostra il flusso di informazioni tra gli agenti. Ciò potrebbe aiutare a individuare colli di bottiglia, inefficienze e altri problemi nel sistema.

- **Metriche delle prestazioni**: le metriche delle prestazioni possono aiutare a monitorare l'efficacia del sistema multi-agente. Ad esempio, si potrebbe monitorare il tempo necessario per completare un'attività, il numero di attività completate per unità di tempo e la precisione dei consigli forniti dagli agenti. Queste informazioni possono aiutare a individuare aree da migliorare e a ottimizzare il sistema.

## Modelli multi-agente

Approfondiamo alcuni modelli concreti che possiamo usare per creare app multi-agente. Ecco alcuni modelli interessanti da prendere in considerazione:

### Chat di gruppo

Questo modello è utile quando si vuole creare un'applicazione di chat di gruppo in cui più agenti possono comunicare tra loro. I casi d'uso tipici includono la collaborazione in team, l'assistenza clienti e i social network.

In questo modello, ogni agente rappresenta un utente della chat di gruppo e i messaggi vengono scambiati tra gli agenti tramite un protocollo di messaggistica. Gli agenti possono inviare messaggi alla chat di gruppo, riceverne e rispondere ai messaggi degli altri agenti.

Questo modello può essere implementato con un'architettura centralizzata, in cui tutti i messaggi passano attraverso un server centrale, oppure con un'architettura decentralizzata, in cui i messaggi vengono scambiati direttamente.

![Chat di gruppo](../../../translated_images/it/multi-agent-group-chat.ec10f4cde556babd.webp)

### Passaggio di consegne

Questo modello è utile quando si vuole creare un'applicazione in cui più agenti possono passarsi le attività.

I casi d'uso tipici includono l'assistenza clienti, la gestione delle attività e l'automazione dei flussi di lavoro.

In questo modello, ogni agente rappresenta un'attività o una fase di un flusso di lavoro e gli agenti possono passare le attività ad altri agenti in base a regole predefinite.

![Passaggio di consegne](../../../translated_images/it/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Filtraggio collaborativo

Questo modello è utile quando si vuole creare un'applicazione in cui più agenti collaborano per fornire consigli agli utenti.

La collaborazione tra più agenti è utile perché ciascun agente può avere competenze diverse e contribuire in modi diversi al processo di raccomandazione.

Consideriamo un esempio in cui un utente desidera un consiglio sul titolo migliore da acquistare in borsa.

- **Esperto del settore**:. Un agente potrebbe essere esperto di un settore specifico.
- **Analisi tecnica**: un altro agente potrebbe essere esperto di analisi tecnica.
- **Analisi fondamentale**: e un altro agente potrebbe essere esperto di analisi fondamentale. Collaborando, questi agenti possono fornire all'utente un consiglio più completo.

![Consiglio](../../../translated_images/it/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenario: procedura di rimborso

Consideriamo uno scenario in cui un cliente cerca di ottenere il rimborso di un prodotto: in questo processo possono essere coinvolti diversi agenti, ma suddividiamoli tra agenti specifici per questa procedura e agenti generali, utilizzabili anche in altri processi.

**Agenti specifici per la procedura di rimborso**:

Di seguito sono elencati alcuni agenti che potrebbero essere coinvolti nella procedura di rimborso:

- **Agente del cliente**: questo agente rappresenta il cliente ed è responsabile dell'avvio della procedura di rimborso.
- **Agente del venditore**: questo agente rappresenta il venditore ed è responsabile dell'elaborazione del rimborso.
- **Agente dei pagamenti**: questo agente rappresenta la procedura di pagamento ed è responsabile del rimborso del pagamento del cliente.
- **Agente di risoluzione**: questo agente rappresenta la procedura di risoluzione ed è responsabile della risoluzione di eventuali problemi che si presentano durante la procedura di rimborso.
- **Agente di conformità**: questo agente rappresenta la procedura di conformità ed è responsabile di garantire che la procedura di rimborso rispetti le normative e le politiche.

**Agenti generali**:

Questi agenti possono essere utilizzati da altre parti dell'azienda.

- **Agente delle spedizioni**: questo agente rappresenta la procedura di spedizione ed è responsabile della spedizione del prodotto al venditore. Può essere utilizzato sia per la procedura di rimborso sia, ad esempio, per le spedizioni ordinarie di un prodotto acquistato.
- **Agente dei feedback**: questo agente rappresenta la procedura di raccolta dei feedback ed è responsabile della raccolta dei feedback dei clienti. I feedback possono essere raccolti in qualsiasi momento, non solo durante la procedura di rimborso.
- **Agente di escalation**: questo agente rappresenta la procedura di escalation ed è responsabile dell'inoltro dei problemi a un livello di assistenza superiore. È possibile usare questo tipo di agente per qualsiasi procedura in cui sia necessario inoltrare un problema.
- **Agente di notifica**: questo agente rappresenta la procedura di notifica ed è responsabile dell'invio di notifiche al cliente nelle varie fasi della procedura di rimborso.
- **Agente di analisi**: questo agente rappresenta la procedura di analisi ed è responsabile dell'analisi dei dati relativi alla procedura di rimborso.
- **Agente di audit**: questo agente rappresenta la procedura di audit ed è responsabile della verifica della procedura di rimborso per assicurarsi che venga eseguita correttamente.
- **Agente di reportistica**: questo agente rappresenta la procedura di reportistica ed è responsabile della generazione di report sulla procedura di rimborso.
- **Agente della conoscenza**: questo agente rappresenta la gestione delle conoscenze ed è responsabile della manutenzione di una base di conoscenze contenente informazioni relative alla procedura di rimborso. Può avere competenze sia sui rimborsi sia su altre parti dell'azienda.
- **Agente di sicurezza**: questo agente rappresenta la procedura di sicurezza ed è responsabile di garantire la sicurezza della procedura di rimborso.
- **Agente della qualità**: questo agente rappresenta la procedura di qualità ed è responsabile di garantire la qualità della procedura di rimborso.

In precedenza abbiamo elencato parecchi agenti, sia quelli specifici per la procedura di rimborso sia quelli generali, utilizzabili in altre parti dell'azienda. Ci auguriamo che questo ti dia un'idea di come decidere quali agenti usare nel tuo sistema multi-agente.

## Esercizio

Progetta un sistema multi-agente per un processo di assistenza clienti. Individua gli agenti coinvolti nel processo, i loro ruoli e le loro responsabilità e il modo in cui interagiscono tra loro. Considera sia gli agenti specifici del processo di assistenza clienti sia gli agenti generali che possono essere utilizzati in altre aree della tua attività.

> Rifletti prima di leggere la soluzione seguente: potresti aver bisogno di più agenti di quanto pensi.

> SUGGERIMENTO: Pensa alle diverse fasi del processo di assistenza clienti e considera anche gli agenti necessari per qualsiasi sistema.

## Soluzione

[Soluzione](./solution/solution.md)

## Verifica delle conoscenze

### Domanda 1

Quale scenario si presta maggiormente a un sistema multi-agente?

- [ ] A1: Un bot di assistenza risponde alle domande più comuni utilizzando un'unica base di conoscenze e un piccolo insieme di strumenti.
- [ ] A2: Un flusso di lavoro per i rimborsi richiede ruoli distinti per le frodi, i pagamenti e la conformità, ciascuno con i propri strumenti, e i risultati devono essere coordinati.
- [ ] A3: La stessa semplice richiesta di classificazione arriva migliaia di volte all'ora.

### Domanda 2

Quando è generalmente preferibile un singolo agente?

- [ ] A1: L'attività può essere gestita con un unico insieme di istruzioni e strumenti, senza passaggi di consegne a specialisti.
- [ ] A2: L'agente ha accesso a più di uno strumento.
- [ ] A3: Il flusso di lavoro richiede ruoli distinti con autorizzazioni diverse e tracce di controllo indipendenti.

[Quiz con soluzione](./solution/solution-quiz.md)

## Riepilogo

In questa lezione abbiamo esaminato il modello di progettazione multi-agente, compresi gli scenari in cui è applicabile, i vantaggi dell'utilizzo di più agenti rispetto a un singolo agente, i componenti fondamentali per implementare il modello di progettazione multi-agente e come ottenere visibilità sulle interazioni tra i diversi agenti.

### Hai altre domande sul modello di progettazione multi-agente?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare agli orari di ricevimento e ricevere risposte alle tue domande sugli agenti IA.

## Risorse aggiuntive

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Documentazione di Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Modelli di progettazione agentica</a>


## Lezione precedente

[Progettazione della pianificazione](../07-planning-design/README.md)

## Lezione successiva

[Metacognizione negli agenti IA](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->