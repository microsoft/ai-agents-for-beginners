# 🛠️ Zaawansowane użycie narzędzi w Microsoft Foundry (Responses API) (.NET)

## 📋 Cele nauki

Ten notes demonstruje wzorce integracji narzędzi klasy enterprise z użyciem Microsoft Agent Framework w .NET i Microsoft Foundry (Responses API). Nauczysz się tworzyć zaawansowanych agentów z wieloma wyspecjalizowanymi narzędziami, wykorzystując silne typowanie języka C# i funkcje .NET przeznaczone dla rozwiązań enterprise.

### Zaawansowane możliwości narzędzi, które opanujesz

- 🔧 **Architektura wielonarzędziowa**: Tworzenie agentów o wielu wyspecjalizowanych możliwościach
- 🎯 **Bezpieczne typowo wykonywanie narzędzi**: Wykorzystanie walidacji podczas kompilacji w języku C#
- 📊 **Wzorce narzędzi klasy enterprise**: Gotowe do wdrożenia narzędzia i obsługa błędów
- 🔗 **Komponowanie narzędzi**: Łączenie narzędzi na potrzeby złożonych przepływów pracy

## 🎯 Zalety architektury narzędzi .NET

### Funkcje narzędzi klasy enterprise

- **Walidacja podczas kompilacji**: Silne typowanie zapewnia poprawność parametrów narzędzi
- **Wstrzykiwanie zależności**: Integracja z kontenerem IoC na potrzeby zarządzania narzędziami
- **Wzorce async/await**: Nieblokujące wykonywanie narzędzi z prawidłowym zarządzaniem zasobami
- **Rejestrowanie strukturalne**: Wbudowana integracja rejestrowania na potrzeby monitorowania wykonywania narzędzi

### Wzorce gotowe do wdrożenia produkcyjnego

- **Obsługa wyjątków**: Kompleksowe zarządzanie błędami z użyciem wyjątków określonych typami
- **Zarządzanie zasobami**: Prawidłowe wzorce zwalniania zasobów i zarządzanie pamięcią
- **Monitorowanie wydajności**: Wbudowane metryki i liczniki wydajności
- **Zarządzanie konfiguracją**: Bezpieczna typowo konfiguracja z walidacją

## 🔧 Architektura techniczna

### Główne składniki narzędzi .NET

- **Microsoft.Extensions.AI**: Ujednolicona warstwa abstrakcji narzędzi
- **Microsoft.Agents.AI**: Orkiestracja narzędzi klasy enterprise
- **Microsoft Foundry (Responses API)**: Wydajny klient API z pulą połączeń

### Potok wykonywania narzędzi

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Kategorie i wzorce narzędzi

### 1. **Narzędzia do przetwarzania danych**

- **Walidacja danych wejściowych**: Silne typowanie z adnotacjami danych
- **Operacje transformacji**: Bezpieczna typowo konwersja i formatowanie danych
- **Logika biznesowa**: Narzędzia do obliczeń i analiz specyficznych dla danej domeny
- **Formatowanie danych wyjściowych**: Generowanie ustrukturyzowanych odpowiedzi

### 2. **Narzędzia integracyjne** 

- **Łączniki API**: Integracja z usługami REST przy użyciu HttpClient
- **Narzędzia baz danych**: Integracja z Entity Framework na potrzeby dostępu do danych
- **Operacje na plikach**: Bezpieczne operacje na systemie plików z walidacją
- **Usługi zewnętrzne**: Wzorce integracji z usługami innych firm

### 3. **Narzędzia pomocnicze**

- **Przetwarzanie tekstu**: Narzędzia do manipulowania ciągami znaków i ich formatowania
- **Operacje na datach i czasie**: Obliczenia daty i czasu uwzględniające ustawienia regionalne
- **Narzędzia matematyczne**: Precyzyjne obliczenia i operacje statystyczne
- **Narzędzia walidacyjne**: Walidacja reguł biznesowych i weryfikacja danych

Chcesz tworzyć agentów klasy enterprise z zaawansowanymi, bezpiecznymi typowo narzędziami w .NET? Zaprojektujmy profesjonalne rozwiązania! 🏢⚡

## 🚀 Pierwsze kroki

Agenty w tym przykładzie działają w procesie. Wywołują projektowe API Responses w celu wnioskowania modelu; nie są zarejestrowanymi wersjami agentów w Foundry. Przypięte pakiety SDK oznaczają niektóre typy Responses i narzędzi jako eksperymentalne; w przykładach jawnie włączono obsługę tych diagnostyk.

### Wymagania wstępne

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) lub nowszy
- [Subskrypcja platformy Azure](https://azure.microsoft.com/free/) z projektem Microsoft Foundry i wdrożeniem modelu obsługującym Responses
- [Interfejs wiersza poleceń platformy Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — zaloguj się za pomocą `az login`

### Wymagane zmienne środowiskowe

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### Przykładowy kod

Aby uruchomić przykład kodu,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Lub przy użyciu interfejsu wiersza poleceń dotnet:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Zobacz [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs), aby zapoznać się z kompletnym kodem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->