# Distribuzione di agenti scalabili con Microsoft Foundry

![Distribuzione di agenti scalabili](../../../translated_images/it/lesson-16-thumbnail.d78cace536bc5d50.webp)

Finora, nel corso, hai creato agenti eseguiti sul tuo laptop, all'interno di un notebook e guidati da `az login` e da alcune variabili d'ambiente. È esattamente il modo giusto per imparare. Non è il modo giusto per eseguire un agente da cui dipendono migliaia di clienti alle 3 del mattino.

Questa lezione riguarda il divario tra «funziona sul mio computer» e «funziona in modo affidabile e conveniente in produzione». Colmiamo questo divario usando **Microsoft Foundry** e **Microsoft Foundry Agent Service**, e lo facciamo creando un vero agente di assistenza clienti dotato di strumenti, recupero delle informazioni, memoria, valutazione e monitoraggio.

## Introduzione

Questa lezione tratterà:

- La differenza tra un **agente prototipo** e un **agente distribuito**, e perché la transizione riguarda soprattutto tutto ciò che sta *intorno* al modello.
- **Modelli di distribuzione** per gli agenti: ospitati dal client, ospitati dal servizio (Agenti ospitati), e orchestrati tramite flussi di lavoro.
- Il **ciclo di vita dell'agente** in Microsoft Foundry: creazione, versionamento, distribuzione, valutazione, osservazione e ritiro.
- **Strategie di scalabilità**: instradamento dei modelli, memorizzazione nella cache, concorrenza e progettazione senza stato.
- **Osservabilità** con OpenTelemetry e il tracciamento di Foundry.
- **Ottimizzazione dei costi** tramite selezione dei modelli, instradamento e criteri di valutazione.
- **Considerazioni aziendali**: governance, approvazione umana ed esecuzione sicura in produzione dei server MCP.

## Obiettivi di apprendimento

Al termine di questa lezione, saprai come:

- Scegliere il modello di distribuzione più adatto a un determinato carico di lavoro dell'agente.
- Distribuire un agente in Microsoft Foundry Agent Service, in modo che sia soggetto a controllo delle versioni, governance e osservabilità.
- Strumentare un agente per il tracciamento e configurare una pipeline di valutazione da eseguire prima di ogni rilascio.
- Applicare l'instradamento dei modelli e la memorizzazione nella cache per mantenere sotto controllo latenza e costi su larga scala.
- Aggiungere un passaggio di approvazione umana per le azioni ad alto rischio e integrare un server MCP in modo sicuro per la produzione.

## Prerequisiti

Questa lezione presuppone che tu abbia completato le lezioni precedenti e abbia familiarità con:

- La creazione di agenti con [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lezione 14).
- [Uso degli strumenti](../04-tool-use/README.md) (Lezione 4) e [RAG agentico](../05-agentic-rag/README.md) (Lezione 5).
- [Memoria degli agenti](../13-agent-memory/README.md) (Lezione 13) e [Protocolli agentici / MCP](../11-agentic-protocols/README.md) (Lezione 11).
- [Osservabilità e valutazione](../10-ai-agents-production/README.md) (Lezione 10) — questa lezione si basa direttamente su di essa.

Ti serviranno anche:

