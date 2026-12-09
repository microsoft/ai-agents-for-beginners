# AGENTS.md

## Przegląd projektu

To repozytorium zawiera „AI Agents for Beginners” – kompleksowy kurs edukacyjny obejmujący wszystko, co jest potrzebne do tworzenia agentów AI. Kurs składa się z 18 lekcji (ponumerowanych 00-18) obejmujących podstawy, wzorce projektowe, frameworki, wdrażanie produkcyjne, agentów lokalnych/działających na urządzeniu oraz bezpieczeństwo agentów AI.

**Kluczowe technologie:**
- Python 3.12+
- Jupyter Notebooks do interaktywnej nauki
- Frameworki AI: Microsoft Agent Framework (MAF)
- Platforma chmurowa: Microsoft Foundry i Microsoft Foundry Agent Service

**Architektura:**
- Struktura oparta na lekcjach (katalogi 00-18)
- Każda lekcja zawiera: dokumentację README, przykłady kodu (notatniki Jupyter)oraz obrazy
- Obsługa wielu języków za pomocą automatycznego systemu tłumaczeń
- Notatniki Python w poszczególnych lekcjach, wykorzystujące w przykładach chmurowych głównie Microsoft Agent Framework, z wyjątkami specyficznymi dla dostawcy i lokalnego środowiska uruchomieniowego

## Polecenia konfiguracji

### Wymagania wstępne
- Python 3.12 lub nowszy
- Subskrypcja Azure (dla Microsoft Foundry)
- Zainstalowany Azure CLI i uwierzytelniony użytkownik (`az login`)

### Konfiguracja początkowa

1. **Sklonuj repozytorium lub utwórz jego fork:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Utwórz i aktywuj środowisko wirtualne Python:**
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
- `AZURE_AI_PROJECT_ENDPOINT` - punkt końcowy projektu Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - nazwa wdrożenia modelu (np. gpt-5-mini)

Dla **opcjonalnej integracji wyszukiwania w lekcji 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - punkt końcowy usługi Foundry IQ (Azure AI Search) do wyszukiwania
- `AZURE_SEARCH_API_KEY` - klucz zapytań dla istniejącego indeksu. Notatnik Python w lekcji 05 korzysta z danych w pamięci.

Uwierzytelnianie: uruchom `az login` przed uruchomieniem notatników (używa `AzureCliCredential`).

## Proces pracy programistycznej

### Uruchamianie notatników Jupyter

Każda lekcja zawiera wiele notatników Jupyter dla różnych frameworków:

1. **Uruchom Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Przejdź do katalogu lekcji** (np. `01-intro-to-ai-agents/code_samples/`)

3. **Otwórz i uruchom notatniki:**
   - `*-python-agent-framework.ipynb` - Z użyciem Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Z użyciem Microsoft Agent Framework (.NET)

### Praca z Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Wymaga subskrypcji Azure
- Używa `FoundryChatClient` do obsługi Responses API projektu; `as_agent()` tworzy agenta działającego w procesie, a nie zasób w portalu.
- Gotowy do zastosowań produkcyjnych z wbudowaną obserwowalnością
- Wzorzec nazwy pliku: `*-python-agent-framework.ipynb`

## Instrukcje testowania

To repozytorium edukacyjne z przykładowym kodem, a nie kodem produkcyjnym z automatycznymi testami. Aby sprawdzić konfigurację i zmiany:

### Testowanie ręczne

1. **Przetestuj środowisko Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Przetestuj wykonanie notatnika:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Sprawdź zmienne środowiskowe:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Uruchamianie pojedynczych notatników

Otwórz notatniki w Jupyter i wykonuj komórki po kolei. Każdy notatnik jest samowystarczalny i zawiera:
- Instrukcje importu
- Wczytywanie konfiguracji
- Przykładowe implementacje agentów
- Oczekiwane wyniki w komórkach Markdown

### Testy dymne wdrożonych agentów

