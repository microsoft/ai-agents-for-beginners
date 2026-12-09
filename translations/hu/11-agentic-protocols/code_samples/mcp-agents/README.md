# Ügynökök közötti kommunikációs rendszerek építése MCP-vel

> Ez a példa az MCP Python SDK 2.3.0-s verziójával mutatja be a Streamable HTTP-t, a folyamatjelzéseket, az emberi közreműködést kérő bevitelt és a memóriabeli eseménytárolót. Az ügyfél munkameneteit nem őrzi meg a folyamat újraindításakor. A szerver által kezdeményezett mintavételezést nem használjuk; ha a szervernek modell által előállított tartalomra van szüksége, csatlakoztass közvetlenül egy modellszolgáltatót.

Az MCP szabványos módot kínál arra, hogy a gazdaalkalmazások eszközökhöz és adatokhoz kapcsolódjanak. Ez a példa a Streamable HTTP, a folyamatértesítések és az emberi közreműködést kérő bevitel aktuális SDK-mintáira összpontosít. Az Agent Framework jelenlegi integrációs útmutatójáért lásd a [MCP SDK 2.x migrációs útmutatót](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Az önálló ügyfél a `ClientSession` használatával közvetlenül szemlélteti a protokollszintű folyamatjelzéseket és a közreműködést kérő visszahívásokat. Ez különbözik attól, amikor egy alacsony szintű munkamenetet adunk át egy Agent Framework MCP-eszköznek; a keretrendszer által kezelt MCP-eszközökhöz használd a migrációs útmutatóban leírt magas szintű `mcp.Client` életciklust.

## Az ügynök és az eszköz/fogalmának félreértése

Ahogy egyre több fejlesztő fedezi fel az ügynöki viselkedésű eszközöket, (amelyek hosszú ideig futnak, végrehajtás közben további bemenetet igényelhetnek stb.), elterjedt tévhit, hogy az MCP alapvetően alkalmatlan, mert az eszközök primitívumának korai példái egyszerű kérés-válasz mintákra összpontosítottak.

Az MCP-eszközök képesek támogatni a hosszú ideig futó ügynöki működést, ha a gazdaalkalmazás és a szerver megvalósítja a kapcsolódó protokollfunkciókat:

- **Folyamatos adatfolyam és részleges eredmények**: Valós idejű folyamatjelzések a végrehajtás során
- **Események visszajátszása**: A szerver eseménytárolót biztosíthat a támogatott újracsatlakozási folyamatokhoz; a példa tárolója memóriabeli, ezért nem tartós.
- **Tartósság**: A tartós erőforrások megőrizhetik a feladat állapotát a szerver újraindítása után is, ha tartós tároló van mögöttük.
- **Többfordulós működés**: Az emberi közreműködést kérő bevitel lehetővé teszi, hogy a szerver emberi bemenetet kérjen. Modell által előállított tartalomhoz közvetlenül egy szolgáltatót hívj meg, ne pedig új, szerver által kezdeményezett mintavételezési integrációkat indíts.

Ezek a funkciók kombinálhatók összetett ügynöki és többügynökös alkalmazások létrehozásához, amelyek mind az MCP-protokollon futnak.

A továbbiakban az MCP-szerveren elérhető „eszközként” hivatkozunk az ügynökre. Ez feltételez egy gazdaalkalmazást, amely MCP-ügyfelet valósít meg, munkamenetet létesít az MCP-szerverrel, és meg tudja hívni az ügynököt.

## Mitől „ügynöki” egy MCP-eszköz?

Mielőtt belevágnánk a megvalósításba, nézzük meg, milyen infrastruktúraképességekre van szükség a hosszú ideig futó ügynökök támogatásához.

> Az ügynököt olyan entitásként határozzuk meg, amely hosszabb időn keresztül önállóan működik, és képes összetett feladatokat kezelni, amelyekhez több interakcióra vagy valós idejű visszajelzés alapján történő módosításra lehet szükség.

### 1. Folyamatos adatfolyam és részleges eredmények

A hagyományos kérés-válasz minták nem működnek hosszú ideig futó feladatoknál. Az ügynököknek a következőket kell biztosítaniuk:

- Valós idejű folyamatjelzések
- Köztes eredmények

**MCP-támogatás**: Az erőforrás-frissítési értesítések lehetővé teszik a részleges eredmények folyamatos továbbítását, de ehhez gondos tervezés szükséges, hogy elkerüljük az ütközést a JSON-RPC 1:1 arányú kérés-/válasz modelljével.

| Funkció                    | Használati eset                                                                                                                                                                       | MCP-támogatás                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Valós idejű folyamatjelzések | A felhasználó kódbázis-migrálási feladatot kér. Az ügynök folyamatosan jelzi az előrehaladást: „10% – Függőségek elemzése... 25% – TypeScript-fájlok átalakítása... 50% – Importálások frissítése...”          | ✅ Folyamatértesítések                                                                  |
| Részleges eredmények            | A „Könyv létrehozása” feladat részleges eredményeket továbbít, például: 1) A történet vázlata, 2) A fejezetek listája, 3) Minden fejezet, amint elkészül. A gazda bármelyik szakaszban megvizsgálhatja, leállíthatja vagy átirányíthatja a feladatot. | ✅ Az értesítések „kibővíthetők” részleges eredményekkel; lásd a 383-as és 776-os PR-hez kapcsolódó javaslatokat |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>1. ábra:</strong> Az ábra azt mutatja be, hogyan továbbít az MCP-ügynök valós idejű folyamatjelzéseket és részleges eredményeket a gazdaalkalmazásnak egy hosszú ideig futó feladat során, így a felhasználó valós időben követheti a végrehajtást.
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

