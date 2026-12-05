# Distribuire agenti scalabili con Microsoft Foundry

![Distribuire agenti scalabili](../../../translated_images/it/lesson-16-thumbnail.d78cace536bc5d50.webp)

Fino a questo punto del corso hai costruito agenti che girano sul tuo laptop, all'interno di un notebook, guidati da `az login` e da una manciata di variabili d'ambiente. Questo è esattamente il modo giusto per imparare. Non è il modo giusto per far girare un agente su cui migliaia di clienti fanno affidamento alle 3 del mattino.

Questa lezione riguarda il divario tra "funziona sulla mia macchina" e "funziona, in modo affidabile e conveniente, in produzione." Chiudiamo questo divario usando **Microsoft Foundry** e il **Microsoft Foundry Agent Service**, e lo facciamo costruendo un agente reale di supporto clienti che dispone di strumenti, recupero, memoria, valutazione e monitoraggio.

## Introduzione

Questa lezione coprirà:

- La differenza tra un **agente prototipo** e un **agente distribuito**, e perché la transizione riguarda principalmente tutto ciò che *sta intorno* al modello.
- I **modelli di distribuzione** per agenti: ospitato dal client, ospitato dal servizio (Agenti ospitati), e orchestrato tramite workflow.
- Il **ciclo di vita dell'agente** su Microsoft Foundry — creare, versionare, distribuire, valutare, monitorare, ritirare.
- Le **strategie di scaling**: instradamento modello, caching, concorrenza e design senza stato.
- **Osservabilità** con OpenTelemetry e tracing di Foundry.
- **Ottimizzazione dei costi** tramite selezione del modello, instradamento e gate di valutazione.
- **Considerazioni aziendali**: governance, approvazione umana, e gestione sicura dei server MCP in produzione.

## Obiettivi di apprendimento

Dopo aver completato questa lezione, saprai come:

- Scegliere il modello di distribuzione giusto per un determinato carico di lavoro agente.
- Distribuire un agente al Microsoft Foundry Agent Service affinché venga versionato, governato e reso osservabile.
- Strumentare un agente per il tracing e collegare una pipeline di valutazione che venga eseguita prima di ogni rilascio.
- Applicare l'instradamento del modello e il caching per tenere sotto controllo latenza e costi su larga scala.
- Aggiungere un gate di approvazione umana per azioni ad alto rischio e integrare un server MCP in modo sicuro per la produzione.

## Prerequisiti

Questa lezione presuppone che tu abbia completato le lezioni precedenti e che tu sia a tuo agio con:

- Costruire agenti con il [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lezione 14).
- [Uso degli Strumenti](../04-tool-use/README.md) (Lezione 4) e [Agentic RAG](../05-agentic-rag/README.md) (Lezione 5).
- [Memoria Agente](../13-agent-memory/README.md) (Lezione 13) e [Protocolli Agentici / MCP](../11-agentic-protocols/README.md) (Lezione 11).
- [Osservabilità e Valutazione](../10-ai-agents-production/README.md) (Lezione 10) — questa lezione si basa direttamente su questa.

Ti servirà anche:

- Un **abbonamento Azure** e un **progetto Microsoft Foundry** con almeno un modello chat distribuito.
- La **CLI di Azure** autenticata (`az login`).
- Python 3.12+ e i pacchetti nel repository [`requirements.txt`](../../../requirements.txt).

## Da Prototipo a Produzione: cosa cambia realmente

Un agente prototipo e un agente di produzione condividono lo stesso ciclo principale — ragionare, chiamare gli strumenti, rispondere. Ciò che cambia è tutto ciò che avvolge quel ciclo. Il modello rappresenta forse il 20% di un agente di produzione; l'altro 80% è lo scheletro operativo.

| Aspetto | Prototipo | Produzione |
| --- | --- | --- |
| **Hosting** | Esegue nel tuo notebook | Esegue come servizio ospitato, versionato e distribuito |
| **Identità** | Il tuo token `az login` | Identità gestita con RBAC limitato |
| **Stato** | In memoria, perso al riavvio | Esternalizzato (thread store, servizio memoria) |
| **Guasti** | Vedi il traceback | Ritenta, fallback, dead-letter, allarmi |
| **Costo** | "Sono pochi centesimi" | Tracciato per richiesta, instradato, cache, budgettato |
| **Qualità** | Controlli visivi l'output | Valutato automaticamente prima di ogni rilascio |
| **Fiducia** | Approvi ogni azione | Politiche + supervisione umana per azioni rischiose |

