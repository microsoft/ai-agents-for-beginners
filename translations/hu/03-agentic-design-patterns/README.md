[![Hogyan tervezzünk jó MI-ügynököket](../../../translated_images/hu/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Kattints a fenti képre a lecke videójának megtekintéséhez)_
# MI-ügynökök tervezési alapelvei

## Bevezetés

Az MI-ügynökalapú rendszerek létrehozásának számos módja van. Mivel a kétértelműség a generatív MI tervezésének sajátossága, nem pedig hibája, a mérnököknek néha nehéz eldönteniük, hol is kezdjék. Létrehoztunk egy emberközpontú UX-tervezési alapelvekből álló készletet, amely lehetővé teszi a fejlesztők számára, hogy ügyfélközpontú, ügynökalapú rendszereket építsenek az üzleti igények megoldására. Ezek a tervezési alapelvek nem előíró jellegű architektúrát határoznak meg, hanem kiindulópontot jelentenek azoknak a csapatoknak, amelyek ügynöki élményeket terveznek és valósítanak meg.

Általánosságban az ügynököknek a következőket kell tenniük:

- Bővíteniük és skálázniuk kell az emberi képességeket (ötletelés, problémamegoldás, automatizálás stb.)
- Ki kell tölteniük az ismerethiányokat (segíteniük kell az ismeretkörök gyors elsajátításában, fordításban stb.)
- Elő kell segíteniük és támogatniuk kell az együttműködést úgy, ahogyan egyénileg másokkal dolgozni szeretünk
- Jobbá kell tenniük minket (pl. életvezetési tanácsadóként/feladatmesterként, segítve az érzelmi önszabályozás és a tudatos jelenlét készségeinek elsajátítását, a reziliencia fejlesztését stb.)

## A lecke témái

- Mik az ügynökalapú tervezési alapelvek?
- Milyen irányelveket érdemes követni ezeknek a tervezési alapelveknek a megvalósítása során?
- Milyen példák vannak a tervezési alapelvek használatára?

## Tanulási célok

A lecke elvégzése után képes leszel:

1. Elmagyarázni, mik az ügynökalapú tervezési alapelvek
2. Elmagyarázni az ügynökalapú tervezési alapelvek használatára vonatkozó irányelveket
3. Megérteni, hogyan lehet ügynököt építeni az ügynökalapú tervezési alapelvek használatával

## Az ügynökalapú tervezési alapelvek

![Ügynökalapú tervezési alapelvek](../../../translated_images/hu/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Ügynök (tér)

Ez az a környezet, amelyben az ügynök működik. Ezek az alapelvek útmutatást adnak ahhoz, hogyan tervezzünk ügynököket a fizikai és digitális világban való tevékenységhez.

- **Összekapcsolás, nem elszigetelés** – segítsük az emberek összekapcsolódását másokkal, eseményekkel és hasznosítható tudással, hogy lehetővé tegyük az együttműködést és a kapcsolódást.
- Az ügynökök összekapcsolják az eseményeket, a tudást és az embereket.
- Az ügynökök közelebb hozzák egymáshoz az embereket. Nem az emberek helyettesítésére vagy lekicsinylésére tervezték őket.
- **Könnyen elérhető, mégis időnként láthatatlan** – az ügynök többnyire a háttérben működik, és csak akkor jelez nekünk, amikor ez releváns és helyénvaló.
  - Az ügynök könnyen felfedezhető és elérhető a jogosult felhasználók számára bármely eszközön vagy platformon.
  - Az ügynök támogatja a multimodális bemeneteket és kimeneteket (hang, beszéd, szöveg stb.).
  - Az ügynök zökkenőmentesen válthat az előtér és a háttér, valamint a proaktív és reaktív működés között, a felhasználói igények érzékelése alapján.
  - Az ügynök láthatatlan formában is működhet, a háttérfolyamatok útvonala és a többi ügynökkel való együttműködése azonban átlátható a felhasználó számára, és a felhasználó szabályozhatja azt.

### Ügynök (idő)

Ez azt mutatja be, hogyan működik az ügynök az idő múlásával. Ezek az alapelvek útmutatást adnak ahhoz, hogyan tervezzünk a múlton, a jelenen és a jövőn átívelően együttműködő ügynököket.

- **Múlt**: A történtek átgondolása, beleértve az állapotot és a kontextust is.
  - Az ügynök a gazdagabb múltbeli adatok elemzésére támaszkodva relevánsabb eredményeket nyújt, és nem csupán az eseményt, az embereket vagy az állapotokat veszi figyelembe.
  - Az ügynök kapcsolatokat hoz létre a múltbeli eseményekből, és aktívan felidézi az emlékeit, hogy a jelenlegi helyzetekben is megfelelően működjön.
- **Jelen**: Több ösztönzés, kevesebb értesítés.
  - Az ügynök átfogó megközelítést alkalmaz az emberekkel való interakcióban. Esemény bekövetkezésekor az ügynök túlmutat a statikus értesítésen és más statikus formaságokon. Egyszerűsítheti a folyamatokat, vagy dinamikusan generálhat jelzéseket, hogy a megfelelő pillanatban irányítsa a felhasználó figyelmét.
  - Az ügynök a kontextuális környezet, a társadalmi és kulturális változások alapján, a felhasználói szándékhoz igazítva nyújt információt.
  - Az ügynökkel folytatott interakció fokozatos lehet, és idővel egyre összetettebbé válhat, hogy hosszú távon képessé tegye a felhasználókat.
- **Jövő**: Alkalmazkodás és fejlődés.
  - Az ügynök alkalmazkodik a különféle eszközökhöz, platformokhoz és modalitásokhoz.
  - Az ügynök alkalmazkodik a felhasználói viselkedéshez és a hozzáférhetőségi igényekhez, valamint szabadon testreszabható.
  - Az ügynök folyamatos felhasználói interakciók révén formálódik és fejlődik.

### Ügynök (alap)

Ezek az ügynök tervezésének központi elemei.

- **Fogadjuk el a bizonytalanságot, de építsünk bizalmat**.
  - Az ügynökkel kapcsolatban bizonyos fokú bizonytalanság várható. A bizonytalanság az ügynöktervezés egyik kulcsfontosságú eleme.
  - A bizalom és az átláthatóság az ügynöktervezés alapvető rétegei.
  - Az emberek szabályozzák, hogy az ügynök be- vagy kikapcsolt állapotban legyen-e, és az ügynök állapota mindig jól látható.

## Irányelvek ezen alapelvek megvalósításához

Az előző tervezési alapelvek alkalmazásakor kövesd az alábbi irányelveket:

1. **Átláthatóság**: Tájékoztasd a felhasználót arról, hogy MI vesz részt a folyamatban, hogyan működik (beleértve a korábbi műveleteket is), és hogyan adhat visszajelzést, illetve módosíthatja a rendszert.
2. **Irányítás**: Tedd lehetővé a felhasználónak a rendszer és annak jellemzői testreszabását, a beállítások megadását és személyre szabását, valamint az irányítást felette (beleértve az elfelejtés lehetőségét is).
3. **Következetesség**: Törekedj következetes, többmodalitású élmény biztosítására az eszközök és végpontok között. Lehetőség szerint használj ismerős felhasználói felületi és felhasználói élményt meghatározó elemeket (pl. mikrofonikont a hangalapú interakcióhoz), és a lehető legnagyobb mértékben csökkentsd az ügyfél kognitív terhelését (pl. tömör válaszokkal, vizuális segédletekkel és „További tudnivalók” tartalommal).

## Utazási ügynök tervezése ezen alapelvek és irányelvek segítségével

Képzeld el, hogy egy utazási ügynököt tervezel; így gondolkodhatsz a tervezési alapelvek és irányelvek alkalmazásáról:

1. **Átláthatóság** – Tudasd a felhasználóval, hogy az utazási ügynök MI-alapú. Adj néhány alapvető útmutatást a használat megkezdéséhez (pl. „Helló” üzenet, példakérések). Ezt egyértelműen tüntesd fel a termékoldalon. Mutasd meg a felhasználó által korábban feltett kérések listáját. Tedd egyértelművé, hogyan adható visszajelzés (pozitív és negatív értékelés, „Visszajelzés küldése” gomb stb.). Világosan fogalmazd meg, hogy az ügynök használatára vagy témaköreire vonatkoznak-e korlátozások.
2. **Irányítás** – Tedd egyértelművé, hogyan módosíthatja a felhasználó az ügynököt a létrehozása után, például a System Prompt segítségével. Tedd lehetővé a felhasználónak az ügynök válaszainak részletességét, írásstílusát és azokat az esetleges korlátozásokat is beállítani, amelyek meghatározzák, miről ne beszéljen az ügynök. Engedd meg a felhasználónak a kapcsolódó fájlok és adatok, kérések, valamint korábbi beszélgetések megtekintését és törlését.
3. **Következetesség** – Gondoskodj róla, hogy a „Kérés megosztása”, „Fájl vagy fénykép hozzáadása”, illetve „Személy vagy dolog megcímkézése” műveletek ikonjai szabványosak és könnyen felismerhetők legyenek. A gemkapocs ikont használd az ügynökkel való fájlfeltöltés vagy -megosztás jelzésére, a képikont pedig a grafikai elemek feltöltésének jelzésére.

## Mintakódok

Használd ugyanazt a CLI-bejelentkezést, Foundry-projektet és modelltelepítést, mint az 01. és 02. leckében. Ha hitelesítési hiba történik, fiókváltás előtt ellenőrizd a [bérlői, előfizetési és projektbeli szerepkört](../00-course-setup/README.md#verify-your-setup).

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## További kérdéseid vannak az MI-ügynökök tervezési mintáiról?

Csatlakozz a [Microsoft Foundry Discordhoz](https://discord.com/invite/ATgtXmAS5D), ahol találkozhatsz más tanulókkal, részt vehetsz konzultációs alkalmakon, és választ kaphatsz az MI-ügynökökkel kapcsolatos kérdéseidre.

## További források

- <a href="https://openai.com" target="_blank">Gyakorlatok az ügynökalapú MI-rendszerek irányítására | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">The HAX Toolkit Project – Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Felelős MI-eszköztár</a>

## Előző lecke

[Az ügynökalapú keretrendszerek felfedezése](../02-explore-agentic-frameworks/README.md)

## Következő lecke

[Eszközhasználati tervezési minta](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->