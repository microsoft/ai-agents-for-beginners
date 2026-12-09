# Budování systémů komunikace agent-agent pomocí MCP

> Tento příklad používá MCP Python SDK 2.3.0 k předvedení Streamable HTTP, aktualizací průběhu, vyžádání vstupu od člověka a úložiště událostí v paměti. Nepersistuje klientské relace po restartu procesu. Vzorkování iniciované serverem se nepoužívá; když server potřebuje obsah generovaný modelem, připojte přímo poskytovatele modelu.

MCP poskytuje standardní způsob, jak hostitelé mohou připojovat nástroje a data. Tento příklad se zaměřuje na aktuální vzory SDK pro Streamable HTTP, oznámení o průběhu a vyžádání vstupu. Aktuální pokyny k integraci Agent Framework najdete v [migrační příručce MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Samostatný klient používá `ClientSession` k přímému předvedení callbacků průběhu a vyžádání vstupu na úrovni protokolu. To se liší od předávání nízkoúrovňové relace nástroji MCP Agent Framework; pro nástroje MCP spravované frameworkem použijte vysokoúrovňový životní cyklus `mcp.Client` popsaný v migrační příručce.

## Mylná představa o agentech a nástrojích

S tím, jak stále více vývojářů zkoumá nástroje s agentním chováním (běží dlouhou dobu, mohou během vykonávání vyžadovat další vstup atd.), se často mylně předpokládá, že MCP je nevhodné především proto, že se rané příklady jeho primitivních nástrojů zaměřovaly na jednoduché vzory požadavek-odpověď.

Nástroje MCP mohou podporovat dlouhotrvající agentní chování, pokud hostitel a server implementují příslušné funkce protokolu:

- **Streamování a částečné výsledky**: Aktualizace průběhu v reálném čase během vykonávání
- **Opakované přehrávání událostí**: Server může pro podporované scénáře opětovného připojení poskytnout úložiště událostí; úložiště v tomto příkladu je v paměti a není trvalé.
- **Trvalost**: Trvalé prostředky mohou uchovávat stav úlohy i po restartu serveru, pokud jsou podloženy trvalým úložištěm.
- **Více tahů**: Vyžádání vstupu umožňuje serveru požádat o vstup člověka. Pokud je potřeba obsah generovaný modelem, zavolejte přímo poskytovatele, místo abyste začínali nové integrace vzorkování iniciovaného serverem.

Tyto funkce lze kombinovat a vytvářet tak komplexní agentní aplikace i aplikace s více agenty, vše nasazené nad protokolem MCP.

Pro účely tohoto textu budeme agentem označovat „nástroj“ dostupný na serveru MCP. To předpokládá existenci hostitelské aplikace, která implementuje klienta MCP navazujícího relaci se serverem MCP a schopného agenta volat.

## Co dělá nástroj MCP „agentním“?

Než se pustíme do implementace, stanovme si, jaké infrastrukturní funkce jsou potřeba pro podporu dlouhotrvajících agentů.

> Agenta definujeme jako entitu, která dokáže pracovat autonomně po delší dobu a zvládat složité úlohy, jež mohou vyžadovat více interakcí nebo úprav na základě zpětné vazby v reálném čase.

### 1. Streamování a částečné výsledky

Tradiční vzory požadavek-odpověď nejsou pro dlouhotrvající úlohy vhodné. Agenti musí poskytovat:

- Aktualizace průběhu v reálném čase
- Průběžné výsledky

**Podpora MCP**: Oznámení o aktualizacích prostředků umožňují streamovat částečné výsledky, vyžaduje to však pečlivý návrh, aby se předešlo konfliktům s modelem požadavek/odpověď JSON-RPC 1:1.

| Funkce                    | Případ použití                                                                                                                                                                       | Podpora MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Aktualizace průběhu v reálném čase | Uživatel požádá o migraci kódové základny. Agent streamuje průběh: „10 % – Analýza závislostí... 25 % – Převod souborů TypeScript... 50 % – Aktualizace importů...“          | ✅ Oznámení o průběhu                                                                  |
| Částečné výsledky            | Úloha „Vygenerovat knihu“ streamuje částečné výsledky, např. 1) nástin dějové linky, 2) seznam kapitol, 3) každou dokončenou kapitolu. Hostitel může v kterékoli fázi výsledky prohlédnout, úlohu zrušit nebo změnit její směr. | ✅ Oznámení lze „rozšířit“ o částečné výsledky, viz návrhy v PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázek 1:</strong> Diagram znázorňuje, jak agent MCP během dlouhotrvající úlohy streamuje do hostitelské aplikace aktualizace průběhu a částečné výsledky v reálném čase, což uživateli umožňuje sledovat vykonávání v reálném čase.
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

