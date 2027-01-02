# Memória AI-ügynökök számára 
[![Ügynökmemória](../../../translated_images/hu/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Az AI-ügynökök létrehozásának egyedi előnyeiről beszélve általában két dolgot emelnek ki: az eszközök feladatvégzésre való használatának képességét, valamint a folyamatos fejlődés képességét. A memória alapvető fontosságú olyan önfejlesztő ügynökök létrehozásához, amelyek jobb felhasználói élményt nyújthatnak.

Ebben a leckében megvizsgáljuk, mi a memória szerepe az AI-ügynökök esetében, hogyan kezelhetjük, és hogyan használhatjuk alkalmazásaink előnyére.

## Bevezetés

A lecke témái:

• **Az AI-ügynökök memóriájának megértése**: Mi a memória, és miért nélkülözhetetlen az ügynökök számára.

• **A memória megvalósítása és tárolása**: Gyakorlati módszerek memóriafunkciók hozzáadására AI-ügynökeidhez, különös tekintettel a rövid és hosszú távú memóriára.

• **Önfejlesztő AI-ügynökök létrehozása**: Hogyan teszi lehetővé a memória, hogy az ügynökök tanuljanak a korábbi interakciókból, és idővel fejlődjenek.

## Elérhető megvalósítások

Ez a lecke két átfogó jegyzetfüzet-oktatóanyagot tartalmaz:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Mem0 és Azure AI Search használatával valósítja meg a memóriát a Microsoft Agent Framework keretrendszerben

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Strukturált memóriát valósít meg Cognee segítségével: automatikusan beágyazásokkal alátámasztott tudásgráfot épít, megjeleníti a gráfot, és intelligens információ-visszakeresést végez

## Tanulási célok

A lecke elvégzése után tudni fogod, hogyan:

• **Különböztesd meg az AI-ügynökmemória különböző típusait**, beleértve a munkamemóriát, a rövid és hosszú távú memóriát, valamint az olyan speciális formákat, mint a persona- és epizodikus memória.

• **Valósíts meg és kezelj rövid és hosszú távú memóriát AI-ügynökök számára** a Microsoft Agent Framework használatával, olyan eszközökre támaszkodva, mint a Mem0, a Cognee és a Whiteboard memória, valamint az Azure AI Search integrálásával.

• **Értsd meg az önfejlesztő AI-ügynökök alapelveit** és azt, hogy a robusztus memóriakezelő rendszerek miként járulnak hozzá a folyamatos tanuláshoz és alkalmazkodáshoz.

## Az AI-ügynökök memóriájának megértése

Alapvetően **az AI-ügynökök memóriája azokra a mechanizmusokra utal, amelyek lehetővé teszik számukra az információk megőrzését és felidézését**. Ez az információ lehet egy beszélgetés konkrét részlete, felhasználói preferencia, korábbi művelet vagy akár megtanult minta.

Memória nélkül az AI-alkalmazások gyakran állapotmentesek, vagyis minden interakció elölről indul. Ez ismétlődő és frusztráló felhasználói élményhez vezet, amelyben az ügynök „elfelejti” a korábbi kontextust vagy preferenciákat.

### Miért fontos a memória?

az ügynök intelligenciája szorosan összefügg azzal, hogy képes-e felidézni és felhasználni a korábbi információkat. A memória lehetővé teszi, hogy az ügynökök:

• **Önreflektívek legyenek**: Tanuljanak a korábbi műveletekből és azok eredményeiből.

• **Interaktívak legyenek**: Fenntartsák a kontextust egy folyamatban lévő beszélgetés során.

• **Proaktívak és reaktívak legyenek**: Előre lássák az igényeket, vagy a korábbi adatok alapján megfelelően reagáljanak.

• **Önállóak legyenek**: A tárolt tudás felhasználásával önállóbban működjenek.

A memória megvalósításának célja, hogy az ügynökök **megbízhatóbbak és rátermettebbek legyenek**.

### A memória típusai

#### Munkamemória

Gondolj rá úgy, mint egy piszkozatlapra, amelyet az ügynök egyetlen folyamatban lévő feladat vagy gondolatmenet során használ. A következő lépés kiszámításához szükséges közvetlen információkat tartalmazza.

Az AI-ügynökök munkamemóriája gyakran a beszélgetés legfontosabb információit rögzíti, akkor is, ha a teljes csevegési előzmény hosszú vagy csonkolt. A követelményekhez, javaslatokhoz, döntésekhez és műveletekhez hasonló lényeges elemek kiemelésére összpontosít.

**Példa a munkamemóriára**

Egy utazásfoglaló ügynök munkamemóriája rögzítheti a felhasználó aktuális kérését, például: „Szeretnék egy párizsi utazást lefoglalni.” Ez a konkrét igény az ügynök közvetlen kontextusában marad, és irányítja az aktuális interakciót.

#### Rövid távú memória

Ez a memóriatípus egyetlen beszélgetés vagy munkamenet idejére őrzi meg az információkat. Ez az aktuális csevegés kontextusa, amely lehetővé teszi az ügynök számára, hogy visszautaljon a párbeszéd korábbi fordulóira.

A [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) Python SDK-példáiban ez a következőnek felel meg: `AgentSession`, amelyet a `agent.create_session()`hoz létre. A munkamenet a keretrendszer beépített rövid távú memóriája: megőrzi a beszélgetés kontextusát, amíg ugyanazt a munkamenetet újra felhasználják, de ez a kontextus nem marad meg a munkamenet befejezésekor vagy az alkalmazás újraindításakor. A munkamenetek között is megőrzendő tényekhez és preferenciákhoz használj hosszú távú memóriát, jellemzően adatbázis, vektorindex vagy más állandó tároló segítségével.

**Példa a rövid távú memóriára**

Ha egy felhasználó megkérdezi: „Mennyibe kerülne egy repülőjegy Párizsba?”, majd hozzáteszi: „És mennyibe kerülne ott a szállás?”, a rövid távú memória biztosítja, hogy az ügynök tudja: az „ott” Párizsra utal az adott beszélgetésben.

#### Hosszú távú memória

Ez az információ több beszélgetésen vagy munkameneten keresztül is megmarad. Lehetővé teszi, hogy az ügynökök hosszabb időn át emlékezzenek a felhasználói preferenciákra, korábbi interakciókra vagy általános tudásra. Ez fontos a személyre szabáshoz.

**Példa a hosszú távú memóriára**

A hosszú távú memória eltárolhatja, hogy „Ben szeret síelni és szabadtéri tevékenységeket végezni, kedveli a hegyekre néző helyen elfogyasztott kávét, és egy korábbi sérülés miatt el szeretné kerülni a nehéz sípályákat”. Ez a korábbi interakciókból megtanult információ befolyásolja a jövőbeli utazástervezési javaslatokat, így azok személyre szabottabbak lesznek.

#### Persona-memória

Ez a speciális memóriatípus segít az ügynöknek következetes „személyiséget” vagy „personát” kialakítani. Lehetővé teszi, hogy az ügynök megjegyezze az önmagára vagy a neki szánt szerepre vonatkozó részleteket, így gördülékenyebbé és célirányosabbá válnak az interakciók.

**Példa a persona-memóriára**
Ha az utazási ügynököt „szakértő síutazás-tervezőnek” szánják, a persona-memória megerősítheti ezt a szerepet, és szakértői hangnemhez, valamint tudáshoz igazíthatja a válaszait.

#### Munkafolyamat//epizodikus memória

Ez a memória rögzíti az ügynök által egy összetett feladat során végrehajtott lépések sorozatát, beleértve a sikereket és a kudarcokat. Olyan, mintha konkrét „epizódokra”, vagyis korábbi tapasztalatokra emlékeznénk, hogy tanulhassunk belőlük.

**Példa az epizodikus memóriára**

Ha az ügynök megpróbált lefoglalni egy adott járatot, de az elérhetetlenség miatt nem járt sikerrel, az epizodikus memória rögzítheti ezt a kudarcot. Így az ügynök a következő próbálkozáskor alternatív járatokat kereshet, vagy tájékozottabban tájékoztathatja a felhasználót a problémáról.

#### Entitásmemória

Ez a beszélgetésekből konkrét entitások (– például személyek, helyek vagy dolgok –) és események kinyerését és megjegyzését jelenti. Segítségével az ügynök strukturáltan értelmezheti a megbeszélt fontos elemeket.

**Példa az entitásmemóriára**

Egy korábbi utazásról szóló beszélgetésből az ügynök kinyerheti a „Párizs”, az „Eiffel-torony” és a „vacsora a Le Chat Noir étteremben” elemeket mint entitásokat. Egy későbbi interakcióban felidézheti a „Le Chat Noir” nevét, és felajánlhatja, hogy új foglalást készít oda.

#### Strukturált RAG (Visszakereséssel bővített generálás)

Bár a RAG egy tágabb technika, a „strukturált RAG” hatékony memóriatechnológiaként emelkedik ki. Különféle forrásokból sűrű, strukturált információt nyer ki, például (beszélgetésekből, e-mailekből és képekből,) majd az információt a válaszok pontosságának, teljességének és sebességének javítására használja. A kizárólag szemantikai hasonlóságra támaszkodó klasszikus RAG-gel ellentétben a strukturált RAG az információ belső szerkezetével dolgozik.

**Példa a strukturált RAG-re**

A kulcsszavak egyszerű egyeztetése helyett a strukturált RAG kinyerheti a repülőút adatait: (az úti célt, a dátumot, az időpontot és a légitársaságot) egy e-mailből, majd strukturált módon tárolhatja őket. Így olyan pontos kérdések tehetők fel, mint például: „Melyik járatot foglaltam kedden Párizsba?”

## A memória megvalósítása és tárolása

Az AI-ügynökök memóriájának megvalósítása szisztematikus folyamatot igényel, amely magában foglalja a **memóriakezelést,**, vagyis az információ létrehozását, tárolását, visszakeresését, integrálását, frissítését, sőt akár az „elfelejtését” (vagy törlését is) . A visszakeresés különösen fontos eleme ennek a folyamatnak.

### Speciális memóriakezelő eszközök

#### Mem0

Az ügynökmemória tárolásának és kezelésének egyik módja a speciális eszközök, például a Mem0 használata. A Mem0 állandó memóriarétegként működik: lehetővé teszi az ügynökök számára a releváns interakciók felidézését, a felhasználói preferenciák és tényszerű kontextus tárolását, valamint a sikerekből és kudarcokból való tanulást. A cél az, hogy az állapotmentes ügynökök állapottartóvá váljanak.

A működése egy **kétfázisú memóriacsővezetéken alapul: kinyerésen és frissítésen**. Először az ügynök szálához hozzáadott üzenetek a Mem0 szolgáltatáshoz kerülnek, amely egy nagy nyelvi modellt ((LLM-et)) használ a beszélgetési előzmények összefoglalására és az új emlékek kinyerésére. Ezt követően egy LLM által vezérelt frissítési fázis eldönti, hogy ezeket az emlékeket hozzáadja, módosítsa vagy törölje, majd egy hibrid adattárolóban rögzíti őket, amely vektoros, gráf- és kulcs-érték adatbázisokat is tartalmazhat. A rendszer különböző memóriatípusokat is támogat, és gráfmemóriát is használhat az entitások közötti kapcsolatok kezelésére.

#### Cognee

Egy másik hatékony megközelítés a **Cognee**, használata, amely nyílt forráskódú szemantikus memóriát biztosít az AI-ügynökök számára, és a strukturált, illetve strukturálatlan adatokat beágyazásokkal alátámasztott, lekérdezhető tudásgráfokká alakítja. A Cognee **kettős tárolóarchitektúrát** kínál, amely a vektoros hasonlóságkeresést gráfkapcsolatokkal ötvözi. Így az ügynökök nemcsak azt érthetik meg, hogy mely információk hasonlók, hanem azt is, hogyan kapcsolódnak egymáshoz a fogalmak.

Kiemelkedő képessége a **hibrid információ-visszakeresés,** amely ötvözi a vektoros hasonlóságot, a gráfszerkezetet és az LLM-es következtetést – a nyers szövegrészletek keresésétől a gráftudatos kérdés-válaszolásig. A rendszer **folyamatosan alakuló memóriát** tart fenn, amely fejlődik és bővül, miközben egyetlen összekapcsolt gráfként lekérdezhető marad; rövid távú munkamenet-kontextust és hosszú távú, állandó memóriát egyaránt támogat.

A Cognee jegyzetfüzet-oktatóanyaga, ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) bemutatja ennek az egységes memóriarétegnek a felépítését, gyakorlati példákkal a különféle adatforrások betöltésére, a tudásgráf megjelenítésére, valamint az egyes ügynökök igényeihez igazított különböző keresési stratégiák használatára.

### Memória tárolása RAG-gel

Az olyan speciális memóriakezelő eszközök, mint a Mem0 mellett olyan robusztus keresési szolgáltatások is használhatók, mint az **Azure AI Search, a memóriák tárolásának és visszakeresésének háttérrendszereként,**, különösen strukturált RAG esetén.

Így saját adataiddal alapozhatod meg az ügynök válaszait, biztosítva, hogy azok relevánsabbak és pontosabbak legyenek. Az Azure AI Search felhasználóhoz kötött utazási emlékek, termékkatalógusok vagy más, adott szakterületre vonatkozó tudás tárolására is használható.

Az Azure AI Search olyan funkciókat is támogat, mint a **strukturált RAG,**, amely nagy adathalmazokból – például beszélgetési előzményekből, e-mailekből vagy akár képekből – nyeri ki és keresi vissza a sűrű, strukturált információkat. A hagyományos szövegdarabolási és beágyazási megközelítésekhez képest ez „emberfeletti pontosságot és visszakeresési képességet” nyújt.

## Önfejlesztő AI-ügynökök létrehozása

Az önfejlesztő ügynökök egyik gyakori megközelítése egy **"tudásügynök"**. bevezetése. Ez a különálló ügynök figyeli a felhasználó és az elsődleges ügynök közötti fő beszélgetést. Feladatai a következők:

1. **Értékes információk azonosítása**: Annak megállapítása, hogy a beszélgetés bármely része érdemes-e általános tudásként vagy konkrét felhasználói preferenciaként való elmentésre.

2. **Kinyerés és összefoglalás**: A beszélgetésből származó lényeges tanulság vagy preferencia tömör megfogalmazása.

3. **Tárolás tudásbázisban**: A kinyert információ megőrzése – gyakran vektoradatbázisban –, hogy később visszakereshető legyen.

4. **Jövőbeli lekérdezések kiegészítése**: Amikor a felhasználó új lekérdezést indít, a tudásügynök visszakeresi a releváns, tárolt információkat, majd hozzáfűzi azokat a felhasználó promptjához, így fontos kontextust biztosít az elsődleges ügynöknek (a RAG-hez hasonlóan).

### Memóriaoptimalizálás

• **Késleltetés kezelése**: A felhasználói interakciók lelassulásának elkerülése érdekében először egy olcsóbb és gyorsabb modell használható annak gyors ellenőrzésére, hogy érdemes-e eltárolni vagy visszakeresni az információt; az összetettebb kinyerési folyamatot csak akkor kell elindítani,/amikor a visszakeresés szükségessé válik.

• **A tudásbázis karbantartása**: A növekvő tudásbázisban a ritkábban használt információk „hideg tárhelyre” helyezhetők a költségek kezelése érdekében.

## További kérdéseid vannak az ügynökmemóriáról?

Csatlakozz a [Microsoft Foundry Discordhoz](https://discord.com/invite/ATgtXmAS5D) hogy találkozz más tanulókkal, részt vegyél fogadóórákon, és választ kapj az AI-ügynökökkel kapcsolatos kérdéseidre.
## Előző lecke

[Kontextustervezés AI-ügynökök számára](../12-context-engineering/README.md)

## Következő lecke

[A Microsoft Agent Framework felfedezése](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->