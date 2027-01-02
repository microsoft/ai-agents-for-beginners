# Creare agenti IA locali con Microsoft Foundry Local e Qwen

![Creazione di agenti IA locali](../../../translated_images/it/lesson-17-thumbnail.f86434c595a408fc.webp)

Nella lezione precedente abbiamo portato gli agenti *nel cloud* Questa lezione li riporta *in locale* su una singola macchina. Al termine avrai un assistente tecnico funzionante, capace di ragionare, usare strumenti, leggere i tuoi file e cercare nella documentazione, **senza effettuare alcuna inferenza nel cloud.**

Perché potresti volerlo fare? Ecco tre motivi che ricorrono spesso nel lavoro tecnico reale:

- **Privacy.** Il codice e i documenti non lasciano mai la macchina. Nessun prompt, frammento di codice o dato dei clienti attraversa il confine della rete.
- **Costi.** L'inferenza locale non comporta costi per token. Puoi iterare tutto il giorno pagando solo l'elettricità.
- **Offline.** In aereo, in una struttura protetta o durante un'interruzione del servizio, l'agente continua a funzionare.

Il compromesso è rinunciare a un modello cloud all'avanguardia in favore di un **modello linguistico di piccole dimensioni (SLM)** in esecuzione sulla CPU, GPU o NPU. Questa lezione illustra come creare agenti che siano *efficaci* entro questi limiti, anziché fingere che non esistano.

## Introduzione

In questa lezione vedremo:

- **Modelli linguistici di piccole dimensioni (SLM)** : cosa sono, in quali ambiti eccellono e in quali no.
- **Microsoft Foundry Local** : un runtime che scarica e serve i modelli sul dispositivo tramite un'API **compatibile con OpenAI**.
- **Modelli Qwen per la chiamata di funzioni** : SLM che generano chiamate agli strumenti in modo affidabile, rendendo possibili gli *agenti* (e non semplici chat) locali.
- **Strumenti locali, RAG locale e MCP locale** : per dotare l'agente di funzionalità senza ricorrere al cloud.
- **Approcci ibridi** : quando mantenere tutto in locale e quando ricorrere al cloud.

## Obiettivi di apprendimento

Al termine di questa lezione saprai:

- Spiegare i compromessi degli SLM e scegliere i casi d'uso più adatti agli agenti locali.
- Servire localmente un modello Qwen con Foundry Local e collegarti tramite l'endpoint compatibile con OpenAI.
- Creare un agente che usa strumenti ed è eseguito interamente sulla tua workstation.
- Aggiungere RAG locale sui tuoi documenti, utilizzando un database vettoriale locale (Chroma).
- Collegare l'agente a un server MCP locale e ragionare sulle architetture ibride/locali e cloud.

## Prerequisiti

Questa lezione presuppone che tu abbia completato le lezioni precedenti e che abbia familiarità con:

- [Uso degli strumenti](../04-tool-use/README.md) (Lezione 4) e [RAG agentico](../05-agentic-rag/README.md) (Lezione 5).
- [Protocolli agentici / MCP](../11-agentic-protocols/README.md) (Lezione 11).
- il [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lezione 14).

Ti serviranno inoltre:

- Una workstation per lo sviluppo. **8 GB di RAM sono un minimo realistico**; 16 GB o più sono consigliati. Una GPU o una NPU sono utili, ma non indispensabili.
- **Microsoft Foundry Local** installato (consulta la sezione di configurazione qui sotto).
- Python 3.12+ e i pacchetti presenti nel repository [`requirements.txt`](../../../requirements.txt), oltre a `foundry-local-sdk` (2.x), `openai`e `chromadb` per questa lezione.

## Modelli linguistici di piccole dimensioni: lo strumento giusto per il lavoro in locale

Un modello cloud all'avanguardia ha centinaia di miliardi di parametri e può contare su un data center. Un SLM ha pochi miliardi di parametri e deve poter essere contenuto nella RAM del tuo portatile. Questa differenza definisce aspettative chiare.

**Gli SLM sono adatti a:**

