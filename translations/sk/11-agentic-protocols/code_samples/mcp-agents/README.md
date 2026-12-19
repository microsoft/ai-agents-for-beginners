# Budovanie systémov komunikácie agent-agent pomocou MCP

> Tento príklad používa MCP Python SDK 2.3.0 na ukážku Streamable HTTP, aktualizácií priebehu, vyžiadania vstupu od človeka a úložiska udalostí v pamäti. Po reštarte procesu neuchováva relácie klienta. Vzorkovanie iniciované serverom sa nepoužíva; ak server potrebuje obsah generovaný modelom, pripojte priamo poskytovateľa modelu.

MCP poskytuje štandardný spôsob, ako môžu hostitelia využívať nástroje a dáta. Táto ukážka sa zameriava na aktuálne vzory SDK pre Streamable HTTP, oznámenia o priebehu a vyžiadanie vstupu. Aktuálne pokyny na integráciu s Agent Framework nájdete v dokumente [sprievodca migráciou MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Samostatný klient používa `ClientSession` na priamu ukážku priebehu na úrovni protokolu a spätných volaní na vyžiadanie vstupu. Toto sa líši od vloženia nízkoúrovňovej relácie do nástroja MCP pre Agent Framework; pre nástroje MCP spravované frameworkom použite vysokoúrovňový `mcp.Client` životný cyklus opísaný v sprievodcovi migráciou.

## Mylná predstava o agentoch/a nástrojoch

Keďže čoraz viac vývojárov skúma nástroje s agentickým správaním (bežia dlho, môžu počas vykonávania vyžadovať ďalšie vstupy atď.), častou mylnou predstavou je, že MCP je nevhodné najmä preto, že prvé príklady primitívu nástrojov sa zameriavali na jednoduché vzory požiadavka–odpoveď.

Nástroje MCP môžu podporovať dlhodobé správanie agentov, ak hostiteľ a server implementujú príslušné funkcie protokolu:

- **Streamovanie a čiastkové výsledky**: Aktualizácie priebehu v reálnom čase počas vykonávania
- **Opätovné prehrávanie udalostí**: Server môže poskytovať úložisko udalostí pre podporované scenáre opätovného pripojenia; úložisko v tejto ukážke je v pamäti a nie je trvalé.
- **Trvácnosť**: Trvalé zdroje môžu uchovávať stav úlohy aj po reštarte servera, ak sú podložené trvalým úložiskom.
- **Viacnásobná interakcia**: Vyžiadanie vstupu umožňuje serveru požiadať o vstup človeka. Ak potrebujete obsah generovaný modelom, zavolajte priamo poskytovateľa namiesto vytvárania nových integrácií vzorkovania iniciovaného serverom.

Tieto funkcie možno kombinovať na podporu zložitých agentických a multiagentových aplikácií, ktoré všetky využívajú protokol MCP.

Na účely tohto textu budeme agenta označovať ako „nástroj“ dostupný na serveri MCP. Predpokladá sa tým existencia hostiteľskej aplikácie, ktorá implementuje klienta MCP, nadviaže reláciu so serverom MCP a môže agenta zavolať.

## Čo robí nástroj MCP „agentickým“?

Skôr než prejdeme k implementácii, ujasnime si, aké infraštruktúrne možnosti sú potrebné na podporu dlho bežiacich agentov.

> Agenta definujeme ako entitu schopnú dlhodobo autonómne fungovať a zvládať zložité úlohy, ktoré môžu vyžadovať viacero interakcií alebo úpravy na základe spätnej väzby v reálnom čase.

### 1. Streamovanie a čiastkové výsledky

Tradičné vzory požiadavka–odpoveď nie sú vhodné pre dlho bežiace úlohy. Agenti musia poskytovať:

- Aktualizácie priebehu v reálnom čase
- Priebežné výsledky

**Podpora MCP**: Oznámenia o aktualizácii zdrojov umožňujú streamovať čiastkové výsledky, no vyžaduje si to starostlivý návrh, aby sa predišlo konfliktom s modelom požiadavka/– odpoveď 1:1 protokolu JSON-RPC.

| Funkcia                    | Prípad použitia                                                                                                                                                                       | Podpora MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Aktualizácie priebehu v reálnom čase | Používateľ zadá úlohu migrácie kódovej základne. Agent streamuje priebeh: „10 % – Analýza závislostí... 25 % – Konverzia súborov TypeScript... 50 % – Aktualizácia importov...“          | ✅ Oznámenia o priebehu                                                                  |
| Čiastkové výsledky            | Úloha „Vygenerovať knihu“ streamuje čiastkové výsledky, napr. 1) osnova dejovej línie, 2) zoznam kapitol, 3) každá kapitola po dokončení. Hostiteľ môže v ktorejkoľvek fáze výsledky skontrolovať, zrušiť úlohu alebo zmeniť jej smerovanie. | ✅ Oznámenia možno „rozšíriť“ o čiastkové výsledky; pozrite návrhy v PR 383 a 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázok 1:</strong> Diagram znázorňuje, ako agent MCP počas dlho bežiacej úlohy streamuje hostiteľskej aplikácii aktualizácie priebehu v reálnom čase a čiastkové výsledky, vďaka čomu môže používateľ priebeh sledovať v reálnom čase.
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

