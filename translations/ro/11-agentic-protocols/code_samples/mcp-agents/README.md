# Construirea sistemelor de comunicare agent-la-agent cu MCP

> Acest exemplu folosește MCP Python SDK 2.3.0 pentru a demonstra HTTP cu flux de date, actualizări de progres, solicitarea de informații de la oameni și un depozit de evenimente în memorie. Nu persistă sesiunile clientului între repornirile procesului. Nu se folosește eșantionarea inițiată de server; conectați direct un furnizor de modele atunci când serverul are nevoie de conținut generat de un model.

MCP oferă o modalitate standard pentru gazde de a se conecta la instrumente și date. Acest exemplu se concentrează pe tiparele actuale ale SDK-ului pentru HTTP cu flux de date, notificări de progres și solicitarea de informații. Pentru îndrumări actuale privind integrarea cu Agent Framework, consultați [ghidul de migrare MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Clientul independent folosește `ClientSession` pentru a demonstra direct apelurile inverse pentru progres și solicitarea de informații la nivel de protocol. Acest lucru este diferit de injectarea unei sesiuni de nivel inferior într-un instrument MCP Agent Framework; pentru instrumentele MCP gestionate de framework, folosiți ciclul de viață de nivel înalt `mcp.Client` descris în ghidul de migrare.

## Concepția greșită despre agenți și instrumente

Pe măsură ce tot mai mulți dezvoltatori explorează instrumente cu comportamente agentice (rulează perioade îndelungate, pot necesita informații suplimentare în timpul execuției etc.), o concepție greșită frecventă este că MCP nu este potrivit, în principal deoarece primele exemple ale primitivei sale de instrumente se concentrau pe tipare simple de solicitare-răspuns.

Instrumentele MCP pot susține comportamente agentice de lungă durată atunci când gazda și serverul implementează funcționalitățile de protocol relevante:

- **Flux de date și rezultate parțiale**: Actualizări de progres în timp real în timpul execuției
- **Redarea evenimentelor**: Un server poate furniza un depozit de evenimente pentru fluxurile de reconectare acceptate; depozitul acestui exemplu este în memorie și nu este durabil.
- **Durabilitate**: Resursele persistente pot păstra starea sarcinilor între repornirile serverului atunci când sunt susținute de stocare durabilă.
- **Mai multe ture**: Solicitarea de informații permite unui server să ceară informații de la oameni. Pentru conținut generat de un model, apelați direct un furnizor în loc să începeți noi integrări de eșantionare inițiate de server.

Aceste funcționalități pot fi combinate pentru a permite aplicații agentice complexe și aplicații cu mai mulți agenți, toate implementate pe protocolul MCP.

Ca referință, vom numi agent un „instrument” disponibil pe un server MCP. Acest lucru presupune existența unei aplicații gazdă care implementează un client MCP, stabilește o sesiune cu serverul MCP și poate apela agentul.

## Ce face ca un instrument MCP să fie „agentic”?

Înainte de a trece la implementare, să stabilim ce capabilități de infrastructură sunt necesare pentru a susține agenți de lungă durată.

> Vom defini un agent ca o entitate care poate funcționa autonom pe perioade îndelungate și poate gestiona sarcini complexe care pot necesita mai multe interacțiuni sau ajustări pe baza feedbackului în timp real.

### 1. Flux de date și rezultate parțiale

Tiparele tradiționale de solicitare-răspuns nu funcționează pentru sarcini de lungă durată. Agenții trebuie să furnizeze:

- Actualizări de progres în timp real
- Rezultate intermediare

**Suport MCP**: Notificările de actualizare a resurselor permit transmiterea în flux a rezultatelor parțiale, însă acest lucru necesită o proiectare atentă pentru a evita conflictele cu modelul de solicitare/răspuns 1:1 al JSON-RPC.

| Funcționalitate                    | Caz de utilizare                                                                                                                                                                       | Suport MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Actualizări de progres în timp real | Utilizatorul solicită o sarcină de migrare a unei baze de cod. Agentul transmite progresul: „10% - Se analizează dependențele... 25% - Se convertesc fișierele TypeScript... 50% - Se actualizează importurile...”          | ✅ Notificări de progres                                                                  |
| Rezultate parțiale            | Sarcina „Generează o carte” transmite rezultate parțiale, de ex., 1) Structura intrigii, 2) Lista capitolelor, 3) Fiecare capitol, pe măsură ce este finalizat. Gazda poate inspecta, anula sau redirecționa în orice etapă. | ✅ Notificările pot fi „extinse” pentru a include rezultate parțiale; consultați propunerile din PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 1:</strong> Această diagramă ilustrează modul în care un agent MCP transmite gazdei actualizări de progres în timp real și rezultate parțiale în timpul unei sarcini de lungă durată, permițând utilizatorului să monitorizeze execuția în timp real.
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

### 2. Reluabilitate

Agenții trebuie să gestioneze cu ușurință întreruperile de rețea:

- Reconectare după deconectarea (clientului)
- Continuarea de unde s-au oprit (retransmiterea mesajelor)

