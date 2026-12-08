# Budovanie systémov komunikácie agent-agent pomocou MCP

> Tento príklad používa MCP Python SDK 2.3.0 na ukážku Streamable HTTP, aktualizácií priebehu, vyžiadania vstupu od človeka a úložiska udalostí v pamäti. Po reštartovaní procesu neuchováva relácie klienta. Vzorkovanie iniciované serverom sa nepoužíva; keď server potrebuje obsah vygenerovaný modelom, pripojte priamo poskytovateľa modelu.

MCP poskytuje štandardný spôsob, akým sa hostiteľské aplikácie pripájajú k nástrojom a dátam. Táto ukážka sa zameriava na aktuálne vzory SDK pre Streamable HTTP, oznámenia o priebehu a vyžiadanie vstupu. Aktuálne pokyny na integráciu s Agent Framework nájdete v [príručke na migráciu MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Samostatný klient používa `ClientSession` na priamu ukážku volaní spätného volania pre priebeh a vyžiadanie vstupu na úrovni protokolu. To sa líši od vloženia nízkoúrovňovej relácie do nástroja MCP Agent Framework; pri nástrojoch MCP spravovaných frameworkom použite životný cyklus vyššej úrovne `mcp.Client` opísaný v príručke na migráciu.

## Mylná predstava o agentoch a nástrojoch

Keďže čoraz viac vývojárov skúma nástroje s agentickým správaním (dlho bežia, môžu počas vykonávania vyžadovať ďalší vstup atď.), častou mylnou predstavou je, že MCP je nevhodné predovšetkým preto, že prvé príklady jeho primitívnych nástrojov sa zameriavali na jednoduché vzory požiadavka-odpoveď.

Nástroje MCP môžu podporovať dlhotrvajúce správanie agentov, ak hostiteľská aplikácia a server implementujú príslušné funkcie protokolu:

- **Streamovanie a čiastočné výsledky**: Aktualizácie priebehu v reálnom čase počas vykonávania
- **Opakovanie udalostí**: Server môže poskytovať úložisko udalostí pre podporované postupy opätovného pripojenia; úložisko v tejto ukážke je v pamäti a nie je trvalé.
- **Trvalosť**: Trvalé zdroje môžu uchovávať stav úlohy aj po reštartovaní servera, ak sú založené na trvalom úložisku.
- **Viacero ťahov**: Vyžiadanie vstupu umožňuje serveru požiadať o vstup od človeka. Ak treba obsah vygenerovaný modelom, zavolajte priamo poskytovateľa namiesto spúšťania nových integrácií vzorkovania iniciovaného serverom.

Tieto funkcie možno kombinovať a vytvárať tak komplexné agentické aplikácie a aplikácie s viacerými agentmi, všetky nasadené na protokole MCP.

Na účely tejto príručky budeme agenta označovať ako „nástroj“, ktorý je k dispozícii na serveri MCP. To predpokladá existenciu hostiteľskej aplikácie, ktorá implementuje klienta MCP, vytvorí reláciu so serverom MCP a dokáže agenta zavolať.

## Čo robí nástroj MCP „agentickým“?

Skôr než sa pustíme do implementácie, určme, aké možnosti infraštruktúry sú potrebné na podporu dlho bežiacich agentov.

> Agenta definujeme ako entitu, ktorá dokáže pracovať autonómne počas dlhšieho času a zvládať komplexné úlohy, ktoré môžu vyžadovať viacero interakcií alebo úprav na základe spätnej väzby v reálnom čase.

### 1. Streamovanie a čiastočné výsledky

Tradičné vzory požiadavka-odpoveď nefungujú pri dlho bežiacich úlohách. Agenti musia poskytovať:

- Aktualizácie priebehu v reálnom čase
- Priebežné výsledky

**Podpora MCP**: Oznámenia o aktualizácii zdrojov umožňujú streamovať čiastočné výsledky, vyžaduje si to však dôkladný návrh, aby sa predišlo konfliktom s modelom požiadavka/odpoveď 1:1 v JSON-RPC.

| Funkcia                    | Prípad použitia                                                                                                                                                                | Podpora MCP                                                                               |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Aktualizácie priebehu v reálnom čase | Používateľ zadá úlohu migrácie kódovej základne. Agent streamuje priebeh: „10 % – Analýza závislostí... 25 % – Konverzia súborov TypeScript... 50 % – Aktualizácia importov...“ | ✅ Oznámenia o priebehu                                                                  |
| Čiastočné výsledky            | Pri úlohe „Vytvor knihu“ sa streamujú čiastočné výsledky, napr. 1) Náčrt deja, 2) Zoznam kapitol, 3) Každá dokončená kapitola. Hostiteľská aplikácia môže v ktorejkoľvek fáze skontrolovať priebeh, zrušiť úlohu alebo ju presmerovať. | ✅ Oznámenia možno „rozšíriť“ o čiastočné výsledky; pozrite si návrhy v PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázok 1:</strong> Diagram znázorňuje, ako agent MCP streamuje aktualizácie priebehu v reálnom čase a čiastočné výsledky do hostiteľskej aplikácie počas dlho bežiacej úlohy, čo používateľovi umožňuje sledovať vykonávanie v reálnom čase.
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

