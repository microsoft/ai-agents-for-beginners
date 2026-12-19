---
name: testing-course-samples
description: Użyj, gdy poproszono o walidację, testowanie, testy dymne lub uruchomienie
  notatników i przykładów kodu z kursu w konfiguracji Microsoft Foundry / Azure OpenAI.
  Obejmuje konfigurację środowiska (.env, az login, pakiety), skrypt uruchamiający
  scripts/validate-notebooks.ps1, interpretowanie wyników PASS/FAIL oraz wskazanie
  lekcji wymagających dodatkowych zasobów (Azure AI Search, GitHub MCP, Foundry Local,
  Playwright).
---
# Testowanie przykładów kursu

Sprawdź, czy notatniki lekcji i przykłady kodu działają z aktywną
Microsoft Foundry / konfiguracją Azure OpenAI. Repozytorium zawiera program uruchamiający pod adresem
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) który
uruchamia każdy notatnik Pythona bez interfejsu graficznego i wyświetla zestawienie PASS/FAIL.

## Kiedy używać
- „Zweryfikuj wszystkie notatniki / i przykłady w mojej subskrypcji Azure”.
- „Przetestuj kurs po aktualizacji pakietów lub zmianie modeli”.
- „Które lekcje nadal przechodzą / lub nie przechodzą testów na żywo?”

Nie **używaj** tego do akcji GitHub AI Smoke Test (która weryfikuje *wdrożonych*
agentów hostowanych — zobacz [`tests/README.md`](../../../tests/README.md)). Ta umiejętność
uruchamia notatniki lokalnie.

## Wymagania wstępne (najpierw sprawdź)
Przed uruchomieniem Pythona lub instalacją zależności przejrzyj program uruchamiający i
zawartość każdego notatnika, który planujesz uruchomić. Użyj `-List` aby wyświetlić podgląd wyboru
bez uruchamiania Pythona. Nie uruchamiaj nieprzejrzanych gałęzi PR ani zmodyfikowanych klonów
w środowisku zawierającym poświadczenia.

1. **Python 3.12+** z zależnościami kursu: `python -m pip install -r requirements.txt`
   oraz wykonawcą: `python -m pip install nbconvert ipykernel`.
2. **`.env` w katalogu głównym repozytorium** (skopiuj z [`.env.example`](../../../../../.env.example)) z co najmniej:
   - `AZURE_AI_PROJECT_ENDPOINT` — endpoint projektu Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — wdrożenie, które nie jest przestarzałe (np. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) i `AZURE_OPENAI_DEPLOYMENT`
     w przypadku lekcji bezpośrednio wywołujących Azure OpenAI (Lekcja 06, 02-azure-openai, 14 handoff/pętla human-in-the-loop).
3. **`az login`** ukończone — przykłady uwierzytelniają się za pomocą `AzureCliCredential` (Entra ID, bez klucza).
4. Sprawdź, czy wdrożenie modelu istnieje:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Uruchamianie walidacji
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
Wykonanie bezpiecznie kończy się niepowodzeniem, jeśli brakuje `-TrustSelectedNotebooks` i wyboru
(`-Filter`, `-Only`lub `-All`). `-All` nie można łączyć z filtrami wyboru.
Filtry to wygodne selektory, a nie granice bezpieczeństwa; szerokie symbole wieloznaczne mogą
obejmować nowo dodane notatniki. Sprawdź wybraną zawartość, nie tylko nazwy plików.

Potwierdzenie zaufania **nie stanowi piaskownicy,**, kontroli podpisu ani gwarancji, że
notatnik jest bezpieczny. Kod notatnika działa z uprawnieniami użytkownika i może uzyskiwać dostęp do
plików, które może odczytywać (w tym `.env`), odziedziczonych zmiennych środowiskowych, zasobów sieciowych
i dostępnych poświadczeń Azure. Śledzony notatnik ani czyste drzewo Git
nie potwierdzają zaufania. Złośliwie zmodyfikowany program uruchamiający może usunąć własną blokadę.
Użyj zaufanego programu uruchamiającego i odrębnie wymuszonej izolacji bez poświadczeń ani
wrażliwych podłączonych zasobów, jeśli musisz sprawdzić lub uruchomić rzeczywiście niezaufany kod.

Skrypt zapisuje uruchomione kopie, dzienniki dla każdego notatnika oraz `results.json` do
`$env:TEMP\aiab-nbval` i kończy działanie, zwracając liczbę błędów.

Błędy przejściowe (limity HTTP 429 współdzielonej subskrypcji, sporadyczne problemy z
`AzureCliCredential` tokenem lub przekroczenie limitu czasu) są ponawiane automatycznie
(`-Retries`, domyślnie 2 razy, z `-RetryDelaySeconds` opóźnieniem, domyślnie 20). Jeśli
wdrożenie modelu regularnie zwraca 429, sprawdź limit przydziału TPM GlobalStandard
— zwiększenie pojemności pojedynczego (`az cognitiveservices usage list -l <region>`) wdrożenia nie pomoże, gdy
limit przydziału *subskrypcji* został wyczerpany.

## Interpretowanie wyników
- `PASS` — notatnik został uruchomiony od początku do końca bez błędów komórek.
- `FAIL` — wyświetlany jest pierwszy `*Error` / `*Exception` wiersz; otwórz odpowiadający mu
  `log_*.txt` w katalogu wyjściowym, aby zobaczyć pełny ślad stosu.
- Niepowodzenie pojedynczego notatnika jest ograniczone przez `-Timeout` (na komórkę), więc zawieszona komórka
  human-in-the-loop zostanie zgłoszona jako `StdinNotImplementedError` zamiast zawieszać działanie.

## Lekcje wymagające dodatkowych zasobów (oczekuje się, że zakończą się niepowodzeniem bez nich)
| Lekcja | Dodatkowe wymaganie |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, klucz) — ma ścieżkę awaryjną działającą w pamięci |
| 11 MCP / GitHub | serwer GitHub MCP + PAT |
| 13 memory (cognee) | `cognee` skonfigurowane z dostawcą modelu |
| 15 browser-use | zainstalowane przeglądarki Playwright (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | środowisko uruchomieniowe Foundry Local + pobrany model Qwen (lokalnie, bez chmury) |
| `*-dotnet-*` notatniki | jądro .NET Interactive (domyślnie wykluczone; użyj `-IncludeDotnet`) |

## Raportowanie
Podsumuj wyniki w tabeli PASS/FAIL pogrupowanej według lekcji. Oddziel rzeczywiste regresje
(w kodzie/od błędów konfiguracji do naprawienia) i braków w środowisku (braku Search/Foundry Local/PAT),
oraz podaj niepowodzenie `log_*.txt` dla każdego rzeczywistego błędu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->