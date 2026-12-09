# Creare agenti IA locali usando Microsoft Foundry Local e Qwen

![Creazione di agenti locali](../../../translated_images/it/lesson-17-thumbnail.f86434c595a408fc.webp)

La lezione precedente ha portato gli agenti *verso l'alto*, nel cloud. Questa li riporta *in basso*, su un'unica macchina. Al termine avrai un assistente di ingegneria funzionante, capace di ragionare, chiamare strumenti, leggere i tuoi file e cercare nella tua documentazione — **senza effettuare nemmeno una chiamata di inferenza al cloud.**

Perché vorresti farlo? Tre motivi che ricorrono continuamente nel lavoro di ingegneria reale:

- **Privacy.** Il codice e i documenti non lasciano mai la macchina. Nessun prompt, frammento o dato dei clienti attraversa il confine della rete.
- **Costo.** L'inferenza locale non comporta costi per token. Puoi iterare tutto il giorno al costo dell'elettricità.
- **Offline.** In aereo, in una struttura protetta o durante un'interruzione del servizio, l'agente continua a funzionare.

Il compromesso è che rinunci a un modello cloud di frontiera per usare uno **Small Language Model (SLM)** in esecuzione sulla tua CPU, GPU o NPU. Questa lezione spiega come creare agenti che funzionino *bene* entro questo vincolo, anziché fingere che non esista.

## Introduzione

Questa lezione tratterà:

- **Small Language Model (SLM)** — cosa sono, in cosa eccellono e in cosa no.
- **Microsoft Foundry Local** — un runtime che scarica ed esegue modelli sul dispositivo tramite un'**API compatibile con OpenAI**.
- **Modelli Qwen con chiamata di funzioni** — SLM che generano chiamate agli strumenti in modo affidabile, rendendo possibili gli *agenti* locali (non solo la chat locale).
- **Strumenti locali, RAG locale e MCP locale** — fornire capacità all'agente senza ricorrere al cloud.
- **Modelli ibridi** — quando mantenere le operazioni in locale e quando ricorrere al cloud.

## Obiettivi di apprendimento

Al termine di questa lezione, saprai:

- Spiegare i compromessi degli SLM e scegliere casi d'uso appropriati per gli agenti locali.
- Eseguire localmente un modello Qwen con Foundry Local e collegarti tramite l'endpoint compatibile con OpenAI.
- Creare un agente che chiama strumenti e viene eseguito interamente sulla tua workstation.
- Aggiungere RAG locale sui tuoi documenti usando un database vettoriale locale (Chroma).
- Collegare l'agente a un server MCP locale e ragionare su architetture ibride locali/cloud.

## Prerequisiti

Questa lezione presuppone che tu abbia completato le lezioni precedenti e abbia familiarità con:

- [Uso degli strumenti](../04-tool-use/README.md) (Lezione 4) e [RAG agentico](../05-agentic-rag/README.md) (Lezione 5).
- [Protocolli agentici / MCP](../11-agentic-protocols/README.md) (Lezione 11).
- Il [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lezione 14).

Ti serviranno anche:

- Una workstation per sviluppatori. **8 GB di RAM sono un minimo realistico**; 16 GB o più sono adeguati. Una GPU o NPU è utile, ma non necessaria.
- **Microsoft Foundry Local** installato (consulta la sezione di configurazione qui sotto).
- Python 3.12+ e i pacchetti nel repository [`requirements.txt`](../../../requirements.txt), oltre a `foundry-local-sdk` (2.x), `openai` e `chromadb` per questa lezione.

## Small Language Model: lo strumento giusto per il lavoro locale

Un modello cloud di frontiera ha centinaia di miliardi di parametri e un centro dati alle spalle. Un SLM ha pochi miliardi di parametri e deve essere contenuto nella RAM del tuo portatile. Questa differenza definisce chiaramente le aspettative.

**Gli SLM sono efficaci per:**

- Attività strutturate e circoscritte — classificazione, estrazione, riepilogo di un documento noto.
- **Chiamata di strumenti** — decidere quale funzione chiamare e con quali argomenti.
- Iterazioni rapide, economiche e private sui tuoi dati.

**Gli SLM sono meno efficaci per:**

