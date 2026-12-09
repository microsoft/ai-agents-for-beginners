# AI Agents for Beginners – Tanulmányi útmutató

Használd ezt az útmutatót gyakorlati segédletként a kurzus során. Nem
helyettesíti a leckéket. Segít eldönteni, hol kezdd, mire
figyelj az egyes leckékben, és hogyan kapcsolhatod össze az ötleteket egy kis működő ügynököt
bemutató demóban.

Ha először jársz itt, kezdd egyszerűen:

1. Olvasd el az alábbi útmutatót: [A kurzus beállítása](./00-course-setup/README.md).
2. Végezd el a 01–06. leckét sorrendben.
3. Tanulás közben tarts szem előtt egy egyszerű demóötletet.
4. Minden lecke után kérdezd meg: „Mire képes most az ügynököm, amire
   korábban nem volt képes?”

## Egy egyszerű demóötlet

Az ügynökök megismerésének jó módja, ha egy demóötletet végigkövetsz a kurzuson.

Példademó: **kurzussegítő ügynök**.

A felhasználó ezt kéri:

> „Szeretném megtanulni, hogyan használnak eszközöket az ügynökök. Keresd meg a megfelelő leckéket, foglald össze,
> mit olvassak el először, és adj egy rövid gyakorlófeladatot.”

Egy hagyományos chatbot a meglévő ismeretei alapján válaszol. Egy ügynök ennél többre képes:

1. **Elolvashatja a kurzus fájljait vagy kereshet bennük** a megfelelő leckék megtalálásához.
2. **Eszközöket használhat** a leckék linkjeinek, példáinak vagy kiegészítő anyagainak lekérésére.
3. **Megtervezhet** egy rövid tanulási útvonalat ahelyett, hogy egyetlen hosszú választ adna.
4. **Felhasználhatja a kontextust** az aktuális beszélgetésből, hogy a tanuló
   céljára összpontosítson.
5. **Megjegyezheti a hasznos preferenciákat** ha az alkalmazás támogatja a memóriát.
6. **Nyomkövetési adatokat, hivatkozásokat vagy naplókat mutathat** hogy a felhasználó megérthesse, mi történt.
7. **Biztonsági korlátokat alkalmazhat** kockázatos műveletek vagy érzékeny adatok használata előtt.

Az egyes leckék tanulmányozásakor térj vissza ehhez a demóhoz, és kérdezd meg: milyen új képességgel
bővítené ez a lecke?

## Amit a kurzus végére felépíthetsz

A kurzus végére képes leszel olyan ügynökrendszerek magyarázatára és építésére,
amelyek ezeket az elemeket kombinálják:

| Elem | Közérthető jelentés | A demóban |
|------|------------------------|-------------|
| Modell | A felhasználó kérését értelmező következtető motor | Megérti, hogy a tanuló eszközhasználatról szóló leckéket szeretne |
| Eszközök | Az ügynök által használható függvények, API-k, fájlok, böngészők vagy szolgáltatások | Keres a repóban vagy lekéri a leckék tartalmát |
| Tudás | A válasz alátámasztására használt dokumentumok vagy adatok | A kurzus README fájljai és a leckeanyagok |
| Kontextus | A következő modellhívásban szereplő információk | A felhasználó célja és az eszközök eredményei |
| Memória | Későbbi felhasználásra elmentett információk | A tanuló a gyakorlati Python-példákat részesíti előnyben |
| Tervezés | Nagyobb cél kisebb lépésekre bontása | Leckék keresése, összefoglalása, gyakorlás javaslata |
| Orkesztráció | A munka elosztása eszközök, lépések vagy ügynökök között | Egy tervező meghív egy keresőeszközt, majd egy összefoglalót |
| Megbízhatóság | Biztonság, védelem, kiértékelés és megfigyelhetőség | Naplózza az eszközhívásokat, és rákérdez a jelentős hatású műveletek előtt |

## Modellek, szolgáltatók és bejelentkezés

