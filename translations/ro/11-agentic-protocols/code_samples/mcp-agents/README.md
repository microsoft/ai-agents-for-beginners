# Construirea sistemelor de comunicare agent-la-agent cu MCP

> Acest exemplu folosește MCP Python SDK 2.3.0 pentru a demonstra Streamable HTTP, actualizările de progres, solicitarea de informații de la oameni și un depozit de evenimente în memorie. Nu păstrează sesiunile clientului după repornirea proceselor. Nu se folosește eșantionarea inițiată de server; conectați direct un furnizor de modele atunci când serverul are nevoie de conținut generat de un model.

MCP oferă o modalitate standard prin care gazdele se pot conecta la instrumente și date. Acest exemplu se concentrează asupra tiparelor actuale din SDK pentru Streamable HTTP, notificările de progres și solicitarea de informații. Pentru îndrumări actuale despre integrarea cu Agent Framework, consultați [Ghidul de migrare MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Clientul autonom folosește `ClientSession` pentru a demonstra direct apelurile inverse de progres și de solicitare de informații la nivel de protocol. Acest lucru este diferit de injectarea unei sesiuni de nivel inferior într-un instrument MCP din Agent Framework; pentru instrumentele MCP gestionate de framework, folosiți ciclul de viață de nivel înalt `mcp.Client` descris în ghidul de migrare.

## Agentul/și concepția greșită despre instrumente

Pe măsură ce tot mai mulți dezvoltatori explorează instrumente cu comportamente agentice (care rulează perioade îndelungate, pot necesita informații suplimentare în timpul execuției etc.), apare frecvent concepția greșită că MCP nu este potrivit, în principal deoarece exemplele timpurii ale primitivei sale pentru instrumente se concentrau pe tipare simple de solicitare-răspuns.

Instrumentele MCP pot susține comportamente agentice de lungă durată atunci când gazda și serverul implementează funcționalitățile relevante ale protocolului:

- **Transmitere în flux și rezultate parțiale**: Actualizări de progres în timp real pe durata execuției
- **Redarea evenimentelor**: Un server poate furniza un depozit de evenimente pentru fluxurile de reconectare acceptate; depozitul din acest exemplu este în memorie și nu este persistent.
- **Persistență**: Resursele persistente pot păstra starea sarcinilor după repornirea serverului, dacă sunt susținute de stocare persistentă.
- **Interacțiuni în mai multe etape**: Solicitarea de informații îi permite serverului să ceară contribuții umane. Pentru conținut generat de modele, apelați direct un furnizor în loc să începeți noi integrări de eșantionare inițiate de server.

Aceste funcționalități pot fi combinate pentru a permite aplicații agentice și multi-agent complexe, toate implementate pe protocolul MCP.

În scopul acestui exemplu, vom numi „instrument” un agent disponibil pe un server MCP. Aceasta presupune existența unei aplicații gazdă care implementează un client MCP, stabilește o sesiune cu serverul MCP și poate apela agentul.

## Ce face ca un instrument MCP să fie „agentic”?

Înainte de a trece la implementare, să stabilim ce funcționalități de infrastructură sunt necesare pentru a susține agenți cu execuție îndelungată.

> Vom defini un agent ca pe o entitate care poate funcționa autonom pe perioade îndelungate și poate gestiona sarcini complexe ce pot necesita mai multe interacțiuni sau ajustări pe baza feedbackului în timp real.

### 1. Transmitere în flux și rezultate parțiale

Tiparele tradiționale de solicitare-răspuns nu funcționează pentru sarcinile de lungă durată. Agenții trebuie să furnizeze:

- Actualizări de progres în timp real
- Rezultate intermediare

**Suport MCP**: Notificările de actualizare a resurselor permit transmiterea în flux a rezultatelor parțiale, dar acest lucru necesită o proiectare atentă pentru a evita conflictele cu modelul de solicitare/răspuns 1:1 al JSON-RPC.

| Funcționalitate                    | Scenariu de utilizare                                                                                                                                                                       | Suport MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Actualizări de progres în timp real | Utilizatorul solicită migrarea unei baze de cod. Agentul transmite progresul în flux: „10% - Se analizează dependențele... 25% - Se convertesc fișierele TypeScript... 50% - Se actualizează importurile...”          | ✅ Notificări de progres                                                                  |
| Rezultate parțiale            | Sarcina „Generează o carte” transmite rezultate parțiale în flux, de exemplu: 1) Planul arcului narativ, 2) Lista capitolelor, 3) Fiecare capitol pe măsură ce este finalizat. Gazda poate examina, anula sau redirecționa sarcina în orice etapă. | ✅ Notificările pot fi „extinse” pentru a include rezultate parțiale; consultați propunerile din PR 383 și 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 1:</strong> Această diagramă ilustrează modul în care un agent MCP transmite în timp real actualizări de progres și rezultate parțiale către aplicația gazdă în timpul unei sarcini de lungă durată, permițând utilizatorului să urmărească execuția în timp real.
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

