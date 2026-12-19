# 🤝 Systemy przepływów pracy dla przedsiębiorstw z wieloma agentami (.NET)

## 📋 Cele nauki

W tym notatniku pokazano, jak tworzyć zaawansowane systemy z wieloma agentami klasy korporacyjnej przy użyciu Microsoft Agent Framework w .NET i Microsoft Foundry (Responses API). Nauczysz się koordynować pracę wielu wyspecjalizowanych agentów za pomocą ustrukturyzowanych przepływów pracy, wykorzystując funkcje .NET dla przedsiębiorstw do tworzenia gotowych do wdrożenia rozwiązań.

**Funkcje systemu dla przedsiębiorstw z wieloma agentami, które utworzysz:**
- 👥 **Współpraca agentów**: Koordynacja agentów z kontrolą typów i walidacją podczas kompilacji
- 🔄 **Orkiestracja przepływu pracy**: Deklaratywna definicja przepływu pracy z użyciem asynchronicznych wzorców .NET
- 🎭 **Specjalizacja ról**: Silnie typowane osobowości agentów i obszary specjalizacji
- 🏢 **Integracja z systemami przedsiębiorstwa**: Gotowe do wdrożenia wzorce z monitorowaniem i obsługą błędów

## ⚙️ Wymagania wstępne i konfiguracja

Agenci w tym przykładzie działają w procesie. Wywołują interfejs Responses API projektu w celu wnioskowania modelu; nie są zarejestrowanymi wersjami agentów w Foundry. Użyte wersje pakietów SDK oznaczają niektóre typy Responses i narzędzi jako eksperymentalne; przykłady jawnie włączają te diagnostyczne komunikaty.

**Środowisko programistyczne:**
- Zestaw SDK .NET 10 lub nowszy
- Visual Studio z obsługą .NET 10 lub VS Code z rozszerzeniem C# rozszerzenie
- Projekt Microsoft Foundry z wdrożonym modelem obsługującym Responses; zaloguj się za pomocą `az login`

**Wymagane pakiety NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfiguracja środowiska** (zmiennych powłoki lub nieśledzonego `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Przykładowy kod

Pełny, działający kod tej lekcji znajduje się w dołączonym pliku C# plik: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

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

## Co pokazuje ten przykład

Ten system przepływu pracy z wieloma agentami tworzy usługę rekomendacji podróży hotelowych z udziałem dwóch wyspecjalizowanych agentów:

1. **Agent FrontDesk**: Agent podróży, który poleca atrakcje i miejsca
2. **Agent Concierge**: Sprawdza rekomendacje, aby zapewnić autentyczne wrażenia z dala od typowych atrakcji turystycznych

Agenci współpracują w ramach przepływu pracy, w którym:
- Agent FrontDesk otrzymuje początkowe zapytanie dotyczące podróży
- Agent Concierge sprawdza i dopracowuje rekomendację
- Przepływ pracy przesyła odpowiedzi strumieniowo w czasie rzeczywistym

## Kluczowe pojęcia

### Koordynacja agentów
W przykładzie pokazano koordynację agentów z kontrolą typów przy użyciu Microsoft Agent Framework i walidacją podczas kompilacji.

### Orkiestracja przepływu pracy
Deklaratywna definicja przepływu pracy z użyciem asynchronicznych wzorców .NET pozwala połączyć wielu agentów w potok.

### Odpowiedzi przesyłane strumieniowo
Implementuje strumieniowe przesyłanie odpowiedzi agentów w czasie rzeczywistym z użyciem asynchronicznych enumeratorów i architektury sterowanej zdarzeniami.

### Integracja z systemami przedsiębiorstwa
Przedstawia gotowe do wdrożenia wzorce, w tym:
- Konfigurację zmiennych środowiskowych
- Bezpieczne zarządzanie poświadczeniami
- Obsługę błędów
- Asynchroniczne przetwarzanie zdarzeń

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->