- Ragionamento aperto, su più passaggi e su un contesto ampio.
- Conoscenza generale del mondo (hanno visto meno informazioni e ne dimenticano di più).

La strategia vincente per gli agenti locali è quindi: **lascia che lo SLM coordini e che siano gli strumenti a svolgere il lavoro più impegnativo.** Il modello non deve *conoscere* la tua base di codice: deve sapere quando chiamare `read_file` e `search_docs`. Questo sfrutta direttamente i punti di forza di uno SLM.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** è un runtime leggero che scarica, gestisce ed esegue modelli interamente sulla tua macchina. La sua caratteristica più importante per noi è che espone un **endpoint HTTP compatibile con OpenAI** — il che significa che l'SDK OpenAI e il client OpenAI di Microsoft Agent Framework funzionano con esso modificando solo `base_url`. Tutto ciò che hai imparato sulla creazione di agenti si trasferisce direttamente; cambia solo l'endpoint, dal cloud a `localhost`.

Foundry Local seleziona inoltre automaticamente la versione più adatta del modello per il tuo hardware — una versione per CPU, una per CUDA/GPU o una per NPU — così non devi ottimizzare manualmente ogni macchina.

### Configurazione

Installa Foundry Local (consulta la [documentazione](https://learn.microsoft.com/azure/foundry-local/get-started) per il tuo sistema operativo), quindi verifica che funzioni:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Una volta avviato il servizio, avrai un endpoint locale compatibile con OpenAI (in genere `http://localhost:PORT/v1`). Il notebook usa `foundry-local-sdk` per scaricare e caricare il modello e avviare l'endpoint, quindi legge l'URL dall'SDK: non dovrai inserire la porta direttamente nel codice.

## Chiamata di funzioni con Qwen: perché è importante

Un agente è un agente solo se può chiamare strumenti. Molti SLM sono in grado di conversare, ma generano chiamate agli strumenti inaffidabili e malformate. I modelli **Qwen** sono addestrati per la chiamata di funzioni e producono in modo coerente strutture di chiamata agli strumenti ben formate — ed è proprio questo che trasforma un modello di chat locale in un *agente* locale.

Il flusso è il consueto ciclo di chiamata degli strumenti che già conosci, semplicemente eseguito sul dispositivo:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## RAG locale

La ricerca nella documentazione è il contesto in cui gli agenti locali dimostrano il loro valore. Invece di sperare che lo SLM abbia memorizzato la documentazione del tuo framework, incorpori tale documentazione in un **database vettoriale locale** e lasci che l'agente recuperi i frammenti pertinenti quando necessario.

Usiamo **Chroma**, un archivio vettoriale incorporato che viene eseguito all'interno del processo senza bisogno di gestire un server. La pipeline è interamente locale: modello di embedding locale → vettori locali → recupero locale → SLM locale.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

È lo stesso modello di RAG agentico della Lezione 5: cambia solo il fatto che ogni componente viene eseguito sulla tua macchina.

## Server MCP locali

[MCP](../11-agentic-protocols/README.md) è un protocollo di trasporto, non un servizio cloud. Un server MCP può essere eseguito come processo locale su `stdio`, mettendo gli strumenti a disposizione dell'agente tramite il protocollo standard. Questo permette di riutilizzare il crescente ecosistema di server MCP — accesso al file system, operazioni Git, query ai database — interamente offline.

Le misure di sicurezza sono diverse da quelle del cloud, ma non sono assenti: un server MCP locale viene comunque eseguito con le autorizzazioni del tuo utente, quindi limita ciò a cui può accedere (una directory di progetto, non l'intera cartella home) e considera i suoi output come input da convalidare.

## Modelli ibridi cloud e locali

Dare la priorità all'elaborazione locale non significa limitarsi all'elaborazione locale. I sistemi maturi instradano le richieste in base alla sensibilità e alla difficoltà:

| Situazione | Dove viene eseguita |
| --- | --- |
| Codice/dati sensibili o modalità offline | **SLM locale** |
| Attività semplice e circoscritta | **SLM locale** (economico, rapido) |
| Ragionamento complesso su più passaggi con dati non sensibili | **Modello cloud** |
| Qualsiasi attività durante un'interruzione del servizio | **SLM locale** (degrado graduale) |

Questo rispecchia l'idea di **instradamento dei modelli** della Lezione 16 — con la differenza che ora una delle "modelli" è la tua macchina. Un'architettura robusta passa al modello locale quando il cloud non è disponibile, così la qualità dell'agente diminuisce gradualmente anziché causare un'interruzione completa.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Laboratorio pratico: un assistente di ingegneria locale

Apri [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) e segui i passaggi. Creerai un **assistente di ingegneria locale** che viene eseguito interamente sulla tua workstation e può:

1. **Chiamare strumenti** — tramite la chiamata di funzioni Qwen con Foundry Local.
2. **Eseguire operazioni sui file locali** — elencare e leggere i file in una directory di progetto.
3. **Analizzare il codice** — fornire metriche di base su un file sorgente.
4. **Cercare nella documentazione** — RAG locale su una cartella di documenti con Chroma.
5. **Usare MCP** — collegarsi a un server MCP locale (con un salto controllato se non ne è configurato nessuno).

Non viene utilizzata alcuna inferenza cloud in nessun momento.

### Procedura guidata

L'assistente si collega a Foundry Local tramite l'endpoint compatibile con OpenAI, quindi il codice dell'agente è quasi identico a quello delle lezioni sul cloud: cambia solo il client:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Gli strumenti sono normali funzioni Python limitate a una directory di progetto:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Nota il controllo della sandbox: anche in locale, uno strumento che legge percorsi arbitrari rappresenta un rischio. Il notebook limita ogni strumento a un'unica directory radice del progetto.

## Verifica delle conoscenze

Verifica di aver compreso prima di passare all'attività.

**1. Indica due motivi concreti per eseguire un agente in locale invece che nel cloud.**

<details>
<summary>Risposta</summary>

Due qualsiasi tra: **privacy** (il codice e i dati non lasciano mai la macchina), **costo** (nessuna tariffa di inferenza per token) e **funzionamento offline** (funziona senza rete — in aereo, in una struttura protetta o durante un'interruzione del servizio). I vincoli normativi o di conformità che vietano l'invio di dati fuori dal dispositivo sono una ragione comune per dare priorità alla privacy.
</details>

**2. Qual è la divisione del lavoro consigliata tra uno SLM e i suoi strumenti in un agente locale, e perché?**

<details>
<summary>Risposta</summary>

Lascia che lo SLM **coordini** (decida quale strumento chiamare e con quali argomenti) e che siano gli **strumenti a svolgere il lavoro più impegnativo** (leggere file, recuperare documenti, calcolare risultati). Gli SLM sono efficaci nelle decisioni circoscritte, come la selezione degli strumenti, ma meno efficaci nella conoscenza generale e nel ragionamento prolungato su più passaggi; affidarsi agli strumenti sfrutta quindi i loro punti di forza.
</details>

**3. Cosa permette di riutilizzare il codice degli agenti cloud con Foundry Local?**

<details>
<summary>Risposta</summary>

Foundry Local espone un **endpoint HTTP compatibile con OpenAI**. L'SDK OpenAI e il client OpenAI di Agent Framework funzionano con esso modificando solo `base_url` (e usando una chiave API segnaposto locale). Tutto il resto del codice dell'agente rimane invariato.
</details>

**4. Perché usiamo specificamente un modello Qwen con chiamata di funzioni invece di un qualsiasi SLM?**

<details>
<summary>Risposta</summary>

Perché un agente deve produrre **chiamate agli strumenti** affidabili e ben formate. Molti SLM sono in grado di conversare, ma generano strutture di chiamata agli strumenti malformate o incoerenti. I modelli Qwen sono addestrati per la chiamata di funzioni e producono chiamate agli strumenti coerenti, trasformando così un modello di chat locale in un agente locale funzionante.
</details>

**5. Nella pipeline RAG locale, quali componenti vengono eseguiti sulla macchina?**

<details>
<summary>Risposta</summary>

Tutti: il modello di embedding, il database vettoriale (Chroma, su disco), il passaggio di recupero e lo SLM. I documenti vengono incorporati, archiviati e recuperati localmente; quindi un modello locale ragiona su di essi: nessun componente interagisce con il cloud.
</details>

**6. Un server MCP locale viene eseguito sulla tua macchina. Questo lo rende automaticamente sicuro? Quale precauzione dovresti comunque adottare?**

<details>
<summary>Risposta</summary>

No. Un server MCP locale viene eseguito con le autorizzazioni del tuo utente, quindi può accedere a qualsiasi cosa sia accessibile a te. Limitalo a ciò di cui ha bisogno (per esempio, una singola directory di progetto anziché l'intera cartella home) e considera i suoi output come input da convalidare prima di agire.
</details>

**7. Descrivi una regola di instradamento ibrida ragionevole che includa un modello locale.**

<details>
<summary>Risposta</summary>

Instrada le richieste sensibili o offline allo SLM locale; instrada le attività semplici e circoscritte allo SLM locale per velocità e costi contenuti; instrada il ragionamento complesso su più passaggi con dati non sensibili a un modello cloud; e passa allo SLM locale se il cloud non è disponibile, così l'agente continua a funzionare con capacità ridotte anziché interrompersi. È l'instradamento dei modelli (Lezione 16) con la macchina locale come uno dei modelli.
</details>

**8. Qual è una quantità minima realistica di RAM per eseguire l'agente locale di questa lezione e cosa offre una maggiore quantità di RAM?**

<details>
<summary>Risposta</summary>

Circa **8 GB** sono un minimo realistico; 16 GB o più sono adeguati. Una maggiore quantità di RAM permette di eseguire modelli più grandi e capaci e di mantenere più contesto in memoria. Una GPU o NPU accelera l'inferenza, ma non è necessaria: Foundry Local seleziona una versione per CPU quando non è disponibile un acceleratore.
</details>

## Attività

Estendi l'assistente di ingegneria locale trasformandolo in un **revisore locale della documentazione** per un piccolo progetto a tua scelta (puoi usare una delle cartelle delle lezioni di questo repository).

La tua consegna deve:

1. **Indicizzare una vera cartella di documenti/codice** in Chroma (almeno cinque file).
2. **Aggiungi uno strumento `find_todos`** che esegua una scansione del progetto per trovare i commenti `TODO`/`FIXME` e li restituisca con il nome del file e il numero di riga, mantenendo lo stesso controllo della sandbox di `read_file`.
3. **Fai tre domande all’agente** che lo obblighino a combinare gli strumenti: una domanda basata esclusivamente su RAG, una che richieda la lettura di un file specifico e una che richieda di trovare i TODO.
4. **Misuralo**: cronometra ciascuna delle tre risposte e annota i tempi in una cella markdown. Commenta se la latenza è accettabile per il flusso di lavoro previsto.

Poi scrivi un breve paragrafo su **cosa sposteresti nel cloud e cosa manterresti in locale** per questo revisore, e perché. La valutazione si basa sulla corretta integrazione dei componenti locali e sulla solidità del tuo ragionamento ibrido, non sulla qualità del modello.

## Riepilogo

In questa lezione hai creato un agente che funziona interamente sulla tua macchina:

- Gli **SLM** sacrificano l’ampiezza per privacy, costi e funzionamento offline, e danno il meglio quando **orchestrano strumenti** invece di dover contenere da soli tutte le conoscenze.
- **Foundry Local** esegue modelli sul dispositivo tramite un **endpoint compatibile con OpenAI**, così il codice del tuo agente cloud è riutilizzabile con una modifica di una sola riga.
- I **modelli Qwen con chiamata di funzioni** rendono affidabile la chiamata di strumenti in locale e, di conseguenza, rendono possibili gli *agenti* locali.
- Il **RAG locale** (Chroma) e l’**MCP locale** forniscono capacità all’agente senza uscire dalla macchina.
- Gli **schemi ibridi** consentono di instradare le richieste in base alla sensibilità e alla difficoltà, con il locale come valida alternativa.

Questo completa il percorso di distribuzione: nella Lezione 16 hai ampliato gli agenti fino a Microsoft Foundry, mentre in questa lezione li hai ridotti a una singola workstation. La prossima lezione è dedicata a mantenere sicuri gli agenti distribuiti.

## Risorse aggiuntive

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Documentazione di Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentazione di Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentazione sulla chiamata di funzioni di Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Database vettoriale Chroma</a>

## Lezione precedente

[Distribuzione di agenti scalabili](../16-deploying-scalable-agents/README.md)

## Lezione successiva

[Proteggere gli agenti IA](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->