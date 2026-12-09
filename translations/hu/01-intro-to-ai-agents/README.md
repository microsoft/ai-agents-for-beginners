[![Bevezetés az AI-ügynökökbe](../../../translated_images/hu/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kattints a fenti képre, és nézd meg a lecke videóját)_

# Bevezetés az AI-ügynökökbe és felhasználási eseteik

Üdvözlünk az **AI-ügynökök kezdőknek** kurzuson! Ez a kurzus megadja az alapvető ismereteket — és a működő kódot — ahhoz, hogy elkezdj AI-ügynököket építeni a nulláról.

Gyere, köszönj be az <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord-közösségbe</a> — tele van olyan tanulókkal és AI-fejlesztőkkel, akik örömmel válaszolnak a kérdéseidre.

Mielőtt belevágnánk az építésbe, győződjünk meg arról, hogy valóban értjük, *mi* az AI-ügynök, és mikor érdemes használni.

---

## Bevezetés

Ez a lecke a következőket mutatja be:

- Mik azok az AI-ügynökök, és milyen típusaik léteznek
- Milyen feladatokra a legalkalmasabbak az AI-ügynökök
- Az ügynökalapú megoldások tervezéséhez használt alapvető építőelemek

## Tanulási célok

A lecke végére képes leszel:

- Elmagyarázni, mi az AI-ügynök, és miben különbözik egy hagyományos AI-megoldástól
- Tudni, mikor érdemes AI-ügynökhöz nyúlni (és mikor nem)
- Felvázolni egy valós problémára szánt alapvető ügynökalapú megoldás tervét

---

## Az AI-ügynökök meghatározása és típusai

### Mik azok az AI-ügynökök?

Egy egyszerű megközelítés:

> **Az AI-ügynökök olyan rendszerek, amelyek lehetővé teszik a nagy nyelvi modellek (LLM-ek) számára, hogy valóban *tevékenykedjenek* — eszközöket és ismereteket biztosítva nekik ahhoz, hogy a világra hassanak, ne csupán az utasításokra válaszoljanak.**

Nézzük meg ezt egy kicsit részletesebben:

- **Rendszer** — Az AI-ügynök nem egyetlen dologból áll. Együttműködő részek összessége. Alapvetően minden ügynöknek három eleme van:
  - **Környezet** — Az a tér, amelyben az ügynök dolgozik. Egy utazásfoglaló ügynök esetében ez maga a foglalási platform.
  - **Érzékelők** — Így olvassa be az ügynök a környezete aktuális állapotát. Az utazási ügynökünk például ellenőrizheti a szállodai szobák elérhetőségét vagy a repülőjegyárakat.
  - **Beavatkozók** — Így cselekszik az ügynök. Az utazási ügynök lefoglalhat egy szobát, visszaigazolást küldhet vagy lemondhat egy foglalást.

![Mik azok az AI-ügynökök?](../../../translated_images/hu/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Nagy nyelvi modellek** — Az ügynökök már az LLM-ek előtt is léteztek, de a modern ügynökök erejét az LLM-ek adják. Megértik a természetes nyelvet, következtetnek a kontextus alapján, és a homályos felhasználói kéréseket konkrét cselekvési tervvé alakítják.

- **Műveletek végrehajtása** — Ügynökrendszer nélkül az LLM csak szöveget generál. Ügynökrendszeren belül az LLM ténylegesen *végre is hajthat* lépéseket — kereshet egy adatbázisban, meghívhat egy API-t, vagy üzenetet küldhet.

- **Eszközökhöz való hozzáférés** — Az ügynök által használható eszközök attól függenek, hogy (1) milyen környezetben fut, és (2) mit biztosított számára a fejlesztő. Egy utazási ügynök kereshet repülőjáratokat, de nem szerkesztheti az ügyféladatokat — minden azon múlik, mit kötünk be.

- **Memória + tudás** — Az ügynököknek lehet rövid távú memóriájuk (az aktuális beszélgetés) és hosszú távú memóriájuk (egy ügyfél-adatbázis, korábbi interakciók). Az utazási ügynök például „emlékezhet” arra, hogy az ablak melletti üléseket részesíted előnyben.

---

### Az AI-ügynökök különböző típusai

Nem minden ügynök egyforma. Íme a fő típusok áttekintése, példaként egy utazásfoglaló ügynököt használva:

| **Ügynöktípus** | **Működése** | **Példa utazási ügynökre** |
|---|---|---|
| **Egyszerű reaktív ügynökök** | Kódolt szabályokat követnek — nincs memóriájuk és nem terveznek. | Észrevesz egy panaszt tartalmazó e-mailt → továbbítja az ügyfélszolgálatnak. Ennyi. |
| **Modellalapú reaktív ügynökök** | Belső világmodellt tartanak fenn, és frissítik, ahogy változnak a dolgok. | Nyomon követi a korábbi repülőjegyárakat, és jelzi a hirtelen megdrágult útvonalakat. |
| **Célalapú ügynökök** | Céljuk van, és lépésről lépésre kitalálják, hogyan érjék el. | Teljes utazást foglal (repülőjegyet, autót, szállodát) a jelenlegi tartózkodási helyedről indulva, hogy eljuttasson az úti célodhoz. |
| **Hasznosságalapú ügynökök** | Nem csupán *egy* megoldást találnak — az előnyök és hátrányok mérlegelésével a *legjobbat* választják. | Kiegyensúlyozza a költségeket és a kényelmet, hogy megtalálja a preferenciáidnak leginkább megfelelő utazást. |
| **Tanuló ügynökök** | A visszajelzésekből tanulva idővel egyre jobbak lesznek. | Az utazás utáni kérdőívek eredményei alapján módosítja a későbbi foglalási ajánlásokat. |
| **Hierarchikus ügynökök** | Egy magasabb szintű ügynök részfeladatokra bontja a munkát, és alacsonyabb szintű ügynökökre bízza azokat. | Az „utazás lemondása” kérés részekre bomlik: repülőjegy lemondása, szálloda lemondása, autóbérlés lemondása — mindegyiket egy-egy alügynök intézi. |
| **Többügynökös rendszerek (MAS)** | Több, egymástól független ügynök dolgozik együtt (vagy verseng egymással). | Együttműködő rendszerben külön ügynökök intézik a szállodákat, a repülőjáratokat és a szórakozási lehetőségeket. Versengő rendszerben több ügynök igyekszik a legjobb áron megtölteni a szállodai szobákat. |

A Microsoft platformjai azt is osztályozzák, hogy ki végzi az ügynökök vezénylését — vagyis ki határozza meg, melyik lépés következzen. Ezek a platformválasztások elkülönülnek a fenti, viselkedésalapú típusoktól: az utazási asszisztensed használhatja a Microsoft vezénylését vagy a saját kódodat. Hasonlítsd össze a lehetőségeket a [Microsoft ügynöktípusainak rövid áttekintése a 02. leckében](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) című részben.

---

## Mikor használjunk AI-ügynököket?

Attól, hogy *használhatsz* AI-ügynököt, még nem jelenti azt, hogy mindig *használnod is kell*. Íme néhány helyzet, amelyben az ügynökök igazán jól teljesítenek:

![Mikor használjunk AI-ügynököket?](../../../translated_images/hu/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Nyílt végű problémák** — Amikor a probléma megoldásának lépései nem programozhatók be előre. Ilyenkor az LLM-nek kell dinamikusan meghatároznia az utat.
- **Többlépéses folyamatok** — Olyan feladatok, amelyek több fordulón keresztül igénylik eszközök használatát, nem csupán egyetlen keresést vagy generálást.
- **Folyamatos fejlődés** — Amikor azt szeretnéd, hogy a rendszer a felhasználói visszajelzések vagy a környezeti jelzések alapján egyre okosabb legyen.

A kurzus későbbi, **Megbízható AI-ügynökök építése** című leckéjében részletesebben kitérünk arra, hogy mikor (és mikor *nem*) érdemes AI-ügynököket használni.

---

## Az ügynökalapú megoldások alapjai

### Ügynökfejlesztés

Ügynök építésekor elsőként meg kell határoznod, *mire képes* — az eszközeit, műveleteit és viselkedését.

Ebben a kurzusban fő platformként a **Microsoft Foundry Agent Service** szolgáltatást használjuk. Támogatja a következőket:

- Olyan szolgáltatók modelljei, mint az OpenAI, a Mistral és a Meta (Llama)
- Olyan szolgáltatóktól származó licencelt adatok, mint a Tripadvisor
- Szabványosított OpenAPI 3.0 eszközdefiníciók

### Ügynökalapú minták

Az LLM-ekkel utasításokon keresztül kommunikálunk. Ügynökök esetében nem mindig készíthetsz el kézzel minden egyes utasítást — az ügynöknek több lépésben kell cselekednie. Ebben segítenek az **ügynökalapú minták**. Ezek újrafelhasználható stratégiák az LLM-ek hatékonyabb, megbízhatóbb, nagyobb léptékű utasításadására és vezénylésére.

Ez a kurzus a leggyakoribb és leghasznosabb ügynökalapú minták köré épül.

### Ügynökalapú keretrendszerek

Az ügynökalapú keretrendszerek előre elkészített sablonokat, eszközöket és infrastruktúrát biztosítanak az ügynökök építéséhez. Segítségükkel egyszerűbb:

- Bekötni az eszközöket és képességeket
- Megfigyelni, mit csinál az ügynök (és hibakeresést végezni, ha valami rosszul sül el)
- Több ügynök együttműködését megvalósítani

Ebben a kurzusban a **Microsoft Agent Framework (MAF)** keretrendszerre összpontosítunk, amellyel éles használatra kész ügynököket építhetünk.

---

## Kódminták

A Python-jegyzetfüzet futtatása előtt végezd el a [kurzus beállítását és a bejelentkezési ellenőrzéseket](../00-course-setup/README.md#verify-your-setup). Elegendő egy személyes Microsoft-fiók, amely hozzáfér a Foundry-projekthez.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Kérdésed van?

Csatlakozz a [Microsoft Foundry Discordhoz](https://discord.com/invite/ATgtXmAS5D), ismerkedj meg más tanulókkal, vegyél részt fogadóórákon, és kérd a közösség segítségét az AI-ügynökökkel kapcsolatos kérdéseid megválaszolásában.


---

## Az ügynök gyors tesztelése (nem kötelező)

Miután megtanultad az ügynökök üzembe helyezését a [16. leckében](../16-deploying-scalable-agents/README.md), ehhez a leckéhez is hozzáadhatsz egy gyors, üzembe helyezés utáni állapotellenőrzést a `TravelAgent` segítségével, az előre elkészített [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) katalógusból. A futtatás módjáról lásd: [`tests/README.md`](../tests/README.md).

---

## Előző lecke

[A kurzus beállítása](../00-course-setup/README.md)

## Következő lecke

[Ügynökalapú keretrendszerek felfedezése](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->