A legtöbb felhőalapú Python-példa a **Microsoft Agent Framework (MAF)** keretrendszert használja a következővel:
`FoundryChatClient` és egy modelltelepítéssel egy **Microsoft Foundry** projektben.
Az ügynök kódja és eszközei az alkalmazásban vagy a notebook kernelében futnak; a következő meghívása:
`as_agent()` nem hoz létre mentett Foundry-ügynököt. Néhány lecke közvetlenül az Azure
OpenAI-t hívja a Responses API-n keresztül, míg a 17. lecke helyben fut a
Foundry Local segítségével. Kövesd az egyes leckék előfeltételeit és az alábbi útmutatót: [A kurzus beállítása](./00-course-setup/README.md).

A Foundry használatához jelentkezz be ezzel: `az login` ugyanabban a környezetben, mint a Jupyter
kernel. Azure-előfizetéssel rendelkező személyes Microsoft-fiók is használható;
nincs szükség munkahelyi vagy iskolai fiókra, illetve új bérlőre. A Foundry-projektnek
a kiválasztott bérlőben és előfizetésben kell lennie, a bejelentkezett felhasználónak pedig rendelkeznie kell
a következő szerepkörrel: **Foundry User** a projektben (korábban **Azure AI User**) vagy ezzel egyenértékű adatsíkbeli
engedélyekkel. A kurzus beállítási útmutatója ismerteti a bérlő kiválasztását, az opcionális
`AZURE_TENANT_ID`használatát, a szerepkörök hozzárendelését és a beállítás ellenőrzését.

