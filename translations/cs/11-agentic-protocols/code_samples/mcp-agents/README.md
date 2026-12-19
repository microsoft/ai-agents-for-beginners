# Budování systémů komunikace agent–agent pomocí MCP

> Tento příklad používá MCP Python SDK 2.3.0 k předvedení Streamable HTTP, aktualizací průběhu, vyžádání vstupu od člověka a úložiště událostí v paměti. Po restartu procesu nepřetrvává relace klienta. Vzorkování iniciované serverem se nepoužívá; pokud server potřebuje obsah generovaný modelem, připojte přímo poskytovatele modelu.

MCP poskytuje standardní způsob, jak mohou hostitelské aplikace připojovat nástroje a data. Tento příklad se zaměřuje na aktuální vzory SDK pro Streamable HTTP, oznámení o průběhu a vyžádání vstupu. Aktuální pokyny k integraci s Agent Framework najdete v [příručce k migraci na MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Samostatný klient používá `ClientSession` k přímému předvedení zpětných volání průběhu a vyžádání vstupu na úrovni protokolu. To se liší od předání nízkoúrovňové relace nástroji MCP v Agent Framework; pro nástroje MCP spravované frameworkem použijte vysokoúrovňový `mcp.Client` životní cyklus popsaný v příručce k migraci.

## Mylná představa o agentech a/nástrojích

S tím, jak stále více vývojářů zkoumá nástroje s agentním chováním (které běží dlouhou dobu, mohou během provádění vyžadovat další vstup atd.), se často mylně předpokládá, že MCP je nevhodné především proto, že se rané příklady jeho primitivu nástrojů zaměřovaly na jednoduché vzory požadavek–odpověď.

Nástroje MCP mohou podporovat dlouhotrvající agentní chování, pokud hostitel i server implementují příslušné funkce protokolu:

- **Streamování a částečné výsledky**: Aktualizace průběhu v reálném čase během provádění
- **Přehrání událostí**: Server může pro podporované scénáře opětovného připojení poskytnout úložiště událostí; úložiště v tomto příkladu je v paměti a není trvalé.
- **Trvalost**: Trvalé prostředky mohou uchovávat stav úlohy i po restartu serveru, pokud jsou podloženy trvalým úložištěm.
- **Více tahů**: Vyžádání vstupu umožňuje serveru požádat o lidský vstup. Pro obsah generovaný modelem volejte přímo poskytovatele místo zavádění nových integrací vzorkování iniciovaného serverem.

Tyto funkce lze kombinovat a vytvářet tak komplexní agentní aplikace i aplikace s více agenty, které jsou všechny nasazeny nad protokolem MCP.

Pro účely tohoto textu budeme za agenta považovat „nástroj“ dostupný na serveru MCP. To předpokládá existenci hostitelské aplikace, která implementuje klienta MCP, naváže relaci se serverem MCP a může agenta volat.

## Co dělá nástroj MCP „agentním“?

Než se pustíme do implementace, ujasněme si, jaké infrastrukturní možnosti jsou potřeba k podpoře dlouhotrvajících agentů.

> Agenta definujeme jako entitu, která může po delší dobu pracovat autonomně a zvládat komplexní úlohy, jež mohou vyžadovat více interakcí nebo úpravy na základě zpětné vazby v reálném čase.

### 1. Streamování a částečné výsledky

Tradiční vzory požadavek–odpověď pro dlouhotrvající úlohy nefungují. Agenti musí poskytovat:

- Aktualizace průběhu v reálném čase
- Průběžné výsledky

**Podpora MCP**: Oznámení o aktualizaci prostředku umožňují streamovat částečné výsledky, vyžadují však pečlivý návrh, aby nedocházelo ke konfliktům s modelem požadavek/–odpověď 1:1 v JSON-RPC.

| Funkce                    | Případ použití                                                                                                                                                                       | Podpora MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Aktualizace průběhu v reálném čase | Uživatel zadá úlohu migrace kódové základny. Agent streamuje průběh: „10 % – Analýza závislostí... 25 % – Převod souborů TypeScript... 50 % – Aktualizace importů...“          | ✅ Oznámení o průběhu                                                                  |
| Částečné výsledky            | Úloha „Vygeneruj knihu“ streamuje částečné výsledky, například: 1) osnova dějové linie, 2) seznam kapitol, 3) každá dokončená kapitola. Hostitel může v kterékoli fázi výsledky prohlížet, úlohu zrušit nebo změnit její směr. | ✅ Oznámení lze „rozšířit“ o částečné výsledky; viz návrhy v PR 383 a 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázek 1:</strong> Tento diagram znázorňuje, jak agent MCP během dlouhotrvající úlohy streamuje hostitelské aplikaci aktualizace průběhu a částečné výsledky v reálném čase, takže uživatel může sledovat provádění.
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

### 2. Obnovení po přerušení

Agenti musí spolehlivě zvládat přerušení sítě:

- Znovu se připojit po (odpojení) klienta
- Pokračovat tam, kde skončili (opětovné doručení zprávy)

