---
name: deploying-scalable-agents
license: MIT
---
# Skálázható ügynökök üzembe helyezése a Microsoft Foundry használatával

> Kiegészítő készség ehhez: [16. lecke – Skálázható ügynökök üzembe helyezése](../../../16-deploying-scalable-agents/README.md).
> Használd arra, hogy segíts a tanulónak az ügynököt a prototípustól egy skálázható, megfigyelhető
> éles üzembe helyezésig eljuttatni. Minden javaslatot alapozz a lecke tartalmára és
> a futtatható jegyzetfüzetre; ne találj ki Foundry API-kat.

## Aktiválási feltételek

Akkor aktiváld ezt a készséget, ha a tanuló szeretne:
- Egy ügynököt üzembe helyezni a Microsoft Foundryban **hosztolt ügynökként** és verziózottá tenni, valamint/megfigyelhetővé tenni.
- Választani a következők közül: **ügyfél által hosztolt, hosztolt ügynökös és ügynök-munkafolyamatos** üzembe helyezési minták.
- Hozzáadni **modellirányítást,**, **válaszgyorsítótárazást,**, vagy **korlátozott párhuzamosságot** a késleltetés és a költségek szabályozásához.
- Hozzáadni egy **kiértékelési kaput,** hogy egy rossz ügynökverzió ne kerülhessen éles üzembe.
- Hozzáadni egy **emberi jóváhagyási** lépést a magas kockázatú műveletekhez.
- Műszerezni egy ügynököt **OpenTelemetry** nyomkövetéssel, hogy éles környezetben megfigyelhető legyen.
- **Füsttesztelni** egy üzembe helyezett ügynököt gyors, üzembe helyezés utáni ellenőrző kapuként.

## Alapvető gondolkodási modell

Az éles ügynök többnyire az üzemeltetési váz *a* modell körül, (~80%),
nem pedig maga a modell. Rendelj minden javaslatot az alábbi szempontok egyikéhez:

| Szempont | Prototípustól az éles üzemig |
|---------|------------------------|
| Hosztolás | jegyzetfüzet → verziózott hosztolt szolgáltatás |
| Identitás | a saját `az login` → felügyelt identitás + korlátozott RBAC |
| Állapot | memóriában tárolt → külső/beszélgetésmemória-tár |
| Hibák | veremkivonat → újrapróbálkozások, tartalék megoldások, riasztások |
| Költség | „néhány cent” → nyomon követett, irányított, gyorsítótárazott, költségkerethez kötött |
| Minőség | szemrevételezés → automatizált kiértékelési kapu |
| Bizalom | te hagyod jóvá → szabályzat + emberi jóváhagyás |

## Üzembe helyezési minták (válassz egyet, vagy kombináld őket)

1. **Ügyfél által hosztolt** — a gondolkodási ciklus a saját folyamatodban fut. Maximális irányítás; a skálázásról és az/állapotról neked kell gondoskodnod.
2. **Hosztolt ügynök (Foundry Agent Service)** — a Foundry hosztolja a ciklust, tárolja a beszélgetéseket, érvényesíti az RBAC-ot és a/tartalombiztonsági szabályokat, az ügynök pedig megjelenik a portálon. Kevesebb irányítás, jóval kisebb üzemeltetési teher.
3. **Ügynök-munkafolyamat** — több ügynököt/és eszközt kapcsol össze egy elágazásokkal, jóváhagyási csomópontokkal és tartós ellenőrzőpontokkal rendelkező gráffá.

## Életciklus (az ügynök élesítésének folyamata)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Az offline kiértékelés egy kapu, nem utólagos gondolat** — egy verzió nem kerül éles üzembe,
amíg el nem éri a küszöbértéket. Az online megfigyelhetőség visszacsatolja a valós hibákat
az offline tesztkészletbe.

## Skálázási és költségcsökkentési lehetőségek (fontossági sorrendben)

1. **Válaszd meg megfelelően a modell méretét** — használd a legkisebb modellt, amely átmegy a kiértékelési kapun.
2. **Irányítsd a kéréseket összetettség szerint** — egyszerű kérésekhez kis,/gyors modell, tényleges következtetéshez nagy modell (saját osztályozó vagy Foundry Model Router).
3. **Gyorsítótárazás** — szolgáld ki a közel azonos kéréseket újabb modellhívás nélkül.
4. **Állapotmentes kialakítás + korlátozott párhuzamosság** — tárold külső helyen az állapotot; próbálkozz újra növekvő várakozási idővel.

## Újraalkotandó fontos minták

Mutasd meg a tanulónak ezeket a jegyzetfüzetből
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Kéréskezelő**: gyorsítótárazás → irányítás összetettség szerint → nyomkövetési szakasz → futtatás → gyorsítótárazás.
- **Kiértékelési kapu**: pontozz egy offline tesztkészletet; add vissza a `pass_rate >= threshold` értéket, és csak akkor helyezd üzembe, ha igaz.
- **Emberi jóváhagyás**: `@tool(approval_mode="always_require")` például nagy összegű visszatérítésekhez.
- **Nyomkövetés**: csomagolj minden kérést egy `tracer.start_as_current_span(...)` köré, és állíts be például ilyen attribútumokat: `routed.model`, `customer.id`.

## Üzembe helyezett ügynök füsttesztelése

Az üzembe helyezés után ellenőrizd, hogy a végpont valóban válaszol-e; (a zöld üzembe helyezés még lehet
néma). Használd az [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
műveletet a [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
katalógusban szereplővel [`tests/`](../../../tests/README.md)összeállítással. A futtató POST kéréssel küldi el az egyes
kéréseket a `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
címre, majd ellenőrzi a válasz szövegét. Használd az **Foundry Agent Consumer** szerepkört az ügynöknél, vagy a
szerepkört a projektnél, ha több ügynökről van szó. Kérj tokent a Foundry közönség számára.

Építsd egymásra az ellenőrző kapukat: **füstteszt** (elérhető,/válaszol; minden üzembe helyezés) → **offline
kiértékelés** (megfelelően teljesít az élesítéshez, mielőtt továbbengednéd;) → **online kiértékelés** (hogyan
teljesít a valós használat során, folyamatosan).

## Vállalati vezérlők

- **RBAC**: adj minden hosztolt ügynöknek felügyelt identitást, a szükséges legkisebb jogosultságokkal.
- **MCP éles környezetben**: kezelj minden MCP-kiszolgálót nem megbízható határként — rögzítsd a verzióját, korlátozd az identitásának jogosultságait, ellenőrizd a kimeneteket, korlátozd a kérések gyakoriságát, és soha ne tegyél elérhetővé titkokat.

## Védőkorlátok az asszisztens számára

- Részesítsd előnyben a hivatalos `FoundryChatClient(...)` + `provider.as_agent(...)` mintát, amelyet a kurzus minden részében használnak.
- Ne ígérj olyan, élő Azure-környezetben elért eredményeket, amelyeket nem ellenőriztél; javasold a füsttesztelési munkafolyamatot az üzembe helyezés megerősítéséhez.
- Az értékelési és a költségekkel kapcsolatos tanácsokat kezeld együtt: az értékelés határozza meg a minőségi minimumot, az irányítás és a/gyorsítótárazás pedig segít a költségeket e minimum közelében tartani.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->