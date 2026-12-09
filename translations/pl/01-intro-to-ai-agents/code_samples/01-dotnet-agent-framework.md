# 🌍 Agent podróży AI z Microsoft Agent Framework (.NET)

## 📋 Opis scenariusza

Ten przykład pokazuje, jak zbudować inteligentnego agenta do planowania podróży przy użyciu Microsoft Agent Framework dla .NET. Agent może automatycznie generować spersonalizowane plany jednodniowych wycieczek do losowych miejsc na całym świecie.

### Najważniejsze funkcje:

- 🎲 **Wybór losowego miejsca docelowego**: Używa niestandardowego narzędzia do wybierania miejsc na wakacje
- 🗺️ **Inteligentne planowanie podróży**: Tworzy szczegółowe plany podróży na każdy dzień
- 🔄 **Przesyłanie strumieniowe w czasie rzeczywistym**: Obsługuje zarówno natychmiastowe odpowiedzi, jak i odpowiedzi przesyłane strumieniowo
- 🛠️ **Integracja niestandardowych narzędzi**: Pokazuje, jak rozszerzać możliwości agenta

## 🔧 Architektura techniczna

### Główne technologie

- **Microsoft Agent Framework**: Najnowsza implementacja dla platformy .NET do tworzenia agentów AI
- **Microsoft Foundry (Responses API)**: Używa interfejsu Responses API usługi Microsoft Foundry do wnioskowania modelu
- **Azure Identity**: Bezpieczne logowanie za pośrednictwem `AzureCliCredential` (`az login`)
- **Bezpieczna konfiguracja**: Zarządzanie punktami końcowymi na podstawie zmiennych środowiskowych

### Kluczowe komponenty

1. **AIAgent**: Główny koordynator agenta obsługujący przebieg rozmowy
2. **Niestandardowe narzędzia**: Funkcja `GetRandomDestination()` dostępna dla agenta
3. **Klient Responses**: Interfejs rozmowy oparty na Microsoft Foundry Responses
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

## 🚀 Wprowadzenie

Agenty w tym przykładzie działają w procesie. Korzystają z interfejsu Responses API projektu do wnioskowania modelu; nie są zarejestrowanymi wersjami agentów w usłudze Foundry. Przypięte pakiety SDK oznaczają niektóre typy Responses i narzędzi jako eksperymentalne; przykłady jawnie akceptują te ostrzeżenia diagnostyczne.

### Wymagania wstępne

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) lub nowszy
- [Subskrypcja platformy Azure](https://azure.microsoft.com/free/) z projektem Microsoft Foundry i wdrożeniem modelu obsługującym Responses
- [Interfejs wiersza polecenia platformy Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — zaloguj się za pomocą `az login`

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

Lub za pomocą interfejsu wiersza polecenia dotnet:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Pełny kod znajdziesz w pliku [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs).

## 🎓 Najważniejsze wnioski

1. **Architektura agenta**: Microsoft Agent Framework zapewnia przejrzyste, bezpieczne pod względem typów podejście do tworzenia agentów AI na platformie .NET
2. **Integracja narzędzi**: Funkcje oznaczone atrybutami `[Description]` stają się narzędziami dostępnymi dla agenta
3. **Zarządzanie konfiguracją**: Zmienne środowiskowe i bezpieczna obsługa poświadczeń są zgodne z najlepszymi praktykami .NET
4. **Microsoft Foundry Responses API**: Agent korzysta z interfejsu Microsoft Foundry Responses API za pośrednictwem zestawu SDK Azure.AI.Projects

## 🔗 Dodatkowe zasoby

- [Dokumentacja Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Zestawy SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplikacje .NET w pojedynczym pliku](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->