A kurzus a fő SDK-függőségek verzióit itt rögzíti: [`requirements.txt`](../../requirements.txt).
Egyes leckéknek külön előfeltételeik vannak. Például a 11. lecke munkafolyamata
folyamaton belüli együttműködést mutat be, és nem igényli az A2A SDK-t; a külön rögzített
függőségeket, vagyis az [opcionális A2A-követelményeket](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
csak akkor telepítsd, ha távoli A2A-ügynökhöz csatlakozol.

Válassz szolgáltatót a lecke és a környezeted alapján:

- **Microsoft Foundry** – az agent-framework notebookok elsődleges felhőalapú megoldása.
- **Azure OpenAI** – egyes példák közvetlenül használják; a végpont és a telepítés
  beállításai elkülönülnek a Foundry-projekt beállításaitól.
- **Foundry Local** – modelleket futtat az eszközön egy OpenAI-kompatibilis API-n keresztül,
  felhőprojekt nélkül. Lásd: [A kurzus beállítása](./00-course-setup/README.md).
- **MiniMax** – opcionális OpenAI-kompatibilis szolgáltató egyes példákhoz.

A kurzus példái már nem használják a GitHub Models szolgáltatást, amely 2026 júliusában megszűnt, és
nem támogatja a Responses API-t. A régebbi kibocsátási megjegyzések még említhetik
az átállást.

A következők összehasonlításához: **Foundry promptügynökök**, **hosztolt ügynökök**, és az opcionális
**Microsoft Copilot harness** futtatókörnyezet, kezdd az alábbiakkal: [A 02. lecke ügynöktípusokat bemutató
áttekintése](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
A harness egy promptügynökhöz választható futtatókörnyezet, nem külön ügynöktípus;
továbbra is előzetes verzió, és éles munkaterhelésekhez nem ajánlott.

## Válaszd ki a tanulási útvonaladat

Végighaladhatsz a teljes kurzuson sorrendben, vagy választhatsz egy útvonalat aszerint, hogy mit szeretnél
építeni.

| Ha az a célod, hogy... | Kezdd ezzel | Majd tanulmányozd |
|-----------------------|------------|------------|
| Megértsd, mik azok az ügynökök | 01, 02, 03 | 04, 05, 06 |
| Eszközöket használó ügynököt építs | 04 | 05, 07, 14 |
| RAG-alapú ügynököt építs | 05 | 04, 06, 12 |
| Többlépéses munkafolyamatokat tervezz | 07 | 08, 09, 14 |
| Megértsd a többügynökös rendszereket | 08 | 07, 09, 11 |
| Felkészítsd az ügynököket az éles használatra | 06, 10 | 12, 13, 16, 18 |
| Ügynököket telepíts és skálázz a Foundryban | 10, 16 | 06, 13, 18 |
| Helyi / elsősorban offline ügynököket építs | 17 | 04, 05, 11 |
| Megismerd a protokollokat és a böngészőautomatizálást | 11, 15 | 10, 18 |

Tipp: ha még új számodra az ügynökök világa, ne hagyd ki a 01–06. leckét. Ezek adják meg
a kurzus további részéhez szükséges szókincset.

## Útmutató leckénként

| Lecke | Amit megtanulsz | Próbáld ki a lecke után |
|--------|----------------|---------------------------|
| [01 – Bevezetés az AI-ügynökökbe](./01-intro-to-ai-agents/README.md) | Miben különbözik egy ügynök egy egyszerű chatbottól. | Magyarázd el a demóötletedet ügynökként, ne csupán csevegőalkalmazásként. |
| [02 – Ügynöki keretrendszerek](./02-explore-agentic-frameworks/README.md) | Hogyan segítenek a keretrendszerek a modellek, eszközök, állapotok és munkafolyamatok kezelésében, és miben különböznek a Microsoft ügynöktípusai. | Döntsd el, hogy a demódnak folyamaton belüli ügynökre, mentett promptügynökre, előzetes harness-futtatókörnyezetre vagy hosztolt ügynökre van-e szüksége. |
| [03 – Ügynöki tervezési minták](./03-agentic-design-patterns/README.md) | Gyakori minták az ügynökök viselkedésének tervezéséhez. | Kódírás előtt vázold fel a felhasználói útvonalat. |
| [04 – Eszközhasználat](./04-tool-use/README.md) | Hogyan hívnak meg az ügynökök eszközöket adatok beszerzéséhez vagy műveletek végrehajtásához. | Határozz meg egy eszközt, amelyre a demóügynöködnek szüksége lenne. |
| [05 – Ügynöki RAG](./05-agentic-rag/README.md) | Hogyan alapozza meg a visszakeresés az ügynök válaszait dokumentumokkal vagy adatokkal. | Döntsd el, milyen tudásforrásban keressen a demód. |
| [06 – Megbízható ügynökök](./06-building-trustworthy-agents/README.md) | Hogyan építhetsz be biztonsági korlátokat, felügyeletet és biztonságosabb viselkedést. | Adj meg egy szabályt arra, mikor kérdezzen először az ügynök a felhasználótól. |
| [07 – A tervezés kialakítása](./07-planning-design/README.md) | Hogyan bontják az ügynökök kisebb lépésekre a nagyobb célokat. | Írj háromlépéses tervet a demóban szereplő kéréshez. |
| [08 – Többügynökös rendszerek tervezése](./08-multi-agent/README.md) | Hogyan koordinálják a sorrendi függőségek és a párhuzamos szétosztó/összesítő munkafolyamatok a specializált ügynököket. | Döntsd el, hogy az ügynökök dolgozhatnak-e egymástól függetlenül, vagy egyiküknek meg kell kapnia a másik kimenetét. |
| [09 – Metakogníció](./09-metacognition/README.md) | Hogyan vizsgálhatják felül és javíthatják az ügynökök a saját kimenetüket. | Adj hozzá egy végső önellenőrzést az ügynök válasza előtt. |
| [10 – AI-ügynökök éles környezetben](./10-ai-agents-production/README.md) | Mi változik, amikor egy ügynök a demóból éles környezetbe kerül. | Sorold fel, mit figyelnél: minőség, költség, késleltetés, hibák. |
| [11 – Ügynöki protokollok](./11-agentic-protocols/README.md) | Hogyan kapcsolja össze az MCP, az A2A és az NLWeb az ügynököket eszközökkel, adatokkal és más ügynökökkel. Az MCP-példák az aktuális 2.x Python SDK-t használják; a notebook munkafolyamata folyamaton belüli, a távoli A2A-függőségek pedig opcionálisak. | Azonosítsd, hol egyszerűsíthetné egy szabványos protokoll az integrációt, és különböztesd meg a helyi együttműködést a távoli A2A-kommunikációtól. |
| [12 – Kontextustervezés](./12-context-engineering/README.md) | Hogyan válaszd ki, szűkítsd, különítsd el és kezeld a kontextust. | Döntsd el, mi kerüljön a promptba, és mi maradjon ki belőle. |
| [13 – Ügynökmemória](./13-agent-memory/README.md) | Hogyan menthetnek el az ügynökök hasznos információkat az interakciók között. | Válassz egy biztonságosan tárolható preferenciát, amelyet a demód megjegyezhetne. |
| [14 – Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Keretrendszer-specifikus építőelemek ügynökökhöz és munkafolyamatokhoz, valamint LangChain/LangGraph ügynökök hosztolása a Microsoft Foundryban. | Rendeld hozzá a demó lépéseit a keretrendszer fogalmaihoz. |
| [15 – Számítógépet használó ügynökök](./15-browser-use/README.md) | Hogyan használhatnak az ügynökök böngészős vagy felhasználói felületeket, valós példákkal, például a Microsoft Project Opallal. | Válassz egy böngészős feladatot, amelyhez továbbra is felhasználói megerősítés kellene. |
| [16 – Skálázható ügynökök telepítése](./16-deploying-scalable-agents/README.md) | Hogyan juttathatsz el egy ügynököt a prototípustól egy skálázható, megfigyelhető éles telepítésig a Microsoft Foundryban (hosztolt ügynökök, modellirányítás, gyorsítótárazás, kiértékelési kapuk, füsttesztek). | Sorold fel a demódhoz még szükséges éles üzemeltetési szempontokat: hosztolás, irányítás, költség, kiértékelés. |
| [17 – Helyi AI-ügynökök létrehozása](./17-creating-local-ai-agents/README.md) | Hogyan építs elsősorban helyi működésre tervezett ügynököket, amelyek teljes egészében a gépeden futnak a Foundry Local és a Qwen segítségével (helyi eszközök, helyi RAG, helyi MCP). | Döntsd el, a demód mely részei maradjanak privátak és fussanak helyben. |
| [18 – AI-ügynökök biztonságossá tétele](./18-securing-ai-agents/README.md) | Hogyan tehetők az ügynökök műveletei jobban auditálhatóvá, és hogyan válnak észlelhetővé az illetéktelen módosítások. | Döntsd el, a demód mely műveleteit kell naplózni vagy igazolással ellátni. |

## Telepített ügynökök ellenőrzése füsttesztekkel

Amikor telepítesz egy ügynököt (16. lecke), egy **füstteszt** a legolcsóbb első
ellenőrzés annak megállapítására, hogy a telepített ügynök valóban válaszol-e. Ez a repó futtatásra kész
tesztgyűjteményeket tartalmaz az alábbi könyvtárban: [tests/](./tests/README.md) az alábbi leckék telepíthető ügynökeihez:
01, 04, 05 és 16; ezek az alábbi
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Actionhöz kapcsolódnak. A lecke ügynökének telepítése után futtasd őket az **Actions** lapon.
A füsttesztek az első ellenőrzési kaput jelentik — az offline és online kiértékelés (10. és 16. lecke)
megmutatja, mennyire *jó* az ügynök.

## Alapfogalmak kezdőknek

### Eszközök

Az eszköz olyasmi, amit az ügynök meghívhat a modellen kívüli munkavégzéshez. Egy jó eszköznek
egyértelmű neve, szűk feladata, típusos bemenetei, kiszámítható kimenete és biztonságos
hibakezelése van.

A kurzussegítő demóban egy eszköz lehet például:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG és tudás

A RAG segít az ügynöknek forrásanyag alapján válaszolni találgatás helyett. Ebben a
kurzusban a forrásanyag lehet a leckék README-fájlja, kódpélda vagy a leckékből hivatkozott külső
erőforrás.

Használj RAG-ot, ha a választ dokumentumokra, adatokra vagy aktuális
projektfájlokra kell alapozni.

### Tervezés

A tervezés akkor hasznos, ha a kérés több lépésből áll. A tervek legyenek rövidek és
kellően átláthatók ahhoz, hogy egy fejlesztő vagy felhasználó ellenőrizhesse őket.

A demóban egy terv például a következő lehet:

1. Keress eszközhasználattal kapcsolatos leckéket.
2. Foglald össze a leginkább releváns leckéket.
3. Javasolj egy gyakorlófeladatot.

### Kontextus

A kontextus az, amit a modell éppen lát. Túl kevés kontextus esetén az ügynök
elsiklaszthat fontos részletek felett. A túl sok kontextus lassabbá, költségesebbé
vagy könnyebben összezavarhatóvá teheti az ügynököt.

A jó kontextustervezés azt jelenti, hogy a megfelelő információkat választod ki a következő
modellhíváshoz.

### Memória

A memória későbbre elmentett információ. Ne ments el mindent. Csak akkor ments
információt, ha hasznos, biztonságos, és könnyen frissíthető vagy törölhető.

Például hasznos lehet megjegyezni, hogy „a tanuló a Python-példákat részesíti előnyben”.
Az érzékeny személyes adatok megjegyzése általában nem jó ötlet.

### Értékelés és megfigyelhetőség

Az értékelés azt kérdezi: jól cselekedett az ügynök?

A megfigyelhetőség azt kérdezi: láthatjuk, hogyan történt?

Éles környezetben működő ügynökök esetén kövesd nyomon a modellhívásokat, az eszközhívásokat, a visszakeresett kontextust,
a késleltetést, a költségeket, a hibákat és a felhasználói visszajelzéseket.

### Bizalom és biztonság

A megbízható ügynököknek többre van szükségük egy segítőkész promptnál. Használj minimális jogosultságú eszközöket,
kérj emberi jóváhagyást a nagy hatású műveletekhez, szükség esetén maszkolj adatokat, és vezess naplókat vagy
bizonylatokat azokról a műveletekről, amelyeket auditálni kell.

## 15 perces áttekintési rutin

Minden lecke után végezd el ezt a rutint:

1. **Foglald össze a leckét egy mondatban.**
2. **Nevezd meg az új ügynökképességet.** Például: eszközhasználat, visszakeresés,
   tervezés, memória, megfigyelhetőség vagy biztonság.
3. **Építsd be a kurzussegéd bemutatójába.** Mi változik most a bemutatóban?
4. **Keresd meg a kockázatot.** Mi romolhat el, ha visszaélnek ezzel a képességgel?
5. **Írj egy tesztkérdést.** Hogyan ellenőriznéd, hogy az ügynök jól viselkedik?

## Gyors önellenőrzés

Mielőtt továbblépnél, próbálj válaszolni ezekre a kérdésekre:

1. Mit tud megtenni egy ügynök, amire egy hagyományos chatbot önmagában nem képes?
2. Melyik eszközre lenne először szüksége az ügynöködnek, és miért?
3. Milyen tudásforrásra kellene támaszkodnia az ügynök válaszának?
4. Milyen kontextust kellene belefoglalni a következő modellhívásba?
5. Mire kellene emlékeznie az ügynöknek, és mit kellene kerülnie a tárolásban?
6. Mikor kellene az ügynöknek emberi jóváhagyást kérnie?
7. Milyen naplók, nyomkövetések vagy bizonylatok segítenének később az ügynök hibakeresésében vagy auditálásában?

## Javasolt zárófeladat

A kurzus végén készíts egy kis ügynököt, amely segít a tanulóknak eligazodni ebben a
adattárban.

Minimális változat:

- Fogadjon el egy témát a felhasználótól.
- Keresse meg a leginkább releváns leckéket.
- Foglalja össze, mit érdemes először elolvasni.
- Javasoljon egy gyakorlati feladatot.
- Mutassa meg, melyik leckefájlokat vagy hivatkozásokat használta.

Bővített változat:

- Jegyezze meg a tanuló által előnyben részesített programozási nyelvet.
- Válaszadás előtt használjon egyszerű tervet.
- A végső válasz előtt végezzen önellenőrzést.
- Naplózza az eszközhívásokat és a visszakeresett forrásokat.
- Kérjen megerősítést a böngésző megnyitása vagy UI-automatizálási feladatok előtt.

Ez egy kis, de életszerű módot kínál arra, hogy egy projektben gyakorold az eszközöket, a RAG-et, a tervezést,
a kontextust, a memóriát, a megfigyelhetőséget és a bizalmat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->