# 🌍 Agent podróży AI oparty na Microsoft Agent Framework (.NET)

## 📋 Omówienie scenariusza

Ten przykład pokazuje, jak zbudować inteligentnego agenta do planowania podróży za pomocą Microsoft Agent Framework dla .NET. Agent może automatycznie tworzyć spersonalizowane plany jednodniowych wycieczek do losowych miejsc na całym świecie.

### Najważniejsze możliwości:

- 🎲 **Losowy wybór miejsca docelowego**: Wykorzystuje niestandardowe narzędzie do wyboru miejsc na wakacje
- 🗺️ **Inteligentne planowanie podróży**: Tworzy szczegółowe plany podróży na każdy dzień
- 🔄 **Przesyłanie strumieniowe w czasie rzeczywistym**: Obsługuje zarówno natychmiastowe odpowiedzi, jak i odpowiedzi przesyłane strumieniowo
- 🛠️ **Integracja niestandardowych narzędzi**: Pokazuje, jak rozszerzać możliwości agenta

## 🔧 Architektura techniczna

### Główne technologie

- **Microsoft Agent Framework**: Najnowsza implementacja dla platformy .NET do tworzenia agentów AI
- **Microsoft Foundry (Responses API)**: Do wnioskowania modelu wykorzystuje Microsoft Foundry Responses API
- **Azure Identity**: Bezpieczne logowanie za pomocą `AzureCliCredential` (`az login`)
- **Bezpieczna konfiguracja**: Zarządzanie punktami końcowymi na podstawie zmiennych środowiskowych

### Główne komponenty

1. **AIAgent**: Główny koordynator agenta, który obsługuje przebieg konwersacji
2. **Niestandardowe narzędzia**: `GetRandomDestination()` funkcja dostępna dla agenta
3. **Klient Responses**: Interfejs konwersacji oparty na Microsoft Foundry Responses
4. **Obsługa przesyłania strumieniowego**: Możliwość generowania odpowiedzi w czasie rzeczywistym

### Wzorzec integracji

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Pierwsze kroki

Agenci w tym przykładzie działają w procesie. Korzystają z interfejsu API Responses projektu do wnioskowania modelu; nie są zarejestrowanymi wersjami agentów w Foundry. Przypięte pakiety SDK oznaczają niektóre typy Responses i narzędzi jako eksperymentalne; przykłady jawnie włączają diagnostykę tych elementów.

### Wymagania wstępne

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) lub nowszy
- Subskrypcja [Azure](https://azure.microsoft.com/free/) z projektem Microsoft Foundry i wdrożonym modelem obsługującym Responses
- Narzędzie [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — zaloguj się za pomocą `az login`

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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Możesz też użyć interfejsu wiersza polecenia dotnet:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Zobacz [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) pełny kod.

## 🎓 Najważniejsze wnioski

1. **Architektura agentów**: Microsoft Agent Framework zapewnia przejrzyste i bezpieczne pod względem typów podejście do tworzenia agentów AI w .NET
2. **Integracja narzędzi**: Funkcje oznaczone atrybutami `[Description]` stają się narzędziami dostępnymi dla agenta
3. **Zarządzanie konfiguracją**: Zmienne środowiskowe i bezpieczna obsługa poświadczeń są zgodne z najlepszymi praktykami .NET
4. **Microsoft Foundry Responses API**: Agent korzysta z Microsoft Foundry Responses API za pośrednictwem zestawu SDK Azure.AI.Projects

## 🔗 Dodatkowe zasoby

- [Dokumentacja Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Zestawy SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->