# MI-ügynökök éles környezetben: megfigyelhetőség és értékelés

[![MI-ügynökök éles környezetben](../../../translated_images/hu/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Ahogy az MI-ügynökök kísérleti prototípusokból valós alkalmazásokká válnak, egyre fontosabbá válik, hogy megértsük a viselkedésüket, nyomon kövessük a teljesítményüket, és rendszeresen értékeljük a kimeneteiket.

## Tanulási célok

A lecke elvégzése után meg fogja érteni, hogyan/lehet megismerni:
- az ügynökök megfigyelhetőségének és értékelésének alapfogalmait
- az ügynökök teljesítményének, költségeinek és hatékonyságának javítására szolgáló technikákat
- az MI-ügynökök rendszeres értékelésének módját és szempontjait
- az MI-ügynökök éles környezetben történő bevezetésekor felmerülő költségek kezelését
- a Microsoft Agent Frameworkkel készült ügynökök műszerezését

A cél, hogy olyan tudással vértezzük fel, amellyel az „átláthatatlan dobozként” működő ügynököket átlátható, kezelhető és megbízható rendszerekké alakíthatja.

_**Megjegyzés:** Fontos, hogy biztonságos és megbízható MI-ügynököket vezessünk be. Tekintse meg a [Megbízható MI-ügynökök készítése](../06-building-trustworthy-agents/README.md) című leckét is._

## Nyomkövetések és szakaszok

Az olyan megfigyelhetőségi eszközök, mint a [Langfuse](https://langfuse.com/) vagy a [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) általában nyomkövetések és szakaszok formájában jelenítik meg az ügynökök futásait.

- **Nyomkövetés** egy teljes ügynökfeladatot ábrázol az elejétől a végéig (például egy felhasználói kérdés kezelését).
- **A szakaszok** a nyomkövetés egyes lépései (például egy nyelvi modell meghívása vagy adatok lekérése).

![Nyomkövetési fa a Langfuse-ban](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Megfigyelhetőség nélkül az MI-ügynökök „átláthatatlan doboznak” tűnhetnek: belső állapotuk és gondolatmenetük nem látható, ezért nehéz a problémákat diagnosztizálni vagy a teljesítményt optimalizálni. A megfigyelhetőség „üvegdobozzá” teszi az ügynököket, átláthatóságot biztosítva, ami létfontosságú a bizalom kiépítéséhez és annak garantálásához, hogy az elvárásoknak megfelelően működjenek. 

## Miért fontos a megfigyelhetőség éles környezetben?

Az MI-ügynökök éles környezetbe helyezése új kihívásokkal és követelményekkel jár. A megfigyelhetőség már nem csupán „jó, ha van”, hanem kritikus képesség:

*   **Hibakeresés és a kiváltó ok elemzése**: Ha egy ügynök hibát jelez vagy váratlan kimenetet ad, a megfigyelhetőségi eszközök olyan nyomkövetéseket biztosítanak, amelyek segítségével megállapítható a hiba forrása. Ez különösen fontos az összetett ügynököknél, amelyek több LLM-hívást, eszközhasználatot és feltételes logikát is magukban foglalhatnak.
*   **Késleltetés- és költségkezelés**: Az MI-ügynökök gyakran LLM-ekre és más külső API-kra támaszkodnak, amelyeknél tokenenként vagy hívásonként kell fizetni. A megfigyelhetőség lehetővé teszi e hívások pontos nyomon követését, így azonosíthatók a túl lassú vagy költséges műveletek. Ez lehetővé teszi a csapatok számára az utasítások optimalizálását, hatékonyabb modellek választását vagy a munkafolyamatok újratervezését, így kezelhetők a működési költségek és biztosítható a jó felhasználói élmény.
*   **Bizalom, biztonság és megfelelőség**: Számos alkalmazás esetében fontos biztosítani, hogy az ügynökök biztonságosan és etikusan viselkedjenek. A megfigyelhetőség auditálható nyomot biztosít az ügynökök műveleteiről és döntéseiről. Ez felhasználható az olyan problémák észlelésére és mérséklésére, mint az utasításinjektálás, a káros tartalom létrehozása vagy a személyazonosításra alkalmas adatok nem megfelelő kezelése (PII). A nyomkövetések áttekintésével például megértheti, hogy az ügynök miért adott egy adott választ, vagy miért használt egy bizonyos eszközt.
*   **Folyamatos fejlesztési ciklusok**: A megfigyelhetőségi adatok az iteratív fejlesztési folyamat alapját képezik. Az ügynökök valós környezetben nyújtott teljesítményének figyelésével a csapatok azonosíthatják a fejlesztendő területeket, adatokat gyűjthetnek a modellek finomhangolásához, és ellenőrizhetik a módosítások hatását. Így visszacsatolási ciklus jön létre, amelyben az online értékelésből származó éles környezeti tapasztalatok irányítják az offline kísérletezést és finomítást, fokozatosan javítva az ügynökök teljesítményét.

## Nyomon követendő fő mérőszámok

Az ügynökök viselkedésének nyomon követéséhez és megértéséhez számos mérőszámot és jelzést érdemes figyelni. Bár a konkrét mérőszámok az ügynök céljától függően eltérhetnek, néhány minden esetben fontos.

Íme néhány a megfigyelhetőségi eszközök által leggyakrabban figyelt mérőszámok közül:

**Késleltetés:** Milyen gyorsan válaszol az ügynök? A hosszú várakozási idő rontja a felhasználói élményt. Az ügynökfutások nyomkövetésével mérje a feladatok és az egyes lépések késleltetését. Például egy ügynök, amelynek az összes modellhívása 20 másodpercig tart, felgyorsítható egy gyorsabb modell használatával vagy a modellhívások párhuzamos futtatásával.

**Költségek:** Mennyibe kerül egy ügynökfutás? Az MI-ügynökök tokenenként számlázott LLM-hívásokra vagy külső API-kra támaszkodnak. A gyakori eszközhasználat vagy a több utasítás gyorsan megnövelheti a költségeket. Ha például egy ügynök ötször hív meg egy LLM-et a minőség csekély javulásáért, mérlegelnie kell, hogy indokolt-e a költség, vagy csökkenthető-e a hívások száma, esetleg használható-e olcsóbb modell. A valós idejű megfigyelés a váratlan kiugrások felismerésében is segíthet (például a túl sok API-hívást okozó hibákéban).

**Kéréshibák:** Hány kérést nem tudott teljesíteni az ügynök? Ide tartozhatnak az API-hibák vagy a sikertelen eszközhívások. Ha éles környezetben ellenállóbbá szeretné tenni az ügynököt ezekkel szemben, tartalékmegoldásokat vagy újrapróbálkozásokat állíthat be. Például ha az A LLM-szolgáltató nem működik, tartalékként átválthat a B LLM-szolgáltatóra.

**Felhasználói visszajelzés:** A közvetlen felhasználói értékelések értékes információkkal szolgálnak. Ezek közé tartozhatnak a kifejezett értékelések (👍 pozitív értékelés/👎 negatív értékelés, ⭐ 1–5 csillag) vagy szöveges megjegyzések. A rendszeres negatív visszajelzésekre érdemes odafigyelni, mert azt jelezhetik, hogy az ügynök nem az elvárásoknak megfelelően működik. 

**Közvetett felhasználói visszajelzés:** A felhasználói viselkedés kifejezett értékelés nélkül is közvetett visszajelzést ad. Ide tartozhat a kérdés azonnali átfogalmazása, az ismételt kérdezés vagy az újrapróbálkozás gombra kattintás. Ha például azt látja, hogy a felhasználók újra meg újra felteszik ugyanazt a kérdést, az azt jelzi, hogy az ügynök nem az elvárásoknak megfelelően működik.

**Pontosság:** Milyen gyakran ad az ügynök helyes vagy kívánatos kimenetet? A pontosság meghatározása eltérő lehet (például a problémamegoldás helyessége, az információkeresés pontossága vagy a felhasználói elégedettség). Első lépésként határozza meg, mit jelent a siker az ügynök esetében. A pontosságot automatizált ellenőrzésekkel, értékelési pontszámokkal vagy a feladat teljesítését jelző címkékkel követheti nyomon. A nyomkövetéseket például „sikeres” vagy „sikertelen” címkével láthatja el. 

**Automatizált értékelési mérőszámok:** Automatizált értékeléseket is beállíthat. Például egy LLM-mel pontozhatja az ügynök kimenetét, például aszerint, hogy hasznos és pontos-e. Emellett számos nyílt forráskódú könyvtár segít az ügynök különböző szempontjainak pontozásában. Például a [RAGAS](https://docs.ragas.io/) RAG-ügynökökhöz, illetve az [LLM Guard](https://github.com/protectai/llm-guard) a káros nyelvezet vagy az utasításinjektálás észleléséhez. 

A gyakorlatban e mérőszámok kombinációjával kaphatunk a legteljesebb képet az MI-ügynök állapotáról. Ebben a fejezetben található [példajegyzetfüzetben](./code_samples/10-expense_claim-demo.ipynb)megmutatjuk, hogyan néznek ki ezek a mérőszámok valós példákban, előtte azonban megismerjük egy tipikus értékelési munkafolyamat felépítését.

## Műszerezze az ügynökét

A nyomkövetési adatok gyűjtéséhez műszereznie kell a kódot. A cél az ügynökkód úgy történő műszerezése, hogy nyomkövetéseket és mérőszámokat bocsásson ki, amelyeket egy megfigyelhetőségi platform rögzíteni, feldolgozni és megjeleníteni tud.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) az LLM-ek megfigyelhetőségének iparági szabványává vált. API-k, SDK-k és eszközök készletét biztosítja telemetriai adatok létrehozásához, gyűjtéséhez és exportálásához. 

Számos műszerezési könyvtár fogja körül a meglévő ügynökkeretrendszereket, így könnyen exportálhatók az OpenTelemetry-szakaszok egy megfigyelhetőségi eszközbe. A Microsoft Agent Framework natív módon integrálódik az OpenTelemetryvel. Az alábbi példa bemutatja egy MAF-ügynök műszerezését:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

A fejezetben található [példajegyzetfüzet](./code_samples/10-expense_claim-demo.ipynb) bemutatja, hogyan műszerezheti a MAF-ügynökét.

**Szakaszok manuális létrehozása:** A műszerezési könyvtárak jó alapot biztosítanak, de gyakran szükség van részletesebb vagy egyéni információkra is. Egyéni alkalmazáslogika hozzáadásához manuálisan is létrehozhat szakaszokat. Ennél is fontosabb, hogy egyéni attribútumokkal gazdagíthatja az automatikusan vagy manuálisan létrehozott szakaszokat (más néven címkékkel vagy metaadatokkal). Ezek az attribútumok tartalmazhatnak az üzleti területre jellemző adatokat, köztes számításokat vagy bármilyen, hibakereséshez vagy elemzéshez hasznos kontextust, például `user_id`, `session_id`, illetve `model_version`.

Példa nyomkövetések és szakaszok manuális létrehozására a [Langfuse Python SDK-val](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Ügynökértékelés

A megfigyelhetőség mérőszámokat biztosít, az értékelés viszont ezen adatok elemzésének folyamata (és tesztek elvégzése) annak megállapítására, hogy milyen jól teljesít egy MI-ügynök, és hogyan javítható. Más szóval: ha már rendelkezésére állnak ezek a nyomkövetések és mérőszámok, hogyan használja fel őket az ügynök megítélésére és a döntéshozatalra? 

A rendszeres értékelés azért fontos, mert az MI-ügynökök gyakran nem determinisztikusak, és változhatnak (frissítések vagy a modell viselkedésének eltolódása miatt) – értékelés nélkül nem tudhatja, hogy az „okos ügynök” valóban jól végzi-e a dolgát, vagy romlott a teljesítménye.

Az MI-ügynökök értékelése két kategóriába sorolható: **online értékelésre** és **offline értékelésre**. Mindkettő hasznos, és kiegészítik egymást. Általában az offline értékeléssel kezdünk, mivel ez a minimálisan szükséges lépés bármely ügynök bevezetése előtt.

### Offline értékelés

![Adatkészlet-elemek a Langfuse-ban](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Ennek során az ügynököt ellenőrzött környezetben értékeljük, jellemzően tesztadatkészletek, nem pedig élő felhasználói lekérdezések segítségével. Összeállított adatkészleteket használunk, amelyeknél ismerjük az elvárt kimenetet vagy helyes viselkedést, majd ezeken futtatjuk az ügynököt. 

Ha például egy szöveges matematikai feladatokat megoldó ügynököt készített, lehet egy [tesztadatkészlete](https://huggingface.co/datasets/openai/gsm8k) 100 olyan feladattal, amelynek ismert a megoldása. Az offline értékelést gyakran a fejlesztés során végzik (és a CI/CD-folyamatok része is lehet) a fejlesztések ellenőrzésére vagy a visszaesések megelőzésére. Előnye, hogy **megismételhető, és egyértelmű pontossági mérőszámokat kaphat, mivel ismertek a helyes válaszok**. A fentiek szerint felhasználói lekérdezéseket is szimulálhat, és az ügynök válaszait ideális válaszokkal vetheti össze, vagy automatizált mérőszámokat használhat. 

Az offline értékelés legnagyobb kihívása annak biztosítása, hogy a tesztadatkészlet átfogó és releváns maradjon – az ügynök jól teljesíthet egy rögzített tesztkészleten, de éles környezetben egészen más lekérdezésekkel találkozhat. Ezért a tesztkészleteket folyamatosan frissíteni kell az új szélső esetekkel és a valós helyzeteket tükröző példákkal. Hasznos a kis méretű „gyors ellenőrző” esetek és a nagyobb értékelőkészletek vegyes használata: a kis készletek gyors ellenőrzésekhez, a nagyobbak pedig átfogóbb teljesítménymérőszámokhoz.

### Online értékelés 

![A megfigyelhetőségi mérőszámok áttekintése](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Ez az ügynök értékelését jelenti élő, valós környezetben, vagyis éles környezetben, tényleges használat közben. Az online értékelés során nyomon követjük az ügynök valós felhasználói interakciók során nyújtott teljesítményét, és folyamatosan elemezzük az eredményeket. 

Például nyomon követheti az éles forgalom sikerességi arányait, a felhasználói elégedettségi pontszámokat vagy más mérőszámokat. Az online értékelés előnye, hogy **olyan dolgokat is feltár, amelyekre laboratóriumi környezetben nem feltétlenül számítana** – idővel megfigyelheti a modell sodródását (ha a bemeneti minták változásával romlik az ügynök hatékonysága) és észreveheti azokat a váratlan lekérdezéseket vagy helyzeteket, amelyek nem szerepeltek a tesztadatokban. Így valós képet kaphat arról, hogyan viselkedik az ügynök a gyakorlatban. 

Az online értékelés gyakran magában foglalja a már említett közvetett és kifejezett felhasználói visszajelzések gyűjtését, és esetleg árnyékteszteket vagy A/B teszteket (is, amelyek során az ügynök új verziója a régivel párhuzamosan fut, hogy össze lehessen hasonlítani őket). Kihívást jelenthet azonban az élő interakciókhoz megbízható címkéket vagy pontszámokat rendelni – támaszkodhat a felhasználói visszajelzésekre vagy későbbi mérőszámokra (például arra, hogy a felhasználó rákattintott-e az eredményre). 

### A kettő kombinálása

Az online és az offline értékelések nem zárják ki egymást, hanem jól kiegészítik egymást. Az online megfigyelésből származó információk (például olyan új típusú felhasználói lekérdezések, amelyeknél az ügynök gyengén teljesít) felhasználhatók az offline tesztadatkészletek bővítésére és javítására. Ezzel szemben az offline teszteken jól teljesítő ügynökök nagyobb biztonsággal vezethetők be, majd figyelhetők meg online. 

Valójában sok csapat ciklust alkalmaz: 

_offline értékelés –> bevezetés –> online megfigyelés –> új hibás esetek gyűjtése –> hozzáadás az offline adatkészlethez –> az ügynök finomítása –> ismétlés_.

## Gyakori problémák

Az MI-ügynökök éles környezetbe helyezésekor különféle kihívásokkal találkozhat. Íme néhány gyakori probléma és lehetséges megoldásuk:

| **Probléma**    | **Lehetséges megoldás**   |
| ------------- | ------------------ |
| Az MI-ügynök nem végzi következetesen a feladatokat | - Finomítsa az MI-ügynöknek adott utasítást; fogalmazza meg egyértelműen a célokat.<br>- Mérje fel, hogy a feladatok részfeladatokra bontása és több ügynök általi kezelése hol segíthet. |
| Az MI-ügynök folyamatos ciklusokba kerül  | - Határozzon meg egyértelmű leállítási feltételeket, hogy az ügynök tudja, mikor kell befejeznie a folyamatot.<br>- Következtetést és tervezést igénylő összetett feladatokhoz használjon nagyobb, következtetési feladatokra specializált modellt. |
| Az MI-ügynök eszközhívásai nem működnek megfelelően   | - Tesztelje és ellenőrizze az eszköz kimenetét az ügynökrendszeren kívül.<br>- Finomítsa az eszközök meghatározott paramétereit, utasításait és elnevezését.  |
| A többügynökös rendszer teljesítménye nem következetes | - Finomítsa az egyes ügynököknek adott utasításokat, hogy azok konkrétak legyenek, és egyértelműen különbözzenek egymástól.<br>- Építsen hierarchikus rendszert egy „útválasztó” vagy vezérlő ügynökkel, amely meghatározza, melyik ügynök a megfelelő. |

E problémák közül sok hatékonyabban azonosítható, ha rendelkezésre áll a megfigyelhetőség. A korábban tárgyalt nyomkövetések és mérőszámok segítenek pontosan meghatározni, hogy az ügynök munkafolyamatának mely pontján jelentkeznek a problémák, így a hibakeresés és az optimalizálás sokkal hatékonyabbá válik.

## Költségkezelés

Íme néhány stratégia az MI-ügynökök éles környezetbe helyezésével járó költségek kezelésére:

**Kisebb modellek használata:** Kis nyelvi modellek (SLM-ek) jól teljesíthetnek bizonyos ügynökalapú felhasználási esetekben, és jelentősen csökkenthetik a költségeket. Ahogy korábban említettük, egy értékelőrendszer kialakítása a nagyobb modellekhez viszonyított teljesítmény mérésére és összehasonlítására a legjobb módja annak, hogy megértsd, milyen jól teljesít majd egy SLM a felhasználási esetedben. Érdemes SLM-eket használni egyszerűbb feladatokhoz, például szándékbesoroláshoz vagy paraméterkinyeréshez, a nagyobb modelleket pedig az összetett következtetést igénylő feladatokra tartogatni.

**Útválasztó modell használata:** Hasonló stratégia a különböző típusú és méretű modellek használata. Használhatsz LLM/SLM-et vagy kiszolgáló nélküli függvényt, hogy az összetettség alapján a legmegfelelőbb modellekhez irányítsd a kéréseket. Ez a költségek csökkentésében is segít, miközben biztosítja a megfelelő teljesítményt az egyes feladatokhoz. Például irányítsd az egyszerű lekérdezéseket kisebb, gyorsabb modellekhez, a költséges nagy modelleket pedig csak összetett következtetést igénylő feladatokhoz használd.

**Válaszok gyorsítótárazása:** A gyakori kérések és feladatok azonosítása, valamint a válaszok megadása még azelőtt, hogy azok eljutnának az ügynökalapú rendszeredhez, jó módszer a hasonló kérések mennyiségének csökkentésére. Akár egy folyamatot is megvalósíthatsz, amely egyszerűbb AI-modellek segítségével megállapítja, mennyire hasonlít egy kérés a gyorsítótárban tárolt kérésekhez. Ez a stratégia jelentősen csökkentheti a gyakran ismételt kérdések vagy a gyakori munkafolyamatok költségeit.

## Nézzük meg, hogyan működik ez a gyakorlatban

A [Foundry-értékelési jegyzetfüzet](./code_samples/10-python-agent-framework.ipynb)futtatásához végezd el a [kurzus beállítását](../00-course-setup/README.md#verify-your-setup). Az értékelő ugyanazt a modelltelepítést használja, és nincs szüksége külső telemetriai szolgáltatásra.

Ennek a szakasznak a [példajegyzetfüzetében](./code_samples/10-expense_claim-demo.ipynb)példákat nézünk meg arra, hogyan használhatunk megfigyelhetőségi eszközöket az ügynökünk felügyeletére és értékelésére.


### További kérdéseid vannak az éles környezetben működő AI-ügynökökről?

Csatlakozz a [Microsoft Foundry Discord-közösséghez](https://discord.com/invite/ATgtXmAS5D) , ahol találkozhatsz más tanulókkal, részt vehetsz fogadóórákon, és választ kaphatsz az AI-ügynökökkel kapcsolatos kérdéseidre.

## Készen állsz az élesítésre?

Most már tudod, hogyan figyelhetsz meg egy ügynököt nyomkövetésekkel, szakaszokkal és metrikákkal, valamint hogyan értékelheted offline és online. Ezekre az alapokra építenek a későbbi leckék, köztük a 16. lecke, amely a nagy léptékű üzembe helyezésről szól. Ha egy különálló, teljes körű kurzust keresel, amely egyetlen ügynökön keresztül mutatja be az éles környezetre vonatkozó gyakorlatokat, nézd meg ezt:

**[AI-ügynökök építése a nulláról az éles üzemig](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** úgy készült, hogy sorrendben végezd el, egyetlen példát használva: egy **fejlesztői betanító ügynök**. Az ügynököt végigvezeti a teljes életcikluson:

- **Tervezés**, majd **megvalósítás** a Microsoft Agent Framework használatával.
- **Értékelés** a Microsoft Foundryban, a leckében bemutatott offline és online értékelési elvek alkalmazásával.
- **Üzembe helyezés** hosztolt ügynökként, és felkészítés az éles használatra: irányítás, memória, MCP-alapú eszköztár és A2A.

Ez a kurzus több leckén keresztül mutatja be az éles használat fogalmait, a Zero To Production viszont egyetlen ügynökön keresztüli, teljes körű folyamatban egyesíti őket.

## Előző lecke

[Metakogníciós tervezési minta](../09-metacognition/README.md)

## Következő lecke

[Ügynökalapú protokollok](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->