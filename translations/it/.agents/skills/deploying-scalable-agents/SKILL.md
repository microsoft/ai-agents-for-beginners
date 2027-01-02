---
name: deploying-scalable-agents
license: MIT
description: 'Porta un prototipo di agente funzionante a una distribuzione di produzione
  scalabile e osservabile su Microsoft Foundry. Illustra i modelli di distribuzione
  (ospitato dal client, agenti ospitati, flussi di lavoro degli agenti), il ciclo
  di vita dell’agente, il routing dei modelli, la memorizzazione nella cache delle
  risposte, i gate di valutazione, l’approvazione con intervento umano, l’osservabilità
  con OpenTelemetry, l’ottimizzazione dei costi e i test smoke degli agenti distribuiti
  con l’azione AI Smoke Test. Basato sulla Lezione 16 di AI Agents for Beginners.
  USARE PER: distribuire un agente in produzione, scalare un agente, agente ospitato
  su Microsoft Foundry, Foundry Agent Service, routing dei modelli, memorizzazione
  nella cache delle risposte, gate di valutazione, gate di rilascio, flusso di lavoro
  per l’approvazione umana, osservabilità degli agenti, tracciamento degli agenti,
  ottimizzazione dei costi degli agenti, test smoke di un agente ospitato, agente
  di assistenza clienti in produzione. NON USARE PER: creare il primo agente (iniziare
  dalla Lezione 01), eseguire agenti localmente sul dispositivo (usare local-ai-agents
  / Lezione 17), provisioning dell’infrastruttura Azure non correlato agli agenti,
  destinazioni di distribuzione diverse da Foundry.'
---
# Distribuire agenti scalabili con Microsoft Foundry

> Skill complementare per [Lezione 16 – Distribuzione di agenti scalabili](../../../16-deploying-scalable-agents/README.md).
> Usala per aiutare chi apprende a portare un agente dal prototipo a una distribuzione
> di produzione scalabile e osservabile. Fonda ogni raccomandazione sui contenuti della lezione e
> sul notebook eseguibile; non inventare API di Foundry.

## Attivazione

Attiva questa skill quando chi apprende vuole:
- Distribuire un agente in Microsoft Foundry come **agente ospitato** e renderlo versionato e/osservabile.
- Scegliere tra i modelli di distribuzione **con hosting del client, agente ospitato e flusso di lavoro dell'agente** .
- Aggiungere **instradamento dei modelli**, **memorizzazione nella cache delle risposte**, oppure **concorrenza limitata** per controllare latenza e costi.
- Aggiungere un **controllo di valutazione** per impedire la distribuzione di una versione dell'agente non valida.
- Aggiungere un passaggio di **approvazione con intervento umano** per le azioni ad alto rischio.
- Strumentare un agente con il **tracing OpenTelemetry** per l'osservabilità in produzione.
- **Eseguire un test di fumo** su un agente distribuito come rapido controllo dopo la distribuzione.

## Modello mentale fondamentale

Un agente di produzione è perlopiù lo scheletro operativo *che circonda* il modello (~80%),
non il modello stesso. Associa ogni raccomandazione a uno di questi aspetti:

| Aspetto | Dal prototipo alla produzione |
|---------|------------------------|
| Hosting | notebook → servizio ospitato con versioni |
| Identità | la tua `az login` → identità gestita + RBAC con ambito limitato |
| Stato | in memoria → thread esterno/archivio della memoria |
| Errori | traceback → tentativi, fallback, avvisi |
| Costi | «pochi centesimi» → monitorati, instradati, memorizzati nella cache, con budget |
| Qualità | valutazione a occhio → controllo di valutazione automatizzato |
| Fiducia | approvi tu → criteri + intervento umano |

## Modelli di distribuzione (scegline uno o combinali)

1. **Con hosting del client** — il ciclo di ragionamento viene eseguito nel tuo processo. Massimo controllo; gestisci tu la scalabilità/e lo stato.
2. **Agente ospitato (Foundry Agent Service)** — Foundry ospita il ciclo, archivia i thread, applica RBAC e/sicurezza dei contenuti e mostra l'agente nel portale. Meno controllo, ma una superficie operativa molto più ridotta.
3. **Flusso di lavoro dell'agente** — più agenti e/strumenti composti in un grafo con diramazioni, nodi di approvazione e checkpoint persistenti.

## Ciclo di vita (il ciclo che porta un agente alla distribuzione)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**La valutazione offline è un controllo fondamentale, non un ripensamento** — una versione non viene distribuita
a meno che non superi la soglia. L'osservabilità online riporta gli errori reali
nel set di test offline.

## Leve per scalabilità e costi (in ordine di priorità)

1. **Scegliere un modello della dimensione adeguata** — usa il modello più piccolo che supera il controllo di valutazione.
2. **Instradare in base alla complessità** — un modello piccolo e/veloce per le richieste semplici, uno grande per il ragionamento vero e proprio (un classificatore fai-da-te o Foundry Model Router).
3. **Memorizzare nella cache** — gestisci richieste quasi identiche senza chiamare un modello.
4. **Progettazione senza stato + concorrenza limitata** — esternalizza lo stato; riprova con attese progressive.

## Schemi chiave da riprodurre

Indica a chi apprende questi elementi del notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Gestore delle richieste**: cache → instradamento in base alla complessità → span di tracing → esecuzione → cache.
- **Controllo di valutazione**: valuta un set di test offline; restituisci `pass_rate >= threshold` e distribuisci solo se è true.
- **Approvazione umana**: `@tool(approval_mode="always_require")` per azioni come i rimborsi di importo elevato.
- **Tracing**: avvolgi ogni richiesta in `tracer.start_as_current_span(...)` e imposta attributi come `routed.model`, `customer.id`.

## Test di fumo di un agente distribuito

Dopo la distribuzione, verifica che l'endpoint risponda davvero (anche una distribuzione riuscita può rimanere
silenziosa). Usa l'azione [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
tramite [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
con il catalogo in [`tests/`](../../../tests/README.md).
Il runner invia via POST ogni `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
all'endpoint e verifica il testo della risposta. Usa **Foundry Agent Consumer** sull'agente oppure
sul progetto per più agenti. Richiedi un token per l'audience di Foundry.

Organizza i controlli a livelli: **test di fumo** (raggiungibile/e funzionante, a ogni distribuzione) → **valutazione
offline** (abbastanza buona da poter essere distribuita, prima della promozione) → **valutazione online** (come
si comporta sul campo, in modo continuo).

## Controlli aziendali

- **RBAC**: assegna a ogni agente ospitato un'identità gestita con privilegi minimi.
- **MCP in produzione**: considera ogni server MCP un confine non attendibile: blocca la versione, limita l'ambito della sua identità, convalida gli output, limita la frequenza delle richieste e non esporre mai segreti.

## Linee guida per l'assistente

- Preferisci il `FoundryChatClient(...)` + `provider.as_agent(...)` utilizzato in tutto il corso.
- Non promettere risultati in tempo reale su Azure che non hai verificato; consiglia il flusso di lavoro di test di fumo per confermare una distribuzione.
- Mantieni collegati i consigli su valutazione e costi: la valutazione stabilisce il livello minimo di qualità; l'instradamento/e la memorizzazione nella cache mantengono i costi vicini a quel livello.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->