# AGENTS.md

## Przegląd projektu

To repozytorium zawiera „AI Agents for Beginners” — kompleksowy kurs edukacyjny uczący wszystkiego, co niezbędne do tworzenia agentów AI. Kurs składa się z 18 lekcji (o numerach 00–18) obejmujących podstawy, wzorce projektowe, frameworki, wdrażanie produkcyjne, agentów lokalnych/działających na urządzeniu oraz bezpieczeństwo agentów AI.

**Kluczowe technologie:**
- Python 3.12+
- Notatniki Jupyter do interaktywnej nauki
- Frameworki AI: Microsoft Agent Framework (MAF)
- Platforma chmurowa: Microsoft Foundry i Microsoft Foundry Agent Service

**Architektura:**
- Struktura oparta na lekcjach (katalogi 00–18)
- Każda lekcja zawiera: dokumentację README, przykłady kodu (notatniki Jupyter)i obrazy
- Obsługa wielu języków za pomocą zautomatyzowanego systemu tłumaczeń
- Notatniki Python w ramach lekcji, korzystające głównie z Microsoft Agent Framework w przykładach chmurowych, z wyjątkami zależnymi od dostawcy i lokalnego środowiska uruchomieniowego

## Polecenia konfiguracyjne

### Wymagania wstępne
- Python 3.12 lub nowszy
- Subskrypcja Azure (dla Microsoft Foundry)
- Zainstalowany i uwierzytelniony Azure CLI (`az login`)

### Konfiguracja początkowa

1. **Sklonuj repozytorium lub utwórz jego fork:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Utwórz i aktywuj wirtualne środowisko Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Zainstaluj zależności:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Skonfiguruj zmienne środowiskowe:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Wymagane zmienne środowiskowe

Dla **Microsoft Foundry** (Wymagane):
- `AZURE_AI_PROJECT_ENDPOINT` — punkt końcowy projektu Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` — nazwa wdrożenia modelu (np. gpt-5-mini)

W przypadku **opcjonalnej integracji wyszukiwania w lekcji 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` — Foundry IQ (Azure AI Search) — punkt końcowy usługi
- `AZURE_SEARCH_API_KEY` — klucz zapytania dla istniejącego indeksu. Notatnik Python z lekcji 05 korzysta z danych przechowywanych w pamięci.

Uwierzytelnianie: uruchom `az login` przed uruchomieniem notatników (korzysta z `AzureCliCredential`).

## Przepływ pracy programistycznej

### Uruchamianie notatników Jupyter

Każda lekcja zawiera kilka notatników Jupyter dla różnych frameworków:

1. **Uruchom Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Przejdź do katalogu lekcji** (np. `01-intro-to-ai-agents/code_samples/`)

