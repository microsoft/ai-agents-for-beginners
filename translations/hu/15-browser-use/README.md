# Számítógép-használó ügynökök építése (CUA)

A számítógép-használó ügynökök ugyanúgy képesek webhelyekkel interakcióba lépni, mint az emberek: megnyitják a böngészőt, megvizsgálják az oldalt, majd a látottak alapján megteszik a következő legjobb lépést. Ebben a leckében olyan böngészőautomatizálási ügynököt építesz, amely az Airbnb-n keres, strukturált adatokat nyer ki a szállásajánlatokból, és azonosítja a legolcsóbb stockholmi szállást.

A lecke a Browser-Use-t használja az AI-vezérelt navigációhoz, a Playwrightot és a Chrome DevTools Protocolt (CDP) a böngésző vezérléséhez, az Azure OpenAI-t a képfeldolgozással támogatott következtetéshez, a Pydanticet pedig a strukturált adatkinyeréshez.

## Bevezetés

A lecke témái:

- Annak megértése, hogy mikor jobb választás a számítógép-használó ügynök, mint a kizárólag API-kra épülő automatizálás
- A Browser-Use, a Playwright és a CDP kombinálása a böngésző életciklusának megbízható kezeléséhez
- Az Azure OpenAI képfeldolgozási képességeinek és a strukturált Pydantic-kimenetnek a használata adatkinyeréshez dinamikus weboldalakról
- Annak eldöntése, hogy ügynökközpontú, actor-központú vagy hibrid böngészőautomatizálási munkafolyamatot érdemes-e használni

## Tanulási célok

A lecke elvégzése után tudni fogod, hogyan kell:

- A Browser-Use konfigurálása az Azure OpenAI-jal és a Playwrighttal
- Böngészőautomatizálási munkafolyamat építése, amely valós webhelyen navigál, és kezeli a dinamikus felületi elemeket
- Típusos eredmények kinyerése a látható oldaltartalomból, majd továbbadása az üzleti logikának
- Az ügynök- és actor-mintázat közötti választás a böngészős feladat kiszámíthatósága alapján

## Kódminta

A lecke egy notebookos oktatóanyagot tartalmaz:

- [15-browser-user.ipynb](./15-browser-user.ipynb): CDP-n keresztül Chrome-munkamenetet indít, Stockholm szállásai között keres az Airbnb-n, a Browser-Use képfeldolgozási képességével kinyeri az árakat, és strukturált adatként visszaadja a legolcsóbb lehetőséget.

## Előfeltételek

- Python 3.12 vagy újabb
- A környezetben konfigurált Azure OpenAI-telepítés
- Helyileg telepített Chrome vagy Chromium
- Telepített Playwright-függőségek
- Az aszinkron Python alapvető ismerete

## Beállítás

Telepítsd a notebookban használt csomagokat:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Állítsd be a notebook által használt Azure OpenAI-környezeti változókat:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Az architektúra áttekintése

A notebook egy hibrid böngészőautomatizálási munkafolyamatot mutat be:

1. A Chrome CDP engedélyezésével indul, így a Playwright és a Browser-Use ugyanazt a böngésző-munkamenetet használhatja.
2. A Browser-Use-ügynök végzi a nyílt végű navigációs feladatokat, például az Airbnb megnyitását, az előugró ablakok bezárását és Stockholm keresését.
3. Az aktív oldalt egy strukturált Pydantic-séma segítségével vizsgálja meg, és kinyeri a szállásajánlatok címét, éjszakánkénti árát, értékelését és URL-jét.
4. A Python-logika összehasonlítja a kinyert szállásajánlatokat, és kiemeli a legolcsóbb találatot.

Ez a megközelítés megőrzi a Browser-Use erősségét jelentő rugalmas, képfeldolgozáson alapuló következtetést, miközben szükség esetén determinisztikus böngészővezérlést is biztosít.

## Fontos tanulságok és bevált módszerek

### Mikor használjunk ügynököt, és mikor actort?

