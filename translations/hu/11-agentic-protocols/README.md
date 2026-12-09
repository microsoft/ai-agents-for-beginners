# Agentikus protokollok használata (MCP, A2A és NLWeb)

[![Agentikus protokollok](../../../translated_images/hu/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(A lecke videójának megtekintéséhez kattintson a fenti képre)_

Ahogy egyre elterjedtebbé válik a mesterséges intelligencia által vezérelt ügynökök használata, úgy nő az igény az olyan protokollokra is, amelyek biztosítják a szabványosítást és a biztonságot, valamint támogatják a nyílt innovációt. Ebben a leckében 3, ezt az igényt kielégíteni kívánó protokollt mutatunk be: a Model Context Protocolt (MCP), az Agent to Agent (A2A) protokollt és a Natural Language Webet (NLWeb).

## Bevezetés

Ebben a leckében a következőkről lesz szó:

• Hogyan teszi lehetővé az **MCP**, hogy a mesterséges intelligencia által vezérelt ügynökök külső eszközökhöz és adatokhoz férjenek hozzá a felhasználói feladatok elvégzéséhez.

• Hogyan teszi lehetővé az **A2A** a különböző, mesterséges intelligencia által vezérelt ügynökök közötti kommunikációt és együttműködést.

• Hogyan hoz létre az **NLWeb** természetes nyelvű felületeket bármely webhelyen, lehetővé téve, hogy a mesterséges intelligencia által vezérelt ügynökök felfedezzék és használják a tartalmat.

## Tanulási célok

• **Azonosítsa** az MCP, az A2A és az NLWeb alapvető célját és előnyeit a mesterséges intelligencia által vezérelt ügynökök kontextusában.

• **Magyarázza el**, hogyan könnyíti meg az egyes protokollok az LLM-ek, az eszközök és más ügynökök közötti kommunikációt és interakciót.

• **Ismerje fel**, hogy az egyes protokollok milyen különböző szerepet töltenek be összetett, ügynökalapú rendszerek létrehozásában.

## Model Context Protocol

A **Model Context Protocol (MCP)** egy nyílt szabvány, amely szabványos módot biztosít arra, hogy az alkalmazások kontextust és eszközöket tegyenek elérhetővé az LLM-ek számára. Ez egyfajta „univerzális adaptert” biztosít a különböző adatforrásokhoz és eszközökhöz, amelyekhez a mesterséges intelligencia által vezérelt ügynökök egységes módon csatlakozhatnak.

Tekintsük át az MCP összetevőit, a közvetlen API-használattal szembeni előnyeit, valamint egy példát arra, hogyan használhatnak a mesterséges intelligencia által vezérelt ügynökök egy MCP-kiszolgálót.

### Az MCP alapvető összetevői

Az MCP **kliens-kiszolgáló architektúrában** működik, alapvető összetevői pedig a következők:

• A **gazdagépek** olyan LLM-alkalmazások (például egy VSCode-hoz hasonló kódszerkesztő), amelyek elindítják a kapcsolatokat egy MCP-kiszolgálóval.

• A **kliensek** a gazdaalkalmazáson belüli összetevők, amelyek egy-egy kapcsolatot tartanak fenn a kiszolgálókkal.

• A **kiszolgálók** olyan könnyűsúlyú programok, amelyek meghatározott képességeket tesznek elérhetővé.

A protokoll három alapvető primitívet is meghatároz, amelyek egy MCP-kiszolgáló képességeit jelentik:

• **Eszközök**: Ezek különálló műveletek vagy függvények, amelyeket egy mesterséges intelligencia által vezérelt ügynök hívhat meg egy művelet elvégzéséhez. Egy időjárási szolgáltatás például elérhetővé teheti az „időjárás lekérése” eszközt, egy e-kereskedelmi kiszolgáló pedig a „termék megvásárlása” eszközt. Az MCP-kiszolgálók a képességeik listájában feltüntetik az egyes eszközök nevét, leírását, valamint bemeneti és kimeneti sémáját.

• **Erőforrások**: Ezek olyan csak olvasható adatelemek vagy dokumentumok, amelyeket egy MCP-kiszolgáló biztosíthat, és amelyeket a kliensek igény szerint lekérhetnek. Ilyenek például a fájlok tartalmai, az adatbázisrekordok vagy a naplófájlok. Az erőforrások lehetnek szövegesek (például kód vagy JSON), illetve binárisak (például képek vagy PDF-fájlok).

• **Promptok**: Ezek előre meghatározott sablonok, amelyek javasolt promptokat biztosítanak, és összetettebb munkafolyamatokat tesznek lehetővé.

### Az MCP előnyei

Az MCP jelentős előnyöket kínál a mesterséges intelligencia által vezérelt ügynökök számára:

• **Dinamikus eszközfelderítés**: Az ügynökök dinamikusan megkaphatják a kiszolgálón elérhető eszközök listáját, valamint azok leírását. Ez eltér a hagyományos API-któl, amelyek integrálásához gyakran statikus kódolás szükséges, így bármilyen API-módosítás kódfrissítést tesz szükségessé. Az MCP „egyszeri integrációt” kínál, ami nagyobb alkalmazkodóképességet biztosít.

• **Együttműködés különböző LLM-ekkel**: Az MCP különböző LLM-ekkel működik, így rugalmasan válthatunk az alapmodellek között a jobb teljesítmény kiértékelése érdekében.

• **Szabványosított biztonság**: Az MCP szabványos hitelesítési módszert tartalmaz, ami javítja a méretezhetőséget további MCP-kiszolgálókhoz való hozzáférés hozzáadásakor. Ez egyszerűbb, mint a különböző hagyományos API-khoz tartozó eltérő kulcsok és hitelesítési típusok kezelése.

### Példa az MCP használatára

![MCP-diagram](../../../translated_images/hu/mcp-diagram.e4ca1cbd551444a1.webp)

Képzeljük el, hogy egy felhasználó egy MCP-alapú mesterségesintelligencia-asszisztenssel szeretne repülőjegyet foglalni.

1. **Kapcsolódás**: A mesterségesintelligencia-asszisztens (az MCP-kliens) csatlakozik egy légitársaság által biztosított MCP-kiszolgálóhoz.

2. **Eszközfelderítés**: A kliens megkérdezi a légitársaság MCP-kiszolgálójától: „Milyen eszközök állnak rendelkezésre?” A kiszolgáló olyan eszközöket sorol fel, mint a „járatok keresése” és a „járatok lefoglalása”.

3. **Eszköz meghívása**: Ezután megkéri a mesterségesintelligencia-asszisztenst: „Keressen nekem egy járatot Portlandből Honoluluba.” Az asszisztens az LLM segítségével felismeri, hogy meg kell hívnia a „járatok keresése” eszközt, és átadja a vonatkozó paramétereket (indulási hely, úti cél) az MCP-kiszolgálónak.

4. **Végrehajtás és válasz**: Az MCP-kiszolgáló burkolóként működve ténylegesen meghívja a légitársaság belső foglalási API-ját. Ezután megkapja a járatinformációkat (például JSON-adatokat), és visszaküldi azokat a mesterségesintelligencia-asszisztensnek.

5. **További interakció**: A mesterségesintelligencia-asszisztens megjeleníti a járatlehetőségeket. Miután kiválaszt egy járatot, az asszisztens meghívhatja ugyanazon MCP-kiszolgáló „járat lefoglalása” eszközét, és véglegesítheti a foglalást.

## Agent-to-Agent Protocol (A2A)

Míg az MCP az LLM-ek és az eszközök összekapcsolására összpontosít, az **Agent-to-Agent (A2A) protokoll** ennél tovább megy, és lehetővé teszi a különböző, mesterséges intelligencia által vezérelt ügynökök közötti kommunikációt és együttműködést. Az A2A különböző szervezetek, környezetek és technológiai háttérrel rendelkező mesterségesintelligencia-ügynököket kapcsol össze egy közös feladat elvégzése érdekében.

Megvizsgáljuk az A2A összetevőit és előnyeit, valamint egy példán keresztül azt, hogyan alkalmazható az utazási alkalmazásunkban.

Az [utazási ügynökhöz tartozó jegyzetfüzet](./code_samples/11-a2a-agent-framework.ipynb) egy Python-folyamatban továbbítja az üzeneteket az ügynökök között. A [kurzus szokásos beállításait](../00-course-setup/README.md) használja, nem pedig A2A-klienst vagy -kiszolgálót.

Ha ehelyett egy távoli A2A-ügynökhöz szeretne csatlakozni, telepítse a [nem kötelező A2A-függőségeket](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) ugyanabba a környezetbe. A tároló gyökérkönyvtárából futtassa a következőt: `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Ez telepíti a Microsoft előzetes verziójú `agent-framework-a2a` adapterét és a kompatibilis `a2a-sdk` protokollkönyvtárat. Klienspéldáért tekintse meg a [Csatlakozás A2A-ügynökhöz](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) című leírást.

### Az A2A alapvető összetevői

Az A2A célja, hogy lehetővé tegye az ügynökök közötti kommunikációt és együttműködést a felhasználó egy részfeladatának elvégzéséhez. A protokoll minden összetevője hozzájárul ehhez:

#### Ügynökkártya

Ahogy egy MCP-kiszolgáló megosztja az eszközök listáját, az ügynökkártya a következőket tartalmazza:
- Az ügynök neve .
- Az általa elvégzett általános feladatok **leírása**.
- A konkrét készségek **listája**, leírásokkal együtt, hogy más ügynökök (vagy akár emberi felhasználók) megértsék, mikor és miért érdemes meghívniuk az adott ügynököt.
- Az ügynök **aktuális végpontjának URL-címe**
- Az ügynök **verziója** és **képességei**, például az adatfolyamként továbbított válaszok és a leküldéses értesítések támogatása.

#### Ügynökvégrehajtó

Az ügynökvégrehajtó feladata, hogy **továbbítsa a felhasználó csevegésének kontextusát a távoli ügynöknek**; erre a távoli ügynöknek szüksége van a végrehajtandó feladat megértéséhez. Egy A2A-kiszolgálón az ügynök saját nagy nyelvi modelljét (LLM) használja a beérkező kérések elemzéséhez és a feladatok saját belső eszközeivel történő végrehajtásához.

#### Munkatermék

Miután a távoli ügynök elvégezte a kért feladatot, az eredmény munkatermékként jön létre. A munkatermék **tartalmazza az ügynök munkájának eredményét**, az **elvégzett feladat leírását**, valamint a protokollon keresztül továbbított **szöveges kontextust**. A munkatermék elküldése után a távoli ügynökkel való kapcsolat megszakad, amíg ismét szükség nem lesz rá.

#### Eseménysor

Ezt az összetevőt **frissítések kezelésére és üzenetek továbbítására** használják. Különösen fontos az éles környezetben működő, ügynökalapú rendszerek esetén annak megakadályozására, hogy az ügynökök közötti kapcsolat a feladat befejezése előtt megszakadjon, főként akkor, ha a feladatok elvégzése hosszabb időt vesz igénybe.

### Az A2A előnyei

• **Hatékonyabb együttműködés**: Lehetővé teszi a különböző gyártók és platformok ügynökei számára az interakciót, a kontextus megosztását és a közös munkát, elősegítve a hagyományosan elkülönült rendszerek közötti zökkenőmentes automatizálást.

• **Rugalmas modellválasztás**: Minden A2A-ügynök maga döntheti el, hogy melyik LLM-et használja a kérések kiszolgálásához, így ügynökönként optimalizált vagy finomhangolt modellek választhatók, ellentétben az egyetlen LLM-kapcsolattal egyes MCP-forgatókönyvekben.

• **Beépített hitelesítés**: A hitelesítés közvetlenül az A2A-protokollba van integrálva, így megbízható biztonsági keretet biztosít az ügynökök közötti interakciókhoz.

### Példa az A2A használatára

![A2A-diagram](../../../translated_images/hu/A2A-Diagram.8666928d648acc26.webp)

Bővítsük ki az utazásfoglalási példánkat, ezúttal az A2A használatával.

1. **Felhasználói kérés a többügynökös rendszerhez**: A felhasználó kapcsolatba lép egy „Utazási ügynök” A2A-klienssel/ügynökkel, például a következőt mondva: „Kérem, foglaljon le egy teljes utazást Honoluluba a jövő hétre, repülőjeggyel, szállodával és bérautóval együtt”.

2. **Az utazási ügynök összehangolja a feladatot**: Az utazási ügynök megkapja ezt az összetett kérést. Az LLM-jével mérlegeli a feladatot, és megállapítja, hogy kapcsolatba kell lépnie más, specializált ügynökökkel.

3. **Ügynökök közötti kommunikáció**: Az utazási ügynök ezután az A2A-protokoll segítségével csatlakozik az alárendelt ügynökökhöz, például a különböző vállalatok által létrehozott „Légitársasági ügynökhöz”, „Szállodai ügynökhöz” és „Autókölcsönző ügynökhöz”.

4. **A feladat végrehajtásának delegálása**: Az utazási ügynök konkrét feladatokat küld ezeknek a specializált ügynököknek (például „Keressen járatokat Honoluluba”, „Foglaljon szállodát”, „Béreljen autót”). Mindegyik saját LLM-ekkel működő és saját eszközeit használó specializált ügynök (amelyek akár MCP-kiszolgálók is lehetnek) elvégzi a foglalás rá eső részét.

5. **Összesített válasz**: Miután az összes alárendelt ügynök elvégezte a feladatát, az utazási ügynök összeállítja az eredményeket (járatadatok, szállodai visszaigazolás, autóbérlés), és átfogó, csevegés formájú választ küld vissza a felhasználónak.

## Natural Language Web (NLWeb)

A webhelyek régóta az elsődleges módját jelentik annak, hogy a felhasználók az interneten információkhoz és adatokhoz férjenek hozzá.

Tekintsük át az NLWeb különböző összetevőit és előnyeit, valamint egy példán keresztül azt, hogyan működik az NLWeb az utazási alkalmazásunkban.

### Az NLWeb összetevői

- **NLWeb-alkalmazás (alapszolgáltatási kód)**: A természetes nyelvű kérdéseket feldolgozó rendszer. A válaszok létrehozásához összekapcsolja a platform különböző részeit. Úgy is tekinthet rá, mint a webhely **természetes nyelvi funkcióit működtető motorra**.

- **NLWeb-protokoll**: Ez a webhellyel folytatott **természetes nyelvű interakció alapvető szabályrendszere**. JSON formátumban küld vissza válaszokat (gyakran a Schema.org használatával). Célja, hogy egyszerű alapot teremtsen az „AI-webhez”, ahogyan annak idején a HTML tette lehetővé a dokumentumok online megosztását.

- **MCP-kiszolgáló (Model Context Protocol-végpont)**: Minden NLWeb-konfiguráció **MCP-kiszolgálóként** is működik. Ez azt jelenti, hogy **eszközöket (például egy „kérdezés” metódust) és adatokat** oszthat meg más mesterségesintelligencia-rendszerekkel. A gyakorlatban így a webhely tartalmát és képességeit a mesterséges intelligencia által vezérelt ügynökök is használhatják, és a webhely a tágabb „ügynökök ökoszisztémájának” részévé válhat.

- **Beágyazási modellek**: Ezekkel a modellekkel **a webhely tartalma vektornak nevezett numerikus reprezentációkká alakítható** (beágyazások). Ezek a vektorok olyan módon ragadják meg a jelentést, hogy a számítógépek össze tudják hasonlítani és keresni tudnak közöttük. Egy speciális adatbázisban tárolják őket, a felhasználók pedig kiválaszthatják, melyik beágyazási modellt szeretnék használni.

- **Vektoradatbázis (lekérési mechanizmus)**: Ez az adatbázis **a webhely tartalmának beágyazásait tárolja**. Amikor valaki feltesz egy kérdést, az NLWeb ellenőrzi a vektoradatbázist, hogy gyorsan megtalálja a legrelevánsabb információkat. A rendszer hasonlóság szerint rangsorolt lehetséges válaszok gyors listáját adja vissza. Az NLWeb különböző vektortároló rendszerekkel működik, például a Qdranttal, a Snowflake-kel, a Milvusszal, az Azure AI Search-csel és az Elasticsearch-csel.

### Példa az NLWeb használatára

![NLWeb](../../../translated_images/hu/nlweb-diagram.c1e2390b310e5fe4.webp)

Vegyük ismét az utazásfoglalási webhelyünket, ezúttal NLWeb-alapú működéssel.

1. **Adatok betöltése**: Az utazási webhely meglévő termékkatalógusait (például a járatok listáját, a szállodák leírásait és az utazási csomagokat) Schema.org használatával formázzák, vagy RSS-hírcsatornákon keresztül töltik be. Az NLWeb eszközei betöltik ezt a strukturált adatot, beágyazásokat hoznak létre, és helyi vagy távoli vektoradatbázisban tárolják őket.

2. **Természetes nyelvű lekérdezés (ember)**: A felhasználó felkeresi a webhelyet, és ahelyett, hogy a menükben navigálna, a csevegőfelületen beírja: „Keressen nekem egy családbarát, medencével rendelkező szállodát Honoluluban a jövő hétre”.

3. **NLWeb-feldolgozás**: Az NLWeb-alkalmazás megkapja ezt a lekérdezést. A megértéséhez továbbítja azt egy LLM-nek, és ezzel egyidejűleg releváns szállodai ajánlatokat keres a vektoradatbázisában.

4. **Pontos találatok**: Az LLM segít értelmezni az adatbázisból kapott találatokat, azonosítani a „családbarát”, „medence” és „Honolulu” feltételek alapján legjobb egyezéseket, majd természetes nyelvű választ megfogalmazni. Fontos, hogy a válasz a webhely katalógusában ténylegesen szereplő szállodákra hivatkozik, így elkerülhetők a kitalált információk.

5. **Interakció a mesterséges intelligencia által vezérelt ügynökkel**: Mivel az NLWeb MCP-kiszolgálóként működik, egy külső, mesterséges intelligencia által vezérelt utazási ügynök is csatlakozhat a webhely NLWeb-példányához. Az ügynök ezután az `ask` MCP-metódussal közvetlenül lekérdezheti a webhelyet: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Az NLWeb-példány feldolgozza a kérést, felhasználja az éttermi információkat tartalmazó adatbázisát (ha be van töltve), majd strukturált JSON-választ küld vissza.

### További kérdései vannak az MCP-ről, az A2A-ról vagy az NLWebről?

Csatlakozzon a [Microsoft Foundry Discord-szerveréhez](https://discord.com/invite/ATgtXmAS5D), hogy találkozzon más tanulókkal, részt vegyen fogadóórákon, és választ kapjon a mesterséges intelligencia által vezérelt ügynökökkel kapcsolatos kérdéseire.

## Források

- [MCP kezdőknek](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP-eszközök](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Átállás az MCP SDK 2.x verziójára](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb-adattár](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Előző lecke

[AI-ügynökök éles környezetben](../10-ai-agents-production/README.md)

## Következő lecke

[Kontextustervezés AI-ügynökökhöz](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->