### 2. Obnovenie po prerušení

Agenti musia vedieť správne zvládať výpadky siete:

- Opätovné pripojenie po (odpojení) klienta
- Pokračovanie tam, kde sa skončilo (opätovné doručenie správy)

**Podpora MCP**: Streamable HTTP dokáže opätovne prehrať uložené udalosti, ak server poskytuje úložisko udalostí. Úložisko v tomto repozitári `SimpleEventStore` je v pamäti, takže jeho obsah sa po zastavení servera stratí. Príklady klienta pre SDK 2.x uvedené tu sa týkajú aktívnych pripojení; neuchovávajú ID relácií klienta ani neobnovujú klientsky proces po reštarte.

| Funkcia      | Prípad použitia                                                                                                                                                   | Podpora MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Opätovné prehrávanie udalostí | Klient sa znova pripojí, kým server stále beží, a vyžiada si udalosti nasledujúce po uloženom ID udalosti. | ✅ Streamable HTTP dokáže opätovne prehrať udalosti, ak je nakonfigurované úložisko udalostí; táto ukážka používa úložisko v pamäti. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázok 2:</strong> Diagram znázorňuje vzor opätovného prehrávania udalostí na strane servera. Úložisko v pamäti použité v ukážke neprežije reštart servera a klient neuchováva stav relácie.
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

### 3. Trvácnosť

Dlho bežiaci agenti potrebujú trvalý stav:

- Výsledky zostanú zachované aj po reštarte servera
- Stav možno získať mimo pásma
- Sledovanie priebehu naprieč reláciami

**Podpora MCP**: MCP teraz podporuje typ návratovej hodnoty nástroja – odkaz na zdroj. Jedným z možných vzorov je navrhnúť nástroj tak, aby vytvoril zdroj a okamžite vrátil odkaz naň. Nástroj môže naďalej spracúvať úlohu na pozadí a aktualizovať zdroj. Klient sa potom môže rozhodnúť, či bude stav tohto zdroja pravidelne zisťovať a získavať čiastkové alebo úplné výsledky (podľa toho, aké aktualizácie zdrojov poskytuje server,) alebo sa prihlásiť na odber oznámení o aktualizácii zdroja.

