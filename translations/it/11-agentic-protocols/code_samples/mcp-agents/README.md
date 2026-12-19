# Creare sistemi di comunicazione da agente ad agente con MCP

> Questo esempio usa MCP Python SDK 2.3.0 per illustrare Streamable HTTP, gli aggiornamenti sullo stato di avanzamento, la richiesta di input umano e un archivio eventi in memoria. Non mantiene le sessioni client tra i riavvii del processo. Non viene usato il campionamento avviato dal server; quando il server ha bisogno di contenuti generati da un modello, collegarsi direttamente a un provider di modelli.

MCP offre un modo standard per consentire agli host di connettersi a strumenti e dati. Questo esempio si concentra sui modelli attuali dell'SDK per Streamable HTTP, le notifiche di avanzamento e la richiesta di input. Per le indicazioni aggiornate sull'integrazione con Agent Framework, consulta la [guida alla migrazione a MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Il client autonomo usa `ClientSession` per mostrare direttamente le callback di avanzamento e di richiesta di input a livello di protocollo. Questo approccio è distinto dall'iniezione di una sessione di basso livello in uno strumento MCP di Agent Framework; per gli strumenti MCP gestiti dal framework, usa il `mcp.Client` ciclo di vita di alto livello descritto nella guida alla migrazione.

## L'equivoco sull'/agente come strumento

Man mano che un numero crescente di sviluppatori esplora strumenti con comportamenti agentici (che vengono eseguiti a lungo, possono richiedere ulteriori input durante l'esecuzione e così via), è diffuso l'equivoco che MCP non sia adatto principalmente perché i primi esempi della sua primitiva degli strumenti si concentravano su semplici modelli richiesta-risposta.

Gli strumenti MCP possono supportare comportamenti agentici di lunga durata quando host e server implementano le funzionalità di protocollo pertinenti:

- **Streaming e risultati parziali**: Aggiornamenti sullo stato di avanzamento in tempo reale durante l'esecuzione
- **Riproduzione degli eventi**: Un server può fornire un archivio eventi per i flussi di riconnessione supportati; l'archivio di questo esempio è in memoria e non è persistente.
- **Persistenza**: Le risorse persistenti possono conservare lo stato delle attività tra i riavvii del server se sono basate su un archivio persistente.
- **Interazioni su più turni**: La richiesta di input consente a un server di richiedere l'intervento umano. Per contenuti generati da un modello, chiama direttamente un provider invece di avviare nuove integrazioni di campionamento avviate dal server.

Queste funzionalità possono essere combinate per realizzare applicazioni agentiche complesse e multi-agente, tutte distribuite sul protocollo MCP.

Per riferimento, definiremo un agente come uno «strumento» disponibile su un server MCP. Ciò presuppone l'esistenza di un'applicazione host che implementa un client MCP, stabilisce una sessione con il server MCP e può chiamare l'agente.

## Cosa rende «agentico» uno strumento MCP?

Prima di passare all'implementazione, definiamo le funzionalità infrastrutturali necessarie per supportare agenti di lunga durata.

> Definiremo un agente come un'entità in grado di operare autonomamente per periodi prolungati e di gestire attività complesse che possono richiedere più interazioni o modifiche basate su riscontri in tempo reale.

### 1. Streaming e risultati parziali

I tradizionali modelli richiesta-risposta non sono adatti alle attività di lunga durata. Gli agenti devono fornire:

- Aggiornamenti sullo stato di avanzamento in tempo reale
- Risultati intermedi

**Supporto MCP**: Le notifiche di aggiornamento delle risorse consentono di trasmettere risultati parziali, ma richiedono una progettazione attenta per evitare conflitti con il modello richiesta/risposta 1:1 di JSON-RPC.

| Funzionalità                    | Caso d'uso                                                                                                                                                                       | Supporto MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Aggiornamenti sullo stato di avanzamento in tempo reale | L'utente richiede una migrazione del codebase. L'agente trasmette lo stato di avanzamento: «10% - Analisi delle dipendenze... 25% - Conversione dei file TypeScript... 50% - Aggiornamento degli import...»          | ✅ Notifiche di avanzamento                                                                  |
| Risultati parziali            | L'attività «Genera un libro» trasmette risultati parziali, ad es.: 1) Trama generale, 2) Elenco dei capitoli, 3) Ogni capitolo man mano che viene completato. L'host può esaminare, annullare o reindirizzare l'attività in qualsiasi fase. | ✅ Le notifiche possono essere «estese» per includere risultati parziali; vedi le proposte nelle PR 383 e 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 1:</strong> Questo diagramma illustra come un agente MCP trasmette all'applicazione host aggiornamenti sullo stato di avanzamento e risultati parziali in tempo reale durante un'attività di lunga durata, consentendo all'utente di monitorarne l'esecuzione in tempo reale.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Start long task
    Host->>Server: Call agent_tool()

    loop Progress Updates
        Server-->>Host: Progress + partial results
        Host-->>User: Stream updates
    end

    Server-->>Host: ✅ Final result
    Host-->>User: Complete
```

### 2. Ripresa

Gli agenti devono gestire con eleganza le interruzioni di rete:

- Riconnettersi dopo la (disconnessione del) client
- Riprendere dal punto in cui si era interrotto (la riconsegna dei messaggi)

**Supporto MCP**: Streamable HTTP può riprodurre gli eventi memorizzati quando il server fornisce un archivio eventi. In questo repository, l' `SimpleEventStore` è in memoria, quindi i suoi contenuti vanno persi quando il server si arresta. Gli esempi client di SDK 2.x qui presenti riguardano le connessioni attive; non mantengono gli ID di sessione client né riprendono un processo client dopo un riavvio.

| Funzionalità      | Caso d'uso                                                                                                                                                   | Supporto MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Riproduzione degli eventi | Un client si riconnette mentre il server è ancora in esecuzione e richiede gli eventi successivi a un ID evento memorizzato. | ✅ Streamable HTTP può riprodurre gli eventi quando è configurato un archivio eventi; questo esempio usa un archivio in memoria. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 2:</strong> Questo diagramma illustra il modello di riproduzione degli eventi lato server. L'archivio in memoria dell'esempio non sopravvive al riavvio del server e il client non mantiene lo stato della sessione.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant Store as Event Store

    User->>Host: Start task
    Host->>Server: Call tool [session: abc123]
    Server->>Store: Save events

    Note over Host,Server: 💥 Connection lost

    Host->>Server: Reconnect [session: abc123]
    Store-->>Server: Replay events
    Server-->>Host: Catch up + continue
    Host-->>User: ✅ Complete
```

### 3. Persistenza

Gli agenti di lunga durata hanno bisogno di uno stato persistente:

- I risultati sopravvivono ai riavvii del server
- Lo stato può essere recuperato fuori banda
- Monitoraggio dell'avanzamento tra sessioni

**Supporto MCP**: MCP ora supporta il tipo di ritorno Resource link per le chiamate agli strumenti. Un possibile modello consiste nel progettare uno strumento che crea una risorsa e restituisce immediatamente un collegamento alla risorsa. Lo strumento può continuare a gestire l'attività in background e aggiornare la risorsa. Il client può quindi scegliere di interrogare periodicamente lo stato di questa risorsa per ottenere risultati parziali o completi (in base agli aggiornamenti della risorsa forniti dal server) oppure sottoscrivere la risorsa per ricevere notifiche di aggiornamento.

Un limite di questo approccio è che interrogare le risorse o sottoscrivere gli aggiornamenti può consumare risorse, con implicazioni su larga scala. È in corso una proposta della community (che include #992) l'esplorazione della possibilità di includere webhook o trigger che il server può chiamare per notificare al client/host gli aggiornamenti.

| Funzionalità    | Caso d'uso                                                                                                                                        | Supporto MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Persistenza | Il server si arresta in modo anomalo durante un'attività di migrazione dei dati. I risultati e lo stato di avanzamento sopravvivono al riavvio; il client può controllare lo stato e proseguire dalla risorsa persistente. | ✅ Collegamenti a risorse con archiviazione persistente e notifiche di stato |

Oggi, un modello comune consiste nel progettare uno strumento che crea una risorsa e restituisce immediatamente un collegamento alla risorsa. Lo strumento può gestire l'attività in background, inviare notifiche sulla risorsa che fungono da aggiornamenti di avanzamento o includono risultati parziali, e aggiornare i contenuti della risorsa secondo necessità.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 3:</strong> Questo diagramma mostra come gli agenti MCP usino risorse persistenti e notifiche di stato per garantire che le attività di lunga durata sopravvivano ai riavvii del server, consentendo ai client di controllare l'avanzamento e recuperare i risultati anche dopo un guasto.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant DB as Persistent Storage

    User->>Host: Start task
    Host->>Server: Call tool
    Server->>DB: Create resource + updates
    Server-->>Host: 🔗 Resource link

    Note over Server: 💥 Server restart

    User->>Host: Check status
    Host->>Server: Get resource
    Server->>DB: Load state
    Server-->>Host: Current progress
    Server->>DB: Complete + notify
    Host-->>User: ✅ Complete
```

### 4. Interazioni su più turni

Gli agenti hanno spesso bisogno di ulteriori input durante l'esecuzione:

- Chiarimenti o approvazioni da parte di persone
- Assistenza dell'IA per decisioni complesse
- Modifica dinamica dei parametri

**Supporto MCP**: La richiesta di input consente di ottenere input umano. La guida alla migrazione di Agent Framework sconsiglia nuove integrazioni di campionamento MCP avviate dal server; se sono necessari contenuti generati dall'IA, il server deve chiamare direttamente il provider del modello.

| Funzionalità                 | Caso d'uso                                                                                                                                     | Supporto MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interazioni su più turni | Un agente di prenotazione viaggi richiede all'utente la conferma del prezzo prima di completare la transazione di prenotazione. | ✅ Richiesta di input umano |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 4:</strong> Questo diagramma mostra come un server MCP possa richiedere input umano durante l'esecuzione; le chiamate al modello restano di responsabilità del/provider dell'applicazione.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Book flight
    Host->>Server: Call travel_agent

    Server->>Host: Elicitation: "Confirm $500?"
    Note over Host: Elicitation callback (if available)
    Host->>User: 💰 Confirm price?
    User->>Host: "Yes"
    Host->>Server: Confirmed

    Server->>Host: ✅ Flight booked
```

## Implementare agenti di lunga durata su MCP - panoramica del codice

Questo esempio usa MCP Python SDK 2.3.0 con Streamable HTTP. Mostra notifiche di avanzamento e richieste di input; il server include anche un archivio eventi in memoria per illustrare la riproduzione degli eventi. Il client interattivo non mantiene gli ID di sessione né riprende l'esecuzione dopo il riavvio di un processo.

In particolare, implementiamo un server con due strumenti agentici principali:

- **Agente di viaggio** - Simula un servizio di prenotazione viaggi con conferma del prezzo tramite richiesta di input
- **Agente di ricerca** - Simula un flusso di ricerca e segnala che non interroga fonti né un modello

Entrambi gli strumenti mostrano aggiornamenti sullo stato di avanzamento. Lo strumento di viaggio richiede anche una conferma umana tramite richiesta di input. Lo strumento di ricerca evita intenzionalmente il campionamento avviato dal server; i server di produzione devono chiamare direttamente il provider del modello.

### Concetti chiave dell'implementazione

Le sezioni seguenti mostrano l'implementazione dell'agente lato server e la gestione lato client host per ciascuna funzionalità:

#### Streaming e aggiornamenti di avanzamento - stato delle attività in tempo reale

Lo streaming consente agli agenti di fornire aggiornamenti sullo stato di avanzamento in tempo reale durante le attività di lunga durata, tenendo gli utenti informati sullo stato dell'attività e sui risultati intermedi.

**Implementazione del server (l'agente invia notifiche di avanzamento):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementazione del client (l'host riceve aggiornamenti di avanzamento):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Richiesta di input - richiesta di input dell'utente

La richiesta di input consente agli agenti di richiedere input all'utente durante l'esecuzione. È essenziale per ottenere conferme, chiarimenti o approvazioni durante le attività di lunga durata.

**Implementazione del server (l'agente richiede una conferma):**

```python
# From server/server.py - Travel agent requesting price confirmation
elicit_result = await ctx.elicit(
    message=f"Please confirm the estimated price of $1200 for your trip to {destination}",
    schema=PriceConfirmationSchema,
)

if elicit_result.action == "accept":
    # Continue with booking
    logger.info("User confirmed price: %s", elicit_result.data)
elif elicit_result.action == "decline":
    # Cancel the booking
    booking_cancelled = True
```

**Implementazione del client (l'host fornisce una callback per la richiesta di input):**

```python
# From client/client.py - Client handling elicitation requests
async def elicitation_callback(context, params):
    console.print(f"💬 Server is asking for confirmation:")
    console.print(f"   {params.message}")

    response = console.input("Do you accept? (y/n): ").strip().lower()

    if response in ['y', 'yes']:
        return types.ElicitResult(
            action="accept",
            content={"confirm": True, "notes": "Confirmed by user"}
        )
    else:
        return types.ElicitResult(action="decline")

# Register the callback when creating the session
async with ClientSession(
    read_stream, write_stream,
    elicitation_callback=elicitation_callback
) as session:
```

#### Chiamate al modello

Lo strumento di ricerca di questo esempio è una dimostrazione del protocollo, non un ricercatore basato sull'IA: simula l'avanzamento e dichiara esplicitamente di non aver interrogato fonti né un modello. Quando un server ha bisogno di contenuti generati da un modello, deve chiamare direttamente il provider configurato. L'attuale guida alla migrazione di Agent Framework sconsiglia nuove integrazioni di campionamento MCP avviate dal server.

#### Riproduzione degli eventi con un archivio eventi

Il server passa un `EventStore` a `MCPServer.streamable_http_app` in modo che il trasporto possa riprodurre gli eventi memorizzati. `SimpleEventStore` è in memoria e dura solo quanto il processo del server. I client SDK 2.x di questo esempio non mantengono gli ID di sessione né riprendono l'esecuzione dopo il riavvio di un processo client.

**Implementazione dell'archivio eventi (il server mantiene lo stato della sessione):**

```python
# From server/event_store.py - Simple in-memory event store
class SimpleEventStore(EventStore):
    def __init__(self):
        self._events: list[tuple[StreamId, EventId, JSONRPCMessage]] = []
        self._event_id_counter = 0

    async def store_event(self, stream_id: StreamId, message: JSONRPCMessage) -> EventId:
        """Store an event and return its ID."""
        self._event_id_counter += 1
        event_id = str(self._event_id_counter)
        self._events.append((stream_id, event_id, message))
        return event_id

    async def replay_events_after(self, last_event_id: EventId, send_callback: EventCallback) -> StreamId | None:
        """Replay events after the specified ID for resumption."""
        start_index = None
        stream_id = None
        for index, (event_stream_id, event_id, _) in enumerate(self._events):
            if event_id == last_event_id:
                start_index = index + 1
                stream_id = event_stream_id
                break

        if start_index is None:
            return None

        # Replay only later events from the session's original stream.
        for event_stream_id, event_id, message in self._events[start_index:]:
            if event_stream_id != stream_id:
                continue
            await send_callback(EventMessage(message, event_id))

        return stream_id

# From server/server.py - Passing the event store to MCPServer
def create_server_app(event_store: EventStore | None = None) -> Starlette:
    server = ResumableServer()
    return server.streamable_http_app(
        event_store=event_store,
        json_response=False,
        transport_security=security_settings,
    )

# Usage: Initialize with event store
event_store = SimpleEventStore()
app = create_server_app(event_store)
```

L'applicazione host può riconnettersi e richiedere la riproduzione se conserva lo stato di trasporto necessario. Questo esempio non implementa intenzionalmente la persistenza dello stato lato client; le applicazioni di produzione dovrebbero usare il ciclo di vita attuale dell'SDK e un archivio persistente delle attività, anziché copiare un modello obsoleto basato su file di token.

### Organizzazione del codice

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 5:</strong> Architettura di un sistema di agenti basato su MCP
</div>

```mermaid
graph LR
    User([User]) -->|"Task"| Host["Host<br/>(MCP Client)"]
    Host -->|list tools| Server[MCP Server]
    Server -->|Exposes| AgentsTools[Agents as Tools]
    AgentsTools -->|Task| AgentA[Travel Agent]
    AgentsTools -->|Task| AgentB[Research Agent]

    Host -->|Monitors| StateUpdates[Progress & State Updates]
    Server -->|Publishes| StateUpdates

    class User user;
    class AgentA,AgentB agent;
    class Host,Server,StateUpdates core;
```

**File principali:**

- **`server/server.py`** - Server MCP con conferma dei viaggi, ricerca simulata, aggiornamenti di avanzamento e archiviazione eventi facoltativa
- **`client/client.py`** - Client interattivo MCP SDK 2.x con API attuali per Streamable HTTP, l'avanzamento e la richiesta di input
- **`client/long_running_client.py`** - Dimostrazione non interattiva delle notifiche di avanzamento
- **`server/event_store.py`** - Implementazioni di archivi eventi in memoria e SQLite

## Estendere MCP alla comunicazione multi-agente

L'implementazione descritta sopra può essere estesa ai sistemi multi-agente ampliando le capacità e l'ambito dell'applicazione host:

- **Scomposizione intelligente delle attività**: L'host analizza richieste complesse degli utenti e le suddivide in sottoattività per agenti specializzati diversi
- **Coordinamento di più server**: L'host mantiene le connessioni a più server MCP, ognuno dei quali espone capacità agentiche diverse
- **Gestione dello stato delle attività**: L'host monitora l'avanzamento di più attività agentiche simultanee, gestendone le dipendenze e la sequenza
- **Resilienza e nuovi tentativi**: L'host gestisce i guasti, implementa la logica dei nuovi tentativi e reindirizza le attività quando gli agenti non sono disponibili
- **Sintesi dei risultati**: L'host combina i risultati di più agenti in risultati finali coerenti

L'host si evolve da semplice client a orchestratore intelligente, coordinando capacità agentiche distribuite e mantenendo le stesse fondamenta del protocollo MCP.

## Conclusione

Gli strumenti MCP possono esporre l'avanzamento e richiedere input all'utente senza assumersi le responsabilità dell'host per i provider di modelli. Mantieni esplicito lo stato del client/e del server, e usa un archivio persistente quando un'attività deve sopravvivere al riavvio dei processi.

## Per iniziare

Vuoi creare il tuo sistema da agente ad agente? Segui questi passaggi:

### 1. Esegui la demo

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Comandi disponibili in modalità interattiva:**

- `travel_agent` - Prenota un viaggio con conferma del prezzo tramite richiesta di input
- `research_agent` - Simula un flusso di ricerca (non vengono interrogati fonti né modelli)
- `list` - Mostra tutti gli strumenti disponibili
- `help` - Mostra la guida dettagliata ai comandi
- `quit` - Esci dal client

Esegui la breve demo dell'avanzamento in un altro terminale con:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

L'archivio eventi in memoria va perso quando il server si arresta. L'esempio non riprende un client dopo il riavvio di un processo.

### 2. Esplora ed estendi

- **Esplora gli esempi**: Dai un'occhiata a questo [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Unisciti alla community**: Partecipa alle discussioni su MCP su GitHub
- **Sperimenta**: Inizia con uno strumento semplice e aggiungi notifiche di avanzamento, richieste di input e coordinamento multi-agente

Questo dimostra come MCP abiliti comportamenti intelligenti degli agenti mantenendo al contempo la semplicità basata sugli strumenti.

Nel complesso, la specifica del protocollo MCP è in rapida evoluzione; si consiglia al lettore di consultare il sito web della documentazione ufficiale per gli aggiornamenti più recenti - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->