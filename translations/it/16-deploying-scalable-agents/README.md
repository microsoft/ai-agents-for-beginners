# Distribuire agenti scalabili con Microsoft Foundry

![Distribuzione di agenti scalabili](../../../translated_images/it/lesson-16-thumbnail.d78cace536bc5d50.webp)

Finora, nel corso hai creato agenti che vengono eseguiti sul tuo laptop, all'interno di un notebook, gestiti da `az login` e da una manciata di variabili di ambiente. È esattamente il modo giusto per imparare. Non è il modo giusto per eseguire un agente da cui dipendono migliaia di clienti alle 3 del mattino.

Questa lezione riguarda la distanza tra "funziona sul mio computer" e "funziona in modo affidabile e conveniente in produzione". Colmiamo questa distanza usando **Microsoft Foundry** e il **servizio Agent di Microsoft Foundry**, e lo facciamo creando un vero agente di assistenza clienti dotato di strumenti, recupero delle informazioni, memoria, valutazione e monitoraggio.

## Introduzione

Questa lezione tratterà:

- La differenza tra un **agente prototipo** e un **agente distribuito**, e perché la transizione riguarda soprattutto tutto ciò che sta *intorno* al modello.
- **Modelli di distribuzione** per gli agenti: ospitati dal client, ospitati dal servizio (agenti ospitati) e orchestrati tramite workflow.
- Il **ciclo di vita dell'agente** in Microsoft Foundry: creazione, versionamento, distribuzione, valutazione, osservazione, ritiro.
- **Strategie di scalabilità**: instradamento dei modelli, memorizzazione nella cache, concorrenza e progettazione senza stato.
- **Osservabilità** con OpenTelemetry e il tracciamento di Foundry.
- **Ottimizzazione dei costi** tramite selezione e instradamento dei modelli e controlli di valutazione.
- **Considerazioni aziendali**: governance, approvazione umana ed esecuzione sicura dei server MCP in produzione.

## Obiettivi di apprendimento

Al termine di questa lezione saprai come:

- Scegliere il modello di distribuzione giusto per un determinato carico di lavoro dell'agente.
- Distribuire un agente nel servizio Agent di Microsoft Foundry in modo che sia versionato, governato e osservabile.
- Strumentare un agente per il tracciamento e configurare una pipeline di valutazione da eseguire prima di ogni rilascio.
- Applicare l'instradamento dei modelli e la memorizzazione nella cache per tenere sotto controllo latenza e costi su larga scala.
- Aggiungere un passaggio di approvazione umana per le azioni ad alto rischio e integrare un server MCP in modo sicuro per la produzione.

## Prerequisiti

Questa lezione presuppone che tu abbia completato le lezioni precedenti e che abbia familiarità con:

- La creazione di agenti con [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lezione 14).
- [Uso degli strumenti](../04-tool-use/README.md) (Lezione 4) e [RAG agentico](../05-agentic-rag/README.md) (Lezione 5).
- [Memoria degli agenti](../13-agent-memory/README.md) (Lezione 13) e [Protocolli agentici / MCP](../11-agentic-protocols/README.md) (Lezione 11).
- [Osservabilità e valutazione](../10-ai-agents-production/README.md) (Lezione 10): questa lezione si basa direttamente su di essa.

Ti serviranno inoltre:

- Una **sottoscrizione Azure** e un **progetto Microsoft Foundry** con almeno un modello di chat distribuito.
- **Azure CLI** connessa alla directory del progetto e con il ruolo **Foundry User** nel progetto. Segui le [istruzioni di configurazione del corso e i controlli di accesso](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ e i pacchetti nel repository [`requirements.txt`](../../../requirements.txt).

Per l'intero notebook bastano una distribuzione e i dati delle policy in memoria. Per provare due livelli di instradamento, imposta `AZURE_AI_SMALL_MODEL` e `AZURE_AI_LARGE_MODEL` sui nomi effettivi delle distribuzioni nello stesso progetto. Per usare facoltativamente Azure AI Search, fornisci sia `AZURE_SEARCH_SERVICE_ENDPOINT` sia una chiave di query di sola lettura in `AZURE_SEARCH_API_KEY`. L'indice esistente (`contoso-policies` o `AZURE_SEARCH_INDEX_NAME`) deve contenere testo di policy ricercabile e restituirlo in un campo `content` recuperabile. Il notebook esegue query sull'indice; non lo crea né lo popola.

## Dal prototipo alla produzione: cosa cambia davvero

Un agente prototipo e un agente di produzione condividono lo stesso ciclo di base: ragionare, chiamare strumenti, rispondere. A cambiare è tutto ciò che circonda quel ciclo. Il modello rappresenta forse il 20% di un agente di produzione; l'altro 80% è lo scheletro operativo.

| Aspetto | Prototipo | Produzione |
| --- | --- | --- |
| **Hosting** | Viene eseguito nel tuo notebook | Viene eseguito come servizio ospitato, versionato e distribuito gradualmente |
| **Identità** | Il tuo token `az login` | Identità gestita con RBAC con ambito limitato |
| **Stato** | In memoria, perso al riavvio | Esternalizzato (archivio dei thread, servizio di memoria) |
| **Errori** | Vedi il traceback | Nuovi tentativi, fallback, coda dei messaggi non recapitabili, avvisi |
| **Costo** | "Costa pochi centesimi" | Monitorato per richiesta, instradato, memorizzato nella cache, gestito con un budget |
| **Qualità** | Esamini il risultato a occhio | Valutata automaticamente prima di ogni rilascio |
| **Affidabilità** | Approvi ogni azione | Policy + intervento umano per le azioni rischiose |

Tieni a mente questa tabella. Ogni sezione qui sotto corrisponde a una di queste righe.

## Modelli di distribuzione degli agenti

Ci sono tre modelli che userai, spesso in combinazione.

Prima di scegliere un runtime di produzione, confronta [i tipi di agenti Microsoft a colpo d'occhio nella Lezione 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Scegli un agente prompt di Foundry quando sono sufficienti modello, istruzioni e strumenti, oppure un agente ospitato quando hai bisogno del tuo framework, di stato, middleware o orchestrazione multi-agente. L'uso dell'harness Microsoft Copilot con un agente prompt (anteprima) aggiunge funzionalità gestite per lavorare con file, strumenti e competenze in più passaggi, ma Microsoft non consiglia questa anteprima per i carichi di lavoro di produzione. L'harness è una scelta di runtime per un agente prompt, non un tipo di agente distinto.

### 1. Agenti ospitati dal client

L'oggetto agente risiede all'interno del processo della *tua* applicazione. Il tuo codice chiama direttamente il provider del modello; il ciclo di ragionamento viene eseguito nel tuo servizio. È ciò che hanno fatto tutte le lezioni precedenti.

- **Usalo quando** hai bisogno di pieno controllo sul ciclo, di middleware personalizzato o vuoi incorporare l'agente in un backend esistente.
- **Compromesso**: ti occupi personalmente di scalabilità, stato e resilienza.

### 2. Agenti ospitati (servizio Agent di Foundry)

Inserisci il tuo codice agente e il tuo framework in un container. Il tuo codice gestisce il ciclo di ragionamento e l'orchestrazione; Foundry esegue il container e fornisce endpoint, identità, scalabilità e osservabilità. È diverso da un agente prompt, per il quale Foundry gestisce anche l'orchestrazione.

- **Usalo quando** hai bisogno del tuo framework, di stato, middleware o orchestrazione multi-agente con hosting gestito da Foundry.
- **Compromesso**: continui a gestire la logica e le dipendenze dell'agente, anche se Foundry si occupa dell'hosting.

### 3. Workflow degli agenti

Più agenti (e strumenti) vengono composti in un grafo con un flusso di controllo esplicito: passaggi sequenziali, diramazioni, nodi di approvazione umana e checkpoint persistenti che possono sospendere e riprendere l'esecuzione. È la funzionalità **Workflows** di Microsoft Agent Framework applicata a una scala di distribuzione.

- **Usalo quando** una singola attività coinvolge diversi agenti specializzati o richiede un passaggio di approvazione intermedio.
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

Distribuire un agente non è un'operazione da eseguire una sola volta con `push`. È un ciclo, molto simile a quello di rilascio del software, perché è proprio questo che è.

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

L'idea chiave, ripresa dalla [Lezione 10](../10-ai-agents-production/README.md): **la valutazione offline è un criterio di ammissione, non un ripensamento.** Una nuova versione dell'agente non viene rilasciata se non supera le soglie di valutazione. L'osservabilità online riporta poi gli errori del mondo reale nel set di test offline. È questo il ciclo completo.

## Strategie di scalabilità

Scalare un agente è diverso dallo scalare un'API web senza stato, perché ogni richiesta può attivare più chiamate costose al modello e agli strumenti. Quattro tecniche coprono la maggior parte delle esigenze.

**Gestione delle richieste senza stato.** Non conservare lo stato dei singoli utenti nella memoria del processo. Rendi persistenti i thread delle conversazioni nell'archivio dei thread di Foundry o in un servizio di memoria, in modo che qualsiasi istanza possa gestire qualsiasi richiesta. È questo che consente la scalabilità orizzontale: aggiungi istanze senza sessioni persistenti.

**Instradamento dei modelli.** Non tutte le richieste richiedono il modello più potente (e costoso). Instrada le richieste semplici, come la classificazione dell'intento e le risposte fattuali brevi, a un modello piccolo e veloce, e riserva quello grande al ragionamento vero e proprio. Il **Model Router** di Foundry può farlo per te, oppure puoi implementare un classificatore leggero. Nel laboratorio creerai la versione fai-da-te.

**Memorizzazione delle risposte nella cache.** Molte richieste di assistenza sono quasi identiche ("come reimposto la password?"). Memorizza nella cache le risposte alle domande frequenti e fornisci le risposte senza interpellare il modello. Anche un tasso di riscontri nella cache modesto riduce sensibilmente costi e latenza.

**Concorrenza e controllo del flusso.** I provider dei modelli applicano limiti di frequenza. Limita la concorrenza, usa nuovi tentativi con backoff esponenziale e gestisci gli errori in modo graduale (una risposta in coda come "ci stiamo lavorando" è meglio di un errore 500).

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

Non puoi gestire ciò che non puoi vedere. Come spiegato nella Lezione 10, Microsoft Agent Framework genera nativamente tracce **OpenTelemetry**: ogni chiamata al modello, invocazione di uno strumento e passaggio di orchestrazione diventa uno span. In produzione esporti questi span a Microsoft Foundry (o a qualsiasi backend compatibile con OTel) per poter:

- Tracciare dall'inizio alla fine una singola segnalazione di un cliente, attraverso ogni chiamata al modello e agli strumenti.
- Monitorare nel tempo la latenza p50/p95 e il costo per richiesta.
- Inviare avvisi in caso di picchi nel tasso di errori e anomalie nei costi, prima che se ne accorgano gli utenti (o il team finanziario).

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attributi come `customer.tier` e `routed.model` trasformano una parete di tracce in domande a cui è possibile rispondere ("i clienti aziendali vengono instradati troppo spesso al modello piccolo?").

## Ottimizzazione dei costi

In produzione, il costo degli agenti è determinato soprattutto dai token. Tre leve, in ordine di impatto:

1. **Scegliere un modello della dimensione giusta.** Un modello piccolo che supera il tuo criterio di valutazione è quasi sempre meno costoso di uno grande che lo supera a sua volta. Usa la valutazione per *dimostrare* che il modello piccolo è sufficientemente valido, invece di scegliere per prudenza quello più grande.
2. **Instradare in base alla complessità.** Come detto sopra: paga il costo dei modelli grandi solo per le richieste che richiedono il loro livello di ragionamento.
3. **Usare ampiamente la cache.** La chiamata al modello più economica è quella che non fai mai.

I criteri di valutazione e il controllo dei costi sono la stessa disciplina osservata da due angolazioni: la valutazione definisce il *livello minimo di qualità*, mentre instradamento e memorizzazione nella cache mantengono i costi il più possibile vicini al *minimo*.

## Considerazioni sulla distribuzione aziendale

**Governance.** Gli agenti ospitati ereditano RBAC, sicurezza dei contenuti e registrazione di audit di Foundry. Assegna a ogni agente un'identità gestita con i privilegi minimi necessari: accesso in sola lettura alla knowledge base, accesso con ambito limitato all'API del sistema di ticketing, niente di più.

**Intervento umano.** Alcune azioni sono troppo importanti per essere automatizzate del tutto: emettere un rimborso, eliminare un account, inoltrare un caso al team legale. Microsoft Agent Framework supporta gli strumenti **che richiedono approvazione**: l'agente propone l'azione, l'esecuzione si sospende, una persona approva o rifiuta e il workflow riprende. Hai visto il meccanismo di base nella [Lezione 6](../06-building-trustworthy-agents/README.md); qui lo distribuisci.

**MCP in produzione.** [MCP](../11-agentic-protocols/README.md) consente all'agente di usare strumenti esterni tramite un'interfaccia standard. In produzione, considera ogni server MCP come un confine non attendibile: fissa la versione del server, eseguilo con un'identità con ambito limitato, convalidane i risultati e non esporre mai segreti. Un server MCP è una dipendenza, e le dipendenze vanno aggiornate, verificate e sottoposte a limiti di frequenza.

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

Questi tre diagrammi — sviluppo, distribuzione, runtime — rappresentano lo stesso agente in tre fasi della sua vita. Il laboratorio che segue ti guiderà nella sua creazione.

## Laboratorio pratico: un agente di assistenza clienti pronto per la produzione

Apri [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) e svolgilo dall'inizio alla fine. Metterai insieme un **agente di assistenza clienti Contoso** integrando tutte le funzionalità necessarie per la produzione:

1. **Chiamata degli strumenti** — verificare lo stato degli ordini e aprire ticket di assistenza.
2. **RAG** — rispondere alle domande sulle policy consultando una knowledge base (Azure AI Search, con un fallback in memoria per eseguire il notebook senza una risorsa Search).
3. **Memoria** — ricordare il cliente durante i vari turni della conversazione.
4. **Instradamento dei modelli** — un classificatore della complessità instrada ogni richiesta a un modello piccolo o grande.
5. **Memorizzazione delle risposte nella cache** — le domande ripetute ricevono risposte dalla cache.
6. **Approvazione umana** — i rimborsi superiori a una soglia vengono sospesi in attesa dell'approvazione umana.
7. **Pipeline di valutazione** — un piccolo set di test offline valuta l'agente e funge da criterio di ammissione al rilascio.
8. **Osservabilità** — tracciamento OpenTelemetry intorno a ogni richiesta.

### Procedura guidata

Il notebook è organizzato in sezioni autonome ed eseguibili, ciascuna dedicata a un aspetto della produzione. Il fulcro è il gestore delle richieste che combina instradamento e memorizzazione nella cache:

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

Il criterio di valutazione che protegge il rilascio è simile a questo:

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

Leggi ogni riga: nel notebook i meccanismi di base sono mantenuti volutamente semplici, così nulla è nascosto dietro una chiamata al framework.

## Convalida di un agente distribuito con test di verifica rapida

Il criterio di valutazione qui sopra viene applicato *offline* all'oggetto agente. Una volta distribuito l'agente come agente ospitato, serve un altro controllo ancora più economico: **l'endpoint distribuito sta davvero rispondendo?**

Distribuire "con successo" dimostra solo che il piano di controllo ha accettato la definizione — non dimostra che l'agente risponda. Una dipendenza mancante, un instradamento errato del modello o una connessione scaduta possono lasciare una distribuzione contrassegnata come riuscita che non restituisce nulla. Un **test di fumo** lo rileva in pochi secondi, a ogni distribuzione, senza il costo di una valutazione completa.

Questo repository include una pipeline di test di fumo pronta all'uso, basata sull'azione GitHub [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Catalogo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contiene prompt e asserzioni per l'agente di supporto Contoso (risposte alle domande sulle policy basate su fonti, ricerca di un ordine, mantenimento della pertinenza e continuità dei thread su più turni). I cataloghi per gli agenti delle altre lezioni si trovano accanto a questo — vedi [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) accede tramite Azure OIDC e invia con POST ogni prompt all'endpoint Responses dell'agente, interrompendo il job se un'asserzione non viene soddisfatta.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Eseguilo dalla scheda **Actions** dopo aver distribuito l'agente, specificando l'endpoint del progetto Foundry e il nome dell'agente. L'identità federata chiama l'endpoint senza modificare l'agente: assegnale il ruolo **Foundry Agent Consumer** sull'agente oppure sul progetto per testare più agenti. Pensa ai livelli come a una piramide: i test di fumo (è raggiungibile e risponde?) vengono eseguiti a ogni distribuzione, la valutazione offline (è abbastanza valido per il rilascio?) viene eseguita prima della promozione e la valutazione online (come si comporta nell'uso reale?) viene eseguita continuamente.

## Verifica delle conoscenze

Verifica la tua comprensione prima di passare all'attività.

**1. A grandi linee, quale percentuale di un agente di produzione è costituita dal "modello" e da cosa è costituito il resto?**

<details>
<summary>Risposta</summary>

Il modello è una parte minoritaria del sistema — spesso si stima che rappresenti circa il 20%. Il resto è lo scheletro operativo: hosting e controllo delle versioni, identità e RBAC, stato esternalizzato, gestione degli errori, monitoraggio dei costi, valutazione e controlli con intervento umano. Il passaggio alla produzione riguarda soprattutto la creazione di tutto ciò che sta *attorno* al ciclo di ragionamento.
</details>

**2. Quando sceglieresti un Hosted Agent invece di un agente ospitato dal client?**

<details>
<summary>Risposta</summary>

Scegli un agente ospitato quando vuoi mantenere il tuo framework e il tuo ciclo di ragionamento, lasciando a Foundry la gestione dell'hosting dei container, dell'endpoint, della scalabilità, dell'identità e dell'osservabilità. Continui comunque a gestire il tuo codice e le tue dipendenze. Scegli un agente ospitato dal client quando il codice deve rimanere nel processo della tua applicazione; scegli un agente basato su prompt quando vuoi che Foundry gestisca anche l'orchestrazione.
</details>

**3. Perché un agente scalabile deve essere senza stato nella memoria del proprio processo?**

<details>
<summary>Risposta</summary>

In questo modo qualsiasi istanza può gestire qualsiasi richiesta, consentendo la scalabilità orizzontale senza sessioni persistenti. Lo stato delle conversazioni per utente viene esternalizzato in un archivio di thread o in un servizio di memoria. Se lo stato risiedesse nella memoria del processo, lo perderesti al riavvio e non potresti distribuire liberamente il carico.
</details>

**4. Quale problema risolve l'instradamento del modello e che relazione ha con la valutazione?**

<details>
<summary>Risposta</summary>

L'instradamento invia le richieste semplici a un modello piccolo, economico e veloce, riservando il modello grande ai casi che richiedono un ragionamento effettivo, così da controllare sia la latenza sia i costi. È legato alla valutazione perché è la valutazione che *dimostra* che il modello piccolo è abbastanza valido per una categoria di richieste: instradare senza valutare significa andare a tentoni.
</details>

**5. Che cos'è un "gate di valutazione" e in quale punto del ciclo di vita si trova?**

<details>
<summary>Risposta</summary>

Un gate di valutazione esegue un insieme di test offline su una nuova versione dell'agente e blocca la distribuzione se la percentuale di test superati non raggiunge una soglia. Si trova tra "versione" e "distribuzione" nel ciclo di vita, rendendo la qualità un prerequisito per il rilascio anziché qualcosa da verificare dopo la pubblicazione.
</details>

**6. Perché un server MCP dovrebbe essere trattato come un confine non attendibile in produzione?**

<details>
<summary>Risposta</summary>

Perché è una dipendenza esterna che il tuo agente chiama. Dovresti bloccarne la versione, eseguirlo con un'identità limitata, convalidarne gli output, limitarne la frequenza e non esporvi mai segreti: la stessa disciplina che applichi a qualsiasi dipendenza di terze parti. I suoi output confluiscono nel ragionamento dell'agente, quindi fidarsi senza convalidarli è un rischio per la sicurezza.
</details>

**7. Quale singola modifica ha in genere il maggiore impatto sui costi di un agente in produzione, e perché?**

<details>
<summary>Risposta</summary>

Scegliere un modello delle dimensioni giuste: usare il modello più piccolo che supera comunque il gate di valutazione. I costi dipendono soprattutto dai token e un modello più piccolo che soddisfa il livello di qualità richiesto è quasi sempre più economico di uno più grande. La memorizzazione nella cache e l'instradamento riducono ulteriormente i costi, ma scegliere il modello di base giusto ha il maggiore impatto iniziale.
</details>

**8. Che ruolo hanno gli attributi degli span come `customer.tier` e `routed.model` nell'osservabilità?**

<details>
<summary>Risposta</summary>

Trasformano le tracce grezze in domande aziendali a cui è possibile rispondere. Senza attributi, hai una parete di span; con gli attributi, puoi chiedere "i clienti aziendali vengono indirizzati troppo spesso al modello piccolo?" oppure "quale modello gestisce le richieste più lente?" Gli attributi permettono di segmentare la telemetria in base alle dimensioni importanti per la tua operatività.
</details>

## Attività

Prendi l'agente di supporto clienti del laboratorio e preparalo per uno scenario specifico: **un agente di supporto alla fatturazione degli abbonamenti per un'azienda SaaS.**

La tua consegna deve:

1. **Sostituire gli strumenti** con strumenti pertinenti alla fatturazione: `get_subscription_status`, `get_invoice` e `issue_credit` (i crediti superiori a $50 richiedono l'approvazione di una persona).
2. **Aggiungere tre documenti RAG** che trattino la policy di rimborso, il ciclo di fatturazione e la policy di cancellazione dell'azienda.
3. **Estendere l'insieme di valutazione** ad almeno otto casi, includendone almeno due che *dovrebbero* attivare il percorso di approvazione umana, e confermare che il gate di valutazione funzioni correttamente sia in caso di superamento sia in caso di fallimento.
4. **Aggiungere un report sui costi**: dopo aver eseguito dieci query miste tramite l'agente, stampa quante sono state indirizzate al modello piccolo, quante al modello grande e quante sono state servite dalla cache.

Scrivi un breve paragrafo (in una cella markdown) per spiegare quale regola di instradamento del modello hai scelto e come la convalideresti con traffico reale. Non esiste un'unica risposta corretta: la valutazione si basa sulla coerenza con cui hai integrato gli aspetti relativi alla produzione.

## Riepilogo

In questa lezione hai portato un agente dal prototipo alla produzione con Microsoft Foundry:

- Il passaggio alla produzione riguarda soprattutto lo **scheletro operativo** attorno al modello: hosting, identità, stato, gestione degli errori, costi, qualità e fiducia.
- Hai imparato i tre **modelli di distribuzione** — ospitato dal client, Hosted Agents e Agent Workflows — e quando scegliere ciascuno.
- Hai percorso il **ciclo di vita dell'agente**, in cui la **valutazione offline funge da gate di rilascio** e l'osservabilità online riporta gli errori nell'insieme di test.
- Hai applicato **strategie di scalabilità** — progettazione senza stato, instradamento del modello, memorizzazione nella cache e concorrenza limitata — e le hai collegate all'**ottimizzazione dei costi**.
- Hai integrato **controlli aziendali**: RBAC, approvazione con intervento umano e integrazione MCP sicura per la produzione.
- Hai realizzato un **agente di supporto clienti pronto per la produzione** che riunisce tutti questi aspetti in codice eseguibile.

La prossima lezione intraprende il percorso opposto: invece di aumentare la scala degli agenti portandoli nel cloud, li porterai *giù* su una singola macchina di sviluppo e li eseguirai interamente in locale.

## Risorse aggiuntive

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentazione di Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Panoramica del servizio Microsoft Foundry Agent</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Azione GitHub AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Lezione precedente

[Creazione di agenti per l'uso del computer (CUA)](../15-browser-use/README.md)

## Lezione successiva

[Creazione di agenti IA locali](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->