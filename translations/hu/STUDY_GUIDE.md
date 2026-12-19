# AI-ügynökök kezdőknek – tanulási útmutató

Használd ezt az útmutatót gyakorlati segédletként a tanfolyam során. Nem
az a célja, hogy helyettesítse a leckéket. Segít eldönteni, hol kezdd, mire
figyelj az egyes leckékben, és hogyan kapcsolhatod össze az ötleteket egy kis, működő ügynökdemóvá
.

Ha most jársz itt először, kezdd egyszerűen:

1. Olvasd el a [Tanfolyam beállítása](./00-course-setup/README.md).
2. Végezd el sorrendben az 01–06. leckéket.
3. Tanulás közben tarts észben egy kis demóötletet.
4. Minden lecke után kérdezd meg magadtól: „Mire képes most az ügynököm, amire korábban nem
   volt képes?”

## Egy egyszerű demó, amelyet érdemes szem előtt tartani

Az ügynökök megismerésének jó módja, ha egyetlen demóötletet követünk végig a tanfolyamon.

Példademó: **egy tanfolyami segédügynök**.

A felhasználó ezt kéri:

> „Szeretném megtanulni, hogyan használnak az ügynökök eszközöket. Keresd meg a megfelelő leckéket, foglald össze, mit
> érdemes először elolvasnom, és adj egy rövid gyakorlófeladatot.”

Egy hagyományos chatbot a már meglévő tudása alapján válaszol. Egy ügynök ennél többre képes:

1. **Elolvassa vagy megkeresi a tanfolyam fájljait** a megfelelő leckék megtalálásához.
2. **Eszközöket használ** a leckék hivatkozásainak, példáinak vagy kiegészítő anyagainak lekéréséhez.
3. **Tervet készít** egy rövid tanulási útvonalhoz egyetlen hosszú válasz helyett.
4. **A kontextust használja** az aktuális beszélgetésből, hogy a tanuló
   céljára összpontosítson.
5. **Megjegyzi a hasznos beállításokat** ha az alkalmazás támogatja a memóriát.
6. **Nyomvonalakat, hivatkozásokat vagy naplókat mutat** hogy a felhasználó megérthesse, mi történt.
7. **Védőkorlátokat alkalmaz** mielőtt kockázatos műveletet hajtana végre vagy érzékeny adatot használna.

Minden lecke tanulása közben térj vissza ehhez a demóhoz, és kérdezd meg magadtól: milyen új képességgel
bővítené ez a lecke?

## Ami felé haladsz

A tanfolyam végére képesnek kell lenned elmagyarázni és felépíteni olyan ügynökrendszereket,
amelyek az alábbi elemeket egyesítik:

| Rész | Közérthető jelentés | A demóban |
|------|------------------------|-------------|
| Modell | Az érvelési motor, amely értelmezi a felhasználó kérését | Megérti, hogy a tanuló az eszközhasználatról szóló leckéket keres |
| Eszközök | Függvények, API-k, fájlok, böngészők vagy szolgáltatások, amelyeket az ügynök használhat | Megkeresi a repót, vagy lekéri a leckék tartalmát |
| Tudás | A választ megalapozó dokumentumok vagy adatok | A tanfolyam README-fájljai és tananyagai |
| Kontextus | A következő modellhívásban szereplő információ | A felhasználó célja és az eszközök eredményei |
| Memória | Későbbi használatra elmentett információ | A tanuló a gyakorlatközpontú Python-példákat részesíti előnyben |
| Tervezés | Egy nagyobb cél kisebb lépésekre bontása | Leckék keresése, összefoglalásuk, gyakorlás javaslása |
| Orkesztráció | A munka irányítása eszközök, lépések vagy ügynökök között | Egy tervező meghív egy keresőeszközt, majd egy összefoglalót készítőt |
| Bizalom | Biztonság, védelem, értékelés és megfigyelhetőség | Naplózza az eszközhívásokat, és nagy hatású műveletek előtt megerősítést kér |

## Modellek, szolgáltatók és bejelentkezés

