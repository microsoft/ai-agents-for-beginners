# 🎨 Wzorce projektowe agentów z Microsoft Foundry (Responses API) (.NET)

## 📋 Cele nauki

Ten przykład pokazuje wzorce projektowe klasy enterprise do tworzenia inteligentnych agentów za pomocą Microsoft Agent Framework w .NET z integracją (Responses API) . Nauczysz się profesjonalnych wzorców i podejść architektonicznych, dzięki którym agenci są gotowi do wdrożenia produkcyjnego, łatwi w utrzymaniu i skalowalni.

### Wzorce projektowe dla przedsiębiorstw

- 🏭 **Wzorzec fabryki**: Standaryzowane tworzenie agentów z użyciem wstrzykiwania zależności
- 🔧 **Wzorzec budowniczego**: Płynna konfiguracja i konfigurowanie agentów
- 🧵 **Wzorce bezpieczne dla wątków**: Współbieżne zarządzanie konwersacjami
- 📋 **Wzorzec repozytorium**: Zorganizowane zarządzanie narzędziami i możliwościami

## 🎯 Korzyści architektoniczne specyficzne dla .NET

### Funkcje dla przedsiębiorstw

- **Silne typowanie**: Walidacja w czasie kompilacji i obsługa IntelliSense
- **Wstrzykiwanie zależności**: Integracja z wbudowanym kontenerem DI
- **Zarządzanie konfiguracją**: Wzorce IConfiguration i Options
- **Async/Await**: Wbudowana obsługa programowania asynchronicznego

### Wzorce gotowe do wdrożenia produkcyjnego

- **Integracja rejestrowania**: Obsługa ILogger i rejestrowania strukturalnego
- **Kontrole kondycji**: Wbudowane monitorowanie i diagnostyka
- **Walidacja konfiguracji**: Silne typowanie z użyciem adnotacji danych
- **Obsługa błędów**: Strukturalne zarządzanie wyjątkami

## 🔧 Architektura techniczna

### Podstawowe komponenty .NET

- **Microsoft.Extensions.AI**: Ujednolicone abstrakcje usług AI
- **Microsoft.Agents.AI**: Struktura orkiestracji agentów dla przedsiębiorstw
- **Microsoft Foundry (Responses API)**: Wzorce klienta API o wysokiej wydajności
- **System konfiguracji**: Integracja z appsettings.json i środowiskiem

### Implementacja wzorców projektowych

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Zaprezentowane wzorce dla przedsiębiorstw

### 1. **Wzorce kreacyjne**

- **Fabryka agentów**: Scentralizowane tworzenie agentów ze spójną konfiguracją
- **Wzorzec budowniczego**: Płynne API do złożonej konfiguracji agentów
- **Wzorzec Singleton**: Współdzielone zasoby i zarządzanie konfiguracją
- **Wstrzykiwanie zależności**: Luźne powiązania i możliwość testowania

### 2. **Wzorce behawioralne**

- **Wzorzec strategii**: Wymienne strategie wykonywania narzędzi
- **Wzorzec polecenia**: Hermetyzacja operacji agenta z obsługą cofania/ponawiania
- **Wzorzec obserwatora**: Zarządzanie cyklem życia agenta oparte na zdarzeniach
- **Metoda szablonowa**: Standaryzowane przepływy wykonywania agentów

### 3. **Wzorce strukturalne**

- **Wzorzec adaptera**: Microsoft Foundry (Responses API) warstwa integracji
- **Wzorzec dekoratora**: Rozszerzanie możliwości agenta
- **Wzorzec fasady**: Uproszczone interfejsy interakcji z agentem
- **Wzorzec proxy**: Leniwe ładowanie i buforowanie na potrzeby wydajności

## 📚 Zasady projektowe .NET

### Zasady SOLID

- **Pojedyncza odpowiedzialność**: Każdy komponent ma jeden jasno określony cel
- **Otwarte/Zamknięte**: Możliwość rozszerzania bez modyfikacji
- **Podstawienie Liskov**: Implementacje narzędzi oparte na interfejsach
- **Segregacja interfejsów**: Wąskie, spójne interfejsy
- **Odwrócenie zależności**: Zależność od abstrakcji, a nie konkretów

### Czysta architektura

- **Warstwa domeny**: Podstawowe abstrakcje agentów i narzędzi
- **Warstwa aplikacji**: Orkiestracja agentów i przepływy pracy
- **Warstwa infrastruktury**: Microsoft Foundry (Responses API) integracja i usługi zewnętrzne
- **Warstwa prezentacji**: Interakcja z użytkownikiem i formatowanie odpowiedzi

## 🔒 Zagadnienia dla przedsiębiorstw

### Bezpieczeństwo

- **Zarządzanie poświadczeniami**: Bezpieczna obsługa klucza API za pomocą IConfiguration
- **Walidacja danych wejściowych**: Silne typowanie i walidacja adnotacji danych
- **Sanityzacja danych wyjściowych**: Bezpieczne przetwarzanie i filtrowanie odpowiedzi
- **Rejestrowanie audytowe**: Kompleksowe śledzenie operacji

### Wydajność

- **Wzorce asynchroniczne**: Nieblokujące I/O operacje
- **Pula połączeń**: Efektywne zarządzanie klientami HTTP
- **Buforowanie**: Buforowanie odpowiedzi w celu zwiększenia wydajności
- **Zarządzanie zasobami**: Prawidłowe wzorce zwalniania i czyszczenia zasobów

### Skalowalność

- **Bezpieczeństwo wątków**: Obsługa współbieżnego wykonywania agentów
- **Pula zasobów**: Efektywne wykorzystanie zasobów
- **Zarządzanie obciążeniem**: Ograniczanie przepustowości i obsługa przeciążenia
- **Monitorowanie**: Metryki wydajności i kontrole kondycji

## 🚀 Wdrożenie produkcyjne

- **Zarządzanie konfiguracją**: Ustawienia specyficzne dla środowiska
- **Strategia rejestrowania**: Rejestrowanie strukturalne z identyfikatorami korelacji
- **Obsługa błędów**: Globalna obsługa wyjątków z prawidłowym odzyskiwaniem
- **Monitorowanie**: Application Insights i liczniki wydajności
- **Testowanie**: Testy jednostkowe, integracyjne i wzorce testowania obciążeniowego

Gotowy, by tworzyć inteligentnych agentów klasy enterprise w .NET? Zaprojektujmy solidne rozwiązanie! 🏢✨

## 🚀 Pierwsze kroki

Agenci w tym przykładzie działają w procesie. Korzystają z projektowego interfejsu Responses API do wnioskowania modelu; nie są zarejestrowanymi wersjami agentów w Foundry. Przypięte pakiety SDK oznaczają niektóre typy Responses i narzędzi jako eksperymentalne; przykłady jawnie włączają obsługę tych diagnostyk.

### Wymagania wstępne

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) lub nowszy
- Subskrypcja [Azure](https://azure.microsoft.com/free/) z projektem Microsoft Foundry i wdrożeniem modelu obsługującym Responses
- Interfejs [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — zaloguj się za pomocą `az login`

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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Lub użyj interfejsu wiersza poleceń dotnet:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Zobacz [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) aby uzyskać pełny kod.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->