- attività strutturate e circoscritte: classificazione, estrazione e riepilogo di un documento noto.
- **Chiamata degli strumenti** : decidere quale funzione chiamare e con quali argomenti.
- Iterazioni rapide, economiche e riservate sui tuoi dati.

**Gli SLM sono meno efficaci in:**

- ragionamenti aperti e articolati in più passaggi su contesti ampi.
- Conoscenza generale del mondo (hanno visto meno contenuti e ne ricordano ancora meno).

La strategia vincente per gli agenti locali è quindi: **lasciare che lo SLM coordini e affidare il lavoro più impegnativo agli strumenti.** Il modello non deve *conoscere* la tua base di codice: deve sapere quando chiamare `read_file` e `search_docs`. In questo modo si sfruttano direttamente i punti di forza di uno SLM.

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

**Microsoft Foundry Local** è un runtime leggero che scarica, gestisce e serve i modelli interamente sulla tua macchina. Per noi, la sua caratteristica più importante è che mette a disposizione un endpoint HTTP **compatibile con OpenAI** : così l'SDK OpenAI e il client OpenAI di Microsoft Agent Framework funzionano con esso cambiando soltanto l' `base_url`. Tutto ciò che hai imparato sulla creazione di agenti si applica direttamente: cambia solo l'endpoint, che dal cloud passa al `localhost`.

Foundry Local sceglie automaticamente anche la versione del modello più adatta al tuo hardware: una build per CPU, una build CUDA per/GPU o una build per NPU, così non devi ottimizzare manualmente ogni macchina.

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

Una volta avviato il servizio, avrai a disposizione un endpoint locale compatibile con OpenAI (in genere `http://localhost:PORT/v1`). Il notebook usa `foundry-local-sdk` per scaricare e caricare il modello e avviare l'endpoint, quindi legge l'URL dall'SDK: non dovrai impostare manualmente la porta.

## Chiamata di funzioni con Qwen: perché è importante

Un agente è tale solo se può chiamare strumenti. Molti SLM riescono a conversare, ma generano chiamate agli strumenti inaffidabili o malformate. **I modelli** Qwen sono addestrati per la chiamata di funzioni e producono strutture di chiamata agli strumenti ben formate in modo coerente: è proprio questo che trasforma un modello di chat locale in un *agente*.

Il flusso segue il consueto ciclo di chiamata degli strumenti, ma viene eseguito sul dispositivo:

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

La ricerca nella documentazione è uno degli ambiti in cui gli agenti locali dimostrano il loro valore. Invece di sperare che lo SLM abbia memorizzato la documentazione del tuo framework, puoi incorporarla in un **database vettoriale locale** e lasciare che l'agente recuperi al bisogno i frammenti pertinenti.

Utilizziamo **Chroma**, , un archivio vettoriale integrato che viene eseguito all'interno del processo e non richiede la gestione di un server. L'intera pipeline è locale: modello di embedding locale → vettori locali → recupero locale → SLM locale.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Si tratta dello stesso approccio RAG agentico della Lezione 5: l'unica differenza è che ogni componente viene eseguito sulla tua macchina.

## Server MCP locali

[MCP](../11-agentic-protocols/README.md) è un protocollo di trasporto, non un servizio cloud. Un server MCP può essere eseguito come processo locale su `stdio`, esponendo gli strumenti all'agente tramite il protocollo standard. In questo modo puoi riutilizzare il crescente ecosistema di server MCP — accesso al file system, operazioni Git, query al database — interamente offline.