A legtöbb felhőalapú Python-példa a **Microsoft Agent Framework (MAF)** keretrendszert használja,
`FoundryChatClient` és egy modelltelepítést egy **Microsoft Foundry** projektben.
Az ügynökkód és az eszközök az alkalmazásban vagy a notebook kerneljében futnak; a
`as_agent()` meghívása nem hoz létre elmentett Foundry-ügynököt. Néhány lecke közvetlenül az Azure
OpenAI-t használja a Responses API-n keresztül, míg a 17. lecke helyben fut a
Foundry Local segítségével. Kövesd az egyes leckék előfeltételeit és a [Tanfolyam beállítása](./00-course-setup/README.md).

Foundry használatához jelentkezz be a `az login` szolgáltatásba ugyanabban a környezetben, mint a Jupyter
kernel. Támogatott a személyes Microsoft-fiók Azure-előfizetéssel;
nincs szükséged munkahelyi vagy iskolai fiókra, illetve új bérlőre. A Foundry-projektnek
a kiválasztott bérlőben és előfizetésben kell lennie, és a bejelentkezett felhasználónak rendelkeznie kell a
következő szerepkörrel: **Foundry-felhasználó** szerepkörrel (korábbi nevén **Azure AI User**) vagy a projekten megfelelő adatsík-
engedélyekkel. A Tanfolyam beállítása ismerteti a bérlő kiválasztását, az opcionális
`AZURE_TENANT_ID`szerepkör-hozzárendelést és a beállítás ellenőrzését.