Agenti musia zvládať prerušenia siete bez problémov:

- Opätovné pripojenie po odpojení (klienta)
- Pokračovanie od miesta, kde skončili (opätovné doručenie správ)

**Podpora MCP**: Streamable HTTP môže znova prehrať uložené udalosti, ak server poskytne úložisko udalostí. Úložisko `SimpleEventStore` v tomto repozitári je v pamäti, takže po zastavení servera sa jeho obsah stratí. Príklady klienta SDK 2.x v tomto dokumente pokrývajú aktívne pripojenia; neuchovávajú identifikátory relácií klienta ani neobnovujú proces klienta po reštarte.

| Funkcia      | Prípad použitia                                                                                                                                                  | Podpora MCP                                                                 |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Opakovanie udalostí | Klient sa znova pripojí, kým server stále beží, a požiada o udalosti nasledujúce po uloženom ID udalosti. | ✅ Streamable HTTP môže znova prehrať udalosti, ak je nakonfigurované úložisko udalostí; táto ukážka používa úložisko v pamäti. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázok 2:</strong> Tento diagram znázorňuje vzor opakovania udalostí na strane servera. Úložisko v pamäti použité v ukážke neprežije reštart servera a klient neuchováva stav relácie.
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

### 3. Trvalosť

Dlho bežiaci agenti potrebujú trvalý stav:

- Výsledky prežijú reštart servera
- Stav možno získať mimo pôvodného kanála
- Sledovanie priebehu naprieč reláciami

**Podpora MCP**: MCP teraz podporuje návratový typ odkazu na zdroj pre volania nástrojov. Jedným z možných vzorov je v súčasnosti navrhnúť nástroj tak, aby vytvoril zdroj a okamžite vrátil odkaz naň. Nástroj môže naďalej riešiť úlohu na pozadí a aktualizovať zdroj. Klient sa môže rozhodnúť, či bude stav tohto zdroja pravidelne zisťovať, aby získal čiastočné alebo úplné výsledky (podľa toho, aké aktualizácie zdroja poskytuje server), alebo sa prihlási na odber oznámení o jeho aktualizácii.

