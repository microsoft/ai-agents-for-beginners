# 🔍 Poznajemy Microsoft Agent Framework — podstawowy agent (.NET)

## 📋 Cele nauki

W tym przykładzie poznasz podstawowe koncepcje Microsoft Agent Framework na przykładzie implementacji podstawowego agenta w .NET. Dowiesz się o kluczowych wzorcach agentowych i zrozumiesz, jak działają inteligentni agenci, korzystając z C# i ekosystemu .NET.

### Czego się dowiesz

- 🏗️ **Architektura agenta**: Poznasz podstawową strukturę agentów AI w .NET
- 🛠️ **Integracja narzędzi**: Dowiesz się, jak agenci korzystają z funkcji zewnętrznych, aby rozszerzać swoje możliwości  
- 💬 **Przebieg konwersacji**: Dowiesz się, jak zarządzać wieloturowymi konwersacjami i kontekstem za pomocą zarządzania sesjami
- 🔧 **Wzorce konfiguracji**: Poznasz najlepsze praktyki konfigurowania agentów i zarządzania nimi w .NET

## 🎯 Omówione kluczowe pojęcia

### Zasady działania agentów

- **Autonomia**: Dowiesz się, jak agenci podejmują niezależne decyzje, korzystając z abstrakcji AI w .NET
- **Reaktywność**: Reagowanie na zmiany środowiska i dane wejściowe użytkownika
- **Proaktywność**: Podejmowanie inicjatywy na podstawie celów i kontekstu
- **Zdolności społeczne**: Interakcja w języku naturalnym za pośrednictwem sesji agentów

### Komponenty techniczne

- **AIAgent**: Podstawowa orkiestracja agenta i zarządzanie konwersacją (.NET)
- **Funkcje narzędzi**: Rozszerzanie możliwości agenta za pomocą C# metod i atrybutów
- **Integracja z Microsoft Foundry**: Wykorzystanie modeli językowych za pośrednictwem interfejsu Microsoft Foundry Responses API
- **Bezpieczna konfiguracja**: Zarządzanie punktami końcowymi na podstawie zmiennych środowiskowych

## 🔧 Stos technologiczny

### Kluczowe technologie

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) integracja
- Wzorce korzystania z klienta Azure.AI.Projects
- Konfiguracja na podstawie zmiennych środowiskowych procesu

### Możliwości agenta

- Rozumienie i generowanie języka naturalnego
- Wywoływanie funkcji i korzystanie z narzędzi za pomocą C# atrybutów
- Odpowiedzi uwzględniające kontekst dzięki sesjom konwersacji
- Rozszerzalna architektura wykorzystująca wzorce wstrzykiwania zależności

## 📚 Porównanie frameworków

W tym przykładzie przedstawiono podejście Microsoft Agent Framework w porównaniu z innymi frameworkami agentowymi:

| Funkcja | Microsoft Agent Framework | Inne frameworki |
|---------|-------------------------|------------------|
| **Integracja** | Natywny ekosystem Microsoft | Zróżnicowana kompatybilność |
| **Prostota** | Przejrzyste, intuicyjne API | Często skomplikowana konfiguracja |
| **Rozszerzalność** | Łatwa integracja narzędzi | Zależna od frameworka |
| **Gotowość do zastosowań korporacyjnych** | Stworzony z myślą o środowiskach produkcyjnych | Różni się w zależności od frameworka |

## 🚀 Pierwsze kroki

Agenci w tym przykładzie działają w procesie. Wywołują interfejs Responses API projektu w celu wnioskowania modelu; nie są zarejestrowanymi wersjami agentów w Foundry. Przypięte pakiety SDK oznaczają niektóre typy Responses i narzędzi jako eksperymentalne; w przykładach jawnie włączono obsługę tych diagnostyk.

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Lub za pomocą interfejsu wiersza polecenia dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Zobacz [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) aby wyświetlić cały kod.

## 🎓 Najważniejsze wnioski

1. **Architektura agenta**: Microsoft Agent Framework zapewnia przejrzyste, bezpieczne pod względem typów podejście do tworzenia agentów AI w .NET
2. **Integracja narzędzi**: Funkcje oznaczone atrybutami `[Description]` stają się narzędziami dostępnymi dla agenta
3. **Kontekst konwersacji**: Zarządzanie sesjami umożliwia prowadzenie wieloturowych konwersacji z pełnym uwzględnieniem kontekstu
4. **Zarządzanie konfiguracją**: Zmienne środowiskowe i bezpieczna obsługa poświadczeń są zgodne z najlepszymi praktykami .NET
5. **Microsoft Foundry Responses API**: Agent korzysta z Microsoft Foundry Responses API za pośrednictwem zestawu SDK Azure.AI.Projects

## 🔗 Dodatkowe materiały

- [Dokumentacja Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Zestawy SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplikacje .NET w pojedynczym pliku](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->