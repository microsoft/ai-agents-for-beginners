# Ügynökök közötti kommunikációs rendszerek építése MCP-vel

> Ez a példa az MCP Python SDK 2.3.0-t használja a Streamable HTTP, az előrehaladás-frissítések, az emberi közreműködést kérő adatbekérés és a memóriabeli eseménytároló bemutatására. A kliensmunkameneteket a folyamat újraindítása után nem őrzi meg. A szerver által kezdeményezett mintavételezést nem használja; ha a szervernek modell által generált tartalomra van szüksége, közvetlenül csatlakozzon egy modellszolgáltatóhoz.

Az MCP szabványos módot biztosít arra, hogy a gazdaeszközök eszközökhöz és adatokhoz kapcsolódjanak. Ez a példa az aktuális SDK-mintákra összpontosít a Streamable HTTP, az előrehaladási értesítések és az adatbekérés terén. Az Agent Framework integrációjára vonatkozó aktuális útmutatóért lásd az [MCP SDK 2.x migrációs útmutatót](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Az önálló kliens közvetlenül használja a `ClientSession` protokollszintű előrehaladási és adatbekérési visszahívások bemutatására. Ez különbözik attól, amikor alacsony szintű munkamenetet adunk át egy Agent Framework MCP-eszköznek; a keretrendszer által kezelt MCP-eszközökhöz használja a magas szintű `mcp.Client` életciklust, amelyet a migrációs útmutató ismertet.

## Az ügynök és az/eszköz téves értelmezése

Ahogy egyre több fejlesztő ismerkedik az ügynöki viselkedésű eszközökkel (amelyek hosszú ideig futnak, futás közben további adatokat kérhetnek stb.), gyakori tévhit, hogy az MCP alapvetően alkalmatlan, főként azért, mert az eszközök primitívumának korai példái egyszerű kérés-válasz mintákra összpontosítottak.

Az MCP-eszközök támogathatnak hosszan futó ügynöki működést, ha a gazdaalkalmazás és a szerver megvalósítja a megfelelő protokollfunkciókat:

- **Adatfolyam és részleges eredmények**: Valós idejű előrehaladási frissítések a végrehajtás során
- **Események visszajátszása**: A szerver támogathatja az újracsatlakozási folyamatokat eseménytárolóval; ennek a példának a tárolója memóriabeli, és nem tartós.
- **Tartósság**: A tartós erőforrások megőrizhetik a feladat állapotát a szerver újraindításai között, ha tartós tároló van mögöttük.
- **Többfordulós interakció**: Az adatbekérés lehetővé teszi, hogy a szerver emberi közreműködést kérjen. Modell által generált tartalomhoz közvetlenül hívjon meg egy szolgáltatót, ne indítson új, szerver által kezdeményezett mintavételezési integrációkat.

Ezek a funkciók kombinálhatók összetett, ügynöki és többügynökös alkalmazások megvalósításához, amelyeket mind az MCP-protokollra telepítünk.

Az egyszerűség kedvéért az ügynök kifejezést egy MCP-szerveren elérhető „eszközre” használjuk. Ez egy olyan gazdaalkalmazást feltételez, amely MCP-klienst valósít meg, munkamenetet létesít az MCP-szerverrel, és meg tudja hívni az ügynököt.

## Mitől „ügynöki” egy MCP-eszköz?

Mielőtt belevágunk a megvalósításba, tekintsük át, milyen infrastruktúra-képességek szükségesek a hosszan futó ügynökök támogatásához.

> Az ügynököt olyan entitásként határozzuk meg, amely hosszabb időn át önállóan képes működni, és olyan összetett feladatokat is képes kezelni, amelyek több interakciót vagy valós idejű visszajelzésen alapuló módosításokat igényelhetnek.

### 1. Adatfolyam és részleges eredmények

A hagyományos kérés-válasz minták nem megfelelőek a hosszan futó feladatokhoz. Az ügynököknek a következőket kell biztosítaniuk:

- Valós idejű előrehaladási frissítések
- Köztes eredmények

**MCP-támogatás**: Az erőforrás-frissítési értesítések lehetővé teszik a részleges eredmények adatfolyamszerű közlését, de ehhez gondos tervezés szükséges a JSON-RPC 1:1-es kérés-/válaszmodelljével való ütközések elkerülése érdekében.

| Funkció                    | Felhasználási eset                                                                                                                                                                       | MCP-támogatás                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Valós idejű előrehaladási frissítések | A felhasználó kódbázis-migrálási feladatot kér. Az ügynök adatfolyamban közli az előrehaladást: „10% – Függőségek elemzése... 25% – TypeScript-fájlok átalakítása... 50% – Importálások frissítése...”          | ✅ Előrehaladási értesítések                                                                  |
| Részleges eredmények            | A „Készíts egy könyvet” feladat részleges eredményeket közöl adatfolyamban, például: 1) A történet vázlata, 2) A fejezetek listája, 3) Minden fejezet, amint elkészült. A gazda bármelyik szakaszban megvizsgálhatja, leállíthatja vagy más irányba terelheti a folyamatot. | ✅ Az értesítések „kibővíthetők” részleges eredményekkel; lásd a 383-as és 776-os PR-hez tartozó javaslatokat |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>1. ábra:</strong> Az ábra azt szemlélteti, hogyan továbbít egy MCP-ügynök valós idejű előrehaladási frissítéseket és részleges eredményeket a gazdaalkalmazásnak egy hosszan futó feladat során, lehetővé téve, hogy a felhasználó valós időben figyelje a végrehajtást.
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

