[![Agentic RAG](../../../translated_images/hu/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Kattints a fenti képre a lecke videójának megtekintéséhez)_

# Agentic RAG

Ez a lecke átfogó áttekintést nyújt az Agentic Retrieval-Augmented Generationről (Agentic RAG), egy újonnan megjelenő MI-paradigmáról, amelyben a nagy nyelvi modellek (LLM-ek) önállóan megtervezik a következő lépéseiket, miközben külső forrásokból gyűjtenek információkat. A statikus, előbb visszakereső, majd olvasó mintáktól eltérően az Agentic RAG során a modell ismételten meghívja az LLM-et, eszköz- vagy függvényhívásokkal és strukturált kimenetekkel megszakítva. A rendszer kiértékeli az eredményeket, pontosítja a lekérdezéseket, szükség esetén további eszközöket hív meg, és addig folytatja ezt a ciklust, amíg kielégítő megoldást nem talál.

## Bevezetés

A [Python-jegyzetfüzethez](./code_samples/05-python-agent-framework.ipynb)fejezd be a [Foundry-jegyzetfüzet beállítását](../00-course-setup/README.md#verify-your-setup). A tudásbázisa memóriában van: nincs szükség Azure AI Search-szolgáltatásra, indexre vagy kulcsra.

A lecke témái

- **Az Agentic RAG megértése:**  Ismerd meg az MI újonnan megjelenő paradigmáját, amelyben a nagy nyelvi modellek (LLM-ek) önállóan megtervezik a következő lépéseiket, miközben külső adatforrásokból gyűjtenek információkat.
- **Az iteratív alkotó-ellenőrző megközelítés megértése:** Értsd meg az LLM ismételt meghívásainak ciklusát, amelyet eszköz- vagy függvényhívások és strukturált kimenetek szakítanak meg, a pontosság javítása és a hibás lekérdezések kezelése érdekében.
- **Gyakorlati alkalmazások feltárása:** Azonosítsd azokat a helyzeteket, amelyekben az Agentic RAG kiválóan használható, például a pontosságot elsődlegesnek tekintő környezeteket, az összetett adatbázis-műveleteket és a hosszú munkafolyamatokat.

## Tanulási célok

A lecke elvégzése után tudni fogod, hogyan/értsd meg:

- **Az Agentic RAG megértése:** Ismerd meg az MI újonnan megjelenő paradigmáját, amelyben a nagy nyelvi modellek (LLM-ek) önállóan megtervezik a következő lépéseiket, miközben külső adatforrásokból gyűjtenek információkat.
- **Iteratív alkotó-ellenőrző megközelítés:** Értsd meg az LLM ismételt meghívásainak ciklusát, amelyet eszköz- vagy függvényhívások és strukturált kimenetek szakítanak meg, a pontosság javítása és a hibás lekérdezések kezelése érdekében.
- **Az érvelési folyamat irányítása:** Értsd meg, hogyan képes a rendszer irányítani a saját érvelési folyamatát, és előre meghatározott útvonalak követése nélkül dönteni a problémák megközelítéséről.
- **Munkafolyamat:** Értsd meg, hogyan dönti el önállóan egy ágensalapú modell, hogy piaci trendekről szóló jelentéseket kérjen le, azonosítsa a versenytársak adatait, összevesse a belső értékesítési mutatókat, összefoglalja az eredményeket, majd kiértékelje a stratégiát.
- **Iteratív ciklusok, eszközintegráció és memória:** Ismerd meg, hogyan támaszkodik a rendszer az interakciók ismétlődő mintájára, miközben az egyes lépések között megőrzi az állapotot és a memóriát, így elkerüli az ismétlődő ciklusokat és megalapozott döntéseket hoz.
- **Hibamódok kezelése és önkorrekció:** Ismerd meg a rendszer robusztus önkorrekciós mechanizmusait, beleértve az ismétlést és az új lekérdezéseket, a diagnosztikai eszközök használatát és az emberi felügyelet igénybevételét.
- **Az autonómia korlátai:** Értsd meg az Agentic RAG korlátait, különös tekintettel a szakterület-specifikus autonómiára, az infrastruktúrától való függésre és a korlátozó szabályok betartására.
- **Gyakorlati felhasználási esetek és érték:** Azonosítsd azokat a helyzeteket, amelyekben az Agentic RAG kiválóan használható, például a pontosságot elsődlegesnek tekintő környezeteket, az összetett adatbázis-műveleteket és a hosszú munkafolyamatokat.
- **Irányítás, átláthatóság és bizalom:** Ismerd meg az irányítás és az átláthatóság fontosságát, beleértve a megmagyarázható érvelést, az elfogultság szabályozását és az emberi felügyeletet.

## Mi az Agentic RAG?

Ágensalapú, visszakereséssel kiegészített generálás (Agentic RAG) az MI újonnan megjelenő paradigmája, amelyben a nagy nyelvi modellek (LLM-ek) önállóan megtervezik a következő lépéseiket, miközben külső forrásokból gyűjtenek információkat. A statikus, előbb visszakereső, majd olvasó mintáktól eltérően az Agentic RAG során az LLM ismételt meghívásai eszköz- vagy függvényhívásokkal és strukturált kimenetekkel váltakoznak. A rendszer kiértékeli az eredményeket, pontosítja a lekérdezéseket, szükség esetén további eszközöket hív meg, és addig folytatja ezt a ciklust, amíg kielégítő megoldást nem talál. Ez az iteratív „alkotó-ellenőrző” megközelítés javítja a pontosságot, kezeli a hibás lekérdezéseket, és kiváló minőségű eredményeket biztosít.

A rendszer aktívan irányítja saját érvelési folyamatát: átírja a sikertelen lekérdezéseket, más visszakeresési módszereket választ, és több eszközt – például az Azure AI Search vektoros keresését, SQL-adatbázisokat vagy egyéni API-kat – egyesít a válasz véglegesítése előtt. Az ágensalapú rendszerek megkülönböztető tulajdonsága, hogy képesek irányítani saját érvelési folyamatukat. A hagyományos RAG-megvalósítások előre meghatározott útvonalakra támaszkodnak, az ágensalapú rendszer viszont önállóan határozza meg a lépések sorrendjét a talált információk minősége alapján.

## Az ágensalapú, visszakereséssel kiegészített generálás meghatározása (Agentic RAG)

Ágensalapú, visszakereséssel kiegészített generálás (Agentic RAG) az MI-fejlesztés újonnan megjelenő paradigmája, amelyben az LLM-ek nemcsak külső adatforrásokból gyűjtenek információkat, hanem önállóan megtervezik a következő lépéseiket is. A statikus, előbb visszakereső, majd olvasó mintáktól vagy a gondosan megírt, rögzített prompt-sorozatoktól eltérően az Agentic RAG az LLM ismételt meghívásainak ciklusára épül, amelyet eszköz- vagy függvényhívások és strukturált kimenetek szakítanak meg. A rendszer minden lépésnél kiértékeli az elért eredményeket, eldönti, hogy pontosítsa-e a lekérdezéseket, szükség esetén további eszközöket hív meg, és addig folytatja a ciklust, amíg kielégítő megoldást nem talál.

Ez az iteratív „alkotó-ellenőrző” működési mód a pontosság javítására és a strukturált adatbázisokhoz intézett hibás lekérdezések kezelésére szolgál (például NL2SQL), valamint kiegyensúlyozott, kiváló minőségű eredményeket biztosít. A rendszer nem csupán a gondosan megtervezett promptláncokra támaszkodik, hanem aktívan irányítja saját érvelési folyamatát. Át tudja írni a sikertelen lekérdezéseket, más visszakeresési módszereket választhat, és több eszközt – például az Azure AI Search vektoros keresését, SQL-adatbázisokat vagy egyéni API-kat – egyesíthet a válasz véglegesítése előtt. Így nincs szükség túlzottan összetett vezénylési keretrendszerekre. Ehelyett az „LLM-hívás → eszközhasználat → LLM-hívás → …” viszonylag egyszerű ciklusa kifinomult és jól megalapozott kimeneteket eredményezhet.

![Az Agentic RAG alapvető ciklusa](../../../translated_images/hu/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Az érvelési folyamat irányítása

A rendszert „ágensalapúvá” tevő megkülönböztető tulajdonság az, hogy képes irányítani saját érvelési folyamatát. A hagyományos RAG-megvalósítások gyakran attól függenek, hogy az emberek előre meghatározzák a modell útvonalát: olyan gondolatmenetet írnak elő, amely meghatározza, mit és mikor kell visszakeresni.
Egy valóban ágensalapú rendszer azonban belsőleg dönti el, hogyan közelítse meg a problémát. Nem csupán egy parancsfájlt hajt végre, hanem a talált információk minősége alapján önállóan határozza meg a lépések sorrendjét.
Ha például azt kérik tőle, hogy készítsen termékbevezetési stratégiát, nem támaszkodik kizárólag egy olyan promptra, amely részletesen előírja a teljes kutatási és döntéshozatali munkafolyamatot. Ehelyett az ágensalapú modell önállóan dönt a következőkről:

1. Az aktuális piaci trendekről szóló jelentések lekérése a Bing Web Grounding használatával
2. A releváns versenytársi adatok azonosítása az Azure AI Search használatával.
3.	A korábbi belső értékesítési mutatók összevetése az Azure SQL Database használatával.
4. Az eredmények egységes stratégiává összegzése az Azure OpenAI Service vezénylésével.
5.	A stratégia hiányosságainak vagy ellentmondásainak értékelése, szükség esetén újabb visszakeresési kör indításával.
Mindezekről a lépésekről – a lekérdezések pontosításáról, a források kiválasztásáról és az ismétlésről, amíg a modell „elégedett” nem lesz a válasszal – a modell dönt, nem egy ember által előre megírt parancsfájl.

## Iteratív ciklusok, eszközintegráció és memória

![Eszközintegrációs architektúra](../../../translated_images/hu/tool-integration.0f569710b5c17c10.webp)

Az ágensalapú rendszer az interakciók ismétlődő mintájára támaszkodik:

- **Kezdeti hívás:** A felhasználó célját (vagyis a felhasználói promptot) megkapja az LLM.
- **Eszköz meghívása:** Ha a modell hiányzó információt vagy kétértelmű utasításokat észlel, kiválaszt egy eszközt vagy visszakeresési módszert – például egy vektoradatbázis-lekérdezést (például az Azure AI Search hibrid keresését privát adatokon) vagy egy strukturált SQL-hívást –, hogy további kontextust gyűjtsön.
- **Értékelés és pontosítás:** A visszakapott adatok áttekintése után a modell eldönti, hogy elegendő-e az információ. Ha nem, pontosítja a lekérdezést, másik eszközt próbál ki, vagy módosítja a megközelítését.
- **Ismétlés az elégedettség eléréséig:** A ciklus addig folytatódik, amíg a modell meg nem állapítja, hogy elegendő információval és bizonyítékkal rendelkezik egy végleges, jól megalapozott válasz megadásához.
- **Memória és állapot:** Mivel a rendszer megőrzi az állapotot és a memóriát a lépések között, fel tudja idézni a korábbi próbálkozásokat és azok eredményeit, így elkerüli az ismétlődő ciklusokat, és menet közben megalapozottabb döntéseket hoz.

Idővel ez a fejlődő megértés érzetét kelti, és lehetővé teszi, hogy a modell összetett, több lépésből álló feladatokat oldjon meg anélkül, hogy egy embernek folyamatosan be kellene avatkoznia vagy át kellene alakítania a promptot.

## Hibamódok kezelése és önkorrekció

Az Agentic RAG autonómiájához robusztus önkorrekciós mechanizmusok is tartoznak. Ha a rendszer zsákutcába jut – például irreleváns dokumentumokat talál, vagy hibás lekérdezésekkel szembesül –, képes a következőkre:

- **Újrapróbálkozás és új lekérdezés:** A kis értékű válaszok visszaadása helyett a modell új keresési stratégiákat próbál ki, átírja az adatbázis-lekérdezéseket, vagy más adatkészleteket vizsgál meg.
- **Diagnosztikai eszközök használata:** A rendszer további, az érvelési lépések hibakeresését vagy a visszakeresett adatok helyességének megerősítését szolgáló függvényeket hívhat meg. Az olyan eszközök, mint az Azure AI Tracing, fontosak lesznek a robusztus megfigyelhetőség és monitorozás biztosításához.
- **Visszalépés az emberi felügyelethez:** Nagy kockázatú vagy ismételten sikertelen helyzetekben a modell jelezheti a bizonytalanságát, és emberi útmutatást kérhet. Miután az ember javító visszajelzést ad, a modell a későbbiekben felhasználhatja ezt a tanulságot.

Ez az iteratív és dinamikus megközelítés lehetővé teszi a modell folyamatos fejlődését, így nem egyszeri válaszokat adó rendszer lesz, hanem olyan, amely az adott munkamenet során tanul a hibáiból.

![Önkorrekciós mechanizmus](../../../translated_images/hu/self-correction.da87f3783b7f174b.webp)

## Az autonómia korlátai

A feladaton belüli autonómiája ellenére az Agentic RAG nem azonos a mesterséges általános intelligenciával. „Ágensalapú” képességeit az emberi fejlesztők által biztosított eszközök, adatforrások és szabályzatok korlátozzák. Nem hozhat létre saját eszközöket, és nem lépheti át a meghatározott szakterületi határokat. Ehelyett a rendelkezésre álló erőforrások dinamikus összehangolásában jeleskedik.
A fejlettebb MI-formáktól többek között a következők különböztetik meg:

1. **Szakterület-specifikus autonómia:** Az Agentic RAG-rendszerek célja, hogy ismert szakterületen belül elérjék a felhasználó által meghatározott célokat; az eredmény javítása érdekében például átírják a lekérdezéseket vagy eszközöket választanak.
2. **Infrastruktúrafüggőség:** A rendszer képességei a fejlesztők által integrált eszközöktől és adatoktól függenek. Emberi beavatkozás nélkül nem lépheti túl ezeket a határokat.
3. **A korlátozó szabályok betartása:** Az etikai irányelvek, a megfelelőségi szabályok és az üzleti szabályzatok továbbra is nagyon fontosak. Az ágens mozgásterét mindig korlátozzák a biztonsági intézkedések és a felügyeleti mechanizmusok (remélhetőleg?)

## Gyakorlati felhasználási esetek és érték

Az Agentic RAG jól használható olyan helyzetekben, amelyek iteratív pontosítást és precizitást igényelnek:

1. **A pontosságot előtérbe helyező környezetek:** Megfelelőségi ellenőrzés, szabályozási elemzés vagy jogi kutatás esetén az ágensalapú modell ismételten ellenőrizheti a tényeket, több forrást is felhasználhat, és átírhatja a lekérdezéseket, amíg alaposan ellenőrzött választ nem ad.
2. **Összetett adatbázis-műveletek:** Strukturált adatok kezelésekor, amikor a lekérdezések gyakran sikertelenek lehetnek vagy módosításra szorulhatnak, a rendszer önállóan pontosíthatja őket az Azure SQL vagy a Microsoft Fabric OneLake használatával, így biztosítva, hogy a végső visszakeresés megfeleljen a felhasználó szándékának.
3. **Hosszú munkafolyamatok:** A hosszabb ideig futó munkamenetek az új információk megjelenésével alakulhatnak. Az Agentic RAG folyamatosan beépítheti az új adatokat, és a problématerületről szerzett ismeretei alapján módosíthatja a stratégiáját.

## Irányítás, átláthatóság és bizalom

Ahogy ezek a rendszerek egyre önállóbbá válnak az érvelésben, az irányítás és az átláthatóság kulcsfontosságúvá válik:

- **Megmagyarázható érvelés:** A modell ellenőrzési nyomvonalat biztosíthat az általa végrehajtott lekérdezésekről, az általa felhasznált forrásokról és a következtetéshez vezető érvelési lépésekről. Az olyan eszközök, mint az Azure AI Content Safety és az Azure AI Tracing / valamint a GenAIOps segíthetnek az átláthatóság megőrzésében és a kockázatok mérséklésében.
- **Az elfogultság szabályozása és a kiegyensúlyozott visszakeresés:** A fejlesztők úgy hangolhatják a visszakeresési stratégiákat, hogy kiegyensúlyozott, reprezentatív adatforrásokat vegyenek figyelembe, és rendszeresen ellenőrizhetik a kimeneteket az elfogultság vagy a torz mintázatok feltárására. Az Azure Machine Learninget használó, fejlett adattudományi szervezetek ehhez egyéni modelleket alkalmazhatnak.
- **Emberi felügyelet és megfelelőség:** Érzékeny feladatok esetén továbbra is alapvető fontosságú az emberi felülvizsgálat. Az Agentic RAG nem helyettesíti az emberi ítélőképességet a nagy kockázatú döntéseknél, hanem alaposabban ellenőrzött lehetőségek biztosításával támogatja azt.

Alapvető fontosságú, hogy olyan eszközökkel rendelkezzünk, amelyek egyértelműen dokumentálják a műveleteket. Nélkülük nagyon nehéz lehet egy többlépéses folyamat hibakeresése. Tekintsd meg a Literal AI következő példáját (a Chainlit mögött álló vállalat) egy ágensfuttatásról:

![AgentRunExample](../../../translated_images/hu/AgentRunExample.471a94bc40cbdc0c.webp)

## Összegzés

Az Agentic RAG a mesterséges intelligencia rendszerek összetett, adatigényes feladatkezelésének természetes fejlődési irányát képviseli. Az interakciók ismétlődő mintájának alkalmazásával, az eszközök önálló kiválasztásával és a lekérdezések pontosításával, amíg kiváló minőségű eredményt nem ér el, a rendszer túllép a statikus promptkövetésen, és alkalmazkodóbb, a kontextust figyelembe vevő döntéshozóvá válik. Bár továbbra is az ember által meghatározott infrastruktúra és etikai irányelvek korlátozzák, ezek az ágensalapú képességek gazdagabb, dinamikusabb és végső soron hasznosabb MI-interakciókat tesznek lehetővé a vállalatok és a végfelhasználók számára egyaránt.

### További kérdéseid vannak az Agentic RAG-ról?

Csatlakozz a [Microsoft Foundry Discordhoz](https://discord.com/invite/ATgtXmAS5D) hogy találkozz más tanulókkal, részt vegyél fogadóórákon, és választ kapj az MI-ügynökökkel kapcsolatos kérdéseidre.

## További források

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">A visszakereséssel kiegészített generálás megvalósítása (RAG) az Azure OpenAI Service-szel: Ismerd meg, hogyan használhatod saját adataidat az Azure OpenAI Service-szel. Ez a Microsoft Learn-modul átfogó útmutatót nyújt a RAG megvalósításához</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Értékelés és megfigyelhetőség a Microsoft Foundryban</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Mi az Agentic RAG? | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Teljes körű útmutató az ágensalapú, visszakereséssel kiegészített generáláshoz – Hírek a generatív RAG világából</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentikus RAG: turbózd fel a RAG-edet lekérdezés-újrafogalmazással és önlekérdezéssel! Hugging Face nyílt forráskódú MI-szakácskönyve</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Agentikus rétegek hozzáadása a RAG-hez</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">A tudásasszisztensek jövője: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Agentikus RAG-rendszerek építése</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">A Microsoft Foundry Agent Service használata MI-ügynökeid skálázásához</a>

### Tudományos cikkek

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: iteratív finomítás önvisszajelzéssel</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: nyelvi ügynökök verbális megerősítéses tanulással</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: a nagy nyelvi modellek eszközökkel folytatott interaktív kritikával képesek önkorrekcióra</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentikus, visszakereséssel kiegészített generálás: áttekintés az agentikus RAG-ről</a>

## Az ügynök füsttesztelése (Opcionális)

Miután megtanultad, hogyan telepíts ügynököket a [16. leckében](../16-deploying-scalable-agents/README.md), füsttesztelheted ennek a leckének a `TravelRAGAgent` — annak ellenőrzésére, hogy a válaszai a tudásbázisban maradnak-e megalapozva — a következővel: [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Lásd [`tests/README.md`](../tests/README.md) a futtatás módját.

## Előző lecke

[Eszközhasználati tervezési minta](../04-tool-use/README.md)

## Következő lecke

[Megbízható MI-ügynökök építése](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->