# MI-ügynökök éles környezetben: megfigyelhetőség és értékelés

[![MI-ügynökök éles környezetben](../../../translated_images/hu/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Ahogy az MI-ügynökök kísérleti prototípusokból valós alkalmazásokká válnak, egyre fontosabbá válik, hogy megértsük a viselkedésüket, nyomon kövessük a teljesítményüket, és módszeresen értékeljük a kimeneteiket.

## Tanulási célok

A lecke elvégzése után tudni fogja, hogyan kell/megérteni:
- Az ügynökök megfigyelhetőségének és értékelésének alapfogalmait
- Az ügynökök teljesítményének, költségeinek és hatékonyságának javítására szolgáló módszereket
- Hogy mit és hogyan kell módszeresen értékelni az MI-ügynökökön
- Hogyan szabályozhatja a költségeket az MI-ügynökök éles környezetben történő üzembe helyezésekor
- Hogyan láthatja el műszerezettséggel a Microsoft Agent Framework segítségével létrehozott ügynököket

A cél az, hogy olyan ismereteket adjunk át, amelyek segítségével az „átláthatatlan” ügynökökből átlátható, kezelhető és megbízható rendszereket alakíthat ki.

_**Megjegyzés:** Fontos, hogy biztonságos és megbízható MI-ügynököket helyezzen üzembe. Tekintse meg a következő leckét is: [Megbízható MI-ügynökök létrehozása](../06-building-trustworthy-agents/README.md) .._

## Nyomkövetések és szakaszok

Az olyan megfigyelhetőségi eszközök, mint a [Langfuse](https://langfuse.com/) vagy a [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) az ügynökök futásait általában nyomkövetésekként és szakaszokként jelenítik meg.

- **Nyomkövetés** az ügynök teljes feladatát jelenti az elejétől a végéig (például egy felhasználói lekérdezés kezelését).
- **Szakaszok** a nyomkövetés egyes lépései (például egy nyelvi modell meghívása vagy adatok lekérése).

![Nyomkövetési fa a Langfuse-ban](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Megfigyelhetőség nélkül az MI-ügynök olyan lehet, mint egy „fekete doboz”: a belső állapota és gondolatmenete átláthatatlan, ezért nehéz diagnosztizálni a problémákat vagy optimalizálni a teljesítményt. Megfigyelhetőséggel az ügynökök „üvegdobozokká” válnak, vagyis átláthatóan működnek; ez elengedhetetlen a bizalom kiépítéséhez és ahhoz, hogy biztosítsuk a rendeltetésszerű működésüket. 

## Miért fontos a megfigyelhetőség éles környezetben?

Az MI-ügynökök éles környezetbe helyezése új kihívásokat és követelményeket támaszt. A megfigyelhetőség már nem csupán „jó, ha van” lehetőség, hanem alapvető képesség:

*   **Hibakeresés és a kiváltó ok elemzése**: Ha egy ügynök hibát jelez vagy váratlan kimenetet állít elő, a megfigyelhetőségi eszközök biztosítják azokat a nyomkövetéseket, amelyek segítségével meghatározható a hiba forrása. Ez különösen fontos az összetett ügynököknél, amelyek több LLM-hívást, eszközökkel való interakciót és feltételes logikát is tartalmazhatnak.
*   **Késleltetés- és költségkezelés**: Az MI-ügynökök gyakran LLM-ekre és más külső API-kra támaszkodnak, amelyek díját tokenenként vagy hívásonként számítják fel. A megfigyelhetőség lehetővé teszi ezeknek a hívásoknak a pontos nyomon követését, így azonosíthatók a túl lassú vagy költséges műveletek. Ez lehetővé teszi a csapatok számára az utasítások optimalizálását, a hatékonyabb modellek kiválasztását vagy a munkafolyamatok áttervezését a működési költségek kezelése és a jó felhasználói élmény biztosítása érdekében.
*   **Bizalom, biztonság és megfelelőség**: Számos alkalmazás esetében fontos biztosítani, hogy az ügynökök biztonságosan és etikusan viselkedjenek. A megfigyelhetőség ellenőrzési nyomvonalat biztosít az ügynökök műveleteiről és döntéseiről. Ez felhasználható az olyan problémák felismerésére és enyhítésére, mint az utasításinjektálás, a káros tartalom létrehozása vagy a személyazonosításra alkalmas adatok nem megfelelő kezelése (PII). A nyomkövetések áttekintésével például megértheti, hogy az ügynök miért adott egy bizonyos választ, vagy miért használt egy adott eszközt.
*   **Folyamatos fejlesztési ciklusok**: A megfigyelhetőségi adatok az iteratív fejlesztési folyamat alapját képezik. Az ügynökök valós környezetben nyújtott teljesítményének figyelésével a csapatok azonosíthatják a fejlesztendő területeket, adatokat gyűjthetnek a modellek finomhangolásához, és ellenőrizhetik a változtatások hatását. Ez olyan visszacsatolási ciklust hoz létre, amelyben az online értékelésből származó éles környezeti tapasztalatok irányítják az offline kísérletezést és finomítást, így fokozatosan javul az ügynök teljesítménye.

## Nyomon követendő főbb mérőszámok

Az ügynökök viselkedésének figyeléséhez és megértéséhez számos mérőszámot és jelzést kell nyomon követni. Bár a konkrét mérőszámok az ügynök céljától függően változhatnak, néhány minden esetben fontos.

Íme néhány a megfigyelhetőségi eszközök által figyelt leggyakoribb mérőszámok közül:

**Késleltetés:** Milyen gyorsan válaszol az ügynök? A hosszú várakozási idő rontja a felhasználói élményt. Az ügynök futásainak nyomkövetésével mérje a feladatok és az egyes lépések késleltetését. Például ha az ügynöknek 20 másodpercre van szüksége az összes modellhíváshoz, gyorsabb modell használatával vagy a modellhívások párhuzamos futtatásával felgyorsítható.

**Költségek:** Mennyibe kerül egy ügynökfutás? Az MI-ügynökök tokenenként számlázott LLM-hívásokra vagy külső API-kra támaszkodnak. Az eszközök gyakori használata vagy több utasítás gyorsan növelheti a költségeket. Ha például az ügynök ötször hív meg egy LLM-et a minőség csekély javulása érdekében, fel kell mérnie, hogy indokolt-e a költség, vagy csökkentheti-e a hívások számát, esetleg használhat-e olcsóbb modellt. A valós idejű figyelés a váratlan kiugrások felismerésében is segíthet (például túl sok API-hívást okozó hibák esetén).

**Kéréshibák:** Hány kérés feldolgozása hiúsult meg az ügynöknél? Ide tartozhatnak az API-hibák vagy a sikertelen eszközhívások. Az éles környezetben működő ügynök ellenállóbbá tételéhez tartalék megoldásokat vagy újrapróbálkozásokat állíthat be. Például ha az A LLM-szolgáltató nem érhető el, tartalékként átválthat a B LLM-szolgáltatóra.

**Felhasználói visszajelzés:** A közvetlen felhasználói értékelések bevezetése értékes információkkal szolgál. Ez magában foglalhat kifejezett értékeléseket (👍pozitív értékelés/👎negatív értékelés, ⭐1–5 csillag) vagy szöveges megjegyzéseket. A folyamatosan negatív visszajelzésekre érdemes odafigyelni, mivel ezek arra utalnak, hogy az ügynök nem az elvárt módon működik. 

**Implicit felhasználói visszajelzés:** A felhasználói viselkedés kifejezett értékelés nélkül is közvetett visszajelzést ad. Ilyen lehet például a kérdés azonnali átfogalmazása, az ismételt lekérdezés vagy az újrapróbálkozás gombra kattintás. Ha például azt látja, hogy a felhasználók ismételten ugyanazt kérdezik, az arra utal, hogy az ügynök nem az elvárt módon működik.

**Pontosság:** Milyen gyakran állít elő az ügynök helyes vagy kívánatos kimeneteket? A pontosság meghatározása változó (például a problémamegoldás helyessége, az információ-visszakeresés pontossága vagy a felhasználói elégedettség). Első lépésként határozza meg, mit jelent a siker az ügynök esetében. A pontosság automatikus ellenőrzésekkel, értékelési pontszámokkal vagy a feladat befejezését jelző címkékkel követhető nyomon. Például a nyomkövetéseket „sikeres” vagy „sikertelen” címkével láthatja el. 

**Automatikus értékelési mérőszámok:** Automatikus értékeléseket is beállíthat. Például egy LLM segítségével pontozhatja az ügynök kimenetét, például azt, hogy hasznos és pontos-e. Emellett számos nyílt forráskódú könyvtár segít az ügynök különböző szempontjainak pontozásában. Például: [RAGAS](https://docs.ragas.io/) RAG-ügynökökhöz, vagy a [LLM Guard](https://github.com/protectai/llm-guard) káros nyelvezet vagy utasításinjektálás felismerésére. 

A gyakorlatban ezeknek a mérőszámoknak a kombinációja adja a legteljesebb képet az MI-ügynök állapotáról. Ebben a fejezetben található [példajegyzetfüzet](./code_samples/10-expense_claim-demo.ipynb)bemutatja, hogyan néznek ki ezek a mérőszámok a gyakorlatban; először azonban megnézzük, hogyan épül fel egy tipikus értékelési munkafolyamat.

## Lássa el műszerezettséggel az ügynökét

A nyomkövetési adatok gyűjtéséhez műszerezettséggel kell ellátnia a kódot. A cél az, hogy az ügynökkód nyomkövetéseket és mérőszámokat bocsásson ki, amelyeket egy megfigyelhetőségi platform rögzíthet, feldolgozhat és megjeleníthet.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) az LLM-ek megfigyelhetőségének iparági szabványává vált. API-k, SDK-k és eszközök készletét biztosítja a telemetriai adatok létrehozásához, gyűjtéséhez és exportálásához. 

Számos műszerezettségi könyvtár burkolja be a meglévő ügynökkeretrendszereket, így egyszerűen exportálhatók az OpenTelemetry-szakaszok egy megfigyelhetőségi eszközbe. A Microsoft Agent Framework natív módon integrálódik az OpenTelemetryvel. Az alábbi példa bemutatja, hogyan látható el műszerezettséggel egy MAF-ügynök:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

A [példajegyzetfüzet](./code_samples/10-expense_claim-demo.ipynb) ebben a fejezetben bemutatja, hogyan láthatja el műszerezettséggel a MAF-ügynökét.

**Szakaszok manuális létrehozása:** A műszerezettségi könyvtárak jó kiindulási alapot nyújtanak, de gyakran van szükség részletesebb vagy egyéni információkra is. Egyéni alkalmazáslogika hozzáadásához manuálisan is létrehozhat szakaszokat. Még fontosabb, hogy egyéni attribútumokkal bővítheti az automatikusan vagy manuálisan létrehozott szakaszokat (más néven címkékkel vagy metaadatokkal). Ezek az attribútumok tartalmazhatnak az üzleti területre jellemző adatokat, köztes számításokat vagy bármilyen, hibakereséshez vagy elemzéshez hasznos kontextust, például `user_id`, `session_id`vagy `model_version`.

Példa nyomkövetések és szakaszok manuális létrehozására a következővel: [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Ügynökértékelés

A megfigyelhetőség mérőszámokat biztosít, az értékelés pedig ezen adatok elemzésének folyamata (és tesztek elvégzése) annak meghatározásához, hogy milyen jól teljesít az MI-ügynök, és hogyan javítható. Más szóval: ha már rendelkezik ezekkel a nyomkövetésekkel és mérőszámokkal, hogyan használhatja őket az ügynök megítélésére és a döntések meghozatalára? 

A rendszeres értékelés fontos, mert az MI-ügynökök gyakran nem determinisztikusak, és változhatnak (frissítések vagy a modell viselkedésének eltolódása miatt) – értékelés nélkül nem tudhatja, hogy az „okos ügynök” valóban jól végzi-e a dolgát, vagy romlott-e a teljesítménye.

Az MI-ügynökök értékelése két kategóriába sorolható: **online értékelés** és **offline értékelés**. Mindkettő értékes és kiegészíti egymást. Általában az offline értékeléssel kezdünk, mivel ez az ügynökök üzembe helyezése előtti minimálisan szükséges lépés.

### Offline értékelés

![Adathalmaz-elemek a Langfuse-ban](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Ez az ügynök ellenőrzött környezetben történő értékelését jelenti, jellemzően tesztadat-halmazok, nem pedig élő felhasználói lekérdezések segítségével. Gondosan összeállított adathalmazokat használ, amelyeknél ismert az elvárt kimenet vagy a helyes viselkedés, majd ezeken futtatja az ügynököt. 

Ha például matematikai szöveges feladatokat megoldó ügynököt készített, létrehozhat egy [tesztadat-halmazt](https://huggingface.co/datasets/openai/gsm8k) 100 ismert megoldású feladattal. Az offline értékelést gyakran a fejlesztés során végzik el (és része lehet a CI/CD-folyamatoknak) a fejlesztések ellenőrzésére vagy a visszaesések megelőzésére. Ennek előnye, hogy az értékelés **megismételhető, és egyértelmű pontossági mérőszámokat ad, mivel rendelkezésre áll a helyes válasz**. A felhasználói lekérdezéseket is szimulálhatja, majd az ügynök válaszait ideális válaszokkal vetheti össze, vagy használhatja a fent ismertetett automatikus mérőszámokat. 

Az offline értékelés egyik fő kihívása annak biztosítása, hogy a tesztadat-halmaz átfogó legyen, és továbbra is releváns maradjon: az ügynök jól teljesíthet egy rögzített tesztkészleten, de az éles környezetben egészen más lekérdezésekkel találkozhat. Ezért rendszeresen frissítse a tesztkészleteket új szélső esetekkel és a valós helyzeteket tükröző példákkal. Hasznos a kisebb „gyors ellenőrző” esetek és a nagyobb értékelési készletek kombinációja: a kisebb készletek gyors ellenőrzésekhez, a nagyobbak pedig átfogóbb teljesítménymérőszámokhoz.

### Online értékelés 

![A megfigyelhetőségi mérőszámok áttekintése](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Ez az ügynök élő, valós környezetben, vagyis éles használat közbeni értékelését jelenti. Az online értékelés során figyelemmel kísérjük az ügynök valós felhasználói interakciók során nyújtott teljesítményét, és folyamatosan elemezzük az eredményeket. 

Például nyomon követheti a sikerességi arányokat, a felhasználói elégedettségi pontszámokat vagy az élő forgalom egyéb mérőszámait. Az online értékelés előnye, hogy **olyan dolgokat is feltár, amelyekre laboratóriumi környezetben nem feltétlenül számít** – idővel megfigyelheti a modell eltolódását (ha az ügynök hatékonysága a bemeneti minták változásával romlik) és felismerheti azokat a váratlan lekérdezéseket vagy helyzeteket, amelyek nem szerepeltek a tesztadatokban. Így valós képet kap arról, hogyan viselkedik az ügynök éles körülmények között. 

Az online értékelés gyakran magában foglalja a megbeszéltek szerint a közvetett és közvetlen felhasználói visszajelzések gyűjtését, valamint árnyéktesztelést vagy A//B-teszteket (is, amelyek során az ügynök új verziója párhuzamosan fut a régi verzióval az összehasonlítás érdekében). A kihívást az jelenti, hogy nehéz lehet megbízható címkéket vagy pontszámokat szerezni az élő interakciókhoz: előfordulhat, hogy a felhasználói visszajelzésre vagy a későbbi mérőszámokra kell támaszkodnia (például arra, hogy a felhasználó rákattintott-e az eredményre). 

### A kettő kombinálása

Az online és az offline értékelés nem zárja ki egymást; kifejezetten jól kiegészítik egymást. Az online megfigyelésből származó tapasztalatok (például újfajta felhasználói lekérdezések, amelyeknél az ügynök gyengén teljesít) felhasználhatók az offline tesztadat-halmazok bővítésére és javítására. Ezzel szemben az offline teszteken jól teljesítő ügynökök magabiztosabban helyezhetők üzembe, majd figyelhetők online. 

Sok csapat a következő ciklust alkalmazza: 

_offline értékelés -> üzembe helyezés -> online megfigyelés -> új hibás esetek gyűjtése -> hozzáadás az offline adathalmazhoz -> az ügynök finomítása -> ismétlés_.

## Gyakori problémák

Az MI-ügynökök éles környezetben történő üzembe helyezése során különféle kihívásokkal találkozhat. Íme néhány gyakori probléma és lehetséges megoldásuk:

| **Probléma**    | **Lehetséges megoldás**   |
| ------------- | ------------------ |
| Az MI-ügynök nem hajtja végre következetesen a feladatokat | - Finomítsa az MI-ügynöknek adott utasítást; fogalmazza meg egyértelműen a célokat.<br>- Határozza meg, hol segíthet a feladatok részfeladatokra bontása és több ügynök közötti elosztása. |
| Az MI-ügynök folyamatos ciklusokba kerül  | - Határozzon meg egyértelmű megszakítási feltételeket, hogy az ügynök tudja, mikor kell leállítania a folyamatot.<br>- Az érvelést és tervezést igénylő összetett feladatokhoz használjon nagyobb, érvelési feladatokra specializált modellt. |
| Az MI-ügynök eszközhívásai nem működnek megfelelően   | - Tesztelje és ellenőrizze az eszköz kimenetét az ügynökrendszeren kívül.<br>- Finomítsa a megadott paramétereket, utasításokat és eszközneveket.  |
| A többügynökös rendszer működése nem következetes | - Finomítsa az egyes ügynököknek adott utasításokat, hogy azok konkrétak és egymástól jól elkülönülők legyenek.<br>- Építsen hierarchikus rendszert egy „útválasztó” vagy vezérlőügynök használatával, amely meghatározza, melyik ügynök a megfelelő. |

E problémák közül sok hatékonyabban azonosítható, ha rendelkezésre áll a megfigyelhetőség. A korábban tárgyalt nyomkövetések és mérőszámok segítenek pontosan meghatározni, hol merülnek fel problémák az ügynök munkafolyamatában, így a hibakeresés és az optimalizálás sokkal hatékonyabbá válik.

## Költségek kezelése

Íme néhány stratégia az MI-ügynökök éles környezetben történő üzembe helyezési költségeinek kezelésére:

**Kisebb modellek használata:** Kis nyelvi modellek (KNYM-ek) jól teljesíthetnek bizonyos ágensalapú felhasználási esetekben, és jelentősen csökkenthetik a költségeket. Ahogy korábban említettük, a teljesítmény nagyobb modellekhez viszonyított meghatározására és összehasonlítására szolgáló értékelőrendszer kialakítása a legjobb módja annak, hogy megértsük, mennyire teljesít jól egy KNYM az adott felhasználási esetben. Érdemes KNYM-eket használni egyszerűbb feladatokhoz, például szándékbesoroláshoz vagy paraméterkinyeréshez, míg az összetett következtetési feladatokat bízzuk nagyobb modellekre.

**Útválasztó modell használata:** Hasonló stratégia a különböző típusú és méretű modellek használata. Egy LLM-et/KNYM-et vagy kiszolgáló nélküli függvényt is használhatsz arra, hogy a kéréseket összetettségük alapján a legmegfelelőbb modellekhez irányítsd. Ezzel a költségeket is csökkentheted, miközben biztosítod a megfelelő teljesítményt az egyes feladatokhoz. Például irányítsd az egyszerű lekérdezéseket kisebb, gyorsabb modellekhez, és csak összetett következtetési feladatokhoz használj költséges, nagy modelleket.

**Válaszok gyorsítótárazása:** A gyakori kérések és feladatok azonosítása, valamint a válaszok biztosítása még azelőtt, hogy azok áthaladnának az ágensalapú rendszeren, jó módszer a hasonló kérések számának csökkentésére. Akár egy olyan folyamatot is kialakíthatsz, amely egyszerűbb AI-modellek segítségével megállapítja, mennyire hasonlít egy kérés a gyorsítótárazott kérésekhez. Ez a stratégia jelentősen csökkentheti a gyakran ismételt kérdések vagy a gyakori munkafolyamatok költségeit.

## Nézzük meg, hogyan működik ez a gyakorlatban

A [Foundry értékelő jegyzetfüzet](./code_samples/10-python-agent-framework.ipynb)futtatásához végezd el a [kurzus beállítását](../00-course-setup/README.md#verify-your-setup). Az értékelő ugyanazt a modelltelepítést használja, és nincs szüksége külső telemetriai szolgáltatásra.

A [szakasz példajegyzetfüzetében](./code_samples/10-expense_claim-demo.ipynb)példákat látunk arra, hogyan használhatunk megfigyelhetőségi eszközöket az ágensünk figyelésére és értékelésére.


### További kérdéseid vannak az éles környezetben működő AI-ügynökökről?

Csatlakozz a [Microsoft Foundry Discord-közösségéhez](https://discord.com/invite/ATgtXmAS5D) , ismerkedj meg más tanulókkal, vegyél részt fogadóórákon, és kapj választ az AI-ügynökökkel kapcsolatos kérdéseidre.

## Készen állsz az éles üzembe helyezésre?

Most már tudod, hogyan figyelhetsz meg egy ügynököt trace-ekkel, spanekkel és metrikákkal, valamint hogyan értékelheted offline és online. Ezekre az alapokra épülnek a későbbi leckék, köztük a 16. lecke az éles környezetben történő, nagy léptékű üzembe helyezésről. Ha egy különálló, teljes körű kurzust keresel, amely egyetlen ügynökön keresztül mutatja be az éles környezet bevált gyakorlatait, nézd meg ezt:

**[AI-ügynökök építése a nulláról az éles környezetig](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** sorrendben elvégzendő kurzus, amely egyetlen példát használ: egy **fejlesztői betanító ügynököt**. Az ügynök végigmegy a teljes életcikluson:

- **Tervezés**, majd **építés** a Microsoft Agent Framework használatával.
- **Értékelés** a Microsoft Foundryban, az ebben a leckében bemutatott offline és online értékelési módszerek alkalmazásával.
- **Üzembe helyezés** hosztolt ügynökként, és felkészítés az éles környezetre: irányítás, memória, MCP-alapú eszköztár és A2A.

Ez a kurzus több leckén át mutatja be az éles környezettel kapcsolatos fogalmakat, a Nulláról az éles környezetig kurzus pedig egyetlen ügynökön keresztül, teljes körű folyamatként fogja össze őket.

## Előző lecke

[Metakogníciós tervezési minta](../09-metacognition/README.md)

## Következő lecke

[Ágensprotokollok](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->