**Podpora MCP**: Streamable HTTP může přehrát uložené události, pokud server poskytne jejich úložiště. Úložiště v tomto repozitáři `SimpleEventStore` je v paměti, takže se jeho obsah při zastavení serveru ztratí. Příklady klienta SDK 2.x zde pokrývají aktivní připojení; neukládají ID relací klienta ani neobnovují klientský proces po restartu.

| Funkce      | Případ použití                                                                                                                                                   | Podpora MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Přehrání událostí | Klient se znovu připojí, zatímco server stále běží, a vyžádá si události následující po uloženém ID události. | ✅ Streamable HTTP může přehrát události, pokud je nakonfigurováno úložiště událostí; tento příklad používá úložiště v paměti. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázek 2:</strong> Tento diagram znázorňuje vzor přehrání událostí na straně serveru. Úložiště v paměti použité v příkladu nepřežije restart serveru a klient neuchovává stav relace.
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

- Výsledky se zachovají i po restartu serveru
- Stav lze načíst nezávisle na původní relaci
- Sledování průběhu napříč relacemi

**Podpora MCP**: MCP nyní podporuje návratový typ volání nástroje s odkazem na prostředek. Jedním z možných vzorů je navrhnout nástroj, který vytvoří prostředek a okamžitě vrátí odkaz na něj. Nástroj může na úloze dál pracovat na pozadí a prostředek aktualizovat. Klient se pak může rozhodnout stav prostředku průběžně načítat a získávat částečné nebo úplné výsledky (podle toho, jaké aktualizace prostředku server poskytuje) nebo se přihlásit k odběru oznámení o jeho aktualizacích.

