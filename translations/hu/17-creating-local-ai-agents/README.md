# Helyi MI-ügynökök létrehozása a Microsoft Foundry Local és a Qwen használatával

![Helyi MI-ügynökök létrehozása](../../../translated_images/hu/lesson-17-thumbnail.f86434c595a408fc.webp)

Az előző leckében az ügynököket *fel* méreteztük a felhőbe. Ebben a leckében *lehozzuk* őket egyetlen gépre. A lecke végére egy működő mérnöki asszisztensed lesz, amely következtet, eszközöket hív meg, beolvassa a fájljaidat, és keres a dokumentációdban — **egyetlen felhőbeli következtetési hívás nélkül.**

Miért lenne erre szükséged? Három ok, amely a valódi mérnöki munkában újra és újra felmerül:

- **Adatvédelem.** A kód és a dokumentumok soha nem hagyják el a gépet. Egyetlen prompt, kódrészlet vagy ügyféladat sem lépi át a hálózati határt.
- **Költség.** A helyi következtetésnek nincs tokenenkénti díja. Egész nap dolgozhatsz, csak az áram árát fizetve.
- **Offline működés.** Repülőn, biztonságos létesítményben vagy üzemzavar idején is működik az ügynök.

A kompromisszum az, hogy egy élvonalbeli felhőmodellt egy **kis nyelvi modellre (SLM)** cserélsz, amely a CPU-n, GPU-n vagy NPU-n fut. Ez a lecke arról szól, hogyan építsünk olyan ügynököket, amelyek *jól működnek* e korlátok között, ahelyett hogy úgy tennénk, mintha nem léteznének.

## Bevezetés

Ez a lecke a következőket mutatja be:

- **Kis nyelvi modellek (SLM-ek)** — mik ezek, miben jók, és miben nem.
- **Microsoft Foundry Local** — egy futtatókörnyezet, amely letölti és az eszközön szolgálja ki a modelleket, egy **OpenAI-kompatibilis API-n**.
- **Qwen-eszközhívó modellek** — megbízhatóan eszközhívásokat előállító SLM-ek, amelyek lehetővé teszik, hogy a helyi *ügynökök* (ne csupán helyi csevegőmodellek legyenek) .
- **Helyi eszközök, helyi RAG és helyi MCP** — felhő nélkül biztosítva képességeket az ügynök számára.
- **Hibrid megoldások** — mikor érdemes helyben maradni, és mikor a felhőhöz fordulni.

## Tanulási célok

A lecke elvégzése után tudni fogod, hogyan kell:

- Elmagyarázni az SLM-ek kompromisszumait, és kiválasztani a megfelelő felhasználási eseteket a helyi ügynökök számára.
- Helyben futtatni egy Qwen-modellt a Foundry Local segítségével, és csatlakozni hozzá az OpenAI-kompatibilis végponton keresztül.
- Eszközhívó ügynököt építeni, amely teljes egészében a munkaállomásodon fut.
- Helyi RAG-et hozzáadni a saját dokumentumaidhoz egy helyi vektoradatbázissal (Chroma).
- Az ügynök csatlakoztatása egy helyi MCP-kiszolgálóhoz, valamint a hibrid helyi/és felhőalapú megoldások átgondolása.

## Előfeltételek

A lecke feltételezi, hogy elvégezted a korábbi leckéket, és magabiztosan használod a következőket:

- [Eszközhasználat](../04-tool-use/README.md) (4. lecke) és [ügynökalapú RAG](../05-agentic-rag/README.md) (5. lecke).
- [Ügynökprotokollok / MCP](../11-agentic-protocols/README.md) (11. lecke).
- A [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14. lecke).

A következőkre is szükséged lesz:

- Fejlesztői munkaállomás. **A 8 GB RAM reális minimum**; A 16 GB vagy több kényelmes. A GPU vagy NPU hasznos, de nem kötelező.
- **A Microsoft Foundry Local** telepítve (lásd az alábbi beállítási részt).
- Python 3.12+ és a repóban szereplő csomagok [`requirements.txt`](../../../requirements.txt), valamint `foundry-local-sdk` (2.x), `openai`és `chromadb` ehhez a leckéhez.

