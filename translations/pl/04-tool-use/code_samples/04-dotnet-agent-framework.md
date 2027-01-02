# 🛠️ Zaawansowane użycie narzędzi z Microsoft Foundry (Responses API) (.NET)

## 📋 Cele nauki

Ten notes demonstruje wzorce integracji narzędzi klasy enterprise z użyciem Microsoft Agent Framework w .NET i Microsoft Foundry (Responses API). Nauczysz się tworzyć zaawansowanych agentów z wieloma wyspecjalizowanymi narzędziami, wykorzystując#silne typowanie języka C# i funkcje platformy .NET przeznaczone dla przedsiębiorstw.

### Zaawansowane możliwości narzędzi, które poznasz

- 🔧 **Architektura wielonarzędziowa**: Tworzenie agentów z wieloma wyspecjalizowanymi możliwościami
- 🎯 **Bezpieczne typowanie wykonywania narzędzi**: Wykorzystanie języka C#z walidacją na etapie kompilacji
- 📊 **Wzorce narzędzi dla przedsiębiorstw**: Projektowanie narzędzi gotowych do produkcji i obsługa błędów
- 🔗 **Kompozycja narzędzi**: Łączenie narzędzi na potrzeby złożonych procesów biznesowych

## 🎯 Zalety architektury narzędzi .NET

### Funkcje narzędzi dla przedsiębiorstw

- **Walidacja na etapie kompilacji**: Silne typowanie zapewnia poprawność parametrów narzędzi
- **Wstrzykiwanie zależności**: Integracja z kontenerem IoC na potrzeby zarządzania narzędziami
- **Asynchroniczne/wzorce await**: Nieblokujące wykonywanie narzędzi z właściwym zarządzaniem zasobami
- **Rejestrowanie strukturalne**: Wbudowana integracja rejestrowania na potrzeby monitorowania wykonywania narzędzi

### Wzorce gotowe do produkcji

- **Obsługa wyjątków**: Kompleksowe zarządzanie błędami z użyciem typowanych wyjątków
- **Zarządzanie zasobami**: Właściwe wzorce zwalniania zasobów i zarządzanie pamięcią
- **Monitorowanie wydajności**: Wbudowane metryki i liczniki wydajności
- **Zarządzanie konfiguracją**: Bezpieczna typowo konfiguracja z walidacją

## 🔧 Architektura techniczna

### Podstawowe składniki narzędzi .NET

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

- **Konektory API**: Integracja z usługami RESTful za pomocą HttpClient
- **Narzędzia bazodanowe**: Integracja z Entity Framework na potrzeby dostępu do danych
- **Operacje na plikach**: Bezpieczne operacje na systemie plików z walidacją
- **Usługi zewnętrzne**: Wzorce integracji z usługami innych firm

### 3. **Narzędzia pomocnicze**

- **Przetwarzanie tekstu**: Narzędzia do manipulowania ciągami znaków i ich formatowania
- **Data/operacje na czasie**: obliczenia dat uwzględniające ustawienia regionalne/i czasu
- **Narzędzia matematyczne**: Precyzyjne obliczenia i operacje statystyczne
- **Narzędzia walidacyjne**: Walidacja reguł biznesowych i weryfikacja danych

Chcesz tworzyć w .NET agentów klasy enterprise z zaawansowanymi narzędziami o bezpiecznym typowaniu? Zaprojektujmy profesjonalne rozwiązania! 🏢⚡

## 🚀 Pierwsze kroki

Agenci w tym przykładzie działają w procesie. Wywołują projektowe API Responses w celu wnioskowania modelu; nie są zarejestrowanymi wersjami agentów w Foundry. Przypięte pakiety SDK oznaczają niektóre typy Responses i narzędzi jako eksperymentalne; przykłady jawnie włączają obsługę tych diagnostyk.

### Wymagania wstępne

- [Zestaw SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) lub nowszy
- Subskrypcja [Azure](https://azure.microsoft.com/free/) z projektem Microsoft Foundry i wdrożeniem modelu obsługującym Responses
- Interfejs [wiersza poleceń Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — zaloguj się za pomocą `az login`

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

Lub użyj interfejsu wiersza poleceń dotnet:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Zobacz [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) pełny kod.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->