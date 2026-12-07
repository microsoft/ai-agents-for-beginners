# Creare agenti AI locali utilizzando Microsoft Foundry Local e Qwen

![Creare agenti AI locali](../../../translated_images/it/lesson-17-thumbnail.f86434c595a408fc.webp)

La lezione precedente ha scalato gli agenti *verso l'alto* nel cloud. Questa li porta *verso il basso* su un'unica macchina. Alla fine avrai un assistente di ingegneria funzionante che ragiona, chiama strumenti, legge i tuoi file e cerca nella tua documentazione — **senza una singola chiamata di inferenza al cloud.**

Perché vorresti questo? Tre motivi che emergono costantemente nel lavoro di ingegneria reale:

- **Privacy.** Il codice e i documenti non lasciano mai la macchina. Nessun prompt, nessun frammento, nessun dato cliente attraversa il confine di rete.
- **Costo.** L'inferenza locale non ha costi per token. Puoi iterare tutto il giorno al prezzo dell'elettricità.
- **Offline.** In aereo, in una struttura sicura o durante un blackout, l'agente continua a funzionare.

Il compromesso è che stai scambiando un modello cloud di frontiera per un **Small Language Model (SLM)** che gira sulla tua CPU, GPU o NPU. Questa lezione riguarda la costruzione di agenti che sono *bravi* entro quel vincolo, piuttosto che fingere che il vincolo non ci sia.

## Introduzione

Questa lezione coprirà:

- **Small Language Models (SLMs)** — cosa sono, dove eccellono e dove invece meno.
- **Microsoft Foundry Local** — un runtime che scarica e serve modelli sul dispositivo tramite un'**API compatibile con OpenAI**.
- **Modelli Qwen per il richiamo di funzioni** — SLM che producono in modo affidabile chiamate a strumenti, ciò che rende possibili agenti locali (non solo chat locale).
- **Strumenti locali, RAG locale e MCP locale** — che danno capacità all'agente senza il cloud.
- **Schemi ibridi** — quando mantenere le cose locali e quando usare il cloud.

## Obiettivi di apprendimento

Dopo aver completato questa lezione, saprai come:

- Spiegare i compromessi degli SLM e scegliere casi d'uso appropriati per agenti locali.
- Servire un modello Qwen localmente con Foundry Local e connetterti tramite un endpoint compatibile OpenAI.
- Costruire un agente che chiama strumenti e gira interamente sulla tua postazione di lavoro.
- Aggiungere RAG locale sopra i tuoi documenti usando un database vettoriale locale (Chroma).
- Collegare l'agente a un server MCP locale e ragionare su design ibridi locale/cloud.

## Prerequisiti

Questa lezione presuppone che tu abbia completato le lezioni precedenti e ti senta a tuo agio con:

- [Uso degli strumenti](../04-tool-use/README.md) (Lezione 4) e [Agentic RAG](../05-agentic-rag/README.md) (Lezione 5).
- [Protocolli agentici / MCP](../11-agentic-protocols/README.md) (Lezione 11).
- Il [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lezione 14).

Avrai anche bisogno di:

- Una postazione di lavoro per sviluppatori. **8 GB di RAM è un minimo realistico**; 16 GB+ è confortevole. Una GPU o NPU aiuta ma non è obbligatoria.
- **Microsoft Foundry Local** installato (vedi la sezione di configurazione qui sotto).
- Python 3.12+ e i pacchetti nel repository [`requirements.txt`](../../../requirements.txt), più `foundry-local-sdk` (2.x), `openai`, e `chromadb` per questa lezione.

## Small Language Models: Lo strumento giusto per il lavoro locale

Un modello cloud d'avanguardia ha centinaia di miliardi di parametri e dietro un data center. Un SLM ha pochi miliardi di parametri e deve stare nella RAM del tuo laptop. Questa differenza imposta aspettative chiare.

**Gli SLM sono bravi in:**

