# Smoke testy agentů

## Regresní kontroly spouštěče notebooků

Spusťte `python -m unittest discover -s tests -p test_validate_notebooks.py` pomocí
PowerShell (`pwsh`) v PATH. Tyto offline kontroly používají náhradní interpret a
dočasné notebooky; nespouštějí buňky notebooků, nepoužívají přihlašovací údaje Azure
ani nevyžadují závislosti kurzu. Ověřují, že spuštění vyžaduje výslovné
schválení a výběr, zatímco `-List` nikdy nespouští Python. Spouštění živých notebooků
je samostatné a vyžaduje nejprve kontrolu spouštěče a vybraných notebooků; viz
průvodce [ověřením](../.agents/skills/testing-course-samples/SKILL.md).

## Smoke testy hostovaných agentů

Tato složka obsahuje **katalogy smoke testů** pro agenty, které vytváříte v kurzu.
Smoke test je rychlá a nenákladná kontrola, zda **nasazený hostovaný agent Microsoft Foundry
je** dostupný, odpovídá a dodržuje nejzákladnější očekávání týkající se promptů
očekávání. Jde o první kontrolní bránu — nikoli náhradu úplného evaluačního
postupu, který se naučíte v [lekci 10](../10-ai-agents-production/README.md) a
[lekci 16](../16-deploying-scalable-agents/README.md).

Katalogy používá [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action prostřednictvím [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
workflow.

## Jak spouštět

1. **Nasaďte agenta z lekce** do Microsoft Foundry jako hostovaného agenta (viz
   lekci 16, kde je popsán postup nasazení). Poznamenejte si **název agenta** a
   **koncový bod projektu Foundry**.
2. Přidejte tato tajemství úložiště (Nastavení → Tajné klíče a proměnné → Akce):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Federovaná
   identita pouze volá nasazeného agenta; přiřaďte roli **Foundry Agent Consumer**
   v rozsahu agenta, případně v rozsahu projektu, pokud testuje několik agentů. Nepotřebuje
   roli vývojáře **Foundry User** . Viz [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Na kartě **Actions** spusťte **Smoke-test hosted agents** a vyberte
   `tests_file` katalog `agent_name` název agenta
   `project_endpoint`.

## Katalog → lekce → název agenta

| Katalog | Lekce | Nasadit agenta jako |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Úvod do AI agentů](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Použití nástrojů](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Nasazování škálovatelných agentů](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Které lekce mají smoke testy?

Smoke testy se používají u lekcí, ve kterých **nasadíte agenta** jehož textové odpovědi lze
ověřovat podle známého obsahu. Záměrně jsou vyloučeny lekce, které jsou teoretické, spouštějí se pouze lokálně
nebo vytvářejí nedeterministický kreativní výstup:

- **Lekce 17 (Vytváření lokálních AI agentů)** běží výhradně na vaší pracovní stanici s
  Foundry Local a nezpřístupňuje **žádný** koncový bod Foundry Responses, takže tato
  akce se na ni nevztahuje. Ověřte ji spuštěním notebooku lokálně.
- Lekce o návrhových vzorech a teorii (02, 03, 06, 07, 09, 12) neobsahují jediného
  agenta, kterého by bylo možné nasadit a otestovat smoke testem.

## Schéma katalogu (stručný přehled)

Každý katalog je dokument JSON s kořenovým `tests` polem. Každá položka odešle požadavek metodou POST
s jedním promptem a ověří odpověď:

| Pole | Význam |
|-------|---------|
| `id` | Jedinečný identifikátor kroku zobrazený v protokolu. |
| `description` | Účel popsaný srozumitelným jazykem. |
| `prompt` | Zpráva odeslaná agentovi. |
| `assertions.status` | Očekávaný stav HTTP (výchozí hodnota 200). |
| `assertions.contains_any` | Úspěch, pokud odpověď obsahuje některý z těchto podřetězců. |
| `assertions.contains_all` | Úspěch, pokud odpověď obsahuje všechny podřetězce. |
| `assertions.contains_none` | Úspěch, pokud odpověď neobsahuje žádný z těchto podřetězců. |
| `save_response_id_as` | Uloží ID odpovědi pro pozdější krok s více tahy. |
| `use_previous_response_id` | Odešle tento tah navázaný na uložené ID odpovědi. |

Ověření kontrolují podřetězce bez ohledu na velikost písmen. Viz
[dokumentace akce](https://github.com/marketplace/actions/ai-smoke-test) obsahující
úplné schéma včetně prostředků konverzace spravovaných službou Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->