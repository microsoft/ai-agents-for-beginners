---
name: deploying-scalable-agents
license: MIT
---
# Distribuire agenti scalabili con Microsoft Foundry

> Skill complementare per [Lezione 16 – Distribuzione di agenti scalabili](../../../16-deploying-scalable-agents/README.md).
> Usala per aiutare chi apprende a portare un agente dal prototipo a una distribuzione
> di produzione scalabile e osservabile. Basa ogni raccomandazione sui contenuti della lezione e
> sul notebook eseguibile; non inventare API di Foundry.

## Attivatori

Attiva questa skill quando chi apprende vuole:
- Distribuire un agente in Microsoft Foundry come **agente ospitato** e renderlo versionato/osservabile.
- Scegliere tra i modelli di distribuzione **ospitato dal client, agente ospitato e flusso di lavoro dell'agente**.
- Aggiungere **instradamento dei modelli**, **memorizzazione nella cache delle risposte** o **concorrenza limitata** per controllare latenza e costi.
- Aggiungere un **gate di valutazione** per impedire il rilascio di una versione scadente dell'agente.
- Aggiungere un passaggio di **approvazione con intervento umano** per le azioni ad alto rischio.
- Strumentare un agente con il tracciamento **OpenTelemetry** per l'osservabilità in produzione.
- Eseguire un **test di smoke** su un agente distribuito come rapido gate post-distribuzione.

## Modello mentale di base

Un agente di produzione è costituito perlopiù dallo scheletro operativo *attorno* al modello (~80%),
non dal modello stesso. Associa ogni raccomandazione a uno di questi aspetti:

| Aspetto | Prototipo → Produzione |
|---------|------------------------|
| Hosting | notebook → servizio ospitato con versioni |
| Identità | il tuo `az login` → identità gestita + RBAC con ambito limitato |
| Stato | in memoria → archivio esterno di thread/memoria |
| Errori | traceback → nuovi tentativi, fallback, avvisi |
| Costi | "pochi centesimi" → monitorati, instradati, memorizzati nella cache, con budget |
| Qualità | valutazione a occhio → gate di valutazione automatizzato |
| Fiducia | approvi tu → criteri + intervento umano |

## Modelli di distribuzione (scegline uno o combinali)

1. **Ospitato dal client** — il ciclo di ragionamento viene eseguito nel tuo processo. Massimo controllo; gestisci tu scalabilità/stato.
2. **Agente ospitato (Foundry Agent Service)** — Foundry ospita il ciclo, archivia i thread, applica RBAC e sicurezza dei contenuti e mostra l'agente nel portale. Meno controllo, molto meno carico operativo.
3. **Flusso di lavoro dell'agente** — più agenti/strumenti composti in un grafo con diramazioni, nodi di approvazione e punti di controllo persistenti.

## Ciclo di vita (il ciclo che porta un agente al rilascio)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**La valutazione offline è un gate, non un ripensamento** — una versione non viene rilasciata
se non supera la soglia. L'osservabilità online rimanda gli errori reali
ai set di test offline.

## Leve per scalabilità e costi (in ordine di priorità)

1. **Scegliere un modello della dimensione giusta** — usa il modello più piccolo che supera il gate di valutazione.
2. **Instradare in base alla complessità** — modello piccolo/veloce per le richieste semplici, modello grande per il ragionamento vero e proprio (classificatore personalizzato o Foundry Model Router).
3. **Memorizzare nella cache** — gestire richieste quasi duplicate senza invocare un modello.
4. **Progettazione senza stato + concorrenza limitata** — esternalizzare lo stato; riprovare con attesa progressiva.

## Modelli chiave da riprodurre

Indirizza chi apprende a questi elementi del notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Gestore delle richieste**: cache → instradamento in base alla complessità → span di tracciamento → esecuzione → cache.
- **Gate di valutazione**: assegna un punteggio a un set di test offline; restituisce `pass_rate >= threshold` e distribuisce solo se è vero.
- **Approvazione umana**: `@tool(approval_mode="always_require")` per azioni come i rimborsi di importo elevato.
- **Tracciamento**: racchiudi ogni richiesta in `tracer.start_as_current_span(...)` e imposta attributi come `routed.model`, `customer.id`.

## Test di smoke su un agente distribuito

Dopo la distribuzione, verifica che l'endpoint risponda davvero (una distribuzione contrassegnata come riuscita può comunque
non dare risposta). Usa l'azione [Test di smoke dell'IA](https://github.com/marketplace/actions/ai-smoke-test)
tramite [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
con il catalogo in [`tests/`](../../../tests/README.md). Il runner invia con POST ogni
prompt a `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
e verifica il testo della risposta. Usa **Foundry Agent Consumer** sull'agente o
sul progetto per più agenti. Richiedi un token per il pubblico di Foundry.

Applica i gate in sequenza: **test di smoke** (raggiungibile/risponde, a ogni distribuzione) → **valutazione
offline** (qualità sufficiente per il rilascio, prima della promozione) → **valutazione online** (come
si comporta nell'uso reale, in modo continuativo).

## Controlli aziendali

- **RBAC**: assegna a ogni agente ospitato un'identità gestita con privilegi minimi.
- **MCP in produzione**: considera ogni server MCP un confine non attendibile — fissa la versione, limita l'ambito della sua identità, convalida gli output, limita la frequenza e non esporre mai segreti.

## Linee guida per l'assistente

- Preferisci il modello canonico `FoundryChatClient(...)` + `provider.as_agent(...)` usato in tutto il corso.
- Non promettere risultati in tempo reale su Azure che non hai verificato; consiglia il flusso di lavoro del test di smoke per confermare una distribuzione.
- Tieni collegati i consigli sulla valutazione e sui costi: la valutazione stabilisce il livello minimo di qualità, l'instradamento/la memorizzazione nella cache mantengono i costi vicini a quel livello.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->