- Una **sottoscrizione Azure** e un **progetto Microsoft Foundry** con almeno un modello di chat distribuito.
- L' **interfaccia della riga di comando di Azure** con accesso effettuato alla directory del progetto e il ruolo **Foundry User** assegnato al progetto. Segui le [istruzioni di configurazione e verifica dell'accesso del corso](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ e i pacchetti presenti nel repository [`requirements.txt`](../../../requirements.txt).

Per l'intero notebook sono sufficienti una distribuzione e i dati dei criteri in memoria. Per provare due livelli di instradamento, imposta `AZURE_AI_SMALL_MODEL` e `AZURE_AI_LARGE_MODEL` su nomi di distribuzione effettivi nello stesso progetto, ad esempio `gpt-6-luna` per il livello piccolo e `gpt-5-mini` per quello grande. Consulta il [calendario di ritiro dei modelli di Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) prima di scegliere. Per usare facoltativamente Azure AI Search, fornisci entrambi `AZURE_SEARCH_SERVICE_ENDPOINT` e una chiave di query di sola lettura in `AZURE_SEARCH_API_KEY`. L'indice esistente (`contoso-policies`, o `AZURE_SEARCH_INDEX_NAME`) deve contenere testo di criteri ricercabile e restituirlo in un campo recuperabile `content` . Il notebook esegue query sull'indice, ma non lo crea né lo popola.

## Dal prototipo alla produzione: cosa cambia davvero

Un agente prototipo e un agente di produzione condividono lo stesso ciclo fondamentale: ragionare, chiamare strumenti, rispondere. A cambiare è tutto ciò che circonda quel ciclo. Il modello rappresenta forse il 20% di un agente di produzione; l'altro 80% è costituito dall'impalcatura operativa.

| Aspetto | Prototipo | Produzione |
| --- | --- | --- |
| **Hosting** | Viene eseguito nel notebook | Viene eseguito come servizio ospitato, con versioni e distribuzione graduale |
| **Identità** | Il tuo `az login` token | Identità gestita con RBAC con ambito limitato |
| **Stato** | In memoria, perso al riavvio | Esternalizzato (archivio dei thread, servizio di memoria) |
| **Errore** | Visualizzi il traceback | Nuovi tentativi, fallback, coda degli errori e avvisi |
| **Costo** | «Costa pochi centesimi» | Monitorato per richiesta, instradato, memorizzato nella cache e soggetto a budget |
| **Qualità** | Valuti l'output a occhio | Valutato automaticamente prima di ogni rilascio |
| **Affidabilità** | Approvi ogni azione | Criteri + intervento umano per le azioni rischiose |

Tieni a mente questa tabella. Ogni sezione qui sotto corrisponde a una di queste righe.

## Modelli di distribuzione degli agenti

Userai tre modelli, spesso in combinazione.

Prima di scegliere un ambiente di esecuzione per la produzione, confronta [i tipi di agenti Microsoft a colpo d'occhio nella Lezione 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Scegli un agente con prompt di Foundry quando sono sufficienti modello, istruzioni e strumenti, oppure un agente ospitato quando ti servono framework, stato, middleware o orchestrazione multi-agente personalizzati. Un agente con prompt e il runtime Microsoft Copilot (in anteprima) aggiunge la gestione di file, strumenti e competenze in più passaggi, ma Microsoft sconsiglia questa versione di anteprima per i carichi di lavoro di produzione. Il runtime è una scelta per un agente con prompt, non un tipo di agente distinto.

### 1. Agenti ospitati dal client

L'oggetto agente risiede all'interno del *tuo* processo applicativo. Il tuo codice chiama direttamente il provider del modello; il ciclo di ragionamento viene eseguito nel tuo servizio. È ciò che hanno fatto tutte le lezioni precedenti.

- **Usalo quando** ti serve il controllo completo del ciclo, middleware personalizzato o vuoi incorporare l'agente in un backend esistente.
- **Compromesso**: sei tu a gestire scalabilità, stato e resilienza.

### 2. Agenti ospitati (Foundry Agent Service)

Inserisci il tuo codice agente e il framework in un container. Il tuo codice gestisce il ciclo di ragionamento e l'orchestrazione; Foundry esegue il container e fornisce endpoint, identità, scalabilità e osservabilità. È diverso da un agente con prompt, per il quale Foundry gestisce anche l'orchestrazione.

- **Usalo quando** ti servono framework, stato, middleware o orchestrazione multi-agente personalizzati con hosting gestito da Foundry.
- **Compromesso**: devi comunque mantenere la logica dell'agente e le sue dipendenze, anche se Foundry gestisce l'hosting.

### 3. Flussi di lavoro degli agenti

Più agenti (e strumenti) vengono composti in un grafo con un flusso di controllo esplicito: passaggi sequenziali, diramazioni, nodi di approvazione umana e checkpoint persistenti che possono sospendere e riprendere l'esecuzione. È la funzionalità Flussi di lavoro di **Microsoft Agent Framework** applicata su scala di distribuzione.

- **Usalo quando** un singolo compito coinvolge diversi agenti specializzati o richiede un passaggio di approvazione intermedio.
- **Compromesso**: più componenti; richiede osservabilità a livello di orchestrazione.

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

## Il ciclo di vita dell'agente in Microsoft Foundry

Distribuire un agente non è un'operazione da fare una sola volta `push`. È un ciclo, molto simile a quello di rilascio del software, perché è esattamente ciò che è.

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

L'idea chiave, ripresa dalla [Lezione 10](../10-ai-agents-production/README.md): **è che la valutazione offline è un criterio di accesso, non un ripensamento.** Una nuova versione dell'agente non viene rilasciata se non supera le soglie di valutazione. L'osservabilità online riporta poi gli errori reali nel set di test offline. È questo l'intero ciclo.

## Strategie di scalabilità

Scalare un agente è diverso dallo scalare un'API web senza stato, perché ogni richiesta può attivare diverse chiamate costose a modelli e strumenti. Quattro tecniche coprono gran parte delle esigenze.

**Gestione delle richieste senza stato.** Non conservare nella memoria del processo lo stato specifico di ciascun utente. Rendi persistenti i thread di conversazione nell'archivio dei thread di Foundry o in un servizio di memoria, così che qualsiasi istanza possa gestire qualsiasi richiesta. È questo che consente la scalabilità orizzontale: aggiungere istanze senza sessioni persistenti associate.

**Instradamento dei modelli.** Non tutte le richieste richiedono il modello più potente (e più costoso) . Indirizza le richieste semplici — classificazione dell'intento, risposte fattuali brevi — a un modello piccolo e veloce, e riserva quello grande ai ragionamenti complessi. Il **Model Router** di Foundry può farlo per te, oppure puoi implementare da solo un classificatore leggero. Nel laboratorio creerai la versione fai da te.

**Memorizzazione delle risposte nella cache.** Molte richieste di assistenza sono quasi identiche («come reimposto la password?»). Memorizza nella cache le risposte alle domande più frequenti e restituiscile senza interpellare affatto il modello. Anche una percentuale di cache hit modesta riduce significativamente costi e latenza.

**Concorrenza e controllo del flusso.** I provider dei modelli impongono limiti di frequenza. Limita la concorrenza, usa nuovi tentativi con attesa esponenziale e gestisci gli errori in modo controllato (una risposta in coda del tipo «ce ne stiamo occupando» è meglio di un errore 500).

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

## Osservabilità in produzione

Non puoi gestire ciò che non riesci a vedere. Come illustrato nella Lezione 10, Microsoft Agent Framework genera nativamente **tracce OpenTelemetry** — ogni chiamata al modello, invocazione di uno strumento e passaggio di orchestrazione diventa uno span. In produzione, esporti questi span in Microsoft Foundry (o in qualsiasi backend compatibile con OTel) per poter:

- Tracciare dall'inizio alla fine un singolo reclamo di un cliente attraverso ogni chiamata a modelli e strumenti.
- Monitorare la latenza p50/e p95 e il costo per richiesta nel tempo.
- Ricevere avvisi in caso di picchi nel tasso di errore e anomalie dei costi, prima che se ne accorgano (gli utenti) o il team finanziario.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Attributi come `customer.tier` e `routed.model` trasformano una parete di tracce in domande a cui è possibile rispondere («i clienti aziendali vengono indirizzati troppo spesso al modello piccolo?»).

## Ottimizzazione dei costi

I costi degli agenti in produzione sono determinati principalmente dai token. Tre leve, in ordine d'impatto:

1. **Scegliere un modello della dimensione giusta.** Un modello piccolo che supera il criterio di valutazione è quasi sempre meno costoso di uno grande che lo supera a sua volta. Usa la valutazione per *dimostrare* che il modello piccolo è sufficiente, invece di scegliere per prudenza il modello più grande.
2. **Instradare in base alla complessità.** Come detto sopra, paga il prezzo del modello grande solo per le richieste che richiedono un ragionamento di quel livello.
3. **Usare la cache in modo intensivo.** La chiamata al modello più economica è quella che non effettui mai.

I criteri di valutazione e il controllo dei costi sono la stessa disciplina osservata da due prospettive: la valutazione indica il *livello minimo di qualità*, mentre instradamento e memorizzazione nella cache mantengono il costo *il più vicino possibile* a quel livello minimo.

## Considerazioni sulla distribuzione aziendale

**Governance.** Gli agenti ospitati ereditano RBAC, sicurezza dei contenuti e registrazione di audit di Foundry. Assegna a ogni agente un'identità gestita con i privilegi minimi necessari: accesso in sola lettura alla knowledge base, accesso con ambito limitato all'API del sistema di ticketing e nient'altro.

**Intervento umano.** Alcune azioni hanno conseguenze troppo importanti per essere automatizzate del tutto: emettere un rimborso, eliminare un account, inoltrare un caso al team legale. Microsoft Agent Framework supporta gli strumenti che **richiedono approvazione** : l'agente propone l'azione, l'esecuzione si interrompe, una persona approva o rifiuta e il flusso di lavoro riprende. Hai visto il meccanismo di base nella [Lezione 6](../06-building-trustworthy-agents/README.md); qui lo distribuisci.

**MCP in produzione.** [MCP](../11-agentic-protocols/README.md) consente all'agente di usare strumenti esterni tramite un'interfaccia standard. In produzione, considera ogni server MCP un confine non attendibile: blocca la versione del server, eseguilo con un'identità dai privilegi limitati, convalidane gli output e non esporre mai segreti. Un server MCP è una dipendenza, e le dipendenze vanno aggiornate, sottoposte ad audit e soggette a limiti di frequenza.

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

Questi tre diagrammi — sviluppo, distribuzione, runtime — rappresentano lo stesso agente in tre fasi della sua vita. Il laboratorio che segue ti guida nella sua creazione.

## Laboratorio pratico: un agente di assistenza clienti pronto per la produzione

Apri [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) e svolgilo dall'inizio alla fine. Metterai insieme un **agente di assistenza clienti Contoso** con tutte le funzionalità di produzione già integrate:

1. **Chiamata degli strumenti** — consultare lo stato degli ordini e aprire ticket di assistenza.
2. **RAG** — rispondere alle domande sui criteri usando una knowledge base (Azure AI Search, con un fallback in memoria che consente di eseguire il notebook senza una risorsa Search).
3. **Memoria** — ricordare il cliente tra un turno e l'altro della conversazione.
4. **Instradamento dei modelli** — un classificatore della complessità indirizza ogni richiesta a un modello piccolo o grande.
5. **Memorizzazione delle risposte nella cache** — le domande ripetute ricevono risposte dalla cache.
6. **Approvazione umana** — ogni rimborso viene sospeso in attesa di una decisione e i rimborsi oltre una soglia vengono sottoposti all'approvazione di una persona.
7. **Pipeline di valutazione** — un piccolo set di test offline valuta l'agente e funge da criterio di rilascio.
8. **Osservabilità** — tracciamento OpenTelemetry per ogni richiesta.

### Procedura guidata

Il notebook è organizzato in modo che ogni aspetto della produzione sia trattato in una sezione autonoma ed eseguibile. Il fulcro è il gestore delle richieste che combina instradamento e memorizzazione nella cache:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Il criterio di valutazione che protegge un rilascio si presenta così:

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

Leggi ogni riga: nel notebook i meccanismi di base sono volutamente semplici, così nulla è nascosto dietro una chiamata al framework.

## Convalidare un agente distribuito con i test smoke

Il gate di valutazione qui sopra viene eseguito *offline* sul tuo oggetto agente. Una volta distribuito come Hosted Agent, serve un'ulteriore verifica, ancora più economica: **l'endpoint distribuito risponde davvero?**

Una distribuzione "riuscita" dimostra soltanto che il piano di controllo ha accettato la definizione: non dimostra che l'agente risponda. Una dipendenza mancante, un instradamento del modello errato o una connessione scaduta possono lasciare una distribuzione verde che non restituisce nulla. Un **test smoke** lo rileva in pochi secondi, a ogni distribuzione, senza il costo di una valutazione completa.

Questo repository include una pipeline di test smoke pronta all'uso, basata sulla [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Il catalogo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contiene prompt e asserzioni per l'agente di supporto Contoso (risposte alle domande sulle policy basate su fonti, ricerca di ordini, pertinenza e continuità dei thread su più turni). I cataloghi per gli agenti delle altre lezioni si trovano accanto a questo: vedi [`tests/README.md`](../tests/README.md).
- **Il workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) accede con Azure OIDC e invia con POST ogni prompt all'endpoint Responses dell'agente, interrompendo il job se un'asserzione non viene soddisfatta.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Eseguilo dalla scheda **Actions** dopo aver distribuito l'agente, specificando l'endpoint del progetto Foundry e il nome dell'agente. L'identità federata chiama l'endpoint senza modificare l'agente: assegnale il ruolo **Foundry Agent Consumer** all'agente, oppure al progetto per testare più agenti. Pensa ai livelli come a una piramide: i test smoke verificano se l'agente è (raggiungibile e risponde?) vengono eseguiti a ogni distribuzione, la valutazione offline verifica se è (abbastanza valido da essere rilasciato?) viene eseguita prima della promozione e la valutazione online verifica (come si comporta nell'uso reale?) viene eseguita continuamente.

