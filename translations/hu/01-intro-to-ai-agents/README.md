[![Bevezetés az AI-ügynökökbe](../../../translated_images/hu/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(A lecke videójának megtekintéséhez kattints a fenti képre)_

# Bevezetés az AI-ügynökökbe és felhasználási területeik

Üdvözlünk az **AI-ügynökök kezdőknek** tanfolyamon! Ez a tanfolyam megadja az AI-ügynökök nulláról történő építéséhez szükséges alapvető ismereteket és működő kódot.

Köszönj be az <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord-közösségbe</a> — a közösség tele van olyan tanulókkal és AI-fejlesztőkkel, akik szívesen válaszolnak a kérdéseidre.

Mielőtt belevágnánk az építésbe, győződjünk meg róla, hogy valóban értjük, mit jelent az AI-ügynök *fogalma* és mikor érdemes használni.

---

## Bevezetés

Ebben a leckében a következőkről lesz szó:

- Mik azok az AI-ügynökök, és milyen típusaik léteznek
- Milyen feladatokra a legalkalmasabbak az AI-ügynökök
- Az ügynökalapú megoldások tervezésénél használt alapvető építőelemek

## Tanulási célok

A lecke végére képes leszel:

- Elmagyarázni, mi az AI-ügynök, és miben különbözik egy hagyományos AI-megoldástól
- Tudni, mikor érdemes AI-ügynökhöz fordulni (és mikor nem)
- Vázlatosan megtervezni egy valós problémát megoldó ügynökalapú megoldást

---

## Az AI-ügynökök és típusaik meghatározása

### Mik azok az AI-ügynökök?

Íme egy egyszerű megközelítés:

> **Az AI-ügynökök olyan rendszerek, amelyek lehetővé teszik a nagy nyelvi modellek (LLM-ek) tényleges *cselekvését* — eszközöket és ismereteket adnak nekik ahhoz, hogy a világra hassanak, ne csak a felszólításokra válaszoljanak.**

Nézzük meg ezt részletesebben:

- **Rendszer** — Az AI-ügynök nem egyetlen dolog, hanem együttműködő összetevők gyűjteménye. Minden ügynöknek három alapvető eleme van:
  - **Környezet** — Az a tér, amelyben az ügynök működik. Egy utazásfoglaló ügynök esetében ez maga a foglalási platform.
  - **Érzékelők** — Így olvassa le az ügynök a környezete aktuális állapotát. Az utazási ügynökünk például ellenőrizheti a szállodai szobák elérhetőségét vagy a repülőjegyek árait.
  - **Beavatkozók** — Így hajt végre műveleteket az ügynök. Az utazási ügynök például szobát foglalhat, visszaigazolást küldhet vagy lemondhat egy foglalást.

![Mik azok az AI-ügynökök?](../../../translated_images/hu/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Nagy nyelvi modellek** — Az ügynökök már az LLM-ek előtt is léteztek, de a modern ügynökök erejét az LLM-ek adják. Képesek megérteni a természetes nyelvet, a kontextus alapján következtetni, és egy homályos felhasználói kérést konkrét cselekvési tervvé alakítani.

- **Műveletek végrehajtása** — Ügynökrendszer nélkül az LLM csak szöveget állít elő. Ügynökrendszerben viszont az LLM ténylegesen *végrehajthat* lépéseket — kereshet egy adatbázisban, meghívhat egy API-t vagy üzenetet küldhet.

- **Hozzáférés az eszközökhöz** — Az ügynök által használható eszközök attól függenek, hogy (1) milyen környezetben fut, és (2) milyen eszközöket bocsátott a fejlesztő a rendelkezésére. Egy utazási ügynök kereshet repülőjáratokat, de nem feltétlenül módosíthatja az ügyféladatokat — minden azon múlik, hogy mit kapcsolsz hozzá.

- **Memória és ismeretek** — Az ügynökök rendelkezhetnek rövid távú memóriával (az aktuális beszélgetésről) és hosszú távú memóriával (például ügyféladatbázissal vagy korábbi interakciókkal). Az utazási ügynök például „emlékezhet” arra, hogy az ablak melletti üléseket részesíted előnyben.

---

### Az AI-ügynökök különböző típusai

Nem minden ügynök épül ugyanúgy. Az alábbiakban bemutatjuk a főbb típusokat, egy utazásfoglaló ügynök példáján keresztül:

| **Ügynöktípus** | **Működése** | **Példa utazási ügynökre** |
|---|---|---|
| **Egyszerű reflexügynökök** | Előre megadott szabályokat követnek — nincs memóriájuk, és nem terveznek. | Észlel egy panaszt tartalmazó e-mailt → továbbítja az ügyfélszolgálatnak. Ennyi. |
| **Modellalapú reflexügynökök** | Belső modellt tartanak fenn a világról, és a változásoknak megfelelően frissítik. | Nyomon követik a korábbi repülőjegyárakat, és jelzik a hirtelen megdráguló útvonalakat. |
| **Célalapú ügynökök** | Kitűznek egy célt, és lépésről lépésre meghatározzák, hogyan érjék el. | Lefoglal egy teljes utazást (repülőjegyet, autót, szállodát) a jelenlegi tartózkodási helyedről indulva, hogy eljuttasson az úti célodhoz. |
| **Hasznosságalapú ügynökök** | Nem csupán megtalálják *a* megoldást, hanem a *legjobbat* keresik, figyelembe véve az előnyöket és hátrányokat. | A költségeket és a kényelmet mérlegelve megkeresik azt az utat, amely a legjobban megfelel a preferenciáidnak. |
| **Tanuló ügynökök** | A visszajelzésekből tanulva idővel egyre jobbá válnak. | Az utazás utáni felmérések eredményei alapján módosítják a jövőbeli foglalási javaslatokat. |
| **Hierarchikus ügynökök** | Egy magasabb szintű ügynök részfeladatokra bontja a munkát, majd alacsonyabb szintű ügynökökre bízza azokat. | Az „utazás lemondása” kérés például részekre bomlik: repülőjegy, szálloda és autóbérlés lemondására — mindegyiket egy-egy alügynök kezeli. |
| **Többügynökös rendszerek (MAS)** | Egymástól független ügynökök dolgoznak együtt (vagy versengenek). | Együttműködés esetén külön ügynökök intézik a szállodákat, repülőjáratokat és szórakozási lehetőségeket. Versengés esetén több ügynök próbálja a legjobb áron lefoglalni a szállodai szobákat. |

A Microsoft platformjai azt is megkülönböztetik, hogy ki futtatja az orkestrációt — vagyis azt a logikát, amely eldönti, melyik lépés következik. Ezek a platformválasztások eltérnek a fent bemutatott, viselkedésalapú típusoktól: az utazási asszisztensed használhatja a Microsoft orkestrációját vagy a saját kódodat. A lehetőségeket lásd itt: [A Microsoft ügynöktípusainak áttekintése a 02. leckében](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Mikor használjunk AI-ügynököket?

Attól, hogy *lehet* AI-ügynököt használni, még nem jelenti azt, hogy mindig *kellene*. Íme néhány helyzet, amikor az ügynökök igazán jól teljesítenek:

![Mikor használjunk AI-ügynököket?](../../../translated_images/hu/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Nyitott végű problémák** — Amikor a probléma megoldásának lépései nem programozhatók be előre. Ilyenkor az LLM-nek kell dinamikusan meghatároznia a megoldás útját.
- **Többlépéses folyamatok** — Olyan feladatok, amelyek során több fordulón keresztül kell eszközöket használni, nem csupán egyszer keresni vagy tartalmat létrehozni.
- **Folyamatos fejlődés** — Amikor azt szeretnéd, hogy a rendszer a felhasználói visszajelzések vagy a környezet jelzései alapján egyre okosabbá váljon.

Részletesebben is megvizsgáljuk, hogy mikor (és mikor *nem*) érdemes AI-ügynököket használni a **Megbízható AI-ügynökök építése** című leckében, a tanfolyam későbbi részében.

---

## Az ügynökalapú megoldások alapjai

### Ügynökfejlesztés

Ügynök építésekor elsőként azt kell meghatároznod, *hogy mire képes* — milyen eszközöket, műveleteket és viselkedésformákat használhat.

Ebben a tanfolyamban a **Microsoft Foundry Agent Service** szolgál fő platformként. A következőket támogatja:

- Modellek olyan szolgáltatóktól, mint az OpenAI, a Mistral és a Meta (Llama)
- Licencelt adatok olyan szolgáltatóktól, mint a Tripadvisor
- Szabványosított OpenAPI 3.0 eszközdefiníciók

### Ügynökalapú minták

Az LLM-ekkel felszólításokon keresztül kommunikálsz. Az ügynököknél nem mindig lehet minden felszólítást kézzel megírni — az ügynöknek számos lépésen keresztül kell cselekednie. Itt jönnek képbe az **ügynökalapú minták** . Ezek újra felhasználható stratégiák, amelyekkel az LLM-ek felszólításai és orkestrációja hatékonyabban és megbízhatóbban skálázható.

A tanfolyam a leggyakoribb és leghasznosabb ügynökalapú minták köré épül.

### Ügynöki keretrendszerek

Az ügynöki keretrendszerek kész sablonokat, eszközöket és infrastruktúrát biztosítanak a fejlesztőknek az ügynökök építéséhez. Megkönnyítik a következőket:

- Eszközök és képességek összekapcsolása
- Annak megfigyelése, hogy mit csinál az ügynök (és a hibakeresés, ha valami rosszul sül el)
- Több ügynök együttműködése

Ebben a tanfolyamban a **Microsoft Agent Framework (MAF)** keretrendszerrel foglalkozunk, amellyel éles használatra kész ügynökök építhetők.

---

## Kódminták

A Python-jegyzetfüzet futtatása előtt végezd el a [tanfolyam beállítási és bejelentkezési ellenőrzéseit](../00-course-setup/README.md#verify-your-setup). Elegendő egy személyes Microsoft-fiók, amellyel hozzáférsz a Foundry-projekthez.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Kérdésed van?

Csatlakozz a [Microsoft Foundry Discordhoz](https://discord.com/invite/ATgtXmAS5D) hogy kapcsolatba lépj más tanulókkal, részt vegyél konzultációkon, és választ kapj az AI-ügynökökkel kapcsolatos kérdéseidre a közösségtől.


---

## Az ügynök gyors tesztelése (Opcionális)

Miután megtanultad az ügynökök üzembe helyezését a [16. leckében](../16-deploying-scalable-agents/README.md), hozzáadhatsz egy gyors, üzembe helyezés utáni állapotellenőrzést ehhez a lecke `TravelAgent` az előre elkészített katalógussal [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Lásd: [`tests/README.md`](../tests/README.md) a futtatás módja.

---

## Előző lecke

[A tanfolyam beállítása](../00-course-setup/README.md)

## Következő lecke

[Az ügynöki keretrendszerek bemutatása](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->