## Kis nyelvi modellek: a megfelelő eszköz a helyi munkához

Egy élvonalbeli felhőmodell több százmilliárd paraméterrel és egy adatközponttal rendelkezik a háta mögött. Egy SLM néhány milliárd paraméteres, és el kell férnie a laptopod memóriájában. Ez a különbség egyértelmű elvárásokat határoz meg.

**Az SLM-ek jól használhatók a következőkre::**

- Strukturált, jól körülhatárolt feladatok — osztályozás, kinyerés, ismert dokumentum összefoglalása.
- **Eszközhívás** — annak eldöntése, hogy melyik függvényt kell meghívni, és milyen argumentumokkal.
- Gyors, olcsó és privát kísérletezés a saját adataiddal.

**Az SLM-ek gyengébbek a következőkben::**

- Nyitott végű, több lépésből álló következtetés nagy kontextuson keresztül.
- Átfogó világismeret (kevesebbet láttak, és többet felejtenek).

A helyi ügynökök nyerő stratégiája tehát a következő: **hagyd, hogy az SLM koordináljon, az eszközök pedig végezzék a nehéz munkát.** A modellnek nem kell *ismernie* a kódbázisodat — azt kell tudnia, mikor hívja meg a `read_file` és `search_docs`eszközt. Ez közvetlenül az SLM-ek erősségeire épít.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**A Microsoft Foundry Local** egy könnyű futtatókörnyezet, amely teljes egészében a gépeden tölti le, kezeli és szolgálja ki a modelleket. Számunkra a legfontosabb tulajdonsága, hogy egy **OpenAI-kompatibilis HTTP-végpontot** biztosít — így az OpenAI SDK és a Microsoft Agent Framework OpenAI-kliense is használható vele, mindössze a `base_url`értékét kell módosítani. Az ügynöképítésről tanultak közvetlenül alkalmazhatók; csak a végpont kerül át a felhőből `localhost`.

A Foundry Local automatikusan kiválasztja a hardveredhez legmegfelelőbb modellváltozatot — CPU-s, CUDA-s/GPU-s vagy NPU-s változatot —, így nem kell minden gépre külön optimalizálnod.

### Beállítás