## Verifica delle conoscenze

Verifica la tua comprensione prima di passare all'esercizio.

**1. A grandi linee, quale percentuale di un agente di produzione è "il modello" e da cosa è composto il resto?**

<details>
<summary>Risposta</summary>

Il modello è solo una piccola parte del sistema: spesso si stima che rappresenti circa il 20%. Il resto è lo scheletro operativo: hosting e versionamento, identità e RBAC, stato esternalizzato, gestione degli errori, monitoraggio dei costi, valutazione e controlli con intervento umano. Il passaggio alla produzione consiste soprattutto nel costruire tutto ciò che sta *attorno* al ciclo di ragionamento.
</details>

**2. Quando sceglieresti un Hosted Agent anziché un agente ospitato dal client?**

<details>
<summary>Risposta</summary>

Scegli un agente ospitato quando vuoi mantenere il tuo framework e il tuo ciclo di ragionamento, lasciando a Foundry la gestione dell'hosting del container, dell'endpoint, della scalabilità, dell'identità e dell'osservabilità. Continui comunque a gestire il codice e le dipendenze. Scegli un agente ospitato dal client quando il codice deve rimanere nel processo della tua applicazione; scegli un agente basato su prompt quando vuoi affidare a Foundry anche l'orchestrazione.
</details>

