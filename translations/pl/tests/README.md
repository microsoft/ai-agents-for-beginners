# Testy dymne agentów

Ten folder zawiera **katalogi testów dymnych** dla agentów tworzonych w ramach kursu.
Test dymny to tani i szybki test sprawdzający, czy **wdrożony i hostowany w Microsoft Foundry
agent** jest osiągalny, odpowiada i stosuje się do najbardziej podstawowych
oczekiwań dotyczących promptu. To pierwszy etap weryfikacji — nie zastępuje pełnego procesu ewaluacji
którego uczysz się w [Lekcji 10](../10-ai-agents-production/README.md) oraz
[Lekcji 16](../16-deploying-scalable-agents/README.md).

Katalogi są wykorzystywane przez [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action za pośrednictwem [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
workflow.

## Jak uruchomić

1. **Wdróż agenta z lekcji** w Microsoft Foundry jako hostowanego agenta (zob.
   Lekcja 16, gdzie opisano proces wdrażania agentów). Zapisz **nazwę agenta** i
   **punkt końcowy projektu Foundry**.
2. Dodaj te sekrety repozytorium (Ustawienia → Sekrety i zmienne → Akcje):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Tożsamość federacyjna
   wywołuje jedynie wdrożonego agenta; przypisz rolę **Foundry Agent Consumer**
   w zakresie agenta lub projektu, jeśli testuje kilka agentów. Nie
   potrzebuje roli **Foundry User** Zob. [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Na karcie **Actions** uruchom **Smoke-test hosted agents** i wybierz
   `tests_file` odpowiednią dla danej lekcji, a następnie podaj pasującą `agent_name` i
   `project_endpoint`.

## Katalog → lekcja → nazwa agenta

| Katalog | Lekcja | Wdrażaj agenta jako |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Wprowadzenie do agentów AI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Używanie narzędzi](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Wdrażanie skalowalnych agentów](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Które lekcje mają testy dymne?

Testy dymne dotyczą lekcji, w których **wdrażasz agenta** odpowiadającego tekstem, który można
porównać ze znaną treścią. Celowo pominięto lekcje o charakterze koncepcyjnym, wykonywane wyłącznie lokalnie
lub generujące niedeterministyczne, kreatywne wyniki:

- **Lekcja 17 (Tworzenie lokalnych agentów AI)** działa w całości na Twoim komputerze przy użyciu
  Foundry Local i nie **udostępnia** punktu końcowego Foundry Responses, więc ta
  akcja nie ma zastosowania. Sprawdź działanie, uruchamiając notebook lokalnie.
- Lekcje poświęcone wzorcom projektowym i teorii (02, 03, 06, 07, 09, 12) nie zawierają jednego
  agenta, którego można wdrożyć i poddać testowi dymnemu.

## Schemat katalogu (— skrócony opis)

Każdy katalog to dokument JSON zawierający tablicę `tests` na najwyższym poziomie. Każdy wpis wysyła żądanie POST z
jednym promptem i sprawdza odpowiedź:

| Pole | Znaczenie |
|-------|---------|
| `id` | Unikalny identyfikator kroku wyświetlany w dzienniku. |
| `description` | Opis przeznaczenia dla użytkownika. |
| `prompt` | Wiadomość wysyłana do agenta. |
| `assertions.status` | Oczekiwany status HTTP ((domyślnie 200).). |
| `assertions.contains_any` | Zaliczenie, jeśli odpowiedź zawiera dowolny z tych podciągów. |
| `assertions.contains_all` | Zaliczenie, jeśli odpowiedź zawiera każdy z tych podciągów. |
| `assertions.contains_none` | Zaliczenie, jeśli odpowiedź nie zawiera żadnego z tych podciągów. |
| `save_response_id_as` | Zapisuje identyfikator odpowiedzi do późniejszego kroku wieloturowego. |
| `use_previous_response_id` | Wysyła tę turę, łącząc ją z zapisanym identyfikatorem odpowiedzi. |

Asercje to niewrażliwe na wielkość liter sprawdzenia podciągów. Zobacz
[dokumentację akcji](https://github.com/marketplace/actions/ai-smoke-test) — znajdziesz tam
pełny schemat, w tym zasoby konwersacji zarządzane przez Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->