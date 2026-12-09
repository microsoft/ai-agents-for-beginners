---
name: deploying-scalable-agents
license: MIT
---
# Skálázható ügynökök üzembe helyezése Microsoft Foundryban

> Kiegészítő készség ehhez: [16. lecke – Skálázható ügynökök üzembe helyezése](../../../16-deploying-scalable-agents/README.md).
> Használd, hogy segíts a tanulónak az ügynököt a prototípustól egy skálázható, megfigyelhető
> éles környezetbeli telepítésig eljuttatni. Minden ajánlást alapozz a lecke tartalmára és
> a futtatható jegyzetfüzetre; ne találj ki Foundry API-kat.

## Kiváltó helyzetek

Akkor aktiváld ezt a készséget, ha a tanuló szeretne:
- Ügynököt telepíteni a Microsoft Foundryba mint **hosztolt ügynököt** és verziózni, valamint/megfigyelhetővé tenni.
- Választani a következők közül: **kliens által hosztolt, hosztolt ügynökös és ügynökmunkafolyamat-alapú** telepítési minták.
- Hozzáadni **modell-útválasztást**, **válasz-gyorsítótárazást**, vagy **korlátozott párhuzamosságot** a késleltetés és a költség szabályozásához.
- Hozzáadni egy **kiértékelési kaput** hogy egy hibás ügynökverzió ne kerülhessen kiadásra.
- Hozzáadni egy **emberi jóváhagyási lépést** a magas kockázatú műveletekhez.
- Műszerezni az ügynököt **OpenTelemetry** nyomkövetéssel az éles környezetbeli megfigyelhetőség érdekében.
- **Füsttesztelni** a telepített ügynököt gyors telepítés utáni kapuként.

## Alapvető mentális modell

Egy éles környezetben működő ügynök többnyire az a működési váz, amely *körülveszi* a modellt (~80%),
— nem maga a modell. Minden ajánlást rendelj az alábbi szempontok egyikéhez:

| Szempont | Prototípustól az éles üzemig |
|---------|------------------------|
| Hosztolás | jegyzetfüzet → verziózott, hosztolt szolgáltatás |
| Identitás | saját `az login` → felügyelt identitás + korlátozott hatókörű RBAC |
| Állapot | memóriabeli → külső helyre szervezett szál/memóriatár |
| Hibák | hibaverem → újrapróbálkozások, tartalék megoldások, riasztások |
| Költség | „néhány cent” → nyomon követett, útválasztott, gyorsítótárazott, költségkerethez kötött |
| Minőség | szemrevételezés → automatizált kiértékelési kapu |
| Bizalom | te hagyod jóvá → szabályzat + emberi jóváhagyás |

## Telepítési minták (válassz egyet, vagy kombináld őket)

1. **Kliens által hosztolt** — a gondolkodási ciklus a saját folyamatodban fut. Maximális kontroll; te felelsz a skálázásért/és az állapotért.
2. **Hosztolt ügynök (Foundry Agent Service)** — a Foundry hosztolja a ciklust, tárolja a szálakat, érvényesíti az RBAC-ot/és a tartalombiztonsági szabályokat, az ügynök pedig megjelenik a portálon. Kevesebb kontroll, jóval kisebb üzemeltetési teher.
3. **Ügynökmunkafolyamat** — több ügynökből és/eszközből álló, elágazásokkal, jóváhagyási csomópontokkal és tartós ellenőrzőpontokkal rendelkező gráf.

## Életciklus (az ügynök kiadásának folyamata)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Az offline kiértékelés kapu, nem utólagos gondolat** — egy verzió nem kerül kiadásra,
amíg át nem lépi a küszöbértéket. Az online megfigyelhetőség visszacsatolja a valós hibákat
az offline tesztkészletbe.

## Skálázási és költségcsökkentési lehetőségek (fontossági sorrendben)

1. **Válassz megfelelő méretű modellt** — használd a legkisebb modellt, amely átmegy a kiértékelési kapun.
2. **Irányítsd a kéréseket összetettségük szerint** — egyszerű kérésekhez kis,/gyors modellt, valódi következtetéshez nagy modellt használj (saját osztályozó vagy Foundry Model Router).
3. **Gyorsítótárazás** — a közel azonos kéréseket modellhívás nélkül szolgáld ki.
4. **Állapot nélküli kialakítás + korlátozott párhuzamosság** — szervezd külső helyre az állapotot; ismételd meg a kérést exponenciális késleltetéssel.

## Követendő minták

Irányítsd a tanulót ezekhez a jegyzetfüzetből
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Kéréskezelő**: gyorsítótár → útválasztás összetettség szerint → nyomkövetési span → futtatás → gyorsítótár.
- **Kiértékelési kapu**: Pontozz egy offline tesztkészletet; add vissza `pass_rate >= threshold` az értékét, és csak akkor telepíts, ha igaz.
- **Emberi jóváhagyás**: `@tool(approval_mode="always_require")` például nagy összegű visszatérítésekhez hasonló műveletek esetén.
- **Nyomkövetés**: csomagolj minden kérést egy `tracer.start_as_current_span(...)` és állíts be olyan attribútumokat, mint például `routed.model`, `customer.id`.

## Telepített ügynök füsttesztelése

Telepítés után ellenőrizd, hogy a végpont ténylegesen válaszol-e (egy sikeres telepítés is lehet
néma). Használd az [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
műveletet ezen keresztül: [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
a katalógussal itt: [`tests/`](../../../tests/README.md)A futtató POST-kéréssel küldi el az egyes
promptokat a `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
címre, és ellenőrzi a válasz szövegét. Használd a **Foundry Agent Consumer** beállítást az ügynökön, vagy
a projekten több ügynök esetén. Kérj tokent a Foundry célközönséghez.

Rétegezd a kapukat: **füstteszt** (elérhető,/válaszol, minden telepítéskor) → **offline
kiértékelés** (megfelelő a kiadáshoz, az előléptetés előtt) → **online kiértékelés** (hogyan
teljesít a valós használatban, folyamatosan).

## Vállalati szintű vezérlők

- **RBAC**: Adj minden hosztolt ügynöknek felügyelt identitást a legkisebb szükséges jogosultsággal.
- **MCP éles környezetben**: Kezelj minden MCP-kiszolgálót nem megbízható határként — rögzítsd a verzióját, korlátozd az identitásának hatókörét, ellenőrizd a kimeneteket, korlátozd a kérések gyakoriságát, és soha ne tegyél közzé titkos adatokat.

## Védőkorlátok az asszisztens számára

- Részesítsd előnyben a kurzus egészében használt kanonikus `FoundryChatClient(...)` + `provider.as_agent(...)` mintát.
- Ne ígérj olyan éles Azure-beli eredményeket, amelyeket nem ellenőriztél; a telepítés megerősítéséhez ajánld a füsttesztelési munkafolyamatot.
- Tartsd összekapcsolva a kiértékelésre és a költségekre vonatkozó tanácsokat: a kiértékelési készletek határozzák meg a minőségi minimumot, az útválasztás/és a gyorsítótárazás pedig segít, hogy a költség e minimum közelében maradjon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->