**3. Perché un agente scalabile deve essere senza stato nella memoria del proprio processo?**

<details>
<summary>Risposta</summary>

In questo modo qualsiasi istanza può gestire qualsiasi richiesta, consentendo la scalabilità orizzontale senza sessioni persistenti. Lo stato delle conversazioni dei singoli utenti viene esternalizzato in un archivio di thread o in un servizio di memoria. Se lo stato risiedesse nella memoria del processo, lo perderesti al riavvio e non potresti distribuire liberamente il carico.
</details>

**4. Quale problema risolve l'instradamento del modello e in che modo è legato alla valutazione?**

<details>
<summary>Risposta</summary>

L'instradamento invia le richieste semplici a un modello piccolo, economico e veloce, riservando il modello grande ai casi che richiedono davvero ragionamento, così da controllare latenza e costi. È legato alla valutazione perché la valutazione è ciò che *dimostra* che il modello piccolo è abbastanza valido per una determinata categoria di richieste: instradare senza valutare significa tirare a indovinare.
</details>

**5. Che cos'è un "gate di valutazione" e in quale punto del ciclo di vita si colloca?**

<details>
<summary>Risposta</summary>

Un gate di valutazione esegue un set di test offline su una nuova versione dell'agente e ne blocca la distribuzione se il tasso di superamento non raggiunge una soglia. Si colloca tra "versione" e "distribuzione" nel ciclo di vita, rendendo la qualità un prerequisito per il rilascio anziché qualcosa da verificare dopo la pubblicazione.
</details>