Jedným z obmedzení je, že zisťovanie zdrojov alebo prihlasovanie na odber ich aktualizácií môže spotrebúvať prostriedky, čo má pri veľkom rozsahu dôsledky. Existuje otvorený komunitný návrh (vrátane #992), ktorý skúma možnosť zahrnutia webhookov alebo spúšťačov, pomocou ktorých by server mohol klientovi/hostiteľskej aplikácii oznamovať aktualizácie.

| Funkcia    | Prípad použitia                                                                                                                                    | Podpora MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Trvalosť | Server zlyhá počas úlohy migrácie dát. Výsledky a priebeh prežijú reštart, klient môže skontrolovať stav a pokračovať z trvalého zdroja. | ✅ Odkazy na zdroje s trvalým úložiskom a oznámeniami o stave |

V súčasnosti sa často používa vzor, pri ktorom sa navrhne nástroj, ktorý vytvorí zdroj a okamžite vráti odkaz naň. Nástroj môže riešiť úlohu na pozadí, odosielať oznámenia o zdroji, ktoré slúžia ako aktualizácie priebehu alebo obsahujú čiastočné výsledky, a podľa potreby aktualizovať obsah zdroja.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázok 3:</strong> Tento diagram ukazuje, ako agenti MCP používajú trvalé zdroje a oznámenia o stave na zabezpečenie toho, aby dlho bežiace úlohy prežili reštart servera. Klienti tak môžu kontrolovať priebeh a získavať výsledky aj po zlyhaniach.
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

### 4. Interakcie s viacerými ťahmi

Agenti často potrebujú počas vykonávania ďalší vstup:

- Objasnenie alebo schválenie od človeka
- Pomoc AI pri komplexných rozhodnutiach
- Dynamické úpravy parametrov

**Podpora MCP**: Vyžiadanie vstupu umožňuje získať vstup od človeka. Príručka na migráciu Agent Framework označuje nové integrácie vzorkovania iniciovaného serverom za zastarané; keď je potrebný obsah generovaný AI, zavolajte priamo poskytovateľa modelu zo servera.

| Funkcia                 | Prípad použitia                                                                                                                                    | Podpora MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interakcie s viacerými ťahmi | Agent na rezerváciu ciest si pred dokončením rezervácie vyžiada od používateľa potvrdenie ceny. | ✅ Vyžiadanie vstupu od človeka |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázok 4:</strong> Tento diagram znázorňuje, ako môže server MCP počas vykonávania požiadať o vstup od človeka; volania modelu zostávajú zodpovednosťou aplikácie/poskytovateľa.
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

Táto ukážka používa MCP Python SDK 2.3.0 so Streamable HTTP. Predvádza oznámenia o priebehu a vyžiadanie vstupu; server obsahuje aj úložisko udalostí v pamäti na ukážku opakovania udalostí. Interaktívny klient neuchováva identifikátory relácií ani nepokračuje po reštartovaní procesu.

Konkrétne implementujeme server s dvoma hlavnými nástrojmi agentov:

- **Agent pre cestovanie** – Simuluje službu rezervácie ciest s potvrdením ceny prostredníctvom vyžiadania vstupu
- **Výskumný agent** – Simuluje výskumný postup a oznamuje, že nekontroluje zdroje ani model

Oba nástroje predvádzajú aktualizácie priebehu. Nástroj pre cestovanie navyše vyžaduje potvrdenie od človeka prostredníctvom vyžiadania vstupu. Výskumný nástroj sa zámerne vyhýba vzorkovaniu iniciovanému serverom; produkčné servery by mali priamo volať svojho poskytovateľa modelu.

### Kľúčové koncepty implementácie

Nasledujúce časti ukazujú implementáciu agenta na strane servera a spracovanie na strane hostiteľskej aplikácie pre jednotlivé funkcie:

#### Streamovanie a aktualizácie priebehu – stav úlohy v reálnom čase

Streamovanie umožňuje agentom poskytovať aktualizácie priebehu dlho bežiacich úloh v reálnom čase, aby používatelia poznali stav úlohy aj jej priebežné výsledky.

**Implementácia servera (agent odosiela oznámenia o priebehu):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementácia klienta (hostiteľská aplikácia prijíma aktualizácie priebehu):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Vyžiadanie vstupu – požiadanie o vstup od používateľa

Vyžiadanie vstupu umožňuje agentom požiadať používateľa o vstup počas vykonávania. Je to nevyhnutné na získanie potvrdení, objasnení alebo schválení počas dlho bežiacich úloh.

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

**Implementácia klienta (hostiteľská aplikácia poskytuje spätné volanie na vyžiadanie vstupu):**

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

Výskumný nástroj v tejto ukážke je demonštráciou protokolu, nie výskumníkom s AI: simuluje priebeh a výslovne oznamuje, že nekontroloval zdroje ani model. Keď server potrebuje obsah vygenerovaný modelom, zavolajte priamo nakonfigurovaného poskytovateľa. Aktuálna príručka na migráciu Agent Framework označuje nové integrácie vzorkovania MCP iniciovaného serverom za zastarané.

#### Opakovanie udalostí pomocou úložiska udalostí

Server odovzdá `EventStore` do `MCPServer.streamable_http_app`, aby transport mohol znova prehrať uložené udalosti. `SimpleEventStore` je v pamäti a existuje iba počas životnosti procesu servera. Klienti SDK 2.x v tejto ukážke neuchovávajú identifikátory relácií ani nepokračujú po reštarte procesu klienta.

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

Hostiteľská aplikácia sa môže znova pripojiť a požiadať o opakovanie udalostí, ak uchováva potrebný stav transportu. Táto ukážka zámerne neimplementuje uchovávanie stavu na strane klienta; produkčné aplikácie by mali používať aktuálny životný cyklus SDK a trvalé úložisko úloh namiesto kopírovania zastaraného vzoru so súborom tokenov.

### Organizácia kódu

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Obrázok 5:</strong> Architektúra systému agentov založeného na MCP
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

- **`server/server.py`** – Server MCP s potvrdením cesty, simulovaným výskumom, aktualizáciami priebehu a voliteľným ukladaním udalostí
- **`client/client.py`** – Interaktívny klient MCP SDK 2.x s aktuálnymi rozhraniami API pre Streamable HTTP, priebeh a vyžiadanie vstupu
- **`client/long_running_client.py`** – Neinteraktívna ukážka oznámení o priebehu
- **`server/event_store.py`** – Implementácie úložiska udalostí v pamäti a v SQLite

## Rozšírenie na komunikáciu viacerých agentov v MCP

Vyššie uvedenú implementáciu možno rozšíriť na systémy s viacerými agentmi vylepšením inteligencie a rozsahu hostiteľskej aplikácie:

- **Inteligentný rozklad úloh**: Hostiteľská aplikácia analyzuje komplexné požiadavky používateľov a rozdeľuje ich na čiastkové úlohy pre rôznych špecializovaných agentov
- **Koordinácia viacerých serverov**: Hostiteľská aplikácia udržiava spojenia s viacerými servermi MCP, z ktorých každý poskytuje iné schopnosti agentov
- **Správa stavu úloh**: Hostiteľská aplikácia sleduje priebeh viacerých súbežných úloh agentov a spracúva závislosti a poradie vykonávania
- **Odolnosť a opakovanie**: Hostiteľská aplikácia spravuje zlyhania, implementuje logiku opakovania a presmerúva úlohy, keď agenti nie sú k dispozícii
- **Syntéza výsledkov**: Hostiteľská aplikácia spája výstupy viacerých agentov do ucelených konečných výsledkov

Hostiteľská aplikácia sa mení z jednoduchého klienta na inteligentný orchestrátor, ktorý koordinuje distribuované schopnosti agentov a zároveň zachováva rovnaký základ v podobe protokolu MCP.

## Záver

Nástroje MCP môžu poskytovať informácie o priebehu a vyžadovať vstup od používateľa bez toho, aby preberali zodpovednosť hostiteľskej aplikácie za poskytovateľa modelu. Stav klienta a servera spravujte explicitne a používajte trvalé úložisko, ak úloha musí prežiť reštart procesu.

## Začíname

Chcete vytvoriť vlastný systém agent-agent? Postupujte podľa týchto krokov:

### 1. Spustenie ukážky

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Dostupné príkazy v interaktívnom režime:**

- `travel_agent` – Rezervovať cestu s potvrdením ceny prostredníctvom vyžiadania vstupu
- `research_agent` – Simulovať výskumný postup (nekontrolujú sa žiadne zdroje ani model)
- `list` – Zobraziť všetky dostupné nástroje
- `help` – Zobraziť podrobnú pomoc k príkazom
- `quit` – Ukončiť klienta

Spustite krátku ukážku priebehu v inom termináli pomocou:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Úložisko udalostí v pamäti sa po zastavení servera stratí. Ukážka po reštartovaní procesu nepokračuje s klientom.

### 2. Preskúmanie a rozšírenie

- **Preskúmajte príklady**: Pozrite si tento príklad [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Pridajte sa ku komunite**: Zapojte sa do diskusií o MCP na GitHube
- **Experimentujte**: Začnite s jednoduchým nástrojom a pridajte oznámenia o priebehu, vyžiadanie vstupu a koordináciu viacerých agentov

Toto demonštruje, ako MCP umožňuje inteligentné správanie agentov pri zachovaní jednoduchosti založenej na nástrojoch.

Celkovo sa špecifikácia protokolu MCP rýchlo vyvíja; čitateľovi odporúčame sledovať oficiálnu webovú stránku s dokumentáciou, kde nájde najnovšie aktualizácie – https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->