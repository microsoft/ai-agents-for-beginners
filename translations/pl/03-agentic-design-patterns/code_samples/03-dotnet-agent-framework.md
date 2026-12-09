# 🎨 Agentowe wzorce projektowe z Microsoft Foundry (Responses API) (.NET)

## 📋 Cele nauki

Ten przykład przedstawia wzorce projektowe klasy korporacyjnej do tworzenia inteligentnych agentów przy użyciu Microsoft Agent Framework w .NET z integracją Microsoft Foundry (Responses API). Poznasz profesjonalne wzorce i podejścia architektoniczne, dzięki którym agenci są gotowi do wdrożenia produkcyjnego, łatwi w utrzymaniu i skalowalni.

### Korporacyjne wzorce projektowe

- 🏭 **Wzorzec fabryki**: Ustandaryzowane tworzenie agentów z wstrzykiwaniem zależności
- 🔧 **Wzorzec budowniczego**: Płynna konfiguracja i konfigurowanie agentów
- 🧵 **Wzorce bezpieczne wątkowo**: Współbieżne zarządzanie konwersacjami
- 📋 **Wzorzec repozytorium**: Uporządkowane zarządzanie narzędziami i możliwościami

## 🎯 Architektoniczne zalety .NET

### Funkcje korporacyjne

- **Silne typowanie**: Walidacja w czasie kompilacji i obsługa IntelliSense
- **Wstrzykiwanie zależności**: Wbudowana integracja z kontenerem DI
- **Zarządzanie konfiguracją**: Wzorce IConfiguration i Options
- **Async/Await**: Pełna obsługa programowania asynchronicznego

### Wzorce gotowe do wdrożenia produkcyjnego

- **Integracja logowania**: Obsługa ILogger i logowania strukturalnego
- **Kontrole kondycji**: Wbudowane monitorowanie i diagnostyka
- **Walidacja konfiguracji**: Silne typowanie z adnotacjami danych
- **Obsługa błędów**: Ustrukturyzowane zarządzanie wyjątkami

## 🔧 Architektura techniczna

### Podstawowe składniki .NET

- **Microsoft.Extensions.AI**: Ujednolicone abstrakcje usług AI
- **Microsoft.Agents.AI**: Korporacyjny framework orkiestracji agentów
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

## 🏗️ Przedstawione wzorce korporacyjne

### 1. **Wzorce kreacyjne**

- **Fabryka agentów**: Scentralizowane tworzenie agentów ze spójną konfiguracją
- **Wzorzec budowniczego**: Płynne API do złożonej konfiguracji agentów
- **Wzorzec singletonu**: Współdzielone zasoby i zarządzanie konfiguracją
- **Wstrzykiwanie zależności**: Luźne powiązania i możliwość testowania

### 2. **Wzorce behawioralne**

- **Wzorzec strategii**: Wymienne strategie wykonywania narzędzi
- **Wzorzec polecenia**: Hermetyzowane operacje agentów z funkcjami cofania i ponawiania
- **Wzorzec obserwatora**: Sterowanie cyklem życia agentów oparte na zdarzeniach
- **Metoda szablonowa**: Ustandaryzowane przepływy pracy wykonywania agentów

### 3. **Wzorce strukturalne**

- **Wzorzec adaptera**: Warstwa integracji z Microsoft Foundry (Responses API)
- **Wzorzec dekoratora**: Rozszerzanie możliwości agentów
- **Wzorzec fasady**: Uproszczone interfejsy interakcji z agentami
- **Wzorzec proxy**: Leniwe ładowanie i buforowanie w celu zwiększenia wydajności

## 📚 Zasady projektowania w .NET

### Zasady SOLID

- **Pojedyncza odpowiedzialność**: Każdy składnik ma jeden jasno określony cel
- **Otwarte/zamknięte**: Możliwość rozszerzania bez modyfikacji
- **Podstawienie Liskov**: Implementacje narzędzi oparte na interfejsach
- **Segregacja interfejsów**: Ukierunkowane, spójne interfejsy
- **Odwrócenie zależności**: Zależność od abstrakcji, a nie konkretów

### Czysta architektura

- **Warstwa domeny**: Podstawowe abstrakcje agentów i narzędzi
- **Warstwa aplikacji**: Orkiestracja agentów i przepływy pracy
- **Warstwa infrastruktury**: Integracja z Microsoft Foundry (Responses API) i usługami zewnętrznymi
- **Warstwa prezentacji**: Interakcja z użytkownikiem i formatowanie odpowiedzi

## 🔒 Zagadnienia korporacyjne

### Bezpieczeństwo

- **Zarządzanie poświadczeniami**: Bezpieczna obsługa kluczy API za pomocą IConfiguration
- **Walidacja danych wejściowych**: Silne typowanie i walidacja za pomocą adnotacji danych
- **Oczyszczanie danych wyjściowych**: Bezpieczne przetwarzanie i filtrowanie odpowiedzi
- **Rejestrowanie audytowe**: Kompleksowe śledzenie operacji

### Wydajność

- **Wzorce asynchroniczne**: Nieblokujące operacje we/wy
- **Pula połączeń**: Efektywne zarządzanie klientami HTTP
- **Buforowanie**: Buforowanie odpowiedzi w celu zwiększenia wydajności
- **Zarządzanie zasobami**: Prawidłowe wzorce zwalniania i czyszczenia zasobów

### Skalowalność

- **Bezpieczeństwo wątkowe**: Obsługa współbieżnego wykonywania agentów
- **Pula zasobów**: Efektywne wykorzystanie zasobów
- **Zarządzanie obciążeniem**: Ograniczanie szybkości i obsługa presji zwrotnej
- **Monitorowanie**: Metryki wydajności i kontrole kondycji

## 🚀 Wdrażanie produkcyjne

- **Zarządzanie konfiguracją**: Ustawienia specyficzne dla środowiska
- **Strategia logowania**: Logowanie strukturalne z identyfikatorami korelacji
- **Obsługa błędów**: Globalna obsługa wyjątków z odpowiednim odzyskiwaniem
- **Monitorowanie**: Application Insights i liczniki wydajności
- **Testowanie**: Testy jednostkowe, testy integracyjne i wzorce testowania obciążenia

Gotowi do tworzenia inteligentnych agentów klasy korporacyjnej w .NET? Zaprojektujmy coś solidnego! 🏢✨

## 🚀 Pierwsze kroki

Agenci w tym przykładzie działają w procesie. Wywołują interfejs Responses API projektu w celu wnioskowania modelu; nie są zarejestrowanymi wersjami agentów w Foundry. Przypięte pakiety SDK oznaczają niektóre typy Responses i narzędzi jako eksperymentalne; przykłady jawnie włączają te diagnostyczne komunikaty.

### Wymagania wstępne

- [Zestaw SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) lub nowszy
- [Subskrypcja Azure](https://azure.microsoft.com/free/) z projektem Microsoft Foundry i wdrożeniem modelu obsługującym Responses
- [Interfejs wiersza polecenia Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — zaloguj się za pomocą `az login`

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

Lub użyj interfejsu wiersza polecenia dotnet:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Pełny kod znajdziesz w pliku [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->