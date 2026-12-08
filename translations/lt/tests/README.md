# Agentų dūmų testai

Šiame aplanke yra **dūmų testų katalogai** kursuose kuriamiems agentams.
Dūmų testas – nebrangus ir greitas patikrinimas, ar **įdiegtas Microsoft Foundry priglobtas
agentas** pasiekiamas, atsako ir laikosi pagrindinių raginimo
lūkesčių. Tai pirmasis patikros etapas, o ne viso vertinimo
proceso, kurį išmoksite per [10 pamoką](../10-ai-agents-production/README.md) ir
[16 pamoką](../16-deploying-scalable-agents/README.md).

Katalogus naudoja [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action per [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
darbo eigą.

## Kaip paleisti

1. **Įdiekite pamokos agentą** į Microsoft Foundry kaip priglobtą agentą (žr.
   16 pamokoje pateikiamą diegimo darbo eigą). Atkreipkite dėmesį į **agento pavadinimą** ir savo
   **Foundry projekto galinį punktą**.
2. Įtraukite šias saugyklos paslaptis (Parametrai → Paslaptys ir kintamieji → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Federuotoji
   tapatybė tik iškviečia įdiegtą agentą; priskirkite vaidmenį **Foundry Agent Consumer**
   agento aprėptyje arba projekto aprėptyje, jei tikrinami keli agentai. Jai
   nereikia kūrėjo **Foundry User** vaidmens. Žr. [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Skirtuke **Actions** paleiskite **Smoke-test hosted agents** ir pasirinkite
   `tests_file` pamokai skirtą agentą, tada pateikite atitinkamą `agent_name` ir
   `project_endpoint`.

## Katalogas → pamoka → agento pavadinimas

| Katalogas | Pamoka | Įdiegti agentą kaip |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Įvadas į DI agentus](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Įrankių naudojimas](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentinė RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Keičiamo mastelio agentų diegimas](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Kuriose pamokose yra dūmų testai?

Dūmų testai taikomi pamokoms, kuriose **įdiegiate agentą** kurio tekstinius atsakymus galima
patikrinti pagal žinomą turinį. Pamokos, kurios yra teorinės arba vykdomos tik lokaliai,
arba kuriose generuojamas nedeterministinis kūrybinis turinys, sąmoningai neįtrauktos:

- **17 pamoka (Vietinių DI agentų kūrimas)** vykdoma tik jūsų darbo stotyje naudojant
  Foundry Local ir **ne** pateikia Foundry Responses galinio punkto, todėl šis
  veiksmas netaikomas. Patikrinkite jį paleisdami bloknotą lokaliai.
- Dizaino šablonų ir teorijos pamokose (02, 03, 06, 07, 09, 12) nepristatomas vienas
  įdiegiamas agentas dūmų testui atlikti.

## Katalogo schema (trumpai)

Kiekvienas katalogas yra JSON dokumentas, kurio aukščiausio lygio elementas yra `tests` masyvas. Kiekvienas įrašas siunčia POST užklausą
su vienu raginimu ir patikrina atsakymą:

| Laukas | Reikšmė |
|-------|---------|
| `id` | Unikalus veiksmo identifikatorius, rodomas žurnale. |
| `description` | Žmogui suprantama paskirtis. |
| `prompt` | Agentui siunčiamas pranešimas. |
| `assertions.status` | Tikėtinas HTTP būsenos kodas (numatytoji reikšmė – 200). |
| `assertions.contains_any` | Pavyksta, jei atsakyme yra bent viena iš šių poeilučių. |
| `assertions.contains_all` | Pavyksta, jei atsakyme yra visos šios poeilutės. |
| `assertions.contains_none` | Pavyksta, jei atsakyme nėra nė vienos iš šių poeilučių. |
| `save_response_id_as` | Išsaugoti atsakymo ID vėlesniam kelių ėjimų veiksmui. |
| `use_previous_response_id` | Siųsti šį ėjimą susietą su išsaugotu atsakymo ID. |

Tikrinama, ar atsakyme yra nurodytos poeilutės, neatsižvelgiant į raidžių registrą. Žr.
[veiksmo dokumentaciją](https://github.com/marketplace/actions/ai-smoke-test) kurioje pateikiama
visa schema, įskaitant Foundry valdomus pokalbių išteklius.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->