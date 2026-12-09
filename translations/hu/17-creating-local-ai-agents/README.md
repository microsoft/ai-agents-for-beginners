# Helyi AI-ügynökök létrehozása a Microsoft Foundry Local és a Qwen használatával

![Helyi AI-ügynökök létrehozása](../../../translated_images/hu/lesson-17-thumbnail.f86434c595a408fc.webp)

Az előző leckében az ügynököket *fel* vittük a felhőbe. Most *le* hozzuk őket egyetlen gépre. A lecke végére lesz egy működő mérnöki asszisztensed, amely következtet, eszközöket hív meg, fájlokat olvas és dokumentációban keres — **egyetlen felhőalapú inferenciahívás nélkül.**

Miért lehet erre szükség? Íme három ok, amely a gyakorlati mérnöki munkában állandóan felmerül:

- **Adatvédelem.** A kód és a dokumentumok soha nem hagyják el a gépet. Sem prompt, sem kódrészlet, sem ügyféladat nem lépi át a hálózati határt.
- **Költség.** A helyi inferenciáért nem kell tokenenként fizetni. Egész nap dolgozhatsz, csak az áram árát fizetve.
- **Offline működés.** Az ügynök repülőn, biztonsági létesítményben vagy szolgáltatáskiesés alatt is működik.

A kompromisszum az, hogy egy csúcskategóriás felhőmodellt **kis nyelvi modellre (SLM)** cserélsz, amely a CPU-n, GPU-n vagy NPU-n fut. Ez a lecke arról szól, hogyan építs olyan ügynököket, amelyek e korláton belül *jól működnek* ahelyett, hogy úgy tennél, mintha a korlát nem létezne.

## Bevezetés

A lecke témái:

- **Kis nyelvi modellek (SLM-ek)** — mik ezek, miben jeleskednek, és miben nem.
- **Microsoft Foundry Local** — futtatókörnyezet, amely modelleket tölt le és szolgál ki helyben egy **OpenAI-kompatibilis API-n keresztül**.
- **Qwen függvényhívó modellek** — SLM-ek, amelyek megbízhatóan hoznak létre eszközhívásokat, így lehetővé teszik a helyi *ügynökök* (nem csupán a helyi csevegés) működését.
- **Helyi eszközök, helyi RAG és helyi MCP** — képességek biztosítása az ügynök számára a felhő nélkül.
- **Hibrid minták** — mikor érdemes helyben maradni, és mikor a felhőhöz fordulni.

## Tanulási célok

A lecke elvégzése után képes leszel:

- Elmagyarázni az SLM-ek kompromisszumait, és megfelelő helyi ügynökös felhasználási eseteket választani.
- Egy Qwen modellt helyben kiszolgálni a Foundry Local segítségével, és csatlakozni hozzá az OpenAI-kompatibilis végponton keresztül.
- Teljes egészében a munkaállomásodon futó, eszközhívásra képes ügynököt építeni.
- Helyi RAG-ot hozzáadni a saját dokumentumaidhoz egy helyi vektoradatbázis segítségével (Chroma).
- Az ügynököt helyi MCP-kiszolgálóhoz csatlakoztatni és hibrid helyi/felhőalapú terveket mérlegelni.

## Előfeltételek

Ez a lecke feltételezi, hogy elvégezted a korábbi leckéket, és ismered a következőket:

- [Eszközhasználat](../04-tool-use/README.md) (4. lecke) és [Ügynökalapú RAG](../05-agentic-rag/README.md) (5. lecke).
- [Ügynökprotokollok / MCP](../11-agentic-protocols/README.md) (11. lecke).
- A [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14. lecke).

Szükséged lesz továbbá a következőkre:

- Fejlesztői munkaállomásra. **A 8 GB RAM reális minimum**; 16 GB vagy több már kényelmes. A GPU vagy NPU hasznos, de nem kötelező.
- **Microsoft Foundry Local** telepítve (lásd az alábbi beállítási részt).
- Python 3.12+ és a tároló csomagjai [`requirements.txt`](../../../requirements.txt), valamint `foundry-local-sdk` (2.x), `openai`és `chromadb` ehhez a leckéhez.

