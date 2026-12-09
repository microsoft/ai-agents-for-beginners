# Dymové testy agentov

Tento priečinok obsahuje **katalógy dymových testov** pre agentov, ktorých vytvoríte v kurze.
Dymový test je nenáročná a rýchla kontrola, či **nasadený hostovaný v Microsoft Foundry
agent** je dostupný, odpovedá a dodržiava svoje najzákladnejšie promptové
očakávania. Je to prvá brána — nie náhrada za úplný hodnotiaci
kanál, ktorý sa naučíte v [Lekcii 10](../10-ai-agents-production/README.md) a
[Lekcii 16](../16-deploying-scalable-agents/README.md).

Katalógy používa [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
akcia GitHub Actions prostredníctvom [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
workflow.

## Ako spustiť

1. **Nasaďte agenta z lekcie** do Microsoft Foundry ako hostovaného agenta (pozrite si
   Lekciu 16, kde nájdete postup nasadenia). Poznačte si **názov agenta** a váš
   **koncový bod projektu Foundry**.
2. Pridajte tieto tajné hodnoty úložiska (Nastavenia → Tajné hodnoty a premenné → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Federovaná
   identita iba vyvoláva nasadeného agenta; priraďte jej rolu **Foundry Agent Consumer**
   na úrovni agenta alebo projektu, ak testuje niekoľko agentov. Nepotrebuje
   rolu vývojára **Foundry User** . Pozrite si [RBAC Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Na karte **Actions** spustite **Testovanie hostovaných agentov** a vyberte
   `tests_file` pre danú lekciu, potom zadajte zodpovedajúci `agent_name` a
   `project_endpoint`.

## Katalóg → lekcia → názov nasadeného agenta

| Katalóg | Lekcia | Nasadiť agenta ako |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Úvod do agentov AI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Používanie nástrojov](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Nasadzovanie škálovateľných agentov](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Ktoré lekcie majú dymové testy?

Dymové testy sa používajú pri lekciách, v ktorých **nasadíte agenta** ktorého textové odpovede možno
porovnať so známym obsahom. Zámerne sú vynechané lekcie, ktoré sú teoretické, prebiehajú iba lokálne
alebo vytvárajú nedeterministický kreatívny výstup:

- **Lekcia 17 (Vytváranie lokálnych agentov AI)** beží celá na vašej pracovnej stanici pomocou
  Foundry Local a nesprístupňuje **žiadny** koncový bod Foundry Responses, takže táto
  akcia sa na ňu nevzťahuje. Overte ju spustením notebooku lokálne.
- Lekcie o návrhových vzoroch a teórii (02, 03, 06, 07, 09, 12) neobsahujú jedného
  agenta, ktorého by bolo možné nasadiť a otestovať.

## Schéma katalógu (stručná referencia)

Každý katalóg je dokument JSON s poľom najvyššej úrovne typu `tests` pole. Každá položka odošle požiadavku POST s
jedným promptom a overí odpoveď:

| Pole | Význam |
|-------|---------|
| `id` | Jedinečný identifikátor kroku zobrazený v protokole. |
| `description` | Účel zrozumiteľný pre človeka. |
| `prompt` | Správa odoslaná agentovi. |
| `assertions.status` | Očakávaný stav HTTP (predvolene 200). |
| `assertions.contains_any` | Test je úspešný, ak odpoveď obsahuje aspoň jeden z týchto podreťazcov. |
| `assertions.contains_all` | Test je úspešný, ak odpoveď obsahuje každý z týchto podreťazcov. |
| `assertions.contains_none` | Test je úspešný, ak odpoveď neobsahuje žiadny z týchto podreťazcov. |
| `save_response_id_as` | Uloží ID odpovede na použitie v neskoršom kroku s viacerými ťahmi. |
| `use_previous_response_id` | Odošle tento ťah nadväzujúci na uložené ID odpovede. |

Overenia kontrolujú podreťazce bez rozlišovania veľkých a malých písmen. Pozrite si
[dokumentáciu akcie](https://github.com/marketplace/actions/ai-smoke-test) kde nájdete
úplnú schému vrátane konverzačných prostriedkov spravovaných Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->