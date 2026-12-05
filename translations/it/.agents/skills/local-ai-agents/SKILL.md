---
name: local-ai-agents
license: MIT
---
# Creare Agenti AI Locali con Foundry Local e Qwen

> Competenze di supporto per [Lezione 17 – Creare Agenti AI Locali](../../../17-creating-local-ai-agents/README.md).
> Usalo per aiutare un apprendista a costruire un agente che ragiona, chiama strumenti e cerca
> documentazione interamente sulla propria macchina — nessuna inferenza cloud. Basa ogni
> raccomandazione sul contenuto della lezione e sul notebook eseguibile.

## Trigger

Attiva questa competenza quando un apprendista vuole:
- Eseguire un agente **completamente in locale** per motivi di privacy, costo o offline.
- Servire un modello localmente con **Foundry Local** e connettersi tramite l'endpoint compatibile OpenAI.
- Usare un modello **Qwen con chiamata di funzione** per guidare chiamate affidabili a strumenti locali.
- Aggiungere **RAG locale** (Chroma) o un **server MCP locale**.
- Progettare una strategia di instradamento **ibrida** locale/cloud.

## Modello mentale fondamentale

Un SLM scambia ampiezza per privacy, costo e funzionamento offline. La strategia vincente:
**lascia che l'SLM orchestrasse e che siano gli strumenti a fare il lavoro pesante.** Il
modello non deve *conoscere* la base di codice — deve sapere quando chiamare
`read_file` e `search_docs`. Questo gioca a favore di un SLM (decisioni limitate
come la selezione degli strumenti) e aiuta a evitare i suoi punti deboli (conoscenza ampia, ragionamento multi-hop lungo).


## Perché questi elementi specifici

- **Foundry Local** espone un **endpoint HTTP compatibile OpenAI**, quindi il codice dell'agente cloud si trasferisce cambiando solo `base_url` (e usando una chiave API locale temporanea). Seleziona automaticamente la migliore build (CPU/GPU/NPU) per la macchina.
- I modelli **Qwen** sono addestrati per la chiamata di funzione e generano chiamate a strumenti ben formate in modo consistente — questo trasforma un modello *chat* locale in un *agente* locale.
- **Chroma** gira in-process e memorizza i vettori su disco, così tutta la pipeline RAG (embed → memorizza → recupera → ragiona) resta locale.
- **MCP** è un trasporto, non un servizio cloud: un server MCP può girare localmente su `stdio`.

## Elementi essenziali per la configurazione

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

~8 GB di RAM sono un minimo realistico; una GPU/NPU aiuta ma non è obbligatoria.

## Modelli chiave da riprodurre

Indirizza l'apprendista al notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Strumenti isolati (sandboxed)**: ogni strumento file risolve i percorsi e rifiuta qualsiasi cosa fuori da una singola radice di progetto — anche in locale, uno strumento gira con i permessi dell'utente.
- **Ciclo di chiamata strumenti**: registra strumenti con lo schema OpenAI, esegue gli strumenti richiesti localmente, passa i risultati indietro, ripete fino a una risposta finale.
- **RAG Locale**: inserisci documenti in una collezione Chroma; `search_docs` restituisce i top-k chunks.
- **MCP Locale**: connetti a un server locale su `stdio`; limitane l'ambito a una directory di progetto e verifica i risultati.

## Instradamento ibrido (locale come uno dei modelli)

| Situazione | Dove gira |
|-----------|---------------|
| Dati sensibili / offline | SLM Locale |
| Compito semplice e limitato | SLM Locale (economico, veloce) |
| Ragionamento multi-hop difficile su dati non sensibili | Modello Cloud |
| Interruzione cloud | SLM Locale (degrado graduale) |

Questo rispecchia l'idea di routing dei modelli della Lezione 16, con la workstation come una
delle rotte. Preferisci design che cadano su locale in modo che l'agente degradi in
qualità piuttosto che fallire completamente.

## Linee guida per l'assistente

- Mantieni ogni operazione file/strumento limitata a una directory di progetto isolata.
- Non inviare codice o dati al cloud quando l'obiettivo dichiarato dell'apprendista è privacy/offline — mantieni tutta la pipeline locale.
- Imposta aspettative realistiche per la qualità SLM; fai affidamento su strumenti e RAG piuttosto che sulla conoscenza memorizzata del modello.
- Nota che la Lezione 17 **non** ha un endpoint Foundry Responses, quindi l'azione di smoke-test cloud non si applica — valida eseguendo il notebook in locale.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->