## Kis nyelvi modellek: a megfelelő eszköz helyi munkához

Egy csúcskategóriás felhőmodell több száz milliárd paraméterrel és egy mögötte álló adatközponttal rendelkezik. Egy SLM-nek néhány milliárd paramétere van, és el kell férnie a laptopod RAM-jában. Ez a különbség világosan meghatározza az elvárásokat.

**Az SLM-ek ebben jók:**

- Strukturált, körülhatárolt feladatok — besorolás, kinyerés, ismert dokumentum összefoglalása.
- **Eszközhívás** — annak eldöntése, hogy melyik függvényt milyen argumentumokkal kell meghívni.
- Gyors, olcsó, privát iteráció a saját adataidon.

**Az SLM-ek ebben gyengébbek:**

- Nyitott végű, több lépésből álló következtetés nagy kontextusban.
- Széles körű világtudás (kevesebbet láttak, és többet felejtenek).

A helyi ügynökök nyerő stratégiája ezért a következő: **az SLM irányítsa a folyamatot, a nehéz munkát pedig az eszközök végezzék.** A modellnek nem kell *ismernie* a kódbázisodat — azt kell tudnia, mikor hívja meg a `read_file` és a `search_docs`eszközt. Ez közvetlenül az SLM erősségeire épít.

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

**Microsoft Foundry Local** egy könnyű futtatókörnyezet, amely modelleket tölt le, kezel és szolgál ki teljes egészében a gépeden. Számunkra a legfontosabb tulajdonsága, hogy elérhetővé tesz egy **OpenAI-kompatibilis HTTP-végpontot** — vagyis az OpenAI SDK és a Microsoft Agent Framework OpenAI-kliense mindössze ennek módosításával használható vele: `base_url`. Minden, amit az ügynökök építéséről tanultál, közvetlenül alkalmazható; csak a végpont kerül át a felhőből ide: `localhost`.

A Foundry Local automatikusan kiválasztja a modell hardveredhez legjobban illő változatát is — CPU-s, CUDA/GPU-s vagy NPU-s változatot —, így nem kell gépenként kézzel optimalizálnod.

### Beállítás