### 2. Reluarea execuției

Agenții trebuie să gestioneze cu eleganță întreruperile de rețea:

- Reconectare după (deconectarea) clientului
- Continuarea de unde s-au oprit (retransmiterea mesajelor)

**Suport MCP**: Streamable HTTP poate reda evenimentele stocate atunci când serverul furnizează un depozit de evenimente. Depozitul din acest `SimpleEventStore` repository este în memorie, astfel că datele sale se pierd când serverul se oprește. Exemplele de client SDK 2.x de aici acoperă conexiunile active; nu păstrează ID-urile sesiunilor clientului și nu reiau un proces client după repornire.

| Funcționalitate      | Scenariu de utilizare                                                                                                                                                   | Suport MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Redarea evenimentelor | Un client se reconectează cât timp serverul încă rulează și solicită evenimentele de după un ID de eveniment stocat. | ✅ Streamable HTTP poate reda evenimente atunci când este configurat un depozit de evenimente; acest exemplu folosește stocare în memorie. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 2:</strong> Această diagramă prezintă tiparul de redare a evenimentelor pe partea serverului. Depozitul în memorie al exemplului nu supraviețuiește repornirii serverului, iar clientul său nu păstrează starea sesiunii.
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

### 3. Persistență

Agenții cu execuție îndelungată au nevoie de stare persistentă:

- Rezultatele se păstrează după repornirea serverului
- Starea poate fi preluată în afara fluxului principal
- Urmărirea progresului între sesiuni

**Suport MCP**: MCP acceptă acum un tip de returnare „Resource link” pentru apelurile instrumentelor. În prezent, un posibil tipar este proiectarea unui instrument care creează o resursă și returnează imediat un link către aceasta. Instrumentul poate continua să gestioneze sarcina în fundal și să actualizeze resursa. La rândul său, clientul poate alege să interogheze periodic starea resursei pentru a obține rezultate parțiale sau complete (în funcție de actualizările resursei furnizate de server) sau să se aboneze la resursă pentru a primi notificări de actualizare.