- Újracsatlakozás az ügyfél (általi) kapcsolatbontás után
- Folytatás onnan, ahol abbahagyták (üzenetek újbóli kézbesítése)

**MCP-támogatás**: A Streamable HTTP vissza tudja játszani a tárolt eseményeket, ha a szerver eseménytárolót biztosít. Ennek a tárháznak a `SimpleEventStore` tartalma memóriabeli, így a szerver leállásakor elveszik. Az itt bemutatott SDK 2.x klienspéldák aktív kapcsolatokat fednek le; nem őrzik meg a kliens munkamenet-azonosítóit, és nem folytatják a kliensfolyamatot újraindítás után.

| Funkció      | Felhasználási eset                                                                                                                                                   | MCP-támogatás                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Események visszajátszása | Az ügyfél újracsatlakozik, amíg a szerver még fut, és egy tárolt eseményazonosító utáni eseményeket kér. | ✅ A Streamable HTTP képes visszajátszani az eseményeket, ha eseménytároló van konfigurálva; ez a példa memóriabeli tárolót használ. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>2. ábra:</strong> Az ábra a szerveroldali esemény-visszajátszási mintát mutatja. A példa memóriabeli tárolója nem marad meg a szerver újraindítása után, a kliens pedig nem őrzi meg a munkamenet állapotát.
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

A hosszan futó ügynököknek tartós állapotra van szükségük:

- Az eredmények túléljék a szerver újraindítását
- Az állapot külső csatornán is lekérdezhető legyen
- Az előrehaladás nyomon követése a munkamenetek között

**MCP-támogatás**: Az MCP ma már támogatja az erőforrás-hivatkozás visszatérési típusát az eszközhívásoknál. Egy lehetséges megoldás, ha olyan eszközt tervezünk, amely létrehoz egy erőforrást, majd azonnal visszaad egy hivatkozást rá. Az eszköz a háttérben tovább dolgozhat a feladaton, és frissítheti az erőforrást. Az ügyfél lekérdezheti az erőforrás állapotát, hogy részleges vagy teljes eredményeket kapjon (attól függően, hogy a szerver milyen erőforrás-frissítéseket biztosít,) vagy feliratkozhat az erőforrás frissítéseiről szóló értesítésekre.

