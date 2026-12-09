# Kouřové testy agentů

Tato složka obsahuje **katalogy kouřových testů** pro agenty, které vytváříte v kurzu.
Kouřový test je levná a rychlá kontrola, zda **nasazený v Microsoft Foundry jako hostovaný
agent** je dostupný, odpovídá a řídí se nejzákladnějšími očekáváními ohledně promptů
Je to první kontrolní krok — nikoli náhrada za kompletní evaluační
postup, který se naučíte v [lekci 10](../10-ai-agents-production/README.md) a
[lekci 16](../16-deploying-scalable-agents/README.md).

Katalogy využívá [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action prostřednictvím [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
pracovního postupu.

## Jak spustit

1. **Nasaďte agenta z lekce** do Microsoft Foundry jako hostovaného agenta (viz
   lekci 16, kde najdete postup nasazení). Poznamenejte si **název agenta** a
   **koncový bod projektu Foundry**.
2. Přidejte tato tajná úložiště do repozitáře (Nastavení → Tajná úložiště a proměnné → Akce):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Federovaná
   identita pouze vyvolává nasazeného agenta; přiřaďte roli **Foundry Agent Consumer**
   v rozsahu agenta nebo projektu, pokud testuje několik agentů. Tato akce nevyžaduje
   roli vývojáře s názvem **Foundry User** role. Viz [řízení přístupu na základě rolí ve Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Na kartě **Actions** spusťte **Testování hostovaných agentů** a vyberte
   `tests_file` pro danou lekci, poté zadejte odpovídající `agent_name` a
   `project_endpoint`.

## Katalog → lekce → název agenta

| Katalog | Lekce | Nasadit agenta jako |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Úvod do AI agentů](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Používání nástrojů](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Nasazování škálovatelných agentů](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Které lekce mají kouřové testy?

Kouřové testy se používají u lekcí, v nichž **nasazujete agenta** jehož textové odpovědi lze
ověřit oproti známému obsahu. Lekce, které jsou koncepční, probíhají pouze lokálně
nebo vytvářejí nedeterministický kreativní výstup, jsou záměrně vynechány:

- **Lekce 17 (Vytváření lokálních AI agentů)** běží celá na vaší pracovní stanici s
  Foundry Local a **ne** zpřístupňuje koncový bod Foundry Responses, takže se na ni tato
  akce nevztahuje. Ověřte ji spuštěním notebooku lokálně.
- Lekce věnované návrhovým vzorům a teorii (02, 03, 06, 07, 09, 12) nedodávají jediného
  agenta, kterého by bylo možné nasadit a otestovat kouřovým testem.

## Schéma katalogu (stručný přehled)

Každý katalog je dokument JSON s polem `tests` na nejvyšší úrovni. Každá položka odešle požadavek POST
s jedním promptem a ověří odpověď:

| Pole | Význam |
|-------|---------|
| `id` | Jedinečný identifikátor kroku zobrazený v protokolu. |
| `description` | Účel popsaný srozumitelným jazykem. |
| `prompt` | Zpráva odeslaná agentovi. |
| `assertions.status` | Očekávaný stav HTTP (výchozí hodnota 200). |
| `assertions.contains_any` | Test projde, pokud odpověď obsahuje některý z těchto podřetězců. |
| `assertions.contains_all` | Test projde, pokud odpověď obsahuje všechny podřetězce. |
| `assertions.contains_none` | Test projde, pokud odpověď neobsahuje žádný z těchto podřetězců. |
| `save_response_id_as` | Uloží ID odpovědi pro pozdější krok s více tahy. |
| `use_previous_response_id` | Odešle tento tah navázaný na uložené ID odpovědi. |

Ověření kontrolují podřetězce bez rozlišení velikosti písmen. Viz
[dokumentaci akce](https://github.com/marketplace/actions/ai-smoke-test) s
úplným schématem včetně prostředků konverzací spravovaných Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->