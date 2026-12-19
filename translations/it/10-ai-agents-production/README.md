# Agenti IA in produzione: osservabilità e valutazione

[![Agenti IA in produzione](../../../translated_images/it/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Man mano che gli agenti IA passano da prototipi sperimentali ad applicazioni reali, diventa importante poter comprenderne il comportamento, monitorarne le prestazioni e valutare sistematicamente i risultati.

## Obiettivi di apprendimento

Al termine di questa lezione, saprai/comprendere:
- I concetti fondamentali di osservabilità e valutazione degli agenti
- Le tecniche per migliorare le prestazioni, i costi e l'efficacia degli agenti
- Cosa valutare nei tuoi agenti IA e come farlo sistematicamente
- Come controllare i costi quando distribuisci agenti IA in produzione
- Come strumentare gli agenti creati con Microsoft Agent Framework

L'obiettivo è fornirti le conoscenze necessarie per trasformare i tuoi agenti «scatola nera» in sistemi trasparenti, gestibili e affidabili.

_**Nota:** È importante distribuire agenti IA sicuri e affidabili. Consulta anche la lezione [Creare agenti IA affidabili](../06-building-trustworthy-agents/README.md) .._

## Tracce e span

Gli strumenti di osservabilità come [Langfuse](https://langfuse.com/) o [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) rappresentano solitamente le esecuzioni degli agenti come tracce e span.

- **Traccia** rappresenta un'attività completa dell'agente, dall'inizio alla fine (ad esempio, la gestione di una richiesta dell'utente).
- **Gli span** sono singoli passaggi all'interno della traccia (come la chiamata a un modello linguistico o il recupero di dati).

![Albero delle tracce in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Senza osservabilità, un agente IA può sembrare una «scatola nera»: il suo stato interno e il suo ragionamento sono opachi, rendendo difficile diagnosticare i problemi o ottimizzare le prestazioni. Con l'osservabilità, gli agenti diventano «scatole di vetro», offrendo una trasparenza fondamentale per creare fiducia e assicurarsi che funzionino come previsto. 

## Perché l'osservabilità è importante negli ambienti di produzione

Il passaggio degli agenti IA agli ambienti di produzione comporta una nuova serie di sfide e requisiti. L'osservabilità non è più un semplice «optional», ma una funzionalità fondamentale:

*   **Debug e analisi delle cause alla radice**: Quando un agente si blocca o produce un risultato imprevisto, gli strumenti di osservabilità forniscono le tracce necessarie per individuare l'origine dell'errore. Ciò è particolarmente importante per gli agenti complessi, che possono coinvolgere più chiamate agli LLM, interazioni con strumenti e logica condizionale.
*   **Gestione della latenza e dei costi**: Gli agenti IA spesso si affidano agli LLM e ad altre API esterne, fatturati per token o per chiamata. L'osservabilità consente di monitorare con precisione queste chiamate, aiutando a identificare le operazioni eccessivamente lente o costose. In questo modo, i team possono ottimizzare i prompt, scegliere modelli più efficienti o riprogettare i flussi di lavoro per gestire i costi operativi e garantire una buona esperienza utente.
*   **Fiducia, sicurezza e conformità**: In molte applicazioni è importante assicurarsi che gli agenti si comportino in modo sicuro ed etico. L'osservabilità fornisce una traccia di controllo delle azioni e delle decisioni dell'agente. Può essere utilizzata per rilevare e mitigare problemi come la prompt injection, la generazione di contenuti dannosi o la gestione impropria di informazioni personali identificabili (PII). Ad esempio, puoi esaminare le tracce per capire perché un agente ha fornito una determinata risposta o utilizzato uno specifico strumento.
*   **Cicli di miglioramento continuo**: I dati di osservabilità costituiscono la base di un processo di sviluppo iterativo. Monitorando le prestazioni degli agenti nel mondo reale, i team possono individuare aree da migliorare, raccogliere dati per ottimizzare i modelli e convalidare l'impatto delle modifiche. Si crea così un ciclo di feedback in cui gli approfondimenti ottenuti dalla valutazione online in produzione orientano la sperimentazione e il perfezionamento offline, migliorando progressivamente le prestazioni degli agenti.

## Metriche chiave da monitorare

Per monitorare e comprendere il comportamento degli agenti, è necessario rilevare una serie di metriche e segnali. Le metriche specifiche possono variare a seconda dello scopo dell'agente, ma alcune sono importanti in ogni caso.

Ecco alcune delle metriche più comuni monitorate dagli strumenti di osservabilità:

**Latenza:** Quanto velocemente risponde l'agente? Tempi di attesa prolungati compromettono l'esperienza utente. Dovresti misurare la latenza delle attività e dei singoli passaggi tracciando le esecuzioni degli agenti. Ad esempio, un agente che impiega 20 secondi per tutte le chiamate ai modelli potrebbe essere velocizzato utilizzando un modello più rapido o eseguendo le chiamate ai modelli in parallelo.

**Costi:** Quanto costa ogni esecuzione dell'agente? Gli agenti IA si affidano a chiamate agli LLM, fatturate per token, o ad API esterne. L'uso frequente degli strumenti o di prompt multipli può far aumentare rapidamente i costi. Ad esempio, se un agente chiama un LLM cinque volte per un miglioramento marginale della qualità, devi valutare se il costo è giustificato o se puoi ridurre il numero di chiamate o utilizzare un modello meno costoso. Il monitoraggio in tempo reale può anche aiutare a individuare aumenti imprevisti (ad esempio, bug che causano cicli API eccessivi).

**Errori delle richieste:** Quante richieste non è riuscito a gestire l'agente? Possono includere errori API o chiamate agli strumenti non riuscite. Per rendere il tuo agente più robusto in produzione, puoi configurare procedure di fallback o tentativi di ripetizione. Ad esempio, se il provider LLM A è fuori servizio, puoi passare al provider LLM B come soluzione di riserva.

**Feedback degli utenti:** La raccolta di valutazioni dirette degli utenti fornisce informazioni preziose. Può includere valutazioni esplicite (👍 pollice in su/👎 pollice in giù, ⭐ da 1 a 5 stelle) o commenti testuali. Un feedback costantemente negativo dovrebbe metterti in allerta, perché indica che l'agente non funziona come previsto. 

**Feedback implicito degli utenti:** I comportamenti degli utenti forniscono un feedback indiretto anche in assenza di valutazioni esplicite. Può includere riformulazioni immediate delle domande, richieste ripetute o il clic sul pulsante per riprovare. Ad esempio, se noti che gli utenti pongono ripetutamente la stessa domanda, significa che l'agente non funziona come previsto.

**Accuratezza:** Con quale frequenza l'agente produce risultati corretti o desiderabili? Le definizioni di accuratezza variano (ad esempio, correttezza nella risoluzione dei problemi, accuratezza nel recupero delle informazioni, soddisfazione degli utenti). Il primo passo è definire cosa significa avere successo per il tuo agente. Puoi monitorare l'accuratezza tramite controlli automatizzati, punteggi di valutazione o etichette di completamento delle attività. Ad esempio, contrassegnando le tracce come «riuscita» o «non riuscita». 

**Metriche di valutazione automatizzate:** Puoi anche configurare valutazioni automatizzate. Ad esempio, puoi usare un LLM per assegnare un punteggio al risultato dell'agente, per stabilire se è utile, accurato o meno. Esistono anche diverse librerie open source che consentono di valutare aspetti diversi dell'agente. Ad esempio, [RAGAS](https://docs.ragas.io/) per gli agenti RAG oppure [LLM Guard](https://github.com/protectai/llm-guard) per rilevare linguaggio dannoso o prompt injection. 

In pratica, una combinazione di queste metriche offre la panoramica più completa sullo stato di un agente IA. In questo capitolo, il [notebook di esempio](./code_samples/10-expense_claim-demo.ipynb)mostrerà come si presentano queste metriche in esempi reali; prima, però, vedremo come si svolge un tipico flusso di lavoro di valutazione.

## Strumenta il tuo agente

Per raccogliere dati di tracciamento, dovrai strumentare il tuo codice. L'obiettivo è strumentare il codice dell'agente affinché generi tracce e metriche che una piattaforma di osservabilità possa acquisire, elaborare e visualizzare.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) è diventato uno standard di settore per l'osservabilità degli LLM. Fornisce un insieme di API, SDK e strumenti per generare, raccogliere ed esportare dati di telemetria. 

Esistono molte librerie di strumentazione che integrano i framework per agenti esistenti e semplificano l'esportazione degli span OpenTelemetry verso uno strumento di osservabilità. Microsoft Agent Framework si integra nativamente con OpenTelemetry. Di seguito è riportato un esempio di strumentazione di un agente MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Il [notebook di esempio](./code_samples/10-expense_claim-demo.ipynb) di questo capitolo mostrerà come strumentare il tuo agente MAF.

**Creazione manuale degli span:** Le librerie di strumentazione forniscono una buona base, ma spesso servono informazioni più dettagliate o personalizzate. Puoi creare manualmente gli span per aggiungere una logica applicativa personalizzata. Ancora più importante, puoi arricchire gli span creati automaticamente o manualmente con attributi personalizzati (noti anche come tag o metadati). Questi attributi possono includere dati specifici dell'attività, calcoli intermedi o qualsiasi contesto utile per il debug o l'analisi, come `user_id`, `session_id`, oppure `model_version`.

Esempio di creazione manuale di tracce e span con l' [SDK Python di Langfuse](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Valutazione degli agenti

L'osservabilità ci fornisce metriche, mentre la valutazione è il processo di analisi di questi dati (e di esecuzione di test) per determinare il rendimento di un agente IA e come migliorarlo. In altre parole, una volta raccolte tracce e metriche, come le usi per valutare l'agente e prendere decisioni? 

La valutazione regolare è importante perché gli agenti IA sono spesso non deterministici e possono evolvere (a seguito di aggiornamenti o di derive nel comportamento del modello) : senza valutazione, non sapresti se il tuo «agente intelligente» sta davvero svolgendo bene il suo compito o se le sue prestazioni sono peggiorate.

Esistono due categorie di valutazione per gli agenti IA: **valutazione online** e **valutazione offline**. Entrambe sono utili e si completano a vicenda. Di solito iniziamo con la valutazione offline, poiché è il passaggio minimo necessario prima di distribuire qualsiasi agente.

### Valutazione offline

![Elementi del set di dati in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Consiste nel valutare l'agente in un ambiente controllato, in genere utilizzando set di dati di test e non richieste di utenti reali. Si utilizzano set di dati selezionati, per i quali si conoscono i risultati attesi o il comportamento corretto, e poi si esegue l'agente su di essi. 

Ad esempio, se hai creato un agente per risolvere problemi matematici formulati a parole, potresti avere un [set di dati di test](https://huggingface.co/datasets/openai/gsm8k) composto da 100 problemi con risposte note. La valutazione offline viene spesso svolta durante lo sviluppo (e può essere inclusa nelle pipeline CI/CD) per verificare i miglioramenti o prevenire regressioni. Il vantaggio è che è **ripetibile e permette di ottenere metriche di accuratezza chiare, poiché si dispone dei risultati attesi**. Potresti anche simulare le richieste degli utenti e confrontare le risposte dell'agente con quelle ideali, oppure utilizzare metriche automatizzate come descritto sopra. 

La sfida principale della valutazione offline consiste nell'assicurarsi che il set di dati di test sia completo e rimanga pertinente: l'agente potrebbe funzionare bene su un insieme di test fisso, ma ricevere in produzione richieste molto diverse. Pertanto, dovresti aggiornare i set di test con nuovi casi limite ed esempi che riflettano le situazioni del mondo reale. È utile combinare piccoli casi di «smoke test» con set di valutazione più ampi: i primi per controlli rapidi, i secondi per metriche di prestazione più complete.

### Valutazione online 

![Panoramica delle metriche di osservabilità](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Si riferisce alla valutazione dell'agente in un ambiente reale, cioè durante l'effettivo utilizzo in produzione. La valutazione online consiste nel monitorare le prestazioni dell'agente nelle interazioni reali con gli utenti e nell'analizzarne continuamente i risultati. 

Ad esempio, potresti monitorare i tassi di successo, i punteggi di soddisfazione degli utenti o altre metriche sul traffico reale. Il vantaggio della valutazione online è che **rileva aspetti che potresti non aver previsto in un ambiente di laboratorio** : puoi osservare nel tempo la deriva del modello (se l'efficacia dell'agente diminuisce al variare degli schemi di input) e individuare richieste o situazioni impreviste che non erano presenti nei dati di test. Fornisce un quadro fedele del comportamento dell'agente nel mondo reale. 

La valutazione online spesso comporta la raccolta di feedback impliciti ed espliciti degli utenti, come già detto, ed eventualmente l'esecuzione di test in modalità shadow o test A/B (in cui una nuova versione dell'agente viene eseguita in parallelo per confrontarla con la precedente). La difficoltà consiste nell'ottenere etichette o punteggi affidabili per le interazioni in tempo reale: potresti dover fare affidamento sul feedback degli utenti o su metriche successive (ad esempio, se l'utente ha fatto clic sul risultato). 

### Combinare i due approcci

Le valutazioni online e offline non si escludono a vicenda: sono altamente complementari. Gli approfondimenti ottenuti dal monitoraggio online (ad esempio, nuovi tipi di richieste degli utenti con cui l'agente ha prestazioni scarse) possono essere utilizzati per ampliare e migliorare i set di dati di test offline. Al contrario, gli agenti che ottengono buoni risultati nei test offline possono essere distribuiti con maggiore sicurezza e monitorati online. 

Infatti, molti team adottano un ciclo: 

_valutazione offline -> distribuzione -> monitoraggio online -> raccolta di nuovi casi di errore -> aggiunta al set di dati offline -> perfezionamento dell'agente -> ripetizione_.

## Problemi comuni

Quando distribuisci agenti IA in produzione, potresti incontrare diverse difficoltà. Ecco alcuni problemi comuni e le relative soluzioni possibili:

| **Problema**    | **Soluzione possibile**   |
| ------------- | ------------------ |
| L'agente IA non svolge le attività in modo coerente | - Perfeziona il prompt fornito all'agente IA e definisci chiaramente gli obiettivi.<br>- Individua i casi in cui suddividere le attività in sottoattività e affidarle a più agenti può essere utile. |
| L'agente IA entra in cicli continui  | - Definisci chiaramente le condizioni di terminazione affinché l'agente sappia quando interrompere il processo.<br>- Per le attività complesse che richiedono ragionamento e pianificazione, utilizza un modello più grande, specializzato in attività di ragionamento. |
| Le chiamate agli strumenti dell'agente IA non funzionano bene   | - Verifica e convalida il risultato dello strumento al di fuori del sistema dell'agente.<br>- Perfeziona i parametri definiti, i prompt e i nomi degli strumenti.  |
| Il sistema multiagente non funziona in modo coerente | - Perfeziona i prompt forniti a ciascun agente, assicurandoti che siano specifici e distinti gli uni dagli altri.<br>- Crea un sistema gerarchico utilizzando un agente di «instradamento» o di controllo per determinare quale agente sia più adatto. |

Molti di questi problemi possono essere individuati più facilmente grazie all'osservabilità. Le tracce e le metriche descritte in precedenza aiutano a identificare con precisione il punto del flusso di lavoro dell'agente in cui si verificano i problemi, rendendo il debug e l'ottimizzazione molto più efficienti.

## Gestione dei costi

Ecco alcune strategie per gestire i costi della distribuzione degli agenti IA in produzione:

**Usare modelli più piccoli:** Modelli linguistici piccoli (SLM) possono offrire buone prestazioni in determinati casi d’uso agentici e ridurre notevolmente i costi. Come accennato in precedenza, creare un sistema di valutazione per determinare e confrontare le prestazioni rispetto a modelli più grandi è il modo migliore per capire quanto bene un SLM funzionerà nel tuo caso d’uso. Valuta l’utilizzo degli SLM per attività più semplici, come la classificazione dell’intento o l’estrazione di parametri, riservando i modelli più grandi al ragionamento complesso.

**Usare un modello router:** Una strategia simile consiste nell’utilizzare una varietà di modelli di dimensioni diverse. Puoi usare un LLM/un SLM o una funzione serverless per instradare le richieste in base alla complessità verso i modelli più adatti. Questo aiuterà anche a ridurre i costi, garantendo al contempo prestazioni adeguate per le attività giuste. Ad esempio, instrada le query semplici verso modelli più piccoli e veloci e usa i costosi modelli di grandi dimensioni solo per le attività di ragionamento complesse.

**Memorizzare nella cache le risposte:** Individuare le richieste e le attività ricorrenti e fornire le risposte prima che passino attraverso il sistema agentico è un buon modo per ridurre il volume di richieste simili. Puoi anche implementare un flusso per determinare quanto una richiesta sia simile a quelle memorizzate nella cache, usando modelli di IA più semplici. Questa strategia può ridurre notevolmente i costi per le domande frequenti o i flussi di lavoro comuni.

## Vediamo come funziona nella pratica

Per eseguire il [notebook di valutazione di Foundry](./code_samples/10-python-agent-framework.ipynb), completa la [configurazione del corso](../00-course-setup/README.md#verify-your-setup). Il relativo valutatore usa la stessa distribuzione del modello e non richiede un servizio di telemetria esterno.

Nel [notebook di esempio di questa sezione](./code_samples/10-expense_claim-demo.ipynb), vedremo esempi di come usare gli strumenti di osservabilità per monitorare e valutare il nostro agente.


### Hai altre domande sugli agenti IA in produzione?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle sessioni di ricevimento e ricevere risposte alle tue domande sugli agenti IA.

## Pronto per la distribuzione?

Ora sai come osservare un agente tramite tracce, span e metriche e come valutarlo offline e online. Queste idee vengono sviluppate nelle lezioni successive, inclusa la Lezione 16, dedicata alla distribuzione su larga scala. Per un corso separato e completo, dall’inizio alla fine, che riunisce le pratiche di produzione applicandole a un unico agente, esplora:

**[Creare agenti IA da zero alla produzione](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** è pensato per essere seguito in ordine, usando un unico esempio: un agente per l’onboarding degli **sviluppatori**. L’agente viene accompagnato lungo l’intero ciclo di vita:

- **Progettazione**, poi **creazione** con Microsoft Agent Framework.
- **Valutazione** in Microsoft Foundry, applicando le idee di valutazione offline e online presentate in questa lezione.
- **Distribuzione** come agente ospitato e preparazione alla produzione: governance, memoria, una cassetta degli attrezzi basata su MCP e A2A.

Questo corso introduce i concetti di produzione nel corso di più lezioni; Zero To Production li riunisce invece in un percorso completo, dall’inizio alla fine, con un unico agente.

## Lezione precedente

[Schema di progettazione della metacognizione](../09-metacognition/README.md)

## Lezione successiva

[Protocolli agentici](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->