Telepítsd a Foundry Localt (lásd a [dokumentációt](https://learn.microsoft.com/azure/foundry-local/get-started) az operációs rendszeredhez), majd ellenőrizd a működését:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Ha a szolgáltatás fut, már rendelkezésedre áll egy helyi, OpenAI-kompatibilis végpont (általában `http://localhost:PORT/v1`). A jegyzetfüzet a `foundry-local-sdk` használatával letölti és betölti a modellt, valamint elindítja magát a végpontot, majd kiolvassa az URL-t az SDK-ból, így nem kell rögzített portot megadnod.

## Qwen-eszközhívás: miért fontos?

Egy ügynök csak akkor ügynök, ha eszközöket tud meghívni. Sok SLM képes csevegni, de megbízhatatlan vagy hibás eszközhívásokat állít elő. **A Qwen** modelljeit eszközhívásra tanították, és következetesen jól formázott eszközhívási struktúrákat bocsátanak ki — pontosan ez alakítja át a helyi csevegőmodellt helyi *ügynökké*.

A folyamat a már ismert, szokásos eszközhívási ciklus, csak éppen az eszközön fut:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## Helyi RAG

A dokumentációban való keresés során mutatják meg a helyi ügynökök, mire képesek. Ahelyett, hogy abban bíznál, hogy az SLM megjegyezte a keretrendszered dokumentációját, beágyazod azt egy **helyi vektoradatbázisba** és az ügynök igény szerint lekérheti a releváns szövegrészeket.

A **Chroma**, beágyazott vektortárat használjuk, amely folyamaton belül fut, és nem igényel külön kezelendő kiszolgálót. A teljes folyamat helyi: helyi beágyazómodell → helyi vektorok → helyi lekérdezés → helyi SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Ez ugyanaz az ügynökalapú RAG-minta, mint az 5. leckében — csak annyi változik, hogy minden összetevő a gépeden fut.

## Helyi MCP-kiszolgálók

[Az MCP](../11-agentic-protocols/README.md) átviteli protokoll, nem felhőszolgáltatás. Egy MCP-kiszolgáló helyi folyamatként is futhat a `stdio`rendszeren, és a szabványos protokollon keresztül eszközöket tehet elérhetővé az ügynököd számára. Így teljesen offline is használhatod a folyamatosan bővülő MCP-kiszolgáló-ökoszisztémát — fájlrendszer-hozzáférést, Git-műveleteket, adatbázis-lekérdezéseket.

A biztonsági helyzet más, mint a felhőben, de nem tűnik el: a helyi MCP-kiszolgáló továbbra is a felhasználód jogosultságaival fut, ezért korlátozd, hogy mihez férhet hozzá (például egy projektkönyvtárra, ne a teljes saját mappádra) és kezeld az eredményeit ellenőrzendő bemenetként.

## Hibrid felhő- és helyi megoldások

A helyi működés előnyben részesítése nem jelenti azt, hogy kizárólag helyben dolgozunk. Az érett rendszerek az érzékenység és a nehézség alapján irányítják a feladatokat:

| Helyzet | Hol fut |
| --- | --- |
| Érzékeny kód / adat vagy offline működés | **Helyi SLM** |
| Egyszerű, jól körülhatárolt feladat | **Helyi SLM** (olcsó, gyors) |
| Nehéz, több lépésből álló következtetés nem érzékeny adatokon | **Felhőmodell** |
| Minden feladat üzemzavar idején | **Helyi SLM** (zökkenőmentes visszaesés) |

Ez a megközelítés a **modellirányítási** ötletet követi a 16. leckéből — azzal a különbséggel, hogy az egyik „modell” most már a saját géped. Egy robusztus megoldás a helyi modellre vált, ha a felhő nem érhető el, így az ügynök minősége romlik, ahelyett hogy teljesen leállna.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Gyakorlati feladat: helyi mérnöki asszisztens

Nyisd meg a [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) jegyzetfüzetet, és végezd el a feladatokat. Egy **helyi mérnöki asszisztenst** fogsz építeni, amely teljes egészében a munkaállomásodon fut, és képes a következőkre:

1. **Eszközök meghívása** — Qwen-eszközhívással, a Foundry Localon keresztül.
2. **Helyi fájlműveletek végrehajtása** — fájlok listázása és beolvasása egy projektkönyvtárban.
3. **Kód elemzése** — alapvető mutatók jelentése egy forrásfájlról.
4. **Dokumentáció keresése** — helyi RAG egy dokumentációs mappában, Chromával.
5. **MCP használata** — csatlakozás egy helyi MCP-kiszolgálóhoz (ha pedig nincs beállítva ilyen, a lépés kihagyása).

A folyamat egyetlen pontján sem történik felhőbeli következtetés.

### Végigvezetés

Az asszisztens az OpenAI-kompatibilis végponton keresztül csatlakozik a Foundry Localhoz, ezért az ügynökkód szinte teljesen megegyezik a felhős leckékben látottal — csak a kliens változik:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Az eszközök egyszerű Python-függvények, amelyek egy projektkönyvtárra vannak korlátozva:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Figyeld meg a homokozó-ellenőrzést — helyi környezetben is kockázatos, ha egy eszköz tetszőleges elérési utakat olvashat. A jegyzetfüzet minden eszközt egyetlen projektgyökérre korlátoz.

## Tudásellenőrzés

Ellenőrizd a tudásodat a feladat előtt.

**1. Mondj két konkrét okot arra, hogy miért érdemes felhő helyett helyben futtatni egy ügynököt.**

<details>
<summary>Válasz</summary>

Bármelyik kettő a következők közül: **adatvédelem** (a kód és az adatok soha nem hagyják el a gépet), **költség** (nincs tokenenkénti következtetési díj)valamint **offline működés** (hálózat nélkül is működik — repülőn, biztonságos létesítményben vagy üzemzavar idején). A szabályozási/követelmények, amelyek tiltják az adatok eszközről való elküldését, gyakran szintén az adatvédelmi szempont miatt fontosak.
</details>

**2. Mi az SLM és az eszközei közötti munkamegosztás ajánlott módja egy helyi ügynökben, és miért??**

<details>
<summary>Válasz</summary>

Az SLM feladata a **koordinálás** (— annak eldöntése, hogy melyik eszközt és milyen argumentumokkal kell meghívni —,) az **eszközök pedig végezzék a nehéz munkát** (— olvassanak fájlokat, kérjék le a dokumentumokat, és számítsák ki az eredményeket.). Az SLM-ek jól teljesítenek az olyan körülhatárolt döntésekben, mint az eszköz kiválasztása, viszont gyengébbek az átfogó ismeretekben és a hosszú, több lépésből álló következtetésben, ezért az eszközökre támaszkodás az erősségeikre épít.
</details>

**3. Mi teszi lehetővé, hogy a felhőhöz írt ügynökkód újrahasználható legyen a Foundry Locallal??**

<details>
<summary>Válasz</summary>

A Foundry Local egy **OpenAI-kompatibilis HTTP-végpontot**. biztosít. Az OpenAI SDK és az Agent Framework OpenAI-kliense úgy használható vele, hogy csak a `base_url` (értékét kell módosítani, és egy helyi helyőrző API-kulcsot kell megadni). Az ügynökkód minden más része változatlan marad.
</details>

**4. Miért kifejezetten Qwen-eszközhívó modellt használunk bármelyik SLM helyett??**

<details>
<summary>Válasz</summary>

Mert egy ügynöknek megbízható, jól formázott **eszközhívásokat**. kell előállítania. Sok SLM képes csevegni, de hibás vagy következetlen eszközhívási struktúrákat bocsát ki. A Qwen modelleket eszközhívásra tanították, és következetes eszközhívásokat állítanak elő; ez teszi a helyi csevegőmodellt működő helyi ügynökké.
</details>

**5. A helyi RAG-folyamat mely összetevői futnak a gépen??**

<details>
<summary>Válasz</summary>

Mindegyik: a beágyazómodell, a vektoradatbázis (a Chroma a lemezen), a lekérdezési lépés és az SLM. A dokumentumok helyben kerülnek beágyazásra, helyben tárolódnak, helyben kérdezhetők le, és egy helyi modell dolgozza fel őket — egyik összetevő sem érinti a felhőt.
</details>

**6. Egy helyi MCP-kiszolgáló a gépeden fut. Ettől automatikusan biztonságos lesz? Milyen óvintézkedést kell még megtenned??**

<details>
<summary>Válasz</summary>

Nem. A helyi MCP-kiszolgáló a felhasználód jogosultságaival fut, így bármihez hozzáférhet, amihez te is. Korlátozd arra, amire szüksége van (például egyetlen projektkönyvtárra, ne a teljes saját mappádra) és kezeld az eredményeit ellenőrizendő bemenetként, mielőtt cselekednél azok alapján.
</details>

**7. Mutass be egy ésszerű hibrid irányítási szabályt, amely helyi modellt is használ.**

<details>
<summary>Válasz</summary>

Az érzékeny vagy offline kéréseket irányítsd a helyi SLM-hez; az egyszerű, jól körülhatárolt feladatokat a gyorsaság és az alacsony költség érdekében szintén a helyi SLM-hez; a nem érzékeny adatokon végzett, nehéz, több lépésből álló következtetést pedig egy felhőmodellhez. Ha a felhő nem érhető el, válts vissza a helyi SLM-re, hogy az ügynök fokozatosan, ne pedig teljesen álljon le. Ez a modellirányítás (a 16. leckében) bemutatott mintája, amelyben az egyik modell a helyi gép.
</details>

**8. Mennyi a helyi ügynök futtatásához szükséges reális minimális RAM-mennyiség ebben a leckében, és mit nyújt a több RAM??**

<details>
<summary>Válasz</summary>

Körülbelül **8 GB** a reális minimum; a 16 GB vagy több kényelmes. Több RAM-mal nagyobb és képességesebb modelleket futtathatsz, és több kontextust tarthatsz a memóriában. A GPU vagy NPU felgyorsítja a következtetést, de nem kötelező — gyorsító hiányában a Foundry Local CPU-s változatot választ.
</details>

## Feladat

Bővítsd a helyi mérnöki asszisztenst egy **helyi dokumentáció-ellenőrzővé** egy általad választott kis projekthez (ha szeretnéd, használhatod a repó egyik leckemappáját).

A beadandónak a következőket kell tartalmaznia:

1. **Egy valódi dokumentációs/kódmappa indexelése** a Chromába (legalább öt fájllal).
2. **Adjon hozzá egy `find_todos` eszközt** amely átvizsgálja a projektet `TODO`/`FIXME` megjegyzések után, majd fájl- és sorszámmal együtt visszaadja őket — ugyanazt a sandbox-ellenőrzést alkalmazva, mint `read_file`.
3. **Tegyen fel az ügynöknek három kérdést** amelyek arra kényszerítik, hogy több eszközt kombináljon: egy kizárólag RAG-ra épülő kérdést, egyet, amelyhez egy adott fájl beolvasása szükséges, és egyet, amelyhez a TODO-k megtalálása kell.
4. **Mérje meg**: mindhárom válasz idejét, és jegyezze fel őket egy Markdown-cellában. Írja le, hogy a késleltetés elfogadható-e a tervezett munkafolyamathoz.

Ezután írjon egy rövid bekezdést arról, **mit helyezne át a felhőbe, és mit tartana helyben** ennél az ellenőrző ügynöknél, és miért. Az értékelés annak alapján történik, hogy a helyi összetevők megfelelően vannak-e összekapcsolva, és a hibrid következtetési megközelítés megalapozott-e — nem a modell minősége alapján.

## Összefoglalás

Ebben a leckében olyan ügynököt építettél, amely teljes egészében a saját gépeden fut:

- **A kis nyelvi modellek (SLM-ek)** a szélesebb körű képességeket az adatvédelemért, az alacsonyabb költségért és az offline működésért cserébe adják fel — és akkor jeleskednek, amikor **eszközöket koordinálnak,** nem pedig magukban hordozzák az összes tudást.
- **A Foundry Local** az eszközön szolgál ki modelleket, egy **OpenAI-kompatibilis végponton**, keresztül, így a felhőügynök kódja egyetlen sor módosításával átvihető.
- **A Qwen függvényhívásra képes modelljei** megbízható helyi eszközhívást tesznek lehetővé — így a helyi *ügynökök* is megvalósíthatók.
- **A helyi RAG,** (a Chroma) és **a helyi MCP** képességekkel ruházzák fel az ügynököt anélkül, hogy az adat elhagyná a gépet.
- **A hibrid minták** lehetővé teszik az érzékenység és a nehézség szerinti útválasztást, helyi működéssel tartalékmegoldásként.

Ezzel lezárul a telepítési folyamat: a 16. leckében a Microsoft Foundry segítségével nagy léptékűvé tettük az ügynököket, ebben a leckében pedig egyetlen munkaállomásra zsugorítottuk őket. A következő leckében az üzembe helyezett ügynökök biztonságának megőrzésével foglalkozunk.

## További források

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">A Microsoft Foundry Local dokumentációja</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">A Microsoft Foundry dokumentációja</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">A Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">A Qwen függvényhívási dokumentációja</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">A Chroma vektoradatbázis</a>

## Előző lecke

[Skálázható ügynökök telepítése](../16-deploying-scalable-agents/README.md)

## Következő lecke

[MI-ügynökök biztonságossá tétele](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->