O limitare este că interogarea periodică a resurselor sau abonarea la actualizări poate consuma resurse, cu implicații la scară largă. Există o propunere comunitară deschisă (care include #992) explorarea posibilității de a include webhook-uri sau declanșatoare pe care serverul le poate apela pentru a notifica clientul/aplicației gazdă despre actualizări.

| Funcționalitate    | Scenariu de utilizare                                                                                                                                        | Suport MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Persistență | Serverul se blochează în timpul unei sarcini de migrare a datelor. Rezultatele și progresul se păstrează după repornire, iar clientul poate verifica starea și continua folosind resursa persistentă. | ✅ Linkuri către resurse cu stocare persistentă și notificări de stare |

În prezent, un tipar obișnuit este proiectarea unui instrument care creează o resursă și returnează imediat un link către aceasta. Instrumentul poate gestiona sarcina în fundal, poate emite notificări despre resursă care servesc drept actualizări de progres sau includ rezultate parțiale și poate actualiza conținutul resursei după cum este necesar.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 3:</strong> Această diagramă arată cum agenții MCP folosesc resurse persistente și notificări de stare pentru a se asigura că sarcinile de lungă durată supraviețuiesc repornirii serverului, permițând clienților să verifice progresul și să preia rezultatele chiar și după defecțiuni.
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

### 4. Interacțiuni în mai multe etape

Agenții au adesea nevoie de informații suplimentare în timpul execuției:

- Clarificări sau aprobări din partea unui om
- Asistență AI pentru decizii complexe
- Ajustarea dinamică a parametrilor

**Suport MCP**: Solicitarea de informații permite obținerea de contribuții umane. Ghidul de migrare Agent Framework descurajează noile integrări de eșantionare MCP inițiate de server; apelați direct furnizorul de modele al serverului atunci când este nevoie de conținut generat de AI.

| Funcționalitate                 | Scenariu de utilizare                                                                                                                                     | Suport MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interacțiuni în mai multe etape | Agentul de rezervări de călătorii cere utilizatorului confirmarea prețului înainte de a finaliza tranzacția de rezervare. | ✅ Solicitarea de informații pentru contribuții umane |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 4:</strong> Această diagramă arată cum un server MCP poate solicita contribuții umane în timpul execuției; apelurile către modele rămân în responsabilitatea/furnizorului aplicației.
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

## Implementarea agenților cu execuție îndelungată pe MCP - Prezentarea codului

Acest exemplu folosește MCP Python SDK 2.3.0 cu Streamable HTTP. Demonstrează notificările de progres și solicitarea de informații; serverul include și un depozit de evenimente în memorie pentru a ilustra redarea evenimentelor. Clientul interactiv nu păstrează ID-urile sesiunilor și nu reia execuția după repornirea unui proces.

Mai exact, implementăm un server cu două instrumente principale pentru agenți:

- **Agent de călătorii** - Simulează un serviciu de rezervări de călătorii cu confirmarea prețului prin solicitarea de informații
- **Agent de cercetare** - Simulează un flux de lucru de cercetare și precizează că nu interoghează surse sau un model

Ambele instrumente demonstrează actualizări de progres. Instrumentul de călătorii solicită și confirmarea utilizatorului prin solicitarea de informații. Instrumentul de cercetare evită în mod intenționat eșantionarea inițiată de server; serverele de producție ar trebui să apeleze direct furnizorul lor de modele.

### Concepte-cheie de implementare

Secțiunile următoare prezintă implementarea agentului pe partea serverului și gestionarea gazdei pe partea clientului pentru fiecare funcționalitate:

#### Transmitere în flux și actualizări de progres - Starea sarcinii în timp real

Transmiterea în flux le permite agenților să furnizeze actualizări de progres în timp real pe durata sarcinilor de lungă durată, ținând utilizatorii la curent cu starea sarcinii și rezultatele intermediare.

**Implementarea serverului (agentul trimite notificări de progres):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementarea clientului (gazda primește actualizări de progres):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Solicitarea de informații - Cererea de contribuții de la utilizator

Solicitarea de informații le permite agenților să ceară contribuții de la utilizator în timpul execuției. Acest lucru este esențial pentru confirmări, clarificări sau aprobări în timpul sarcinilor de lungă durată.

**Implementarea serverului (agentul solicită confirmarea):**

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

**Implementarea clientului (gazda furnizează apelul invers pentru solicitarea de informații):**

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

#### Apeluri către modele

Instrumentul de cercetare din acest exemplu este o demonstrație de protocol, nu un sistem AI de cercetare: simulează progresul și precizează explicit că nu a interogat surse sau un model. Atunci când un server are nevoie de conținut generat de un model, apelează direct furnizorul configurat. Ghidul actual de migrare Agent Framework descurajează noile integrări de eșantionare MCP inițiate de server.

#### Redarea evenimentelor cu un depozit de evenimente

Serverul furnizează un `EventStore` către `MCPServer.streamable_http_app` astfel încât transportul să poată reda evenimentele stocate. `SimpleEventStore` este în memorie și există doar pe durata de funcționare a procesului serverului. Clienții SDK 2.x din acest exemplu nu păstrează ID-urile sesiunilor și nu reiau execuția după repornirea unui proces client.

**Implementarea depozitului de evenimente (serverul păstrează starea sesiunii):**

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

Aplicația gazdă se poate reconecta și poate solicita redarea evenimentelor dacă păstrează starea de transport necesară. Acest exemplu nu implementează în mod intenționat păstrarea stării pe partea clientului; aplicațiile de producție ar trebui să folosească ciclul de viață actual al SDK-ului și un depozit persistent pentru sarcini, în loc să copieze un tipar învechit bazat pe fișiere-token.

### Organizarea codului

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 5:</strong> Arhitectura unui sistem de agenți bazat pe MCP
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

**Fișiere-cheie:**

- **`server/server.py`** - Server MCP cu confirmare pentru călătorii, cercetare simulată, actualizări de progres și stocare opțională a evenimentelor
- **`client/client.py`** - Client interactiv MCP SDK 2.x cu API-urile actuale pentru Streamable HTTP, progres și solicitarea de informații
- **`client/long_running_client.py`** - Demonstrație neinteractivă a notificărilor de progres
- **`server/event_store.py`** - Implementări ale depozitelor de evenimente în memorie și SQLite

## Extinderea comunicării multi-agent prin MCP

Implementarea de mai sus poate fi extinsă la sisteme multi-agent prin îmbunătățirea inteligenței și a domeniului de responsabilitate al aplicației gazdă:

- **Descompunerea inteligentă a sarcinilor**: Gazda analizează solicitările complexe ale utilizatorilor și le împarte în subt sarcini pentru agenți specializați diferiți
- **Coordonarea mai multor servere**: Gazda menține conexiuni la mai multe servere MCP, fiecare expunând capabilități diferite ale agenților
- **Gestionarea stării sarcinilor**: Gazda urmărește progresul mai multor sarcini concurente ale agenților, gestionând dependențele și ordonarea
- **Reziliență și reîncercări**: Gazda gestionează defecțiunile, implementează logica de reîncercare și redirecționează sarcinile atunci când agenții devin indisponibili
- **Sinteza rezultatelor**: Gazda combină rezultatele mai multor agenți în rezultate finale coerente

Gazda evoluează de la un client simplu la un orchestrator inteligent, coordonând capabilități distribuite ale agenților și păstrând aceeași bază de protocol MCP.

## Concluzie

Instrumentele MCP pot expune progresul și pot solicita contribuții de la utilizator fără a prelua responsabilitățile gazdei privind furnizorul de modele. Păstrați explicită starea clientului/și a serverului și folosiți stocare persistentă atunci când o sarcină trebuie să supraviețuiască repornirii proceselor.

## Primii pași

Sunteți gata să vă construiți propriul sistem agent2agent? Urmați acești pași:

### 1. Rulați demonstrația

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Comenzi disponibile în modul interactiv:**

- `travel_agent` - Rezervați o călătorie cu confirmarea prețului prin solicitarea de informații
- `research_agent` - Simulați un flux de lucru de cercetare (nu se interoghează surse sau modele)
- `list` - Afișați toate instrumentele disponibile
- `help` - Afișați ajutorul detaliat pentru comenzi
- `quit` - Ieșiți din client

Rulați demonstrația scurtă de progres într-un alt terminal cu:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Depozitul de evenimente în memorie se pierde când serverul se oprește. Exemplul nu reia execuția unui client după repornirea unui proces.

### 2. Explorați și extindeți

- **Explorați exemplele**: Consultați acest exemplu [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Alăturați-vă comunității**: Participați la discuțiile MCP de pe GitHub
- **Experimentați**: Începeți cu un instrument simplu și adăugați notificări de progres, solicitarea de informații și coordonarea multi-agent

Acest lucru demonstrează cum MCP permite comportamente inteligente ale agenților, păstrând în același timp simplitatea bazată pe instrumente.

Per ansamblu, specificația protocolului MCP evoluează rapid; cititorul este încurajat să consulte site-ul oficial de documentație pentru cele mai recente actualizări - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->