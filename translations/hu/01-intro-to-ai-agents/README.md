[![Bevezetés az AI ügynökökbe](../../../translated_images/hu/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kattints a fenti képre a videó megtekintéséhez ehhez az órához)_

# Bevezetés az AI Ügynökökbe és ügynök használati esetekbe

Üdvözlünk az **AI Ügynökök kezdőknek** tanfolyamon! Ez a tanfolyam megadja az alapvető ismereteket — és valódi működő kódot — az AI Ügynökök nulláról történő építéséhez.

Gyere, köszönj be a <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Közösségbe</a> — tele van tanulókkal és AI fejlesztőkkel, akik szívesen válaszolnak a kérdésekre.

Mielőtt belevágnánk az építésbe, győződjünk meg róla, hogy tényleg értjük, mi az az AI Ügynök, és mikor érdemes használni.

---

## Bevezetés

Ez az óra a következőket fedi le:

- Mik azok az AI ügynökök, és milyen különböző típusok léteznek
- Milyen feladatokra a legalkalmasabbak az AI ügynökök
- Az alapvető építőelemek, amelyeket egy ügynöki megoldás tervezésekor használsz

## Tanulási célok

A tanóra végére képes leszel:

- Elmagyarázni, mi az az AI Ügynök és miben különbözik egy hagyományos AI megoldástól
- Tudni, mikor érdemes AI Ügynököt használni (és mikor nem)
- Felvázolni egy alapvető ügynöki megoldás tervét egy valós problémára

---

## AI Ügynökök definiálása és típusai

### Mik azok az AI Ügynökök?

Íme egy egyszerű mód arra, hogyan gondolkodj róluk:

> **Az AI ügynökök olyan rendszerek, amelyek lehetővé teszik a Nagy Nyelvi Modellek (LLM-ek) számára, hogy valójában *cselekedjenek* — eszközöket és tudást adva nekik a világban való tevékenységhez, nemcsak hogy válaszoljanak promptokra.**

Nézzük ezt kicsit részletesebben:

- **Rendszer** — Egy AI Ügynök nem csak egyetlen dolog. Ez egy együttműködő részekből álló gyűjtemény. Minden ügynök magjában három alkotóelemmel rendelkezik:
  - **Környezet** — Az a tér, ahol az ügynök működik. Egy utazási foglalási ügynök esetében ez maga a foglalási platform lenne.
  - **Szenzorok** — Hogyan érzékeli az ügynök környezete aktuális állapotát. Az utazási ügynök ellenőrizheti a szállodai elérhetőséget vagy a repülőjegy árakat.
  - **Aktuátorok** — Hogyan hajt végre cselekvést az ügynök. Az utazási ügynök foglalhat szobát, küldhet megerősítést vagy lemondhat egy foglalást.

![Mik azok az AI Ügynökök?](../../../translated_images/hu/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Nagy Nyelvi Modellek** — Ügynökök már léteztek az LLM-ek előtt is, de az LLM-ek teszik a modern ügynököket igazán erőssé. Megértik a természetes nyelvet, képesek értelmezni a kontextust, és egy homályos felhasználói kérést konkrét cselekvési tervvé alakítanak.

- **Cselekvés végrehajtása** — Ügynök rendszer nélkül egy LLM csak szöveget generál. Egy ügynökrendszerben az LLM valójában *képes végrehajtani* lépéseket — adatbázist keres, API-t hív, üzenetet küld.

- **Eszközökhöz való hozzáférés** — Az, hogy az ügynök milyen eszközöket használhat, attól függ, (1) melyik környezetben fut, és (2) mit adott neki a fejlesztő. Egy utazási ügynök kereshet repülőjáratokat, de nem módosíthat ügyféladatokat — minden azon múlik, hogy mit kötünk össze.

- **Memória + Tudás** — Az ügynökök rendelkezhetnek rövid távú memóriával (aktuális beszélgetés) és hosszú távú memóriával (ügyféladatbázis, korábbi interakciók). Az utazási ügynök "emlékezhet" arra, hogy te inkább ablak melletti ülőhelyet részesítesz előnyben.

---

### Az AI Ügynökök különböző típusai

Nem minden ügynök épül ugyanúgy. Íme a fő típusok egy utazási foglaló ügynök példáján keresztül:

| **Ügynök Típusa** | **Mit csinál** | **Utazási Ügynök Példája** |
|---|---|---|
| **Egyszerű Reflex Ügynökök** | Mereven kódolt szabályokat követnek — nincs memória, nincs tervezés. | Egy panasz emailt lát → továbbítja az ügyfélszolgálatra. Ennyi. |
| **Modell-Alapú Reflex Ügynökök** | Belső modellt tart a világról és frissíti, ahogy változik. | Figyeli az elmúlt repülőjegy árakat és jelzi a hirtelen drága útvonalakat. |
| **Cél-Alapú Ügynökök** | Van egy célja és lépésről lépésre megtalálja annak elérését. | Teljes utazást foglal: repülőjegyek, autó, szálloda – az aktuális helyzetedből indulva a célodig. |
| **Hasznosság-Alapú Ügynökök** | Nem csak *egy* megoldást talál — hanem a *legjobbat* az előnyök és hátrányok mérlegelésével. | Költséget és kényelmet mérlegelve megtalálja az utat, ami leginkább megfelel az igényeidnek. |
| **Tanuló Ügynökök** | Idővel jobbá válik a visszajelzésekből tanulva. | Az utazás utáni kérdőívek alapján módosítja a jövőbeni foglalási ajánlásokat. |
| **Hierarchikus Ügynökök** | Egy magasabb szintű ügynök részt feladatokra bont és al-ügynökökre delegál. | "Utazás lemondása" kérés szétbontódik: járat lemondása, szálloda lemondása, autóbérlés lemondása — mindet egy-egy al-ügynök kezeli. |
| **Több Ügynökös Rendszerek (MAS)** | Több független ügynök dolgozik együtt (vagy versenyez). | Együttműködés: külön ügynökök kezelik a szállodát, járatokat és szórakozást. Verseny: több ügynök verseng a legjobb áron szállodai szobákért. |

A Microsoft platformjai szintén az alapján osztályozzák az ügynököket, hogy ki végzi az összehangolást — azt az logikát, ami eldönti, melyik lépés következik. Ezek a platformválasztások különállnak a fent említett viselkedés-alapú típusoktól: az utazási asszisztensed használhatja a Microsoft vezérlését vagy a saját kódodat. Hasonlítsd össze a lehetőségeket a [Microsoft ügynöktípusok pillantásra a 2. órában](../02-explore-agentic-frameworks/README.md#áttekintés-a-microsoft-ügynöktípusokról).

---

## Mikor érdemes AI Ügynököket használni

Csak azért, mert *lehet* AI Ügynököt használni, nem azt jelenti, hogy mindig *kell* is. Íme azok a helyzetek, amikor az ügynökök igazán jól teljesítenek:

![Mikor érdemes AI Ügynököt használni?](../../../translated_images/hu/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Nyitott végű problémák** — Amikor a megoldás lépései nem programozhatók előre. Szükséged van arra, hogy az LLM dinamikusan találja ki az utat.
- **Többlépcsős folyamatok** — Feladatok, melyek eszközhasználatot igényelnek több lépésen át, nem csak egyetlen lekérdezést vagy generálást.
- **Idővel javulás** — Amikor azt akarod, hogy a rendszer okosodjon a felhasználói visszajelzések vagy környezeti jelek alapján.

Később a tanfolyamon jobban belemegyünk abba, mikor (és mikor *nem*) érdemes AI Ügynököket használni a **Meglátni és Bizalomépítő AI Ügynökök** órában.

---

## Az ügynöki megoldások alapjai

### Ügynök fejlesztés

Az első dolog, amit megteszel egy ügynök építésekor, hogy meghatározod *mit tud csinálni* — az eszközeit, cselekvéseit és viselkedését.

Ebben a tanfolyamban a fő platformunk a **Microsoft Foundry Agent Service**. Ez támogatja:

- Olyan szolgáltatóktól származó modelleket, mint az OpenAI, Mistral és Meta (Llama)
- Licencelt adatokat szolgáltatóktól, például a Tripadvisor-tól
- Szabványosított OpenAPI 3.0 eszközdefiníciókat

### Ügynöki minták

Az LLM-ekkel promptokon keresztül kommunikálsz. Ügynökök esetén nem mindig kézzel készített promptokat használsz — az ügynöknek sok lépésen át kell cselekednie. Erre van az **ügynöki minták** koncepciója. Ezek újrahasznosítható stratégiák az LLM-ek promptolására és összehangolására egy skálázhatóbb, megbízhatóbb módon.

Ez a tanfolyam a leggyakoribb és leghasznosabb ügynöki minták köré épül.

### Ügynöki keretrendszerek

Az ügynöki keretrendszerek kész sablonokat, eszközöket és infrastruktúrát nyújtanak a fejlesztőknek ügynökök építéséhez. Megkönnyítik:

- Eszközök és képességek összekapcsolását
- Az ügynök tevékenységének megfigyelését (és hibakeresést, ha valami nem működik)
- Együttműködést több ügynök között

Ebben a tanfolyamban a **Microsoft Agent Framework (MAF)**-re fókuszálunk a termelésre kész ügynökök építéséhez.

---

## Kódminták

Készen állsz látni működés közben? Itt vannak az óra kódmintái:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Kérdésed van?

Csatlakozz a [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) közösséghez, hogy kapcsolatot teremts más tanulókkal, részt vegyél konzultációkon, és választ kapj AI Ügynök kérdéseidre a közösségtől.


---

## Ügynök gyors tesztelése (opcionális)

Miután megtanultad az ügynökök telepítését a [16. órában](../16-deploying-scalable-agents/README.md), hozzáadhatsz egy gyors telepítés utáni állapotellenőrzést ehhez az órai `TravelAgent`-hoz a kész katalógussal [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Nézd meg a [`tests/README.md`](../tests/README.md) dokumentációját, hogyan futtasd.

---

## Előző óra

[Tanfolyam beállítása](../00-course-setup/README.md)

## Következő óra

[Áttekintés az ügynöki keretrendszerekről](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->