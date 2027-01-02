# Agentų dūminiai testai

## Užrašinių vykdyklės regresijos patikros

Vykdykite `python -m unittest discover -s tests -p test_validate_notebooks.py` su
PowerShell (`pwsh`) PATH aplinkos kintamajame. Šiose neprisijungus atliekamose patikrose naudojamas imitacinis interpretatorius ir
laikinos užrašinės; jų langeliai nevykdomi, Azure kredencialai nenaudojami,
ir kurso priklausomybių nereikia. Patikrinama, kad vykdymui reikia aiškaus
patikimumo ir pasirinkimo, o `-List` Python niekada nepaleidžiamas. Tiesioginis užrašinės vykdymas
yra atskiras; pirmiausia reikia peržiūrėti vykdyklę ir pasirinktas užrašines; žr.
šį [patvirtinimo vadovą](../.agents/skills/testing-course-samples/SKILL.md).

## Priglobtų agentų dūminiai testai

Šiame aplanke yra **dūminių testų katalogai** agentams, kuriuos sukursite kurso metu.
Dūminis testas yra pigi ir greita patikra, ar **įdiegtas Microsoft Foundry priglobtas
agentas** pasiekiamas, atsako ir laikosi pačių pagrindinių raginimo
lūkesčių. Tai pirmasis patikros etapas, o ne visavertis pakaitalas vertinimo
procesui, kurį išmoksite per [10 pamoką](../10-ai-agents-production/README.md) ir
[16 pamoką](../16-deploying-scalable-agents/README.md).

Katalogus naudoja [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
„GitHub Action“ per [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
darbo eigą.

## Kaip vykdyti

1. **Įdiekite pamokos agentą** į Microsoft Foundry kaip priglobtą agentą (žr.
   16 pamokos diegimo darbo eigą). Atkreipkite dėmesį į **agento pavadinimą** ir savo
   **Foundry projekto galinį tašką**.
2. Įtraukite šias saugyklos paslaptis (Nustatymai → Paslaptys ir kintamieji → Veiksmai):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Federuotoji
   tapatybė tik iškviečia įdiegtą agentą; priskirkite vaidmenį **Foundry Agent Consumer**
   agento aprėpties lygiu arba projekto aprėpties lygiu, jei tikrina kelis agentus. Jai nereikia kūrėjo
   vaidmens **Foundry User** vaidmens. Žr. [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Skirtuke **Actions** paleiskite **Smoke-test hosted agents** ir pasirinkite
   `tests_file` pamokai skirtą, tada pateikite atitinkamą `agent_name` ir
   `project_endpoint`.

## Katalogas → pamoka → agento pavadinimas

| Katalogas | Pamoka | Įdiegti agentą kaip |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Įvadas į AI agentus](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Įrankių naudojimas](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentinė RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Keičiamo mastelio agentų diegimas](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Kuriose pamokose yra dūminių testų?

Dūminiai testai taikomi toms pamokoms, kuriose **įdiegiate agentą** kurio tekstinius atsakymus galima
patikrinti pagal žinomą turinį. Pamokos, kurios yra teorinės, vykdomos tik lokaliai
arba sukuria neapibrėžtą kūrybinį rezultatą, sąmoningai neįtrauktos:

- **17 pamoka (Vietinių AI agentų kūrimas)** vykdoma tik jūsų darbo stotyje naudojant
  Foundry Local ir nepateikia **jokio** Foundry Responses galinio taško, todėl šis
  veiksmas netaikomas. Patvirtinkite tai vykdydami užrašinę lokaliai.
- Projektavimo šablonų ir teorijos pamokos (02, 03, 06, 07, 09, 12) nepateikia vieno
  įdiegiamo agento dūminiam testui atlikti.

## Katalogo schema (trumpa atmintinė)

Kiekvienas katalogas yra JSON dokumentas su aukščiausio lygio `tests` masyvu. Kiekvienas įrašas siunčia POST užklausą su
vienu raginimu ir tikrina atsakymą:

| Laukas | Reikšmė |
|-------|---------|
| `id` | Unikalus žingsnio identifikatorius, užrašomas žurnale. |
| `description` | Žmogui suprantama paskirtis. |
| `prompt` | Agentui siunčiamas pranešimas. |
| `assertions.status` | Tikėtinas HTTP būsenos kodas ((numatytoji reikšmė – 200)). |
| `assertions.contains_any` | Pavyksta, jei atsakyme yra bent viena iš šių poeilučių. |
| `assertions.contains_all` | Pavyksta, jei atsakyme yra visos šios poeilutės. |
| `assertions.contains_none` | Pavyksta, jei atsakyme nėra nė vienos iš šių poeilučių. |
| `save_response_id_as` | Išsaugomas atsakymo ID vėlesniam kelių ėjimų veiksmui. |
| `use_previous_response_id` | Siųsti šį ėjimą susietą su išsaugotu atsakymo ID. |

Tikrinimo sąlygos ieško poeilučių neatsižvelgdamos į raidžių dydį. Žr.
[veiksmo dokumentaciją](https://github.com/marketplace/actions/ai-smoke-test) kurioje pateikta
visa schema, įskaitant Foundry valdomus pokalbių išteklius.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->