- Compiti strutturati e delimitati — classificazione, estrazione, sommario di un documento noto.
- **Chiamata di strumenti** — decidere quale funzione chiamare e con quali argomenti.
- Iterazione veloce, economica e privata sui tuoi dati.

**Gli SLM sono meno efficaci in:**

- Ragionamenti aperti, multi-hop su largo contesto.
- Ampia conoscenza del mondo (hanno visto meno e dimenticano di più).

La strategia vincente per agenti locali è quindi: **lascia che l'SLM orchestriamo, e lascia che gli strumenti facciano il lavoro pesante.** Il modello non deve *conoscere* il tuo codice — deve sapere quando chiamare `read_file` e `search_docs`. Questo gioca direttamente sui punti di forza di un SLM.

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

**Microsoft Foundry Local** è un runtime leggero che scarica, gestisce e serve modelli interamente sulla tua macchina. La sua caratteristica più importante per noi è che espone un **endpoint HTTP compatibile con OpenAI** — il che significa che l'SDK OpenAI e il client OpenAI del Microsoft Agent Framework funzionano con esso cambiando solo `base_url`. Tutto ciò che hai imparato a costruire agenti si trasferisce direttamente; cambia solo che l'endpoint si sposta dal cloud a `localhost`.

Foundry Local sceglie anche automaticamente la migliore build di un modello per il tuo hardware — una build CPU, CUDA/GPU o NPU — così non devi ottimizzare manualmente per ogni macchina.

### Configurazione

Installa Foundry Local (vedi la [documentazione](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) per il tuo OS), poi conferma che funziona:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Una volta che il servizio è in esecuzione hai un endpoint locale compatibile OpenAI (tipicamente `http://localhost:PORT/v1`). Il notebook usa `foundry-local-sdk` per scaricare e caricare il modello e per avviare l'endpoint stesso, poi legge l'URL dall'SDK, quindi non devi hardcodare la porta.

## Richiamo di funzione Qwen: perché è importante

Un agente è un agente solo se può chiamare strumenti. Molti SLM possono chattare ma producono chiamate a strumenti inaffidabili o malformate. I modelli **Qwen** sono addestrati per il richiamo di funzioni e emettono strutture di chiamata a strumenti ben formate e coerenti — che è esattamente ciò che trasforma un modello di chat locale in un *agente* locale.

Il flusso è il normale ciclo di richiamo di strumenti che già conosci, solo che gira sul dispositivo:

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

## RAG Locale

La ricerca nella documentazione è dove gli agenti locali danno il meglio. Invece di sperare che l'SLM abbia memorizzato la documentazione del tuo framework, incapsuli quei documenti in un **database vettoriale locale** e lasci che l'agente recuperi i pezzi rilevanti su richiesta.

Usiamo **Chroma**, un archivio vettoriale embedded che gira in processo senza bisogno di server. La pipeline è completamente locale: modello di embedding locale → vettori locali → recupero locale → SLM locale.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Questo è lo stesso schema Agentic RAG della Lezione 5 — l'unica differenza è che ogni componente gira sulla tua macchina.

## Server MCP locali

[MCP](../11-agentic-protocols/README.md) è un trasporto, non un servizio cloud. Un server MCP può girare come processo locale su `stdio`, esponendo strumenti al tuo agente via protocollo standard. Questo ti permette di riutilizzare l'ecosistema crescente di server MCP — accesso filesystem, operazioni git, query database — completamente offline.

La postura di sicurezza è diversa dal cloud, ma non assente: un server MCP locale gira ancora con i permessi del tuo utente, quindi limita ciò che può toccare (una directory progetto, non tutta la tua home) e tratta i suoi output come input da validare.

## Schemi ibridi cloud-e-locali

Local-first non significa solo locale. I sistemi maturi instradano per sensibilità e difficoltà:

| Situazione | Dove gira |
| --- | --- |
| Codice/dati sensibili o offline | **SLM locale** |
| Compito semplice e delimitato | **SLM locale** (economico, veloce) |
| Ragionamenti multi-hop complessi su dati non sensibili | **Modello cloud** |
| Tutto, durante un blackout | **SLM locale** (degradazione graduale) |