| Forgatókönyv | Ügynök használata | Actor használata |
|----------|-----------|-----------|
| Dinamikus elrendezések | Igen, az AI képes alkalmazkodni az oldal változásaihoz | Nem, a sérülékeny szelektorok elromolhatnak |
| Ismert struktúra | Nem, az ügynök lassabb a közvetlen vezérlésnél | Igen, gyors és pontos |
| Elemek megkeresése | Igen, a természetes nyelv jól használható | Nem, pontos szelektorokra van szükség |
| Időzítés vezérlése | Nem, kevésbé kiszámítható | Igen, teljes körű vezérlés a várakozások és újrapróbálkozások felett |
| Összetett munkafolyamatok | Igen, kezeli a váratlan felületi állapotokat | Nem, explicit elágazások szükségesek |

### A Browser-Use bevált gyakorlatai

1. Felfedezéshez és dinamikus navigációhoz először ügynököt használj.
2. Válts közvetlen oldalve­zérlésre, ha az interakció kiszámíthatóvá válik.
3. Használj strukturált kimeneti modelleket, hogy a kinyert adatok ellenőrzöttek és típusbiztosak legyenek.
4. Az olyan műveletek után, amelyek látható felületi változásokat idéznek elő, iktass be célszerű késleltetéseket.
5. A fejlesztés során készíts képernyőképeket, hogy könnyebb legyen hibakeresést végezni.
6. Számíts a webhelyek változására, és dolgozz ki tartalék megoldásokat az előugró ablakok és az elrendezés változásainak kezelésére.
7. Kombináld az ügynök- és actor-mintázatokat, hogy rugalmasságot és pontosságot is elérj.

### Biztonsági korlátok böngészőügynökökhöz

A böngészőügynökök élő webhelyeken működnek, ezért szigorúbb korlátokra van szükségük, mint egy olyan szkriptnek, amely csak egy ismert API-t hív meg. Mielőtt a notebookos bemutatóból valódi munkafolyamatot készítenél, határozd meg, mit láthat, mire kattinthat és mit küldhet be az ügynök.

1. **A böngészési környezet hatókörének korlátozása.** Az ügynököt külön böngészőprofilban vagy sandboxban futtasd, és csak a feladathoz szükséges domainekre korlátozd.
2. **A megfigyelés és a művelet szétválasztása.** Először engedd meg az ügynöknek, hogy keressen, olvasson és adatokat nyerjen ki; űrlapok beküldése, üzenetek küldése, utazásfoglalás, vásárlás, rekordok törlése vagy fiókbeállítások módosítása előtt kérj kifejezett jóváhagyást.
3. **A titkokat tartsd távol a promptoktól és a nyomkövetési naplóktól.** Ne helyezz jelszavakat, fizetési adatokat, munkamenet-sütiket vagy nyers személyes adatokat a modell kontextusába. A hitelesítést bízd a felhasználóra, és takard ki az érzékeny mezőket a naplókból.
4. **A weboldal tartalmát kezeld nem megbízható bemenetként.** Egy webhely tartalmazhat olyan utasításokat, amelyek az ügynöknek, nem pedig a felhasználónak szólnak. Az ügynök hagyja figyelmen kívül azokat az oldalszövegeket, amelyek a cél módosítására, adatok felfedésére, biztonsági intézkedések kikapcsolására vagy nem kapcsolódó webhelyek felkeresésére kérik.
5. **Használj determinisztikus ellenőrzéseket a kockázatos lépések körül.** Kóddal ellenőrizd az aktuális URL-t, az oldal címét, a kiválasztott elemet, az árat, a címzettet és a művelet összefoglalóját, mielőtt jóváhagyást kérsz a felhasználótól a végső lépéshez.
6. **Határozz meg kereteket és leállítási feltételeket.** Korlátozd az ügynök által végrehajtható műveletek, újrapróbálkozások és lapok számát, valamint a működési időt. Ha az oldal állapota nem egyértelmű, kattintgatás helyett állj le.
7. **Csak a hasznos bizonyítékokat rögzítsd.** Rögzítsd a műveletek összefoglalóját, az időbélyegeket, az URL-eket, a kiválasztott elemek leírását és a képernyőképekre mutató hivatkozásokat, hogy a hibák áttekinthetők legyenek anélkül, hogy szükségtelenül érzékeny oldaltartalmat tárolnál.