### 2. Folytathatóság

Az ügynököknek megfelelően kell kezelniük a hálózati megszakadásokat:

- Újracsatlakozás az (ügyfél) kapcsolatának megszakadása után
- Folytatás onnan, ahol abbahagyták (az üzenet újbóli kézbesítésekor)

**MCP-támogatás**: A Streamable HTTP képes visszajátszani a tárolt eseményeket, ha a szerver eseménytárolót biztosít. Ennek a tárolója `SimpleEventStore` memóriabeli, ezért a szerver leállásakor elvesznek az adatai. Az itt található SDK 2.x-es ügyfélpéldák aktív kapcsolatokat mutatnak be; nem őrzik meg az ügyfél munkamenet-azonosítóit, és nem folytatják az ügyfélfolyamatot újraindítás után.

| Funkció      | Használati eset                                                                                                                                                   | MCP-támogatás                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Események visszajátszása | Az ügyfél újracsatlakozik, miközben a szerver még fut, és egy tárolt eseményazonosító utáni eseményeket kér. | ✅ A Streamable HTTP képes visszajátszani az eseményeket, ha be van állítva egy eseménytároló; ez a példa memóriabeli tárolót használ. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>2. ábra:</strong> Az ábra a szerveroldali esemény-visszajátszási mintát mutatja be. A példa memóriabeli tárolója nem éli túl a szerver újraindítását, az ügyfél pedig nem őrzi meg a munkamenet állapotát.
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

### 3. Tartósság

A hosszú ideig futó ügynököknek tartós állapotra van szükségük:

- Az eredmények a szerver újraindítása után is megmaradnak
- Az állapot külső lekérdezéssel is elérhető
- Folyamatkövetés a munkamenetek között

**MCP-támogatás**: Az MCP mostantól támogatja az eszközhívások Resource link visszatérési típusát. Jelenleg egy lehetséges minta olyan eszköz tervezése, amely létrehoz egy erőforrást, majd azonnal visszaad egy erőforrás-hivatkozást. Az eszköz a háttérben tovább dolgozhat a feladaton, és frissítheti az erőforrást. Az ügyfél ezután lekérdezheti az erőforrás állapotát, hogy részleges vagy teljes eredményeket kapjon (a szerver által biztosított erőforrás-frissítések alapján,) vagy feliratkozhat az erőforrás frissítési értesítéseire.