Ennek egyik korlátja, hogy az erőforrások lekérdezése vagy a frissítésekre való feliratkozás erőforrásokat fogyaszthat, ami nagy léptékben következményekkel járhat. Van egy nyílt közösségi javaslat, (amely azt is #992) vizsgálja, hogy lehetne-e webhookokat vagy eseményindítókat használni, amelyekkel a szerver értesítheti az ügyfelet/vagy a gazdaalkalmazást a frissítésekről.

| Funkció    | Felhasználási eset                                                                                                                                        | MCP-támogatás                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Tartósság | A szerver összeomlik egy adatmigrálási feladat közben. Az eredmények és az előrehaladás az újraindítás után is megmaradnak, az ügyfél pedig ellenőrizheti az állapotot, és folytathatja a munkát a tartós erőforrásból. | ✅ Erőforrás-hivatkozások tartós tárolóval és állapotértesítésekkel |

Napjainkban gyakori megoldás olyan eszközt tervezni, amely létrehoz egy erőforrást, majd azonnal visszaad egy hivatkozást rá. Az eszköz a háttérben dolgozhat a feladaton, előrehaladási frissítésként szolgáló erőforrás-értesítéseket küldhet, vagy részleges eredményeket is közölhet, valamint szükség szerint frissítheti az erőforrás tartalmát.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>3. ábra:</strong> Az ábra azt mutatja be, hogyan használnak az MCP-ügynökök tartós erőforrásokat és állapotértesítéseket annak biztosítására, hogy a hosszan futó feladatok túléljék a szerver újraindítását, így az ügyfelek hiba után is ellenőrizhetik az előrehaladást és lekérhetik az eredményeket.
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

Az ügynököknek gyakran további adatokra van szükségük a végrehajtás közben:

- Emberi pontosítás vagy jóváhagyás
- MI-támogatás összetett döntésekhez
- Paraméterek dinamikus módosítása

**MCP-támogatás**: Az adatbekérés lehetővé teszi az emberi közreműködést. Az Agent Framework migrációs útmutatója elavultnak minősíti az új, szerver által kezdeményezett mintavételezési integrációkat; ha MI által generált tartalomra van szükség, hívja meg közvetlenül a modellszolgáltatót a szerverről.

| Funkció                 | Felhasználási eset                                                                                                                                     | MCP-támogatás                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Többfordulós interakciók | Az utazásfoglaló ügynök árjóváhagyást kér a felhasználótól, mielőtt befejezné a foglalási tranzakciót. | ✅ Adatbekérés emberi közreműködéshez |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>4. ábra:</strong> Az ábra bemutatja, hogyan kérhet az MCP-szerver emberi közreműködést a végrehajtás közben; a modellhívások továbbra is az alkalmazás/szolgáltatójának felelősségi körébe tartoznak.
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

## Hosszan futó ügynökök megvalósítása MCP-n – a kód áttekintése

Ez a példa az MCP Python SDK 2.3.0-t használja Streamable HTTP-vel. Bemutatja az előrehaladási értesítéseket és az adatbekérést; a szerver emellett memóriabeli eseménytárolót is tartalmaz az események visszajátszásának szemléltetésére. Az interaktív kliens nem őrzi meg a munkamenet-azonosítókat, és nem folytatja a munkát a folyamat újraindítása után.

Pontosabban egy olyan szervert valósítunk meg, amely két elsődleges ügynöki eszközt tartalmaz:

- **Utazási ügynök** - Egy utazásfoglalási szolgáltatást szimulál, amely adatbekéréssel árjóváhagyást kér
- **Kutatási ügynök** - Egy kutatási munkafolyamatot szimulál, és jelzi, hogy nem kérdez le forrásokat vagy modellt

Mindkét eszköz előrehaladási frissítéseket mutat be. Az utazási eszköz adatbekéréssel emberi jóváhagyást is kér. A kutatási eszköz szándékosan nem használ szerver által kezdeményezett mintavételezést; éles szervereken közvetlenül a modellszolgáltatót kell meghívni.

### Fontos megvalósítási fogalmak

A következő szakaszok bemutatják az egyes képességek szerveroldali ügynökmegvalósítását és kliensoldali gazdakezelését:

#### Adatfolyam és előrehaladási frissítések – valós idejű feladatállapot

Az adatfolyam lehetővé teszi, hogy az ügynökök valós idejű előrehaladási frissítéseket adjanak a hosszan futó feladatok során, tájékoztatva a felhasználókat a feladat állapotáról és a köztes eredményekről.

**Szerveroldali megvalósítás (az ügynök előrehaladási értesítéseket küld):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Kliensoldali megvalósítás (a gazda megkapja az előrehaladási frissítéseket):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Adatbekérés – felhasználói bevitel kérése

Az adatbekérés lehetővé teszi, hogy az ügynökök a végrehajtás közben felhasználói adatokat kérjenek. Ez elengedhetetlen a hosszan futó feladatok során szükséges megerősítésekhez, pontosításokhoz vagy jóváhagyásokhoz.

**Szerveroldali megvalósítás (az ügynök jóváhagyást kér):**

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

**Kliensoldali megvalósítás (a gazda adatbekérési visszahívást biztosít):**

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

A példában szereplő kutatási eszköz protokollbemutató, nem MI-alapú kutató: előrehaladást szimulál, és kifejezetten jelzi, hogy nem kérdezett le forrásokat vagy modellt. Ha a szervernek modell által generált tartalomra van szüksége, közvetlenül hívja meg a konfigurált szolgáltatóját. Az Agent Framework aktuális migrációs útmutatója elavultnak minősíti az új, szerver által kezdeményezett MCP-mintavételezési integrációkat.

#### Események visszajátszása eseménytárolóval

A szerver átad egy `EventStore` értéket a `MCPServer.streamable_http_app` részére, hogy a transzport visszajátszhassa a tárolt eseményeket. `SimpleEventStore` memóriabeli, és csak a szerverfolyamat élettartamáig létezik. A példában szereplő SDK 2.x kliensek nem őrzik meg a munkamenet-azonosítókat, és nem folytatják a munkát a kliensfolyamat újraindítása után.

**Eseménytároló megvalósítása (a szerver munkamenet-állapotot tárol):**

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

A gazdaalkalmazás újracsatlakozhat, és kérheti az események visszajátszását, ha megőrizte a szükséges transzportállapotot. Ez a példa szándékosan nem valósít meg kliensoldali állapotmegőrzést; az éles alkalmazásoknak az aktuális SDK-életciklust és tartós feladattárolót kell használniuk egy régi tokenfájl-minta másolása helyett.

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

- **`server/server.py`** - MCP-szerver utazási jóváhagyással, szimulált kutatással, előrehaladási frissítésekkel és opcionális eseménytárolással
- **`client/client.py`** - Interaktív MCP SDK 2.x kliens az aktuális Streamable HTTP-, előrehaladási és adatbekérési API-kkal
- **`client/long_running_client.py`** - Nem interaktív előrehaladás-értesítési bemutató
- **`server/event_store.py`** - Memóriabeli és SQLite-alapú eseménytároló-megvalósítások

## Kiterjesztés többügynökös kommunikációra MCP-n

A fenti megvalósítás többügynökös rendszerekké bővíthető a gazdaalkalmazás intelligenciájának és hatókörének növelésével:

- **Intelligens feladatfelbontás**: A gazda elemzi az összetett felhasználói kéréseket, és különböző specializált ügynökök számára részfeladatokra bontja őket
- **Több szerver összehangolása**: A gazda több MCP-szerverrel tart fenn kapcsolatot, amelyek mindegyike eltérő ügynökképességeket tesz elérhetővé
- **Feladatállapot kezelése**: A gazda nyomon követi több párhuzamos ügynökfeladat előrehaladását, kezeli a függőségeket és a végrehajtási sorrendet
- **Hibatűrés és újrapróbálkozások**: A gazda kezeli a hibákat, újrapróbálkozási logikát valósít meg, és átirányítja a feladatokat, ha az ügynökök elérhetetlenné válnak
- **Eredmények összegzése**: A gazda több ügynök kimenetét összefüggő végeredménnyé egyesíti

A gazda egyszerű kliensből intelligens vezénylővé fejlődik: összehangolja az elosztott ügynökképességeket, miközben ugyanazt az MCP-protokollalapot használja.

## Összegzés

Az MCP-eszközök közölhetnek előrehaladást, és kérhetnek felhasználói adatokat anélkül, hogy átvennék a gazda modellszolgáltatói feladatait. Tartsa egyértelműen elkülönítve az ügyfél és a/szerver állapotát, és használjon tartós tárolót, ha egy feladatnak túl kell élnie a folyamat újraindítását.

## Első lépések

Készen áll saját, ügynökök közötti rendszer építésére? Kövesse az alábbi lépéseket:

### 1. A bemutató futtatása

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Interaktív módban elérhető parancsok:**

- `travel_agent` - Utazás foglalása árjóváhagyással, adatbekérés útján
- `research_agent` - Kutatási munkafolyamat szimulálása (nem kérdez le forrásokat vagy modellt)
- `list` - Az összes elérhető eszköz megjelenítése
- `help` - Részletes súgó megjelenítése a parancsokhoz
- `quit` - Kilépés a kliensből

Futtassa a rövid előrehaladási bemutatót egy másik terminálban ezzel:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

A memóriabeli eseménytároló elvész a szerver leállásakor. A példa nem folytatja a kliens működését a folyamat újraindítása után.

### 2. Felfedezés és bővítés

- **Fedezze fel a példákat**: Nézze meg ezt a [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Csatlakozzon a közösséghez**: Vegyen részt az MCP-ről szóló GitHub-beszélgetésekben
- **Kísérletezzen**: Kezdjen egy egyszerű eszközzel, majd adjon hozzá előrehaladási értesítéseket, adatbekérést és többügynökös összehangolást

Ez bemutatja, hogyan teszi lehetővé az MCP az intelligens ügynöki viselkedést, miközben megőrzi az eszközalapú egyszerűséget.

Összességében az MCP-protokoll specifikációja gyorsan fejlődik; az olvasónak ajánlott felkeresnie a hivatalos dokumentációs webhelyet a legfrissebb frissítésekért - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->