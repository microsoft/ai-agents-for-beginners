# 🤝 Korporacyjne systemy przepływów pracy z wieloma agentami (.NET)

## 📋 Cele nauki

Ten notatnik pokazuje, jak tworzyć zaawansowane, korporacyjne systemy z wieloma agentami przy użyciu Microsoft Agent Framework w .NET z Microsoft Foundry (Responses API). Nauczysz się koordynować współpracę wielu wyspecjalizowanych agentów za pomocą uporządkowanych przepływów pracy, wykorzystując korporacyjne funkcje platformy .NET do tworzenia rozwiązań gotowych do wdrożenia produkcyjnego.

**Możliwości systemu z wieloma agentami, które utworzysz:**
- 👥 **Współpraca agentów**: Koordynacja agentów z bezpiecznym typowaniem i walidacją podczas kompilacji
- 🔄 **Orkiestracja przepływów pracy**: Deklaratywne definiowanie przepływów pracy z użyciem asynchronicznych wzorców .NET
- 🎭 **Specjalizacja ról**: Osobowości i obszary specjalizacji agentów o silnych typach
- 🏢 **Integracja korporacyjna**: Wzorce gotowe do wdrożenia produkcyjnego z monitorowaniem i obsługą błędów

## ⚙️ Wymagania wstępne i konfiguracja

Agenci w tym przykładzie działają w procesie. Wywołują projektowe Responses API w celu wnioskowania modelu; nie są zarejestrowanymi wersjami agentów w Foundry. Przypięte pakiety SDK oznaczają niektóre typy Responses i narzędzi jako eksperymentalne; przykłady jawnie włączają te diagnostyczne komunikaty.

**Środowisko programistyczne:**
- SDK .NET 10 lub nowsze
- Visual Studio z obsługą .NET 10 lub VS Code z rozszerzeniem C#
- Projekt Microsoft Foundry z wdrożeniem modelu obsługującym Responses; zaloguj się za pomocą `az login`

**Wymagane pakiety NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfiguracja środowiska** (zmienne powłoki lub nieśledzony plik `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Przykładowy kod

Kompletny, działający kod do tej lekcji znajduje się w dołączonym pliku C#: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Aby uruchomić przykład:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Lub za pomocą interfejsu wiersza poleceń .NET:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Co demonstruje ten przykład

Ten system przepływów pracy z wieloma agentami tworzy usługę rekomendacji podróży z hotelem, która korzysta z dwóch wyspecjalizowanych agentów:

1. **Agent FrontDesk**: Agent podróży, który poleca atrakcje i miejsca
2. **Agent Concierge**: Weryfikuje rekomendacje, aby zapewnić autentyczne doświadczenia, które nie są typowo turystyczne

Agenci współpracują w ramach przepływu pracy, w którym:
- Agent FrontDesk otrzymuje początkową prośbę dotyczącą podróży
- Agent Concierge weryfikuje i udoskonala rekomendację
- Przepływ pracy przesyła odpowiedzi strumieniowo w czasie rzeczywistym

## Kluczowe pojęcia

### Koordynacja agentów
Przykład pokazuje koordynację agentów z bezpiecznym typowaniem przy użyciu Microsoft Agent Framework i walidacji podczas kompilacji.

### Orkiestracja przepływów pracy
Wykorzystuje deklaratywne definiowanie przepływów pracy z użyciem asynchronicznych wzorców .NET do łączenia wielu agentów w potok.

### Odpowiedzi strumieniowe
Implementuje przesyłanie strumieniowe odpowiedzi agentów w czasie rzeczywistym za pomocą asynchronicznych enumerowalnych kolekcji i architektury sterowanej zdarzeniami.

### Integracja korporacyjna
Pokazuje wzorce gotowe do wdrożenia produkcyjnego, w tym:
- Konfigurację zmiennych środowiskowych
- Bezpieczne zarządzanie poświadczeniami
- Obsługę błędów
- Asynchroniczne przetwarzanie zdarzeń

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->