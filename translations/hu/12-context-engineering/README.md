# Kontextusmérnökség AI-ügynökökhöz

[![Kontextusmérnökség](../../../translated_images/hu/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(A fenti képre kattintva megtekintheti a lecke videóját)_

Fontos megérteni annak az alkalmazásnak az összetettségét, amelyhez AI-ügynököt építünk, hogy megbízható ügynököt hozhassunk létre. Olyan AI-ügynököket kell építenünk, amelyek hatékonyan kezelik az információkat, és így a prompttervezésen túlmutató összetett igényeket is kielégítenek.

Ebben a leckében azt vizsgáljuk meg, mi a kontextusmérnökség, és milyen szerepet játszik az AI-ügynökök építésében.

## Bevezetés

A leckében a következőket vesszük át:

• **Mi a kontextusmérnökség** és miben különbözik a prompttervezéstől.

• **Hatékony kontextusmérnökségi stratégiák**, beleértve az információk megírását, kiválasztását, tömörítését és elkülönítését.

• **Gyakori kontextushibák** amelyek kisiklatják az AI-ügynököt, és azok kijavítása.

## Tanulási célok

A lecke elvégzése után meg fogja érteni, hogyan lehet:

• **meghatározni a kontextusmérnökséget** és megkülönböztetni a prompttervezéstől.

• **azonosítani a kontextus fő összetevőit** a nagy nyelvi modelleket használó (LLM) alkalmazásokban.

• **stratégiákat alkalmazni a kontextus megírására, kiválasztására, tömörítésére és elkülönítésére** az ügynök teljesítményének javítása érdekében.

• **felismerni a gyakori kontextushibákat** például a mérgezést, a figyelemelterelést, a zavart és az ütközést, valamint enyhítő intézkedéseket alkalmazni.

## Mi a kontextusmérnökség?

Az AI-ügynökök esetében a kontextus határozza meg, hogy az ügynök milyen műveletek végrehajtását tervezi. A kontextusmérnökség annak biztosítását jelenti, hogy az AI-ügynök a feladat következő lépésének elvégzéséhez szükséges információkkal rendelkezzen. A kontextusablak mérete korlátozott, ezért az ügynökök fejlesztőiként olyan rendszereket és folyamatokat kell kialakítanunk, amelyek kezelik a kontextusablakban lévő információk hozzáadását, eltávolítását és tömörítését.

### Prompttervezés és kontextusmérnökség

A prompttervezés statikus utasítások egyetlen készletére összpontosít, amely szabályokkal hatékonyan irányítja az AI-ügynököket. A kontextusmérnökség ezzel szemben annak módja, hogy miként kezeljünk dinamikus információkészletet – beleértve a kezdeti promptot is –, hogy az AI-ügynök idővel is rendelkezzen mindazzal, amire szüksége van. A kontextusmérnökség lényege, hogy ez a folyamat megismételhető és megbízható legyen.

### A kontextus típusai

[![A kontextus típusai](../../../translated_images/hu/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Fontos észben tartani, hogy a kontextus nem egyetlen dolog. Az AI-ügynök számára szükséges információk sokféle forrásból származhatnak, és nekünk kell gondoskodnunk arról, hogy az ügynök hozzáférjen ezekhez a forrásokhoz:

Az AI-ügynök által kezelendő kontextus típusai többek között a következők:

• **Utasítások:** Ezek olyanok, mint az ügynök „szabályai”: promptok, rendszerüzenetek, néhány példán alapuló minták (amelyek megmutatják az AI-nak, hogyan végezzen el valamit), valamint az általa használható eszközök leírásai. Itt kapcsolódik össze a prompttervezés és a kontextusmérnökség.

• **Tudás:** Ide tartoznak a tények, az adatbázisokból lekért információk, illetve az ügynök által felhalmozott hosszú távú emlékek. Ez magában foglalja a Retrieval Augmented Generation, azaz a visszakereséssel bővített generálás (RAG) rendszerének integrálását is, ha az ügynöknek különböző tudástárakhoz és adatbázisokhoz kell hozzáférnie.

• **Eszközök:** Ezek azok a külső függvények, API-k és MCP-szerverek definíciói, amelyeket az ügynök meghívhat, valamint az ezek használata során kapott visszajelzések (eredményei) .

• **Beszélgetési előzmények:** A felhasználóval folytatott párbeszéd. Idővel ezek a beszélgetések hosszabbá és összetettebbé válnak, így egyre több helyet foglalnak el a kontextusablakban.

• **Felhasználói preferenciák:** A felhasználó kedveléseiről vagy ellenérzéseiről idővel szerzett információk. Ezek eltárolhatók és előhívhatók a fontos döntések meghozatalakor, hogy segítsék a felhasználót.

## Stratégiák a hatékony kontextusmérnökséghez

### Tervezési stratégiák

[![A kontextusmérnökség bevált gyakorlatai](../../../translated_images/hu/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

A jó kontextusmérnökség a megfelelő tervezéssel kezdődik. A következő megközelítés segít átgondolni, hogyan alkalmazhatja a kontextusmérnökség elvét:

1. **Határozza meg egyértelműen az eredményeket** – Világosan meg kell határozni, milyen eredményeket várunk az AI-ügynökökre bízott feladatoktól. Válaszolja meg a kérdést: „Milyen lesz a világ, amikor az AI-ügynök befejezte a feladatát?” Más szóval: milyen változásnak kell bekövetkeznie, milyen információhoz kell jutnia vagy milyen választ kell kapnia a felhasználónak az AI-ügynökkel való interakció után?
2. **Térképezze fel a kontextust** – Miután meghatározta az AI-ügynök által elérendő eredményeket, válaszolnia kell a következő kérdésre: „Milyen információra van szüksége az AI-ügynöknek a feladat elvégzéséhez?” Így elkezdheti feltérképezni, hol találhatók ezek az információk.
3. **Hozzon létre kontextusfolyamatokat** – Most, hogy már tudja, hol találhatók az információk, azt kell megválaszolnia: „Hogyan fogja az ügynök megszerezni ezeket az információkat?” Erre többféle megoldás létezik, például a RAG, az MCP-szerverek és más eszközök használata.

### Gyakorlati stratégiák

A tervezés fontos, de amint az információk elkezdenek beáramlani az ügynök kontextusablakába, gyakorlati stratégiákra van szükségünk a kezelésükhöz:

#### A kontextus kezelése

Bár bizonyos információk automatikusan kerülnek be a kontextusablakba, a kontextusmérnökség aktívabb szerepvállalást jelent az információk kezelésében. Ehhez többféle stratégia is alkalmazható:

 1. **Az ügynök jegyzettömbje**
 Ez lehetővé teszi, hogy az AI-ügynök egyetlen munkamenet során feljegyezze az aktuális feladattal és a felhasználói interakciókkal kapcsolatos lényeges információkat. Ennek a kontextusablakon kívül, egy fájlban vagy futásidejű objektumban kell lennie, ahonnan az ügynök szükség esetén később előhívhatja a munkamenet során.

 2. **Emlékek**
 A jegyzettömbök hasznosak az egyetlen munkamenet kontextusablakán kívüli információk kezelésére. Az emlékek lehetővé teszik, hogy az ügynökök több munkameneten át tárolják és előhívják a releváns információkat. Ezek közé tartozhatnak összefoglalók, felhasználói preferenciák és a jövőbeni fejlesztéshez felhasználható visszajelzések.

 3. **A kontextus tömörítése**
  Amikor a kontextusablak megtelik, és közel kerül a határértékéhez, olyan technikák alkalmazhatók, mint az összefoglalás és a rövidítés. Ez jelentheti a legfontosabb információk megtartását vagy a régebbi üzenetek eltávolítását.
  
 4. **Többügynökös rendszerek**
  A többügynökös rendszer fejlesztése a kontextusmérnökség egyik formája, mivel minden ügynöknek saját kontextusablaka van. A rendszerek építésekor azt is meg kell tervezni, hogyan osztjuk meg és adjuk át a kontextust a különböző ügynökök között.
  
 5. **Homokozókörnyezetek**
  Ha egy ügynöknek kódot kell futtatnia vagy egy dokumentumban nagy mennyiségű információt kell feldolgoznia, az eredmények feldolgozása sok tokent igényelhet. Ahelyett, hogy mindezt a kontextusablakban tárolnánk, az ügynök homokozókörnyezetet használhat a kód futtatására, és csak az eredményeket, valamint az egyéb releváns információkat olvashatja be.
  
 6. **Futásidejű állapotobjektumok**
   Ez információtárolók létrehozásával valósítható meg, amelyek kezelik azokat a helyzeteket, amikor az ügynöknek hozzá kell férnie bizonyos információkhoz. Összetett feladat esetén az ügynök ezekben lépésről lépésre eltárolhatja az egyes részfeladatok eredményeit, így a kontextus csak az adott részfeladathoz kapcsolódó információkat tartalmazza.

#### A kontextus ellenőrzése

E stratégiák valamelyikének alkalmazása után érdemes ellenőrizni, hogy a modell következő hívása ténylegesen mit kapott meg. Hasznos hibakeresési kérdés:

> Túl sok kontextust töltött be az ügynök, rossz kontextust töltött be, vagy kihagyta a számára szükséges kontextust?

A kérdés megválaszolásához nem kell naplózni a nyers promptokat, az eszközök kimeneteit vagy az emlékek tartalmát. Éles környezetben inkább olyan rövid kontextus-ellenőrzési rekordokat használjon, amelyek darabszámokat, azonosítókat, hash-eket és szabályzati címkéket rögzítenek:

- **Kiválasztás:** Kövesse nyomon, hogy hány lehetséges szövegrészletet, eszközt vagy emléket vettek számításba, ezek közül hányat választottak ki, valamint azt, hogy milyen szabály vagy pontszám alapján szűrték ki a többit.
- **Tömörítés:** Rögzítse a forrástartományt vagy a trace id-t, az összefoglaló azonosítóját, a tömörítés előtti és utáni becsült tokenszámot, valamint azt, hogy a nyers tartalom kimaradt-e a következő hívásból.
- **Elkülönítés:** Jegyezze fel, melyik részfeladat futott külön ügynökben, munkamenetben vagy homokozóban, milyen korlátozott összefoglaló érkezett vissza, illetve hogy a nagy eszközkimenet a szülőügynök kontextusán kívül maradt-e.
- **Memória és RAG:** A teljes lekért szöveg helyett tárolja a lekért dokumentumok azonosítóit, a memóriaazonosítókat, a pontszámokat, a kiválasztott azonosítókat és a kitakarás állapotát.
- **Biztonság és adatvédelem:** Az érzékeny prompts szövege, eszközargumentumok, eszközeredmények vagy felhasználói emlékek tartalma helyett részesítse előnyben a hash-eket, azonosítókat, tokenkategóriákat és szabályzati címkéket.

A cél nem az, hogy több kontextust őrizzünk meg. Csupán annyi bizonyítékot kell hagynunk, hogy a fejlesztő meg tudja állapítani, melyik kontextusstratégia futott le, és a kívánt módon módosította-e a modell következő hívását.

### Példa a kontextusmérnökségre

Tegyük fel, hogy azt szeretnénk, ha egy AI-ügynök **"Foglaljon nekem egy utat Párizsba."**

• Egy egyszerű, kizárólag prompttervezést használó ügynök talán csak ennyit válaszolna: **"Rendben, mikor szeretne Párizsba utazni?**". Csak a közvetlenül feltett kérdését dolgozta fel, abban a pillanatban, amikor a felhasználó feltette.

• A tárgyalt kontextusmérnökségi stratégiákat alkalmazó ügynök ennél sokkal többet tenne. Mielőtt válaszolna, a rendszere például:

  ◦ **ellenőrizné a naptárát** a szabad időpontokért (valós idejű adatok lekérésével).

 ◦ **felidézné korábbi utazási preferenciáit** (a hosszú távú memóriából) például az előnyben részesített légitársaságot, a költségkeretet vagy azt, hogy a közvetlen járatokat részesíti-e előnyben.

 ◦ **azonosítaná az elérhető eszközöket** a repülőjegy- és szállásfoglaláshoz.

- Ezután például így válaszolhatna: „Szia [Your Name]! Látom, hogy október első hetében ráér. Keressek közvetlen járatokat Párizsba a [Preferred Airline] az Ön szokásos, [Budget]keretén belül?” Ez a gazdagabb, kontextust figyelembe vevő válasz jól mutatja a kontextusmérnökség erejét.

## Gyakori kontextushibák

### Kontextusmérgezés

**Mi ez?:** Amikor egy hallucináció (az LLM által generált hamis információ) vagy egy hiba bekerül a kontextusba, és az ügynök ismételten hivatkozik rá, így lehetetlen célokat próbál elérni vagy értelmetlen stratégiákat alakít ki.

**Mit tegyünk?:** Alkalmazzon **kontextusellenőrzést** és **elkülönítést**. Ellenőrizze az információkat, mielőtt bekerülnek a hosszú távú memóriába. Ha potenciális mérgezést észlel, indítson új kontextusszálakat, hogy megakadályozza a hibás információ terjedését.

**Példa az utazásfoglalásra:** Az ügynök hallucinál egy **közvetlen járatot egy kisebb helyi repülőtérről egy távoli nemzetközi városba** amely valójában nem is indít nemzetközi járatokat. Ez a nem létező járatra vonatkozó adat bekerül a kontextusba. Később, amikor arra kéri az ügynököt, hogy foglaljon, az újra és újra megpróbál jegyet keresni erre a lehetetlen útvonalra, ami ismétlődő hibákhoz vezet.

**Megoldás:** Vezessen be egy lépést, amely **valós idejű API-val ellenőrzi a járatok és útvonalak létezését** _mielőtt_ a járatra vonatkozó adat bekerülne az ügynök munkakontextusába. Ha az ellenőrzés sikertelen, a hibás információ „karanténba kerül”, és a továbbiakban nem használják fel.

### Kontextusból eredő figyelemelterelés

**Mi ez?:** Amikor a kontextus annyira nagyra nő, hogy a modell túlságosan az összegyűlt előzményekre összpontosít, és nem arra, amit a tanítás során megtanult. Ez ismétlődő vagy haszontalan műveletekhez vezethet. A modellek már azelőtt is hibázni kezdhetnek, hogy a kontextusablak megtelne.

**Mit tegyünk?:** Használjon **kontextus-összefoglalást**. Rendszeresen tömörítse rövidebb összefoglalókba az összegyűlt információkat, megtartva a fontos részleteket és eltávolítva a fölösleges előzményeket. Ez segít „újraindítani” a fókuszt.

**Példa az utazásfoglalásra:** Már hosszú ideje beszélgetnek különféle álomutazási célpontokról, többek között részletesen felelevenítik a két évvel ezelőtti hátizsákos útját. Amikor végül azt kéri, hogy **"keressen nekem egy olcsó repülőjegyet** **a következő hónapra****,"** az ügynök belegabalyodik a régi, irreleváns részletekbe, és tovább kérdez a hátizsákos felszereléséről vagy a korábbi útiterveiről, miközben figyelmen kívül hagyja az aktuális kérését.

**Megoldás:** Bizonyos számú forduló után, vagy ha a kontextus túl nagyra nő, az ügynöknek **össze kell foglalnia a beszélgetés legutóbbi és legrelevánsabb részeit** – az aktuális utazási dátumokra és úti célra összpontosítva –, majd ezt a tömörített összefoglalót kell használnia a következő LLM-híváshoz, a kevésbé releváns korábbi beszélgetés elhagyásával.

### Kontextusból eredő zavar

**Mi ez?:** Amikor a szükségtelen kontextus – gyakran a túl sok rendelkezésre álló eszköz miatt – arra készteti a modellt, hogy rossz válaszokat adjon vagy irreleváns eszközöket hívjon meg. A kisebb modellek különösen hajlamosak erre.

**Mit tegyünk?:** Alkalmazzon **eszközkészlet-kezelést** RAG-technikák használatával. Tárolja az eszközleírásokat egy vektoradatbázisban, és válassza ki _csak_ az egyes feladatokhoz leginkább releváns eszközöket. Kutatások szerint érdemes 30 alatt tartani a kiválasztott eszközök számát.

**Példa az utazásfoglalásra:** Az ügynök több tucat eszközhöz fér hozzá: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, és így tovább. Ön pedig ezt kérdezi: **"„Mi a legjobb módja annak, hogy közlekedjek Párizsban?"** A rengeteg eszköz miatt az ügynök összezavarodik, és megpróbálja meghívni a következőt: `book_flight` _valamin belül_ vagy a következőt: `rent_car` pedig Ön a tömegközlekedést részesíti előnyben, mivel az eszközleírások átfedhetik egymást, vagy az ügynök egyszerűen nem tudja eldönteni, melyik a legjobb.

**Megoldás:** Használjon **RAG-ot az eszközleírások felett**. Amikor arról kérdez, hogyan közlekedjen Párizsban, a rendszer dinamikusan lekéri _csak_ a leginkább releváns eszközöket, például a következőt: `rent_car` vagy a következőt: `public_transport_info` a lekérdezése alapján, majd a fókuszált eszközkészletet adja át az LLM-nek.

### Kontextusütközés

**Mi ez?:** Amikor a kontextus egymásnak ellentmondó információkat tartalmaz, ami következetlen gondolatmenethez vagy rossz végső válaszokhoz vezet. Ez gyakran akkor fordul elő, amikor az információk több lépésben érkeznek, és a korai, hibás feltételezések a kontextusban maradnak.

**Mit tegyünk?:** Használjon **kontextustisztítást** és **kiszervezést**. A tisztítás az elavult vagy ellentmondó információk eltávolítását jelenti, amikor új részletek érkeznek. A kiszervezés külön „jegyzettömb-munkaterületet” biztosít a modellnek az információk feldolgozásához, így azok nem zsúfolják tele a fő kontextust.

**Utazásfoglalási példa:** Kezdetben azt mondod az ügynöködnek, **"Turistaosztályon szeretnék repülni."** Később a beszélgetés során meggondolod magad, és azt mondod, **"Igazából ezen az úton inkább business osztályon szeretnék utazni."** Ha mindkét utasítás a kontextusban marad, az ügynök ellentmondásos keresési eredményeket kaphat, vagy összezavarodhat, hogy melyik preferenciát részesítse előnyben.

**Megoldás:** Alkalmazz **kontextusritkítást**. Amikor egy új utasítás ellentmond egy réginek, a régebbi utasítás törlődik vagy kifejezetten felülírják a kontextusban. Alternatívaként az ügynök használhat egy **jegyzettömböt** az ellentmondó preferenciák összeegyeztetésére a döntés előtt, így biztosítva, hogy a cselekvéseit csak a végső, következetes utasítás irányítsa.

## Több kérdésed van a kontextustervezésről?

Csatlakozz a [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) közösséghez, ahol találkozhatsz más tanulókkal, részt vehetsz fogadóórákon, és választ kaphatsz az AI-ügynökökkel kapcsolatos kérdéseidre.
## Előző lecke

[Ügynöki protokollok](../11-agentic-protocols/README.md)

## Következő lecke

[Memória az AI-ügynökök számára](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->