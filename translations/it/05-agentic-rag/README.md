[![RAG agentico](../../../translated_images/it/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Fai clic sull’immagine qui sopra per guardare il video di questa lezione)_

# RAG agentico

Questa lezione offre una panoramica completa della generazione aumentata dal recupero agentica (RAG agentico), un paradigma emergente dell’IA in cui i modelli linguistici di grandi dimensioni (LLM) pianificano autonomamente i passaggi successivi mentre recuperano informazioni da fonti esterne. A differenza degli schemi statici di recupero e successiva lettura, il RAG agentico prevede chiamate iterative all’LLM, intervallate da chiamate a strumenti o funzioni e da output strutturati. Il sistema valuta i risultati, perfeziona le query, richiama altri strumenti se necessario e continua questo ciclo fino a ottenere una soluzione soddisfacente.

## Introduzione

Per il [notebook Python](./code_samples/05-python-agent-framework.ipynb), completa la [configurazione del notebook Foundry](../00-course-setup/README.md#verify-your-setup). La sua knowledge base è in memoria: non servono un servizio, un indice o una chiave di Azure AI Search.

Questa lezione tratterà i seguenti argomenti

- **Comprendere il RAG agentico:**  Scoprire il paradigma emergente dell’IA in cui i modelli linguistici di grandi dimensioni (LLM) pianificano autonomamente i passaggi successivi mentre recuperano informazioni da fonti di dati esterne.
- **Comprendere l’approccio iterativo maker-checker:** Comprendere il ciclo di chiamate iterative all’LLM, intervallate da chiamate a strumenti o funzioni e da output strutturati, progettato per migliorare la correttezza e gestire query malformate.
- **Esplorare le applicazioni pratiche:** Individuare gli scenari in cui il RAG agentico dà il meglio, come gli ambienti in cui la correttezza è prioritaria, le interazioni complesse con i database e i flussi di lavoro prolungati.

## Obiettivi di apprendimento

Al termine di questa lezione, saprai/comprendere:

- **Comprendere il RAG agentico:** Scoprire il paradigma emergente dell’IA in cui i modelli linguistici di grandi dimensioni (LLM) pianificano autonomamente i passaggi successivi mentre recuperano informazioni da fonti di dati esterne.
- **Approccio iterativo maker-checker:** Comprendere il concetto di ciclo di chiamate iterative all’LLM, intervallate da chiamate a strumenti o funzioni e da output strutturati, progettato per migliorare la correttezza e gestire query malformate.
- **Gestione autonoma del processo di ragionamento:** Comprendere la capacità del sistema di gestire autonomamente il proprio processo di ragionamento e decidere come affrontare i problemi senza affidarsi a percorsi predefiniti.
- **Flusso di lavoro:** Capire come un modello agentico decida autonomamente di recuperare report sulle tendenze di mercato, individuare dati sui concorrenti, correlare le metriche di vendita interne, sintetizzare i risultati e valutare la strategia.
- **Cicli iterativi, integrazione degli strumenti e memoria:** Scoprire come il sistema si affidi a uno schema di interazione ciclico, mantenendo stato e memoria tra i vari passaggi per evitare cicli ripetitivi e prendere decisioni consapevoli.
- **Gestione delle modalità di errore e autocorrezione:** Esplorare i solidi meccanismi di autocorrezione del sistema, che includono iterazioni e nuove query, l’uso di strumenti diagnostici e il ricorso alla supervisione umana.
- **Limiti dell’autonomia:** Comprendere i limiti del RAG agentico, concentrandosi sull’autonomia specifica del dominio, sulla dipendenza dall’infrastruttura e sul rispetto dei vincoli di sicurezza.
- **Casi d’uso pratici e valore:** Individuare gli scenari in cui il RAG agentico dà il meglio, come gli ambienti in cui la correttezza è prioritaria, le interazioni complesse con i database e i flussi di lavoro prolungati.
- **Governance, trasparenza e fiducia:** Scoprire l’importanza della governance e della trasparenza, inclusi il ragionamento spiegabile, il controllo dei bias e la supervisione umana.

## Che cos’è il RAG agentico?

Generazione aumentata dal recupero agentica (RAG agentico) è un paradigma emergente dell’IA in cui i modelli linguistici di grandi dimensioni (LLM) pianificano autonomamente i passaggi successivi mentre recuperano informazioni da fonti esterne. A differenza degli schemi statici di recupero e successiva lettura, il RAG agentico prevede chiamate iterative all’LLM, intervallate da chiamate a strumenti o funzioni e da output strutturati. Il sistema valuta i risultati, perfeziona le query, richiama altri strumenti se necessario e continua questo ciclo fino a ottenere una soluzione soddisfacente. Questo approccio iterativo «maker-checker» migliora la correttezza, gestisce le query malformate e garantisce risultati di alta qualità.

Il sistema gestisce attivamente il proprio processo di ragionamento, riformulando le query non riuscite, scegliendo metodi di recupero diversi e integrando più strumenti, come la ricerca vettoriale in Azure AI Search, i database SQL o le API personalizzate, prima di finalizzare la risposta. La caratteristica distintiva di un sistema agentico è la capacità di gestire autonomamente il proprio processo di ragionamento. Le implementazioni RAG tradizionali si affidano a percorsi predefiniti, mentre un sistema agentico determina autonomamente la sequenza di passaggi in base alla qualità delle informazioni trovate.

## Definizione della generazione aumentata dal recupero agentica (RAG agentico)

Generazione aumentata dal recupero agentica (RAG agentico) è un paradigma emergente nello sviluppo dell’IA in cui gli LLM non si limitano a recuperare informazioni da fonti di dati esterne, ma pianificano anche autonomamente i passaggi successivi. A differenza degli schemi statici di recupero e successiva lettura o delle sequenze di prompt accuratamente predefinite, il RAG agentico prevede un ciclo di chiamate iterative all’LLM, intervallate da chiamate a strumenti o funzioni e da output strutturati. A ogni passaggio, il sistema valuta i risultati ottenuti, decide se perfezionare le query, richiama altri strumenti se necessario e continua questo ciclo fino a raggiungere una soluzione soddisfacente.

Questo approccio operativo iterativo «maker-checker» è progettato per migliorare la correttezza, gestire le query malformate inviate a database strutturati (ad es. NL2SQL)e garantire risultati equilibrati e di alta qualità. Invece di affidarsi soltanto a catene di prompt progettate con cura, il sistema gestisce attivamente il proprio processo di ragionamento. Può riformulare le query che non funzionano, scegliere metodi di recupero diversi e integrare più strumenti, come la ricerca vettoriale in Azure AI Search, i database SQL o le API personalizzate, prima di finalizzare la risposta. In questo modo non servono framework di orchestrazione eccessivamente complessi. Un ciclo relativamente semplice di «chiamata all’LLM → uso dello strumento → chiamata all’LLM → …» può invece produrre output sofisticati e ben fondati.

![Ciclo principale del RAG agentico](../../../translated_images/it/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Gestione autonoma del processo di ragionamento

La caratteristica distintiva che rende un sistema «agentico» è la sua capacità di gestire autonomamente il proprio processo di ragionamento. Le implementazioni RAG tradizionali spesso dipendono da un percorso predefinito dagli esseri umani per il modello: una catena di ragionamento che stabilisce cosa recuperare e quando.
Quando però un sistema è davvero agentico, decide autonomamente come affrontare il problema. Non si limita a eseguire uno script: determina autonomamente la sequenza dei passaggi in base alla qualità delle informazioni trovate.
Ad esempio, se gli viene chiesto di creare una strategia per il lancio di un prodotto, non si affida soltanto a un prompt che descrive nel dettaglio l’intero flusso di ricerca e decisione. Il modello agentico decide invece autonomamente di:

1. Recuperare report aggiornati sulle tendenze di mercato usando Bing Web Grounding
2. Individuare i dati pertinenti sui concorrenti usando Azure AI Search.
3.	Correlare le metriche storiche delle vendite interne usando Azure SQL Database.
4. Sintetizzare i risultati in una strategia coerente, orchestrata tramite Azure OpenAI Service.
5.	Valutare la strategia per individuare lacune o incongruenze e, se necessario, avviare un altro ciclo di recupero.
Tutti questi passaggi — perfezionare le query, scegliere le fonti, iterare finché la risposta non è «soddisfacente» — sono decisi dal modello, non predefiniti da una persona.

## Cicli iterativi, integrazione degli strumenti e memoria

![Architettura di integrazione degli strumenti](../../../translated_images/it/tool-integration.0f569710b5c17c10.webp)

Un sistema agentico si basa su uno schema di interazione ciclico:

- **Chiamata iniziale:** L’obiettivo dell’utente (ovvero il prompt dell’utente) viene presentato all’LLM.
- **Invocazione di uno strumento:** Se il modello rileva informazioni mancanti o istruzioni ambigue, seleziona uno strumento o un metodo di recupero, ad esempio una query a un database vettoriale (ad es. ricerca ibrida di Azure AI Search sui dati privati) oppure una chiamata SQL strutturata, per raccogliere ulteriore contesto.
- **Valutazione e perfezionamento:** Dopo aver esaminato i dati restituiti, il modello decide se le informazioni sono sufficienti. In caso contrario, perfeziona la query, prova un altro strumento o modifica il proprio approccio.
- **Ripetizione fino al raggiungimento dell’obiettivo:** Il ciclo continua finché il modello non determina di avere elementi e prove sufficienti per fornire una risposta finale ben argomentata.
- **Memoria e stato:** Poiché il sistema mantiene stato e memoria tra i vari passaggi, può richiamare i tentativi precedenti e i relativi risultati, evitando cicli ripetitivi e prendendo decisioni più consapevoli man mano che procede.

Nel tempo, questo crea una comprensione in evoluzione e consente al modello di affrontare attività complesse e articolate in più passaggi senza che una persona debba intervenire continuamente o riformulare il prompt.

## Gestione delle modalità di errore e autocorrezione

L’autonomia del RAG agentico comporta anche solidi meccanismi di autocorrezione. Quando il sistema si trova in un vicolo cieco, ad esempio recuperando documenti non pertinenti o incontrando query malformate, può:

- **Iterare e ripetere la query:** Invece di restituire risposte di scarso valore, il modello prova nuove strategie di ricerca, riformula le query al database o esamina altri set di dati.
- **Usare strumenti diagnostici:** Il sistema può invocare funzioni aggiuntive progettate per aiutarlo a eseguire il debug dei passaggi di ragionamento o a verificare la correttezza dei dati recuperati. Strumenti come Azure AI Tracing saranno importanti per garantire osservabilità e monitoraggio solidi.
- **Ricorrere alla supervisione umana:** Negli scenari ad alto rischio o in caso di errori ripetuti, il modello può segnalare l’incertezza e chiedere indicazioni a una persona. Una volta ricevuto un riscontro correttivo, può tenerne conto in seguito.

Questo approccio iterativo e dinamico permette al modello di migliorare costantemente, facendo sì che non sia un sistema a esecuzione singola, ma uno che impara dai propri errori nel corso della sessione.

![Meccanismo di autocorrezione](../../../translated_images/it/self-correction.da87f3783b7f174b.webp)

## Limiti dell’autonomia

Nonostante la sua autonomia nell’ambito di un’attività, il RAG agentico non è paragonabile all’intelligenza artificiale generale. Le sue capacità «agentiche» sono limitate agli strumenti, alle fonti di dati e alle policy forniti dagli sviluppatori. Non può inventare strumenti propri né oltrepassare i confini del dominio stabiliti. Eccelle invece nell’orchestrare dinamicamente le risorse disponibili.
Ecco le principali differenze rispetto a forme di IA più avanzate:

1. **Autonomia specifica del dominio:** I sistemi RAG agentici mirano a raggiungere obiettivi definiti dagli utenti all’interno di un dominio noto, adottando strategie come la riscrittura delle query o la selezione degli strumenti per migliorare i risultati.
2. **Dipendenza dall’infrastruttura:** Le capacità del sistema dipendono dagli strumenti e dai dati integrati dagli sviluppatori. Non può superare questi limiti senza l’intervento umano.
3. **Rispetto dei vincoli di sicurezza:** Le linee guida etiche, le norme di conformità e le policy aziendali restano molto importanti. La libertà dell’agente è sempre limitata da misure di sicurezza e meccanismi di supervisione (si spera?)

## Casi d’uso pratici e valore

Il RAG agentico dà il meglio negli scenari che richiedono perfezionamenti iterativi e precisione:

1. **Ambienti in cui la correttezza è prioritaria:** Nelle verifiche di conformità, nelle analisi normative o nella ricerca legale, il modello agentico può verificare ripetutamente i fatti, consultare più fonti e riformulare le query finché non produce una risposta accuratamente verificata.
2. **Interazioni complesse con i database:** Quando si lavora con dati strutturati, per cui le query possono spesso non riuscire o richiedere modifiche, il sistema può perfezionarle autonomamente usando Azure SQL o Microsoft Fabric OneLake, assicurandosi che il recupero finale corrisponda all’intento dell’utente.
3. **Flussi di lavoro prolungati:** Le sessioni più lunghe possono evolversi man mano che emergono nuove informazioni. Il RAG agentico può integrare continuamente nuovi dati e modificare le strategie man mano che apprende di più sul problema.

## Governance, trasparenza e fiducia

Man mano che questi sistemi diventano più autonomi nel ragionamento, governance e trasparenza sono fondamentali:

- **Ragionamento spiegabile:** Il modello può fornire una traccia di controllo delle query eseguite, delle fonti consultate e dei passaggi di ragionamento che lo hanno portato alla conclusione. Strumenti come Azure AI Content Safety e Azure AI Tracing / GenAIOps possono contribuire a mantenere la trasparenza e mitigare i rischi.
- **Controllo dei bias e recupero equilibrato:** Gli sviluppatori possono configurare le strategie di recupero per garantire che vengano prese in considerazione fonti di dati equilibrate e rappresentative, e verificare regolarmente gli output per rilevare bias o schemi distorti usando modelli personalizzati per le organizzazioni avanzate di data science che usano Azure Machine Learning.
- **Supervisione umana e conformità:** Per le attività sensibili, la revisione umana resta essenziale. Il RAG agentico non sostituisce il giudizio umano nelle decisioni ad alto rischio: lo integra offrendo opzioni verificate più accuratamente.

È essenziale disporre di strumenti che forniscano un registro chiaro delle azioni. Senza di essi, eseguire il debug di un processo articolato in più passaggi può essere molto difficile. Ecco il seguente esempio di Literal AI (azienda che sviluppa Chainlit) per un’esecuzione dell’agente:

![Esempio di esecuzione dell’agente](../../../translated_images/it/AgentRunExample.471a94bc40cbdc0c.webp)

## Conclusione

Il RAG agentico rappresenta una naturale evoluzione del modo in cui i sistemi di IA gestiscono attività complesse e basate su grandi quantità di dati. Adottando uno schema di interazione ciclico, selezionando autonomamente gli strumenti e perfezionando le query fino a ottenere risultati di alta qualità, il sistema supera la semplice esecuzione di prompt statici e diventa un decisore più adattivo e consapevole del contesto. Pur restando vincolate alle infrastrutture definite dagli esseri umani e alle linee guida etiche, queste capacità agentiche rendono le interazioni con l’IA più ricche, dinamiche e, in definitiva, utili sia alle aziende sia agli utenti finali.

### Hai altre domande sul RAG agentico?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare agli orari di ricevimento e ricevere risposte alle tue domande sugli agenti IA.

## Risorse aggiuntive

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementare la generazione aumentata dal recupero (RAG) con Azure OpenAI Service: scopri come usare i tuoi dati con Azure OpenAI Service. Questo modulo Microsoft Learn offre una guida completa all’implementazione del RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Valutazione e osservabilità in Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Che cos’è il RAG agentico | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">RAG agentico: guida completa alla generazione aumentata dal recupero basata su agenti – Notizie sulla generazione RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG agentico: potenzia il tuo RAG con la riformulazione delle query e le query autogenerate! Ricettario di IA open source di Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Aggiungere livelli agentici al RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Il futuro degli assistenti della conoscenza: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Come creare sistemi RAG agentici</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Usare Microsoft Foundry Agent Service per scalare i tuoi agenti IA</a>

### Articoli accademici

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: perfezionamento iterativo con feedback automatico</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: agenti linguistici con apprendimento per rinforzo verbale</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: i modelli linguistici di grandi dimensioni possono correggersi con valutazioni interattive basate su strumenti</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Generazione aumentata dal recupero agentica: una rassegna sul RAG agentico</a>

## Test rapido di questo agente (Facoltativo)

Dopo aver imparato a distribuire agenti in [Lezione 16](../16-deploying-scalable-agents/README.md), puoi eseguire un test rapido di `TravelRAGAgent` — verificando che le sue risposte rimangano ancorate alla base di conoscenza — con [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Vedi [`tests/README.md`](../tests/README.md) per sapere come eseguirlo.

## Lezione precedente

[Modello di progettazione per l'uso degli strumenti](../04-tool-use/README.md)

## Lezione successiva

[Creare agenti IA affidabili](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->