**6. Perché in produzione un server MCP dovrebbe essere considerato un confine non attendibile?**

<details>
<summary>Risposta</summary>

Perché è una dipendenza esterna a cui si rivolge l'agente. Dovresti fissarne la versione, eseguirlo con un'identità con ambito limitato, convalidarne gli output, limitarne la frequenza di richieste e non esporlo mai a segreti: la stessa disciplina da applicare a qualsiasi dipendenza di terze parti. I suoi output confluiscono nel ragionamento dell'agente, quindi fidarsi senza convalidarli è un rischio per la sicurezza.
</details>

**7. Quale singola modifica ha di solito il maggiore impatto sui costi di un agente in produzione e perché?**

<details>
<summary>Risposta</summary>

Scegliere un modello della dimensione giusta, cioè il modello più piccolo che supera comunque il gate di valutazione. I costi sono determinati soprattutto dai token, e un modello più piccolo che soddisfa i requisiti di qualità è quasi sempre più economico di uno più grande. La memorizzazione nella cache e l'instradamento riducono ulteriormente i costi, ma scegliere il modello di base giusto ha l'effetto iniziale più significativo.
</details>

**8. Che ruolo hanno nell'osservabilità gli attributi degli span come `customer.tier` e `routed.model` ??**

<details>
<summary>Risposta</summary>

