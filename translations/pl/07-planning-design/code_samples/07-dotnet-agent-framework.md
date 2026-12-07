# 🎯 Planowanie i wzorce projektowe z Azure OpenAI (Responses API) (.NET)

## 📋 Cele nauki

Ten notatnik demonstruje wzorce planowania i projektowe klasy korporacyjnej do budowania inteligentnych agentów za pomocą Microsoft Agent Framework w .NET z Azure OpenAI (Responses API). Nauczysz się tworzyć agentów, którzy potrafią rozkładać złożone problemy na części, planować wieloetapowe rozwiązania i wykonywać zaawansowane przepływy pracy z użyciem funkcji korporacyjnych .NET.

## ⚙️ Wymagania wstępne i konfiguracja

**Środowisko deweloperskie:**
- .NET 9.0 SDK lub nowszy
- Visual Studio 2022 lub VS Code z rozszerzeniem C#
- Subskrypcja Azure z zasobem Azure OpenAI i wdrożeniem modelu
- Azure CLI — zaloguj się za pomocą `az login`

**Wymagane zależności:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Konfiguracja środowiska (plik .env):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## Uruchamianie kodu

Ta lekcja zawiera implementację aplikacji .NET Single File. Aby ją uruchomić:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Lub użyj polecenia dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementacja kodu

Pełna implementacja jest dostępna w `07-dotnet-agent-framework.cs`, która demonstruje:

- Ładowanie konfiguracji środowiska za pomocą DotNetEnv
- Konfigurację klienta Azure OpenAI oraz tworzenie agenta AI za pomocą `GetChatClient().AsAIAgent()`
- Definiowanie strukturalnych modeli danych (Plan i TravelPlan) z serializacją JSON
- Tworzenie agenta AI ze strukturalnym wyjściem przy użyciu schematu JSON
- Wykonywanie zapytań planistycznych z typowanymi odpowiedziami

## Kluczowe koncepcje

### Strukturalne planowanie z typowanymi modelami

Agent używa klas C# do definiowania struktury wyników planowania:

```csharp
public class Plan
{
    [JsonPropertyName("assigned_agent")]
    public string? Assigned_agent { get; set; }

    [JsonPropertyName("task_details")]
    public string? Task_details { get; set; }
}

public class TravelPlan
{
    [JsonPropertyName("main_task")]
    public string? Main_task { get; set; }

    [JsonPropertyName("subtasks")]
    public IList<Plan> Subtasks { get; set; }
}
```

### Schemat JSON dla strukturalnych wyników

Agent jest skonfigurowany, by zwracać odpowiedzi zgodne ze schematem TravelPlan:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan)),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Instrukcje dla agenta planowania

Planista otrzymuje instrukcje trasowania poprzez `ChatOptions.Instructions` i wykorzystuje je do przydzielania podzadań agentom wymienionym poniżej.

- FlightBooking: Do rezerwacji lotów i udzielania informacji o lotach
- HotelBooking: Do rezerwacji hoteli i udzielania informacji o hotelach
- CarRental: Do rezerwacji samochodów i udzielania informacji o wynajmie samochodów
- ActivitiesBooking: Do rezerwacji aktywności i udzielania informacji o aktywnościach
- DestinationInfo: Do udzielania informacji o celach podróży
- DefaultAgent: Do obsługi ogólnych zapytań

## Oczekiwany wynik

Po uruchomieniu agenta z zapytaniem o planowanie podróży, przeanalizuje on zapytanie i wygeneruje strukturalny plan z odpowiednimi przydziałami zadań do wyspecjalizowanych agentów, sformatowany jako JSON zgodny ze schematem TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->