Jedným z obmedzení je, že pravidelné zisťovanie stavu zdrojov alebo odber aktualizácií môže spotrebúvať prostriedky, čo má pri veľkom rozsahu dôsledky. V komunite sa diskutuje o otvorenom návrhu (ktorý okrem iného #992) skúma možnosť použitia webhookov alebo spúšťačov, ktorými by server mohol informovať klienta/v hostiteľskej aplikácii o aktualizáciách.

| Funkcia    | Prípad použitia                                                                                                                                        | Podpora MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Trvácnosť | Server počas úlohy migrácie dát havaruje. Výsledky a priebeh zostanú zachované po reštarte a klient môže skontrolovať stav a pokračovať pomocou trvalého zdroja. | ✅ Odkazy na zdroje s trvalým úložiskom a oznámeniami o stave |

Dnes je bežným vzorom navrhnúť nástroj tak, aby vytvoril zdroj a okamžite vrátil odkaz naň. Nástroj môže úlohu spracúvať na pozadí, odosielať oznámenia o zdroji, ktoré slúžia ako aktualizácie priebehu alebo obsahujú čiastkové výsledky, a podľa potreby aktualizovať obsah zdroja.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázok 3:</strong> Diagram znázorňuje, ako agenti MCP využívajú trvalé zdroje a oznámenia o stave, aby dlho bežiace úlohy prežili reštart servera a klienti mohli kontrolovať priebeh a získavať výsledky aj po zlyhaniach.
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

### 4. Viacnásobné interakcie

Agenti často potrebujú ďalší vstup počas vykonávania:

- Objasnenie alebo schválenie od človeka
- Pomoc AI pri zložitých rozhodnutiach
- Dynamické úpravy parametrov

**Podpora MCP**: Vyžiadanie vstupu podporuje vstup od človeka. Sprievodca migráciou Agent Framework označuje nové integrácie vzorkovania MCP iniciovaného serverom za zastarané; ak server potrebuje obsah generovaný AI, zavolajte priamo poskytovateľa modelu.

| Funkcia                 | Prípad použitia                                                                                                                                     | Podpora MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Viacnásobné interakcie | Agent na rezerváciu ciest si pred dokončením rezervácie vyžiada od používateľa potvrdenie ceny. | ✅ Vyžiadanie vstupu od človeka |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázok 4:</strong> Diagram znázorňuje, ako môže server MCP počas vykonávania požiadať o vstup človeka; volania modelu zostávajú zodpovednosťou/poskytovateľa aplikácie.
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

## Implementácia dlho bežiacich agentov v MCP – prehľad kódu

Táto ukážka používa MCP Python SDK 2.3.0 so Streamable HTTP. Predvádza oznámenia o priebehu a vyžiadanie vstupu; server obsahuje aj úložisko udalostí v pamäti na ukážku ich opätovného prehrávania. Interaktívny klient neuchováva ID relácií ani neobnoví činnosť po reštarte procesu.

Konkrétne implementujeme server s dvoma hlavnými nástrojmi agenta:

- **Agent pre cestovanie** - Simuluje službu rezervácie ciest s potvrdením ceny prostredníctvom vyžiadania vstupu
- **Agent pre výskum** - Simuluje výskumný postup a uvádza, že nevyhľadáva zdroje ani neoslovuje model

Oba nástroje predvádzajú aktualizácie priebehu. Nástroj na cestovanie navyše prostredníctvom vyžiadania vstupu žiada o potvrdenie od človeka. Výskumný nástroj zámerne nepoužíva vzorkovanie iniciované serverom; produkčné servery by mali priamo volať poskytovateľa modelu.

### Kľúčové koncepty implementácie

Nasledujúce časti ukazujú implementáciu agenta na strane servera a spracovanie na strane hostiteľského klienta pre jednotlivé funkcie:

#### Streamovanie a aktualizácie priebehu – stav úlohy v reálnom čase

Streamovanie umožňuje agentom poskytovať počas dlho bežiacich úloh aktualizácie priebehu v reálnom čase, vďaka čomu sú používatelia informovaní o stave úlohy a priebežných výsledkoch.

**Implementácia servera (agent odosiela oznámenia o priebehu):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementácia klienta (hostiteľ prijíma aktualizácie priebehu):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Vyžiadanie vstupu – požiadanie o vstup používateľa

Vyžiadanie vstupu umožňuje agentom požiadať používateľa o vstup počas vykonávania. Je to nevyhnutné na získanie potvrdení, objasnení alebo schválení pri dlho bežiacich úlohách.

**Implementácia servera (agent žiada o potvrdenie):**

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

**Implementácia klienta (hostiteľ poskytuje spätné volanie na vyžiadanie vstupu):**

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

#### Volania modelu

Výskumný nástroj v tejto ukážke slúži na demonštráciu protokolu, nejde o výskumníka s AI: simuluje priebeh a výslovne uvádza, že nevyhľadával zdroje ani neoslovil model. Ak server potrebuje obsah generovaný modelom, zavolá priamo nakonfigurovaného poskytovateľa. Aktuálny sprievodca migráciou Agent Framework označuje nové integrácie vzorkovania MCP iniciovaného serverom za zastarané.

#### Opätovné prehrávanie udalostí pomocou úložiska udalostí

Server odovzdáva `EventStore` do `MCPServer.streamable_http_app` aby prenosová vrstva mohla opätovne prehrať uložené udalosti. `SimpleEventStore` je v pamäti a existuje iba počas životnosti procesu servera. Klienti SDK 2.x v tejto ukážke neuchovávajú ID relácií ani neobnovia činnosť po reštarte klientskeho procesu.

**Implementácia úložiska udalostí (server uchováva stav relácie):**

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

Hostiteľská aplikácia sa môže znova pripojiť a vyžiadať opätovné prehrávanie, ak si uchová požadovaný stav prenosu. Táto ukážka zámerne neimplementuje uchovávanie stavu na strane klienta; produkčné aplikácie by mali používať aktuálny životný cyklus SDK a trvalé úložisko úloh namiesto kopírovania zastaraného vzoru so súborom tokenov.

### Organizácia kódu

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázok 5:</strong> Architektúra agentového systému založeného na MCP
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

**Kľúčové súbory:**

- **`server/server.py`** - Server MCP s potvrdením cestovania, simulovaným výskumom, aktualizáciami priebehu a voliteľným úložiskom udalostí
- **`client/client.py`** - Interaktívny klient MCP SDK 2.x využívajúci aktuálne rozhrania Streamable HTTP, priebehu a vyžiadania vstupu
- **`client/long_running_client.py`** - Neinteraktívna ukážka oznámení o priebehu
- **`server/event_store.py`** - Implementácie úložiska udalostí v pamäti a SQLite

## Rozšírenie na komunikáciu viacerých agentov v MCP

Vyššie uvedenú implementáciu možno rozšíriť na systémy viacerých agentov vylepšením inteligencie a rozsahu hostiteľskej aplikácie:

- **Inteligentný rozklad úloh**: Hostiteľ analyzuje zložité požiadavky používateľa a rozdelí ich na čiastkové úlohy pre rôznych špecializovaných agentov
- **Koordinácia viacerých serverov**: Hostiteľ udržiava spojenia s viacerými servermi MCP, pričom každý sprístupňuje iné schopnosti agentov
- **Správa stavu úloh**: Hostiteľ sleduje priebeh viacerých súbežných úloh agentov a spravuje závislosti a ich poradie
- **Odolnosť a opakovanie pokusov**: Hostiteľ spravuje zlyhania, implementuje logiku opakovania pokusov a presmeruje úlohy, keď agenti nie sú dostupní
- **Zlúčenie výsledkov**: Hostiteľ spája výstupy viacerých agentov do ucelených konečných výsledkov

Hostiteľ sa mení z jednoduchého klienta na inteligentný orchestrátor, ktorý koordinuje distribuované schopnosti agentov a zároveň zachováva rovnaký základ protokolu MCP.

## Záver

Nástroje MCP môžu sprístupňovať priebeh a žiadať o vstup používateľa bez toho, aby preberali zodpovednosť hostiteľa za poskytovateľov modelov. Stav klienta/a servera výslovne oddeľte a použite trvalé úložisko, ak má úloha prežiť reštart procesu.

## Začíname

Chcete vytvoriť vlastný systém agent-agent? Postupujte podľa týchto krokov:

### 1. Spustite ukážku

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Dostupné príkazy v interaktívnom režime:**

- `travel_agent` - Rezervovať cestu s potvrdením ceny prostredníctvom vyžiadania vstupu
- `research_agent` - Simulovať výskumný postup (nevyhľadávajú sa zdroje ani sa neoslovuje model)
- `list` - Zobraziť všetky dostupné nástroje
- `help` - Zobraziť podrobnú pomoc k príkazom
- `quit` - Ukončiť klienta

Spustite krátku ukážku priebehu v inom termináli pomocou príkazu:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Úložisko udalostí v pamäti sa po zastavení servera stratí. Ukážka neobnoví klienta po reštarte procesu.

### 2. Preskúmajte a rozšírte

- **Preskúmajte príklady**: Pozrite si tento projekt: [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Pridajte sa ku komunite**: Zapojte sa do diskusií o MCP na GitHube
- **Experimentujte**: Začnite s jednoduchým nástrojom a pridajte oznámenia o priebehu, vyžiadanie vstupu a koordináciu viacerých agentov

Toto demonštruje, ako MCP umožňuje inteligentné správanie agentov a zároveň zachováva jednoduchosť založenú na nástrojoch.

Celkovo sa špecifikácia protokolu MCP rýchlo vyvíja; čitateľovi odporúčame pozrieť si oficiálnu webovú stránku dokumentácie, kde nájde najnovšie aktualizácie - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->