Jedním omezením je, že načítání prostředků nebo odběr aktualizací mohou spotřebovávat prostředky a mít důsledky při velkém měřítku. Existuje otevřený komunitní návrh (včetně návrhu #992) který zkoumá možnost zahrnout webhooky nebo spouštěče, jež může server zavolat a upozornit tak klientskou/hostitelskou aplikaci na aktualizace.

| Funkce    | Případ použití                                                                                                                                        | Podpora MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Trvalost | Server během úlohy migrace dat havaruje. Výsledky a průběh přežijí restart a klient může zkontrolovat stav a pokračovat pomocí trvalého prostředku. | ✅ Odkazy na prostředky s trvalým úložištěm a oznámeními o stavu |

Běžným vzorem je navrhnout nástroj, který vytvoří prostředek a okamžitě vrátí odkaz na něj. Nástroj může na úloze pracovat na pozadí, odesílat oznámení o prostředku, která slouží jako aktualizace průběhu nebo obsahují částečné výsledky, a podle potřeby aktualizovat obsah prostředku.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázek 3:</strong> Tento diagram ukazuje, jak agenti MCP využívají trvalé prostředky a oznámení o stavu, aby dlouhotrvající úlohy přežily restart serveru a klienti mohli kontrolovat průběh a načítat výsledky i po selhání.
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

### 4. Interakce s více tahy

Agenti často potřebují během provádění další vstup:

- Upřesnění nebo schválení od člověka
- Pomoc AI při složitých rozhodnutích
- Dynamické úpravy parametrů

**Podpora MCP**: Vyžádání vstupu podporuje lidský vstup. Příručka k migraci Agent Framework nedoporučuje zavádět nové integrace vzorkování MCP iniciovaného serverem; pokud je potřeba obsah generovaný AI, volejte model přímo od poskytovatele na straně serveru.

| Funkce                 | Případ použití                                                                                                                                     | Podpora MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interakce s více tahy | Agent pro rezervaci cestovních služeb si před dokončením transakce vyžádá od uživatele potvrzení ceny. | ✅ Vyžádání lidského vstupu |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázek 4:</strong> Tento diagram znázorňuje, jak může server MCP během provádění požádat o lidský vstup; volání modelu zůstávají odpovědností/poskytovatele aplikace.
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

Tento příklad používá MCP Python SDK 2.3.0 se Streamable HTTP. Předvádí oznámení o průběhu a vyžádání vstupu; server obsahuje také úložiště událostí v paměti, které ilustruje přehrávání událostí. Interaktivní klient neuchovává ID relací ani po restartu procesu nepokračuje.

Konkrétně implementujeme server se dvěma hlavními nástroji agentů:

- **Agent pro cestování** - Simuluje službu rezervace cestovních služeb s potvrzením ceny prostřednictvím vyžádání vstupu
- **Agent pro výzkum** - Simuluje výzkumný pracovní postup a uvádí, že neprohledává zdroje ani nevolá model

Oba nástroje předvádějí aktualizace průběhu. Nástroj pro cestování navíc žádá o potvrzení člověka prostřednictvím vyžádání vstupu. Výzkumný nástroj záměrně nepoužívá vzorkování iniciované serverem; produkční servery by měly volat přímo svého poskytovatele modelu.

### Klíčové koncepty implementace

Následující části ukazují implementaci agenta na straně serveru a zpracování na straně hostitelského klienta pro jednotlivé funkce:

#### Streamování a aktualizace průběhu – stav úlohy v reálném čase

Streamování umožňuje agentům během dlouhotrvajících úloh poskytovat aktualizace průběhu v reálném čase a informovat uživatele o stavu úlohy a průběžných výsledcích.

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

#### Vyžádání vstupu – žádost o vstup uživatele

Vyžádání vstupu umožňuje agentům požádat uživatele o vstup během provádění. Je to nezbytné pro potvrzení, upřesnění nebo schválení v průběhu dlouhotrvajících úloh.

**Implementace serveru (agent žádá o potvrzení):**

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

**Implementace klienta (hostitel poskytuje zpětné volání pro vyžádání vstupu):**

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

Výzkumný nástroj v tomto příkladu je ukázkou protokolu, nikoli výzkumníkem s AI: simuluje průběh a výslovně uvádí, že neprohledal zdroje ani nevolal model. Pokud server potřebuje obsah generovaný modelem, volejte přímo jeho nakonfigurovaného poskytovatele. Aktuální příručka k migraci Agent Framework nedoporučuje zavádět nové integrace vzorkování MCP iniciovaného serverem.

#### Přehrávání událostí pomocí úložiště událostí

Server předává `EventStore` do `MCPServer.streamable_http_app` aby transport mohl přehrát uložené události. `SimpleEventStore` je v paměti a existuje pouze po dobu běhu serverového procesu. Klienti SDK 2.x v tomto příkladu neuchovávají ID relací ani po restartu klientského procesu nepokračují.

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

Hostitelská aplikace se může znovu připojit a vyžádat si přehrání, pokud uchovává potřebný stav transportu. Tento příklad záměrně neimplementuje uchovávání stavu na straně klienta; produkční aplikace by měly používat aktuální životní cyklus SDK a trvalé úložiště úloh, nikoli kopírovat zastaralý vzor se souborem tokenu.

### Struktura kódu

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

- **`server/server.py`** - Server MCP s potvrzováním cestovních rezervací, simulovaným výzkumem, aktualizacemi průběhu a volitelným úložištěm událostí
- **`client/client.py`** - Interaktivní klient MCP SDK 2.x využívající aktuální rozhraní Streamable HTTP, průběhu a vyžádání vstupu
- **`client/long_running_client.py`** - Neinteraktivní ukázka oznámení o průběhu
- **`server/event_store.py`** - Implementace úložiště událostí v paměti a v SQLite

## Rozšíření na komunikaci více agentů v MCP

Výše uvedenou implementaci lze rozšířit na systémy s více agenty tím, že se rozšíří schopnosti a rozsah hostitelské aplikace:

- **Inteligentní rozklad úloh**: Hostitel analyzuje složité požadavky uživatelů a rozděluje je na dílčí úlohy pro různé specializované agenty
- **Koordinace více serverů**: Hostitel udržuje připojení k několika serverům MCP, z nichž každý nabízí jiné schopnosti agentů
- **Správa stavu úloh**: Hostitel sleduje průběh několika souběžných úloh agentů, řídí jejich závislosti a pořadí
- **Odolnost a opakování pokusů**: Hostitel spravuje selhání, implementuje logiku opakování pokusů a přesměrovává úlohy, když jsou agenti nedostupní
- **Syntéza výsledků**: Hostitel kombinuje výstupy od více agentů do soudržných konečných výsledků

Hostitel se mění z jednoduchého klienta na inteligentního orchestrátora, který koordinuje distribuované schopnosti agentů a přitom zachovává stejný základ v protokolu MCP.

## Závěr

Nástroje MCP mohou zpřístupňovat průběh a vyžádat si vstup uživatele, aniž by přebíraly odpovědnost hostitele za poskytovatele modelu. Jasně vymezte stav klienta/a serveru a použijte trvalé úložiště, pokud má úloha přežít restart procesu.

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

- `travel_agent` - Rezervovat cestu s potvrzením ceny prostřednictvím vyžádání vstupu
- `research_agent` - Simulovat výzkumný pracovní postup (neprohledávají se žádné zdroje ani nevolá model)
- `list` - Zobrazit všechny dostupné nástroje
- `help` - Zobrazit podrobnou nápovědu k příkazům
- `quit` - Ukončit klienta

Krátkou ukázku průběhu spustíte v dalším terminálu takto:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Úložiště událostí v paměti se při zastavení serveru ztratí. Příklad po restartu procesu neobnoví klienta.

### 2. Prozkoumání a rozšíření

- **Prozkoumejte příklady**: Podívejte se na tento [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Připojte se ke komunitě**: Zapojte se do diskusí o MCP na GitHubu
- **Experimentujte**: Začněte jednoduchým nástrojem a přidejte oznámení o průběhu, vyžádání vstupu a koordinaci více agentů

To ukazuje, jak MCP umožňuje inteligentní chování agentů a zároveň zachovává jednoduchost založenou na nástrojích.

Celkově se specifikace protokolu MCP rychle vyvíjí; čtenáře vybízíme, aby si nejnovější aktualizace ověřil na oficiálním webu dokumentace - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->