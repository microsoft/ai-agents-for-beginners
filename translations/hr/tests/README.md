# Brzi testovi agenata

## Regresijske provjere pokretača bilježnica

Pokrenite `python -m unittest discover -s tests -p test_validate_notebooks.py` s
PowerShell (`pwsh`) dostupnim putem PATH-a. Ove izvanmrežne provjere koriste lažni interpreter i
privremene bilježnice; ne izvršavaju ćelije bilježnice, ne koriste vjerodajnice za Azure
niti zahtijevaju ovisnosti kolegija. Provjeravaju da izvršavanje zahtijeva izričito
povjerenje i odabir, dok `-List` nikad ne pokreće Python. Izvršavanje bilježnica uživo
zasebno je i zahtijeva prethodni pregled pokretača i odabranih bilježnica; pogledajte
vodič za [validaciju](../.agents/skills/testing-course-samples/SKILL.md).

## Brzi testovi agenata na hostiranim okruženjima

Ova mapa sadrži **kataloge brzih testova** za agente koje izradite u sklopu kolegija.
Brzi test je jeftina i brza provjera kojom se utvrđuje je li **implementirani hostani Microsoft Foundryjev
agent** dostupan, odgovara i slijedi najosnovnija očekivanja u vezi s promptom
odnosno prvi je kontrolni korak — nije zamjena za cjelokupni postupak
evaluacije koji učite u [Lekciji 10](../10-ai-agents-production/README.md) i
[Lekciji 16](../16-deploying-scalable-agents/README.md).

Kataloge upotrebljava GitHubova radnja [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
putem GitHubove radnje [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
radnog tijeka.

## Kako pokrenuti

1. **Implementirajte agent iz lekcije** u Microsoft Foundry kao hostanog agenta (pogledajte
   Lekciju 16 za tijek rada implementacije). Zabilježite **naziv agenta** i krajnju točku projekta
   **Foundry**.
2. Dodajte ove tajne repozitorija (Postavke → Tajne i varijable → Radnje):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Federirani
   identitet poziva samo implementiranog agenta; dodijelite ulogu **Foundry Agent Consumer**
   na razini agenta ili na razini projekta ako testira više agenata. Nije mu
   potrebna uloga razvojnog inženjera **Foundry User** . Pogledajte [RBAC za Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Na kartici **Actions** pokrenite tijek rada **Brzi test hostanih agenata** i odaberite
   `tests_file` za lekciju, a zatim unesite odgovarajuće `agent_name` i
   `project_endpoint`.

## Katalog → lekcija → naziv agenta

| Katalog | Lekcija | Implementiraj agenta kao |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Uvod u AI agente](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Upotreba alata](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentski RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Implementacija skalabilnih agenata](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Koje lekcije imaju brze testove?

Brzi testovi primjenjuju se na lekcije u kojima **implementirate agenta** čiji se tekstualni odgovori mogu
provjeriti u odnosu na poznati sadržaj. Namjerno su izuzete lekcije koje su konceptualne, izvode se samo lokalno
ili daju nedeterminističke kreativne rezultate:

- **Lekcija 17 (Izrada lokalnih AI agenata)** izvodi se u cijelosti na vašoj radnoj stanici s
  Foundry Local i ne izlaže **krajnju točku** Foundry Responses, pa se ova
  radnja ne primjenjuje. Provjerite je lokalnim pokretanjem bilježnice.
- Lekcije o obrascima dizajna i teoriji (02, 03, 06, 07, 09, 12) ne isporučuju jedan
  agent koji se može implementirati i testirati brzim testom.

## Shema kataloga (kratki pregled)

Svaki je katalog JSON dokument s poljem najviše razine koje sadrži `tests` niz. Svaki unos šalje POST zahtjev
s jednim promptom i provjerava odgovor:

| Polje | Značenje |
|-------|---------|
| `id` | Jedinstveni identifikator koraka koji se ispisuje u zapisniku. |
| `description` | Svrha opisana razumljivim jezikom. |
| `prompt` | Poruka poslana agentu. |
| `assertions.status` | Očekivani HTTP status (zadana vrijednost 200). |
| `assertions.contains_any` | Prolazi ako odgovor sadrži bilo koji od ovih podnizova. |
| `assertions.contains_all` | Prolazi ako odgovor sadrži svaki podniz. |
| `assertions.contains_none` | Prolazi ako odgovor ne sadrži nijedan od ovih podnizova. |
| `save_response_id_as` | Pohranjuje ID odgovora za kasniji korak s više izmjena. |
| `use_previous_response_id` | Šalje ovaj potez povezan sa spremljenim ID-jem odgovora. |

Provjere podnizova ne razlikuju velika i mala slova. Pogledajte
[dokumentaciju radnje](https://github.com/marketplace/actions/ai-smoke-test) za
cjelovitu shemu, uključujući resurse razgovora kojima upravlja Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->