A tanfolyam alapvető SDK-függőségeit a [`requirements.txt`](../../requirements.txt).
Egyes leckéknek külön előfeltételeik vannak. Például a 11. lecke munkafolyamata
folyamaton belüli együttműködést mutat be, és nem igényli az A2A SDK-t; telepítsd a
külön rögzített [opcionális A2A-követelményeket](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
csak akkor, ha távoli A2A-ügynökhöz csatlakozol.

A leckének és a környezetednek megfelelően válassz szolgáltatót:

- **Microsoft Foundry** — az ügynökkeretrendszer notebookjaihoz ajánlott elsődleges felhőalapú megoldás.
- **Azure OpenAI** — egyes minták közvetlenül használják; a végpont- és telepítési
  beállításai különböznek a Foundry-projekt beállításaitól.
- **Foundry Local** — OpenAI-kompatibilis API-n keresztül futtat modelleket az eszközön,
  felhőprojekt nélkül. Lásd: [Tanfolyam beállítása](./00-course-setup/README.md).
- **MiniMax** — egyes mintákhoz választható, OpenAI-kompatibilis szolgáltató.

A tanfolyam mintái már nem használják a GitHub Models szolgáltatást, amelyet 2026 júliusában megszüntettek, és
amely nem támogatja a Responses API-t. A korábbi kiadási megjegyzések még említhetik
az átállást.

Az összehasonlításhoz **a Foundry promptügynökei**, **által üzemeltetett ügynökök**, és az opcionális
**Microsoft Copilot harness** futtatókörnyezetét, kezdd a [02. lecke ügynöktípusokat bemutató
áttekintésével](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
A harness egy promptügynök futtatókörnyezetének megválasztását jelenti, nem külön ügynöktípust;
előzetes verziójú, és éles környezetben nem ajánlott.

## Válaszd ki a tanulási útvonaladat

A teljes tanfolyamot végigveheted sorrendben, vagy ugorhatsz egy útvonalra aszerint, hogy mit
szeretnél felépíteni.

| Ha a célod… | Ezzel kezdd | Ezután tanulmányozd |
|-----------------------|------------|------------|
| Megérteni, mik az ügynökök | 01, 02, 03 | 04, 05, 06 |
| Eszközöket használó ügynököt építeni | 04 | 05, 07, 14 |
| RAG-alapú ügynököt építeni | 05 | 04, 06, 12 |
| Többlépéses munkafolyamatokat tervezni | 07 | 08, 09, 14 |
| Megérteni a többügynökös rendszereket | 08 | 07, 09, 11 |
| Ügynököket felkészíteni éles környezetre | 06, 10 | 12, 13, 16, 18 |
| Ügynököket üzembe helyezni és skálázni a Foundryban | 10, 16 | 06, 13, 18 |
| Helyi / offline működésre elsőként tervezett ügynököket építeni | 17 | 04, 05, 11 |
| Protokollokat és böngésző-automatizálást felfedezni | 11, 15 | 10, 18 |

Tipp: ha még újak számodra az ügynökök, ne hagyd ki az 01–06. leckéket. Ezek adják meg azt a
szókincset, amelyre a tanfolyam hátralévő részében szükséged lesz.

## Útmutató leckéről leckére

| Lecke | Mit tanulsz | Ezt próbáld ki a lecke után |
|--------|----------------|---------------------------|
| [01 – Bevezetés az AI-ügynökökbe](./01-intro-to-ai-agents/README.md) | Mitől különbözik egy ügynök az egyszerű chatbottól. | Magyarázd el a demóötletedet úgy, mint egy ügynököt, ne csak egy csevegőalkalmazást. |
| [02 – Ügynökkeretrendszerek](./02-explore-agentic-frameworks/README.md) | Hogyan segítik a keretrendszerek a modelleket, eszközöket, állapotot és munkafolyamatokat, valamint miben különböznek a Microsoft ügynöktípusai. | Döntsd el, hogy a demódhoz folyamaton belüli ügynökre, elmentett promptügynökre, előzetes verziójú harness-futtatókörnyezetre vagy üzemeltetett ügynökre van-e szükség. |
| [03 – Ügynöki tervezési minták](./03-agentic-design-patterns/README.md) | Gyakori minták az ügynökök viselkedésének megtervezéséhez. | A kódírás előtt vázold fel a felhasználói útvonalat. |
| [04 – Eszközhasználat](./04-tool-use/README.md) | Hogyan hívnak az ügynökök eszközöket adatok lekéréséhez vagy műveletek végrehajtásához. | Határozz meg egy eszközt, amelyre a demóügynöködnek szüksége lenne. |
| [05 – Ügynöki RAG](./05-agentic-rag/README.md) | Hogyan alapozza meg a visszakeresés az ügynök válaszait dokumentumokkal vagy adatokkal. | Döntsd el, milyen tudásforrásban keressen a demód. |
| [06 – Megbízható ügynökök](./06-building-trustworthy-agents/README.md) | Védőkorlátok, felügyelet és biztonságosabb viselkedés hozzáadása. | Adj hozzá egy szabályt arra az esetre, amikor az ügynöknek előbb meg kell kérdeznie a felhasználót. |
| [07 – Tervezés tervezése](./07-planning-design/README.md) | Hogyan bontják az ügynökök a nagyobb célokat kisebb lépésekre. | Írj háromlépéses tervet a demódhoz kapott kérésre. |
| [08 – Többügynökös tervezés](./08-multi-agent/README.md) | Hogyan hangolják össze a specializált ügynökök a szekvenciális függőségeket és a párhuzamos/fan-out/fan-in munkafolyamatokat. | Döntsd el, hogy az ügynökök önállóan is dolgozhatnak-e, vagy egyiküknek meg kell kapnia egy másik kimenetét. |
| [09 – Metakogníció](./09-metacognition/README.md) | Hogyan ellenőrizhetik és javíthatják saját kimenetüket az ügynökök. | Adj hozzá egy végső önellenőrzést, mielőtt az ügynök válaszol. |
| [10 – AI-ügynökök éles környezetben](./10-ai-agents-production/README.md) | Mi változik, amikor egy ügynök a demóból éles környezetbe kerül. | Sorold fel, mit figyelnél: minőség, költség, késleltetés, hibák. |
| [11 – Ügynöki protokollok](./11-agentic-protocols/README.md) | Hogyan kapcsolja össze az MCP, az A2A és az NLWeb az ügynököket eszközökkel, adatokkal és más ügynökökkel. Az MCP-példák az aktuális 2.x-es Python SDK-t használják; a notebook munkafolyamata folyamaton belüli, a távoli A2A-függőségek pedig opcionálisak. | Azonosítsd, hol egyszerűsítheti az integrációt egy szabványos protokoll, és különböztesd meg a helyi együttműködést a távoli A2A-kommunikációtól. |
| [12 – Kontextustervezés](./12-context-engineering/README.md) | A kontextus kiválasztása, szűkítése, elkülönítése és kezelése. | Döntsd el, mi kerüljön a promptba, és mi maradjon ki. |
| [13 – Ügynökmemória](./13-agent-memory/README.md) | Hogyan menthetnek el az ügynökök hasznos információkat az interakciók között. | Válassz egy biztonságos beállítást, amelyre a demód emlékezhet. |
| [14 – Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Az ügynökök és munkafolyamatok keretrendszer-specifikus építőelemei, valamint a LangChain-alapú/LangGraph-ügynökök üzemeltetése a Microsoft Foundryban. | Rendeld hozzá a demód lépéseit a keretrendszer fogalmaihoz. |
| [15 – Számítógép-használó ügynökök](./15-browser-use/README.md) | Hogyan léphetnek kapcsolatba az ügynökök böngészőkkel vagy felhasználói felületekkel, valós példákat is beleértve, például a Microsoft Project Opalt. | Válassz egy böngészős feladatot, amelyhez továbbra is felhasználói megerősítés szükséges. |
| [16 – Skálázható ügynökök üzembe helyezése](./16-deploying-scalable-agents/README.md) | Hogyan alakítható egy prototípusból skálázható, megfigyelhető, éles környezetben működő ügynök a Microsoft Foundryban (üzemeltetett ügynökök, modellirányítás, gyorsítótárazás, értékelési kapuk, füsttesztek). | Sorold fel, milyen éles környezeti szempontokat kell még megoldanod a demódnál: üzemeltetés, irányítás, költség, értékelés. |
| [17 – Helyi AI-ügynökök létrehozása](./17-creating-local-ai-agents/README.md) | Hogyan építhetsz teljes egészében a saját gépeden futó, helyi működésre elsőként tervezett ügynököket a Foundry Local és a Qwen használatával (helyi eszközök, helyi RAG, helyi MCP). | Döntsd el, a demód mely részeinek kell privátnak maradniuk és helyben futniuk. |
| [18 – AI-ügynökök védelme](./18-securing-ai-agents/README.md) | Hogyan tehetők az ügynökök műveletei jobban auditálhatóvá és manipulációt egyértelműen jelzővé. | Döntsd el, a demód mely műveleteit kell naplózni vagy bizonylattal ellátni. |

## Üzembe helyezett ügynökök ellenőrzése füsttesztekkel

Amikor üzembe helyezel egy ügynököt (a 16. leckében), egy **füstteszt** a legolcsóbb első
ellenőrzés arra, hogy a telepítés valóban válaszol-e. Ez a repó használatra kész
katalógusokat tartalmaz a [tests/](./tests/README.md) mappában, az 01., 04., 05. és 16. leckében üzembe helyezhető ügynökökhöz; ezek a
01., 04., 05. és 16. lecke ügynökeihez vannak beállítva, és kapcsolódnak az
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub-
művelethez. Futtasd őket az ügynök lecke szerinti üzembe helyezése után az **Actions** lapon.
A füsttesztek jelentik az első ellenőrzési kaput — az offline és online értékelésről (a 10. és 16. lecke)
mondja el, hogyan mérd fel, *mennyire jó* az ügynök.

## Kulcsfogalmak kezdőbarát megfogalmazásban

### Eszközök

Az eszköz olyasmi, amelyet az ügynök meghívhat, hogy a modellen kívül végezzen el egy feladatot. Egy jó eszköznek
egyértelmű neve, jól körülhatárolt feladata, típusos bemenete, kiszámítható kimenete és biztonságos hibakezelési módja van.
.

A tanfolyami segéd demójában egy eszköz például a következő lehet:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG és tudás

A RAG segít az ügynöknek a forrásanyag alapján válaszolni, ahelyett hogy találgatna. Ebben a
tanfolyamban ez a forrásanyag lehet a leckék README-fájlja, kódmintája vagy a leckékből hivatkozott külső
forrás.

Akkor használj RAG-et, ha a választ dokumentumokkal, adatokkal vagy aktuális
projektfájlokkal kell megalapozni.

### Tervezés

A tervezés akkor hasznos, ha a kérés több lépésből áll. A terv legyen rövid, és
legyen annyira jól látható, hogy a fejlesztő vagy a felhasználó át tudja tekinteni.

A demóhoz például ilyen terv készülhet:

1. Keresd meg az eszközhasználattal kapcsolatos leckéket.
2. Foglald össze a leginkább releváns leckéket.
3. Javasolj egy gyakorlófeladatot.

### Kontextus

A kontextus az, amit a modell éppen lát. Túl kevés kontextus esetén az ügynök
elsiklik a fontos részletek felett. A túl sok kontextus lassabbá, költségesebbé
teheti az ügynököt, vagy könnyebben összezavarhatja.

A jó kontextustervezés azt jelenti, hogy kiválasztjuk a következő modellhíváshoz
szükséges megfelelő információkat.

### Memória

A memória a későbbi használatra elmentett információ. Ne ments el mindent. Csak akkor ments el információt,
ha hasznos és biztonságos, valamint könnyen frissíthető vagy törölhető.

Például hasznos lehet megjegyezni, hogy „a tanuló a Python-példákat részesíti előnyben”.
Az érzékeny személyes adatokat általában nem kell megjegyezni.

### Értékelés és megfigyelhetőség

Az értékelés azt kérdezi: helyesen cselekedett az ügynök?

A megfigyelhetőség azt kérdezi: láthatjuk, hogyan történt?

Éles üzemben működő ügynökök esetén kövesd nyomon a modellhívásokat, az eszközhívásokat és a lekért kontextust,
a késleltetést, a költségeket, a hibákat és a felhasználói visszajelzéseket.

### Megbízhatóság és biztonság

A megbízható ügynökökhöz több kell egy hasznos promptnál. Használj a legkisebb jogosultság elvét követő eszközöket,
kérj emberi jóváhagyást a nagy hatású műveletekhez, szükség esetén takard ki az adatokat, és vezess naplót vagy
készíts bizonylatot azokról a műveletekről, amelyeket auditálni kell.

## 15 perces áttekintő rutin

Minden lecke után végezd el a következőket:

1. **Foglalj össze egy mondatban a leckét.**
2. **Nevezd meg az ügynök új képességét.** Például: eszközhasználat, visszakeresés,
   tervezés, memória, megfigyelhetőség vagy biztonság.
3. **Építsd be a kurzussegéd demójába.** Mi változik most a demóban?
4. **Keresd meg a kockázatot.** Mi romolhat el, ha visszaélnek ezzel a képességgel?
5. **Írj egy tesztkérdést.** Hogyan ellenőriznéd, hogy az ügynök megfelelően viselkedik-e?

## Gyors önellenőrzés

Mielőtt továbblépnél, próbálj meg választ adni ezekre a kérdésekre:

1. Mire képes egy ügynök önállóan, amire egy hagyományos chatbot nem?
2. Milyen eszközre lenne először szüksége az ügynöködnek, és miért?
3. Milyen tudásforrásra kellene támaszkodnia az ügynök válaszának?
4. Milyen kontextust kellene belefoglalni a következő modellhívásba?
5. Mire kellene emlékeznie az ügynöknek, és mit kellene kerülnie a tárolásban?
6. Mikor kellene az ügynöknek emberi jóváhagyást kérnie?
7. Milyen naplók, nyomkövetési adatok vagy bizonylatok segítenének később az ügynök hibakeresésében vagy auditálásában?

## Javasolt zárófeladat

A kurzus végén építs egy kis ügynököt, amely segít a tanulónak eligazodni ebben a
kódtárban.

Minimális változat:

- Fogadjon el egy témát a felhasználótól.
- Keresse meg a témához leginkább kapcsolódó leckéket.
- Foglalja össze, mit érdemes először elolvasni.
- Javasoljon egy gyakorlati feladatot.
- Mutassa meg, mely leckefájlokat vagy hivatkozásokat használta.

Bővített változat:

- Jegyezze meg a tanuló által előnyben részesített programozási nyelvet.
- Válaszadás előtt készítsen egyszerű tervet.
- A végső válasz előtt végezzen önellenőrzést.
- Naplózza az eszközhívásokat és a lekért forrásokat.
- Kérjen megerősítést böngésző megnyitása vagy UI-automatizálási feladatok végrehajtása előtt.

Ez egy kicsi, de valósághű lehetőséget ad arra, hogy egyetlen projektben gyakorold az eszközök, a RAG, a tervezés,
a kontextus, a memória, a megfigyelhetőség és a megbízhatóság használatát.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->