**Suport MCP**: HTTP cu flux de date poate reda evenimentele stocate atunci când serverul furnizează un depozit de evenimente. `SimpleEventStore` din acest depozit este în memorie, deci conținutul său se pierde când serverul se oprește. Exemplele de client SDK 2.x de aici acoperă conexiunile active; acestea nu persistă ID-urile sesiunilor clientului și nu reiau un proces client după o repornire.

| Funcționalitate      | Caz de utilizare                                                                                                                                                   | Suport MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Redarea evenimentelor | Un client se reconectează în timp ce serverul încă rulează și solicită evenimentele ulterioare unui ID de eveniment stocat. | ✅ HTTP cu flux de date poate reda evenimentele când este configurat un depozit de evenimente; acest exemplu folosește stocare în memorie. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 2:</strong> Această diagramă prezintă tiparul de redare a evenimentelor pe partea serverului. Depozitul în memorie al exemplului nu supraviețuiește repornirii serverului, iar clientul său nu persistă starea sesiunii.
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

### 3. Durabilitate

Agenții de lungă durată au nevoie de stare persistentă:

- Rezultatele supraviețuiesc repornirilor serverului
- Starea poate fi preluată în afara benzii
- Urmărirea progresului între sesiuni

**Suport MCP**: MCP acceptă acum un tip de returnare „Resource link” pentru apelurile de instrumente. În prezent, un posibil tipar constă în proiectarea unui instrument care creează o resursă și returnează imediat o legătură către aceasta. Instrumentul poate continua să gestioneze sarcina în fundal și să actualizeze resursa. La rândul său, clientul poate alege să interogheze starea acestei resurse pentru a obține rezultate parțiale sau complete (în funcție de actualizările resursei furnizate de server) ori să se aboneze la resursă pentru notificări de actualizare.

