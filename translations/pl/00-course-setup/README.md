# Konfiguracja kursu

## Wprowadzenie

W tej lekcji dowiesz się, jak uruchamiać przykładowy kod z tego kursu.

## Dołącz do innych uczestników i uzyskaj pomoc

Zanim zaczniesz klonować repozytorium, dołącz do kanału [AI Agents For Beginners Discord](https://aka.ms/ai-agents/discord) aby uzyskać pomoc w konfiguracji, zadać pytania dotyczące kursu lub nawiązać kontakt z innymi uczestnikami.

## Sklonuj lub utwórz fork tego repozytorium

Na początek sklonuj repozytorium GitHub lub utwórz jego fork. Dzięki temu uzyskasz własną wersję materiałów kursu, którą możesz uruchamiać, testować i modyfikować!

Możesz to zrobić, klikając link <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">utwórz fork repozytorium</a>

Teraz powinien być dostępny Twój własny fork tego kursu pod następującym linkiem:

![Fork repozytorium](../../../translated_images/pl/forked-repo.33f27ca1901baa6a.webp)

### Płytkie klonowanie (zalecane na warsztaty / Codespaces)

  >Pełne repozytorium może być duże (~3 GB) jeśli pobierzesz całą historię i wszystkie pliki. Jeśli uczestniczysz tylko w warsztatach lub potrzebujesz tylko kilku folderów z lekcjami, płytkie klonowanie (lub klonowanie rzadkie) pobiera znacznie mniej danych.

#### Szybkie płytkie klonowanie — minimalna historia, wszystkie pliki

Zamień `<your-username>` w poniższych poleceniach na adres URL swojego forka (lub adres URL repozytorium nadrzędnego, jeśli wolisz).

Aby sklonować repozytorium z historią tylko do najnowszego zatwierdzenia (mały rozmiar pobierania):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Aby sklonować konkretną gałąź:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Częściowe (rzadkie) klonowanie — minimalna liczba obiektów i tylko wybrane foldery

Ta metoda korzysta z częściowego klonowania i sparse-checkout (wymaga Git 2.25+; zalecana jest nowsza wersja Git obsługująca częściowe klonowanie):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Przejdź do folderu repozytorium:

```bash
cd ai-agents-for-beginners
```

Następnie wskaż foldery, których potrzebujesz (poniższy przykład pokazuje dwa foldery):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Po sklonowaniu i sprawdzeniu plików, jeśli potrzebujesz tylko plików i chcesz zwolnić miejsce (bez historii Git), usuń metadane repozytorium (💀nieodwracalne — utracisz wszystkie funkcje Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Korzystanie z GitHub Codespaces (zalecane, aby uniknąć pobierania dużych plików na komputer)

- Utwórz nowe Codespace dla tego repozytorium za pomocą [interfejsu GitHub](https://github.com/codespaces).  

- W terminalu nowo utworzonego Codespace uruchom jedno z powyższych poleceń płytkiego/lub rzadkiego klonowania, aby dodać do obszaru roboczego Codespace tylko potrzebne foldery z lekcjami.
- Opcjonalnie: po sklonowaniu w Codespaces usuń .git, aby odzyskać dodatkowe miejsce (zobacz powyższe polecenia usuwania).
- Uwaga: jeśli wolisz otworzyć repozytorium bezpośrednio w Codespaces (bez dodatkowego klonowania), pamiętaj, że Codespaces skonfiguruje środowisko devcontainer i może mimo to przydzielić więcej zasobów, niż potrzebujesz.

#### Wskazówki

- Zawsze zastępuj adres URL klonowania adresem swojego forka, jeśli chcesz wprowadzać zmiany/i je zatwierdzać.
- Jeśli później będziesz potrzebować większej historii lub większej liczby plików, możesz je pobrać albo zmienić konfigurację sparse-checkout, aby uwzględnić dodatkowe foldery.

## Uruchamianie kodu

W tym kursie znajdziesz serię notesów Jupyter, które możesz uruchamiać, aby zdobyć praktyczne doświadczenie w tworzeniu agentów AI.

Notesy Foundry korzystają z **Microsoft Agent Framework (MAF)**. `FoundryChatClient` wysyła żądania do **interfejsu Responses API w projekcie Foundry**. Agent i jego narzędzia w Pythonie działają w jądrze; wywołanie `as_agent()` nie publikuje hostowanego agenta.

Poniższe instrukcje dotyczą `*-python-agent-framework.ipynb` notesów. Pozostałe przykłady w Pythonie, w tym osobne notesy dotyczące Azure OpenAI i modeli lokalnych, mają własne wymagania wstępne.

## Wymagania

- Python 3.12+
  - **UWAGA**: Jeśli nie masz zainstalowanego Python 3.12, zainstaluj go. Następnie utwórz środowisko wirtualne za pomocą python3.12, aby mieć pewność, że zainstalowane zostaną prawidłowe wersje pakietów z pliku requirements.txt.
  
    >Przykład

    Utwórz folder środowiska wirtualnego Python:

    ```bash
    python -m venv venv
    ```

    Następnie aktywuj środowisko wirtualne dla:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: w przypadku przykładowego kodu w .NET zainstaluj [zestaw .NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) lub nowszy. Następnie sprawdź zainstalowaną wersję .NET SDK:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — wymagane do uwierzytelniania. Zainstaluj z [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Subskrypcja Azure** — wymagana do uzyskania dostępu do Microsoft Foundry i Microsoft Foundry Agent Service.
- **Projekt Microsoft Foundry** — projekt z wdrożonym modelem (np. `gpt-5-mini`). Zobacz [Krok 1](#step-1-create-a-microsoft-foundry-project) poniżej.

Dołączyliśmy `requirements.txt` plik w katalogu głównym tego repozytorium, który zawiera wszystkie pakiety Python wymagane do uruchomienia przykładowego kodu.

Możesz je zainstalować, uruchamiając następujące polecenie w terminalu, w katalogu głównym repozytorium:

```bash
pip install -r requirements.txt
```

Zalecamy utworzenie wirtualnego środowiska Python, aby uniknąć konfliktów i problemów.

## Konfiguracja VSCode

Upewnij się, że w VSCode używasz właściwej wersji Python.

![obraz](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Konfigurowanie Microsoft Foundry i Microsoft Foundry Agent Service

### Krok 1: Utwórz projekt Microsoft Foundry

Aby uruchamiać notesy, potrzebujesz projektu Microsoft Foundry **projektu** z wdrożonym modelem. Jeśli masz już dostęp do takiego projektu, przejdź do kroku 2. W przeciwnym razie utwórz projekt w aktualnym środowisku Microsoft Foundry; hub nie jest wymagany.

1. Przejdź do [ai.azure.com](https://ai.azure.com) i zaloguj się na swoje konto Azure.
2. Wybierz **Utwórz projekt** i postępuj zgodnie z instrukcjami, aby utworzyć projekt.
3. W projekcie przejdź do **Tworzenie** → **Modele**, wybierz obsługiwany model i wdróż go.

### Krok 2: Pobierz punkt końcowy projektu i nazwę wdrożenia modelu

W portalu Microsoft Foundry otwórz swój projekt:

- **Punkt końcowy projektu** — przejdź na stronę **Przegląd** i skopiuj adres URL punktu końcowego.

![Ciąg połączenia projektu](../../../translated_images/pl/project-endpoint.8cf04c9975bbfbf1.webp)

- **Nazwa wdrożenia modelu** — przejdź do **Tworzenie** → **Modele**, wybierz wdrożony model i zanotuj jego nazwę wdrożenia.

### Krok 3: Zaloguj się do Azure za pomocą `az login`

Uruchom `az login` w terminalu **na komputerze lub w Codespace, w którym działa jądro Jupyter**. Wybierz subskrypcję zawierającą projekt z kroku 1.

#### Osobiste konta Microsoft

Osobiste konto Microsoft (takie jak `@hotmail.com` lub `@outlook.com`) z bezpłatną subskrypcją Azure lub subskrypcją z płatnością zgodnie z użyciem może być używane z tymi notesami. Nie **musisz** mieć konta służbowego ani szkolnego ani nowej dzierżawy. Twoja subskrypcja jest już powiązana z dzierżawą Microsoft Entra, często nazywaną **Katalogiem domyślnym**. Nadal potrzebujesz dostępnego wdrożenia modelu i limitu przydziału; wywołania modelu mogą wiązać się z opłatami.

W portalu Azure przełącz się na katalog zawierający subskrypcję i skopiuj **Microsoft Entra ID → Przegląd → Identyfikator dzierżawy**. Jeśli w CLI wybrano już właściwą subskrypcję, `az account show --query tenantId -o tsv` zwraca ten sam identyfikator. Zastąp poniższe symbole zastępcze (w tym nawiasy ostrokątne):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Dlaczego `az login`?** Te notesy korzystają z `AzureCliCredential` więc używają wybranej tożsamości CLI, a nie innego konta zapisanego w pamięci podręcznej edytora. Klucz API modelu nie jest wymagany. Zwykle nie **należy** przekazywać `--scope`: zestaw SDK żąda tokenu dla usługi. Jeśli CLI wyraźnie poprosi o ponowne zalogowanie dla odbiorcy Foundry, użyj `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Zachowaj `https://` prefiks.

#### Przyznaj uczestnikowi dostęp do projektu

Aby uruchamiać te notesy z istniejącym wdrożeniem, użyj roli **Foundry User** (wcześniej nazywanej **Azure AI User**) w **projekcie Foundry**, lub równoważnych uprawnień do płaszczyzny danych odziedziczonych po zasobie nadrzędnym. Ta rola umożliwia wnioskowanie w projekcie i tworzenie agentów. Uprawnienia do wyświetlania zasobu Azure lub zarządzania nim same w sobie nie zapewniają dostępu do płaszczyzny danych. Utworzenie projektu i wdrożenie modelu w kroku 1 to odrębne zadania administracyjne.

W projekcie otwórz sekcję **Kontrola dostępu (IAM)**, i sprawdź dostęp uczestnika, zanim przypiszesz mu rolę. W razie potrzeby poproś osobę mającą uprawnienia do przypisywania ról w tym zakresie (na przykład **Właściciela** tego zakresu) o uruchomienie następującego polecenia. Użyj **identyfikatora obiektu użytkownika w dzierżawie projektu**, a nie jego adresu e-mail, identyfikatora dzierżawy ani identyfikatora subskrypcji. Uczestnik może go uzyskać po zalogowaniu za pomocą `az ad signed-in-user show --query id -o tsv`. Skopiuj pełny identyfikator zasobu Azure projektu **resource ID** (kończący się na `/accounts/<account>/projects/<project>`) z jego właściwości w portalu; to **nie jest** punkt końcowy HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Jest to stabilny identyfikator roli zalecany w artykule [Microsoft Learn: kontrola dostępu oparta na rolach dla Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Nowe przypisanie może zacząć działać po kilku minutach.

### Krok 4: Utwórz plik `.env` File

Skopiuj przykładowy plik:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Otwórz `.env` i uzupełnij te dwie wartości:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Zmienna | Gdzie ją znaleźć |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portal Foundry → Twój projekt → **Przegląd** strona |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portal Foundry → **Tworzenie** → **Modele** → nazwa wdrożenia wdrożonego modelu |
| `AZURE_TENANT_ID` (opcjonalne) | Ustaw identyfikator dzierżawy z kroku 3, aby kierować żądania tokenów do katalogu projektu. Pozostaw to pole nieustawione, aby użyć aktywnego katalogu CLI. |

To wszystko w przypadku większości lekcji! Notesy będą uwierzytelniać się automatycznie za pośrednictwem Twojej sesji `az login` sesji.

### Krok 5: Zainstaluj zależności Python

```bash
pip install -r requirements.txt
```

Uruchom to polecenie w utworzonym wcześniej środowisku wirtualnym, a następnie wybierz to środowisko jako jądro Jupyter notesu.

### Sprawdź konfigurację

- [ ] Uruchom `az account show` w środowisku jądra. Sprawdź `tenantId` i subskrypcję `id` w odniesieniu do katalogu i subskrypcji pokazanych w portalu Azure dla projektu Foundry.
- [ ] Uruchom `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Znacznik czasu oznacza, że Entra wydała token Foundry; zapytanie nie wyświetla samego tokenu. To **nie** sprawdza uprawnień do projektu.
- [ ] Otwórz zasób Foundry i projekt w tej subskrypcji. Porównaj **Przegląd → Punkt końcowy projektu** z `AZURE_AI_PROJECT_ENDPOINT` w Twoim `.env`, łącznie z nazwą hosta konta i `/api/projects/<project-name>`. Sprawdź nazwę wdrożenia w tym samym projekcie. Sam adres URL nie określa subskrypcji ani dzierżawy.
- [ ] Po `az login`, `az account set` lub `.env` zmianie uruchom ponownie jądro Jupyter, a następnie uruchom notes od pierwszej komórki. Kontrole wstępne sprawdzają konfigurację i pobieranie tokenu; pierwsze uruchomienie agenta sprawdza dostęp do usługi. Prosząc o pomoc, nie udostępniaj tokenów ani niezredagowanych danych konta.

## Konfiguracja opcjonalna: Foundry IQ (Azure AI Search; lekcje 5 i 16)

W lekcjach 5 i 16 domyślnie używana jest **baza wiedzy w pamięci** . Lekcja 5 nigdy nie łączy się z usługą Search. Lekcja 16 przełącza się na istniejący indeks tylko wtedy, gdy ustawiono **oba** `AZURE_SEARCH_SERVICE_ENDPOINT` i `AZURE_SEARCH_API_KEY` . Indeks jest tylko odpytywany, więc użyj **klucza zapytań**, , a nie klucza administratora. Zobacz [wymagania wstępne lekcji 16](../16-deploying-scalable-agents/README.md#prerequisites) dotyczące pól indeksu.

Poniższe kroki dotyczące RBAC odnoszą się do osobnego przewodnika tworzenia indeksu i własnego kodu. Pomiń je w przypadku notesów lekcji; nie włączają one dostępu do Search bez klucza w lekcji 16.

1. **Włącz dostęp oparty na rolach** w usłudze Search:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Przypisz sobie wymagane role** (tworzenia/ładowania indeksów i wysyłania zapytań):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Dodaj punkt końcowy** do pliku `.env` :

| Zmienna | Gdzie ją znaleźć |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portal Azure → Twój zasób **Azure AI Search** → **Przegląd** → Adres URL |
| `AZURE_SEARCH_API_KEY` | Opcjonalna integracja z lekcją 16: Portal Azure → Twoja usługa Search → **Ustawienia** → **Klucze** → **Zarządzaj kluczami zapytań** |

> **Dlaczego dostęp bez klucza?** Klucze administratora zapewniają pełny dostęp do zapisu w usłudze Search i mogą wyciec za pośrednictwem plików `.env` . Dzięki RBAC używana jest zamiast nich Twoja `az login` tożsamość — ten sam bezkluczowy mechanizm Entra ID, z którego korzystają notesy kursu (za pośrednictwem `AzureCliCredential` / `DefaultAzureCredential`). Zobacz [Łączenie się z Azure AI Search przy użyciu ról](https://learn.microsoft.com/azure/search/search-security-rbac).

Zobacz [przewodnik konfiguracji Azure AI Search](./AzureSearch.md) z kompletnymi przykładami tworzenia indeksów w Python i .NET.

## Dodatkowa konfiguracja notesów, które bezpośrednio wywołują Azure OpenAI

Wariant Azure OpenAI w lekcji 2 oraz notatnik z komunikatem systemowym w lekcji 6 wywołują bezpośrednio **Azure OpenAI**, zamiast korzystać z projektu Foundry. Ustawiaj poniższe zmienne tylko dla przykładów, które z nich korzystają; nie są one wymagane dla `*-python-agent-framework.ipynb`.

| Zmienna | Gdzie ją znaleźć |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure Portal → Twoje zasoby **Azure OpenAI** → **Keys and Endpoint** → Endpoint (np. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Nazwa wdrożonego modelu (np. `gpt-5-mini`), który obsługuje interfejs API Responses |
| `AZURE_OPENAI_API_KEY` | Opcjonalna — tylko jeśli używasz uwierzytelniania za pomocą klucza zamiast `az login` / Entra ID |

> Interfejs API Responses używa stabilnego punktu końcowego `/openai/v1/`, więc `api-version` nie jest wymagany. Zaloguj się za pomocą `az login`, aby korzystać z uwierzytelniania Entra ID bez klucza.

## Alternatywny dostawca: MiniMax (zgodny z OpenAI)

[MiniMax](https://platform.minimaxi.com/) udostępnia modele z dużym kontekstem (do 204 tys. tokenów) za pośrednictwem interfejsu API zgodnego z OpenAI. Ponieważ `OpenAIChatClient` platformy Microsoft Agent Framework działa z każdym punktem końcowym zgodnym z OpenAI, możesz używać MiniMax jako bezpośredniej alternatywy w lekcjach korzystających z `OpenAIChatClient`.

Dodaj te zmienne do pliku `.env`:

| Zmienna | Gdzie ją znaleźć |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Platforma MiniMax](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Użyj `https://api.minimax.io/v1` (wartość domyślna) |
| `MINIMAX_MODEL_ID` | Nazwa modelu do użycia (np. `MiniMax-M3`) |

**Przykładowe modele**: `MiniMax-M3` (zalecany), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (szybsze odpowiedzi). Nazwy i dostępność modeli mogą się zmieniać z czasem, a dostęp do danego modelu może zależeć od Twojego konta.

Przykłady kodu korzystające z `OpenAIChatClient` (np. przepływ pracy rezerwacji hotelu z lekcji 14) automatycznie wykryją i użyją konfiguracji MiniMax, gdy ustawiona jest zmienna `MINIMAX_API_KEY`.

## Alternatywny dostawca: Novita AI (zgodny z OpenAI)

[Novita AI](https://novita.ai/llm-api) udostępnia interfejs API zgodny z OpenAI dla modeli LLM typu open source i najnowocześniejszych modeli (DeepSeek, Llama, Qwen i innych). Ponieważ `OpenAIChatClient` platformy Microsoft Agent Framework działa z każdym punktem końcowym zgodnym z OpenAI, możesz używać Novita AI jako bezpośredniej alternatywy dla Azure OpenAI lub OpenAI.

Dodaj te zmienne do pliku `.env`:

| Zmienna | Gdzie ją znaleźć |
|----------|-----------------|
| `NOVITA_API_KEY` | [Pulpit nawigacyjny Novita AI](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Użyj `https://api.novita.ai/openai/v1` (wartość domyślna) |
| `NOVITA_MODEL_ID` | Nazwa modelu do użycia (np. `moonshotai/kimi-k3`) |

**Przykładowe modele**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI udostępnia również wiele innych rodzin modeli open source (Llama, Qwen, GLM i inne) — sprawdź [bibliotekę modeli Novita AI](https://novita.ai/llm-api), aby zobaczyć aktualną listę dostępnych modeli i ich identyfikatorów.

Bieżące przykłady nie korzystają automatycznie ze zmiennych `NOVITA_*`. Aby użyć Novita AI, przekaż te wartości jawnie podczas tworzenia `OpenAIChatClient` w uruchamianym przykładzie.

## Alternatywny dostawca: Foundry Local (uruchamianie modeli na urządzeniu)

[Foundry Local](https://foundrylocal.ai) to lekkie środowisko uruchomieniowe, które pobiera, zarządza i udostępnia modele językowe **w całości na Twoim komputerze** za pośrednictwem interfejsu API zgodnego z OpenAI — bez konieczności korzystania z chmury.

Ponieważ `OpenAIChatClient` platformy Microsoft Agent Framework działa z każdym punktem końcowym zgodnym z OpenAI, Foundry Local stanowi bezpośrednią lokalną alternatywę dla Azure OpenAI.

**1. Zainstaluj Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Pobierz i uruchom model** (spowoduje to również uruchomienie usługi lokalnej):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Zainstaluj zestaw SDK dla języka Python** używany do załadowania modelu i uruchomienia lokalnego punktu końcowego:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Skonfiguruj Microsoft Agent Framework tak, aby korzystał z lokalnego modelu:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **Uwaga:** Foundry Local udostępnia punkt końcowy **Chat Completions** zgodny z OpenAI. Używaj go do lokalnego programowania i pracy w trybie offline. Aby korzystać z pełnego zestawu funkcji interfejsu API **Responses** (konwersacji ze stanem itp.), użyj Azure OpenAI lub projektu Microsoft Foundry.

## Dodatkowa konfiguracja lekcji 8 (przepływ pracy z Bing Grounding)

Przykładowy przepływ pracy warunkowej w lekcji 8 korzysta z funkcji **Grounding with Bing Search**. Wymaga ona osobnego, płatnego zasobu Bing połączonego z projektem Foundry oraz wdrożenia modelu obsługującego to narzędzie. Poproś administratora projektu o utworzenie i połączenie zasobu; użytkownicy notatnika potrzebują jedynie uprawnień do korzystania z istniejącego połączenia projektu. Aktualne kroki konfiguracji znajdziesz w artykule [Uziemianie agentów za pomocą narzędzi Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools).

Jeśli planujesz uruchomić ten przykład, ustaw tę zmienną w pliku `.env`:

| Zmienna | Gdzie ją znaleźć |
|----------|-----------------|
| `BING_CONNECTION_ID` | W projekcie Foundry otwórz **Connections**, wybierz połączenie Bing Search i skopiuj pełny identyfikator połączenia projektu. Zobacz [przewodnik konfiguracji Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Rozwiązywanie problemów

### „Uwierzytelnianie nie powiodło się w dzierżawie” lub błędy AADSTS

Sprawdź katalog projektu, a następnie uruchom `az login --tenant "<tenant-id>"` i ponownie wybierz jego subskrypcję. Jeśli ustawisz `AZURE_TENANT_ID`, musi ono być zgodne. Dokończ wszystkie interaktywne monity dotyczące uwierzytelniania wieloskładnikowego lub zgody. Jeśli błąd nadal występuje, użyj konkretnego kodu AADSTS, aby go zdiagnozować; utworzenie nowego katalogu nie zapewnia dostępu do istniejącego projektu.

### Błąd 401 lub 403 PermissionDenied

**401** zwykle oznacza, że usługa nie zaakceptowała tokenu: sprawdź logowanie, dzierżawę, punkt końcowy projektu i odbiorców tokenu w sekcji [Weryfikowanie konfiguracji](#verify-your-setup). **403** po pomyślnym uzyskaniu tokenu zwykle oznacza, że zalogowany podmiot nie ma roli **Foundry User** w tym projekcie. Przed ponowną próbą sprawdź efektywne przypisanie, zakres i czas propagacji. Pomyślne bezpośrednie wywołanie modelu Azure OpenAI nie potwierdza dostępu do Foundry Agent Service.

### Terminal działa, ale notatnik nie

W VS Code użyj opcji **Select Kernel**, aby wybrać środowisko Python, w którym zainstalowano `requirements.txt`. W razie wątpliwości sprawdź `import sys; print(sys.executable)` w notatniku. Lokalny terminal, zdalne jądro i Codespace mogą korzystać z różnych sesji CLI. Zaloguj się w środowisku, w którym działa jądro, sprawdź, czy przestarzałe zmienne powłoki nie nadpisują `.env`, uruchom ponownie jądro i zacznij ponownie od pierwszej komórki. Konto Azure w VS Code może różnić się od `az account show`; te notatniki celowo korzystają z tego drugiego.

Jeśli inny przykład korzysta z `DefaultAzureCredential`, [jego łańcuch poświadczeń](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) może wybrać skonfigurowany w środowisku podmiot usługi, tożsamość zarządzaną lub tożsamość VS Code z pamięci podręcznej przed użyciem CLI. Sprawdź, która tożsamość ma przypisaną rolę w projekcie. W lokalnym ćwiczeniu opartym na CLI użyj `AzureCliCredential`, zamiast przypisywać uprawnienia niezamierzonej tożsamości.

### Okno logowania nie działa w systemie Windows lub nie otwiera się zdalnie

W przypadku błędu Windows Web Account Manager (WAM) spróbuj zalogować się przez przeglądarkę: uruchom `az config set core.enable_broker_on_windows=false`, a następnie `az login --tenant "<tenant-id>"`. Ustaw tę opcję z powrotem na `true`, aby przywrócić WAM. W przypadku Codespaces, SSH lub innego środowiska bez przeglądarki uruchom `az login --tenant "<tenant-id>" --use-device-code` **w zdalnym terminalu** i postępuj zgodnie z instrukcjami. Zobacz [interaktywne logowanie do Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Błędy weryfikacji certyfikatu SSL w systemie macOS

Jeśli używasz systemu macOS i napotkasz błąd podobny do:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Jest to znany problem z Pythonem w systemie macOS, w którym certyfikaty SSL systemu nie są automatycznie uznawane za zaufane. Wypróbuj poniższe rozwiązania w podanej kolejności:

**Opcja 1: Uruchom skrypt instalacji certyfikatów Pythona (zalecane)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Opcja 2: Zainstaluj i użyj `truststore`**

```bash
pip install truststore
```

Następnie dodaj poniższy kod na początku notatnika lub skryptu, przed wykonaniem jakichkolwiek wywołań sieciowych:

```python
import truststore
truststore.inject_into_ssl()
```

## Masz problem?

Jeśli napotkasz problemy podczas konfigurowania środowiska, dołącz do naszego <a href="https://discord.gg/kzRShWzttr" target="_blank">serwera Discord społeczności Azure AI</a> lub <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">zgłoś problem</a>.

## Następna lekcja

Możesz już uruchomić kod z tego kursu. Miłej nauki o świecie agentów AI!

[Wprowadzenie do agentów AI i przypadków ich użycia](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->