Tieni presente questa tabella. Ogni sezione qui sotto corrisponde a una di queste righe.

## Modelli di distribuzione degli agenti

Ci sono tre modelli che userai, spesso in combinazione.

Prima di scegliere un runtime di produzione, confronta i [tipi di agenti Microsoft a colpo d'occhio nella Lezione 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Scegli un agente Foundry prompt quando modello, istruzioni e strumenti sono sufficienti, o un agente ospitato quando hai bisogno del tuo framework, stato, middleware o orchestrazione multi-agente. Un agente prompt con il Microsoft Copilot harness (anteprima) aggiunge lavoro gestito multi-step su file, strumenti e capacità, ma Microsoft non raccomanda questa anteprima per carichi di lavoro di produzione. L'harness è una scelta runtime per un agente prompt, non un tipo di agente separato.

### 1. Agenti ospitati dal client

L'oggetto agente vive all'interno del processo della *tua* applicazione. Il tuo codice chiama direttamente il fornitore di modelli; il ciclo di ragionamento gira nel tuo servizio. Questo è ciò che ogni lezione precedente ha fatto.

- **Usalo quando** hai bisogno di completo controllo sul ciclo, middleware personalizzato, o stai integrando l'agente all'interno di un backend esistente.
- **Contro**: devi gestire autonomamente scalabilità, stato e resilienza.

### 2. Agenti ospitati (Foundry Agent Service)

Pacchetta il tuo codice agente e framework in un container. Il tuo codice possiede il ciclo di ragionamento e l'orchestrazione; Foundry esegue il container e fornisce endpoint, identità, scalabilità e osservabilità. Questo è diverso da un agente prompt, dove Foundry controlla anche l'orchestrazione.

- **Usalo quando** hai bisogno di un tuo framework, stato, middleware, o orchestrazione multi-agente con hosting gestito da Foundry.
- **Contro**: mantieni comunque la logica e le dipendenze dell'agente, anche se Foundry gestisce l'hosting.

### 3. Workflow degli agenti

Più agenti (e strumenti) sono composti in un grafo con flusso di controllo esplicito — passaggi sequenziali, diramazioni, nodi di approvazione umana e checkpoint duraturi che possono mettere in pausa e riprendere. Questa è la capacità **Workflow** del Microsoft Agent Framework applicata a scala di distribuzione.

- **Usalo quando** un singolo compito coinvolge più agenti specializzati o richiede un passaggio di approvazione intermedio.
- **Contro**: più componenti in movimento; necessita di osservabilità a livello di orchestrazione.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## Il ciclo di vita dell'agente su Microsoft Foundry

Distribuire un agente non è una operazione `push` una tantum. È un ciclo, e somiglia molto a un ciclo di rilascio software perché esattamente questo è.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

L'idea chiave, ripresa da [Lezione 10](../10-ai-agents-production/README.md): **la valutazione offline è una soglia, non un ripensamento.** Una nuova versione dell'agente non viene rilasciata a meno che non superi le tue soglie di valutazione. L'osservabilità online poi alimenta i fallimenti reali nel tuo set di test offline. Questo è tutto il ciclo.

## Strategie di Scalabilità

Scalare un agente è diverso dal scalare un'API web senza stato, perché ogni richiesta può attivare molteplici chiamate costose a modelli e strumenti. Quattro tecniche sopportano la maggior parte del carico.

**Gestione senza stato delle richieste.** Non mantenere alcuno stato per utente nella memoria del processo. Conserva i thread di conversazione nel thread store di Foundry o in un servizio di memoria in modo che qualsiasi istanza possa gestire qualsiasi richiesta. Questo è ciò che ti permette di scalare orizzontalmente — aggiungi istanze, niente sessioni sticky.

**Routing dei modelli.** Non ogni richiesta ha bisogno del tuo modello più capace (e più costoso). Instrada richieste semplici — classificazione dell'intento, risposte fattuali brevi — a un modello piccolo e veloce, e riserva il modello grande per il ragionamento genuino. Il **Model Router** di Foundry può farlo per te, oppure puoi implementare un classificatore leggero da solo. Costruirai la versione fai-da-te nel laboratorio.

**Caching delle risposte.** Molte richieste di supporto sono quasi duplicati ("come resetto la mia password?"). Memorizza nella cache le risposte alle domande comuni e servile senza fare chiamate al modello. Anche un modesto tasso di cache hit riduce significativamente costo e latenza.

**Concorrenza e backpressure.** I fornitori di modelli hanno limiti di velocità. Limita la concorrenza, usa ripetizioni con backoff esponenziale e gestisci i fallimenti con grazia (una risposta in coda "ci stiamo lavorando" è meglio di un errore 500).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## Osservabilità in Produzione

Non puoi gestire ciò che non puoi vedere. Come trattato nella Lezione 10, il Microsoft Agent Framework emette tracciamenti **OpenTelemetry** nativamente — ogni chiamata al modello, invocazione di uno strumento e passaggio di orchestrazione diventa uno span. In produzione esporti quegli span su Microsoft Foundry (o qualsiasi backend compatibile OTel) così puoi:

- Tracciare una singola lamentela cliente end-to-end attraverso ogni chiamata a modelli e strumenti.
- Monitorare la latenza p50/p95 e il costo per richiesta nel tempo.
- Allertare su picchi di tasso di errore e anomalie di costo prima che i tuoi utenti (o il team finanziario) se ne accorgano.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attributi come `customer.tier` e `routed.model` sono ciò che trasforma una parete di tracciamenti in domande rispondibili ("i clienti enterprise vengono indirizzati troppo spesso al modello piccolo?").

## Ottimizzazione dei Costi

Il costo negli agenti in produzione è dominato dai token. Tre leve, in ordine di impatto:

1. **Dimensiona correttamente il modello.** Un modello piccolo che supera la tua soglia di valutazione è quasi sempre più economico di uno grande che la supera ugualmente. Usa la valutazione per *dimostrare* che il modello piccolo è abbastanza buono invece di scegliere per default il modello più grande per precauzione.
2. **Instradamento per complessità.** Come sopra — paga il prezzo del modello grande solo per le richieste che necessitano di ragionamento con tale modello.
3. **Cache aggressiva.** La chiamata al modello più economica è quella che non effettui mai.

Le soglie di valutazione e il controllo dei costi sono la stessa disciplina vista da due angolazioni: la valutazione ti dice il *pavimento di qualità*, l'instradamento e la cache ti mantengono il più possibile vicino al *costo* di quel pavimento.

## Considerazioni per il Deployment Aziendale

**Governance.** Gli Agenti Hosted ereditano RBAC, sicurezza dei contenuti e logging di audit di Foundry. Dai a ogni agente un'identità gestita con i privilegi minimi necessari — accesso in sola lettura alla base di conoscenza, accesso limitato all'API di ticketing, niente di più.

**Intervento umano nel ciclo.** Alcune azioni sono troppo importanti per essere automatizzate completamente — emettere un rimborso, cancellare un account, passare a un team legale. Il Microsoft Agent Framework supporta strumenti **che richiedono approvazione**: l'agente propone l'azione, l'esecuzione si mette in pausa, un umano approva o rifiuta, e il flusso di lavoro riprende. Hai visto il primitivo in [Lezione 6](../06-building-trustworthy-agents/README.md); qui lo distribuisci.

**MCP in produzione.** [MCP](../11-agentic-protocols/README.md) permette al tuo agente di consumare strumenti esterni attraverso un'interfaccia standard. In produzione, tratta ogni server MCP come un confine non affidabile: fissa la versione del server, eseguilo con un'identità limitata, valida i suoi output, e non esporre mai i segreti ad esso. Un server MCP è una dipendenza, e le dipendenze vanno patchate, supervisionate e soggette a limiti di velocità.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

Quei tre diagrammi — sviluppo, deployment, runtime — sono lo stesso agente in tre fasi della sua vita. Il laboratorio che segue ti guiderà nella sua costruzione.

## Laboratorio Pratico: Un Agente di Supporto Cliente Pronto per la Produzione

Apri [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) e seguilo dall'inizio alla fine. Assemblerai un **agente di supporto clienti Contoso** con ogni preoccupazione di produzione incorporata:

1. **Chiamata degli strumenti** — consulta lo stato degli ordini e apri ticket di supporto.
2. **RAG** — rispondi a domande sulla policy da una base di conoscenza (Azure AI Search, con fallback in memoria per far girare il notebook senza risorsa Search).
3. **Memoria** — ricorda il cliente attraverso i turni della conversazione.
4. **Instradamento dei modelli** — un classificatore di complessità indirizza ogni richiesta a un modello piccolo o grande.
5. **Caching delle risposte** — le domande ripetute sono servite dalla cache.
6. **Approvazione umana** — i rimborsi oltre una soglia aspettano il via libera umano.
7. **Pipeline di valutazione** — un piccolo set di test offline valuta l'agente e funge da soglia di rilascio.
8. **Osservabilità** — tracciamento OpenTelemetry intorno a ogni richiesta.

### Spiegazione Passo-passo

Il notebook è organizzato in modo che ogni preoccupazione di produzione sia una sezione autonoma ed eseguibile. Il cuore è il gestore delle richieste con instradamento più caching:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

La soglia di valutazione che protegge un rilascio è così:

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

Leggi ogni riga — il notebook mantiene i primitivi volutamente piccoli in modo che nulla sia nascosto dietro una chiamata a framework.

## Validazione di un Agente Distribuito con Smoke Test

La soglia di valutazione sopra gira *offline* contro il tuo oggetto agente. Una volta che l'agente è distribuito come Hosted Agent, ti serve un controllo in più, ancora più economico: **l'endpoint distribuito risponde davvero?**

Distribuire "con successo" dimostra solo che il piano di controllo ha accettato la definizione — non dimostra che l'agente risponda. Una dipendenza mancante, un routing dei modelli errato o una connessione scaduta possono lasciare un deployment verde che non restituisce nulla. Un **smoke test** cattura questo in pochi secondi, ad ogni deploy, senza i costi di una valutazione completa.

Questo repository fornisce una pipeline di smoke test pronta all'uso costruita sull'[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalogo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contiene prompt e asserzioni per l'agente di supporto Contoso (risposte basate su policy, ricerca ordini, mantenersi sul tema e continuità multi-turno). I cataloghi per gli agenti delle altre lezioni vivono accanto ad esso — vedi [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) effettua il login con Azure OIDC e invia in POST ogni prompt all'endpoint Responses dell'agente, fallendo il lavoro in caso di mancata asserzione.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Eseguilo dalla scheda **Actions** una volta che il tuo agente è stato distribuito, fornendo l'endpoint del progetto Foundry e il nome dell'agente. L'identità federata necessita del ruolo **Azure AI User** nell'ambito del progetto Foundry. Pensa agli strati come a una piramide: i test smoke (raggiungibile e risponde?) vengono eseguiti a ogni distribuzione, la valutazione offline (abbastanza buona per il rilascio?) si esegue prima della promozione, e la valutazione online (come si comporta nel mondo reale?) viene eseguita continuamente.

## Verifica della Conoscenza

Metti alla prova la tua comprensione prima di passare all'assegnazione.

**1. Più o meno, quanto del agente di produzione è "il modello" e cos’è il resto?**

<details>
<summary>Risposta</summary>

Il modello è una minoranza del sistema — spesso citato attorno al 20%. Il resto è lo scheletro operativo: hosting e versioning, identità e RBAC, stato esternalizzato, gestione degli errori, tracciamento dei costi, valutazione e controlli con intervento umano. Passare in produzione riguarda principalmente la costruzione di tutto *intorno* al ciclo di ragionamento.
</details>

**2. Quando si sceglierebbe un Hosted Agent rispetto a un agente ospitato dal client?**

<details>
<summary>Risposta</summary>

Scegli un agente hosted quando vuoi mantenere il tuo framework e ciclo di ragionamento mentre Foundry gestisce l’hosting del container, l’endpoint, il scaling, l’identità e l’osservabilità. Mantieni comunque il tuo codice e le dipendenze. Scegli un agente client-hosted quando quel codice deve rimanere nel processo della tua applicazione; scegli un prompt agent quando vuoi che Foundry gestisca anche l’orchestrazione.
</details>

**3. Perché un agente scalabile deve essere stateless nella memoria del suo processo?**

<details>
<summary>Risposta</summary>

Così qualsiasi istanza può gestire qualsiasi richiesta, il che permette il scaling orizzontale senza sessioni sticky. Lo stato della conversazione per utente è esternalizzato in un archivio thread o servizio di memoria. Se lo stato fosse nella memoria del processo, lo perderesti al riavvio e non potresti distribuire il carico liberamente.
</details>

**4. Quale problema risolve il model routing e come si lega alla valutazione?**

<details>
<summary>Risposta</summary>

Il routing invia le richieste semplici a un modello piccolo, economico e veloce e riserva il modello grande per il vero ragionamento, controllando sia la latenza che il costo. È legato alla valutazione perché questa *dimostra* che il modello piccolo è sufficientemente valido per una classe di richieste — il routing senza valutazione è un azzardo.
</details>

**5. Cos’è una "evaluation gate" e dove si colloca nel ciclo di vita?**

<details>
<summary>Risposta</summary>

Una evaluation gate esegue un test set offline su una nuova versione dell’agente e blocca la distribuzione se la soglia di superamento non viene raggiunta. Si colloca tra "version" e "deploy" nel ciclo di vita, facendo della qualità una condizione necessaria per il rilascio anziché qualcosa da controllare dopo la pubblicazione.
</details>

**6. Perché un server MCP dovrebbe essere trattato come un confine non fidato in produzione?**

<details>
<summary>Risposta</summary>

Perché è una dipendenza esterna a cui il tuo agente chiama. Dovresti fissare la sua versione, eseguirlo con un'identità limitata, validare i suoi output, limitare il rate e non esporre mai segreti — la stessa disciplina che applichi a ogni dipendenza di terze parti. I suoi output confluiscono nel ragionamento del tuo agente, quindi la fiducia non validata è un rischio per la sicurezza.
</details>

**7. Quale singolo cambiamento di solito ha l'impatto maggiore sul costo dell'agente in produzione, e perché?**

<details>
<summary>Risposta</summary>

Dimensionare correttamente il modello — utilizzare il modello più piccolo che supera la evaluation gate. Il costo è dominato dai token, e un modello più piccolo che soddisfa lo standard di qualità è quasi sempre più economico di uno più grande. La cache e il routing riducono ulteriormente i costi, ma scegliere il modello base giusto ha l’effetto di primo ordine più grande.
</details>

**8. Che ruolo hanno gli attributi span come `customer.tier` e `routed.model` nell'osservabilità?**

<details>
<summary>Risposta</summary>

Trasformano le tracce grezze in domande di business a cui è possibile rispondere. Senza attributi hai un muro di span; con essi puoi chiedere “i clienti enterprise vengono indirizzati troppo spesso al modello piccolo?” o “quale modello gestisce le richieste più lente?” Gli attributi sono il modo in cui suddividi la telemetria per le dimensioni che contano per la tua operazione.
</details>

## Assegnazione

Prendi l'agente di supporto clienti dal laboratorio e rinforzalo per uno scenario specifico: **un agente di supporto fatturazione abbonamenti per un'azienda SaaS.**

La tua consegna dovrebbe:

1. **Sostituire gli strumenti** con quelli rilevanti per la fatturazione: `get_subscription_status`, `get_invoice`, e `issue_credit` (crediti sopra i 50$ richiedono approvazione umana).
2. **Aggiungere tre documenti RAG** che coprano la politica di rimborso, il ciclo di fatturazione e la politica di cancellazione dell’azienda.
3. **Estendere il set di valutazione** ad almeno otto casi, inclusi almeno due che *dovrebbero* attivare il percorso di approvazione umana, e confermare che la evaluation gate passi o fallisca correttamente.
4. **Aggiungere un report sui costi**: dopo aver fatto passare dieci query miste attraverso l’agente, stampa quante sono andate al modello piccolo, quante al modello grande e quante sono state servite dalla cache.

Scrivi un breve paragrafo (in una cella markdown) spiegando quale regola di model-routing hai scelto e come la convalideresti con traffico reale. Non c’è una risposta giusta unica — verrai valutato su quanto le preoccupazioni di produzione siano messe insieme in modo coerente.

## Riepilogo

In questa lezione hai portato un agente da prototipo a produzione con Microsoft Foundry:

- Il salto in produzione riguarda principalmente lo **scheletro operativo** intorno al modello — hosting, identità, stato, gestione errori, costo, qualità e fiducia.
- Hai imparato i tre **pattern di distribuzione** — client-hosted, Hosted Agents e Agent Workflows — e quando ciascuno è adatto.
- Hai seguito il **ciclo di vita dell'agente**, dove la valutazione offline **agisce come una porta di rilascio** e l’osservabilità online riporta i fallimenti al set di test.
- Hai applicato **strategie di scaling** — progettazione stateless, model routing, caching e concorrenza limitata — e le hai collegate all’**ottimizzazione dei costi**.
- Hai collegato **controlli enterprise**: RBAC, approvazione con intervento umano e integrazione MCP sicura per la produzione.
- Hai costruito un **agente di supporto clienti pronto per la produzione** che unisce tutte queste preoccupazioni in codice eseguibile.

La prossima lezione compie il percorso opposto: invece di scalare gli agenti nel cloud, li porterai *giù* su una singola macchina di sviluppo ed eseguirai tutto localmente.

## Risorse Aggiuntive

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Documentazione Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Panoramica Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Lezione Precedente

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

## Prossima Lezione

[Creazione di Agenti AI Locali](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->