O limitare este că interogarea resurselor sau abonarea la actualizări poate consuma resurse, cu implicații la scară largă. Există o propunere deschisă a comunității (inclusiv #992) care explorează posibilitatea de a include webhook-uri sau declanșatoare pe care serverul le poate apela pentru a notifica clientul/aplicația gazdă despre actualizări.

| Funcționalitate    | Caz de utilizare                                                                                                                                        | Suport MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Durabilitate | Serverul se blochează în timpul unei sarcini de migrare a datelor. Rezultatele și progresul supraviețuiesc repornirii, iar clientul poate verifica starea și continua din resursa persistentă. | ✅ Legături către resurse cu stocare persistentă și notificări de stare |

În prezent, un tipar frecvent constă în proiectarea unui instrument care creează o resursă și returnează imediat o legătură către aceasta. Instrumentul poate gestiona sarcina în fundal, emite notificări ale resursei care servesc drept actualizări de progres sau includ rezultate parțiale și actualizează conținutul resursei după cum este necesar.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 3:</strong> Această diagramă demonstrează modul în care agenții MCP folosesc resurse persistente și notificări de stare pentru a se asigura că sarcinile de lungă durată supraviețuiesc repornirilor serverului, permițând clienților să verifice progresul și să preia rezultatele chiar și după defecțiuni.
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

### 4. Interacțiuni în mai multe ture

Agenții au adesea nevoie de informații suplimentare în timpul execuției:

- Clarificări sau aprobări din partea oamenilor
- Asistență AI pentru decizii complexe
- Ajustarea dinamică a parametrilor

**Suport MCP**: Solicitarea de informații permite obținerea de date de la oameni. Ghidul de migrare Agent Framework marchează ca depreciată integrarea de noi implementări de eșantionare MCP inițiate de server; apelați direct furnizorul de modele de pe server atunci când este nevoie de conținut generat de AI.

| Funcționalitate                 | Caz de utilizare                                                                                                                                     | Suport MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interacțiuni în mai multe ture | Agentul de rezervări de călătorii solicită utilizatorului confirmarea prețului înainte de a finaliza tranzacția de rezervare. | ✅ Solicitarea de informații pentru date de la oameni |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 4:</strong> Această diagramă prezintă modul în care un server MCP poate solicita informații de la oameni în timpul execuției; apelurile către modele rămân responsabilitatea aplicației/furnizorului.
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

## Implementarea agenților de lungă durată pe MCP - Prezentare generală a codului

Acest exemplu folosește MCP Python SDK 2.3.0 cu HTTP cu flux de date. Demonstrează notificări de progres și solicitarea de informații; serverul include și un depozit de evenimente în memorie pentru a ilustra redarea evenimentelor. Clientul interactiv nu persistă ID-urile sesiunilor și nu reia execuția după o repornire a procesului.

Mai exact, implementăm un server cu două instrumente-agent principale:

- **Agent de călătorii** - Simulează un serviciu de rezervări de călătorii cu confirmarea prețului prin solicitarea de informații
- **Agent de cercetare** - Simulează un flux de lucru de cercetare și raportează că nu interoghează surse sau un model

Ambele instrumente demonstrează actualizări de progres. Instrumentul de călătorii solicită, de asemenea, confirmarea unui om prin solicitarea de informații. Instrumentul de cercetare evită în mod intenționat eșantionarea inițiată de server; serverele de producție ar trebui să apeleze direct furnizorul de modele.

### Concepte-cheie de implementare

Secțiunile următoare prezintă implementarea agentului pe partea serverului și gestionarea de către gazdă pe partea clientului pentru fiecare capabilitate:

#### Transmiterea în flux și actualizările de progres - Starea sarcinii în timp real

Transmiterea în flux permite agenților să furnizeze actualizări de progres în timp real în timpul sarcinilor de lungă durată, ținând utilizatorii la curent cu starea sarcinii și rezultatele intermediare.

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

#### Solicitarea de informații - Solicitarea datelor utilizatorului

Solicitarea de informații permite agenților să ceară date utilizatorului în timpul execuției. Este esențială pentru confirmări, clarificări sau aprobări în cadrul sarcinilor de lungă durată.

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

Instrumentul de cercetare din acest exemplu este o demonstrație de protocol, nu un cercetător AI: simulează progresul și raportează explicit că nu a interogat surse sau un model. Când un server are nevoie de conținut generat de un model, apelează direct furnizorul configurat. Ghidul actual de migrare Agent Framework marchează ca depreciată integrarea de noi implementări de eșantionare MCP inițiate de server.

#### Redarea evenimentelor cu un depozit de evenimente

Serverul transmite un `EventStore` către `MCPServer.streamable_http_app` pentru ca transportul să poată reda evenimentele stocate. `SimpleEventStore` se află în memorie și există doar pe durata de viață a procesului serverului. Clienții SDK 2.x din acest exemplu nu persistă ID-urile sesiunilor și nu reiau execuția după repornirea unui proces client.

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

Aplicația gazdă se poate reconecta și poate solicita redarea dacă păstrează starea de transport necesară. Acest exemplu nu implementează în mod intenționat persistența stării pe partea clientului; aplicațiile de producție ar trebui să folosească ciclul de viață actual al SDK-ului și un depozit durabil de sarcini, nu să copieze un tipar vechi bazat pe fișiere cu tokenuri.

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

- **`server/server.py`** - Server MCP cu confirmarea călătoriilor, cercetare simulată, actualizări de progres și stocare opțională a evenimentelor
- **`client/client.py`** - Client interactiv MCP SDK 2.x cu API-urile actuale pentru HTTP cu flux de date, progres și solicitarea de informații
- **`client/long_running_client.py`** - Demonstrație neinteractivă a notificărilor de progres
- **`server/event_store.py`** - Implementări de depozite de evenimente în memorie și SQLite

## Extinderea la comunicarea între mai mulți agenți pe MCP

Implementarea de mai sus poate fi extinsă la sisteme cu mai mulți agenți prin îmbunătățirea inteligenței și a domeniului de aplicare al aplicației gazdă:

- **Descompunerea inteligentă a sarcinilor**: Gazda analizează solicitările complexe ale utilizatorilor și le împarte în sarcini secundare pentru agenți specializați diferiți
- **Coordonarea mai multor servere**: Gazda menține conexiuni la mai multe servere MCP, fiecare expunând capabilități diferite ale agenților
- **Gestionarea stării sarcinilor**: Gazda urmărește progresul mai multor sarcini concurente ale agenților, gestionând dependențele și secvențierea
- **Reziliență și reîncercări**: Gazda gestionează defecțiunile, implementează logica de reîncercare și redirecționează sarcinile atunci când agenții devin indisponibili
- **Sinteza rezultatelor**: Gazda combină rezultatele mai multor agenți într-un rezultat final coerent

Gazda evoluează de la un client simplu la un orchestrator inteligent, coordonând capabilitățile agenților distribuiți și păstrând aceeași bază de protocol MCP.

## Concluzie

Instrumentele MCP pot expune progresul și pot solicita date utilizatorului fără a prelua responsabilitățile gazdei privind furnizorul de modele. Păstrați explicite stările clientului/serverului și folosiți stocare durabilă atunci când o sarcină trebuie să supraviețuiască repornirilor procesului.

## Primii pași

Gata să vă construiți propriul sistem agent-la-agent? Urmați acești pași:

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

Depozitul de evenimente din memorie se pierde când serverul se oprește. Exemplul nu reia execuția unui client după repornirea procesului.

### 2. Explorați și extindeți

- **Explorați exemplele**: Consultați acest [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Alăturați-vă comunității**: Participați la discuțiile MCP de pe GitHub
- **Experimentați**: Începeți cu un instrument simplu și adăugați notificări de progres, solicitarea de informații și coordonarea mai multor agenți

Acest lucru demonstrează cum MCP permite comportamente inteligente ale agenților, menținând în același timp simplitatea bazată pe instrumente.

Per ansamblu, specificația protocolului MCP evoluează rapid; cititorul este încurajat să consulte site-ul oficial de documentație pentru cele mai recente actualizări - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->