# Konfiguracja kursu

## Wprowadzenie

Ta lekcja wyjaśnia, jak uruchamiać przykłady kodu z tego kursu.

## Dołącz do innych osób uczących się i uzyskaj pomoc

Zanim sklonujesz repozytorium, dołącz do kanału [AI Agents For Beginners na Discordzie](https://aka.ms/ai-agents/discord) aby uzyskać pomoc w konfiguracji, zadać pytania dotyczące kursu lub nawiązać kontakt z innymi osobami uczącymi się.

## Sklonuj lub utwórz fork tego repozytorium

Aby rozpocząć, sklonuj repozytorium GitHub lub utwórz jego fork. Dzięki temu uzyskasz własną wersję materiałów kursu, którą możesz uruchamiać, testować i modyfikować!

Możesz to zrobić, klikając link <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">utwórz fork repozytorium</a>

Powinna być już dostępna Twoja własna wersja tego kursu pod następującym linkiem:

![Repozytorium po utworzeniu forka](../../../translated_images/pl/forked-repo.33f27ca1901baa6a.webp)

### Płytkie klonowanie (zalecane podczas warsztatów / Codespaces)

  >Pełne repozytorium może być duże (~3 GB) po pobraniu pełnej historii i wszystkich plików. Jeśli bierzesz udział tylko w warsztatach lub potrzebujesz tylko kilku folderów z lekcjami, płytkie klonowanie (lub klonowanie rzadkie) pobiera znacznie mniej danych.

#### Szybkie płytkie klonowanie — minimalna historia, wszystkie pliki

Zamień `<your-username>` w poniższych poleceniach na URL swojego forka (lub URL repozytorium nadrzędnego, jeśli wolisz).

Aby sklonować tylko historię najnowszego zatwierdzenia (małe pobieranie):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Aby sklonować określoną gałąź:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Częściowe (rzadkie) klonowanie — minimalna liczba obiektów i tylko wybrane foldery

Ta metoda używa klonowania częściowego i sparse-checkout (wymaga Git 2.25+; zalecana jest nowsza wersja Git z obsługą klonowania częściowego):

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

#### Korzystanie z GitHub Codespaces (zalecane, aby uniknąć pobierania dużych plików lokalnie)

- Utwórz nowe środowisko Codespace dla tego repozytorium za pomocą [interfejsu GitHub](https://github.com/codespaces).  

- W terminalu nowo utworzonego środowiska Codespace uruchom jedno z powyższych poleceń płytkiego/lub rzadkiego klonowania, aby pobrać do obszaru roboczego Codespace tylko potrzebne foldery z lekcjami.
- Opcjonalnie: po sklonowaniu w Codespaces usuń .git, aby odzyskać dodatkowe miejsce (zobacz powyższe polecenia usuwania).
- Uwaga: jeśli wolisz otworzyć repozytorium bezpośrednio w Codespaces (bez dodatkowego klonowania), pamiętaj, że Codespaces skonfiguruje środowisko devcontainer i może mimo to udostępnić więcej zasobów, niż potrzebujesz.

#### Wskazówki

- Jeśli chcesz wprowadzać zmiany i je/zatwierdzać, zawsze zastąp URL klonowania URL-em swojego forka.
- Jeśli później będziesz potrzebować większej historii lub większej liczby plików, możesz je pobrać albo zmienić sparse-checkout, aby uwzględnić dodatkowe foldery.

## Uruchamianie kodu

Ten kurs zawiera serię notatników Jupyter, które możesz uruchamiać, aby zdobyć praktyczne doświadczenie w tworzeniu agentów AI.

Notatniki Foundry korzystają z **Microsoft Agent Framework (MAF)**. `FoundryChatClient` wysyła żądania do **interfejsu Responses API w projekcie Foundry**. Agent i jego narzędzia Python działają w jądrze; wywołanie `as_agent()` nie publikuje hostowanego agenta.

Poniższe instrukcje dotyczą `*-python-agent-framework.ipynb` notatników. Pozostałe przykłady w Pythonie, w tym osobne notatniki Azure OpenAI i modeli lokalnych, mają własne wymagania wstępne.

## Wymagania

- Python 3.12+
  - **UWAGA**: Jeśli nie masz zainstalowanego Python3.12, zainstaluj go. Następnie utwórz środowisko wirtualne za pomocą python3.12, aby mieć pewność, że zainstalowane zostaną wersje określone w pliku requirements.txt.
  
    >Przykład

    Utwórz katalog środowiska wirtualnego Python:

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

- .NET 10+: W przypadku przykładów kodu w .NET zainstaluj [zestaw SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) lub nowszy. Następnie sprawdź zainstalowaną wersję zestawu SDK .NET:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — wymagane do uwierzytelniania. Zainstaluj z [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Subskrypcja Azure** — wymagana do uzyskania dostępu do Microsoft Foundry i Microsoft Foundry Agent Service.
- **Projekt Microsoft Foundry** — projekt z wdrożonym modelem (np. `gpt-5-mini`). Zobacz [Krok 1](#step-1-create-a-microsoft-foundry-project) poniżej.

W głównym katalogu tego repozytorium znajduje się `requirements.txt` plik zawierający wszystkie wymagane pakiety Python do uruchamiania przykładów kodu.

Możesz je zainstalować, uruchamiając w terminalu następujące polecenie w głównym katalogu repozytorium:

```bash
pip install -r requirements.txt
```

Zalecamy utworzenie wirtualnego środowiska Python, aby uniknąć konfliktów i problemów.

## Konfiguracja VSCode

Upewnij się, że w VSCode używasz właściwej wersji Pythona.

![obraz](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Konfigurowanie Microsoft Foundry i Microsoft Foundry Agent Service

### Krok 1: Utwórz projekt Microsoft Foundry

Do uruchomienia notatników potrzebny jest projekt Microsoft Foundry **projekt** z wdrożonym modelem. Jeśli masz już do niego dostęp, przejdź do kroku 2. W przeciwnym razie utwórz projekt w bieżącym środowisku Microsoft Foundry; hub nie jest wymagany.

1. Przejdź do [ai.azure.com](https://ai.azure.com) i zaloguj się za pomocą konta Azure.
2. Wybierz **Utwórz projekt** i postępuj zgodnie z instrukcjami, aby utworzyć projekt.
3. W projekcie przejdź do **Tworzenie** → **Modele**, wybierz obsługiwany model i wdróż go.

### Krok 2: Pobierz punkt końcowy projektu i nazwę wdrożenia modelu

W portalu Microsoft Foundry otwórz swój projekt:

- **Punkt końcowy projektu** — przejdź na stronę **Przegląd** i skopiuj URL punktu końcowego.

![Parametry połączenia projektu](../../../translated_images/pl/project-endpoint.8cf04c9975bbfbf1.webp)

- **Nazwa wdrożenia modelu** — przejdź do **Tworzenie** → **Modele**, wybierz wdrożony model i zanotuj jego nazwę wdrożenia.

### Krok 3: Zaloguj się do Azure za pomocą `az login`

Uruchom `az login` w terminalu **na komputerze lub w środowisku Codespace, w którym działa jądro Jupyter**. Wybierz subskrypcję zawierającą projekt z kroku 1.

#### Osobiste konta Microsoft

Osobiste konto Microsoft (na przykład `@hotmail.com` lub `@outlook.com`) z bezpłatną subskrypcją Azure albo subskrypcją z płatnością zgodnie z użyciem może służyć do korzystania z tych notatników. Nie **musisz** mieć konta służbowego lub szkolnego ani nowej dzierżawy. Twoja subskrypcja jest już skojarzona z dzierżawą Microsoft Entra, często nazywaną **Katalogiem domyślnym**. Nadal potrzebujesz dostępnego wdrożenia modelu i przydziału; wywołania modelu mogą wiązać się z opłatami.

W portalu Azure przełącz się na katalog zawierający Twoją subskrypcję i skopiuj **Microsoft Entra ID → Przegląd → Identyfikator dzierżawy**. Jeśli w CLI wybrano już właściwą subskrypcję, `az account show --query tenantId -o tsv` zwróci ten sam identyfikator. Zastąp poniższe symbole zastępcze (łącznie z nawiasami ostrymi):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Dlaczego `az login`?** Te notatniki korzystają z `AzureCliCredential` dzięki czemu używają tożsamości CLI, którą wybrano, a nie innego konta zapisanego w pamięci podręcznej edytora. Klucz API modelu nie jest wymagany. Zwykle nie **trzeba** przekazywać `--scope`: zestaw SDK pobiera token dla usługi. Jeśli CLI wyraźnie poprosi o ponowne zalogowanie w celu uzyskania dostępu do Foundry, użyj `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Zachowaj `https://` prefiks.

#### Przyznaj osobie uczącej się dostęp do projektu

Aby uruchamiać te notatniki z istniejącym wdrożeniem, przypisz rolę **Foundry User** (wcześniej znaną jako **Azure AI User**) w zakresie **projektu Foundry**, lub równoważne uprawnienia do płaszczyzny danych odziedziczone po zasobie nadrzędnym. Ta rola umożliwia wykonywanie inferencji w projekcie i tworzenie agentów. Uprawnienie do wyświetlania zasobu Azure lub zarządzania nim samo w sobie nie zapewnia dostępu do płaszczyzny danych. Utworzenie projektu i wdrożenie modelu w kroku 1 to osobne zadania administracyjne.

W projekcie, w sekcji **Kontrola dostępu (IAM)**, sprawdź uprawnienia dostępu osoby uczącej się przed przypisaniem roli. W razie potrzeby poproś osobę z uprawnieniami do przypisywania ról w tym zakresie (na przykład osobę z rolą **Właściciel** w tym zakresie) o uruchomienie następującego polecenia. Użyj **identyfikatora obiektu użytkownika w dzierżawie projektu**, a nie adresu e-mail, identyfikatora dzierżawy ani identyfikatora subskrypcji. Osoba ucząca się może go uzyskać po zalogowaniu za pomocą `az ad signed-in-user show --query id -o tsv`. Skopiuj pełny identyfikator zasobu Azure projektu **identyfikator zasobu** (kończący się na `/accounts/<account>/projects/<project>`) z właściwości projektu w portalu; to **nie** jest punkt końcowy HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

To stabilny identyfikator roli zalecany w dokumencie [Microsoft Learn: kontrola dostępu oparta na rolach dla Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Zastosowanie nowego przypisania może potrwać kilka minut.

### Krok 4: Utwórz plik `.env` pliku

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
| `AZURE_TENANT_ID` (opcjonalnie) | Ustaw identyfikator dzierżawy z kroku 3, aby kierować żądania tokenów do katalogu projektu. Pozostaw puste, aby użyć aktywnego katalogu CLI. |

To wystarczy w przypadku większości lekcji! Notatniki będą uwierzytelniać się automatycznie za pośrednictwem `az login` sesji.

### Krok 5: Zainstaluj zależności Pythona

```bash
pip install -r requirements.txt
```

Uruchom to polecenie w utworzonym wcześniej środowisku wirtualnym, a następnie wybierz to środowisko jako jądro Jupyter notatnika.

### Sprawdź konfigurację

- [ ] Uruchom `az account show` w środowisku jądra. Sprawdź, czy `tenantId` i subskrypcja `id` zgadzają się z katalogiem i subskrypcją wyświetlanymi dla projektu Foundry w portalu Azure.
- [ ] Uruchom `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Znacznik czasu oznacza, że Entra wydała token Foundry; zapytanie nie wyświetla samego tokenu. To **nie** sprawdza uprawnień do projektu.
- [ ] Otwórz zasób Foundry i projekt należące do tej subskrypcji. Porównaj **Przegląd → Punkt końcowy projektu** z `AZURE_AI_PROJECT_ENDPOINT` w Twoim `.env`, w tym nazwę hosta konta i `/api/projects/<project-name>`. Sprawdź nazwę wdrożenia w tym samym projekcie. Sam URL nie określa subskrypcji ani dzierżawy.
- [ ] Po `az login`, `az account set` lub `.env` zmianie uruchom ponownie jądro Jupyter, a następnie uruchom notatnik od pierwszej komórki. Kontrole wstępne sprawdzają konfigurację i pobranie tokenu; pierwsze uruchomienie agenta sprawdza dostęp do usługi. Nie udostępniaj tokenów ani niezanonimizowanych danych konta, prosząc o pomoc.

## Konfiguracja opcjonalna: Foundry IQ (Azure AI Search; lekcje 5 i 16)

W lekcjach 5 i 16 domyślnie używana jest **baza wiedzy w pamięci** . Lekcja 5 nigdy nie łączy się z usługą Search. Lekcja 16 korzysta z istniejącego indeksu tylko wtedy, gdy ustawiono **oba** `AZURE_SEARCH_SERVICE_ENDPOINT` i `AZURE_SEARCH_API_KEY` . Indeks jest tylko odpytywany, dlatego użyj **klucza zapytań**, a nie klucza administratora. Zobacz [wymagania wstępne lekcji 16](../16-deploying-scalable-agents/README.md#prerequisites) dotyczące pól indeksu.

Poniższe kroki RBAC dotyczą osobnego przewodnika tworzenia indeksu i własnego kodu. Pomiń je w przypadku notatników z lekcji; nie włączają one bezkluczowego dostępu do Search w lekcji 16.

1. **Włącz dostęp oparty na rolach** w usłudze Search:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Przypisz sobie wymagane role** (tworzenia/ładowania indeksów i wykonywania zapytań):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Dodaj punkt końcowy** do swojego `.env` pliku:

| Zmienna | Gdzie ją znaleźć |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portal Azure → Twój zasób **Azure AI Search** → **Przegląd** → URL |
| `AZURE_SEARCH_API_KEY` | W przypadku opcjonalnej integracji z lekcją 16: portal Azure → usługa Search → **Ustawienia** → **Klucze** → **Zarządzaj kluczami zapytań** |

> **Dlaczego warto korzystać z dostępu bez klucza?** Klucze administratora zapewniają pełny dostęp do zapisu w usłudze Search i mogą wyciec za pośrednictwem `.env` plików. Przy użyciu RBAC wykorzystywana jest Twoja `az login` tożsamość — ten sam bezkluczowy schemat Entra ID, z którego korzystają notatniki kursu (za pośrednictwem `AzureCliCredential` / `DefaultAzureCredential`). Zobacz [Nawiązywanie połączenia z Azure AI Search przy użyciu ról](https://learn.microsoft.com/azure/search/search-security-rbac).

Zobacz [przewodnik konfiguracji Azure AI Search](./AzureSearch.md) z pełnymi przykładami tworzenia indeksu w Pythonie i .NET.

## Dodatkowa konfiguracja notatników, które bezpośrednio wywołują Azure OpenAI

Wariant Azure OpenAI z Lekcji 2 oraz notebook z komunikatem systemowym z Lekcji 6 wywołują **Azure OpenAI** bezpośrednio, zamiast korzystać z projektu Foundry. Ustawiaj poniższe zmienne tylko dla przykładów, które z nich korzystają; nie są wymagane do `*-python-agent-framework.ipynb`.

| Zmienna | Gdzie ją znaleźć |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure Portal → zasób **Azure OpenAI** → **Klucze i punkt końcowy** → Punkt końcowy (np. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Nazwa wdrożonego modelu (np. `gpt-5-mini`) obsługującego Responses API |
| `AZURE_OPENAI_API_KEY` | Opcjonalnie — tylko jeśli używasz uwierzytelniania za pomocą klucza zamiast `az login` / Entra ID |

> Responses API korzysta ze stabilnego punktu końcowego `/openai/v1/` , więc nie jest wymagany `api-version` . Zaloguj się za pomocą `az login` , aby używać uwierzytelniania Entra ID bez klucza.

## Alternatywny dostawca: MiniMax (zgodny z OpenAI)

[MiniMax](https://platform.minimaxi.com/) oferuje modele z dużym oknem kontekstowym (do 204 tys. tokenów) za pośrednictwem interfejsu API zgodnego z OpenAI. Ponieważ `OpenAIChatClient` Microsoft Agent Framework działa z dowolnym punktem końcowym zgodnym z OpenAI, możesz używać MiniMax jako bezpośredniej alternatywy w lekcjach korzystających z `OpenAIChatClient`.

Dodaj te zmienne do pliku `.env` :

| Zmienna | Gdzie ją znaleźć |
|----------|-----------------|
| `MINIMAX_API_KEY` | [platformie MiniMax](https://platform.minimaxi.com/) → Klucze API |
| `MINIMAX_BASE_URL` | Użyj `https://api.minimax.io/v1` (wartości domyślnej) |
| `MINIMAX_MODEL_ID` | Nazwa modelu do użycia (np. `MiniMax-M3`) |

**Przykładowe modele**: `MiniMax-M3` (zalecane), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (szybsze odpowiedzi). Nazwy i dostępność modeli mogą się zmieniać, a dostęp do danego modelu może zależeć od Twojego konta.

Przykłady kodu korzystające z `OpenAIChatClient` (np. przepływ pracy rezerwacji hotelu z Lekcji 14) automatycznie wykryją i użyją konfiguracji MiniMax, gdy ustawiono `MINIMAX_API_KEY` .

## Alternatywny dostawca: Novita AI (zgodny z OpenAI)

[Novita AI](https://novita.ai/llm-api) oferuje interfejs API zgodny z OpenAI dla modeli LLM typu open source i najnowszych modeli (DeepSeek, Llama, Qwen i inne). Ponieważ `OpenAIChatClient` Microsoft Agent Framework działa z dowolnym punktem końcowym zgodnym z OpenAI, możesz używać Novita AI jako bezpośredniej alternatywy dla Azure OpenAI lub OpenAI.

Dodaj te zmienne do pliku `.env` :

| Zmienna | Gdzie ją znaleźć |
|----------|-----------------|
| `NOVITA_API_KEY` | [panelu Novita AI](https://novita.ai/settings/key-management) → Klucze API |
| `NOVITA_BASE_URL` | Użyj `https://api.novita.ai/openai/v1` (wartości domyślnej) |
| `NOVITA_MODEL_ID` | Nazwa modelu do użycia (np. `moonshotai/kimi-k3`) |

**Przykładowe modele**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI udostępnia również wiele innych rodzin modeli open source (Llama, Qwen, GLM i inne) — sprawdź [bibliotekę modeli Novita AI](https://novita.ai/llm-api) , aby zobaczyć aktualną listę dostępnych modeli i ich identyfikatorów.

Obecne przykłady nie korzystają automatycznie ze zmiennych `NOVITA_*` . Aby używać Novita AI, przekaż te wartości jawnie podczas tworzenia `OpenAIChatClient` w uruchamianym przykładzie.

## Alternatywny dostawca: Foundry Local (Uruchamiaj modele na urządzeniu)

[Foundry Local](https://foundrylocal.ai) to lekkie środowisko uruchomieniowe, które pobiera, zarządza modelami językowymi i udostępnia je **w całości na Twoim komputerze** za pośrednictwem interfejsu API zgodnego z OpenAI — bez konieczności korzystania z chmury.

Ponieważ `OpenAIChatClient` Microsoft Agent Framework działa z dowolnym punktem końcowym zgodnym z OpenAI, Foundry Local stanowi lokalną alternatywę dla Azure OpenAI, gotową do użycia bez dodatkowych zmian.

**1. Zainstaluj Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Pobierz i uruchom model** (to również uruchamia usługę lokalną):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Zainstaluj pakiet SDK języka Python** używany do załadowania modelu i uruchomienia lokalnego punktu końcowego:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Skieruj Microsoft Agent Framework do lokalnego modelu:**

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

> **Uwaga:** Foundry Local udostępnia punkt końcowy zgodny z OpenAI dla **Chat Completions** . Używaj go do lokalnego programowania i pracy w trybie offline. Aby korzystać z pełnego zestawu funkcji **Responses API** ( (konwersacji stanowych itp.)), użyj Azure OpenAI lub projektu Microsoft Foundry.

## Dodatkowa konfiguracja Lekcji 8 (Przepływ pracy Bing Grounding)

Przykład warunkowego przepływu pracy z Lekcji 8 korzysta z funkcji **Grounding z Bing Search**. . Wymaga ona osobnego, płatnego zasobu Bing połączonego z projektem Foundry oraz wdrożenia modelu obsługującego to narzędzie. Poproś administratora projektu o przydzielenie zasobu i połączenie go; użytkownicy notebooka na co dzień potrzebują jedynie uprawnień do korzystania z istniejącego połączenia projektu. Zobacz [Agenci Grounding z narzędziami Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) , aby poznać aktualne kroki konfiguracji.

Ustaw tę zmienną w pliku `.env` , jeśli planujesz uruchomić przykład:

| Zmienna | Gdzie ją znaleźć |
|----------|-----------------|
| `BING_CONNECTION_ID` | W projekcie Foundry otwórz sekcję **Połączenia**, wybierz połączenie Bing Search i skopiuj jego pełny identyfikator połączenia projektu. Zobacz [przewodnik konfiguracji Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Rozwiązywanie problemów

### „Uwierzytelnianie w dzierżawie nie powiodło się” lub błędy AADSTS

Sprawdź katalog projektu, a następnie uruchom `az login --tenant "<tenant-id>"` i ponownie wybierz subskrypcję. Jeśli ustawiono `AZURE_TENANT_ID`, ta wartość musi być zgodna. Dokończ wszelkie interaktywne monity MFA lub prośby o zgodę. Jeśli błąd nie ustępuje, użyj konkretnego kodu AADSTS, aby zdiagnozować problem; utworzenie nowego katalogu nie zapewnia dostępu do istniejącego projektu.

### Błąd uprawnień 401 lub 403

Błąd **401** zwykle oznacza, że usługa nie zaakceptowała tokenu: sprawdź logowanie, dzierżawę, punkt końcowy projektu i odbiorcę tokenu w sekcji [Weryfikacja konfiguracji](#verify-your-setup). Błąd **403** po pomyślnym uzyskaniu tokenu zwykle oznacza, że zalogowanemu podmiotowi brakuje roli **Foundry User** w tym projekcie. Przed ponowną próbą sprawdź efektywne przypisanie, zakres i czas propagacji. Pomyślne bezpośrednie wywołanie modelu Azure OpenAI nie potwierdza dostępu do Foundry Agent Service.

### Terminal działa, ale notebook nie

W VS Code użyj opcji **Wybierz jądro** , aby wybrać środowisko Python, w którym zainstalowano `requirements.txt`. W razie wątpliwości sprawdź `import sys; print(sys.executable)` w notebooku. Lokalny terminal, zdalne jądro i Codespace mogą mieć różne sesje CLI. Zaloguj się w środowisku, w którym działa jądro, sprawdź, czy stare zmienne powłoki nie nadpisują `.env`, uruchom ponownie jądro i ponownie wykonaj polecenia, zaczynając od pierwszej komórki. Konto Azure w VS Code może różnić się od `az account show`; te notebooki celowo korzystają z tego drugiego.

Jeśli inny przykład korzysta z `DefaultAzureCredential`, [jego łańcuch poświadczeń](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) może wybrać skonfigurowany w środowisku podmiot usługi, tożsamość zarządzaną lub tożsamość z pamięci podręcznej VS Code przed CLI. Sprawdź, która tożsamość ma rolę w projekcie. W lokalnym ćwiczeniu opartym na CLI użyj `AzureCliCredential` zamiast przypisywać uprawnienia niezamierzonej tożsamości.

### Okno logowania nie działa w systemie Windows lub nie otwiera się zdalnie

W przypadku błędu Windows Web Account Manager (WAM) spróbuj logowania w przeglądarce: uruchom `az config set core.enable_broker_on_windows=false`, a następnie `az login --tenant "<tenant-id>"`. Przywróć opcję `true` , aby ponownie włączyć WAM. W Codespaces, przez SSH lub w innym środowisku bez przeglądarki uruchom `az login --tenant "<tenant-id>" --use-device-code` **w zdalnym terminalu** i postępuj zgodnie z instrukcjami. Zobacz [interaktywne logowanie Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Błędy weryfikacji certyfikatu SSL w systemie macOS

Jeśli używasz systemu macOS i napotkasz błąd podobny do:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Jest to znany problem z Pythonem w systemie macOS, gdzie systemowe certyfikaty SSL nie są automatycznie uznawane za zaufane. Wypróbuj kolejno następujące rozwiązania:

**Opcja 1: Uruchom skrypt Install Certificates języka Python (zalecane)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Opcja 2: Zainstaluj i używaj `truststore`**

```bash
pip install truststore
```

Następnie dodaj poniższy kod na początku notebooka lub skryptu, przed wykonaniem jakichkolwiek wywołań sieciowych:

```python
import truststore
truststore.inject_into_ssl()
```

## Utknąłeś?

Jeśli napotkasz jakiekolwiek problemy podczas uruchamiania tej konfiguracji, dołącz do naszej społeczności <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI na Discordzie</a> lub <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">zgłoś problem</a>.

## Następna lekcja

Możesz już uruchomić kod z tego kursu. Miłej nauki o świecie agentów AI! 

[Wprowadzenie do agentów AI i przypadków ich użycia](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->