Telepítsd a Foundry Localt (lásd a [dokumentációt](https://learn.microsoft.com/azure/foundry-local/get-started) az operációs rendszeredhez), majd ellenőrizd, hogy működik-e:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

A szolgáltatás elindulása után rendelkezésedre áll egy helyi, OpenAI-kompatibilis végpont (általában `http://localhost:PORT/v1`). A jegyzetfüzet ezt használja: `foundry-local-sdk` a modell letöltéséhez és betöltéséhez, valamint magának a végpontnak az elindításához, majd az SDK-ból olvassa ki az URL-t, így nem kell a portot beégetned a kódba.

## Qwen függvényhívás: miért fontos?

Egy ügynök csak akkor valódi ügynök, ha képes eszközöket hívni. Sok SLM tud csevegni, de megbízhatatlan, hibás formátumú eszközhívásokat hoz létre. A **Qwen** modelleket függvényhívásra tanították, és következetesen jól formált eszközhívási struktúrákat állítanak elő — pontosan ez tesz egy helyi csevegőmodellt helyi *ügynökké*.

A folyamat a már ismert, szokásos eszközhívási ciklus, amely ezúttal helyben fut:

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

A dokumentációban való keresés az a terület, ahol a helyi ügynökök igazán hasznosak. Ahelyett, hogy abban reménykednél, hogy az SLM megjegyezte a keretrendszered dokumentációját, beágyazod azt egy **helyi vektoradatbázisba** és hagyod, hogy az ügynök szükség szerint lekérje a releváns részleteket.

A használt eszköz a **Chroma**, egy beágyazott vektortároló, amely a folyamaton belül fut, kezelendő kiszolgáló nélkül. A teljes folyamat helyi: helyi beágyazási modell → helyi vektorok → helyi visszakeresés → helyi SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Ez ugyanaz az ügynökalapú RAG-minta, mint az 5. leckében — az egyetlen különbség, hogy minden összetevő a gépeden fut.

## Helyi MCP-kiszolgálók

[MCP](../11-agentic-protocols/README.md) egy átviteli protokoll, nem felhőszolgáltatás. Egy MCP-kiszolgáló helyi folyamatként futhat ezen: `stdio`, és a szabványos protokollon keresztül eszközöket tehet elérhetővé az ügynököd számára. Így az MCP-kiszolgálók egyre bővülő ökoszisztémáját — fájlrendszer-hozzáférést, git-műveleteket, adatbázis-lekérdezéseket — teljesen offline is újrahasznosíthatod.

A biztonsági helyzet eltér a felhőben megszokottól, de nem hagyható figyelmen kívül: egy helyi MCP-kiszolgáló továbbra is a felhasználód jogosultságaival fut, ezért korlátozd, mihez férhet hozzá (egy projektkönyvtárhoz, ne a teljes saját könyvtáradhoz) és a kimeneteit ellenőrizendő bemenetként kezeld.

## Hibrid felhő- és helyi minták

A helyi működés előnyben részesítése nem jelenti azt, hogy minden csak helyben futhat. Az érett rendszerek érzékenység és nehézség szerint irányítják a feladatokat:

| Helyzet | Hol fut |
| --- | --- |
| Érzékeny kód / adat vagy offline működés | **Helyi SLM** |
| Egyszerű, körülhatárolt feladat | **Helyi SLM** (olcsó, gyors) |
| Nehéz, többlépcsős következtetés nem érzékeny adatokon | **Felhőmodell** |
| Minden feladat szolgáltatáskiesés alatt | **Helyi SLM** (fokozatos képességcsökkenés) |

Ez a 16. leckében bemutatott **modellválasztási** ötletet tükrözi — azzal a különbséggel, hogy az egyik „modell” most a saját géped. Egy robusztus megoldás a helyi modellre vált, ha a felhő nem érhető el, így az ügynök minősége romlik, ahelyett hogy teljesen leállna.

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

Nyisd meg ezt: [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) és dolgozz rajta végig. Egy **helyi mérnöki asszisztenst** fogsz építeni, amely teljes egészében a munkaállomásodon fut, és képes:

1. **Eszközöket hívni** — a Qwen függvényhívásával, a Foundry Localon keresztül.
2. **Helyi fájlműveleteket végezni** — fájlokat listázni és olvasni egy projektkönyvtárban.
3. **Kódot elemezni** — alapvető metrikákat jelenteni egy forrásfájlról.
4. **Dokumentációban keresni** — helyi RAG használatával egy dokumentációs mappában, a Chroma segítségével.
5. **MCP-t használni** — helyi MCP-kiszolgálóhoz csatlakozni (ha nincs beállítva, a lépést szabályosan kihagyva).

A folyamat egyetlen pontján sem történik felhőalapú inferencia.

### Lépésről lépésre

Az asszisztens az OpenAI-kompatibilis végponton keresztül csatlakozik a Foundry Localhoz, így az ügynök kódja szinte azonos a felhős leckékben látottakkal — csak a kliens változik:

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

Az eszközök közönséges Python-függvények, amelyek hatóköre egy projektkönyvtárra korlátozódik:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Figyeld meg a sandbox-ellenőrzést — még helyben is kockázatot jelent egy tetszőleges elérési utakat olvasó eszköz. A jegyzetfüzet minden eszközt egyetlen projektgyökérre korlátoz.

## Tudásellenőrzés

A feladat megkezdése előtt ellenőrizd a tudásodat.

**1. Mondj két konkrét okot arra, hogy egy ügynököt miért helyben, és ne a felhőben futtassunk.**

<details>
<summary>Válasz</summary>

Bármelyik kettő az alábbiak közül: **adatvédelem** (a kód és az adatok soha nem hagyják el a gépet), **költség** (nincs tokenenkénti inferenciadíj)és **offline működés** (hálózat nélkül is működik — repülőn, biztonsági létesítményben vagy szolgáltatáskiesés alatt). Az eszközön kívülre történő adattovábbítást tiltó szabályozási/megfelelőségi korlátok gyakran indokolják az adatvédelmi szempontot.
</details>

**2. Mi az ajánlott munkamegosztás az SLM és az eszközei között egy helyi ügynökben, és miért?**

<details>
<summary>Válasz</summary>

Az SLM **irányítsa a folyamatot** (döntse el, melyik eszközt milyen argumentumokkal hívja meg) a **nehéz munkát pedig az eszközök végezzék** (fájlok olvasása, dokumentumok visszakeresése, eredmények kiszámítása). Az SLM-ek erősek a körülhatárolt döntésekben, például az eszközválasztásban, de gyengébbek az általános tudásban és a hosszú, többlépcsős következtetésben, ezért az eszközökre támaszkodás az erősségeiket használja ki.
</details>

**3. Mi teszi lehetővé a felhős ügynökkód újrafelhasználását a Foundry Local segítségével?**

<details>
<summary>Válasz</summary>

A Foundry Local elérhetővé tesz egy **OpenAI-kompatibilis HTTP-végpontot**. Az OpenAI SDK és az Agent Framework OpenAI-kliense használható vele, ha csak ezt módosítod: `base_url` (és helyi, helyőrző API-kulcsot használsz). Az ügynök kódjában minden más változatlan marad.
</details>

**4. Miért kifejezetten Qwen függvényhívó modellt használunk bármely más SLM helyett?**

<details>
<summary>Válasz</summary>

Mert egy ügynöknek megbízható, jól formált **eszközhívásokat kell létrehoznia**. Sok SLM tud csevegni, de hibás vagy következetlen eszközhívási struktúrákat állít elő. A Qwen modelleket függvényhívásra tanították, és következetes eszközhívásokat hoznak létre, ami a helyi csevegőmodellt működő helyi ügynökké teszi.
</details>

**5. A helyi RAG-folyamat mely összetevői futnak a gépen?**

<details>
<summary>Válasz</summary>

Mindegyik: a beágyazási modell, a vektoradatbázis (Chroma, a lemezen), a visszakeresési lépés és az SLM. A dokumentumok beágyazása, tárolása és visszakeresése helyben történik, és egy helyi modell következtet a tartalmuk alapján — egyetlen összetevő sem használja a felhőt.
</details>

**6. Egy helyi MCP-kiszolgáló a gépeden fut. Ettől automatikusan biztonságos? Milyen óvintézkedést kell továbbra is megtenned?**

<details>
<summary>Válasz</summary>

Nem. Egy helyi MCP-kiszolgáló a felhasználód jogosultságaival fut, így mindenhez hozzáférhet, amihez te is. Korlátozd a hatókörét arra, amire szüksége van (például egyetlen projektkönyvtárra a teljes saját könyvtárad helyett) és a kimeneteit ellenőrizendő bemenetként kezeld, mielőtt azok alapján cselekszel.
</details>

**7. Írj le egy észszerű hibrid irányítási szabályt, amely helyi modellt is tartalmaz.**

<details>
<summary>Válasz</summary>

Az érzékeny vagy offline kéréseket irányítsd a helyi SLM-hez; az egyszerű, körülhatárolt feladatokat a gyorsaság és a költség miatt szintén a helyi SLM-hez; a nem érzékeny adatokon végzett nehéz, többlépcsős következtetést pedig egy felhőmodellhez. Ha a felhő nem érhető el, válts vissza a helyi SLM-re, hogy az ügynök képességei fokozatosan csökkenjenek ahelyett, hogy teljesen leállna. Ez modellválasztás (16. lecke) amelyben a helyi gép az egyik modell.
</details>

**8. Mennyi RAM reális minimum a lecke helyi ügynökének futtatásához, és mit nyersz több RAM-mal?**

<details>
<summary>Válasz</summary>

Körülbelül **8 GB** a reális minimum; 16 GB vagy több már kényelmes. Több RAM-mal nagyobb, jobb képességű modelleket futtathatsz, és több kontextust tarthatsz a memóriában. A GPU vagy NPU gyorsítja az inferenciát, de nem kötelező — a Foundry Local CPU-s változatot választ, ha nem érhető el gyorsító.
</details>

## Feladat

Bővítsd a helyi mérnöki asszisztenst **helyi dokumentáció-ellenőrzővé** egy általad választott kis projekthez (ha szeretnéd, használhatod a tároló egyik leckemappáját).

A beadott megoldásnak a következőket kell teljesítenie:

1. **Indexelj egy valódi dokumentációs/kódmappát** a Chromába (legalább öt fájlt).
2. **Adj hozzá egy `find_todos` eszközt**, amely átvizsgálja a projektet a `TODO`/`FIXME` megjegyzések után, és visszaadja őket a fájl- és sorszámmal együtt — ugyanazt a sandbox-ellenőrzést alkalmazva, mint a `read_file`.
3. **Tegyél fel az ügynöknek három kérdést**, amelyek eszközök kombinálására kényszerítik: egy kizárólag RAG-alapú kérdést, egyet, amelyhez egy adott fájl elolvasása szükséges, és egyet, amelyhez a TODO-k megkeresése kell.
4. **Mérd meg**: mérd az egyes válaszok idejét, és jegyezd fel őket egy markdown-cellában. Írd le, hogy a késleltetés elfogadható-e a tervezett munkafolyamatodhoz.

Ezután írj egy rövid bekezdést arról, **mit helyeznél át a felhőbe, és mit tartanál helyben** ennél az ellenőrzőnél, és miért. Az értékelés során azt nézzük, hogy a helyi komponensek megfelelően vannak-e összekapcsolva, és hogy a hibrid megközelítésed megalapozott-e — nem a modell minőségét.

## Összefoglalás

Ebben a leckében egy olyan ügynököt építettél, amely teljes egészében a saját gépeden fut:

- Az **SLM-ek** a széleskörű képességeket adatvédelemre, költséghatékonyságra és offline működésre cserélik — és akkor a leghatékonyabbak, amikor **eszközöket vezényelnek össze**, nem pedig magukban hordozzák az összes tudást.
- A **Foundry Local** az eszközön szolgál ki modelleket egy **OpenAI-kompatibilis végponton** keresztül, így a felhőalapú ügynökkódod egyetlen sor módosításával átvihető.
- A **Qwen függvényhívó modelljei** megbízható helyi eszközhívást tesznek lehetővé — ezáltal pedig a helyi *ügynökök* használatát is.
- A **helyi RAG** (Chroma) és a **helyi MCP** képességekkel ruházza fel az ügynököt anélkül, hogy az elhagyná a gépet.
- A **hibrid minták** lehetővé teszik az érzékenység és a nehézség szerinti útválasztást, miközben a helyi működés zökkenőmentes tartalékként szolgál.

Ezzel teljessé válik a telepítési ív: a 16. lecke a Microsoft Foundry használatával skálázta fel az ügynököket, ez a lecke pedig egyetlen munkaállomásra skálázta le őket. A következő lecke a telepített ügynökök biztonságának megőrzésével foglalkozik.

## További források

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">A Microsoft Foundry Local dokumentációja</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">A Microsoft Foundry dokumentációja</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">A Qwen függvényhívási dokumentációja</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektoradatbázis</a>

## Előző lecke

[Skálázható ügynökök telepítése](../16-deploying-scalable-agents/README.md)

## Következő lecke

[MI-ügynökök biztonságossá tétele](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->