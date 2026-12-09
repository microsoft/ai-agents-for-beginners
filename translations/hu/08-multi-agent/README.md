[![Többügynökös tervezés](../../../translated_images/hu/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(A lecke videójának megtekintéséhez kattintson a fenti képre)_

# Többügynökös tervezési minták

Amint elkezd dolgozni egy több ügynököt használó projekten, figyelembe kell vennie a többügynökös tervezési mintát. Az azonban nem feltétlenül egyértelmű, hogy mikor érdemes több ügynökre váltani, és milyen előnyökkel jár ez.

## Bevezetés

A [többügynökös jegyzetfüzet](./code_samples/08-python-agent-framework.ipynb) egyetlen Foundry-telepítést használ az összes ügynökhöz. Végezze el a [kurzus beállítását](../00-course-setup/README.md#verify-your-setup); ehhez a jegyzetfüzethez nincs szükség Bing-kapcsolatra.

Ebben a leckében a következő kérdésekre keressük a választ:

- Milyen esetekben alkalmazhatók a többügynökös megoldások?
- Milyen előnyei vannak annak, ha több ügynököt használunk egyetlen, több feladatot végző ügynök helyett?
- Melyek a többügynökös tervezési minta megvalósításának építőelemei?
- Hogyan követhetjük nyomon, hogy a több ügynök miként lép kapcsolatba egymással?

## Tanulási célok

A lecke elvégzése után képes lesz:

- Azonosítani azokat az eseteket, amikor a többügynökös megoldások alkalmazhatók
- Felismerni a több ügynök használatának előnyeit egyetlen ügynökkel szemben.
- Megérteni a többügynökös tervezési minta megvalósításának építőelemeit.

Mi a tágabb kép?

*A többügynökös megoldások olyan tervezési mintát alkotnak, amely lehetővé teszi, hogy több ügynök együtt dolgozzon egy közös cél elérésén*.

Ezt a mintát számos területen alkalmazzák, többek között a robotikában, az autonóm rendszerekben és az elosztott számítástechnikában.

## Esetek, amelyekben a többügynökös megoldások alkalmazhatók

Milyen esetekben érdemes több ügynököt használni? Számos olyan helyzet van, amikor előnyös több ügynök alkalmazása, különösen a következő esetekben:

- **Nagy munkaterhelés**: A nagy munkaterhelés kisebb feladatokra bontható, amelyeket különböző ügynökökhöz rendelhetünk, így párhuzamos feldolgozás és gyorsabb befejezés válik lehetővé. Erre példa egy nagy adatfeldolgozási feladat.
- **Összetett feladatok**: Az összetett feladatok – a nagy munkaterheléshez hasonlóan – kisebb részfeladatokra bonthatók, és különböző ügynökökhöz rendelhetők, amelyek mindegyike a feladat egy meghatározott aspektusára szakosodik. Jó példa erre az autonóm járművek esete, ahol különböző ügynökök kezelik a navigációt, az akadályok észlelését és a más járművekkel folytatott kommunikációt.
- **Sokrétű szaktudás**: A különböző ügynökök eltérő szaktudással rendelkezhetnek, így hatékonyabban kezelhetik a feladat különböző aspektusait, mint egyetlen ügynök. Jó példa erre az egészségügy, ahol az ügynökök a diagnosztikát, a kezelési terveket és a betegek megfigyelését kezelhetik.

## A többügynökös megoldások előnyei egyetlen ügynökkel szemben

Egyetlen ügynökből álló rendszer jól működhet egyszerű feladatoknál, összetettebb feladatok esetén azonban a több ügynök használata számos előnnyel járhat:

- **Specializáció**: Minden ügynök egy adott feladatra szakosítható. Ha egyetlen ügynök nem specializálódik, akkor mindent el tud végezni, de összetett feladat esetén összezavarodhat, hogy mit kell tennie. Előfordulhat például, hogy olyan feladatot végez el, amelyre nem ő a legalkalmasabb.
- **Skálázhatóság**: A rendszerek bővítése egyszerűbb további ügynökök hozzáadásával, mint egyetlen ügynök túlterhelésével.
- **Hibatűrés**: Ha az egyik ügynök meghibásodik, a többi tovább működhet, biztosítva a rendszer megbízhatóságát.

Vegyünk például egy utazásfoglalást egy felhasználó számára. Egyetlen ügynökből álló rendszernek az utazásfoglalás minden aspektusát kezelnie kellene, a repülőjegyek keresésétől a szállodák és bérautók foglalásáig. Ahhoz, hogy mindezt egyetlen ügynökkel meg lehessen valósítani, az ügynöknek minden feladat kezeléséhez szükséges eszközökkel kellene rendelkeznie. Ez egy összetett, monolitikus rendszert eredményezhet, amelyet nehéz karbantartani és bővíteni. Ezzel szemben egy többügynökös rendszerben külön ügynökök szakosodhatnának a repülőjegyek keresésére, valamint a szállodák és bérautók foglalására. Így a rendszer modulárisabb, könnyebben karbantartható és skálázható lenne.

Hasonlítsuk ezt össze egy családi tulajdonban lévő utazási irodával és egy franchise-ként működő utazási irodával. A családi vállalkozásban egyetlen ügynök kezelné az utazásfoglalás minden aspektusát, míg a franchise-ban különböző ügynökök foglalkoznának a folyamat különböző részeivel.

## A többügynökös tervezési minta megvalósításának építőelemei

A többügynökös tervezési minta megvalósítása előtt meg kell értenie az azt alkotó építőelemeket.

Tegyük kézzelfoghatóbbá a dolgot azzal, hogy ismét egy felhasználó számára történő utazásfoglalás példáját vesszük alapul. Ebben az esetben az építőelemek a következők:

- **Ügynökök közötti kommunikáció**: A repülőjegyek keresésére, valamint a szállodák és bérautók foglalására szolgáló ügynököknek kommunikálniuk kell egymással, és meg kell osztaniuk a felhasználó preferenciáira és korlátaira vonatkozó információkat. El kell döntenie, hogy milyen protokollokat és módszereket használjanak ehhez a kommunikációhoz. Konkrétan ez azt jelenti, hogy a repülőjegyeket kereső ügynöknek kommunikálnia kell a szállodafoglaló ügynökkel, hogy a szállodát a repülőjárattal azonos napokra foglalják le. Ez azt jelenti, hogy az ügynököknek meg kell osztaniuk egymással a felhasználó utazási dátumaira vonatkozó információkat, tehát el kell döntenie, *mely ügynökök milyen információt és hogyan osztanak meg egymással*.
- **Koordinációs mechanizmusok**: Az ügynököknek össze kell hangolniuk a tevékenységüket, hogy teljesüljenek a felhasználó preferenciái és korlátai. A felhasználó preferenciája lehet például, hogy a szállodát a repülőtér közelében szeretné, míg korlátozásként merülhet fel, hogy bérautók csak a repülőtéren érhetők el. Ez azt jelenti, hogy a szállodafoglaló ügynöknek össze kell hangolnia a tevékenységét a bérautót foglaló ügynökkel, hogy teljesüljenek a felhasználó preferenciái és korlátai. Tehát el kell döntenie, *hogyan hangolják össze az ügynökök a tevékenységüket*.
- **Ügynökarchitektúra**: Az ügynököknek rendelkezniük kell olyan belső struktúrával, amely lehetővé teszi számukra a döntéshozatalt és a felhasználóval folytatott interakciókból való tanulást. Ez azt jelenti, hogy a repülőjegyeket kereső ügynöknek rendelkeznie kell a felhasználónak ajánlandó járatok kiválasztásához szükséges belső struktúrával. Tehát el kell döntenie, *hogyan hoznak döntéseket az ügynökök, és hogyan tanulnak a felhasználóval folytatott interakcióikból*. Például az ügynök úgy tanulhat és fejlődhet, hogy gépi tanulási modellt használ, amely a felhasználó korábbi preferenciái alapján ajánl neki repülőjáratokat.
- **Betekintés a több ügynök közötti interakciókba**: Be kell látnia, hogyan lépnek kapcsolatba egymással a különböző ügynökök. Ehhez eszközökre és technikákra van szüksége az ügynöktevékenységek és interakciók nyomon követésére. Ezek lehetnek naplózási és felügyeleti eszközök, vizualizációs eszközök és teljesítménymutatók.
- **Többügynökös minták**: A többügynökös rendszerek megvalósításának különböző mintái léteznek, például a központosított, decentralizált és hibrid architektúrák. El kell döntenie, hogy melyik minta felel meg leginkább az adott felhasználási esetnek.
- **Emberi közreműködés**: A legtöbb esetben ember is részt vesz a folyamatban, és utasítania kell az ügynököket, hogy mikor kérjenek emberi beavatkozást. Erre akkor lehet szükség, ha a felhasználó olyan konkrét szállodát vagy repülőjáratot kér, amelyet az ügynökök nem ajánlottak, vagy foglalás előtt megerősítést kér.

## Betekintés a több ügynök közötti interakciókba

Fontos, hogy lássa, hogyan lépnek kapcsolatba egymással a különböző ügynökök. Ez a betekintés elengedhetetlen a hibakereséshez, az optimalizáláshoz és a rendszer általános hatékonyságának biztosításához. Ehhez eszközökre és technikákra van szüksége az ügynöktevékenységek és interakciók nyomon követésére. Ezek lehetnek naplózási és felügyeleti eszközök, vizualizációs eszközök és teljesítménymutatók.

Például egy felhasználó utazásfoglalása esetén lehetne egy irányítópultja, amely az egyes ügynökök állapotát, a felhasználó preferenciáit és korlátait, valamint az ügynökök közötti interakciókat mutatja. Az irányítópult megjeleníthetné a felhasználó utazási dátumait, a repülőjegyeket kereső ügynök által ajánlott járatokat, a szállodafoglaló ügynök által ajánlott szállodákat, valamint a bérautókat foglaló ügynök által ajánlott autókat. Így világosan láthatná, hogyan lépnek kapcsolatba egymással az ügynökök, és hogy teljesülnek-e a felhasználó preferenciái és korlátai.

Nézzük meg részletesebben mindegyik szempontot.

- **Naplózási és felügyeleti eszközök**: Minden, az ügynök által végrehajtott műveletről érdemes naplót készíteni. A naplóbejegyzés tartalmazhatja a műveletet végrehajtó ügynök nevét, a végrehajtott műveletet, annak időpontját és eredményét. Ezek az információk felhasználhatók hibakeresésre, optimalizálásra és egyebekre.

- **Vizualizációs eszközök**: A vizualizációs eszközök segíthetnek abban, hogy intuitívabb módon lássa az ügynökök közötti interakciókat. Például használhat olyan gráfot, amely megmutatja az információáramlást az ügynökök között. Ez segíthet a szűk keresztmetszetek, a hatékonysági problémák és a rendszer egyéb hibáinak azonosításában.

- **Teljesítménymutatók**: A teljesítménymutatók segíthetnek nyomon követni a többügynökös rendszer hatékonyságát. Például mérheti egy feladat elvégzésének idejét, az időegységenként elvégzett feladatok számát, valamint az ügynökök ajánlásainak pontosságát. Ezek az információk segíthetnek a fejlesztendő területek azonosításában és a rendszer optimalizálásában.

## Többügynökös minták

Nézzünk meg néhány konkrét mintát, amelyekkel többügynökös alkalmazásokat hozhatunk létre. Íme néhány érdekes minta, amelyet érdemes megfontolni:

### Csoportos csevegés

Ez a minta akkor hasznos, ha olyan csoportos csevegőalkalmazást szeretne létrehozni, amelyben több ügynök kommunikálhat egymással. Jellemző felhasználási esetei közé tartozik a csapatmunka, az ügyfélszolgálat és a közösségi hálózatépítés.

Ebben a mintában minden ügynök a csoportos csevegés egy felhasználóját képviseli, az üzenetek pedig üzenetküldési protokoll használatával cserélődnek az ügynökök között. Az ügynökök üzeneteket küldhetnek a csoportos csevegésbe, fogadhatják az ott érkező üzeneteket, és válaszolhatnak más ügynökök üzeneteire.

Ez a minta megvalósítható központosított architektúrával, ahol minden üzenet egy központi kiszolgálón keresztül halad, vagy decentralizált architektúrával, ahol az üzenetek közvetlenül cserélődnek.

![Csoportos csevegés](../../../translated_images/hu/multi-agent-group-chat.ec10f4cde556babd.webp)

### Átadás

Ez a minta akkor hasznos, ha olyan alkalmazást szeretne létrehozni, amelyben több ügynök adhat át egymásnak feladatokat.

Jellemző felhasználási esetei közé tartozik az ügyfélszolgálat, a feladatkezelés és a munkafolyamatok automatizálása.

Ebben a mintában minden ügynök egy feladatot vagy egy munkafolyamat lépését képviseli, és az ügynökök előre meghatározott szabályok alapján adhatnak át feladatokat más ügynököknek.

![Átadás](../../../translated_images/hu/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Együttműködésen alapuló szűrés

Ez a minta akkor hasznos, ha olyan alkalmazást szeretne létrehozni, amelyben több ügynök működik együtt a felhasználóknak szóló ajánlások összeállításában.

Azért lehet érdemes több ügynököt együttműködésre bírni, mert mindegyikük eltérő szaktudással rendelkezhet, és különböző módokon járulhat hozzá az ajánlási folyamathoz.

Vegyük például azt az esetet, amikor egy felhasználó ajánlást kér arról, hogy melyik részvényt érdemes megvásárolnia a tőzsdén.

- **Iparági szakértő**:. Az egyik ügynök egy adott iparág szakértője lehet.
- **Technikai elemzés**: Egy másik ügynök a technikai elemzés szakértője lehet.
- **Fundamentális elemzés**: egy további ügynök pedig a fundamentális elemzés szakértője lehet. Együttműködésükkel ezek az ügynökök átfogóbb ajánlást nyújthatnak a felhasználónak.

![Ajánlás](../../../translated_images/hu/multi-agent-filtering.d959cb129dc9f608.webp)

## Forgatókönyv: Visszatérítési folyamat

Vegyünk egy olyan esetet, amikor egy vásárló visszatérítést szeretne kapni egy termékért. Ebben a folyamatban jó néhány ügynök vehet részt, de osszuk fel őket a folyamathoz tartozó, illetve a más folyamatokban is használható általános ügynökökre.

**A visszatérítési folyamathoz tartozó ügynökök**:

Az alábbi ügynökök vehetnek részt a visszatérítési folyamatban:

- **Vásárlói ügynök**: Ez az ügynök a vásárlót képviseli, és a visszatérítési folyamat elindításáért felel.
- **Eladói ügynök**: Ez az ügynök az eladót képviseli, és a visszatérítés feldolgozásáért felel.
- **Fizetési ügynök**: Ez az ügynök a fizetési folyamatot képviseli, és a vásárló fizetésének visszatérítéséért felel.
- **Ügykezelő ügynök**: Ez az ügynök az ügykezelési folyamatot képviseli, és a visszatérítési folyamat során felmerülő problémák megoldásáért felel.
- **Megfelelőségi ügynök**: Ez az ügynök a megfelelőségi folyamatot képviseli, és annak biztosításáért felel, hogy a visszatérítési folyamat megfeleljen az előírásoknak és szabályzatoknak.

**Általános ügynökök**:

Ezeket az ügynököket vállalkozása más területein is felhasználhatja.

- **Szállítási ügynök**: Ez az ügynök a szállítási folyamatot képviseli, és a termék eladóhoz történő visszaszállításáért felel. Ez az ügynök a visszatérítési folyamatban, valamint például egy vásárlás során történő általános termékszállításnál is használható.
- **Visszajelzési ügynök**: Ez az ügynök a visszajelzési folyamatot képviseli, és a vásárlói visszajelzések összegyűjtéséért felel. Visszajelzés bármikor kérhető, nem csak a visszatérítési folyamat során.
- **Eszkalációs ügynök**: Ez az ügynök az eszkalációs folyamatot képviseli, és a problémák magasabb szintű ügyfélszolgálathoz történő továbbításáért felel. Ilyen típusú ügynök minden olyan folyamathoz használható, amelyben egy probléma eszkalálására van szükség.
- **Értesítési ügynök**: Ez az ügynök az értesítési folyamatot képviseli, és a visszatérítési folyamat különböző szakaszaiban az ügyfél értesítéséért felel.
- **Elemzési ügynök**: Ez az ügynök az elemzési folyamatot képviseli, és a visszatérítési folyamathoz kapcsolódó adatok elemzéséért felel.
- **Auditügynök**: Ez az ügynök az auditálási folyamatot képviseli, és annak ellenőrzéséért felel, hogy a visszatérítési folyamat megfelelően zajlik-e.
- **Jelentéskészítő ügynök**: Ez az ügynök a jelentéskészítési folyamatot képviseli, és a visszatérítési folyamatról szóló jelentések elkészítéséért felel.
- **Tudásügynök**: Ez az ügynök a tudáskezelési folyamatot képviseli, és a visszatérítési folyamathoz kapcsolódó információkat tartalmazó tudásbázis karbantartásáért felel. Ez az ügynök a visszatérítésekkel és vállalkozása más területeivel kapcsolatban is rendelkezhet ismeretekkel.
- **Biztonsági ügynök**: Ez az ügynök a biztonsági folyamatot képviseli, és a visszatérítési folyamat biztonságának biztosításáért felel.
- **Minőségbiztosítási ügynök**: Ez az ügynök a minőségbiztosítási folyamatot képviseli, és a visszatérítési folyamat minőségének biztosításáért felel.

Korábban jó néhány ügynököt felsoroltunk, amelyek közül vannak a visszatérítési folyamathoz tartozók, valamint olyan általános ügynökök is, amelyek a vállalkozás más területein használhatók. Remélhetőleg ez ötletet adott ahhoz, hogyan döntheti el, hogy mely ügynököket használja a többügynökös rendszerében.

## Feladat

Tervezzen többügynökös rendszert egy ügyfélszolgálati folyamathoz. Azonosítsa a folyamatban részt vevő ügynököket, szerepköreiket és felelősségi köreiket, valamint azt, hogyan működnek együtt. Vegye figyelembe az ügyfélszolgálati folyamatra jellemző ügynököket, valamint azokat az általános ügynököket is, amelyek vállalkozása más területein is használhatók.

> Gondolja át a következő megoldást, mielőtt elolvassa; lehet, hogy több ügynökre lesz szüksége, mint gondolná.

> TIPP: Gondoljon az ügyfélszolgálati folyamat különböző szakaszaira, és vegye figyelembe azokat az ügynököket is, amelyekre bármely rendszernek szüksége lehet.

## Megoldás

[Megoldás](./solution/solution.md)

## Tudásellenőrző kérdések

### 1. kérdés

Melyik forgatókönyv illik leginkább egy többügynökös rendszerhez?

- [ ] A1: Egy ügyfélszolgálati bot egyetlen tudásbázis és néhány eszköz segítségével válaszol a gyakori kérdésekre.
- [ ] A2: Egy visszatérítési munkafolyamathoz külön csalásmegelőzési, fizetési és megfelelőségi szerepkörökre van szükség, mindegyik a saját eszközeivel, és az eredményeket össze kell hangolni.
- [ ] A3: Ugyanaz az egyszerű osztályozási kérés óránként több ezer alkalommal érkezik.

### 2. kérdés

Mikor jobb általában egyetlen ügynököt választani?

- [ ] A1: A feladat egyetlen utasítás- és eszközkészlettel is elvégezhető, szakértők közötti átadások nélkül.
- [ ] A2: Az ügynök több eszközhöz is hozzáfér.
- [ ] A3: A munkafolyamathoz különböző jogosultságokkal és egymástól független naplózási nyomvonalakkal rendelkező külön szerepkörökre van szükség.

[Megoldáskvíz](./solution/solution-quiz.md)

## Összefoglalás

Ebben a leckében áttekintettük a többügynökös tervezési mintát, többek között azt, hogy milyen helyzetekben alkalmazhatók a többügynökös rendszerek, milyen előnyökkel járnak az egyetlen ügynökhöz képest, melyek a többügynökös tervezési minta megvalósításának építőelemei, valamint hogyan követhető nyomon a több ügynök közötti interakció.

### További kérdései vannak a többügynökös tervezési mintával kapcsolatban?

Csatlakozzon a [Microsoft Foundry Discordhoz](https://discord.com/invite/ATgtXmAS5D), ismerkedjen meg más tanulókkal, vegyen részt fogadóórákon, és kapjon választ az AI-ügynökökkel kapcsolatos kérdéseire.

## További források

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">A Microsoft Agent Framework dokumentációja</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Ügynökalapú tervezési minták</a>


## Előző lecke

[Tervezési tervezés](../07-planning-design/README.md)

## Következő lecke

[Metakogníció az AI-ügynökökben](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->