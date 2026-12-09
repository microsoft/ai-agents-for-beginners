[![Agentic RAG](../../../translated_images/hu/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(A lecke videójának megtekintéséhez kattintson a fenti képre)_

# Agentic RAG

Ez a lecke átfogó áttekintést nyújt az Agentic Retrieval-Augmented Generation (Agentic RAG) módszerről: ez egy feltörekvő AI-paradigma, amelyben a nagy nyelvi modellek (LLM-ek) önállóan tervezik meg a következő lépéseiket, miközben külső forrásokból szereznek információkat. A statikus, előbb keresést, majd olvasást alkalmazó mintáktól eltérően az Agentic RAG iteratív LLM-hívásokat foglal magában, amelyeket eszköz- vagy függvényhívások és strukturált kimenetek egészítenek ki. A rendszer kiértékeli az eredményeket, pontosítja a lekérdezéseket, szükség esetén további eszközöket hív meg, majd addig folytatja ezt a ciklust, amíg kielégítő megoldást nem ér el.

## Bevezetés

A [Python-jegyzetfüzethez](./code_samples/05-python-agent-framework.ipynb) végezze el a [Foundry-jegyzetfüzet beállítását](../00-course-setup/README.md#verify-your-setup). A tudásbázisa a memóriában található: nincs szükség Azure AI Search-szolgáltatásra, indexre vagy kulcsra.

Ez a lecke a következő témákat ismerteti:

- **Az Agentic RAG megértése:** Ismerje meg az AI feltörekvő paradigmáját, amelyben a nagy nyelvi modellek (LLM-ek) önállóan tervezik meg a következő lépéseiket, miközben külső adatforrásokból szereznek információkat.
- **Az iteratív készítő-ellenőrző megközelítés megértése:** Ismerje meg az iteratív LLM-hívások ciklusát, amelyet eszköz- vagy függvényhívások és strukturált kimenetek egészítenek ki, és amelynek célja a helyesség javítása és a hibás lekérdezések kezelése.
- **Gyakorlati alkalmazások feltárása:** Ismerje fel azokat a helyzeteket, amelyekben az Agentic RAG kiválóan alkalmazható, például a helyességet előtérbe helyező környezeteket, az összetett adatbázis-műveleteket és a hosszabb munkafolyamatokat.

## Tanulási célok

A lecke elvégzése után tudni fogja, hogyan kell, illetve meg fogja érteni a következőket:

- **Az Agentic RAG megértése:** Ismerje meg az AI feltörekvő paradigmáját, amelyben a nagy nyelvi modellek (LLM-ek) önállóan tervezik meg a következő lépéseiket, miközben külső adatforrásokból szereznek információkat.
- **Iteratív készítő-ellenőrző megközelítés:** Ismerje meg az iteratív LLM-hívások ciklusának fogalmát, amelyet eszköz- vagy függvényhívások és strukturált kimenetek egészítenek ki, és amelynek célja a helyesség javítása és a hibás lekérdezések kezelése.
- **A következtetési folyamat önálló irányítása:** Ismerje meg a rendszer azon képességét, hogy önállóan irányítsa a következtetési folyamatát, és előre meghatározott útvonalak követése nélkül döntsön a problémák megközelítéséről.
- **Munkafolyamat:** Ismerje meg, hogyan dönt egy ügynökalapú modell önállóan a piaci trendekről szóló jelentések lekéréséről, a versenytársakra vonatkozó adatok azonosításáról, a belső értékesítési mutatók összekapcsolásáról, a megállapítások összegzéséről és a stratégia értékeléséről.
- **Iteratív ciklusok, eszközintegráció és memória:** Ismerje meg, hogyan támaszkodik a rendszer ciklikus interakciós mintára, és hogyan őrzi meg a lépések közötti állapotot és memóriát, hogy elkerülje az ismétlődő ciklusokat és megalapozott döntéseket hozzon.
- **Hibamódok kezelése és önkorrekció:** Ismerje meg a rendszer robusztus önkorrekciós mechanizmusait, beleértve az ismétlést és az új lekérdezést, a diagnosztikai eszközök használatát és az emberi felügyeletre való visszatérést.
- **Az autonómia határai:** Ismerje meg az Agentic RAG korlátait, különös tekintettel a tartományspecifikus autonómiára, az infrastruktúrától való függésre és a biztonsági korlátok betartására.
- **Gyakorlati felhasználási esetek és érték:** Ismerje fel azokat a helyzeteket, amelyekben az Agentic RAG kiválóan alkalmazható, például a helyességet előtérbe helyező környezeteket, az összetett adatbázis-műveleteket és a hosszabb munkafolyamatokat.
- **Irányítás, átláthatóság és bizalom:** Ismerje meg az irányítás és az átláthatóság fontosságát, beleértve a magyarázható következtetést, az elfogultság szabályozását és az emberi felügyeletet.

## Mi az Agentic RAG?

Az Agentic Retrieval-Augmented Generation (Agentic RAG) egy feltörekvő AI-paradigma, amelyben a nagy nyelvi modellek (LLM-ek) önállóan tervezik meg a következő lépéseiket, miközben külső forrásokból szereznek információkat. A statikus, előbb keresést, majd olvasást alkalmazó mintáktól eltérően az Agentic RAG iteratív LLM-hívásokat foglal magában, amelyeket eszköz- vagy függvényhívások és strukturált kimenetek egészítenek ki. A rendszer kiértékeli az eredményeket, pontosítja a lekérdezéseket, szükség esetén további eszközöket hív meg, majd addig folytatja ezt a ciklust, amíg kielégítő megoldást nem ér el. Ez az iteratív „készítő-ellenőrző” megközelítés javítja a helyességet, kezeli a hibás lekérdezéseket, és biztosítja a kiváló minőségű eredményeket.

A rendszer aktívan irányítja a következtetési folyamatát: átírja a sikertelen lekérdezéseket, más keresési módszereket választ, és több eszközt is integrál — például az Azure AI Search vektoros keresését, SQL-adatbázisokat vagy egyéni API-kat —, mielőtt véglegesítené a válaszát. Az ügynökalapú rendszerek megkülönböztető jellemzője, hogy képesek önállóan irányítani a következtetési folyamatukat. A hagyományos RAG-megvalósítások előre meghatározott útvonalakat követnek, az ügynökalapú rendszer azonban a megtalált információk minősége alapján önállóan határozza meg a lépések sorrendjét.

## Az Agentic Retrieval-Augmented Generation (Agentic RAG) meghatározása

Az Agentic Retrieval-Augmented Generation (Agentic RAG) az AI-fejlesztés feltörekvő paradigmája, amelyben az LLM-ek nemcsak külső adatforrásokból szereznek információkat, hanem önállóan meg is tervezik a következő lépéseiket. A statikus, előbb keresést, majd olvasást alkalmazó mintáktól és a gondosan megírt prompt-sorozatoktól eltérően az Agentic RAG iteratív LLM-hívások ciklusát foglalja magában, amelyet eszköz- vagy függvényhívások és strukturált kimenetek egészítenek ki. A rendszer minden lépésnél kiértékeli az elért eredményeket, eldönti, hogy pontosítania kell-e a lekérdezéseit, szükség esetén további eszközöket hív meg, majd addig folytatja ezt a ciklust, amíg kielégítő megoldást nem ér el.

Ennek az iteratív „készítő-ellenőrző” működésnek a célja a helyesség javítása, a strukturált adatbázisokhoz intézett hibás lekérdezések (pl. NL2SQL) kezelése, valamint a kiegyensúlyozott, kiváló minőségű eredmények biztosítása. A gondosan megtervezett prompt-láncokra való hagyatkozás helyett a rendszer aktívan irányítja a következtetési folyamatát. Át tudja írni a sikertelen lekérdezéseket, más keresési módszert tud választani, és több eszközt — például az Azure AI Search vektoros keresését, SQL-adatbázisokat vagy egyéni API-kat — is integrálhat, mielőtt véglegesítené a válaszát. Így nincs szükség túlságosan összetett vezénylési keretrendszerekre. Ehelyett az „LLM-hívás → eszközhasználat → LLM-hívás → …” viszonylag egyszerű ciklusa kifinomult és jól megalapozott kimeneteket eredményezhet.

![Az Agentic RAG alapvető ciklusa](../../../translated_images/hu/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## A következtetési folyamat önálló irányítása

A rendszer „ügynökalapú” jellegét meghatározó tulajdonság az, hogy képes önállóan irányítani a következtetési folyamatát. A hagyományos RAG-megvalósítások gyakran attól függenek, hogy az emberek előre meghatározzák a modell útvonalát: olyan gondolatmenetet írnak elő, amely megadja, mit és mikor kell lekérni.
Ha azonban egy rendszer valóban ügynökalapú, belsőleg maga dönti el, hogyan közelítse meg a problémát. Nem csupán egy szkriptet hajt végre, hanem önállóan határozza meg a lépések sorrendjét a megtalált információk minősége alapján.
Ha például egy termékbevezetési stratégia kidolgozására kérik, nem hagyatkozik kizárólag olyan promptra, amely részletesen meghatározza a teljes kutatási és döntéshozatali munkafolyamatot. Ehelyett az ügynökalapú modell önállóan dönti el, hogy:

1. A Bing Web Grounding segítségével lekéri az aktuális piaci trendekről szóló jelentéseket
2. Az Azure AI Search használatával azonosítja a releváns versenytársi adatokat.
3.	Az Azure SQL Database használatával összekapcsolja a korábbi belső értékesítési mutatókat.
4. Az Azure OpenAI Service által vezényelve egységes stratégiává összegzi a megállapításokat.
5.	Hiányosságok és ellentmondások szempontjából értékeli a stratégiát, és szükség esetén újabb adatlekérdezési kört kezdeményez.
Mindezekről a lépésekről — a lekérdezések pontosításáról, a források kiválasztásáról és a válasz „megfelelőnek” ítélt szintig történő finomításáról — a modell dönt, nem pedig előre írja elő őket egy ember.

## Iteratív ciklusok, eszközintegráció és memória

![Eszközintegrációs architektúra](../../../translated_images/hu/tool-integration.0f569710b5c17c10.webp)

Az ügynökalapú rendszer ciklikus interakciós mintára támaszkodik:

- **Kezdeti hívás:** A felhasználó célját (vagyis a felhasználói promptot) megadja az LLM-nek.
- **Eszköz meghívása:** Ha a modell hiányzó információt vagy kétértelmű utasítást észlel, kiválaszt egy eszközt vagy keresési módszert — például egy vektoradatbázis-lekérdezést (pl. Azure AI Search Hybrid keresést privát adatokon) vagy egy strukturált SQL-hívást —, hogy további kontextust gyűjtsön.
- **Értékelés és pontosítás:** A visszakapott adatok áttekintése után a modell eldönti, hogy elegendő-e az információ. Ha nem, pontosítja a lekérdezést, kipróbál egy másik eszközt, vagy módosítja a megközelítését.
- **Ismétlés az elégedettségig:** Ez a ciklus addig folytatódik, amíg a modell úgy nem ítéli meg, hogy elegendő áttekintéssel és bizonyítékkal rendelkezik egy végleges, alaposan megindokolt válasz megadásához.
- **Memória és állapot:** Mivel a rendszer megőrzi az állapotot és a memóriát az egyes lépések között, fel tudja idézni a korábbi próbálkozásokat és azok eredményeit, így elkerüli az ismétlődő ciklusokat, és előrehaladtával megalapozottabb döntéseket hoz.

Idővel ez a folyamatosan fejlődő megértés érzetét kelti, lehetővé téve a modell számára, hogy összetett, több lépésből álló feladatokban navigáljon anélkül, hogy egy embernek folyamatosan be kellene avatkoznia vagy át kellene alakítania a promptot.

## Hibamódok kezelése és önkorrekció

Az Agentic RAG autonómiájához robusztus önkorrekciós mechanizmusok is tartoznak. Ha a rendszer zsákutcába kerül — például irreleváns dokumentumokat talál, vagy hibás lekérdezésekkel szembesül —, képes:

- **Újrapróbálkozni és ismét lekérdezni:** Ahelyett, hogy csekély értékű válaszokat adna, a modell új keresési stratégiákat próbál ki, átírja az adatbázis-lekérdezéseket, vagy alternatív adathalmazokat vizsgál meg.
- **Diagnosztikai eszközöket használni:** A rendszer további, a következtetési lépések hibakeresését vagy a lekért adatok helyességének ellenőrzését segítő függvényeket hívhat meg. Az olyan eszközök, mint az Azure AI Tracing, fontosak lesznek a robusztus megfigyelhetőség és monitorozás biztosításához.
- **Emberi felügyeletre támaszkodni:** Nagy kockázatú vagy ismételten sikertelen esetekben a modell jelezheti a bizonytalanságát, és emberi útmutatást kérhet. Miután az ember javító visszajelzést ad, a modell a későbbiekben felhasználhatja az így szerzett tanulságot.

Ez az iteratív és dinamikus megközelítés lehetővé teszi a modell folyamatos fejlődését, így nem csupán egyszeri választ adó rendszerként működik, hanem az adott munkamenet során elkövetett hibáiból is tanul.

![Önkorrekciós mechanizmus](../../../translated_images/hu/self-correction.da87f3783b7f174b.webp)

## Az autonómia határai

A feladatokon belüli autonómiája ellenére az Agentic RAG nem azonos a mesterséges általános intelligenciával. „Ügynökalapú” képességei az emberi fejlesztők által biztosított eszközökre, adatforrásokra és szabályzatokra korlátozódnak. Nem képes saját eszközöket kitalálni vagy kilépni a meghatározott tartomány határai közül. Ehelyett a rendelkezésére álló erőforrások dinamikus összehangolásában jeleskedik.
A fejlettebb AI-formáktól való legfontosabb különbségei:

1. **Tartományspecifikus autonómia:** Az Agentic RAG-rendszerek arra összpontosítanak, hogy ismert tartományon belül érjék el a felhasználó által meghatározott célokat, és olyan stratégiákat alkalmaznak az eredmények javítására, mint a lekérdezések átírása vagy az eszközök kiválasztása.
2. **Infrastruktúrától való függés:** A rendszer képességei a fejlesztők által integrált eszközöktől és adatoktól függenek. Emberi beavatkozás nélkül nem lépheti túl ezeket a határokat.
3. **A biztonsági korlátok betartása:** Az etikai irányelvek, a megfelelőségi szabályok és az üzleti szabályzatok továbbra is nagyon fontosak. Az ügynök mozgásterét mindig biztonsági intézkedések és felügyeleti mechanizmusok korlátozzák (remélhetőleg?)

## Gyakorlati felhasználási esetek és érték

Az Agentic RAG az iteratív finomítást és a pontosságot igénylő helyzetekben jeleskedik:

1. **A helyességet előtérbe helyező környezetek:** Megfelelőségi ellenőrzéseknél, szabályozási elemzéseknél vagy jogi kutatásnál az ügynökalapú modell ismételten ellenőrizheti a tényeket, több forrást is felhasználhat, és addig írhatja át a lekérdezéseket, amíg alaposan ellenőrzött választ nem ad.
2. **Összetett adatbázis-műveletek:** Strukturált adatok kezelésekor, amikor a lekérdezések gyakran sikertelenek lehetnek, vagy módosításra szorulhatnak, a rendszer önállóan pontosíthatja a lekérdezéseit az Azure SQL vagy a Microsoft Fabric OneLake használatával, biztosítva, hogy a végső adatlekérés megfeleljen a felhasználó szándékának.
3. **Hosszabb munkafolyamatok:** A hosszabb ideig futó munkamenetek az új információk megjelenésével tovább fejlődhetnek. Az Agentic RAG folyamatosan beépítheti az új adatokat, és a problémakörről szerzett ismereteinek bővülésével módosíthatja a stratégiáját.

## Irányítás, átláthatóság és bizalom

Ahogy ezek a rendszerek egyre önállóbbá válnak a következtetésben, az irányítás és az átláthatóság kulcsfontosságúvá válik:

- **Magyarázható következtetés:** A modell ellenőrzési naplót készíthet az általa végrehajtott lekérdezésekről, a felhasznált forrásokról és a következtetéshez vezető lépésekről. Az olyan eszközök, mint az Azure AI Content Safety és az Azure AI Tracing / GenAIOps, segíthetnek az átláthatóság megőrzésében és a kockázatok mérséklésében.
- **Az elfogultság szabályozása és kiegyensúlyozott adatlekérés:** A fejlesztők úgy hangolhatják a keresési stratégiákat, hogy kiegyensúlyozott, reprezentatív adatforrásokat vegyenek figyelembe, és rendszeresen ellenőrizhetik a kimeneteket az elfogultságok vagy torz mintázatok észleléséhez. Ehhez a fejlett adattudományi megoldásokat alkalmazó szervezetek egyéni modelleket használhatnak az Azure Machine Learningben.
- **Emberi felügyelet és megfelelőség:** Érzékeny feladatoknál elengedhetetlen az emberi felülvizsgálat. Az Agentic RAG nem helyettesíti az emberi ítélőképességet a nagy kockázatú döntéseknél — alaposabban ellenőrzött lehetőségeket kínálva egészíti ki azt.

Elengedhetetlen, hogy olyan eszközök álljanak rendelkezésre, amelyek egyértelműen rögzítik a műveleteket. Ezek nélkül nagyon nehéz lehet egy többlépéses folyamat hibakeresése. Az alábbi példa a Literal AI-tól (a Chainlit mögött álló vállalattól) mutat be egy ügynökfuttatást:

![Ügynökfuttatási példa](../../../translated_images/hu/AgentRunExample.471a94bc40cbdc0c.webp)

## Összegzés

Az Agentic RAG természetes fejlődést képvisel abban, ahogyan az AI-rendszerek kezelik az összetett, adatigényes feladatokat. A ciklikus interakciós minta alkalmazásával, az eszközök önálló kiválasztásával és a lekérdezések kiváló minőségű eredmény eléréséig történő finomításával a rendszer túllép a statikus promptkövetésen, és alkalmazkodóbb, kontextustudatosabb döntéshozóvá válik. Bár továbbra is az emberek által meghatározott infrastruktúrák és etikai irányelvek korlátozzák, ezek az ügynökalapú képességek gazdagabb, dinamikusabb és végső soron hasznosabb AI-interakciókat tesznek lehetővé a vállalatok és a végfelhasználók számára egyaránt.

### További kérdései vannak az Agentic RAG-ról?

Csatlakozzon a [Microsoft Foundry Discordhoz](https://discord.com/invite/ATgtXmAS5D), hogy találkozzon más tanulókkal, részt vegyen fogadóórákon, és választ kapjon az AI-ügynökökkel kapcsolatos kérdéseire.

## További források

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">A Retrieval Augmented Generation (RAG) megvalósítása az Azure OpenAI Service használatával: Ismerje meg, hogyan használhatja saját adatait az Azure OpenAI Service-szel. Ez a Microsoft Learn-modul átfogó útmutatást nyújt a RAG megvalósításához</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Értékelés és megfigyelhetőség a Microsoft Foundryban</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Mi az Agentic RAG? | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Teljes útmutató az ügynökalapú Retrieval Augmented Generation módszerhez – Hírek a generation RAG-tól</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentikus RAG: turbózd fel a RAG-et lekérdezés-átfogalmazással és önlekérdezéssel! Hugging Face nyílt forráskódú AI-szakácskönyve</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Agentikus rétegek hozzáadása a RAG-hez</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">A tudásasszisztensek jövője: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Hogyan építsünk agentikus RAG-rendszereket</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">AI-ügynökök skálázása a Microsoft Foundry Agent Service használatával</a>

### Tudományos tanulmányok

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Iteratív finomítás önvisszajelzéssel</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Nyelvi ügynökök verbális megerősítéses tanulással</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: A nagy nyelvi modellek eszközökkel interaktív kritika segítségével képesek önkorrekcióra</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentikus visszakereséssel bővített generálás: áttekintés az agentikus RAG-ről</a>

## Az ügynök gyors tesztelése (nem kötelező)

Miután megtanultad az ügynökök telepítését a [16. leckében](../16-deploying-scalable-agents/README.md), gyorsan tesztelheted ennek a leckének a `TravelRAGAgent` elemét — ellenőrizve, hogy a válaszai továbbra is a tudásbázisra támaszkodnak-e — a [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) segítségével. A futtatás módjáról lásd: [`tests/README.md`](../tests/README.md).

## Előző lecke

[Eszközhasználati tervezési minta](../04-tool-use/README.md)

## Következő lecke

[Megbízható AI-ügynökök építése](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->