Ennek egyik korlátja, hogy az erőforrások lekérdezése vagy a frissítésekre való feliratkozás erőforrásokat használhat, ami nagy léptékben következményekkel jár. Van egy nyitott közösségi javaslat, (amely többek között #992) azt vizsgálja, hogy a szerver webhorgokkal vagy eseményindítókkal értesíthetné-e az ügyfelet/és a gazdaalkalmazást a frissítésekről.

| Funkció    | Használati eset                                                                                                                                        | MCP-támogatás                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Tartósság | Az adatáttelepítés során összeomlik a szerver. Az eredmények és a folyamatállapot az újraindítás után is megmaradnak; az ügyfél ellenőrizheti az állapotot, és folytathatja a munkát a tartós erőforrásból. | ✅ Erőforrás-hivatkozások tartós tárolóval és állapotértesítésekkel |

Jelenleg elterjedt minta olyan eszköz tervezése, amely létrehoz egy erőforrást, majd azonnal visszaad egy erőforrás-hivatkozást. Az eszköz a háttérben dolgozhat a feladaton, folyamatjelzésként szolgáló erőforrás-értesítéseket küldhet, vagy részleges eredményeket tehet közzé, valamint szükség szerint frissítheti az erőforrás tartalmát.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>3. ábra:</strong> Az ábra azt szemlélteti, hogyan használnak az MCP-ügynökök tartós erőforrásokat és állapotértesítéseket annak biztosítására, hogy a hosszú ideig futó feladatok a szerver újraindítása után is folytatódjanak. Így az ügyfelek hiba után is ellenőrizhetik az előrehaladást és lekérhetik az eredményeket.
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

### 4. Többfordulós interakciók

Az ügynököknek gyakran van szükségük további bemenetre a végrehajtás közben:

- Emberi pontosítás vagy jóváhagyás
- MI-támogatás összetett döntésekhez
- Paraméterek dinamikus módosítása

**MCP-támogatás**: Az emberi közreműködést kérő bevitel támogatja az emberi bemenetet. Az Agent Framework migrációs útmutatója ellenzi új, szerver által kezdeményezett mintavételezési integrációk bevezetését; ha MI által előállított tartalomra van szükség, hívd meg közvetlenül a szerverről a modellszolgáltatót.

| Funkció                 | Használati eset                                                                                                                                     | MCP-támogatás                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Többfordulós interakciók | Az utazásfoglaló ügynök ármegerősítést kér a felhasználótól a foglalási tranzakció befejezése előtt. | ✅ Emberi bemenet kérése |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>4. ábra:</strong> Az ábra azt mutatja be, hogyan kérhet az MCP-szerver emberi bemenetet a végrehajtás közben; a modellhívások továbbra is az alkalmazás/szolgáltatójának felelősségi körébe tartoznak.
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

## Hosszú ideig futó ügynökök megvalósítása MCP-n – a kód áttekintése

Ez a példa az MCP Python SDK 2.3.0-s verzióját használja Streamable HTTP-vel. Folyamatértesítéseket és az emberi közreműködést kérő bevitelt mutat be; a szerver esemény-visszajátszás szemléltetésére memóriabeli eseménytárolót is tartalmaz. Az interaktív ügyfél nem őrzi meg a munkamenet-azonosítókat, és nem folytatja a munkát folyamat-újraindítás után.

Konkrétan egy olyan szervert valósítunk meg, amely két elsődleges ügynöki eszközt tartalmaz:

- **Utazási ügynök** – Egy utazásfoglalási szolgáltatást szimulál, amely az ár megerősítéséhez emberi közreműködést kér
- **Kutatóügynök** – Egy kutatási munkafolyamatot szimulál, és jelzi, hogy nem kérdez le forrásokat vagy modellt

Mindkét eszköz folyamatjelzéseket mutat be. Az utazási eszköz emberi megerősítést is kér a közreműködést kérő bevitellel. A kutatási eszköz szándékosan nem használ szerver által kezdeményezett mintavételezést; éles környezetben a szervereknek közvetlenül kell meghívniuk a modellszolgáltatójukat.

### Főbb megvalósítási fogalmak

A következő szakaszok az egyes képességek szerveroldali ügynökmegvalósítását és az ügyféloldali gazdakezelést mutatják be:

#### Folyamatos adatfolyam és folyamatjelzések – a feladatállapot valós idejű követése

A folyamatos adatfolyam lehetővé teszi az ügynökök számára, hogy valós idejű folyamatjelzéseket adjanak a hosszú ideig futó feladatok során, tájékoztatva a felhasználókat a feladat állapotáról és a köztes eredményekről.

**Szervermegvalósítás (az ügynök folyamatértesítéseket küld):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Ügyfélmegvalósítás (a gazdaalkalmazás folyamatjelzéseket fogad):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Emberi közreműködést kérő bevitel – felhasználói bemenet kérése

Az emberi közreműködést kérő bevitel lehetővé teszi az ügynököknek, hogy a végrehajtás közben felhasználói bemenetet kérjenek. Ez nélkülözhetetlen a hosszú ideig futó feladatok során szükséges megerősítésekhez, pontosításokhoz vagy jóváhagyásokhoz.

**Szervermegvalósítás (az ügynök megerősítést kér):**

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

**Ügyfélmegvalósítás (a gazdaalkalmazás biztosítja a közreműködést kérő visszahívást):**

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

#### Modellhívások

A példában szereplő kutatási eszköz protokollbemutató, nem MI-kutató: folyamatot szimulál, és kifejezetten jelzi, hogy nem kérdezett le forrásokat vagy modellt. Ha a szervernek modell által előállított tartalomra van szüksége, közvetlenül hívja meg a beállított szolgáltatóját. Az Agent Framework jelenlegi migrációs útmutatója ellenzi új, szerver által kezdeményezett MCP-mintavételezési integrációk bevezetését.

#### Események visszajátszása eseménytárolóval

A szerver átad egy `EventStore` a `MCPServer.streamable_http_app` részére, így a transzport vissza tudja játszani a tárolt eseményeket. `SimpleEventStore` memóriabeli, és csak a szerverfolyamat élettartama alatt létezik. A példa SDK 2.x-es ügyfelei nem őrzik meg a munkamenet-azonosítókat, és nem folytatják a munkát az ügyfélfolyamat újraindítása után.

**Eseménytároló megvalósítása (a szerver tárolja a munkamenet állapotát):**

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

A gazdaalkalmazás újracsatlakozhat és kérheti az események visszajátszását, ha megőrzi a szükséges transzportállapotot. Ez a példa szándékosan nem valósít meg ügyféloldali állapotmegőrzést; éles alkalmazásokban az aktuális SDK-életciklust és tartós feladattárolót használd a régi, tokenfájl-alapú minta másolása helyett.

### A kód felépítése

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>5. ábra:</strong> MCP-alapú ügynökrendszer-architektúra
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

**Fontos fájlok:**

- **`server/server.py`** – MCP-szerver utazási megerősítéssel, szimulált kutatással, folyamatjelzésekkel és opcionális eseménytárolással
- **`client/client.py`** – Interaktív MCP SDK 2.x-es ügyfél az aktuális Streamable HTTP-, folyamatjelzési és közreműködést kérő beviteli API-kkal
- **`client/long_running_client.py`** – Nem interaktív folyamatértesítési bemutató
- **`server/event_store.py`** – Memóriabeli és SQLite-alapú eseménytároló-megvalósítások

## Kiterjesztés többügynökös kommunikációra MCP-n

A fenti megvalósítás többügynökös rendszerré bővíthető a gazdaalkalmazás intelligenciájának és hatókörének növelésével:

- **Intelligens feladatbontás**: A gazdaalkalmazás elemzi az összetett felhasználói kéréseket, és különböző, specializált ügynököknek szánt részfeladatokra bontja azokat
- **Többszerveres koordináció**: A gazdaalkalmazás több MCP-szerverrel tart fenn kapcsolatot, amelyek mindegyike különböző ügynöki képességeket tesz elérhetővé
- **Feladatállapot-kezelés**: A gazdaalkalmazás több párhuzamos ügynöki feladat előrehaladását követi, kezelve a függőségeket és a sorrendet
- **Hibatűrés és újrapróbálkozások**: A gazdaalkalmazás kezeli a hibákat, újrapróbálkozási logikát alkalmaz, és átirányítja a feladatokat, ha az ügynökök elérhetetlenné válnak
- **Eredmények összesítése**: A gazdaalkalmazás több ügynök kimeneteit koherens végeredménnyé egyesíti

A gazdaalkalmazás egyszerű ügyfélből intelligens vezénylővé fejlődik, amely összehangolja az elosztott ügynökképességeket, miközben ugyanarra az MCP-protokollra épít.

## Összegzés

Az MCP-eszközök folyamatot jelezhetnek és felhasználói bemenetet kérhetnek anélkül, hogy átvennék a gazdaalkalmazás modellszolgáltatóval kapcsolatos feladatait. Tartsd egyértelműen nyilván az ügyfél-/és szerverállapotot, és használj tartós tárolót, ha a feladatnak a folyamat újraindítása után is folytatódnia kell.

## Első lépések

Készen állsz a saját, ügynökök közötti rendszered megépítésére? Kövesd az alábbi lépéseket:

### 1. A bemutató futtatása

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Az interaktív módban elérhető parancsok:**

- `travel_agent` – Utazás foglalása az ár megerősítésével, emberi közreműködést kérő bevitel használatával
- `research_agent` – Kutatási munkafolyamat szimulálása (nem történik forrás- vagy modelllekérdezés)
- `list` – Az összes elérhető eszköz megjelenítése
- `help` – Részletes súgó megjelenítése a parancsokról
- `quit` – Kilépés az ügyfélből

A rövid folyamatbemutatót egy másik terminálban futtathatod ezzel:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

A memóriabeli eseménytároló elveszik, amikor a szerver leáll. A példa nem folytatja az ügyfél munkamenetét a folyamat újraindítása után.

### 2. Felfedezés és bővítés

- **Fedezd fel a példákat**: Nézd meg ezt a [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Csatlakozz a közösséghez**: Vegyél részt az MCP-ről szóló GitHub-beszélgetésekben
- **Kísérletezz**: Kezdj egy egyszerű eszközzel, majd adj hozzá folyamatértesítéseket, emberi közreműködést kérő bevitelt és többügynökös koordinációt

Ez bemutatja, hogyan teszi lehetővé az MCP az intelligens ügynöki viselkedést, miközben megőrzi az eszközalapú egyszerűséget.

Összességében az MCP protokollspecifikációja gyorsan fejlődik; javasoljuk az olvasónak, hogy tekintse át a hivatalos dokumentációs webhelyet a legfrissebb frissítésekért - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->