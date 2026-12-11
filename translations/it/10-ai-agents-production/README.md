# Agenti IA in produzione: osservabilità e valutazione

[![Agenti IA in produzione](../../../translated_images/it/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Man mano che gli agenti IA passano da prototipi sperimentali ad applicazioni reali, diventa importante poter comprenderne il comportamento, monitorarne le prestazioni e valutare sistematicamente i risultati.

## Obiettivi di apprendimento

Al termine di questa lezione, saprai/comprendere:
- I concetti fondamentali di osservabilità e valutazione degli agenti
- Tecniche per migliorare prestazioni, costi ed efficacia degli agenti
- Cosa valutare nei tuoi agenti IA e come farlo sistematicamente
- Come controllare i costi quando distribuisci gli agenti IA in produzione
- Come strumentare gli agenti creati con Microsoft Agent Framework

L'obiettivo è fornirti le conoscenze necessarie per trasformare i tuoi agenti «scatola nera» in sistemi trasparenti, gestibili e affidabili.

_**Nota:** È importante distribuire agenti IA sicuri e affidabili. Dai un'occhiata anche alla lezione [Creare agenti IA affidabili](../06-building-trustworthy-agents/README.md) .._

## Tracce e span

Gli strumenti di osservabilità come [Langfuse](https://langfuse.com/) o [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) rappresentano solitamente le esecuzioni degli agenti come tracce e span.

- **Traccia** rappresenta un'attività completa dell'agente, dall'inizio alla fine (come gestire una richiesta dell'utente).
- **Gli span** sono singoli passaggi all'interno della traccia (come chiamare un modello linguistico o recuperare dati).

![Albero delle tracce in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Senza osservabilità, un agente IA può sembrare una «scatola nera»: il suo stato interno e il suo ragionamento sono opachi, rendendo difficile diagnosticare i problemi o ottimizzarne le prestazioni. Con l'osservabilità, gli agenti diventano «scatole di vetro» e offrono la trasparenza fondamentale per creare fiducia e assicurarsi che funzionino come previsto. 

## Perché l'osservabilità è importante negli ambienti di produzione

Il passaggio degli agenti IA agli ambienti di produzione introduce una nuova serie di sfide e requisiti. L'osservabilità non è più un «optional», ma una funzionalità fondamentale:

*   **Debug e analisi delle cause principali**: Quando un agente non funziona o produce un risultato imprevisto, gli strumenti di osservabilità forniscono le tracce necessarie per individuare l'origine dell'errore. Questo è particolarmente importante per gli agenti complessi, che possono prevedere più chiamate LLM, interazioni con strumenti e logica condizionale.
*   **Gestione della latenza e dei costi**: Gli agenti IA si affidano spesso a LLM e ad altre API esterne, con costi addebitati per token o per chiamata. L'osservabilità consente di monitorare queste chiamate con precisione, aiutando a individuare le operazioni eccessivamente lente o costose. In questo modo, i team possono ottimizzare i prompt, scegliere modelli più efficienti o riprogettare i flussi di lavoro per gestire i costi operativi e garantire una buona esperienza utente.
*   **Fiducia, sicurezza e conformità**: In molte applicazioni è importante assicurarsi che gli agenti si comportino in modo sicuro ed etico. L'osservabilità fornisce una traccia di controllo delle azioni e delle decisioni degli agenti. Può essere usata per rilevare e mitigare problemi come l'iniezione di prompt, la generazione di contenuti dannosi o la gestione impropria di informazioni personali identificabili (PII). Ad esempio, puoi esaminare le tracce per capire perché un agente ha fornito una determinata risposta o ha utilizzato uno specifico strumento.
*   **Cicli di miglioramento continuo**: I dati di osservabilità sono il fondamento di un processo di sviluppo iterativo. Monitorando le prestazioni degli agenti nel mondo reale, i team possono individuare aree da migliorare, raccogliere dati per la messa a punto dei modelli e convalidare l'impatto delle modifiche. Si crea così un ciclo di feedback in cui le informazioni ricavate dalla valutazione online in produzione orientano la sperimentazione e il perfezionamento offline, migliorando progressivamente le prestazioni degli agenti.

## Metriche chiave da monitorare

Per monitorare e comprendere il comportamento degli agenti, è necessario tenere traccia di una serie di metriche e segnali. Le metriche specifiche possono variare in base allo scopo dell'agente, ma alcune sono importanti in ogni caso.

Ecco alcune delle metriche più comuni monitorate dagli strumenti di osservabilità:

**Latenza:** Quanto rapidamente risponde l'agente? Tempi di attesa lunghi hanno un impatto negativo sull'esperienza utente. Dovresti misurare la latenza delle attività e dei singoli passaggi tracciando le esecuzioni degli agenti. Ad esempio, un agente che impiega 20 secondi per tutte le chiamate ai modelli potrebbe essere velocizzato usando un modello più rapido o eseguendo le chiamate ai modelli in parallelo.

**Costi:** Qual è il costo per esecuzione dell'agente? Gli agenti IA si affidano a chiamate LLM, fatturate per token, o ad API esterne. L'uso frequente degli strumenti o di più prompt può far aumentare rapidamente i costi. Ad esempio, se un agente chiama un LLM cinque volte per ottenere un miglioramento marginale della qualità, devi valutare se il costo è giustificato o se puoi ridurre il numero di chiamate o usare un modello meno costoso. Il monitoraggio in tempo reale può inoltre aiutare a individuare aumenti imprevisti (ad esempio, bug che causano cicli API eccessivi).

**Errori delle richieste:** Quante richieste non è riuscito a gestire l'agente? Possono includere errori API o chiamate agli strumenti non riuscite. Per rendere l'agente più robusto in produzione, puoi configurare meccanismi di fallback o tentativi ripetuti. Ad esempio, se il provider LLM A non è disponibile, puoi passare al provider LLM B come soluzione di riserva.

**Feedback degli utenti:** Raccogliere valutazioni dirette degli utenti fornisce informazioni preziose. Possono includere valutazioni esplicite (👍pollice in su/👎pollice in giù, ⭐da 1 a 5 stelle) o commenti testuali. Un feedback negativo costante dovrebbe essere un campanello d'allarme, perché indica che l'agente non funziona come previsto. 

**Feedback implicito degli utenti:** I comportamenti degli utenti forniscono un feedback indiretto anche in assenza di valutazioni esplicite. Possono includere riformulazioni immediate delle domande, richieste ripetute o clic sul pulsante per riprovare. Ad esempio, se noti che gli utenti pongono ripetutamente la stessa domanda, significa che l'agente non funziona come previsto.

**Precisione:** Con quale frequenza l'agente produce risultati corretti o desiderabili? La definizione di precisione varia (ad esempio, correttezza nella risoluzione dei problemi, precisione nel recupero delle informazioni, soddisfazione degli utenti). Il primo passo è definire cosa significa avere successo per il tuo agente. Puoi monitorare la precisione tramite controlli automatizzati, punteggi di valutazione o etichette di completamento delle attività. Ad esempio, contrassegnando le tracce come «riuscite» o «non riuscite». 

**Metriche di valutazione automatizzata:** Puoi anche configurare valutazioni automatizzate. Ad esempio, puoi usare un LLM per assegnare un punteggio al risultato dell'agente, per esempio per stabilire se è utile e accurato. Esistono inoltre diverse librerie open source che consentono di valutare vari aspetti dell'agente. Ad esempio, [RAGAS](https://docs.ragas.io/) per gli agenti RAG o [LLM Guard](https://github.com/protectai/llm-guard) per rilevare linguaggio dannoso o iniezioni di prompt. 

In pratica, una combinazione di queste metriche offre la visione più completa dello stato di un agente IA. In questo capitolo, nel [notebook di esempio](./code_samples/10-expense_claim-demo.ipynb), vedremo come si presentano queste metriche in esempi reali; prima, però, impareremo come funziona un tipico flusso di valutazione.

## Strumenta il tuo agente

Per raccogliere i dati di tracciamento, dovrai strumentare il codice. L'obiettivo è strumentare il codice dell'agente affinché generi tracce e metriche che possano essere acquisiti, elaborati e visualizzati da una piattaforma di osservabilità.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) si è affermato come standard di settore per l'osservabilità degli LLM. Fornisce un insieme di API, SDK e strumenti per generare, raccogliere ed esportare dati di telemetria. 

Esistono molte librerie di strumentazione che integrano i framework per agenti esistenti e semplificano l'esportazione degli span OpenTelemetry verso uno strumento di osservabilità. Microsoft Agent Framework si integra nativamente con OpenTelemetry. Ecco un esempio di strumentazione di un agente MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Il [notebook di esempio](./code_samples/10-expense_claim-demo.ipynb) di questo capitolo mostrerà come strumentare il tuo agente MAF.

**Creazione manuale degli span:** Le librerie di strumentazione forniscono una buona base, ma spesso sono necessarie informazioni più dettagliate o personalizzate. Puoi creare manualmente degli span per aggiungere logica applicativa personalizzata. Ancora più importante, puoi arricchire gli span creati automaticamente o manualmente con attributi personalizzati (noti anche come tag o metadati). Questi attributi possono includere dati specifici dell'azienda, calcoli intermedi o qualsiasi contesto utile per il debug o l'analisi, come `user_id`, `session_id`, oppure `model_version`.

Esempio di creazione manuale di tracce e span con l'SDK Python di [Langfuse](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Valutazione degli agenti

L'osservabilità ci fornisce metriche, ma la valutazione è il processo di analisi di questi dati (e di esecuzione di test) per determinare le prestazioni di un agente IA e come migliorarle. In altre parole, una volta ottenute tracce e metriche, come puoi usarle per giudicare l'agente e prendere decisioni? 

La valutazione regolare è importante perché gli agenti IA sono spesso non deterministici e possono evolversi (in seguito ad aggiornamenti o a cambiamenti nel comportamento del modello) : senza valutazione, non sapresti se il tuo «agente intelligente» sta davvero svolgendo bene il suo compito o se le sue prestazioni sono peggiorate.

Esistono due categorie di valutazione per gli agenti IA: **valutazione online** e **valutazione offline**. Entrambe sono utili e si completano a vicenda. Di solito iniziamo con la valutazione offline, che è il passaggio minimo necessario prima di distribuire qualsiasi agente.

### Valutazione offline

![Elementi del set di dati in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Consiste nel valutare l'agente in un ambiente controllato, in genere usando set di dati di test anziché richieste di utenti reali. Si usano set di dati curati, per i quali si conoscono il risultato atteso o il comportamento corretto, e poi si esegue l'agente su di essi. 

Ad esempio, se hai creato un agente per risolvere problemi matematici espressi a parole, potresti avere un [set di dati di test](https://huggingface.co/datasets/openai/gsm8k) di 100 problemi con risposte note. La valutazione offline viene spesso eseguita durante lo sviluppo (e può far parte delle pipeline/CI/CD) per verificare i miglioramenti o prevenire regressioni. Il vantaggio è che è **ripetibile e consente di ottenere metriche di precisione chiare, poiché si dispone dei risultati corretti di riferimento**. Puoi anche simulare le richieste degli utenti e confrontare le risposte dell'agente con quelle ideali, oppure usare le metriche automatizzate descritte sopra. 

La sfida principale della valutazione offline è assicurarsi che il set di dati di test sia completo e rimanga pertinente: l'agente potrebbe funzionare bene su un set di test fisso, ma incontrare richieste molto diverse in produzione. Dovresti quindi aggiornare i set di test con nuovi casi limite ed esempi che riflettano scenari reali. È utile combinare piccoli test di base («smoke test») con set di valutazione più ampi: i primi per controlli rapidi e i secondi per metriche delle prestazioni più complete.

### Valutazione online 

![Panoramica delle metriche di osservabilità](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Si tratta di valutare l'agente in un ambiente reale, ovvero durante l'effettivo utilizzo in produzione. La valutazione online consiste nel monitorare le prestazioni dell'agente nelle interazioni reali con gli utenti e nell'analizzarne continuamente i risultati. 

Ad esempio, potresti monitorare i tassi di successo, i punteggi di soddisfazione degli utenti o altre metriche sul traffico reale. Il vantaggio della valutazione online è che **consente di rilevare aspetti che potresti non aver previsto in un ambiente di laboratorio** : puoi osservare nel tempo la deriva del modello (se l'efficacia dell'agente diminuisce al variare dei modelli di input) e individuare richieste o situazioni impreviste, non incluse nei dati di test. Offre un quadro fedele del comportamento dell'agente nel mondo reale. 

La valutazione online prevede spesso la raccolta di feedback impliciti ed espliciti degli utenti, come già illustrato, ed eventualmente l'esecuzione di test in modalità shadow o di test/A/B (in cui una nuova versione dell'agente viene eseguita in parallelo per essere confrontata con quella precedente). La sfida è che può essere difficile ottenere etichette o punteggi affidabili per le interazioni in tempo reale: potresti dover fare affidamento sul feedback degli utenti o su metriche a valle (come il clic dell'utente sul risultato). 

### Combinare i due approcci

Le valutazioni online e offline non si escludono a vicenda, ma si completano a vicenda. Le informazioni ricavate dal monitoraggio online (ad esempio, nuovi tipi di richieste degli utenti con cui l'agente ha difficoltà) possono essere usate per ampliare e migliorare i set di dati di test offline. Viceversa, gli agenti che ottengono buoni risultati nei test offline possono essere distribuiti e monitorati online con maggiore sicurezza. 

In effetti, molti team adottano un ciclo: 

_valutazione offline -> distribuzione -> monitoraggio online -> raccolta di nuovi casi di errore -> aggiunta al set di dati offline -> perfezionamento dell'agente -> ripetizione_.

## Problemi comuni

Quando distribuisci agenti IA in produzione, potresti incontrare diverse difficoltà. Ecco alcuni problemi comuni e le relative soluzioni potenziali:

| **Problema**    | **Soluzione potenziale**   |
| ------------- | ------------------ |
| L'agente IA non esegue le attività in modo coerente | - Perfeziona il prompt fornito all'agente IA; definisci chiaramente gli obiettivi.<br>- Individua i casi in cui suddividere le attività in sottoattività e affidarle a più agenti può essere utile. |
| L'agente IA entra in cicli continui  | - Definisci chiaramente le condizioni di terminazione, affinché l'agente sappia quando interrompere il processo.<br>- Per attività complesse che richiedono ragionamento e pianificazione, usa un modello più grande specializzato in attività di ragionamento. |
| Le chiamate agli strumenti dell'agente IA non funzionano bene   | - Verifica e convalida i risultati dello strumento al di fuori del sistema dell'agente.<br>- Perfeziona i parametri definiti, i prompt e i nomi degli strumenti.  |
| Il sistema multiagente non funziona in modo coerente | - Perfeziona i prompt forniti a ciascun agente, assicurandoti che siano specifici e distinti tra loro.<br>- Crea un sistema gerarchico usando un agente di instradamento o di controllo per determinare quale sia l'agente più adatto. |

Molti di questi problemi possono essere individuati più efficacemente grazie all'osservabilità. Le tracce e le metriche descritte in precedenza aiutano a individuare con precisione i punti del flusso di lavoro dell'agente in cui si verificano i problemi, rendendo il debug e l'ottimizzazione molto più efficienti.

## Gestione dei costi

Ecco alcune strategie per gestire i costi di distribuzione degli agenti IA in produzione:

**Utilizzare modelli più piccoli:** Modelli linguistici di piccole dimensioni (SLM) possono offrire buone prestazioni in determinati casi d’uso agentici e ridurre notevolmente i costi. Come accennato in precedenza, creare un sistema di valutazione per determinare e confrontare le prestazioni rispetto a modelli più grandi è il modo migliore per capire come si comporterà un SLM nel tuo caso d’uso. Valuta l’uso degli SLM per attività più semplici, come la classificazione degli intenti o l’estrazione di parametri, riservando i modelli più grandi ai ragionamenti complessi.

**Utilizzare un modello router:** Una strategia simile consiste nell’utilizzare modelli di diversi tipi e dimensioni. Puoi utilizzare un LLM/un SLM o una funzione serverless per instradare le richieste ai modelli più adatti in base alla loro complessità. Questo contribuirà anche a ridurre i costi, garantendo al contempo prestazioni adeguate per le attività giuste. Ad esempio, instrada le query semplici verso modelli più piccoli e veloci e usa i costosi modelli di grandi dimensioni solo per le attività di ragionamento complesse.

**Memorizzare le risposte nella cache:** Individuare le richieste e le attività più comuni e fornire le relative risposte prima che passino attraverso il sistema agentico è un buon modo per ridurre il volume di richieste simili. Puoi anche implementare un flusso per determinare quanto una richiesta sia simile a quelle memorizzate nella cache, utilizzando modelli di IA più semplici. Questa strategia può ridurre notevolmente i costi per le domande frequenti o i flussi di lavoro comuni.

## Vediamo come funziona nella pratica

Per eseguire il [notebook di valutazione di Foundry](./code_samples/10-python-agent-framework.ipynb), completa la [configurazione del corso](../00-course-setup/README.md#verify-your-setup). Il suo valutatore utilizza la stessa distribuzione del modello e non richiede un servizio di telemetria esterno.

Nel [notebook di esempio di questa sezione](./code_samples/10-expense_claim-demo.ipynb), vedremo alcuni esempi di come utilizzare gli strumenti di osservabilità per monitorare e valutare il nostro agente.


### Hai altre domande sugli agenti IA in produzione?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle sessioni di ricevimento e trovare risposte alle tue domande sugli agenti IA.

## Pronto per il rilascio?

Ora sai come osservare un agente tramite tracce, span e metriche e come valutarlo offline e online. Questi concetti vengono approfonditi nelle lezioni successive, tra cui la Lezione 16, dedicata alla distribuzione su larga scala. Per seguire un corso separato e completo che riunisce le pratiche di produzione applicandole a un unico agente, esplora:

**[Creare agenti IA da zero alla produzione](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** è pensato per essere seguito in ordine e utilizza un unico esempio: un agente per l’onboarding degli **sviluppatori**. L’agente viene guidato attraverso l’intero ciclo di vita:

- **Progettazione**, e poi **sviluppo** con Microsoft Agent Framework.
- **Valutazione** in Microsoft Foundry, applicando i concetti di valutazione offline e online di questa lezione.
- **Distribuzione** come agente ospitato e preparazione per la produzione: governance, memoria, una toolbox basata su MCP e A2A.

Questo corso introduce i concetti di produzione nel corso di più lezioni, mentre Zero To Production li riunisce in un percorso completo, dall’inizio alla fine, con un unico agente.

## Lezione precedente

[Modello di progettazione della metacognizione](../09-metacognition/README.md)

## Lezione successiva

[Protocolli agentici](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->