Questo rispecchia l'idea di **model routing** della Lezione 16 — tranne che uno dei "modelli" ora è la tua macchina. Un design robusto ricade sul locale quando il cloud non è disponibile, quindi l'agente degrada in qualità anziché fallire del tutto.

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

Apri [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) e segui passo passo. Costruirai un **assistente di ingegneria locale** che gira interamente sulla tua postazione di lavoro e può:

1. **Chiamare strumenti** — tramite richiamo di funzione Qwen con Foundry Local.
2. **Eseguire operazioni locali su file** — elencare e leggere file in una directory di progetto.
3. **Analizzare codice** — elaborare metriche base su un file sorgente.
4. **Cercare nella documentazione** — RAG locale su una cartella docs con Chroma.
5. **Usare MCP** — connettersi a un server MCP locale (con salto elegante se nessuno è configurato).

Non viene usata alcuna inferenza cloud in nessun momento.

### Guida passo passo

L'assistente si connette a Foundry Local tramite l'endpoint compatibile OpenAI, quindi il codice agente è quasi identico a quello delle lezioni cloud — cambia solo il client:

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

Nota il controllo sandbox — anche localmente, uno strumento che legge percorsi arbitrari è un rischio. Il notebook limita ogni strumento a una singola radice di progetto.

## Verifica delle conoscenze

Verifica la tua comprensione prima di passare all'esercizio.

**1. Fornisci due motivi concreti per eseguire un agente localmente invece che nel cloud.**

<details>
<summary>Risposta</summary>

Qualsiasi due fra: **privacy** (codice e dati non lasciano la macchina), **costo** (nessun costo per token di inferenza), e **capacità offline** (funziona senza rete — in aereo, in struttura protetta o durante un blackout). I vincoli normativi/compliance che proibiscono l'invio di dati fuori dal dispositivo sono un motivo comune legato alla privacy.
</details>

**2. Qual è la divisione del lavoro raccomandata tra un SLM e i suoi strumenti in un agente locale, e perché?**

<details>
<summary>Risposta</summary>

Lascia che l'SLM **orchestrare** (decidere quale strumento chiamare e con quali argomenti) e lascia che **gli strumenti facciano il lavoro pesante** (leggere file, recuperare docs, calcolare risultati). Gli SLM sono forti nelle decisioni delimitate come la selezione dello strumento ma deboli in conoscenza ampia e ragionamenti multi-hop lunghi, quindi appoggiarsi agli strumenti sfrutta i loro punti di forza.
</details>

**3. Cosa rende possibile riutilizzare il codice agente cloud con Foundry Local?**

<details>
<summary>Risposta</summary>

Foundry Local espone un **endpoint HTTP compatibile OpenAI**. L'SDK OpenAI e il client OpenAI del Agent Framework funzionano con esso cambiando solo `base_url` (e usando una chiave API locale di segnaposto). Tutto il resto del codice agente rimane uguale.
</details>

**4. Perché usiamo specificamente un modello Qwen per il richiamo di funzione e non qualsiasi SLM?**

<details>
<summary>Risposta</summary>

Perché un agente deve produrre chiamate a strumenti affidabili e ben formate. Molti SLM possono chattare ma emettono strutture di chiamata a strumenti malformate o incoerenti. I modelli Qwen sono addestrati per il richiamo di funzione e producono chiamate coerenti, ciò che trasforma un modello di chat locale in un agente locale funzionante.
</details>

**5. Nella pipeline RAG locale, quali componenti girano sulla macchina?**

<details>
<summary>Risposta</summary>

Tutti: il modello di embedding, il database vettoriale (Chroma, su disco), il passo di recupero, e l'SLM. I documenti sono incorporati localmente, memorizzati localmente, recuperati localmente e ragionati da un modello locale — nessun componente tocca il cloud.
</details>

**6. Un server MCP locale gira sulla tua macchina. Lo rende automaticamente sicuro? Quale precauzione dovresti comunque prendere?**

