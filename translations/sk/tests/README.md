# Smoke testy agentov

## Regresné kontroly spúšťača notebookov

Spustite `python -m unittest discover -s tests -p test_validate_notebooks.py` s
PowerShell (`pwsh`) v premennej PATH. Tieto offline kontroly používajú náhradný interpret a
dočasné notebooky; nespúšťajú bunky notebookov, nepoužívajú poverenia Azure
ani nevyžadujú závislosti kurzu. Overujú, že spustenie vyžaduje výslovné
dôveryhodnosť a výber a zároveň `-List` nikdy nespustí Python. Spustenie notebooku naživo
je samostatné a pred ním treba najprv skontrolovať spúšťač a vybrané notebooky; pozrite si
sprievodcu [overením](../.agents/skills/testing-course-samples/SKILL.md).

## Smoke testy hosťovaných agentov

Tento priečinok obsahuje **katalógy smoke testov** pre agentov, ktorých vytvoríte v kurze.
Smoke test je lacná a rýchla kontrola, ktorá overí, či je **nasadený hosťovaný
agent Microsoft Foundry** dostupný, odpovedá a dodržiava najzákladnejšie očakávania týkajúce sa promptov
. Je to prvá kontrolná brána — nie náhrada za úplný hodnotiaci
postup, ktorý sa naučíte v [Lekcii 10](../10-ai-agents-production/README.md) a
[Lekcii 16](../16-deploying-scalable-agents/README.md).

Katalógy používa akcia [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action prostredníctvom [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
pracovného postupu.

## Ako spustiť

1. **Nasadiť agenta danej lekcie** do Microsoft Foundry ako hosťovaného agenta (pozrite si
   Lekciu 16, kde je opísaný postup nasadenia). Poznačte si **názov agenta** a koncový bod projektu
   **Foundry**.
2. Pridajte tieto tajomstvá úložiska (Nastavenia → Tajomstvá a premenné → Akcie):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Federovaná
   identita vyvoláva iba nasadeného agenta; priraďte rolu **Foundry Agent Consumer**
   v rozsahu agenta alebo v rozsahu projektu, ak testuje viacerých agentov. Nepotrebuje
   rolu vývojára **Foundry User** rola. Pozrite si [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Na karte **Actions** spustite **Smoke-test hosted agents** a vyberte
   `tests_file` pre danú lekciu a potom zadajte zodpovedajúci `agent_name` a
   `project_endpoint`.

## Katalóg → lekcia → názov agenta

| Katalóg | Lekcia | Nasadiť agenta ako |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Úvod do agentov AI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Používanie nástrojov](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentické RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Nasadzovanie škálovateľných agentov](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Ktoré lekcie majú smoke testy?

Smoke testy sa používajú pri lekciách, v ktorých **nasadíte agenta** ktorého textové odpovede možno
overiť voči známemu obsahu. Zámerne sa vynechávajú lekcie, ktoré sú koncepčné, prebiehajú iba lokálne
alebo vytvárajú nedeterministický kreatívny výstup:

- **Lekcia 17 (Vytváranie lokálnych agentov AI)** prebieha celá na vašej pracovnej stanici s
  Foundry Local a nesprístupňuje **žiadny** koncový bod Foundry Responses, takže táto
  akcia sa na ňu nevzťahuje. Overte ju spustením notebooku lokálne.
- Lekcie o návrhových vzoroch a teórii (02, 03, 06, 07, 09, 12) neobsahujú jedného
  agenta, ktorého by bolo možné nasadiť a otestovať smoke testom.

## Schéma katalógu (stručná referenčná príručka)

Každý katalóg je dokument JSON s poľom najvyššej úrovne typu `tests` pole. Každá položka odošle požiadavku POST s
jedným promptom a kontroluje odpoveď:

| Pole | Význam |
|-------|---------|
| `id` | Jedinečný identifikátor kroku zobrazený v protokole. |
| `description` | Účel opísaný zrozumiteľným jazykom. |
| `prompt` | Správa odoslaná agentovi. |
| `assertions.status` | Očakávaný stav HTTP (predvolená hodnota 200). |
| `assertions.contains_any` | Úspešné, ak odpoveď obsahuje niektorý z týchto podreťazcov. |
| `assertions.contains_all` | Úspešné, ak odpoveď obsahuje každý z týchto podreťazcov. |
| `assertions.contains_none` | Úspešné, ak odpoveď neobsahuje žiadny z týchto podreťazcov. |
| `save_response_id_as` | Uloží ID odpovede na použitie v neskoršom kroku s viacerými ťahmi. |
| `use_previous_response_id` | Odošle tento ťah nadviazaný na uložené ID odpovede. |

Kontroly podreťazcov nerozlišujú veľké a malé písmená. Pozrite si
[dokumentáciu akcie](https://github.com/marketplace/actions/ai-smoke-test) pre
úplnú schému vrátane konverzačných zdrojov spravovaných službou Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->