Trasformano le tracce grezze in domande aziendali a cui è possibile rispondere. Senza attributi hai una distesa di span; con gli attributi puoi chiedere: "i clienti aziendali vengono instradati troppo spesso verso il modello piccolo?" oppure "quale modello gestisce le nostre richieste più lente?" Gli attributi permettono di suddividere i dati di telemetria in base alle dimensioni importanti per la tua operatività.
</details>

## Esercizio

Prendi l'agente di supporto clienti del laboratorio e rendilo più robusto per uno scenario specifico: **un agente di supporto per la fatturazione degli abbonamenti di un'azienda SaaS.**

La tua consegna deve:

1. **Sostituire gli strumenti** con strumenti pertinenti alla fatturazione: `get_subscription_status`, `get_invoice`, e `issue_credit` (crediti superiori a $50 richiedono l'approvazione di una persona).
2. **Aggiungere tre documenti RAG** che trattino la politica sui rimborsi, il ciclo di fatturazione e la politica di cancellazione dell'azienda.
3. **Estendere il set di valutazione** ad almeno otto casi, includendone almeno due che *dovrebbero* attivare il flusso di approvazione umana, e verificare che il gate di valutazione passi o fallisca correttamente.
4. **Aggiungere un report sui costi**: dopo aver eseguito dieci query miste tramite l'agente, indicando quante sono state indirizzate al modello piccolo, quante al modello grande e quante sono state servite dalla cache.

Scrivere un breve paragrafo (in una cella Markdown) per spiegare quale regola di instradamento del modello hai scelto e come la convalideresti con traffico reale. Non esiste un'unica risposta corretta: la valutazione riguarda la coerenza con cui hai collegato gli aspetti operativi della produzione.

## Riepilogo

In questa lezione hai portato un agente dal prototipo alla produzione con Microsoft Foundry:

- Il passaggio alla produzione riguarda soprattutto lo **scheletro operativo** che circonda il modello: hosting, identità, stato, gestione degli errori, costi, qualità e affidabilità.
- Hai imparato i tre **modelli di distribuzione** — ospitato dal client, Hosted Agents e Agent Workflows — e in quali casi è opportuno ciascuno.
- Hai seguito il **ciclo di vita dell'agente**, in cui la valutazione **offline funge da gate di rilascio** e l'osservabilità online riporta i problemi nel set di test.
- Hai applicato **strategie di scalabilità** — progettazione senza stato, instradamento del modello, memorizzazione nella cache e concorrenza limitata — collegandole all' **ottimizzazione dei costi**.
- Hai integrato **controlli aziendali**: RBAC, approvazione con intervento umano e integrazione sicura in produzione di MCP.
- Hai realizzato un **agente di supporto clienti pronto per la produzione** che riunisce tutti questi aspetti in codice eseguibile.

La prossima lezione segue il percorso opposto: invece di scalare gli agenti nel cloud, li porterai *in locale* su un'unica macchina per sviluppatori, eseguendoli interamente in locale.

## Risorse aggiuntive

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentazione di Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Panoramica di Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Pronto per la distribuzione?

Hai visto lo scheletro operativo che sostiene un agente di produzione: modelli di distribuzione, gate di valutazione, osservabilità, controlli dei costi e misure di sicurezza aziendali. Le lezioni 17 e 18 proseguono il corso con gli agenti locali e la sicurezza degli agenti. Per un percorso di produzione completo e indipendente, che riunisce queste pratiche in un unico agente, esplora:

**[Creare agenti IA da zero alla produzione](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** è pensato per essere seguito in ordine, utilizzando un unico esempio: un **agente per l'onboarding degli sviluppatori**. L'agente viene guidato attraverso l'intero ciclo di vita:

- **Progettazione**, e poi **sviluppo** con Microsoft Agent Framework.
- **Valutazione** in Microsoft Foundry, applicando la stessa idea del gate di rilascio usata in questa lezione.
- **Distribuzione** come agente ospitato e preparazione alla produzione: governance, memoria, una serie di strumenti tramite MCP e A2A.

Il corso collega gli aspetti di produzione trattati qui attraverso l'intero ciclo di vita di un agente.

## Lezione precedente

[Creazione di agenti per l'uso del computer (CUA)](../15-browser-use/README.md)

## Lezione successiva

[Creazione di agenti IA locali](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->