### 2. Možnost obnovení

Agenti musí zvládat přerušení sítě bez problémů:

- Opětovné připojení po odpojení klienta
- Pokračování od místa, kde skončili (opětovné doručení zpráv)

**Podpora MCP**: Streamable HTTP může znovu přehrát uložené události, pokud server poskytuje úložiště událostí. Úložiště `SimpleEventStore` v tomto repozitáři je v paměti, takže se jeho obsah při zastavení serveru ztratí. Příklady klientů SDK 2.x zde pokrývají aktivní připojení; nepersistují ID klientských relací ani neobnovují klientský proces po restartu.

| Funkce      | Případ použití                                                                                                                                                   | Podpora MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Opakované přehrávání událostí | Klient se znovu připojí, zatímco server stále běží, a požádá o události následující po uloženém ID události. | ✅ Streamable HTTP může přehrávat události, pokud je nakonfigurováno úložiště událostí; tento příklad používá úložiště v paměti. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázek 2:</strong> Diagram znázorňuje vzor opakovaného přehrávání událostí na straně serveru. Úložiště v paměti v tomto příkladu nepřežije restart serveru a klient nepersistuje stav relace.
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

### 3. Trvalost

Dlouhotrvající agenti potřebují trvalý stav:

- Výsledky přežijí restart serveru
- Stav lze načíst mimo pásmo
- Sledování průběhu napříč relacemi

**Podpora MCP**: MCP nyní podporuje návratový typ odkazu na prostředek pro volání nástrojů. Jedním z možných současných vzorů je navrhnout nástroj, který vytvoří prostředek a okamžitě vrátí odkaz na něj. Nástroj může na úloze dále pracovat na pozadí a prostředek aktualizovat. Klient pak může zvolit, zda bude stav prostředku pravidelně načítat a získávat tak částečné nebo úplné výsledky (podle toho, jaké aktualizace prostředku server poskytuje), nebo se k prostředku přihlásí k odběru oznámení o aktualizacích.

