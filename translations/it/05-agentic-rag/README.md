[![RAG agentico](../../../translated_images/it/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Fai clic sull'immagine qui sopra per guardare il video di questa lezione)_

# RAG agentico

Questa lezione offre una panoramica completa della generazione aumentata dal recupero agentica (Agentic Retrieval-Augmented Generation, Agentic RAG), un paradigma emergente dell'IA in cui i modelli linguistici di grandi dimensioni (LLM) pianificano autonomamente i passaggi successivi mentre recuperano informazioni da fonti esterne. A differenza degli schemi statici di recupero seguito da lettura, il RAG agentico prevede chiamate iterative all'LLM, intervallate da chiamate a strumenti o funzioni e da output strutturati. Il sistema valuta i risultati, perfeziona le query, richiama altri strumenti se necessario e continua questo ciclo finché non raggiunge una soluzione soddisfacente.

## Introduzione

Per il [notebook Python](./code_samples/05-python-agent-framework.ipynb), completa la [configurazione del notebook Foundry](../00-course-setup/README.md#verify-your-setup). La relativa base di conoscenza è in memoria: non sono necessari un servizio Azure AI Search, un indice o una chiave.

Questa lezione tratterà

- **Comprendere il RAG agentico:**  Scopri il paradigma emergente dell'IA in cui i modelli linguistici di grandi dimensioni (LLM) pianificano autonomamente i passaggi successivi mentre recuperano informazioni da fonti di dati esterne.
- **Comprendere lo stile iterativo creatore-verificatore:** Comprendi il ciclo di chiamate iterative all'LLM, intervallate da chiamate a strumenti o funzioni e da output strutturati, concepito per migliorare la correttezza e gestire query malformate.
- **Esplorare le applicazioni pratiche:** Individua gli scenari in cui il RAG agentico dà il meglio di sé, come gli ambienti in cui la correttezza è prioritaria, le interazioni complesse con i database e i flussi di lavoro estesi.

## Obiettivi di apprendimento

Dopo aver completato questa lezione, saprai come/avrai compreso:

- **Comprendere il RAG agentico:** Scopri il paradigma emergente dell'IA in cui i modelli linguistici di grandi dimensioni (LLM) pianificano autonomamente i passaggi successivi mentre recuperano informazioni da fonti di dati esterne.
- **Stile iterativo creatore-verificatore:** Comprendi il concetto di un ciclo di chiamate iterative all'LLM, intervallate da chiamate a strumenti o funzioni e da output strutturati, concepito per migliorare la correttezza e gestire query malformate.
- **Gestire il processo di ragionamento:** Comprendi la capacità del sistema di gestire il proprio processo di ragionamento, decidendo come affrontare i problemi senza fare affidamento su percorsi predefiniti.
- **Flusso di lavoro:** Comprendi come un modello agentico decida autonomamente di recuperare rapporti sulle tendenze di mercato, individuare dati sui concorrenti, correlare metriche di vendita interne, sintetizzare i risultati e valutare la strategia.
- **Cicli iterativi, integrazione degli strumenti e memoria:** Scopri come il sistema si affidi a uno schema di interazione ciclico, mantenendo stato e memoria tra i passaggi per evitare cicli ripetitivi e prendere decisioni consapevoli.
- **Gestione delle modalità di errore e autocorrezione:** Esplora i solidi meccanismi di autocorrezione del sistema, che includono iterazioni e nuove query, l'uso di strumenti diagnostici e il ricorso alla supervisione umana.
- **Limiti dell'autonomia:** Comprendi i limiti del RAG agentico, concentrandoti sull'autonomia specifica del dominio, sulla dipendenza dall'infrastruttura e sul rispetto dei vincoli di sicurezza.
- **Casi d'uso pratici e valore:** Individua gli scenari in cui il RAG agentico dà il meglio di sé, come gli ambienti in cui la correttezza è prioritaria, le interazioni complesse con i database e i flussi di lavoro estesi.
- **Governance, trasparenza e fiducia:** Scopri l'importanza della governance e della trasparenza, compresi il ragionamento spiegabile, il controllo dei bias e la supervisione umana.

## Che cos'è il RAG agentico?

La generazione aumentata dal recupero agentica (Agentic Retrieval-Augmented Generation, Agentic RAG) è un paradigma emergente dell'IA in cui i modelli linguistici di grandi dimensioni (LLM) pianificano autonomamente i passaggi successivi mentre recuperano informazioni da fonti esterne. A differenza degli schemi statici di recupero seguito da lettura, il RAG agentico prevede chiamate iterative all'LLM, intervallate da chiamate a strumenti o funzioni e da output strutturati. Il sistema valuta i risultati, perfeziona le query, richiama altri strumenti se necessario e continua questo ciclo finché non raggiunge una soluzione soddisfacente. Questo stile iterativo «creatore-verificatore» migliora la correttezza, gestisce le query malformate e garantisce risultati di alta qualità.

Il sistema gestisce attivamente il proprio processo di ragionamento, riscrivendo le query che non hanno avuto esito positivo, scegliendo metodi di recupero diversi e integrando più strumenti, come la ricerca vettoriale in Azure AI Search, i database SQL o le API personalizzate, prima di formulare la risposta finale. La caratteristica distintiva di un sistema agentico è la sua capacità di gestire il proprio processo di ragionamento. Le implementazioni RAG tradizionali si basano su percorsi predefiniti, mentre un sistema agentico determina autonomamente la sequenza di passaggi in base alla qualità delle informazioni trovate.

## Definizione della generazione aumentata dal recupero agentica (Agentic RAG)

La generazione aumentata dal recupero agentica (Agentic Retrieval-Augmented Generation, Agentic RAG) è un paradigma emergente nello sviluppo dell'IA in cui gli LLM non si limitano a recuperare informazioni da fonti di dati esterne, ma pianificano anche autonomamente i passaggi successivi. A differenza degli schemi statici di recupero seguito da lettura o delle sequenze di prompt accuratamente definite, il RAG agentico prevede un ciclo di chiamate iterative all'LLM, intervallate da chiamate a strumenti o funzioni e da output strutturati. A ogni turno, il sistema valuta i risultati ottenuti, decide se perfezionare le query, richiama altri strumenti se necessario e continua questo ciclo finché non raggiunge una soluzione soddisfacente.

Questo stile operativo iterativo «creatore-verificatore» è concepito per migliorare la correttezza, gestire le query malformate rivolte a database strutturati (ad es. NL2SQL) e garantire risultati equilibrati e di alta qualità. Invece di affidarsi esclusivamente a catene di prompt progettate con cura, il sistema gestisce attivamente il proprio processo di ragionamento. Può riscrivere le query che non hanno avuto esito positivo, scegliere metodi di recupero diversi e integrare più strumenti, come la ricerca vettoriale in Azure AI Search, i database SQL o le API personalizzate, prima di formulare la risposta finale. In questo modo viene meno la necessità di framework di orchestrazione eccessivamente complessi. Un ciclo relativamente semplice di «chiamata LLM → uso dello strumento → chiamata LLM → …» può invece produrre output sofisticati e ben fondati.

![Ciclo fondamentale del RAG agentico](../../../translated_images/it/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Gestire il processo di ragionamento

La caratteristica distintiva che rende un sistema «agentico» è la sua capacità di gestire il proprio processo di ragionamento. Le implementazioni RAG tradizionali spesso dipendono da un percorso predefinito dagli esseri umani per il modello: una catena di pensiero che indica cosa recuperare e quando.
Ma quando un sistema è veramente agentico, decide internamente come affrontare il problema. Non si limita a eseguire uno script: determina autonomamente la sequenza di passaggi in base alla qualità delle informazioni trovate.
Per esempio, se gli viene chiesto di creare una strategia di lancio di un prodotto, non si affida soltanto a un prompt che descrive l'intero flusso di ricerca e processo decisionale. Al contrario, il modello agentico decide autonomamente di:

1. Recuperare rapporti aggiornati sulle tendenze di mercato usando Bing Web Grounding
2. Individuare dati pertinenti sui concorrenti usando Azure AI Search.
3.	Correlare le metriche storiche di vendita interne usando Azure SQL Database.
4. Sintetizzare i risultati in una strategia coerente orchestrata tramite Azure OpenAI Service.
5.	Valutare la strategia per individuare lacune o incongruenze e, se necessario, avviare un altro ciclo di recupero.
Tutti questi passaggi — perfezionare le query, scegliere le fonti, iterare finché la risposta non è «soddisfacente» — sono decisi dal modello, non predefiniti da una persona.

## Cicli iterativi, integrazione degli strumenti e memoria

![Architettura di integrazione degli strumenti](../../../translated_images/it/tool-integration.0f569710b5c17c10.webp)

Un sistema agentico si basa su uno schema di interazione ciclico:

- **Chiamata iniziale:** L'obiettivo dell'utente (ovvero il prompt dell'utente) viene presentato all'LLM.
- **Richiamo degli strumenti:** Se il modello rileva informazioni mancanti o istruzioni ambigue, seleziona uno strumento o un metodo di recupero, come una query a un database vettoriale (ad es. una ricerca ibrida di Azure AI Search sui dati privati) o una chiamata SQL strutturata, per raccogliere ulteriore contesto.
- **Valutazione e perfezionamento:** Dopo aver esaminato i dati restituiti, il modello decide se le informazioni sono sufficienti. In caso contrario, perfeziona la query, prova uno strumento diverso o modifica il proprio approccio.
- **Ripetizione finché non è soddisfatto:** Il ciclo continua finché il modello non determina di avere sufficiente chiarezza e prove per fornire una risposta finale ben argomentata.
- **Memoria e stato:** Poiché il sistema mantiene stato e memoria tra i passaggi, può ricordare i tentativi precedenti e i relativi esiti, evitando cicli ripetitivi e prendendo decisioni più consapevoli man mano che procede.

Col tempo, questo crea una sensazione di comprensione in evoluzione, consentendo al modello di affrontare attività complesse e articolate in più passaggi senza richiedere l'intervento costante di una persona o la riformulazione continua del prompt.

## Gestione delle modalità di errore e autocorrezione

L'autonomia del RAG agentico comprende anche solidi meccanismi di autocorrezione. Quando il sistema si trova in un vicolo cieco, per esempio recuperando documenti irrilevanti o incontrando query malformate, può:

- **Iterare e ripetere la query:** Invece di fornire risposte di scarso valore, il modello prova nuove strategie di ricerca, riscrive le query al database o consulta insiemi di dati alternativi.
- **Usare strumenti diagnostici:** Il sistema può richiamare funzioni aggiuntive progettate per aiutarlo a eseguire il debug delle fasi del proprio ragionamento o a confermare la correttezza dei dati recuperati. Strumenti come Azure AI Tracing saranno importanti per garantire una solida osservabilità e il monitoraggio.
- **Ricorrere alla supervisione umana:** Nei casi ad alto rischio o in caso di errori ripetuti, il modello potrebbe segnalare l'incertezza e chiedere indicazioni a una persona. Una volta ricevuto il feedback correttivo, il modello può tenerne conto in futuro.

Questo approccio iterativo e dinamico consente al modello di migliorare continuamente, assicurando che non sia un sistema a singolo tentativo, ma un sistema che apprende dai propri errori durante una sessione.

![Meccanismo di autocorrezione](../../../translated_images/it/self-correction.da87f3783b7f174b.webp)

## Limiti dell'autonomia

Nonostante la sua autonomia nell'ambito di un'attività, il RAG agentico non è paragonabile all'intelligenza artificiale generale. Le sue capacità «agentiche» sono limitate agli strumenti, alle fonti di dati e alle politiche fornite dagli sviluppatori. Non può inventare strumenti propri né superare i limiti del dominio stabiliti. Eccelle invece nell'orchestrazione dinamica delle risorse disponibili.
Le principali differenze rispetto a forme di IA più avanzate includono:

1. **Autonomia specifica del dominio:** I sistemi RAG agentici si concentrano sul raggiungimento di obiettivi definiti dall'utente all'interno di un dominio noto, adottando strategie come la riscrittura delle query o la selezione degli strumenti per migliorare i risultati.
2. **Dipendenza dall'infrastruttura:** Le capacità del sistema dipendono dagli strumenti e dai dati integrati dagli sviluppatori. Non può superare questi limiti senza l'intervento umano.
3. **Rispetto dei vincoli di sicurezza:** Le linee guida etiche, le regole di conformità e le politiche aziendali restano molto importanti. La libertà dell'agente è sempre limitata da misure di sicurezza e meccanismi di supervisione (si spera?)

## Casi d'uso pratici e valore

Il RAG agentico dà il meglio di sé negli scenari che richiedono perfezionamenti iterativi e precisione:

1. **Ambienti in cui la correttezza è prioritaria:** Nei controlli di conformità, nelle analisi normative o nella ricerca legale, il modello agentico può verificare ripetutamente i fatti, consultare più fonti e riscrivere le query finché non produce una risposta accuratamente verificata.
2. **Interazioni complesse con i database:** Quando si lavora con dati strutturati in cui le query possono spesso non riuscire o richiedere modifiche, il sistema può perfezionarle autonomamente usando Azure SQL o Microsoft Fabric OneLake, garantendo che il recupero finale corrisponda alle intenzioni dell'utente.
3. **Flussi di lavoro estesi:** Le sessioni più lunghe possono evolversi man mano che emergono nuove informazioni. Il RAG agentico può incorporare continuamente nuovi dati e modificare le strategie mentre acquisisce maggiori conoscenze sul problema.

## Governance, trasparenza e fiducia

Man mano che questi sistemi diventano più autonomi nel ragionamento, la governance e la trasparenza sono fondamentali:

- **Ragionamento spiegabile:** Il modello può fornire una traccia di controllo delle query eseguite, delle fonti consultate e dei passaggi di ragionamento seguiti per giungere alla conclusione. Strumenti come Azure AI Content Safety e Azure AI Tracing / GenAIOps possono contribuire a mantenere la trasparenza e mitigare i rischi.
- **Controllo dei bias e recupero equilibrato:** Gli sviluppatori possono configurare le strategie di recupero per assicurarsi che vengano prese in considerazione fonti di dati equilibrate e rappresentative, nonché verificare regolarmente gli output per individuare bias o schemi distorti, usando modelli personalizzati destinati alle organizzazioni di data science avanzata che usano Azure Machine Learning.
- **Supervisione umana e conformità:** Per le attività sensibili, la revisione umana resta essenziale. Il RAG agentico non sostituisce il giudizio umano nelle decisioni ad alto rischio: lo integra fornendo opzioni verificate più accuratamente.

È fondamentale disporre di strumenti che forniscano una registrazione chiara delle azioni. Senza di essi, eseguire il debug di un processo articolato in più passaggi può essere molto difficile. Ecco il seguente esempio di esecuzione di un agente fornito da Literal AI (l'azienda dietro Chainlit):

![Esempio di esecuzione dell'agente](../../../translated_images/it/AgentRunExample.471a94bc40cbdc0c.webp)

## Conclusione

Il RAG agentico rappresenta una naturale evoluzione del modo in cui i sistemi di IA affrontano attività complesse e ad alta intensità di dati. Adottando uno schema di interazione ciclico, selezionando autonomamente gli strumenti e perfezionando le query fino a ottenere un risultato di alta qualità, il sistema supera l'esecuzione statica dei prompt e diventa un decisore più adattivo e consapevole del contesto. Pur restando vincolate alle infrastrutture definite dagli esseri umani e alle linee guida etiche, queste capacità agentiche consentono interazioni con l'IA più ricche, dinamiche e, in definitiva, più utili sia per le aziende sia per gli utenti finali.

### Hai altre domande sul RAG agentico?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle sessioni di ricevimento e trovare risposte alle tue domande sugli agenti IA.

## Risorse aggiuntive

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementare la generazione aumentata dal recupero (RAG) con Azure OpenAI Service: scopri come usare i tuoi dati con Azure OpenAI Service. Questo modulo Microsoft Learn offre una guida completa all'implementazione del RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Valutazione e osservabilità in Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Che cos'è il RAG agentico | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">RAG agentico: guida completa alla generazione aumentata dal recupero basata su agenti – Notizie sulla generazione RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG agentico: potenzia il tuo RAG con la riformulazione delle query e le query autonome! Cookbook di IA open source di Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Aggiungere livelli agentici al RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Il futuro degli assistenti della conoscenza: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Come creare sistemi RAG agentici</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Usare Microsoft Foundry Agent Service per scalare i tuoi agenti IA</a>

### Articoli accademici

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: perfezionamento iterativo con auto-feedback</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: agenti linguistici con apprendimento per rinforzo verbale</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: i modelli linguistici di grandi dimensioni possono correggersi da soli tramite critiche interattive con strumenti</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Generazione aumentata dal recupero agentica: un'indagine sul RAG agentico</a>

## Test rapido di questo agente (facoltativo)

Dopo aver imparato a distribuire gli agenti nella [Lezione 16](../16-deploying-scalable-agents/README.md), puoi eseguire un test rapido del `TravelRAGAgent` di questa lezione — verificando che le sue risposte rimangano ancorate alla base di conoscenza — con [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Consulta [`tests/README.md`](../tests/README.md) per sapere come eseguirlo.

## Lezione precedente

[Schema di progettazione dell'uso degli strumenti](../04-tool-use/README.md)

## Lezione successiva

[Creare agenti IA affidabili](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->