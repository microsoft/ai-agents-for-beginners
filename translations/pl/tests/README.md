# Testy dymne agentów

## Testy regresyjne uruchamiacza notebooków

Uruchom `python -m unittest discover -s tests -p test_validate_notebooks.py` z
PowerShell dostępny w PATH. Te testy offline korzystają ze stubu interpretera i (`pwsh`) tymczasowych notebooków; nie uruchamiają komórek notebooka, nie korzystają z poświadczeń Azure
ani nie wymagają zależności kursu. Sprawdzają, czy wykonanie wymaga jawnego
zaufania i wyboru, a
nigdy nie uruchamia Pythona. Uruchamianie notebooka na żywo `-List` jest osobną czynnością i wymaga wcześniejszego sprawdzenia uruchamiacza oraz wybranych notebooków; zobacz
przewodnik dotyczący
weryfikacji [testów](../.agents/skills/testing-course-samples/SKILL.md).

## Testy dymne hostowanych agentów

Ten folder zawiera **katalogi testów dymnych** dla agentów tworzonych w ramach kursu.
Test dymny to szybki i tani test, który sprawdza, czy **wdrożony hostowany agent Microsoft Foundry
jest dostępny, odpowiada i przestrzega podstawowych** oczekiwań dotyczących promptu. To pierwszy etap — nie zastępuje pełnego potoku
ewaluacji omawianego na
Lekcji 10 [i](../10-ai-agents-production/README.md) Lekcji 16
[Katalogi są wykorzystywane przez](../16-deploying-scalable-agents/README.md).

akcję GitHub [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
za pośrednictwem przepływu pracy [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
.

## Jak uruchomić

1. **Wdróż agenta z lekcji** w Microsoft Foundry jako hostowanego agenta (zobacz
   Lekcję 16, w której opisano proces wdrażania). Zapisz **nazwę agenta** oraz adres
   **punktu końcowego projektu Foundry**.
2. Dodaj te sekrety repozytorium (Ustawienia → Sekrety i zmienne → Akcje):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Tożsamość federacyjna
   służy wyłącznie do wywoływania wdrożonego agenta; przypisz jej rolę **Foundry Agent Consumer**
   na poziomie agenta lub projektu, jeśli testuje kilku agentów. Nie
   potrzebuje roli **Foundry User** Zobacz [RBAC w Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Na karcie **Akcje** uruchom przepływ **Smoke-test hosted agents** dla danej lekcji, a następnie podaj pasujące
   `tests_file` dla lekcji oraz `agent_name` nazwę agenta z katalogu
   `project_endpoint`.

## Katalog → lekcja → nazwa agenta

| Katalog | Lekcja | Wdróż agenta jako |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Wprowadzenie do agentów AI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Korzystanie z narzędzi](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Wdrażanie skalowalnych agentów](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Które lekcje obejmują testy dymne?

Testy dymne dotyczą lekcji, w których **wdrażasz agenta** a jego odpowiedzi tekstowe można
sprawdzić pod kątem znanej treści. Celowo pominięto lekcje o charakterze teoretycznym, uruchamiane wyłącznie lokalnie
lub generujące niedeterministyczne, kreatywne treści:

- **Lekcja 17 (Tworzenie lokalnych agentów AI)** działa w całości na Twoim komputerze, korzystając z
  Foundry Local, i nie **udostępnia** punktu końcowego Foundry Responses, dlatego ta
  akcja nie ma zastosowania. Sprawdź działanie, uruchamiając notebook lokalnie.
- Lekcje dotyczące wzorców projektowych i teorii (02, 03, 06, 07, 09, 12) nie zawierają jednego
  agenta, którego można wdrożyć i poddać testom dymnym.

## Schemat katalogu (— skrócone omówienie)

Każdy katalog jest dokumentem JSON zawierającym tablicę najwyższego poziomu `tests` . Każdy wpis wysyła
jeden prompt i sprawdza odpowiedź:

| Pole | Znaczenie |
|-------|---------|
| `id` | Unikatowy identyfikator kroku wyświetlany w dzienniku. |
| `description` | Opis przeznaczenia dla użytkownika. |
| `prompt` | Wiadomość wysyłana do agenta. |
| `assertions.status` | Oczekiwany kod stanu HTTP ((domyślnie 200)). |
| `assertions.contains_any` | Zaliczenie, jeśli odpowiedź zawiera dowolny z tych podciągów. |
| `assertions.contains_all` | Zaliczenie, jeśli odpowiedź zawiera każdy z tych podciągów. |
| `assertions.contains_none` | Zaliczenie, jeśli odpowiedź nie zawiera żadnego z tych podciągów. |
| `save_response_id_as` | Zapisuje identyfikator odpowiedzi do wykorzystania w późniejszym kroku wieloturowym. |
| `use_previous_response_id` | Wysyła tę turę, łącząc ją z zapisanym identyfikatorem odpowiedzi. |

Sprawdzanie podciągów nie uwzględnia wielkości liter. Zobacz
[dokumentację akcji](https://github.com/marketplace/actions/ai-smoke-test) aby poznać
pełny schemat, obejmujący zasoby konwersacji zarządzane przez Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->