Jedním omezením je, že pravidelné načítání prostředků nebo odebírání aktualizací může spotřebovávat prostředky a mít dopad při velkém měřítku. Existuje otevřený komunitní návrh (včetně #992), který zkoumá možnost zahrnout webhooky nebo spouštěče, jež může server zavolat a informovat klientskou/hostitelskou aplikaci o aktualizacích.

| Funkce    | Případ použití                                                                                                                                        | Podpora MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Trvalost | Server havaruje během úlohy migrace dat. Výsledky a průběh přežijí restart, klient může zkontrolovat stav a pokračovat z trvalého prostředku. | ✅ Odkazy na prostředky s trvalým úložištěm a oznámeními o stavu |

Dnes se běžně používá vzor, kdy nástroj vytvoří prostředek a okamžitě vrátí odkaz na něj. Nástroj může na úloze pracovat na pozadí, odesílat oznámení o prostředku, která slouží jako aktualizace průběhu nebo obsahují částečné výsledky, a podle potřeby aktualizovat obsah prostředku.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázek 3:</strong> Diagram ukazuje, jak agenti MCP využívají trvalé prostředky a oznámení o stavu k zajištění toho, aby dlouhotrvající úlohy přežily restart serveru. Klienti tak mohou kontrolovat průběh a načítat výsledky i po selhání.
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

### 4. Interakce ve více tazích

Agenti často potřebují během vykonávání další vstup:

- Upřesnění nebo schválení od člověka
- Pomoc AI při složitých rozhodnutích
- Dynamické úpravy parametrů

**Podpora MCP**: Vyžádání vstupu podporuje vstup od člověka. Migrační příručka Agent Framework nedoporučuje nové integrace vzorkování iniciovaného serverem; pokud je potřeba obsah generovaný AI, zavolejte přímo poskytovatele modelu ze serveru.

| Funkce                 | Případ použití                                                                                                                                     | Podpora MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interakce ve více tazích | Agent pro rezervaci cestovních služeb požádá uživatele o potvrzení ceny před dokončením rezervace. | ✅ Vyžádání vstupu od člověka |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázek 4:</strong> Diagram znázorňuje, jak může server MCP během vykonávání požádat o vstup člověka; volání modelu zůstávají odpovědností aplikace/poskytovatele.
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

## Implementace dlouhotrvajících agentů v MCP – přehled kódu

Tento příklad používá MCP Python SDK 2.3.0 se Streamable HTTP. Předvádí oznámení o průběhu a vyžádání vstupu; server obsahuje také úložiště událostí v paměti, které ilustruje opakované přehrávání událostí. Interaktivní klient nepersistuje ID relací ani po restartu procesu neobnovuje relaci.

Konkrétně implementujeme server se dvěma hlavními nástroji agentů:

- **Cestovní agent** – Simuluje službu rezervace cestovních služeb s potvrzením ceny prostřednictvím vyžádání vstupu
- **Výzkumný agent** – Simuluje pracovní postup výzkumu a hlásí, že nevyhledává zdroje ani se nedotazuje modelu

Oba nástroje předvádějí aktualizace průběhu. Cestovní nástroj také prostřednictvím vyžádání vstupu požaduje potvrzení od člověka. Výzkumný nástroj se záměrně vyhýbá vzorkování iniciovanému serverem; produkční servery by měly přímo volat svého poskytovatele modelu.

### Klíčové koncepty implementace

Následující části představují implementaci agenta na straně serveru a zpracování na straně hostitele pro jednotlivé funkce:

#### Streamování a aktualizace průběhu – stav úlohy v reálném čase

Streamování umožňuje agentům poskytovat aktualizace průběhu dlouhotrvajících úloh v reálném čase a informovat uživatele o stavu úlohy a průběžných výsledcích.

**Implementace serveru (agent odesílá oznámení o průběhu):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementace klienta (hostitel přijímá aktualizace průběhu):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Vyžádání vstupu – požadavek na vstup od uživatele

Vyžádání vstupu umožňuje agentům požadovat během vykonávání vstup od uživatele. To je nezbytné pro potvrzení, upřesnění nebo schválení během dlouhotrvajících úloh.

**Implementace serveru (agent požaduje potvrzení):**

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

**Implementace klienta (hostitel poskytuje callback pro vyžádání vstupu):**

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

#### Volání modelu

Výzkumný nástroj v tomto příkladu je ukázkou protokolu, nikoli výzkumníkem s AI: simuluje průběh a výslovně uvádí, že nevyhledával zdroje ani se nedotazoval modelu. Když server potřebuje obsah generovaný modelem, zavolá přímo nakonfigurovaného poskytovatele. Aktuální migrační příručka Agent Framework nedoporučuje nové integrace vzorkování MCP iniciovaného serverem.

#### Opakované přehrávání událostí pomocí úložiště událostí

Server předává `EventStore` do `MCPServer.streamable_http_app`, aby transport mohl znovu přehrát uložené události. `SimpleEventStore` je uloženo v paměti a existuje pouze po dobu běhu serverového procesu. Klienti SDK 2.x v tomto příkladu nepersistují ID relací ani neobnovují relaci po restartu klientského procesu.

**Implementace úložiště událostí (server uchovává stav relace):**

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

Hostitelská aplikace se může znovu připojit a požádat o opakované přehrání, pokud uchovává požadovaný stav transportu. Tento příklad záměrně neimplementuje perzistenci stavu na straně klienta; produkční aplikace by měly používat aktuální životní cyklus SDK a trvalé úložiště úloh, nikoli kopírovat zastaralý vzor se souborem tokenů.

### Organizace kódu

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázek 5:</strong> Architektura systému agentů založeného na MCP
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

**Klíčové soubory:**

- **`server/server.py`** – Server MCP s potvrzením cestovní rezervace, simulovaným výzkumem, aktualizacemi průběhu a volitelným ukládáním událostí
- **`client/client.py`** – Interaktivní klient MCP SDK 2.x využívající aktuální rozhraní Streamable HTTP, průběhu a vyžádání vstupu
- **`client/long_running_client.py`** – Neinteraktivní ukázka oznámení o průběhu
- **`server/event_store.py`** – Implementace úložiště událostí v paměti a SQLite

## Rozšíření na komunikaci více agentů v MCP

Výše uvedenou implementaci lze rozšířit na systémy s více agenty tím, že se posílí schopnosti a rozsah hostitelské aplikace:

- **Inteligentní rozklad úloh**: Hostitel analyzuje složité požadavky uživatele a rozděluje je na dílčí úlohy pro různé specializované agenty
- **Koordinace více serverů**: Hostitel udržuje připojení k více serverům MCP, z nichž každý poskytuje jiné schopnosti agentů
- **Správa stavu úloh**: Hostitel sleduje průběh více souběžných úloh agentů a spravuje závislosti i pořadí
- **Odolnost a opakování pokusů**: Hostitel spravuje selhání, implementuje logiku opakování a přesměrovává úlohy, když jsou agenti nedostupní
- **Syntéza výsledků**: Hostitel kombinuje výstupy od více agentů do ucelených konečných výsledků

Hostitel se z jednoduchého klienta mění v inteligentní orchestrátor, který koordinuje distribuované schopnosti agentů a přitom zachovává stejné základy protokolu MCP.

## Závěr

Nástroje MCP mohou poskytovat průběžné informace a požadovat vstup od uživatele, aniž by přebíraly odpovědnost hostitele za poskytovatele modelu. Stav klienta a serveru udržujte explicitní a pokud má úloha přežít restart procesu, použijte trvalé úložiště.

## Začínáme

Chcete vytvořit vlastní systém agent2agent? Postupujte takto:

### 1. Spuštění ukázky

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Dostupné příkazy v interaktivním režimu:**

- `travel_agent` – Rezervovat cestu s potvrzením ceny prostřednictvím vyžádání vstupu
- `research_agent` – Simulovat pracovní postup výzkumu (nevyhledávají se žádné zdroje ani model)
- `list` – Zobrazit všechny dostupné nástroje
- `help` – Zobrazit podrobnou nápovědu k příkazům
- `quit` – Ukončit klienta

Krátkou ukázku průběhu spusťte v jiném terminálu:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Úložiště událostí v paměti se při zastavení serveru ztratí. Tento příklad po restartu procesu neobnoví klienta.

### 2. Prozkoumejte a rozšiřte

- **Prozkoumejte příklady**: Podívejte se na tento [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Připojte se ke komunitě**: Zapojte se do diskusí o MCP na GitHubu
- **Experimentujte**: Začněte s jednoduchým nástrojem a přidejte oznámení o průběhu, vyžádání vstupu a koordinaci více agentů

To ukazuje, jak MCP umožňuje inteligentní chování agentů při zachování jednoduchosti založené na nástrojích.

Celkově se specifikace protokolu MCP rychle vyvíjí; čtenářům se doporučuje prostudovat oficiální webovou stránku dokumentace, kde najdou nejnovější aktualizace - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->