# Dimni testovi za agente

Ova mapa sadrži **kataloge dimnih testova** za agente koje izrađujete tijekom tečaja.
Dimni test je jeftina, brza provjera je li **hostani agent u usluzi Microsoft Foundry**
dostupan, odgovara li i slijedi li najosnovnija očekivanja
u vezi s promptom. To je prva kontrolna točka — a ne zamjena za cjelokupni evaluacijski
tijek rada koji ćete upoznati u [lekciji 10](../10-ai-agents-production/README.md) i
[lekciji 16](../16-deploying-scalable-agents/README.md).

Kataloge koristi GitHub Action [Dimni test za AI](https://github.com/marketplace/actions/ai-smoke-test)
putem tijeka rada [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml).


## Kako pokrenuti

1. **Implementirajte agenta iz lekcije** u Microsoft Foundry kao hostanog agenta (pogledajte
   lekciju 16 za tijek rada implementacije). Zabilježite **naziv agenta** i **krajnju točku
   projekta Foundry**.
2. Dodajte tajne ovog repozitorija (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Udruženi
   identitet poziva samo implementiranog agenta; dodijelite mu ulogu **Foundry Agent Consumer**
   na razini agenta ili na razini projekta ako testira više agenata. Nije mu potrebna
   uloga razvojnog inženjera **Foundry User**. Pogledajte [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Na kartici **Actions** pokrenite **Dimno testiranje hostanih agenata** i odaberite
   `tests_file` za lekciju, a zatim navedite odgovarajući `agent_name` i
   `project_endpoint`.

## Katalog → lekcija → naziv agenta

| Katalog | Lekcija | Implementirajte agenta pod nazivom |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Uvod u AI agente](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Korištenje alata](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Implementacija skalabilnih agenata](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Koje lekcije imaju dimne testove?

Dimni testovi primjenjuju se na lekcije u kojima **implementirate agenta** čije se tekstne odgovore može
provjeriti prema poznatom sadržaju. Namjerno su isključene lekcije koje su konceptualne, izvode se samo lokalno
ili daju nedeterminističke kreativne rezultate:

- **Lekcija 17 (Izrada lokalnih AI agenata)** izvodi se u cijelosti na vašoj radnoj stanici uz
  Foundry Local i ne izlaže krajnju točku Foundry Responses, pa se ova
  akcija ne primjenjuje. Provjerite je pokretanjem bilježnice lokalno.
- Lekcije o obrascima dizajna i teoriji (02, 03, 06, 07, 09, 12) ne isporučuju nijednog
  agenta koji se može implementirati i podvrgnuti dimnom testu.

## Shema kataloga (kratki pregled)

Svaki je katalog JSON dokument s poljem najviše razine `tests`. Svaki unos šalje zahtjev POST
s jednim promptom i provjerava odgovor:

| Polje | Značenje |
|-------|---------|
| `id` | Jedinstveni identifikator koraka koji se ispisuje u zapisniku. |
| `description` | Svrha opisana razumljivim jezikom. |
| `prompt` | Poruka poslana agentu. |
| `assertions.status` | Očekivani HTTP status (zadano je 200). |
| `assertions.contains_any` | Prolaz ako odgovor sadrži bilo koji od ovih podnizova. |
| `assertions.contains_all` | Prolaz ako odgovor sadrži svaki od ovih podnizova. |
| `assertions.contains_none` | Prolaz ako odgovor ne sadrži nijedan od ovih podnizova. |
| `save_response_id_as` | Pohranjuje ID odgovora za kasniji korak s više izmjena. |
| `use_previous_response_id` | Šalje ovaj korak povezan sa spremljenim ID-jem odgovora. |

Provjere su neosjetljive na velika i mala slova te traže podnizove. Pogledajte
[dokumentaciju akcije](https://github.com/marketplace/actions/ai-smoke-test) za
cijelu shemu, uključujući resurse razgovora kojima upravlja Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->