3. **Otwórz notatniki i uruchom je:**
   - `*-python-agent-framework.ipynb` — z użyciem Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` — z użyciem Microsoft Agent Framework (.NET)

### Praca z Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Wymaga subskrypcji Azure
- Korzysta z `FoundryChatClient` na potrzeby interfejsu API Responses projektu; `as_agent()` tworzy agenta w procesie, a nie zasób w portalu.
- Gotowe do produkcji, z wbudowaną obserwowalnością
- Wzorzec plików: `*-python-agent-framework.ipynb`

## Instrukcje testowania

To repozytorium edukacyjne z przykładowym kodem, a nie kod produkcyjny z automatycznymi testami. Aby sprawdzić konfigurację i wprowadzone zmiany:

### Testowanie ręczne

1. **Przetestuj środowisko Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Przetestuj uruchamianie notatników:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Sprawdź zmienne środowiskowe:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Uruchamianie poszczególnych notatników

Otwórz notatniki w Jupyter i wykonuj komórki po kolei. Każdy notatnik jest samodzielny i zawiera:
- Instrukcje importu
- Wczytywanie konfiguracji
- Przykładowe implementacje agentów
- Oczekiwane wyniki w komórkach Markdown

### Testy dymne wdrożonych agentów

W przypadku lekcji, w których agent jest wdrażany jako agent hostowany w Microsoft Foundry (01, 04, 05, 16)repozytorium zawiera katalogi testów dymnych w `tests/` uruchamiane przez `.github/workflows/smoke-test.yml` przepływ pracy za pomocą [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) akcji. Są to lekkie testy kontrolne po wdrożeniu, sprawdzające, (czy agent jest osiągalny i spełnia podstawowe oczekiwania dotyczące promptów?)uzupełniające potok ewaluacyjny z lekcji 10 i 16. Zobacz [testów/README.md](./tests/README.md) aby poznać powiązania między katalogiem, lekcją i agentem. Lekcja 17 działa lokalnie z Foundry Local i nie ma hostowanego punktu końcowego, dlatego weryfikuje się ją przez bezpośrednie uruchomienie notatnika.

## Styl kodu

### Konwencje Python

- **Wersja Python**: 3.12+
- **Styl kodu**: Stosuj standardowe konwencje PEP 8 dla Python
- **Notatniki**: Używaj czytelnych komórek Markdown do objaśniania zagadnień
- **Instrukcje importu**: Grupuj importy z biblioteki standardowej, pakietów zewnętrznych i lokalnych

### Konwencje dotyczące notatników Jupyter

- Umieszczaj opisowe komórki Markdown przed komórkami kodu
- Dodawaj w notatnikach przykładowe wyniki
- Używaj czytelnych nazw zmiennych nawiązujących do zagadnień z lekcji
- Zachowuj liniową kolejność wykonywania komórek w notatniku (komórka 1 → 2 → 3...)

### Organizacja plików

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Budowanie i wdrażanie

### Tworzenie dokumentacji

W tym repozytorium dokumentacja jest zapisywana w formacie Markdown:
- Pliki README.md w katalogach poszczególnych lekcji
- Główny plik README.md w katalogu głównym repozytorium
- Zautomatyzowany system tłumaczeń za pomocą GitHub Actions

### Potok/CI/CD

Zdefiniowany w `.github/workflows/`:

1. **co-op-translator.yml** — automatyczne tłumaczenie na ponad 50 języków
2. **welcome-issue.yml** — powitanie osób zgłaszających nowe problemy
3. **welcome-pr.yml** — powitanie osób wnoszących wkład przez nowe żądania ściągnięcia

### Wdrażanie

To repozytorium edukacyjne — nie ma procesu wdrażania. Użytkownicy mogą:
1. Utworzyć fork repozytorium lub je sklonować
2. Uruchamiać notatniki lokalnie lub w GitHub Codespaces
3. Uczyć się, modyfikując przykłady i eksperymentując z nimi

## Wytyczne dotyczące żądań ściągnięcia

### Przed przesłaniem

1. **Przetestuj swoje zmiany:**
   - Uruchom w całości zmodyfikowane notatniki
   - Sprawdź, czy wszystkie komórki wykonują się bez błędów
   - Sprawdź, czy wyniki są odpowiednie

2. **Aktualizacje dokumentacji:**
   - Zaktualizuj README.md, jeśli dodajesz nowe zagadnienia
   - Dodaj komentarze do złożonego kodu w notatnikach
   - Upewnij się, że komórki Markdown wyjaśniają cel

3. **Zmiany w plikach:**
   - Unikaj zatwierdzania `.env` plików (użyj `.env.example`)
   - Nie zatwierdzaj `venv/` ani `__pycache__/` katalogów
   - Zachowuj wyniki notatnika, jeśli ilustrują omawiane zagadnienia
   - Usuń pliki tymczasowe i kopie zapasowe notatników (`*-backup.ipynb`)

### Format tytułu PR

Używaj opisowych tytułów:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Wymagane kontrole

- Notatniki powinny uruchamiać się bez błędów
- Pliki README powinny być przejrzyste i zgodne z prawdą
- Przestrzegaj istniejących wzorców kodu w repozytorium
- Zachowuj spójność z pozostałymi lekcjami

## Dodatkowe uwagi

### Częste problemy

1. **Niezgodność wersji Python:**
   - Upewnij się, że używasz Python 3.12 lub nowszego
   - Niektóre pakiety mogą nie działać ze starszymi wersjami
   - Użyj `python3 -m venv` aby jawnie określić wersję Python

2. **Zmienne środowiskowe:**
   - Zawsze utwórz `.env` na podstawie `.env.example`
   - Nie zatwierdzaj `.env` pliku (znajduje się on w `.gitignore`)
   - Zaloguj się za pomocą `az login` aby używać uwierzytelniania Entra ID bez klucza

3. **Konflikty pakietów:**
   - Użyj nowego wirtualnego środowiska
   - Zainstaluj pakiety z `requirements.txt` zamiast instalować je pojedynczo
   - Niektóre notatniki mogą wymagać dodatkowych pakietów wymienionych w ich komórkach Markdown

4. **Usługi Azure:**
   - Usługi Azure AI wymagają aktywnej subskrypcji
   - Niektóre funkcje są dostępne tylko w określonych regionach
   - Upewnij się, że wdrożenie modelu Azure OpenAI obsługuje interfejs API Responses

### Ścieżka nauki

Zalecana kolejność przerabiania lekcji:
1. **00-course-setup** — zacznij tutaj, aby skonfigurować środowisko
2. **01-intro-to-ai-agents** — poznaj podstawy agentów AI
3. **02-explore-agentic-frameworks** — poznaj różne frameworki
4. **03-agentic-design-patterns** — podstawowe wzorce projektowe
5. Kontynuuj kolejno przez ponumerowane lekcje

### Wybór frameworka

Wybierz framework i środowisko uruchomieniowe w zależności od swoich celów:
- **Większość przykładów chmurowych w Python**: Microsoft Agent Framework (MAF) z `FoundryChatClient`; `as_agent()` tworzy agenta w procesie.
- **Wyjątki**: Niektóre przykłady bezpośrednio wywołują Azure OpenAI, a lekcja 17 korzysta z Foundry Local. Sprawdź wymagania wstępne w pliku README danej lekcji.
- **Agenci promptów po stronie serwera** wymagają jawnego wywołania tworzącego wersję agenta. Hostowanie kodu frameworka to osobny etap wdrażania; zobacz lekcje 02 i 16.

### Uzyskiwanie pomocy

- Dołącz do [społeczności Microsoft Foundry na Discordzie](https://aka.ms/ai-agents/discord)
- Informacje dotyczące konkretnych zagadnień znajdziesz w plikach README poszczególnych lekcji
- Sprawdź główny plik [README.md](./README.md) aby zapoznać się z ogólnym opisem kursu
- Skorzystaj z sekcji [Konfiguracja kursu](./00-course-setup/README.md) aby uzyskać szczegółowe instrukcje konfiguracji

### Współtworzenie

To otwarty projekt edukacyjny. Zapraszamy do współtworzenia:
- Ulepszaj przykłady kodu
- Poprawiaj literówki i błędy
- Dodawaj objaśniające komentarze
- Proponuj tematy nowych lekcji
- Tłumacz na kolejne języki

Zobacz [zgłoszenia w GitHub](https://github.com/microsoft/ai-agents-for-beginners/issues) aby sprawdzić bieżące potrzeby.

## Kontekst dotyczący projektu

### Obsługa wielu języków

To repozytorium korzysta ze zautomatyzowanego systemu tłumaczeń:
- Obsługa ponad 50 języków
- Tłumaczenia w katalogach `/translations/<lang-code>/` katalogach
- Przepływ pracy GitHub Actions obsługuje aktualizacje tłumaczeń
- Pliki źródłowe w katalogu głównym repozytorium są w języku angielskim

### Struktura lekcji

Każda lekcja ma spójną strukturę:
1. Miniatura filmu z odnośnikiem
2. Treść lekcji w formie tekstowej (README.md)
3. Przykłady kodu w wielu frameworkach
4. Cele nauki i wymagania wstępne
5. Odnośniki do dodatkowych materiałów edukacyjnych

### Nazewnictwo przykładów kodu

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` — lekcja 1, MAF w Python
- `14-sequential.ipynb` — lekcja 14, zaawansowane wzorce MAF
- `16-python-agent-framework.ipynb` — lekcja 16, produkcyjny agent obsługi klienta
- `17-local-agent-foundry-local.ipynb` — lekcja 17, lokalny agent z Foundry Local + Qwen

### Katalogi specjalne

- `translated_images/` — zlokalizowane obrazy na potrzeby tłumaczeń
- `images/` — oryginalne obrazy dla treści w języku angielskim
- `.devcontainer/` — konfiguracja kontenera programistycznego VS Code
- `.github/` — przepływy pracy i szablony GitHub Actions

### Zależności

Najważniejsze pakiety z `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` — Microsoft Agent Framework i integracje kursu
- `azure-ai-projects` — projekty Microsoft Foundry i wersje agentów
- `azure-identity` — uwierzytelnianie Azure (AzureCliCredential)
- `azure-search-documents` — integracja z Azure AI Search
- `mcp[cli]` — obsługa Model Context Protocol

Opcjonalni zdalni klienci A2A korzystają z `agent-framework-a2a` oraz `a2a-sdk`; ich wersje są przypinane oddzielnie w `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->