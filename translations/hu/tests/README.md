# Ügynök-füsttesztek

## A notebook-futtató regressziós ellenőrzései

A `python -m unittest discover -s tests -p test_validate_notebooks.py` futtatása a
PATH-on elérhető PowerShell (`pwsh`) használatával. Ezek az offline ellenőrzések egy helyettesítő értelmezőt és ideiglenes notebookokat használnak; nem hajtják végre a notebook celláit, nem használnak Azure-hitelesítő adatokat, és nem igénylik a kurzus függőségeit. Azt ellenőrzik, hogy a végrehajtáshoz kifejezett megbízhatóvá tételre és kiválasztásra van szükség, miközben a
Python soha nem indul el. Az élő notebook-végrehajtás
külön történik, és előtte át kell tekinteni a futtatót és a kiválasztott notebookokat; lásd
az `-List` érvényesítési útmutatót
Az üzemeltetett ügynökök füsttesztjei
Ez a mappa az általad a kurzus során létrehozott ügynökökhöz tartozó [füstteszt-katalógusokat](../.agents/skills/testing-course-samples/SKILL.md).

## tartalmazza.

A füstteszt egy olcsó, gyors ellenőrzés, amely megállapítja, hogy egy **telepített, Microsoft Foundry által üzemeltetett** ügynök
elérhető-e, válaszol-e, és követi-e az alapvető utasításokat. Ez egy első ellenőrzési pont – nem helyettesíti a teljes értékelési folyamatot, amelyről a **10. leckében
tanulsz, valamint a** 16. leckében.
A katalógusokat a
AI Smoke Test [GitHub Action használja az alábbi](../10-ai-agents-production/README.md) munkafolyamaton
[keresztül.](../16-deploying-scalable-agents/README.md).

Futtatás [Telepítsd a lecke ügynökét](https://github.com/marketplace/actions/ai-smoke-test)
a Microsoft Foundryba üzemeltetett ügynökként [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
(a telepítési munkafolyamatot lásd a

## 16. leckében). Jegyezd fel az

1. **ügynök nevét** és a (Foundry-projekt végpontját
   Add hozzá ezeket a tár titkaihoz)Beállítások → Titkok és változók → Műveletek **. A föderált identitás csak a telepített ügynököt hívja meg; rendeld hozzá a** Foundry Agent Consumer
   **szerepkört ügynökszinten, vagy projektszinten, ha több ügynököt is tesztel. Nincs szüksége a fejlesztő**.
2. Foundry User (szerepkörére. Lásd:):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`Foundry RBAC
   Az **Műveletek**
   lapon futtasd a
   Smoke-test hosted agents **munkafolyamatot, és válaszd ki a lecke** katalógusbejegyzését, majd add meg a hozzá tartozó [és](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Katalógus → lecke → ügynök neve **Katalógus** Lecke **Ügynök telepítése mint** 01 – Bevezetés az AI-ügynökökbe
   `tests_file` 04 – Eszközhasználat `agent_name` 05 – Agentic RAG
   `project_endpoint`.

## 16 – Skálázható ügynökök telepítése

| Mely leckékhez tartozik füstteszt? | A füsttesztek azokra a leckékre vonatkoznak, amelyekben | olyan ügynököt telepítesz |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [amelynek szöveges válaszai ismert tartalom alapján ellenőrizhetők. A fogalmi jellegű, kizárólag helyben futó, illetve nem determinisztikus kreatív eredményt adó leckék szándékosan kimaradnak:](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [A 17. lecke](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [(Helyi AI-ügynökök létrehozása)](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [teljes egészében a munkaállomásodon fut a](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Foundry Local használatával, és

nem **tesz közzé Foundry Responses-végpontot, ezért ez a** művelet nem alkalmazható. Érvényesítéséhez futtasd helyben a notebookot.
A tervezési mintákkal és elmélettel foglalkozó leckék
nem tartalmaznak egyetlen, füsttesztelhető és telepíthető ügynököt sem.

- **A katalógus sémája (gyors áttekintés)** Minden katalógus egy JSON-dokumentum, amelynek legfelső szintű eleme egy
  tömb. Minden bejegyzés egy promptot küld POST-kéréssel, majd ellenőrzi a választ: **Mező** Jelentés
  A naplóban megjelenő egyedi lépésazonosító.
- Ember által olvasható cél. (02, 03, 06, 07, 09, 12) Az ügynöknek küldött üzenet.
  Elvárt HTTP-állapotkód

## (alapértelmezés szerint 200). (A teszt akkor sikeres, ha a válasz tartalmazza ezen részkarakterláncok bármelyikét.)

A teszt akkor sikeres, ha a válasz tartalmazza az összes részkarakterláncot. `tests` A teszt akkor sikeres, ha a válasz egyik részkarakterláncot sem tartalmazza.
A válaszazonosító mentése egy későbbi, többfordulós lépéshez.

| Ennek a fordulónak az elküldése egy mentett válaszazonosítóhoz fűzve. | Az ellenőrzések kis- és nagybetűket figyelmen kívül hagyó részkarakterlánc-ellenőrzések. Lásd a |
|-------|---------|
| `id` | művelet dokumentációját |
| `description` | a |
| `prompt` | teljes sémáért, beleértve a Foundry által kezelt beszélgetési erőforrásokat is. |
| `assertions.status` | Agent Smoke Tests (Notebook-futtató regressziós ellenőrzések). |
| `assertions.contains_any` | A |
| `assertions.contains_all` | futtatása a |
| `assertions.contains_none` | PATH-on elérhető PowerShell |
| `save_response_id_as` | használatával. Ezek az offline ellenőrzések egy helyettesítő értelmezőt és ideiglenes notebookokat használnak; nem hajtják végre a notebook celláit, nem használnak Azure-hitelesítő adatokat, és nem igénylik a kurzus függőségeit. Azt ellenőrzik, hogy a végrehajtáshoz kifejezett megbízhatóvá tételre és kiválasztásra van szükség, miközben a |
| `use_previous_response_id` | Python soha nem indul el. Az élő notebook-végrehajtás |

külön történik, és előtte át kell tekinteni a futtatót és a kiválasztott notebookokat; lásd
[az](https://github.com/marketplace/actions/ai-smoke-test) érvényesítési útmutatót
Az üzemeltetett ügynökök füsttesztjei

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->