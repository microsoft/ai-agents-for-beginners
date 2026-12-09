# Ügynökök smoke tesztjei

Ez a mappa **smoke tesztkatalógusokat** tartalmaz az általad a kurzus során létrehozott ügynökökhöz.
A smoke teszt olcsó, gyors ellenőrzés arra, hogy egy **Microsoft Foundry által hosztolt, üzembe helyezett
ügynök** elérhető-e, válaszol-e, és követi-e az alapvető promptelvárásokat
Ez az első ellenőrzési pont – nem helyettesíti a teljes kiértékelési
folyamatot, amelyet a [10. leckében](../10-ai-agents-production/README.md) és a
[16. leckében](../16-deploying-scalable-agents/README.md).

A katalógusokat a [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action használja a [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
munkafolyamaton keresztül.

## Futtatás

1. **Telepítsd a lecke ügynökét** hosztolt ügynökként a Microsoft Foundryba (lásd:
   a telepítési munkafolyamatot a 16. leckében). Jegyezd fel az **ügynök nevét** és a
   **Foundry-projekt végpontját**.
2. Add hozzá ezeket a repository titkos változóihoz (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. A föderált
   identitás csak a telepített ügynököt hívja meg; rendeld hozzá a **Foundry Agent Consumer**
   szerepkört az ügynök hatókörében, vagy projekt-hatókörben, ha több ügynököt tesztel. Nincs
   szüksége a fejlesztő **Foundry User** szerepkörére. Lásd: [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Az **Actions** lapon futtasd a **Hosztolt ügynökök smoke tesztje** munkafolyamatot, és válaszd ki a
   `tests_file` lecke megfelelő értékét, majd add meg a hozzá tartozó `agent_name` és
   `project_endpoint`.

## Katalógus → lecke → ügynök neve

| Katalógus | Lecke | Ügynök üzembe helyezése |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Bevezetés az AI-ügynökökbe](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Eszközhasználat](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Skálázható ügynökök üzembe helyezése](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Mely leckékhez tartozik smoke teszt?

A smoke tesztek azokra a leckékre vonatkoznak, amelyekben **üzembe helyezel egy ügynököt** amelynek szöveges válaszai
ismert tartalom alapján ellenőrizhetők. A fogalmi jellegű, csak helyben futó,
vagy nem determinisztikus kreatív kimenetet adó leckék szándékosan kimaradnak:

- **17. lecke (Helyi AI-ügynökök létrehozása)** teljes egészében a munkaállomásodon fut a
  Foundry Local, és nem **tesz** elérhetővé Foundry Responses végpontot, ezért ez a
  művelet nem alkalmazható rá. Ellenőrizd a notebook helyi futtatásával.
- A tervezési mintákkal és elmélettel foglalkozó leckék (02, 03, 06, 07, 09, 12) nem tartalmaznak egyetlen
  smoke tesztelhető, üzembe helyezhető ügynököt sem.

## Katalógusséma (gyors áttekintés)

Minden katalógus egy JSON-dokumentum, amelynek legfelső szintjén egy `tests` tömb található. Minden bejegyzés POST-kéréssel elküld
egy promptot, és ellenőrzi a választ:

| Mező | Jelentés |
|-------|---------|
| `id` | A naplóban megjelenített egyedi lépésazonosító. |
| `description` | Ember által könnyen érthető cél. |
| `prompt` | Az ügynöknek küldött üzenet. |
| `assertions.status` | Elvárt HTTP-állapotkód ((alapértelmezés: 200).). |
| `assertions.contains_any` | Akkor sikeres, ha a válasz tartalmazza ezek közül bármelyik részsztringet. |
| `assertions.contains_all` | Akkor sikeres, ha a válasz az összes részsztringet tartalmazza. |
| `assertions.contains_none` | Akkor sikeres, ha a válasz egyik részsztringet sem tartalmazza. |
| `save_response_id_as` | A válaszazonosító mentése egy későbbi, többfordulós lépéshez. |
| `use_previous_response_id` | Ennek a fordulónak az elküldése egy mentett válaszazonosítóhoz láncolva. |

Az ellenőrzések kis- és nagybetűtől független részsztring-ellenőrzések. Lásd a
[művelet dokumentációját](https://github.com/marketplace/actions/ai-smoke-test) a
teljes sémáért, beleértve a Foundry által kezelt beszélgetési erőforrásokat is.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->