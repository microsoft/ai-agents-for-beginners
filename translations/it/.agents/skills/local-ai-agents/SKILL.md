---
name: local-ai-agents
license: MIT
description: 'Crea agenti IA local-first che funzionano interamente sulla workstation
  di uno sviluppatore con Microsoft Foundry Local e modelli Qwen con chiamata di funzioni.
  Tratta Small Language Models (SLM), l''endpoint locale compatibile con OpenAI, strumenti
  locali isolati in sandbox, RAG locale con Chroma, server MCP locali, instradamento
  ibrido cloud/locale e i compromessi in termini di privacy/costi/funzionamento offline.
  Basato sulla Lezione 17 di AI Agents for Beginners. USE FOR: eseguire un agente
  localmente, agente offline, agente sul dispositivo, Foundry Local, chiamata di funzioni
  Qwen, chiamata di strumenti locali, RAG locale, database vettoriale Chroma, server
  MCP locale, agente che tutela la privacy, agente ibrido locale e cloud, agente basato
  su un piccolo modello linguistico, assistente di ingegneria sulla mia macchina.
  DO NOT USE FOR: distribuire agenti su larga scala nel cloud (usa deploying-scalable-agents
  / Lezione 16), apprendere il concetto alla base del tuo primo agente (Lezione 01),
  agenti ospitati su Foundry (cloud), provisioning di cluster GPU / inferenza lato
  server.'
---
# Creare agenti IA locali con Foundry Local e Qwen

> Skill complementare per [Lezione 17 – Creare agenti IA locali](../../../17-creating-local-ai-agents/README.md).
> Usala per aiutare chi apprende a creare un agente capace di ragionare, chiamare strumenti e cercare
> nella documentazione interamente sul proprio computer — senza inferenza nel cloud. Basa ogni
> raccomandazione sui contenuti della lezione e sul notebook eseguibile.

## Attivazione

Attiva questa skill quando chi apprende vuole:
- Eseguire un agente **interamente sul dispositivo** per motivi di privacy, costi o uso offline.
- Eseguire un modello in locale con **Foundry Local** e collegarlo tramite l'endpoint compatibile con OpenAI.
- Usare un modello **Qwen con chiamata di funzioni** per gestire chiamate affidabili agli strumenti in locale.
- Aggiungere **RAG locale** (Chroma) o un **server MCP locale**.
- Progettare una strategia di instradamento **ibrida** locale/cloud.

## Modello mentale fondamentale

Uno SLM sacrifica l'ampiezza delle capacità in favore di privacy, costi ridotti e funzionamento offline. La strategia vincente è
la seguente: **lasciare che lo SLM coordini e che siano gli strumenti a svolgere il lavoro più impegnativo.** Il
modello non ha bisogno di *conoscere* la codebase: deve sapere quando chiamare
`read_file` e `search_docs`. Questo valorizza i punti di forza di uno SLM (decisioni circoscritte
come la selezione degli strumenti) e lo tiene lontano dai suoi punti deboli (conoscenze ampie, lunghe catene
di ragionamento).

## Perché proprio questi componenti

- **Foundry Local** espone un **endpoint HTTP compatibile con OpenAI**, così il codice dell'agente cloud si trasferisce modificando solo `base_url` (e usando una chiave API locale segnaposto). Inoltre seleziona automaticamente la build migliore (CPU/GPU/NPU) per il computer.
- **I modelli** Qwen sono addestrati per la chiamata di funzioni e producono chiamate agli strumenti ben formate con regolarità: è questo che trasforma un modello locale di *chat* in un *agente*.
- **Chroma** viene eseguito all'interno del processo e memorizza i vettori su disco, quindi l'intera pipeline RAG (incorpora → archivia → recupera → ragiona) rimane locale.
- **MCP** è un protocollo di trasporto, non un servizio cloud: un server MCP può essere eseguito localmente tramite `stdio`.

## Elementi essenziali della configurazione

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB di RAM sono un minimo realistico; una GPU/o NPU è utile, ma non indispensabile.

## Schemi chiave da riprodurre

Indirizza chi apprende al notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Strumenti isolati in sandbox**: ogni strumento per i file risolve i percorsi e rifiuta qualsiasi percorso al di fuori di un'unica directory principale del progetto; anche in locale, uno strumento opera con i permessi dell'utente.
- **Ciclo di chiamata degli strumenti**: registra gli strumenti usando lo schema tools di OpenAI, esegui localmente gli strumenti richiesti, restituisci i risultati e ripeti fino a ottenere una risposta finale.
- **RAG locale**: inserisci o aggiorna i documenti in una raccolta Chroma; `search_docs` restituisce i blocchi top-k.
- **MCP locale**: collegati a un server locale tramite `stdio`; limita l'ambito a una directory del progetto e convalida i risultati.

## Instradamento ibrido (locale come uno dei modelli)

| Situazione | Dove viene eseguito |
|-----------|---------------|
| Dati sensibili / offline | SLM locale |
| Attività semplice e circoscritta | SLM locale (economico e veloce) |
| Ragionamento multi-hop complesso su dati non sensibili | Modello cloud |
| Interruzione del cloud | SLM locale (degradazione graduale) |

Questo riprende l'idea di instradamento dei modelli della Lezione 16, con la workstation come una
delle possibili destinazioni. Preferisci soluzioni che ripieghino sul locale, in modo che l'agente perda in
qualità anziché smettere del tutto di funzionare.

## Linee guida per l'assistente

- Mantieni ogni operazione dello/strumento per i file confinata in una directory di progetto isolata in sandbox.
- Non inviare codice o dati al cloud se l'obiettivo dichiarato da chi apprende è la privacy/o l'uso offline: mantieni l'intera pipeline in locale.
- Definisci aspettative realistiche sulla qualità degli SLM; fai affidamento sugli strumenti e su RAG anziché sulle conoscenze memorizzate dal modello.
- Nota che la Lezione 17 non dispone di **alcun** endpoint Foundry Responses, quindi l'azione di smoke test nel cloud non è applicabile: convalida eseguendo il notebook in locale.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->