Le considerazioni sulla sicurezza sono diverse rispetto al cloud, ma non vengono meno: un server MCP locale continua a operare con i permessi del tuo utente, quindi limita ciò a cui può accedere (una directory di progetto, non l'intera cartella home) e considera i suoi risultati come input da convalidare.

## Approcci ibridi tra cloud e locale

Privilegiare il locale non significa limitarsi al locale. I sistemi maturi instradano le richieste in base alla sensibilità e alla difficoltà:

| Situazione | Dove viene eseguito |
| --- | --- |
| Codice sensibile / dati o assenza di connessione | **SLM locale** |
| Attività semplice e circoscritta | **SLM locale** (economico e veloce) |
| Ragionamento complesso in più passaggi su dati non sensibili | **Modello cloud** |
| Qualsiasi attività durante un'interruzione del servizio | **SLM locale** (degrado controllato) |

Questo rispecchia l'idea di **instradamento dei modelli** della Lezione 16, con la differenza che uno dei «modelli» ora è la tua macchina. Un'architettura robusta passa alla modalità locale quando il cloud non è disponibile, così la qualità dell'agente peggiora invece di interromperne completamente il funzionamento.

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

## Laboratorio pratico: un assistente tecnico locale

Apri [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) e svolgi gli esercizi. Creerai un **assistente tecnico locale** eseguito interamente sulla tua workstation, in grado di:

1. **Chiamare strumenti** : tramite la chiamata di funzioni di Qwen con Foundry Local.
2. **Eseguire operazioni locali sui file** : elencare e leggere i file in una directory di progetto.
3. **Analizzare il codice** : generare metriche di base su un file sorgente.
4. **Cercare nella documentazione** : RAG locale su una cartella di documenti con Chroma.
5. **Usare MCP** : collegarsi a un server MCP locale (saltando l'operazione in modo controllato se non ne è configurato uno).

Non viene usata alcuna inferenza nel cloud.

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

Gli strumenti sono normali funzioni Python, limitate a una directory di progetto:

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

Verifica la tua comprensione prima di passare all'esercizio.

**1. Indica due motivi concreti per eseguire un agente localmente anziché nel cloud.**

<details>
<summary>Risposta</summary>

Due qualsiasi tra: **privacy** (il codice e i dati non lasciano mai la macchina), **costi** (nessun costo di inferenza per token)e **funzionamento offline** (funziona senza rete: in aereo, in una struttura protetta o durante un'interruzione del servizio). I vincoli normativi/che vietano l'invio dei dati al di fuori del dispositivo sono una motivazione frequente alla base della tutela della privacy.
</details>

**2. Qual è la ripartizione consigliata dei compiti tra uno SLM e i suoi strumenti in un agente locale, e perché?**

<details>
<summary>Risposta</summary>

Lascia che lo SLM **coordini** (decidendo quale strumento chiamare e con quali argomenti) e lascia che gli **strumenti svolgano il lavoro più impegnativo** (leggendo file, recuperando documenti e calcolando risultati). Gli SLM sono efficaci nelle decisioni circoscritte, come la selezione degli strumenti, ma meno efficaci nella conoscenza generale e nei ragionamenti lunghi articolati in più passaggi. Affidarsi agli strumenti consente quindi di sfruttare i loro punti di forza.
</details>

**3. Che cosa consente di riutilizzare con Foundry Local il codice degli agenti cloud?**

<details>
<summary>Risposta</summary>

Foundry Local espone un endpoint HTTP **compatibile con OpenAI**. . L'SDK OpenAI e il client OpenAI di Agent Framework funzionano con esso cambiando solo la `base_url` (e usando una chiave API locale segnaposto). Tutto il resto del codice dell'agente rimane invariato.
</details>

**4. Perché usiamo nello specifico un modello Qwen con chiamata di funzioni invece di un qualsiasi SLM?**

<details>
<summary>Risposta</summary>

Perché un agente deve generare chiamate agli strumenti **affidabili**. . Molti SLM sanno conversare, ma producono strutture di chiamata agli strumenti malformate o incoerenti. I modelli Qwen sono addestrati per la chiamata di funzioni e generano chiamate coerenti: è questo che trasforma un modello di chat locale in un agente locale funzionante.
</details>

**5. Nella pipeline RAG locale, quali componenti vengono eseguiti sulla macchina?**

<details>
<summary>Risposta</summary>

Tutti: il modello di embedding, il database vettoriale (Chroma, su disco), la fase di recupero e lo SLM. I documenti vengono incorporati, archiviati e recuperati localmente, quindi elaborati da un modello locale: nessun componente interagisce con il cloud.
</details>

**6. Un server MCP locale viene eseguito sulla tua macchina. Questo lo rende automaticamente sicuro? Quale precauzione dovresti comunque adottare?**

<details>
<summary>Risposta</summary>

No. Un server MCP locale opera con i permessi del tuo utente, quindi può accedere a tutto ciò a cui puoi accedere tu. Limitalo a ciò di cui ha bisogno (per esempio, una singola directory di progetto anziché l'intera cartella home) e considera i suoi risultati come input da convalidare prima di agire.
</details>

**7. Descrivi una regola di instradamento ibrido ragionevole che includa un modello locale.**

<details>
<summary>Risposta</summary>

Instrada le richieste sensibili o offline allo SLM locale; indirizza le attività semplici e circoscritte allo SLM locale, per velocità e costi; assegna a un modello cloud i ragionamenti complessi in più passaggi su dati non sensibili; e, se il cloud non è disponibile, passa allo SLM locale, così l'agente si degrada in modo controllato invece di interrompersi. Questo è l'instradamento dei modelli (Lezione 16) con la macchina locale come uno dei modelli.
</details>

**8. Qual è una quantità minima realistica di RAM per eseguire l'agente locale di questa lezione e quali vantaggi offre averne di più?**

<details>
<summary>Risposta</summary>

Circa **8 GB** sono un minimo realistico; 16 GB o più sono consigliati. Una maggiore quantità di RAM consente di eseguire modelli più grandi e capaci e di mantenere in memoria più contesto. Una GPU o una NPU velocizza l'inferenza, ma non è indispensabile: Foundry Local seleziona una build per CPU quando non è disponibile un acceleratore.
</details>

## Esercizio

Estendi l'assistente tecnico locale trasformandolo in un **revisore locale della documentazione** per un piccolo progetto a tua scelta (puoi usare una delle cartelle delle lezioni di questo repository, se vuoi).

Il tuo elaborato dovrà:

1. **Indicizzare una cartella reale di documentazione/e codice** in Chroma (con almeno cinque file).
2. **Aggiungi uno `find_todos` strumento** che analizza il progetto alla ricerca di `TODO`/`FIXME` commenti e li restituisce con il nome del file e il numero di riga, mantenendo lo stesso controllo sandbox di `read_file`.
3. **Poni all’agente tre domande** che lo costringano a combinare gli strumenti: una domanda basata esclusivamente sul RAG, una che richieda di leggere un file specifico e una che richieda di trovare i TODO.
4. **Misura le prestazioni**: cronometra ciascuna delle tre risposte e annota i tempi in una cella Markdown. Commenta se la latenza è accettabile per il flusso di lavoro che intendi seguire.

Poi scrivi un breve paragrafo su **cosa trasferiresti nel cloud e cosa manterresti in locale** per questo agente di revisione, e perché. La valutazione si basa sulla corretta integrazione dei componenti locali e sulla solidità del ragionamento ibrido, non sulla qualità del modello.

## Riepilogo

In questa lezione hai creato un agente che funziona interamente sul tuo computer:

- **I modelli linguistici di piccole dimensioni (SLM)** sacrificano l’ampiezza delle conoscenze in cambio di privacy, costi ridotti e funzionamento offline, e danno il meglio quando **coordinano gli strumenti** anziché contenere da soli tutte le conoscenze.
- **Foundry Local** fornisce modelli sul dispositivo tramite un **endpoint compatibile con OpenAI**, così il codice del tuo agente cloud può essere riutilizzato con una modifica di una sola riga.
- **I modelli Qwen con chiamata di funzioni** rendono affidabili le chiamate locali agli strumenti e quindi possibili gli *agenti locali* —.
- **Il RAG locale** (Chroma) e **MCP locale** forniscono capacità all’agente senza che nulla lasci il computer.
- **Gli approcci ibridi** consentono di instradare le richieste in base alla sensibilità e alla difficoltà, usando il locale come valida soluzione di ripiego.

Questo completa il percorso di distribuzione: nella Lezione 16 hai ampliato gli agenti con Microsoft Foundry, mentre in questa lezione li hai ridotti alle dimensioni di una singola workstation. La prossima lezione tratterà la sicurezza degli agenti distribuiti.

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

[Protezione degli agenti IA](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->