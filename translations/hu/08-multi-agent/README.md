[![Többügynökös tervezés](../../../translated_images/hu/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Kattints a fenti képre a lecke videójának megtekintéséhez)_

# Többügynökös tervezési minták

Amint elkezdesz egy több ügynököt igénylő projekten dolgozni, mérlegelned kell a többügynökös tervezési minta alkalmazását. Az azonban nem feltétlenül egyértelmű, hogy mikor érdemes több ügynökre váltani, és milyen előnyökkel jár ez.

## Bevezetés

A [többügynökös jegyzetfüzet](./code_samples/08-python-agent-framework.ipynb) minden ügynökhöz ugyanazt a Foundry-környezetet használja. Végezze el a [kurzus beállítását](../00-course-setup/README.md#verify-your-setup); ehhez a jegyzetfüzethez nincs szükség Bing-kapcsolatra.

Ebben a leckében a következő kérdésekre keressük a választ:

- Milyen helyzetekben alkalmazhatók a többügynökös rendszerek?
- Milyen előnyei vannak a többügynökös megközelítésnek ahhoz képest, amikor egyetlen ügynök végez több feladatot?
- Melyek a többügynökös tervezési minta megvalósításának építőelemei?
- Hogyan láthatjuk, miként működik együtt egymással a több ügynök?

## Tanulási célok

A lecke végére képes leszel:

- felismerni azokat a helyzeteket, amelyekben alkalmazhatók a többügynökös rendszerek
- felismerni a többügynökös megközelítés előnyeit az egyetlen ügynökre épülő megközelítéssel szemben.
- megérteni a többügynökös tervezési minta megvalósításának építőelemeit.

Mi a nagyobb összefüggés?

*A többügynökös rendszerek olyan tervezési mintát jelentenek, amelyben több ügynök együttműködik egy közös cél elérése érdekében*.

Ezt a mintát széles körben használják különböző területeken, többek között a robotikában, az autonóm rendszerekben és az elosztott számítástechnikában.

## Mikor alkalmazhatók a többügynökös rendszerek?

Milyen helyzetekben érdemes többügynökös rendszert használni? Számos olyan helyzet létezik, amikor előnyös több ügynököt alkalmazni, különösen az alábbi esetekben:

- **Nagy munkaterhelés**: A nagy munkaterhelés kisebb feladatokra osztható, amelyeket különböző ügynökökhöz rendelhetünk, így párhuzamos feldolgozás és gyorsabb végrehajtás érhető el. Erre példa egy nagy adatmennyiség feldolgozása.
- **Összetett feladatok**: Az összetett feladatok – a nagy munkaterheléshez hasonlóan – kisebb részfeladatokra bonthatók, és különböző ügynökökhöz rendelhetők, amelyek mindegyike a feladat egy adott területére szakosodik. Jó példa erre az önvezető járművek esete, ahol különböző ügynökök kezelik a navigációt, az akadályok észlelését és a más járművekkel folytatott kommunikációt.
- **Sokféle szaktudás**: A különböző ügynökök eltérő szaktudással rendelkezhetnek, így egy feladat különböző részeit hatékonyabban kezelhetik, mint egyetlen ügynök. Jó példa erre az egészségügy, ahol az ügynökök a diagnosztikát, a kezelési terveket és a betegek megfigyelését kezelhetik.

## A többügynökös rendszerek előnyei az egyetlen ügynökre épülő megközelítéssel szemben

Egyetlen ügynök rendszere egyszerű feladatokhoz megfelelő lehet, összetettebb feladatok esetén azonban a több ügynök alkalmazása számos előnnyel jár:

- **Szakosodás**: Minden ügynök egy adott feladatra szakosodhat. Ha egyetlen ügynök nem szakosodik, akkor ugyan mindent el tud végezni, de összetett feladat esetén összezavarodhat, hogy mit kell tennie. Előfordulhat például, hogy olyan feladatba kezd, amelyre nem ő a legalkalmasabb.
- **Skálázhatóság**: A rendszerek bővítése egyszerűbb további ügynökök hozzáadásával, mint egyetlen ügynök túlterhelésével.
- **Hibatűrés**: Ha az egyik ügynök meghibásodik, a többi tovább működhet, ami biztosítja a rendszer megbízhatóságát.

Vegyünk egy példát: foglaljunk utazást egy felhasználónak. Egyetlen ügynök rendszerének az utazásfoglalás minden részét kezelnie kellene, a repülőjegyek keresésétől kezdve a szállodák és bérautók foglalásáig. Ehhez az ügynöknek minden feladat elvégzésére alkalmas eszközökkel kellene rendelkeznie. Ez összetett, monolitikus rendszert eredményezhet, amelyet nehéz karbantartani és skálázni. Ezzel szemben egy többügynökös rendszerben külön ügynökök szakosodhatnának a repülőjegyek keresésére, valamint a szállodák és bérautók foglalására. Ettől a rendszer modulárisabbá, könnyebben karbantarthatóvá és skálázhatóvá válna.

Hasonlítsuk ezt össze egy családi utazási iroda és egy franchise-rendszerben működő utazási iroda példájával. A családi iroda egyetlen ügynököt alkalmazna az utazásfoglalás minden részének kezelésére, míg a franchise-ban külön ügynökök foglalkoznának a foglalási folyamat különböző részeivel.

## A többügynökös tervezési minta megvalósításának építőelemei

Mielőtt megvalósítanád a többügynökös tervezési mintát, meg kell ismerned az azt alkotó építőelemeket.

Tegyük kézzelfoghatóbbá a dolgot azzal, hogy ismét egy felhasználó utazásának lefoglalását vesszük példának. Ebben az esetben az építőelemek a következők:

- **Ügynökök közötti kommunikáció**: A repülőjegyek keresésére, valamint a szállodák és bérautók foglalására szolgáló ügynököknek kommunikálniuk kell egymással, és meg kell osztaniuk a felhasználó preferenciáira és korlátaira vonatkozó információkat. El kell döntened, milyen protokollokat és módszereket használjanak ehhez a kommunikációhoz. Konkrétan ez azt jelenti, hogy a repülőjegyek keresésére szolgáló ügynöknek kommunikálnia kell a szállodafoglaló ügynökkel, hogy a szállodát a repülőút dátumaira foglalják le. Ehhez az ügynököknek meg kell osztaniuk a felhasználó utazási dátumaira vonatkozó információkat, vagyis el kell döntened, *mely ügynökök osztanak meg információkat, és hogyan teszik ezt*.
- **Koordinációs mechanizmusok**: Az ügynököknek össze kell hangolniuk a tevékenységüket, hogy teljesüljenek a felhasználó preferenciái és korlátai. A felhasználó például előnyben részesítheti a repülőtérhez közeli szállodát, míg az egyik korlát lehet, hogy bérautó csak a repülőtéren érhető el. Ez azt jelenti, hogy a szállodafoglaló ügynöknek együtt kell működnie a bérautó-foglaló ügynökkel a felhasználó preferenciáinak és korlátainak teljesítése érdekében. Ezért el kell döntened, *hogyan hangolják össze az ügynökök a tevékenységüket*.
- **Ügynökarchitektúra**: Az ügynököknek olyan belső felépítésre van szükségük, amely lehetővé teszi számukra, hogy döntéseket hozzanak, és tanuljanak a felhasználóval folytatott interakciókból. Ez azt jelenti, hogy a repülőjegyek keresésére szolgáló ügynöknek olyan belső felépítéssel kell rendelkeznie, amely alapján eldöntheti, mely járatokat ajánlja a felhasználónak. Ezért el kell döntened, *hogyan hoznak döntéseket az ügynökök, és hogyan tanulnak a felhasználóval folytatott interakcióikból*. Például az ügynök úgy tanulhat és fejlődhet, hogy a repülőjegyek keresésére szolgáló ügynök gépi tanulási modellt használ a felhasználó korábbi preferenciái alapján a járatok ajánlásához.
- **A többügynökös interakciók átláthatósága**: Átláthatóvá kell tenni, hogyan működik együtt egymással a több ügynök. Ehhez olyan eszközökre és módszerekre van szükség, amelyekkel nyomon követhetők az ügynökök tevékenységei és interakciói. Erre naplózási és monitorozási eszközök, vizualizációs eszközök és teljesítménymutatók használhatók.
- **Többügynökös minták**: A többügynökös rendszerek megvalósításához különböző minták használhatók, például központosított, decentralizált és hibrid architektúrák. El kell döntened, melyik minta felel meg legjobban az adott felhasználási esetnek.
- **Emberi közreműködés**: A legtöbb esetben emberi közreműködésre is szükség lesz, és meg kell adnod az ügynököknek, mikor kérjenek emberi beavatkozást. Például a felhasználó olyan konkrét szállodát vagy járatot kérhet, amelyet az ügynökök nem ajánlottak, vagy foglalás előtt megerősítést kérhet.

## A többügynökös interakciók átláthatósága

Fontos, hogy átlásd, hogyan működik együtt egymással a több ügynök. Ez az átláthatóság elengedhetetlen a hibakereséshez, a rendszer optimalizálásához és annak biztosításához, hogy az egész rendszer hatékonyan működjön. Ehhez olyan eszközökre és módszerekre van szükség, amelyekkel nyomon követhetők az ügynökök tevékenységei és interakciói. Erre naplózási és monitorozási eszközök, vizualizációs eszközök és teljesítménymutatók használhatók.

Például egy felhasználó utazásának lefoglalásakor készíthetsz egy irányítópultot, amely az egyes ügynökök állapotát, a felhasználó preferenciáit és korlátait, valamint az ügynökök közötti interakciókat mutatja. Az irányítópult megjelenítheti a felhasználó utazási dátumait, a repülőjegy-ügynök által ajánlott járatokat, a szállodaügynök által ajánlott szállodákat, illetve a bérautó-ügynök által ajánlott bérautókat. Így világosan láthatod, hogyan működnek együtt az ügynökök, és teljesülnek-e a felhasználó preferenciái és korlátai.

Nézzük meg részletesebben ezeket a szempontokat.

- **Naplózási és monitorozási eszközök**: Minden ügynöki műveletről érdemes naplót vezetni. A naplóbejegyzés tárolhatja, hogy melyik ügynök hajtotta végre a műveletet, mi volt a művelet, mikor történt, és mi lett az eredménye. Ezek az információk felhasználhatók hibakeresésre, optimalizálásra és egyéb célokra.

- **Vizualizációs eszközök**: A vizualizációs eszközök segíthetnek abban, hogy intuitívabb módon lásd az ügynökök közötti interakciókat. Például készíthetsz egy grafikont, amely megmutatja az ügynökök közötti információáramlást. Ez segíthet azonosítani a szűk keresztmetszeteket, a hatékonysági problémákat és a rendszer egyéb hibáit.

- **Teljesítménymutatók**: A teljesítménymutatók segítségével nyomon követheted a többügynökös rendszer hatékonyságát. Például mérheted egy feladat végrehajtási idejét, az időegység alatt elvégzett feladatok számát, valamint az ügynökök ajánlásainak pontosságát. Ezek az információk segíthetnek a fejlesztendő területek azonosításában és a rendszer optimalizálásában.

## Többügynökös minták

Nézzünk meg néhány konkrét mintát, amelyekkel többügynökös alkalmazásokat hozhatunk létre. Érdemes megfontolni az alábbi érdekes mintákat:

### Csoportos csevegés

Ez a minta akkor hasznos, ha olyan csoportos csevegőalkalmazást szeretnél létrehozni, amelyben több ügynök kommunikálhat egymással. A minta tipikus felhasználási területei közé tartozik a csapatmunka, az ügyfélszolgálat és a közösségi hálózatok.

Ebben a mintában minden ügynök a csoportos csevegés egy felhasználóját képviseli, és az ügynökök üzenetküldési protokoll segítségével váltanak üzeneteket. Az ügynökök üzeneteket küldhetnek a csoportos csevegésbe, fogadhatják az ottani üzeneteket, és válaszolhatnak más ügynökök üzeneteire.

Ez a minta megvalósítható központosított architektúrával, ahol minden üzenet egy központi kiszolgálón keresztül halad, vagy decentralizált architektúrával, ahol az üzenetek közvetlenül cserélnek gazdát.

![Csoportos csevegés](../../../translated_images/hu/multi-agent-group-chat.ec10f4cde556babd.webp)

### Feladatátadás

Ez a minta akkor hasznos, ha olyan alkalmazást szeretnél létrehozni, amelyben több ügynök adhat át egymásnak feladatokat.

A minta tipikus felhasználási területei közé tartozik az ügyfélszolgálat, a feladatkezelés és a munkafolyamatok automatizálása.

Ebben a mintában minden ügynök egy feladatot vagy egy munkafolyamat lépését képviseli, és az ügynökök előre meghatározott szabályok alapján adhatnak át feladatokat más ügynököknek.

![Feladatátadás](../../../translated_images/hu/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Együttműködésen alapuló szűrés

Ez a minta akkor hasznos, ha olyan alkalmazást szeretnél létrehozni, amelyben több ügynök együttműködve ajánlásokat készíthet a felhasználók számára.

Azért érdemes több ügynököt együttműködésre bírni, mert mindegyikük eltérő szaktudással rendelkezhet, és különböző módokon járulhat hozzá az ajánlások készítéséhez.

Vegyük azt a példát, amikor egy felhasználó a tőzsdén megvásárolható legjobb részvényre kér ajánlást.

- **Iparági szakértő**:. Az egyik ügynök egy adott iparág szakértője lehet.
- **Technikai elemzés**: Egy másik ügynök a technikai elemzés szakértője lehet.
- **Fundamentális elemzés**: egy további ügynök pedig a fundamentális elemzés szakértője lehet. Együttműködésük révén ezek az ügynökök átfogóbb ajánlást adhatnak a felhasználónak.

![Ajánlás](../../../translated_images/hu/multi-agent-filtering.d959cb129dc9f608.webp)

## Forgatókönyv: visszatérítési folyamat

Tegyük fel, hogy egy ügyfél visszatérítést szeretne kapni egy termékért. Ebben a folyamatban jó néhány ügynök vehet részt, de osszuk őket két csoportra: az adott folyamathoz tartozó ügynökökre és azokra az általános ügynökökre, amelyek más folyamatokban is használhatók.

**A visszatérítési folyamathoz tartozó ügynökök**:

A visszatérítési folyamatban például a következő ügynökök vehetnek részt:

- **Ügyfélügynök**: Ez az ügynök képviseli az ügyfelet, és ő felelős a visszatérítési folyamat elindításáért.
- **Eladóügynök**: Ez az ügynök képviseli az eladót, és ő felelős a visszatérítés feldolgozásáért.
- **Fizetési ügynök**: Ez az ügynök képviseli a fizetési folyamatot, és ő felelős az ügyfél által kifizetett összeg visszatérítéséért.
- **Ügymegoldó ügynök**: Ez az ügynök képviseli az ügymegoldási folyamatot, és ő felelős a visszatérítési folyamat során felmerülő problémák megoldásáért.
- **Megfelelőségi ügynök**: Ez az ügynök képviseli a megfelelőségi folyamatot, és ő felelős annak biztosításáért, hogy a visszatérítési folyamat megfeleljen az előírásoknak és szabályzatoknak.

**Általános ügynökök**:

Ezek az ügynökök vállalkozásod más területein is használhatók.

- **Szállítási ügynök**: Ez az ügynök képviseli a szállítási folyamatot, és ő felelős azért, hogy a terméket visszaszállítsák az eladóhoz. Ez az ügynök a visszatérítési folyamathoz és általános szállítási feladatokra is használható, például egy termék megvásárlásakor.
- **Visszajelzési ügynök**: Ez az ügynök képviseli a visszajelzési folyamatot, és ő felelős az ügyféltől érkező visszajelzések gyűjtéséért. Visszajelzést bármikor lehet kérni, nem csak a visszatérítési folyamat során.
- **Eszkalációs ügynök**: Ez az ügynök képviseli az eszkalációs folyamatot, és ő felelős a problémák magasabb szintű támogatási szintre továbbításáért. Ezt az ügynöktípust bármely olyan folyamatban használhatod, amelyben egy problémát eszkalálni kell.
- **Értesítési ügynök**: Ez az ügynök képviseli az értesítési folyamatot, és ő felelős azért, hogy a visszatérítési folyamat különböző szakaszaiban értesítéseket küldjön az ügyfélnek.
- **Elemzőügynök**: Ez az ügynök képviseli az elemzési folyamatot, és ő felelős a visszatérítési folyamathoz kapcsolódó adatok elemzéséért.
- **Auditügynök**: Ez az ügynök képviseli az auditálási folyamatot, és ő felelős a visszatérítési folyamat ellenőrzéséért, hogy az megfelelően zajlik-e.
- **Jelentéskészítő ügynök**: Ez az ügynök képviseli a jelentéskészítési folyamatot, és ő felelős a visszatérítési folyamatról szóló jelentések elkészítéséért.
- **Tudásügynök**: Ez az ügynök képviseli a tudáskezelési folyamatot, és ő felelős a visszatérítési folyamattal kapcsolatos információkat tartalmazó tudásbázis karbantartásáért. Ez az ügynök a visszatérítések és vállalkozásod más területei kapcsán is rendelkezhet ismeretekkel.
- **Biztonsági ügynök**: Ez az ügynök képviseli a biztonsági folyamatot, és ő felelős a visszatérítési folyamat biztonságának garantálásáért.
- **Minőségügyi ügynök**: Ez az ügynök képviseli a minőségügyi folyamatot, és ő felelős a visszatérítési folyamat minőségének biztosításáért.

Korábban jó néhány ügynököt felsoroltunk, amelyek a konkrét visszatérítési folyamatban, illetve általános ügynökként vállalkozásod más területein is használhatók. Remélhetőleg ez segít átgondolni, hogyan döntheted el, mely ügynököket használod a többügynökös rendszeredben.

## Feladat

Tervezzen többügynökös rendszert egy ügyfélszolgálati folyamathoz. Azonosítsa a folyamatban részt vevő ügynököket, azok szerepköreit és felelősségi köreit, valamint azt, hogyan működnek együtt. Vegye figyelembe az ügyfélszolgálati folyamatra jellemző ügynököket, valamint azokat az általános ügynököket is, amelyek vállalkozása más területein is használhatók.

> Gondolja át a feladatot, mielőtt elolvassa a következő megoldást; lehet, hogy több ügynökre lesz szüksége, mint gondolná.

> TIPP: Gondolja végig az ügyfélszolgálati folyamat különböző szakaszait, és vegye figyelembe azokat az ügynököket is, amelyek bármely rendszerhez szükségesek lehetnek.

## Megoldás

[Megoldás](./solution/solution.md)

## Ellenőrző kérdések

### 1. kérdés

Melyik forgatókönyv illik leginkább egy többügynökös rendszerhez?

- [ ] A1: Egy ügyfélszolgálati bot egyetlen tudásbázis és néhány eszköz segítségével válaszol a gyakori kérdésekre.
- [ ] A2: Egy visszatérítési munkafolyamathoz külön csalásmegelőzési, fizetési és megfelelőségi szerepkörök szükségesek, mindegyik a saját eszközeivel, és az eredményeket össze kell hangolni.
- [ ] A3: Ugyanaz az egyszerű osztályozási kérés óránként több ezer alkalommal érkezik be.

### 2. kérdés

Mikor jobb általában az együgynökös megoldás?

- [ ] A1: A feladat egyetlen utasítás- és eszközkészlettel, szakértők közötti átadások nélkül elvégezhető.
- [ ] A2: Az ügynök egynél több eszközhöz fér hozzá.
- [ ] A3: A munkafolyamathoz különálló, eltérő jogosultságokkal és egymástól független naplózási nyomvonalakkal rendelkező szerepkörök szükségesek.

[Kvíz megoldása](./solution/solution-quiz.md)

## Összefoglalás

Ebben a leckében áttekintettük a többügynökös tervezési mintát, többek között azokat a helyzeteket, amelyekben a többügynökös megközelítés alkalmazható, a több ügynök használatának előnyeit az egyetlen ügynökkel szemben, a többügynökös tervezési minta megvalósításának építőelemeit, valamint azt, hogyan követhető nyomon, hogy a több ügynök miként működik együtt.

### További kérdései vannak a többügynökös tervezési mintával kapcsolatban?

Csatlakozzon a [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) közösséghez, találkozzon más tanulókkal, vegyen részt fogadóórákon, és kapjon választ az AI-ügynökökkel kapcsolatos kérdéseire.

## További források

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">A Microsoft Agent Framework dokumentációja</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Ügynöki tervezési minták</a>


## Előző lecke

[Tervezési tervezés](../07-planning-design/README.md)

## Következő lecke

[Metakogníció az AI-ügynökökben](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->