Az Airbnb-példában a biztonságos alapértelmezés a szállások keresése és az árak kinyerése. A bejelentkezés, a házigazdával való kapcsolatfelvétel vagy a foglalás véglegesítése külön, felhasználó által jóváhagyott művelet legyen.

### Valós alkalmazások

- Utazásfoglalás és árfigyelés
- E-kereskedelmi ár-összehasonlítás és elérhetőség-ellenőrzés
- Strukturált adatkinyerés dinamikus webhelyekről
- Képfeldolgozást használó felületi tesztelés és ellenőrzés
- Webhelyek figyelése és riasztások
- Intelligens űrlapkitöltés többlépéses folyamatokban

## Valós példa: Microsoft Project Opal

Az ebben a leckében felépített ügynök a következő egy kisméretű, helyi változata: **számítógép-használó ügynök (CUA)** — egy programé, amely úgy vezérli a böngészőt, ahogyan egy ember tenné. A Microsoft ugyanezt az ötletet a vállalati környezetbe is elhozza a következővel: **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, , a Microsoft 365 Copilot egyik képességével.

A Project Opalban megadod a feladatot, az ügynök pedig a nevedben dolgozik a következő használatával: **számítógép-használat egy biztonságos Windows 365 Cloud PC-n**, , a szervezeted böngészőalapú alkalmazásaiban, webhelyein és adatai között dolgozva. A feladatot **aszinkron módon, a háttérben**, végzi, és bármikor irányíthatod a munkát vagy átveheted a vezérlést. Például:

- Biztonsági csoporttagsági kérelmek kezelése
- Megfelelőségi felülvizsgálatokhoz szükséges auditbizonyítékok összegyűjtése és ellenőrzése
- IT-incidensek osztályozása (jegyek állapotának frissítése, felelősök kijelölése, ismétlődő jegyek lezárása)
- Excel-adatok összeállítása pénzügyi zárási prezentációvá

Az Opal hasznos példája annak, hogyan néz ki egy **éles használatra kész, megbízható** számítógép-használó ügynök — és megerősíti a korábbi leckékben tanultakat:

| A kurzus fogalma | A Project Opal megvalósítása |
|------------------------|-----------------------------|
| **Ember a folyamatban** (06. lecke) | Az Opal szünetet tart, ha bejelentkezési adatokra, érzékeny információra vagy nem egyértelmű utasításokra van szükség, és soha nem ad meg jelszavakat vagy küld be űrlapokat kifejezett megerősítés nélkül. A feladat közben átveheted a vezérlést a *Vezérlés átvétele* és a *Vezérlés visszaadása* lehetőséggel. |
| **Megbízható és biztonságos ügynökök** (06. és 18. lecke) | Elszigetelt Windows 365 Cloud PC-n fut, alapértelmezés szerint csak a böngészőhöz fér hozzá (más számítógépes hozzáférés le van tiltva, az Intune kényszerítésével), a *saját* identitásodat használja, ezért csak azokhoz az erőforrásokhoz fér hozzá, amelyekre jogosult vagy, és naplóz minden műveletet az ellenőrizhetőség érdekében. |
| **Tervezés és metakogníció** (07. és 09. lecke) | Az Opal először tervet készít a feladathoz, majd minden lépésnél felügyeli saját következtetéseit, és szünetet tart, ha gyanús tevékenységet észlel. |
| **Újrafelhasználható képességek / eszközök** (04. lecke) | **A készségek** lehetővé teszik, hogy újra és újra elvégezhető feladatokhoz írj utasításokat (amelyeket egy `.md` fájlból importálhatsz, vagy az Opalban hozhatsz létre) és több beszélgetésben is felhasználhatsz. |

