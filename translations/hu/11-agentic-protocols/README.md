# Ügynökalapú protokollok használata (MCP, A2A és NLWeb)

[![Ügynökalapú protokollok](../../../translated_images/hu/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Kattints a fenti képre a lecke videójának megtekintéséhez)_

A mesterségesintelligencia-ügynökök használatának terjedésével egyre nagyobb szükség van olyan protokollokra, amelyek biztosítják a szabványosítást és a biztonságot, valamint támogatják a nyílt innovációt. Ebben a leckében három, ezt az igényt kielégíteni kívánó protokollt mutatunk be: a Model Context Protocolt (MCP), az Agent-to-Agent protokollt (A2A) és a Natural Language Webet (NLWeb).

## Bevezetés

Ebben a leckében a következőket tekintjük át:

• Hogyan teszi lehetővé az **MCP** a mesterségesintelligencia-ügynökök számára a külső eszközökhöz és adatokhoz való hozzáférést a felhasználói feladatok elvégzéséhez.

• Hogyan teszi lehetővé az **A2A** a különböző mesterségesintelligencia-ügynökök közötti kommunikációt és együttműködést.

• Hogyan biztosít az **NLWeb** természetes nyelvű felületeket bármely webhelyen, lehetővé téve a mesterségesintelligencia-ügynökök számára a tartalmak felfedezését és az azokkal való interakciót.

## Tanulási célok

• **Azonosítsd** az MCP, az A2A és az NLWeb alapvető célját és előnyeit a mesterségesintelligencia-ügynökök kontextusában.

• **Magyarázd el,** hogyan segíti elő az egyes protokollok az LLM-ek, az eszközök és más ügynökök közötti kommunikációt és interakciót.

• **Ismerd fel,** milyen különálló szerepet töltenek be az egyes protokollok összetett ügynökalapú rendszerek létrehozásában.

## Model Context Protocol

A **Model Context Protocol (MCP)** egy nyílt szabvány, amely szabványos módot biztosít arra, hogy az alkalmazások kontextust és eszközöket tegyenek elérhetővé az LLM-ek számára. Ez egyfajta „univerzális adaptert” kínál a különböző adatforrásokhoz és eszközökhöz, amelyekhez a mesterségesintelligencia-ügynökök egységes módon csatlakozhatnak.

Nézzük meg az MCP összetevőit, a közvetlen API-használathoz képesti előnyeit, valamint egy példát arra, hogyan használhatnak a mesterségesintelligencia-ügynökök egy MCP-kiszolgálót.

### Az MCP alapvető összetevői

Az MCP **kliens-kiszolgáló architektúrával** működik, alapvető összetevői pedig a következők:

• **Gazdák** az LLM-alkalmazások, (például egy kódszerkesztő, mint a VSCode,) amelyek kapcsolatot kezdeményeznek egy MCP-kiszolgálóval.

• **Kliensek** a gazdaalkalmazáson belüli összetevők, amelyek egy-egy kapcsolatot tartanak fenn a kiszolgálókkal.

• **Kiszolgálók** olyan könnyűsúlyú programok, amelyek meghatározott képességeket tesznek elérhetővé.

A protokoll három alapvető primitívet tartalmaz, amelyek az MCP-kiszolgáló képességeit jelentik:

• **Eszközök**: Ezek olyan elkülönült műveletek vagy függvények, amelyeket egy mesterségesintelligencia-ügynök meghívhat egy művelet végrehajtásához. Például egy időjárási szolgáltatás elérhetővé teheti a „get weather” eszközt, egy e-kereskedelmi kiszolgáló pedig a „purchase product” eszközt. Az MCP-kiszolgálók a képességeik felsorolásában közzéteszik az egyes eszközök nevét, leírását és bemeneti/és kimeneti sémáját.

• **Erőforrások**: Ezek olyan csak olvasható adatelemek vagy dokumentumok, amelyeket egy MCP-kiszolgáló biztosíthat, és amelyeket a kliensek igény szerint lekérhetnek. Ilyenek például a fájltartalmak, adatbázisrekordok vagy naplófájlok. Az erőforrások lehetnek szövegesek, (például kód vagy JSON,) illetve binárisak, (például képek vagy PDF-fájlok.).

• **Promptok**: Ezek előre meghatározott sablonok, amelyek javasolt promptokat kínálnak, és összetettebb munkafolyamatokat tesznek lehetővé.

### Az MCP előnyei

Az MCP jelentős előnyöket kínál a mesterségesintelligencia-ügynökök számára:

• **Dinamikus eszközfelderítés**: Az ügynökök dinamikusan megkaphatják a kiszolgálón elérhető eszközök listáját, valamint azok leírását. Ez eltér a hagyományos API-któl, amelyek integrálásához gyakran statikus kódolás szükséges, vagyis minden API-módosítás kódfrissítést igényel. Az MCP „egyszeri integrációt” kínál, ami nagyobb alkalmazkodóképességet biztosít.

• **Együttműködés különböző LLM-ekkel**: Az MCP különböző LLM-ekkel működik, így rugalmasan válthatunk az alapmodellek között, hogy kiértékeljük, melyik teljesít jobban.

• **Szabványosított biztonság**: Az MCP szabványos hitelesítési módszert tartalmaz, ami megkönnyíti a bővíthetőséget további MCP-kiszolgálók hozzáférésének hozzáadásakor. Ez egyszerűbb, mint a különböző hagyományos API-khoz tartozó kulcsok és hitelesítési típusok kezelése.

### MCP-példa

![MCP-diagram](../../../translated_images/hu/mcp-diagram.e4ca1cbd551444a1.webp)

Képzeld el, hogy egy felhasználó egy MCP-alapú mesterségesintelligencia-asszisztens segítségével szeretne repülőjegyet foglalni.

1. **Kapcsolódás**: A mesterségesintelligencia-asszisztens (az MCP-kliens) csatlakozik egy légitársaság által biztosított MCP-kiszolgálóhoz.

2. **Eszközfelderítés**: A kliens megkérdezi a légitársaság MCP-kiszolgálójától: „Milyen eszközök állnak rendelkezésre?” A kiszolgáló olyan eszközöket sorol fel, mint a „search flights” és a „book flights”.

3. **Eszköz meghívása**: Ezután megkéred a mesterségesintelligencia-asszisztenst: „Keress egy repülőjáratot Portland és Honolulu között.” Az asszisztens az LLM segítségével felismeri, hogy meg kell hívnia a „search flights” eszközt, és átadja a megfelelő paramétereket: (kiindulási hely, úti cél,) az MCP-kiszolgálónak.

4. **Végrehajtás és válasz**: Az MCP-kiszolgáló burkolóként működve végrehajtja a tényleges hívást a légitársaság belső foglalási API-jához. Ezután megkapja a járatinformációkat, (például JSON-adatokat,) és visszaküldi azokat a mesterségesintelligencia-asszisztensnek.

5. **További interakció**: A mesterségesintelligencia-asszisztens megjeleníti a járatlehetőségeket. Miután kiválasztottál egy járatot, az asszisztens meghívhatja a „book flight” eszközt ugyanazon az MCP-kiszolgálón, ezzel befejezve a foglalást.

## Ügynökök közötti protokoll (A2A)

Míg az MCP az LLM-ek eszközökhöz való kapcsolódására összpontosít, az **ügynökök közötti (A2A) protokoll** egy lépéssel tovább megy, és lehetővé teszi a különböző mesterségesintelligencia-ügynökök közötti kommunikációt és együttműködést. Az A2A különböző szervezetek, környezetek és technológiai rendszerek mesterségesintelligencia-ügynökeit kapcsolja össze közös feladatok elvégzéséhez.

Megvizsgáljuk az A2A összetevőit és előnyeit, valamint egy példát arra, hogyan alkalmazható az utazási alkalmazásunkban.

A [travel-agent notebook](./code_samples/11-a2a-agent-framework.ipynb) üzeneteket továbbít az ügynökök között egyetlen Python-folyamaton belül. A [standard course setup](../00-course-setup/README.md)beállítást használja, nem pedig A2A-klienst vagy -kiszolgálót.

Ha ehelyett egy távoli A2A-ügynökhöz szeretnél csatlakozni, telepítsd a [optional A2A requirements](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) csomagot ugyanabban a környezetben. A tárház gyökérkönyvtárából futtasd a következő parancsot: `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Ezzel települ a Microsoft előzetes verziójú `agent-framework-a2a` adaptere és a kompatibilis `a2a-sdk` protokollkönyvtár. Lásd: [Csatlakozás A2A-ügynökhöz](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) egy klienspéldáért.

### Az A2A alapvető összetevői

Az A2A célja, hogy lehetővé tegye az ügynökök közötti kommunikációt és az együttműködésüket egy felhasználói részfeladat elvégzéséhez. A protokoll minden összetevője ehhez járul hozzá:

#### Ügynökkártya

Ahogyan egy MCP-kiszolgáló közzéteszi az eszközök listáját, az ügynökkártya is tartalmazza a következőket:
- Az ügynök neve.
- Az **általa elvégzett általános feladatok leírása,** amelyeket teljesít.
- Az **adott készségek listája** leírásokkal, hogy más ügynökök, (vagy akár emberi felhasználók) megértsék, mikor és miért érdemes meghívniuk az adott ügynököt.
- Az ügynök **aktuális végpont-URL-címe,** valamint az ügynök
- verziója **és** képességei, **például a folyamatos válaszadás és a leküldéses értesítések.** Ügynökvégrehajtó

#### Az ügynökvégrehajtó feladata, hogy

átadja a felhasználói beszélgetés kontextusát a távoli ügynöknek; **a távoli ügynöknek erre van szüksége a végrehajtandó feladat megértéséhez. Egy A2A-kiszolgálóban az ügynök a saját nagyméretű nyelvi modelljét**, LLM (használja) a beérkező kérések értelmezéséhez és a feladatok saját belső eszközeivel történő végrehajtásához.

#### Munkatermék

Miután egy távoli ügynök elvégezte a kért feladatot, a munkája eredménye munkatermékként jön létre. A munkatermék **tartalmazza az ügynök munkájának eredményét,**, a **végrehajtott feladat leírását,**, valamint a **szöveges kontextust,** amelyet a protokoll továbbít. A munkatermék elküldése után a kapcsolat a távoli ügynökkel megszakad, amíg újra szükség nem lesz rá.

#### Eseménysor

Ez az összetevő a **frissítések kezelésére és az üzenetek továbbítására**. szolgál. Éles környezetben különösen fontos az ügynökalapú rendszerek esetében, hogy az ügynökök közötti kapcsolat ne szakadjon meg a feladat befejezése előtt, főleg ha a feladatok elvégzése hosszabb időt vehet igénybe.

### Az A2A előnyei

• **Fokozott együttműködés**: Lehetővé teszi a különböző gyártók és platformok ügynökei számára az interakciót, a kontextus megosztását és az együttműködést, így zökkenőmentes automatizálást biztosít a hagyományosan elszigetelt rendszerek között.

• **Rugalmas modellválasztás**: Minden A2A-ügynök maga döntheti el, melyik LLM-et használja a kérések kiszolgálására, így ügynökönként optimalizált vagy finomhangolt modellek alkalmazhatók, szemben az egyetlen LLM-kapcsolattal, amely egyes MCP-helyzetekben használatos.

• **Beépített hitelesítés**: A hitelesítés közvetlenül az A2A-protokollba van integrálva, így robusztus biztonsági keretet biztosít az ügynökök közötti interakciókhoz.

### A2A-példa

![A2A-diagram](../../../translated_images/hu/A2A-Diagram.8666928d648acc26.webp)

Bővítsük ki az utazásfoglalási példánkat, ezúttal az A2A használatával.

1. **Felhasználói kérés több ügynök számára**: A felhasználó egy „Travel Agent” A2A-klienssel lép kapcsolatba,/például ezt mondva: „Kérlek, foglalj le egy teljes utazást Honoluluba a jövő hétre, repülőjegyekkel, szállodával és bérautóval együtt.”

2. **Utazási ügynök általi koordinálás**: Az utazási ügynök megkapja ezt az összetett kérést. Az LLM-jével értelmezi a feladatot, és megállapítja, hogy más, specializált ügynökökkel kell együttműködnie.

3. **Ügynökök közötti kommunikáció**: Az utazási ügynök ezután az A2A-protokoll segítségével kapcsolódik az alárendelt ügynökökhöz, például egy „Airline Agenthez”, egy „Hotel Agenthez” és egy „Car Rental Agenthez”, amelyeket különböző vállalatok hoztak létre.

4. **Delegált feladatvégrehajtás**: Az utazási ügynök konkrét feladatokat küld ezeknek a specializált ügynököknek, (például: „Keress repülőjáratokat Honoluluba”, „Foglalj szállodát”, „Bérelj autót”.)Ezek a saját LLM-jeiket futtató és saját eszközeiket használó specializált ügynökök (amelyek akár önálló MCP-kiszolgálók is lehetnek,)elvégzik a foglalás rájuk eső részét.

5. **Összesített válasz**: Miután az összes alárendelt ügynök elvégezte a feladatát, az utazási ügynök összeállítja az eredményeket: (a járat adatait, a szállodai visszaigazolást és az autóbérlés foglalását,) majd átfogó, csevegéshez hasonló választ küld a felhasználónak.

## Natural Language Web (NLWeb)

A webhelyek már régóta az információk és adatok internetes elérésének elsődleges eszközei a felhasználók számára.

Nézzük meg az NLWeb különböző összetevőit és előnyeit, valamint egy példán keresztül azt, hogyan működik az NLWeb az utazási alkalmazásunkban.

### Az NLWeb összetevői

- **NLWeb-alkalmazás (Alapszolgáltatás kódja)**: A természetes nyelvű kérdéseket feldolgozó rendszer. Összekapcsolja a platform különböző részeit a válaszok létrehozásához. Úgy is gondolhatsz rá, mint a webhely **természetes nyelvi funkcióit működtető motorra,** amely ezeket biztosítja.

- **NLWeb-protokoll**: Ez a **természetes nyelvű interakció alapvető szabálykészlete,** amely a válaszokat JSON-formátumban küldi vissza, (gyakran a Schema.org használatával.)Célja, hogy egyszerű alapot biztosítson a „mesterségesintelligencia-alapú webhez”, ahogyan a HTML lehetővé tette a dokumentumok online megosztását.

- **MCP-kiszolgáló (Model Context Protocol-végpont)**: Minden NLWeb-beállítás egyúttal **MCP-kiszolgálóként**. is működik. Ez azt jelenti, hogy **eszközöket (például egy „ask” metódust,) és adatokat** oszthat meg más mesterségesintelligencia-rendszerekkel. A gyakorlatban ez lehetővé teszi, hogy a mesterségesintelligencia-ügynökök használják a webhely tartalmát és képességeit, így a webhely a tágabb „ügynök-ökoszisztéma” részévé válhat.

- **Beágyazási modellek**: Ezeket a modelleket arra használják, hogy **a webhely tartalmát vektoroknak nevezett numerikus reprezentációkká alakítsák.** (Ezeket beágyazásoknak nevezzük.)A vektorok olyan módon ragadják meg a jelentést, hogy a számítógépek össze tudják hasonlítani és keresni tudjanak bennük. Egy speciális adatbázisban tárolják őket, a felhasználók pedig kiválaszthatják, melyik beágyazási modellt szeretnék használni.

- **Vektoradatbázis (Lekérdezési mechanizmus)**: Ez az adatbázis **tárolja a webhely tartalmának beágyazásait.**. Amikor valaki kérdést tesz fel, az NLWeb a vektoradatbázisban gyorsan megkeresi a leginkább releváns információkat. Hasonlóság szerint rangsorolva adja vissza a lehetséges válaszok listáját. Az NLWeb különböző vektortároló rendszerekkel működik, például a Qdranttal, a Snowflake-kel, a Milvusszal, az Azure AI Search-csel és az Elasticsearch-csel.

### NLWeb-példa

![NLWeb](../../../translated_images/hu/nlweb-diagram.c1e2390b310e5fe4.webp)

Gondoljunk ismét az utazásfoglaló webhelyünkre, ezúttal NLWeb-alapú változatban.

1. **Adatok betöltése**: Az utazási webhely meglévő termékkatalógusai, (például a járatlisták, a szállodaleírások és az utazási csomagok,) Schema.org-formátumban vannak megadva, vagy RSS-hírcsatornákból tölthetők be. Az NLWeb eszközei betöltik ezeket a strukturált adatokat, beágyazásokat hoznak létre, és helyi vagy távoli vektoradatbázisban tárolják őket.

2. **Természetes nyelvű lekérdezés (Ember)**: A felhasználó felkeresi a webhelyet, és a menük böngészése helyett ezt írja be egy csevegőfelületre: „Keress nekem egy családbarát, medencével rendelkező szállodát Honoluluban a jövő hétre.”

3. **NLWeb-feldolgozás**: Az NLWeb-alkalmazás fogadja ezt a lekérdezést. A megértéséhez továbbítja egy LLM-nek, miközben egyidejűleg releváns szállodákat keres a vektoradatbázisában.

4. **Pontos találatok**: Az LLM segít értelmezni az adatbázis keresési eredményeit, megtalálni a „családbarát”, „medence” és „Honolulu” feltételeknek leginkább megfelelő találatokat, majd természetes nyelvű választ formázni. Fontos, hogy a válasz a webhely katalógusában valóban szereplő szállodákra hivatkozik, így elkerüli a kitalált információkat.

5. **Interakció mesterségesintelligencia-ügynökkel**: Mivel az NLWeb MCP-kiszolgálóként működik, egy külső mesterségesintelligencia-alapú utazási ügynök is csatlakozhat a webhely NLWeb-példányához. Az ügynök ezután használhatja a következő `ask` MCP-metódust a webhely közvetlen lekérdezéséhez: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Az NLWeb-példány feldolgozza ezt, felhasználva az éttermi információkat tartalmazó adatbázisát, (ha be vannak töltve,)és strukturált JSON-választ ad vissza.

### További kérdéseid vannak az MCP-ről,/az A2A-ról/vagy az NLWebről?

Csatlakozz a [Microsoft Foundry Discordhoz,](https://discord.com/invite/ATgtXmAS5D) hogy megismerkedj más tanulókkal, részt vegyél a fogadóórákon, és választ kapj a mesterségesintelligencia-ügynökökkel kapcsolatos kérdéseidre.

## Források

- [MCP kezdőknek](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP-eszközök](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrálás az MCP SDK 2.x-re](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb-tárház](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Előző lecke

[MI-ügynökök éles környezetben](../10-ai-agents-production/README.md)

## Következő lecke

[Kontextustervezés MI-ügynökök számára](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->