<details>
<summary>Risposta</summary>

No. Un server MCP locale gira con i permessi del tuo utente, quindi può accedere a tutto ciò a cui puoi accedere tu. Limitane l'ambito a ciò di cui ha bisogno (per esempio, una singola directory di progetto anziché tutta la tua home) e tratta i suoi output come input da validare prima di agire su di essi.
</details>

**7. Descrivi una regola di routing ibrido sensata che includa un modello locale.**

<details>
<summary>Risposta</summary>

Instrada richieste sensibili o offline verso l'SLM locale; instrada compiti semplici e delimitati verso l'SLM locale per velocità e costo; instrada ragionamenti multi-hop complessi su dati non sensibili a un modello cloud; e ricade sull'SLM locale se il cloud non è disponibile così che l'agente degrada gradualmente invece di fallire. Questo è il model routing (Lezione 16) con la macchina locale come uno dei modelli.
</details>

**8. Qual è una cifra realistica minima di RAM per far girare l'agente locale in questa lezione, e cosa ti dà più RAM?**

<details>
<summary>Risposta</summary>

Circa **8 GB** è un minimo realistico; 16 GB+ è confortevole. Più RAM ti permette di far girare modelli più grandi e capaci e tenere più contesto in memoria. Una GPU o NPU accelera l'inferenza ma non è richiesta — Foundry Local seleziona una build CPU quando non è disponibile un acceleratore.
</details>

## Esercizio

Estendi l'assistente di ingegneria locale in un **revisore di documentazione locale** per un piccolo progetto a tua scelta (usa una delle cartelle di lezione di questo repo se vuoi).

La tua consegna dovrebbe:

1. **Indicizzare una vera cartella docs/codice** in Chroma (almeno cinque file).
2. **Aggiungi uno strumento `find_todos`** che scansiona il progetto per commenti `TODO`/`FIXME` e li restituisce con file e numero di riga — mantenendo lo stesso controllo sandbox di `read_file`.
3. **Fai tre domande all’agente** che lo costringano a combinare gli strumenti: una domanda RAG pura, una che richiede la lettura di un file specifico e una che richiede di trovare TODO.
4. **Miscalo**: cronometra ciascuna delle tre risposte e annotale in una cella markdown. Commenta se la latenza è accettabile per il flusso di lavoro che intendi.

Poi scrivi un breve paragrafo su **cosa sposteresti nel cloud e cosa manterresti locale** per questo revisore, e perché. Verrai valutato su come i componenti locali sono collegati correttamente e sulla fondatezza del tuo ragionamento ibrido — non sulla qualità del modello.

## Riepilogo

In questa lezione hai costruito un agente che gira interamente sulla tua macchina:

- Gli **SLM** scambiano ampiezza con privacy, costo e operatività offline — e si distinguono quando **orchestrano strumenti** piuttosto che portare tutta la conoscenza da soli.
- **Foundry Local** serve modelli on-device dietro un **endpoint compatibile OpenAI**, così il codice del tuo agente cloud si trasferisce con una sola riga di modifica.
- I **modelli Qwen con chiamata di funzione** rendono possibile la chiamata affidabile a strumenti locali — e quindi *agenti* locali.
- **Local RAG** (Chroma) e **local MCP** danno capacità all’agente senza lasciar uscire la macchina.
- I **pattern ibridi** ti permettono di instradare per sensibilità e difficoltà, con il locale come fallback elegante.

Questo completa l’arco di deployment: la Lezione 16 ha ampliato gli agenti in Microsoft Foundry, e questa lezione li ha ridotti su una singola workstation. La prossima lezione si concentra sul mantenere sicuri gli agenti distribuiti.

## Risorse Aggiuntive

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Documentazione Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Documentazione Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentazione Qwen funzione chiamata</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Database vettoriale Chroma</a>

## Lezione Precedente

[Deploying Scalable Agents](../16-deploying-scalable-agents/README.md)

## Prossima Lezione

[Securing AI Agents](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->