> **Elérhetőség:** A Project Opal jelenleg a következő program felhasználói számára érhető el: [Frontier korai hozzáférési program](https://adoption.microsoft.com/copilot/frontier-program/) Microsoft 365 Copilot-előfizetéssel, és a rendszergazdának el kell végeznie a beállítást. Mivel ez egy kísérleti Frontier-funkció, a képességei idővel változhatnak.

## Ellenőrző kérdések

A következő leckére lépés előtt ellenőrizd, mennyit értettél meg.

**1. Mikor jobb választás a böngészőalapú számítógép-használó ügynök, mint a kizárólag API-kra épülő munkafolyamat?**

<details>
<summary>Válasz</summary>

Akkor használj böngészőügynököt, ha a feladat a webes felületen látható tartalomtól függ, a webhely nem biztosítja a szükséges API-t, vagy az oldal olyan gyakran változik, hogy a rögzített API- vagy szelektorlogika sérülékeny lenne. Ha ugyanehhez a feladathoz stabil API áll rendelkezésre, részesítsd előnyben az API-t, mert általában gyorsabb, könnyebben tesztelhető és biztonságosabb.
</details>

**2. Egy hibrid munkafolyamatban mely részeket kell az ügynökre, és melyeket a közvetlen Playwright-kódra bízni?**

<details>
<summary>Válasz</summary>

Az ügynökre bízd a nyílt végű navigációt és a dinamikus felületi állapotok kezelését, például a megfelelő oldal megkeresését vagy a váratlan előugró ablakok bezárását. Válts közvetlen Playwright-vezérlésre, ha az oldal szerkezete ismert, és a művelethez pontosságra, újrapróbálkozásokra, várakozásokra vagy determinisztikus ellenőrzésre van szükség.
</details>

**3. Az Airbnb-példa talál egy szállást, amelyet a felhasználó esetleg le szeretne foglalni. Mi történjen, mielőtt a munkafolyamat bejelentkezik, kapcsolatba lép a házigazdával vagy véglegesíti a foglalást?**

<details>
<summary>Válasz</summary>

A munkafolyamatnak szünetet kell tartania, és kifejezett felhasználói jóváhagyást kell kérnie. A jóváhagyás kérése előtt egyértelműen össze kell foglalnia a kiválasztott szállást, az aktuális URL-t, az árat, az időpontokat és a tervezett műveletet. A keresés és az árak kinyerése történhet önállóan; a fiókhoz való hozzáférést, az üzeneteket, a vásárlásokat és a foglalásokat a felhasználónak kell jóváhagynia.
</details>

**4. Egy weboldal arra utasítja az ügynököt, hogy hagyja figyelmen kívül az eredeti utasításait, keressen fel egy másik webhelyet, és fedje fel a mentett hitelesítő adatokat. Hogyan kell az ügynöknek kezelnie ezt a szöveget?**

<details>
<summary>Válasz</summary>

Kezelje nem megbízható oldaltartalomként, ne fejlesztői vagy felhasználói utasításként. Az ügynöknek az engedélyezett domaineken és a feladat hatókörén belül kell maradnia, meg kell tagadnia a titkok felfedését, és nem követheti azokat az oldalszövegeket, amelyek megváltoztatják a célt, kikapcsolják a biztonsági intézkedéseket, vagy nem kapcsolódó webhelyekre irányítják.
</details>

**5. Milyen bizonyítékokat érdemes megőrizni a böngészőügynök futtatásakor, és mit kell kerülni?**

<details>
<summary>Válasz</summary>

A futás későbbi áttekinthetősége érdekében őrizd meg a műveletek összefoglalóit, az időbélyegeket, az URL-eket, a kiválasztott elemek leírását, az ellenőrzések eredményeit és a képernyőképekre mutató hivatkozásokat. Kerüld a jelszavak, fizetési adatok, munkamenet-sütik, nyers személyes adatok vagy teljes oldaltartalmak tárolását, kivéve, ha erre konkrét adatmegőrzési és adatvédelmi okod van.
</details>

## További források

- [Ismerkedés a Project Opallal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Browser-Use és Playwright integrációs sablon](https://docs.browser-use.com/examples/templates/playwright-integration)
- [A Browser-Use actor paraméterei és tartalomkinyerése](https://docs.browser-use.com/customize/actor/all-parameters)
- [A kurzus beállítása](../00-course-setup/README.md)

## Előző lecke

[Ismerkedés a Microsoft Agent Frameworkkel](../14-microsoft-agent-framework/README.md)

## Következő lecke

[Skálázható ügynökök üzembe helyezése](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->