W przypadku lekcji, w których agent jest wdrażany jako hostowany agent Microsoft Foundry (01, 04, 05, 16), repozytorium zawiera katalogi testów dymnych w `tests/` które są uruchamiane przez przepływ pracy `.github/workflows/smoke-test.yml` za pomocą akcji [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Są one lekką kontrolą po wdrożeniu (czy agent jest osiągalny i spełnia podstawowe oczekiwania dotyczące promptów?), uzupełniającą potok ewaluacji w lekcjach 10 i 16. Zobacz [tests/README.md](./tests/README.md) , aby sprawdzić mapowanie katalogów na lekcje i agentów. Lekcja 17 działa lokalnie z Foundry Local i nie ma hostowanego punktu końcowego, dlatego jest weryfikowana przez bezpośrednie uruchomienie notatnika.

## Styl kodu

### Konwencje Python

- **Wersja Python**: 3.12+
- **Styl kodu**: Przestrzegaj standardowych konwencji Python PEP 8
- **Notatniki**: Używaj czytelnych komórek Markdown do wyjaśniania pojęć
- **Importy**: Grupuj importy według biblioteki standardowej, bibliotek zewnętrznych i modułów lokalnych

### Konwencje notatników Jupyter

- Umieszczaj opisowe komórki Markdown przed komórkami kodu
- Dodawaj do notatników przykładowe wyniki jako punkt odniesienia
- Używaj czytelnych nazw zmiennych odpowiadających pojęciom z lekcji
- Zachowuj liniową kolejność wykonywania notatnika (komórka 1 → 2 → 3...)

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

### Budowanie dokumentacji

To repozytorium używa Markdown do tworzenia dokumentacji:
- Pliki README.md w folderze każdej lekcji
- Główny plik README.md w katalogu głównym repozytorium
- Automatyczny system tłumaczeń za pomocą GitHub Actions

### CI/Potok CD

Znajduje się w `.github/workflows/`:

1. **co-op-translator.yml** - Automatyczne tłumaczenie na ponad 50 języków
2. **welcome-issue.yml** - Wita osoby tworzące nowe zgłoszenia
3. **welcome-pr.yml** - Wita osoby tworzące nowe pull requesty

### Wdrażanie

To repozytorium edukacyjne – nie ma procesu wdrażania. Użytkownicy:
1. Tworzą fork repozytorium lub je klonują
2. Uruchamiają notatniki lokalnie lub w GitHub Codespaces
3. Uczą się, modyfikując przykłady i eksperymentując z nimi

## Wytyczne dotyczące pull requestów

### Przed przesłaniem

1. **Przetestuj zmiany:**
   - Uruchom w całości notatniki, których dotyczą zmiany
   - Sprawdź, czy wszystkie komórki wykonują się bez błędów
   - Sprawdź, czy wyniki są prawidłowe

2. **Aktualizacje dokumentacji:**
   - Zaktualizuj README.md, jeśli dodajesz nowe pojęcia
   - Dodaj komentarze w notatnikach dla złożonego kodu
   - Upewnij się, że komórki Markdown wyjaśniają cel

3. **Zmiany w plikach:**
   - Unikaj dodawania do commitów plików `.env` tego typu (używaj `.env.example`)
   - Nie dodawaj do commitów katalogów `venv/` ani `__pycache__/` tego typu
   - Zachowuj wyniki notatników, gdy ilustrują omawiane zagadnienia
   - Usuwaj pliki tymczasowe i kopie zapasowe notatników (`*-backup.ipynb`)

### Format tytułu PR

Używaj opisowych tytułów:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Wymagane kontrole

- Notatniki powinny wykonywać się bez błędów
- Pliki README powinny być czytelne i poprawne
- Stosuj istniejące wzorce kodu w repozytorium
- Zachowuj spójność z innymi lekcjami

## Dodatkowe uwagi

### Typowe pułapki

1. **Niezgodność wersji Python:**
   - Upewnij się, że używasz Python 3.12+
   - Niektóre pakiety mogą nie działać ze starszymi wersjami
   - Użyj `python3 -m venv` , aby jawnie określić wersję Python

2. **Zmienne środowiskowe:**
   - Zawsze twórz `.env` na podstawie `.env.example`
   - Nie dodawaj do commitów `.env` tego pliku (jest w `.gitignore`)
   - Zaloguj się za pomocą `az login` , aby korzystać z uwierzytelniania Entra ID bez klucza

3. **Konflikty pakietów:**
   - Użyj nowego środowiska wirtualnego
   - Instaluj z `requirements.txt` zamiast instalować pojedyncze pakiety
   - Niektóre notatniki mogą wymagać dodatkowych pakietów wymienionych w ich komórkach Markdown

4. **Usługi Azure:**
   - Usługi Azure AI wymagają aktywnej subskrypcji
   - Niektóre funkcje są dostępne tylko w określonych regionach
   - Upewnij się, że wdrożenie modelu Azure OpenAI obsługuje Responses API

### Ścieżka nauki

Zalecana kolejność lekcji:
1. **00-course-setup** - Zacznij tutaj, aby skonfigurować środowisko
2. **01-intro-to-ai-agents** - Poznaj podstawy agentów AI
3. **02-explore-agentic-frameworks** - Poznaj różne frameworki
4. **03-agentic-design-patterns** - Podstawowe wzorce projektowe
5. Kontynuuj kolejne ponumerowane lekcje

### Wybór frameworka

Wybierz framework i środowisko uruchomieniowe zgodnie ze swoimi celami:
- **Większość przykładów chmurowych w Python**: Microsoft Agent Framework (MAF) z `FoundryChatClient`; `as_agent()` tworzy agenta działającego w procesie.
- **Wyjątki**: Niektóre przykłady wywołują Azure OpenAI bezpośrednio, a lekcja 17 używa Foundry Local. Sprawdź wymagania wstępne w pliku README danej lekcji.
- **Agenci promptowi po stronie serwera** wymagają jawnego wywołania tworzącego wersję agenta. Hostowanie kodu frameworka jest osobnym krokiem wdrożenia; zobacz lekcje 02 i 16.

### Uzyskiwanie pomocy

- Dołącz do [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Zapoznaj się z plikami README lekcji, aby uzyskać szczegółowe wskazówki
- Sprawdź główny plik [README.md](./README.md) , aby poznać przegląd kursu
- Zapoznaj się z [konfiguracją kursu](./00-course-setup/README.md) , aby uzyskać szczegółowe instrukcje konfiguracji

### Współtworzenie

To otwarty projekt edukacyjny. Mile widziany jest wkład w postaci:
- Ulepszania przykładów kodu
- Poprawiania literówek i błędów
- Dodawania komentarzy wyjaśniających
- Proponowania nowych tematów lekcji
- Tłumaczenia na kolejne języki

Zobacz [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) , aby poznać bieżące potrzeby.

## Kontekst specyficzny dla projektu

### Obsługa wielu języków

To repozytorium korzysta z automatycznego systemu tłumaczeń:
- Obsługiwanych jest ponad 50 języków
- Tłumaczenia znajdują się w katalogach `/translations/<lang-code>/` tego typu
- Przepływ pracy GitHub Actions obsługuje aktualizacje tłumaczeń
- Pliki źródłowe są w języku angielskim i znajdują się w katalogu głównym repozytorium

### Struktura lekcji

Każda lekcja ma spójną strukturę:
1. Miniatura filmu z linkiem
2. Pisemna treść lekcji (README.md)
3. Przykłady kodu w wielu frameworkach
4. Cele nauki i wymagania wstępne
5. Linki do dodatkowych materiałów edukacyjnych

### Nazewnictwo przykładów kodu

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lekcja 1, MAF Python
- `14-sequential.ipynb` - Lekcja 14, zaawansowane wzorce MAF
- `16-python-agent-framework.ipynb` - Lekcja 16, produkcyjny agent obsługi klienta
- `17-local-agent-foundry-local.ipynb` - Lekcja 17, lokalny agent z Foundry Local + Qwen

### Katalogi specjalne

- `translated_images/` - Obrazy zlokalizowane na potrzeby tłumaczeń
- `images/` - Oryginalne obrazy dla treści anglojęzycznych
- `.devcontainer/` - Konfiguracja kontenera programistycznego VS Code
- `.github/` - Przepływy pracy i szablony GitHub Actions

### Zależności

Kluczowe pakiety z `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework i integracje kursu
- `azure-ai-projects` - Projekty i wersje agentów Microsoft Foundry
- `azure-identity` - Uwierzytelnianie Azure (AzureCliCredential)
- `azure-search-documents` - Integracja Azure AI Search
- `mcp[cli]` - Obsługa Model Context Protocol

Opcjonalne zdalne klienty A2A używają `agent-framework-a2a` i `a2a-sdk`, których wersje są ustalone osobno w `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->