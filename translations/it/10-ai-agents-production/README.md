# Agenti IA in produzione: osservabilità e valutazione

[![Agenti IA in produzione](../../../translated_images/it/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Man mano che gli agenti IA passano da prototipi sperimentali ad applicazioni del mondo reale, diventa importante poter comprendere il loro comportamento, monitorarne le prestazioni e valutare sistematicamente i loro output.

## Obiettivi di apprendimento

Al termine di questa lezione, saprai:
- I concetti fondamentali dell'osservabilità e della valutazione degli agenti
- Le tecniche per migliorare le prestazioni, i costi e l'efficacia degli agenti
- Cosa valutare nei tuoi agenti IA e come farlo in modo sistematico
- Come controllare i costi quando distribuisci agenti IA in produzione
- Come strumentare gli agenti creati con Microsoft Agent Framework

L'obiettivo è fornirti le conoscenze necessarie per trasformare i tuoi agenti "black box" in sistemi trasparenti, gestibili e affidabili.

_**Nota:** È importante distribuire agenti IA sicuri e affidabili. Consulta anche la lezione [Creare agenti IA affidabili](../06-building-trustworthy-agents/README.md)._

## Tracce e span

Gli strumenti di osservabilità come [Langfuse](https://langfuse.com/) o [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) rappresentano solitamente le esecuzioni degli agenti come tracce e span.

- **Trace** rappresenta un'attività completa dell'agente, dall'inizio alla fine (come la gestione di una richiesta dell'utente).
- Gli **span** sono singoli passaggi all'interno della traccia (come la chiamata a un modello linguistico o il recupero di dati).

![Albero delle tracce in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Senza osservabilità, un agente IA può sembrare una "black box": il suo stato interno e il suo ragionamento sono opachi, rendendo difficile diagnosticare i problemi o ottimizzare le prestazioni. Con l'osservabilità, gli agenti diventano "scatole di vetro", offrendo la trasparenza fondamentale per creare fiducia e garantire che funzionino come previsto. 

## Perché l'osservabilità è importante negli ambienti di produzione

Il passaggio degli agenti IA agli ambienti di produzione introduce una nuova serie di sfide e requisiti. L'osservabilità non è più un "optional", ma una funzionalità fondamentale:

*   **Debug e analisi delle cause principali**: quando un agente non funziona o produce un output imprevisto, gli strumenti di osservabilità forniscono le tracce necessarie per individuare l'origine dell'errore. Ciò è particolarmente importante negli agenti complessi, che possono prevedere più chiamate LLM, interazioni con strumenti e logica condizionale.
*   **Gestione della latenza e dei costi**: gli agenti IA si affidano spesso a LLM e ad altre API esterne, con costi calcolati per token o per chiamata. L'osservabilità consente di monitorare con precisione queste chiamate e aiuta a identificare le operazioni eccessivamente lente o costose. Ciò permette ai team di ottimizzare i prompt, scegliere modelli più efficienti o riprogettare i flussi di lavoro per gestire i costi operativi e garantire una buona esperienza utente.
*   **Fiducia, sicurezza e conformità**: in molte applicazioni è importante garantire che gli agenti si comportino in modo sicuro ed etico. L'osservabilità fornisce una traccia di controllo delle azioni e delle decisioni dell'agente. Questa può essere usata per rilevare e mitigare problemi come la prompt injection, la generazione di contenuti dannosi o la gestione impropria di informazioni personali identificabili (PII). Ad esempio, puoi esaminare le tracce per capire perché un agente ha fornito una certa risposta o usato uno specifico strumento.
*   **Cicli di miglioramento continuo**: i dati di osservabilità sono il fondamento di un processo di sviluppo iterativo. Monitorando le prestazioni degli agenti nel mondo reale, i team possono individuare aree di miglioramento, raccogliere dati per il fine-tuning dei modelli e convalidare l'impatto delle modifiche. Si crea così un ciclo di feedback in cui le informazioni raccolte in produzione tramite la valutazione online guidano la sperimentazione e il perfezionamento offline, migliorando progressivamente le prestazioni degli agenti.

## Metriche principali da monitorare

Per monitorare e comprendere il comportamento degli agenti, è necessario tenere traccia di una serie di metriche e segnali. Le metriche specifiche possono variare in base allo scopo dell'agente, ma alcune sono importanti in ogni caso.

Ecco alcune delle metriche più comuni monitorate dagli strumenti di osservabilità:

**Latenza:** quanto velocemente risponde l'agente? Tempi di attesa lunghi hanno un impatto negativo sull'esperienza utente. Dovresti misurare la latenza delle attività e dei singoli passaggi tracciando le esecuzioni dell'agente. Ad esempio, un agente che impiega 20 secondi per tutte le chiamate ai modelli potrebbe essere accelerato usando un modello più veloce o eseguendo le chiamate ai modelli in parallelo.

**Costi:** quanto costa ogni esecuzione dell'agente? Gli agenti IA si affidano a chiamate LLM fatturate per token o ad API esterne. L'uso frequente di strumenti o di più prompt può aumentare rapidamente i costi. Ad esempio, se un agente chiama un LLM cinque volte per ottenere un miglioramento marginale della qualità, devi valutare se il costo è giustificato o se puoi ridurre il numero di chiamate o usare un modello meno costoso. Il monitoraggio in tempo reale può inoltre aiutare a individuare picchi imprevisti (ad es. bug che causano cicli eccessivi di chiamate API).

**Errori delle richieste:** quante richieste non sono andate a buon fine per l'agente? Tra queste possono esserci errori API o chiamate agli strumenti non riuscite. Per rendere l'agente più robusto rispetto a questi problemi in produzione, puoi configurare meccanismi di fallback o nuovi tentativi. Ad esempio, se il provider LLM A è fuori servizio, passi al provider LLM B come soluzione di riserva.

**Feedback degli utenti:** raccogliere valutazioni dirette degli utenti fornisce informazioni preziose. Può trattarsi di valutazioni esplicite (👍pollice in su/👎pollice in giù, ⭐da 1 a 5 stelle) o commenti testuali. Un feedback costantemente negativo dovrebbe metterti in allerta, perché indica che l'agente non funziona come previsto. 

**Feedback implicito degli utenti:** i comportamenti degli utenti forniscono feedback indiretti anche senza valutazioni esplicite. Possono includere la riformulazione immediata della domanda, richieste ripetute o il clic sul pulsante per riprovare. Ad esempio, se noti che gli utenti pongono ripetutamente la stessa domanda, è segno che l'agente non funziona come previsto.

**Accuratezza:** con quale frequenza l'agente produce output corretti o desiderabili? Le definizioni di accuratezza variano (ad es. correttezza nella risoluzione di problemi, precisione nel recupero delle informazioni, soddisfazione degli utenti). Il primo passo è definire cosa significa avere successo per il tuo agente. Puoi monitorare l'accuratezza tramite controlli automatici, punteggi di valutazione o etichette di completamento delle attività. Ad esempio, contrassegnando le tracce come "riuscite" o "non riuscite". 

**Metriche di valutazione automatizzata:** puoi anche configurare valutazioni automatiche. Ad esempio, puoi usare un LLM per assegnare un punteggio all'output dell'agente e stabilire se è utile, accurato o meno. Esistono inoltre diverse librerie open source che aiutano a valutare aspetti differenti dell'agente. Ad esempio, [RAGAS](https://docs.ragas.io/) per gli agenti RAG o [LLM Guard](https://github.com/protectai/llm-guard) per rilevare linguaggio dannoso o prompt injection. 

In pratica, una combinazione di queste metriche offre la copertura migliore dello stato di un agente IA. Nel [notebook di esempio](./code_samples/10-expense_claim-demo.ipynb) di questo capitolo, ti mostreremo come appaiono queste metriche in esempi reali, ma prima vedremo come si svolge un tipico flusso di lavoro di valutazione.

## Strumenta il tuo agente

Per raccogliere i dati di tracciamento, dovrai strumentare il tuo codice. L'obiettivo è strumentare il codice dell'agente affinché generi tracce e metriche che una piattaforma di osservabilità possa acquisire, elaborare e visualizzare.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) è diventato uno standard di settore per l'osservabilità degli LLM. Fornisce un insieme di API, SDK e strumenti per generare, raccogliere ed esportare dati di telemetria. 

Esistono molte librerie di strumentazione che integrano framework per agenti esistenti e semplificano l'esportazione degli span OpenTelemetry verso uno strumento di osservabilità. Microsoft Agent Framework si integra nativamente con OpenTelemetry. Di seguito è riportato un esempio di strumentazione di un agente MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Il [notebook di esempio](./code_samples/10-expense_claim-demo.ipynb) di questo capitolo mostrerà come strumentare il tuo agente MAF.

**Creazione manuale degli span:** sebbene le librerie di strumentazione forniscano una buona base, spesso è necessario disporre di informazioni più dettagliate o personalizzate. Puoi creare manualmente gli span per aggiungere logica applicativa personalizzata. Ancora più importante, puoi arricchire gli span creati automaticamente o manualmente con attributi personalizzati (noti anche come tag o metadati). Questi attributi possono includere dati specifici dell'attività, calcoli intermedi o qualsiasi contesto utile per il debug o l'analisi, come `user_id`, `session_id` o `model_version`.

Esempio di creazione manuale di tracce e span con [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Valutazione degli agenti

L'osservabilità ci fornisce metriche, mentre la valutazione è il processo di analisi di questi dati (e di esecuzione di test) per determinare le prestazioni di un agente IA e come migliorarle. In altre parole, una volta ottenute tracce e metriche, come puoi usarle per giudicare l'agente e prendere decisioni? 

La valutazione regolare è importante perché gli agenti IA sono spesso non deterministici e possono evolversi (a causa di aggiornamenti o cambiamenti nel comportamento del modello): senza valutazione, non sapresti se il tuo "agente intelligente" sta davvero svolgendo bene il suo lavoro o se le sue prestazioni sono peggiorate.

Esistono due categorie di valutazione per gli agenti IA: **valutazione online** e **valutazione offline**. Entrambe sono utili e si completano a vicenda. In genere iniziamo con la valutazione offline, poiché rappresenta il passaggio minimo necessario prima di distribuire qualsiasi agente.

### Valutazione offline

![Elementi del dataset in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Consiste nel valutare l'agente in un ambiente controllato, in genere usando dataset di test e non richieste di utenti in tempo reale. Si usano dataset selezionati in cui si conosce l'output previsto o il comportamento corretto, e poi si esegue l'agente su di essi. 

Ad esempio, se hai creato un agente per risolvere problemi matematici espressi a parole, potresti disporre di un [dataset di test](https://huggingface.co/datasets/openai/gsm8k) con 100 problemi di cui conosci le risposte. La valutazione offline viene spesso eseguita durante lo sviluppo (e può far parte delle pipeline CI/CD) per verificare i miglioramenti o prevenire regressioni. Il vantaggio è che è **ripetibile e consente di ottenere metriche di accuratezza chiare, poiché si dispone della verità di riferimento**. Puoi anche simulare le richieste degli utenti e confrontare le risposte dell'agente con quelle ideali, oppure usare metriche automatiche come descritto sopra. 

La sfida principale della valutazione offline consiste nel garantire che il dataset di test sia completo e rimanga pertinente: l'agente potrebbe funzionare bene su un insieme di test fisso, ma incontrare in produzione richieste molto diverse. Pertanto, dovresti aggiornare i set di test con nuovi casi limite ed esempi che riflettano situazioni reali​. È utile combinare piccoli casi di "smoke test" con insiemi di valutazione più ampi: i set piccoli servono per verifiche rapide, mentre quelli più grandi forniscono metriche di prestazione più ampie​.

### Valutazione online 

![Panoramica delle metriche di osservabilità](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Si riferisce alla valutazione dell'agente in un ambiente reale, ovvero durante l'effettivo utilizzo in produzione. La valutazione online prevede il monitoraggio continuo delle prestazioni dell'agente nelle interazioni reali con gli utenti e l'analisi dei risultati. 

Ad esempio, potresti monitorare i tassi di successo, i punteggi di soddisfazione degli utenti o altre metriche sul traffico in tempo reale. Il vantaggio della valutazione online è che **rileva aspetti che potresti non prevedere in un ambiente di laboratorio**: puoi osservare nel tempo la deriva del modello (se l'efficacia dell'agente diminuisce al variare dei modelli di input) e individuare richieste o situazioni impreviste, non presenti nei dati di test​. Fornisce un quadro realistico del comportamento dell'agente nelle condizioni reali. 

La valutazione online spesso prevede la raccolta di feedback impliciti ed espliciti degli utenti, come discusso, e possibilmente l'esecuzione di test shadow o test A/B (in cui una nuova versione dell'agente viene eseguita in parallelo per confrontarla con quella precedente). La sfida consiste nel fatto che può essere difficile ottenere etichette o punteggi affidabili per le interazioni in tempo reale: potresti doverti affidare al feedback degli utenti o a metriche successive (ad esempio, se l'utente ha fatto clic sul risultato). 

### Combinare le due valutazioni

Le valutazioni online e offline non si escludono a vicenda; al contrario, sono fortemente complementari. Le informazioni ottenute dal monitoraggio online (ad es. nuovi tipi di richieste degli utenti a cui l'agente risponde male) possono essere usate per ampliare e migliorare i dataset di test offline. Al contrario, gli agenti che ottengono buoni risultati nei test offline possono essere distribuiti con maggiore sicurezza e monitorati online. 

Molti team adottano infatti un ciclo:

_valutazione offline -> distribuzione -> monitoraggio online -> raccolta di nuovi casi di errore -> aggiunta al dataset offline -> perfezionamento dell'agente -> ripetizione_.

## Problemi comuni

Quando distribuisci agenti IA in produzione, potresti incontrare diverse difficoltà. Ecco alcuni problemi comuni e le relative possibili soluzioni:

| **Problema**    | **Possibile soluzione**   |
| ------------- | ------------------ |
| L'agente IA non esegue le attività in modo coerente | - Perfeziona il prompt fornito all'agente IA; chiarisci gli obiettivi.<br>- Individua i casi in cui suddividere le attività in sottoattività e affidarle a più agenti può essere utile. |
| L'agente IA entra in cicli continui  | - Definisci chiaramente le condizioni di terminazione, affinché l'agente sappia quando interrompere il processo.<br>- Per le attività complesse che richiedono ragionamento e pianificazione, usa un modello più grande, specializzato in attività di ragionamento. |
| Le chiamate agli strumenti dell'agente IA non funzionano bene   | - Testa e convalida l'output dello strumento al di fuori del sistema dell'agente.<br>- Perfeziona i parametri, i prompt e i nomi degli strumenti definiti.  |
| Il sistema multi-agente non funziona in modo coerente | - Perfeziona i prompt forniti a ciascun agente per assicurarti che siano specifici e distinti tra loro.<br>- Crea un sistema gerarchico usando un agente "router" o controller per determinare quale agente sia quello corretto. |

Molti di questi problemi possono essere individuati più efficacemente implementando l'osservabilità. Le tracce e le metriche di cui abbiamo parlato in precedenza aiutano a individuare con precisione i punti del flusso di lavoro dell'agente in cui si verificano i problemi, rendendo il debug e l'ottimizzazione molto più efficienti.

## Gestione dei costi

Ecco alcune strategie per gestire i costi della distribuzione degli agenti IA in produzione:

**Usare modelli più piccoli:** i Small Language Models (SLM) possono ottenere buoni risultati in determinati casi d'uso agentici e ridurre significativamente i costi. Come accennato in precedenza, creare un sistema di valutazione per determinare e confrontare le prestazioni rispetto ai modelli più grandi è il modo migliore per capire quanto bene si comporterà un SLM nel tuo caso d'uso. Valuta l'utilizzo degli SLM per attività più semplici, come la classificazione delle intenzioni o l'estrazione dei parametri, riservando invece i modelli più grandi ai ragionamenti complessi.

**Usare un modello router:** una strategia simile consiste nell'utilizzare una varietà di modelli e dimensioni. Puoi usare un LLM/SLM o una funzione serverless per instradare le richieste in base alla complessità verso i modelli più adatti. Questo aiuta anche a ridurre i costi, garantendo al contempo le prestazioni necessarie per le attività corrette. Ad esempio, instrada le query semplici verso modelli più piccoli e veloci e usa i costosi modelli di grandi dimensioni solo per le attività di ragionamento complesse.

**Memorizzare nella cache le risposte:** individuare le richieste e le attività comuni e fornire le risposte prima che passino attraverso il sistema agentico è un buon modo per ridurre il volume di richieste simili. Puoi anche implementare un flusso per determinare quanto una richiesta sia simile a quelle memorizzate nella cache, utilizzando modelli di IA più basilari. Questa strategia può ridurre significativamente i costi per le domande frequenti o i flussi di lavoro comuni.

## Vediamo come funziona nella pratica

Per eseguire il [notebook di valutazione Foundry](./code_samples/10-python-agent-framework.ipynb), completa la [configurazione del corso](../00-course-setup/README.md#verify-your-setup). Il relativo valutatore usa la stessa distribuzione del modello e non richiede un servizio di telemetria esterno.

Nel [notebook di esempio di questa sezione](./code_samples/10-expense_claim-demo.ipynb), vedremo esempi di come utilizzare gli strumenti di osservabilità per monitorare e valutare il nostro agente.


### Hai altre domande sugli agenti IA in produzione?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle sessioni di ricevimento e ottenere risposte alle tue domande sugli agenti IA.

## Lezione precedente

[Metacognition Design Pattern](../09-metacognition/README.md)

## Lezione successiva

[Protocolli agentici](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->