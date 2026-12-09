# MI-ügynökök éles környezetben: megfigyelhetőség és kiértékelés

[![MI-ügynökök éles környezetben](../../../translated_images/hu/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Ahogy az MI-ügynökök kísérleti prototípusokból valós alkalmazásokká válnak, fontossá válik a viselkedésük megértése, a teljesítményük monitorozása és a kimeneteik szisztematikus kiértékelése.

## Tanulási célok

A lecke elvégzése után tudni fogja, hogyan kell, illetve meg fogja érteni a következőket:
- Az ügynökök megfigyelhetőségének és kiértékelésének alapfogalmai
- Az ügynökök teljesítményének, költségeinek és hatékonyságának javítására szolgáló technikák
- Mit és hogyan kell szisztematikusan kiértékelni az MI-ügynökökben
- Hogyan szabályozhatók a költségek az MI-ügynökök éles környezetben történő üzembe helyezésekor
- Hogyan lehet instrumentálni a Microsoft Agent Frameworkkel készített ügynököket

A cél az, hogy felvértezzük Önt azzal a tudással, amellyel „fekete dobozként” működő ügynökeit átlátható, kezelhető és megbízható rendszerekké alakíthatja.

_**Megjegyzés:** Fontos, hogy biztonságos és megbízható MI-ügynököket helyezzen üzembe. Tekintse meg a [Megbízható MI-ügynökök építése](../06-building-trustworthy-agents/README.md) című leckét is._

## Nyomkövetések és szakaszok

Az olyan megfigyelhetőségi eszközök, mint a [Langfuse](https://langfuse.com/) vagy a [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry), általában nyomkövetésekként és szakaszokként jelenítik meg az ügynökök futásait.

- A **nyomkövetés** egy teljes ügynökfeladatot képvisel az elejétől a végéig (például egy felhasználói lekérdezés kezelését).
- A **szakaszok** a nyomkövetés egyes lépései (például egy nyelvi modell meghívása vagy adatok lekérése).

![Nyomkövetési fa a Langfuse-ban](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Megfigyelhetőség nélkül egy MI-ügynök „fekete doboznak” tűnhet – belső állapota és gondolatmenete átláthatatlan, ezért nehéz diagnosztizálni a problémákat vagy optimalizálni a teljesítményt. Megfigyelhetőséggel az ügynökök „üvegdobozokká” válnak, átláthatóságot biztosítanak, ami elengedhetetlen a bizalom kiépítéséhez és a rendeltetésszerű működésük biztosításához. 

## Miért fontos a megfigyelhetőség éles környezetben?

Az MI-ügynökök éles környezetbe történő átállítása új kihívásokat és követelményeket hoz magával. A megfigyelhetőség már nem csupán „jó, ha van” képesség, hanem kritikus fontosságú:

*   **Hibakeresés és a kiváltó okok elemzése**: Ha egy ügynök hibát jelez vagy váratlan kimenetet ad, a megfigyelhetőségi eszközök biztosítják azokat a nyomkövetéseket, amelyekkel pontosan meghatározható a hiba forrása. Ez különösen fontos az összetett ügynököknél, amelyek több LLM-hívást, eszközökkel való interakciót és feltételes logikát is magukban foglalhatnak.
*   **Késleltetés- és költségkezelés**: Az MI-ügynökök gyakran LLM-ekre és más külső API-kra támaszkodnak, amelyek tokenenként vagy hívásonként számláznak. A megfigyelhetőség lehetővé teszi ezeknek a hívásoknak a pontos követését, így azonosíthatók a túl lassú vagy költséges műveletek. Ez lehetővé teszi a csapatok számára az utasítások optimalizálását, a hatékonyabb modellek kiválasztását vagy a munkafolyamatok újratervezését a működési költségek kezelése és a jó felhasználói élmény biztosítása érdekében.
*   **Bizalom, biztonság és megfelelőség**: Számos alkalmazásban fontos biztosítani, hogy az ügynökök biztonságosan és etikusan viselkedjenek. A megfigyelhetőség naplózza az ügynökök műveleteit és döntéseit. Ezzel felismerhetők és mérsékelhetők az olyan problémák, mint az utasításinjektálás, a káros tartalom előállítása vagy a személyazonosításra alkalmas adatok (PII) nem megfelelő kezelése. Például áttekintheti a nyomkövetéseket, hogy megértse, miért adott az ügynök egy bizonyos választ, vagy miért használt egy adott eszközt.
*   **Folyamatos fejlesztési ciklusok**: A megfigyelhetőségi adatok jelentik az iteratív fejlesztési folyamat alapját. Az ügynökök valós környezetben nyújtott teljesítményének monitorozásával a csapatok azonosíthatják a fejlesztendő területeket, adatokat gyűjthetnek a modellek finomhangolásához, és ellenőrizhetik a változtatások hatását. Ez egy visszacsatolási ciklust hoz létre, amelyben az online kiértékelésből származó éles környezeti tapasztalatok segítik az offline kísérletezést és finomítást, így az ügynökök teljesítménye fokozatosan javul.

## Követendő főbb mérőszámok

Az ügynökök viselkedésének monitorozásához és megértéséhez számos mérőszámot és jelzést kell követni. Bár a konkrét mérőszámok az ügynök rendeltetésétől függően változhatnak, néhány közülük minden esetben fontos.

Íme néhány a megfigyelhetőségi eszközök által leggyakrabban monitorozott mérőszámok közül:

**Késleltetés:** Milyen gyorsan válaszol az ügynök? A hosszú várakozási idők rontják a felhasználói élményt. Az ügynökfutások nyomkövetésével mérje a feladatok és az egyes lépések késleltetését. Például ha az ügynöknek 20 másodpercre van szüksége az összes modellhíváshoz, gyorsabb modellel vagy a modellhívások párhuzamos futtatásával felgyorsítható.

**Költségek:** Mennyibe kerül egy ügynökfutás? Az MI-ügynökök tokenenként számlázott LLM-hívásokra vagy külső API-kra támaszkodnak. A gyakori eszközhasználat vagy a többszöri utasítás gyorsan növelheti a költségeket. Például ha egy ügynök ötször hív meg egy LLM-et a minőség csekély javulása érdekében, fel kell mérnie, hogy indokolt-e a költség, vagy csökkentheti-e a hívások számát, illetve használhat-e olcsóbb modellt. A valós idejű monitorozás a váratlan kiugrások (például túl sok API-hívást okozó hibák) felismerésében is segíthet.

**Kéréshibák:** Hány kérést nem tudott teljesíteni az ügynök? Ide tartozhatnak az API-hibák és a sikertelen eszközhívások. Ha azt szeretné, hogy az ügynök éles környezetben ellenállóbb legyen ezekkel szemben, tartalék megoldásokat vagy újrapróbálkozásokat állíthat be. Például ha az A LLM-szolgáltató leáll, tartalékként átválthat a B LLM-szolgáltatóra.

**Felhasználói visszajelzés:** A közvetlen felhasználói értékelések értékes betekintést nyújtanak. Ide tartozhatnak a kifejezett értékelések (👍tetszik/👎nem tetszik, ⭐1–5 csillag) vagy a szöveges megjegyzések. A következetesen negatív visszajelzésekre érdemes odafigyelni, mivel ezek azt jelzik, hogy az ügynök nem a várt módon működik. 

**Implicit felhasználói visszajelzés:** A felhasználói viselkedés közvetett visszajelzést ad akkor is, ha nincs kifejezett értékelés. Ide tartozhat a kérdés azonnali átfogalmazása, a lekérdezések ismételt elküldése vagy az újrapróbálkozás gombra kattintás. Például ha azt látja, hogy a felhasználók ismételten ugyanazt a kérdést teszik fel, az azt jelzi, hogy az ügynök nem a várt módon működik.

**Pontosság:** Milyen gyakran állít elő az ügynök helyes vagy kívánatos kimeneteket? A pontosság meghatározása eltérő lehet (például a problémamegoldás helyessége, az információ-visszakeresés pontossága vagy a felhasználói elégedettség). Első lépésként határozza meg, mit jelent az ügynök sikere. A pontosság automatizált ellenőrzésekkel, kiértékelési pontszámokkal vagy a feladatok teljesítését jelölő címkékkel követhető. Például a nyomkövetések „sikeres” vagy „sikertelen” címkével való ellátásával. 

**Automatizált kiértékelési mérőszámok:** Automatizált kiértékeléseket is beállíthat. Például egy LLM-mel pontozhatja az ügynök kimenetét aszerint, hogy hasznos-e, pontos-e, és így tovább. Emellett számos nyílt forráskódú könyvtár segít az ügynök különböző szempontjainak pontozásában. Például a [RAGAS](https://docs.ragas.io/) RAG-ügynökökhöz vagy az [LLM Guard](https://github.com/protectai/llm-guard) a káros nyelvezet vagy az utasításinjektálás felismeréséhez. 

A gyakorlatban ezeknek a mérőszámoknak a kombinációja nyújtja a legátfogóbb képet az MI-ügynök állapotáról. Ebben a fejezetben található [példajegyzetfüzetben](./code_samples/10-expense_claim-demo.ipynb) megmutatjuk, hogyan néznek ki ezek a mérőszámok valós példákon, előtte azonban megtanuljuk, hogyan épül fel egy tipikus kiértékelési munkafolyamat.

## Az ügynök instrumentálása

A nyomkövetési adatok gyűjtéséhez instrumentálnia kell a kódot. Az ügynökkód instrumentálásának célja olyan nyomkövetések és mérőszámok kibocsátása, amelyeket egy megfigyelhetőségi platform képes rögzíteni, feldolgozni és megjeleníteni.

**OpenTelemetry (OTel):** Az [OpenTelemetry](https://opentelemetry.io/) az LLM-ek megfigyelhetőségének iparági szabványává vált. API-k, SDK-k és eszközök készletét biztosítja a telemetriai adatok létrehozásához, gyűjtéséhez és exportálásához. 

Számos instrumentációs könyvtár burkolja a meglévő ügynökkeretrendszereket, és megkönnyíti az OpenTelemetry-szakaszok megfigyelhetőségi eszközbe történő exportálását. A Microsoft Agent Framework natív módon integrálódik az OpenTelemetryvel. Az alábbi példa bemutatja egy MAF-ügynök instrumentálását:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

A fejezetben található [példajegyzetfüzet](./code_samples/10-expense_claim-demo.ipynb) bemutatja, hogyan instrumentálhatja MAF-ügynökét.

**Szakaszok manuális létrehozása:** Bár az instrumentációs könyvtárak jó kiindulási alapot biztosítanak, gyakran szükség van részletesebb vagy egyedi információkra. Egyedi alkalmazáslogika hozzáadásához manuálisan is létrehozhat szakaszokat. Ennél is fontosabb, hogy ezek egyedi attribútumokkal (más néven címkékkel vagy metaadatokkal) egészíthetik ki az automatikusan vagy manuálisan létrehozott szakaszokat. Ezek az attribútumok tartalmazhatnak az üzletmenetre jellemző adatokat, köztes számításokat vagy bármilyen, hibakereséshez vagy elemzéshez hasznos kontextust, például `user_id`, `session_id` vagy `model_version`.

Példa nyomkövetések és szakaszok manuális létrehozására a [Langfuse Python SDK-val](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Ügynökök kiértékelése

A megfigyelhetőség mérőszámokat biztosít, a kiértékelés pedig ezen adatok elemzésének (és tesztek végrehajtásának) folyamata, amelynek célja annak megállapítása, hogy milyen jól teljesít az MI-ügynök, és hogyan javítható. Más szóval: ha már rendelkezik ezekkel a nyomkövetésekkel és mérőszámokkal, hogyan használhatja őket az ügynök megítélésére és döntések meghozatalára? 

A rendszeres kiértékelés azért fontos, mert az MI-ügynökök gyakran nem determinisztikusak, és változhatnak (frissítések vagy a modell viselkedésének eltolódása miatt) – kiértékelés nélkül nem tudná, hogy az „intelligens ügynöke” valóban jól végzi-e a dolgát, vagy romlott a teljesítménye.

Az MI-ügynökök kiértékelésének két kategóriája van: **online kiértékelés** és **offline kiértékelés**. Mindkettő értékes, és kiegészítik egymást. Általában az offline kiértékeléssel kezdünk, mivel ez a minimálisan szükséges lépés bármely ügynök üzembe helyezése előtt.

### Offline kiértékelés

![Adatkészletelemek a Langfuse-ban](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Ennek során az ügynököt ellenőrzött környezetben értékeljük ki, jellemzően teszt-adatkészletekkel, nem pedig valódi felhasználói lekérdezésekkel. Gondosan összeállított adatkészleteket használ, amelyekben ismert a várt kimenet vagy a helyes viselkedés, majd ezeken futtatja az ügynököt. 

Például, ha egy matematikai szöveges feladatokat megoldó ügynököt épített, összeállíthat egy 100 ismert megoldású feladatból álló [teszt-adatkészletet](https://huggingface.co/datasets/openai/gsm8k). Az offline kiértékelést gyakran a fejlesztés során végzik (és a CI/CD-folyamatok része is lehet), a fejlesztések ellenőrzésére vagy a visszaesések megelőzésére. Előnye, hogy **megismételhető, és egyértelmű pontossági mérőszámokat kaphat, mivel rendelkezésre áll a tényleges helyes eredmény**. Emellett szimulálhat felhasználói lekérdezéseket, és összevetheti az ügynök válaszait az ideális válaszokkal, vagy használhatja a fent leírt automatizált mérőszámokat. 

Az offline kiértékelés legfőbb kihívása annak biztosítása, hogy a teszt-adatkészlet átfogó legyen és releváns maradjon – előfordulhat, hogy az ügynök jól teljesít egy rögzített tesztkészleten, de az éles környezetben egészen más lekérdezésekkel találkozik. Ezért frissítse a tesztkészleteket olyan új peremesetekkel és példákkal, amelyek a valós helyzeteket tükrözik​. Hasznos lehet a kisebb „gyors ellenőrző” esetek és a nagyobb kiértékelési készletek kombinációja: a kis készletek gyors ellenőrzésekre, a nagyobbak pedig átfogóbb teljesítménymérőszámokhoz használhatók​.

### Online kiértékelés 

![A megfigyelhetőségi mérőszámok áttekintése](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Ez az ügynök éles, valós környezetben, vagyis a tényleges éles használat során történő kiértékelését jelenti. Az online kiértékelés a valós felhasználói interakciók során nyújtott teljesítmény monitorozását és az eredmények folyamatos elemzését foglalja magában. 

Például követheti az éles forgalom sikerességi arányát, a felhasználói elégedettségi pontszámokat vagy más mérőszámokat. Az online kiértékelés előnye, hogy **olyan dolgokat is feltár, amelyekre laboratóriumi környezetben nem feltétlenül számít** – megfigyelheti a modell időbeli eltolódását (ha az ügynök hatékonysága romlik a bemeneti minták változásával), és észreveheti azokat a váratlan lekérdezéseket vagy helyzeteket, amelyek nem szerepeltek a tesztadatokban​. Valós képet ad arról, hogyan viselkedik az ügynök a gyakorlatban. 

Az online kiértékelés gyakran magában foglalja az implicit és kifejezett felhasználói visszajelzések gyűjtését, valamint adott esetben árnyékteszteket vagy A/B-teszteket is (amelyek során az ügynök új verziója párhuzamosan fut, hogy összehasonlítható legyen a régivel). Kihívást jelenthet azonban megbízható címkéket vagy pontszámokat szerezni az éles interakciókhoz – előfordulhat, hogy a felhasználói visszajelzésekre vagy későbbi mérőszámokra kell támaszkodnia (például arra, hogy a felhasználó rákattintott-e az eredményre). 

### A két megközelítés kombinálása

Az online és az offline kiértékelés nem zárja ki egymást, hanem nagymértékben kiegészítik egymást. Az online monitorozásból származó betekintések (például az új típusú felhasználói lekérdezések, amelyekkel az ügynök rosszul boldogul) felhasználhatók az offline teszt-adatkészletek bővítésére és javítására. Ezzel szemben az offline teszteken jól teljesítő ügynököket nagyobb biztonsággal lehet üzembe helyezni, majd online monitorozni. 

Valójában sok csapat egy ciklust alkalmaz: 

_offline kiértékelés -> üzembe helyezés -> online monitorozás -> új hibás esetek gyűjtése -> hozzáadás az offline adatkészlethez -> az ügynök finomítása -> ismétlés_.

## Gyakori problémák

Az MI-ügynökök éles környezetben történő üzembe helyezésekor különféle kihívásokkal találkozhat. Íme néhány gyakori probléma és lehetséges megoldásuk:

| **Probléma**    | **Lehetséges megoldás**   |
| ------------- | ------------------ |
| Az MI-ügynök nem következetesen hajtja végre a feladatokat | - Finomítsa az MI-ügynöknek adott utasítást; fogalmazza meg egyértelműen a célokat.<br>- Határozza meg, hogy segíthet-e a feladatok alfeladatokra bontása és több ügynök általi kezelése. |
| Az MI-ügynök folyamatos ciklusokba kerül  | - Határozzon meg egyértelmű leállítási feltételeket, hogy az ügynök tudja, mikor kell befejeznie a folyamatot.<br>- A következtetést és tervezést igénylő összetett feladatokhoz használjon nagyobb, következtetési feladatokra specializált modellt. |
| Az MI-ügynök eszközhívásai nem működnek megfelelően   | - Tesztelje és ellenőrizze az eszköz kimenetét az ügynökrendszeren kívül.<br>- Finomítsa az eszközök meghatározott paramétereit, utasításait és elnevezését.  |
| A többügynökös rendszer teljesítménye nem következetes | - Finomítsa az egyes ügynököknek adott utasításokat, hogy azok konkrétak legyenek, és egyértelműen különbözzenek egymástól.<br>- Építsen hierarchikus rendszert egy „útválasztó” vagy vezérlő ügynökkel, amely meghatározza, melyik ügynök a megfelelő. |

E problémák közül sok hatékonyabban azonosítható, ha rendelkezésre áll a megfigyelhetőség. A korábban tárgyalt nyomkövetések és mérőszámok segítenek pontosan meghatározni, hol merülnek fel problémák az ügynök munkafolyamatában, így sokkal hatékonyabbá válik a hibakeresés és az optimalizálás.

## Költségkezelés

Íme néhány stratégia az MI-ügynökök éles környezetben történő üzembe helyezési költségeinek kezelésére:

**Kisebb modellek használata:** A kis nyelvi modellek (SLM-ek) bizonyos ágensalapú felhasználási esetekben jól teljesíthetnek, és jelentősen csökkenthetik a költségeket. Ahogy korábban említettük, egy értékelőrendszer kialakítása, amellyel meghatározhatjuk és összehasonlíthatjuk a nagyobb modellekhez viszonyított teljesítményt, a legjobb módja annak, hogy megértsük, mennyire fog jól teljesíteni egy SLM az adott felhasználási esetben. Fontold meg az SLM-ek használatát egyszerűbb feladatokhoz, például szándékosztályozáshoz vagy paraméterkinyeréshez, míg a nagyobb modelleket tartsd fenn az összetett következtetési feladatokhoz.

**Routermodell használata:** Hasonló stratégia a különböző méretű és típusú modellek használata. Egy LLM/SLM vagy szerver nélküli függvény segítségével a kéréseket összetettségük alapján a legmegfelelőbb modellekhez irányíthatod. Ez a költségek csökkentésében is segít, miközben biztosítja a megfelelő feladatok megfelelő teljesítményét. Például irányítsd az egyszerű lekérdezéseket kisebb, gyorsabb modellekhez, és csak az összetett következtetési feladatokhoz használj költséges, nagy modelleket.

**Válaszok gyorsítótárazása:** A gyakori kérések és feladatok azonosítása, valamint a válaszok megadása még azelőtt, hogy azok végighaladnának az ágensalapú rendszeren, jó módszer a hasonló kérések számának csökkentésére. Akár olyan folyamatot is megvalósíthatsz, amely egyszerűbb AI-modellekkel azonosítja, mennyire hasonlít egy kérés a gyorsítótárazott kérésekhez. Ez a stratégia jelentősen csökkentheti a költségeket a gyakran ismételt kérdések vagy a gyakori munkafolyamatok esetében.

## Nézzük meg, hogyan működik ez a gyakorlatban

A [Foundry-értékelő jegyzetfüzet](./code_samples/10-python-agent-framework.ipynb) futtatásához végezd el a [kurzus beállítását](../00-course-setup/README.md#verify-your-setup). Az értékelője ugyanazt a modelltelepítést használja, és nem igényel külső telemetriai szolgáltatást.

A [szakasz példajegyzetfüzetében](./code_samples/10-expense_claim-demo.ipynb) példákat látunk arra, hogyan használhatunk megfigyelhetőségi eszközöket az ágensünk felügyeletére és értékelésére.


### További kérdéseid vannak az éles környezetben működő AI-ágensekről?

Csatlakozz a [Microsoft Foundry Discordhoz](https://discord.com/invite/ATgtXmAS5D), ismerkedj meg más tanulókkal, vegyél részt fogadóórákon, és kérdéseidre választ kaphatsz az AI-ágensekről.

## Előző lecke

[Metakogníciós tervezési minta](../09-metacognition/README.md)

## Következő lecke

[Ágensprotokollok](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->