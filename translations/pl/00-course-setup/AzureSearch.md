# Przewodnik konfiguracji Foundry IQ (Azure AI Search)

Ten przewodnik opisuje konfigurację usługi i indeksu Azure AI Search na potrzeby przykładów bezpośredniego wyszukiwania w kursie. Aktualna nazwa produktu to **Foundry IQ (Azure AI Search)**. Połączenie indeksu jako zarządzanego narzędzia agenta Foundry to osobna integracja — zobacz [przewodnik dotyczący narzędzia Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Wymagania wstępne

Przed rozpoczęciem upewnij się, że masz:

- Subskrypcję platformy Azure. Jeśli nie masz subskrypcji platformy Azure, możesz utworzyć bezpłatne konto na stronie [Bezpłatne konto platformy Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Krok 1: Utwórz konto usługi Azure Storage

1. Postępuj zgodnie z instrukcjami zawartymi na stronie [Tworzenie konta usługi Azure Storage](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), aby utworzyć nowe konto usługi Azure Storage.
   **UWAGA**: Upewnij się, że typ konta usługi Storage to Standard General Purpose V2.

## Krok 2: Utwórz usługę Foundry IQ (Azure AI Search)

1. Zaloguj się w witrynie [Azure Portal](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. W lewym okienku nawigacji kliknij pozycję **Utwórz zasób**.
3. W polu wyszukiwania wpisz „Azure AI Search” i wybierz pozycję **Azure AI Search** z listy wyników.
4. Kliknij przycisk **Utwórz**.
5. Na karcie **Podstawy** podaj następujące informacje:
   - **Subskrypcja**: Wybierz subskrypcję platformy Azure.
   - **Grupa zasobów**: Utwórz nową grupę zasobów lub wybierz istniejącą.
   - **Nazwa zasobu**: Wprowadź unikatową nazwę usługi wyszukiwania.
   - **Region**: Wybierz region położony najbliżej użytkowników.
   - **Warstwa cenowa**: Wybierz warstwę cenową odpowiednią do swoich wymagań. Na potrzeby testów możesz zacząć od warstwy Bezpłatna.
6. Kliknij pozycję **Przejrzyj i utwórz**.
7. Sprawdź ustawienia i kliknij pozycję **Utwórz**, aby utworzyć usługę wyszukiwania.

## Krok 3: Rozpocznij pracę z Foundry IQ (Azure AI Search)

1. Po zakończeniu wdrażania przejdź do usługi wyszukiwania w witrynie Azure Portal.
2. W okienku przeglądu usługi wyszukiwania skopiuj adres URL. Powinien wyglądać tak: `https://<service-name>.search.windows.net`.
3. **(Zalecane)** Włącz dostęp bezkluczowy za pomocą Microsoft Entra ID (RBAC), zgodnie z opisem w poniższym kroku 4 — klucz nie jest potrzebny. Przykłady w tym przewodniku tworzą/aktualizują indeksy i przekazują dokumenty, co wymaga ról **Search Service Contributor** i **Search Index Data Contributor** (lub — w przypadku uwierzytelniania opartego na kluczu — **głównego klucza administratora**, a nie klucza zapytania). Jeśli nie możesz używać RBAC, otwórz okienko **Ustawienia > Klucze** i skopiuj **główny klucz administratora**.
4. Wykonaj czynności opisane na stronie [Przewodnik szybkiego startu](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new), aby utworzyć indeks, przekazać dane i przeprowadzić wyszukiwanie.

## Krok 4: Korzystanie z narzędzi Azure AI Search

Azure AI Search integruje się z różnymi narzędziami, które rozszerzają możliwości wyszukiwania. Możesz używać interfejsu wiersza polecenia platformy Azure, zestawu SDK języka Python, zestawu SDK platformy .NET i innych narzędzi do zaawansowanej konfiguracji i wykonywania operacji.

### Korzystanie z interfejsu wiersza polecenia platformy Azure

1. Zainstaluj interfejs wiersza polecenia platformy Azure, postępując zgodnie z instrukcjami na stronie [Instalowanie interfejsu wiersza polecenia platformy Azure](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Zaloguj się do interfejsu wiersza polecenia platformy Azure za pomocą polecenia:

   ```bash
   az login
   ```
3. **(Zalecane) Włącz dostęp bezkluczowy za pomocą Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Po włączeniu RBAC przykłady zestawów SDK języków Python i .NET poniżej uwierzytelniają się za pomocą `DefaultAzureCredential`, który podczas lokalnego programowania używa sesji `az login` — klucz administratora nie jest potrzebny. Zobacz [Łączenie się z Azure AI Search przy użyciu ról](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Opcja zapasowa) Uwierzytelnianie oparte na kluczu** — tylko jeśli nie możesz używać RBAC, zapisz również klucz administratora:

#### Zapisz punkt końcowy i klucz API instancji Azure AI Search w zmiennych środowiskowych.

   * **zsh / bash**
     ```bash
     # az search service show has no "endpoint" field; build the URL from the service name.
     export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
     export AZURE_SEARCH_API_KEY=$(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

   * **PowerShell**
     ```powershell
     # az search service show has no "endpoint" field; build the URL from the service name.
     $env:AZURE_SEARCH_SERVICE_ENDPOINT = "https://<service-name>.search.windows.net"
     $env:AZURE_SEARCH_API_KEY = $(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

### Korzystanie z zestawu SDK języka Python

1. Zainstaluj bibliotekę kliencką Azure Cognitive Search i Azure Identity dla języka Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Użyj poniższego kodu w języku Python, aby utworzyć indeks i przekazać dokumenty:

    ```python
    import os
    from azure.identity import DefaultAzureCredential
    from azure.search.documents import SearchClient
    from azure.search.documents.indexes import SearchIndexClient
    from azure.search.documents.indexes.models import SearchIndex, SimpleField, edm

    service_endpoint = os.getenv("AZURE_SEARCH_SERVICE_ENDPOINT")
    index_name = "sample-index"

    # Keyless (recommended): uses your `az login` identity via Entra ID RBAC.
    # Requires the "Search Service Contributor" and "Search Index Data Contributor" roles.
    credential = DefaultAzureCredential()
    # Fallback (key-based auth):
    # from azure.core.credentials import AzureKeyCredential
    # credential = AzureKeyCredential(os.getenv("AZURE_SEARCH_API_KEY"))
    index_client = SearchIndexClient(service_endpoint, credential)

    fields = [
        SimpleField(name="id", type=edm.String, key=True),
        SimpleField(name="content", type=edm.String, searchable=True),
    ]

    index = SearchIndex(name=index_name, fields=fields)

    index_client.create_index(index)

    search_client = SearchClient(service_endpoint, index_name, credential)

    documents = [
        {"id": "1", "content": "Hello world"},
        {"id": "2", "content": "Azure Cognitive Search"}
    ]

    search_client.upload_documents(documents)
    ```

### Korzystanie z zestawu SDK platformy .NET

1. Za pomocą zestawu SDK .NET 10 uruchom następujące polecenie, aby utworzyć indeks i przekazać dokumenty:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Przykład dla platformy .NET używa `DefaultAzureCredential`, który może korzystać podczas lokalnego programowania z logowania do interfejsu wiersza polecenia platformy Azure wykonanego za pomocą `az login`.

2. Zobacz [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs), aby zapoznać się z przypiętymi pakietami, schematem indeksu, przekazywaniem dokumentów i opcjonalnym uwierzytelnianiem opartym na kluczu.

Aby uzyskać więcej informacji, zapoznaj się z następującą dokumentacją:

- [Tworzenie usługi Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Rozpoczęcie pracy z Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Narzędzie Foundry IQ (Azure AI Search) dla agentów](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Podsumowanie

Pomyślnie skonfigurowano usługę Azure AI Search za pomocą witryny Azure Portal i zintegrowanych narzędzi. Możesz teraz poznać bardziej zaawansowane funkcje i możliwości Azure AI Search, aby ulepszyć swoje rozwiązania wyszukiwania.

Aby uzyskać dalszą pomoc, odwiedź [dokumentację Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->