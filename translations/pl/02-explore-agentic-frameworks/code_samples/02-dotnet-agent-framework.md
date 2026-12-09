# 🔍 Poznaj Microsoft Agent Framework — podstawowy agent (.NET)

## 📋 Cele nauki

W tym przykładzie poznasz podstawowe koncepcje Microsoft Agent Framework, korzystając z prostej implementacji agenta w .NET. Poznasz kluczowe wzorce agentów i dowiesz się, jak inteligentne agenty działają od środka, wykorzystując język C# i ekosystem .NET.

### Czego się dowiesz

- 🏗️ **Architektura agenta**: Poznasz podstawową strukturę agentów AI w .NET
- 🛠️ **Integracja narzędzi**: Dowiesz się, jak agenty korzystają z funkcji zewnętrznych, aby rozszerzać swoje możliwości  
- 💬 **Przebieg konwersacji**: Dowiesz się, jak zarządzać wieloetapowymi konwersacjami i kontekstem za pomocą zarządzania sesjami
- 🔧 **Wzorce konfiguracji**: Poznasz najlepsze praktyki konfigurowania agentów i zarządzania nimi w .NET

## 🎯 Omówione kluczowe koncepcje

### Zasady frameworków agentowych

- **Autonomia**: Jak agenty podejmują niezależne decyzje, korzystając z abstrakcji AI platformy .NET
- **Reaktywność**: Reagowanie na zmiany w otoczeniu i dane wejściowe użytkownika
- **Proaktywność**: Podejmowanie inicjatywy na podstawie celów i kontekstu
- **Zdolności społeczne**: Interakcja w języku naturalnym z wykorzystaniem sesji agentów

### Komponenty techniczne

- **AIAgent**: Podstawowa orkiestracja agenta i zarządzanie konwersacją (.NET)
- **Funkcje narzędzi**: Rozszerzanie możliwości agenta za pomocą metod i atrybutów C#
- **Integracja z Microsoft Foundry**: Wykorzystywanie modeli językowych za pośrednictwem interfejsu Responses API platformy Microsoft Foundry
- **Bezpieczna konfiguracja**: Zarządzanie punktami końcowymi na podstawie zmiennych środowiskowych

## 🔧 Stos technologiczny

### Główne technologie

- Microsoft Agent Framework (.NET)
- Integracja z Microsoft Foundry (Responses API)
- Wzorce korzystania z klienta Azure.AI.Projects
- Konfiguracja na podstawie zmiennych środowiskowych procesu

### Możliwości agenta

- Rozumienie i generowanie języka naturalnego
- Wywoływanie funkcji i korzystanie z narzędzi za pomocą atrybutów C#
- Odpowiedzi uwzględniające kontekst dzięki sesjom konwersacji
- Rozszerzalna architektura wykorzystująca wzorce wstrzykiwania zależności

## 📚 Porównanie frameworków

W tym przykładzie pokazano podejście Microsoft Agent Framework w porównaniu z innymi frameworkami agentowymi:

| Funkcja | Microsoft Agent Framework | Inne frameworki |
|---------|-------------------------|------------------|
| **Integracja** | Natywny ekosystem Microsoft | Zróżnicowana zgodność |
| **Prostota** | Przejrzyste, intuicyjne API | Często złożona konfiguracja |
| **Rozszerzalność** | Łatwa integracja narzędzi | Zależna od frameworka |
| **Gotowość do zastosowań korporacyjnych** | Stworzony z myślą o środowiskach produkcyjnych | Zależy od frameworka |

## 🚀 Pierwsze kroki

Agenty w tym przykładzie działają w procesie. Wywołują interfejs Responses API projektu w celu wnioskowania modelu; nie są zarejestrowanymi wersjami agentów w Foundry. W przypiętych pakietach SDK niektóre typy Responses i narzędzi są oznaczone jako eksperymentalne; przykłady jawnie akceptują związane z nimi diagnostyki.

### Wymagania wstępne

- [Pakiet SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) lub nowszy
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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Lub za pomocą interfejsu wiersza polecenia dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Pełny kod znajdziesz w pliku [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs).

## 🎓 Najważniejsze wnioski

1. **Architektura agenta**: Microsoft Agent Framework zapewnia przejrzyste, bezpieczne typowo podejście do tworzenia agentów AI w .NET
2. **Integracja narzędzi**: Funkcje oznaczone atrybutami `[Description]` stają się narzędziami dostępnymi dla agenta
3. **Kontekst konwersacji**: Zarządzanie sesjami umożliwia prowadzenie wieloetapowych konwersacji z pełnym uwzględnieniem kontekstu
4. **Zarządzanie konfiguracją**: Zmienne środowiskowe i bezpieczna obsługa poświadczeń są zgodne z najlepszymi praktykami .NET
5. **Microsoft Foundry Responses API**: Agent korzysta z interfejsu Microsoft Foundry Responses API za pośrednictwem pakietu SDK Azure.AI.Projects

## 🔗 Dodatkowe zasoby

- [Dokumentacja Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Pakiety SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplikacje .NET z pojedynczym plikiem](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->