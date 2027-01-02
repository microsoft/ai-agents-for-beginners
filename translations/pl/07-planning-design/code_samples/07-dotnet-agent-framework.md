# 🎯 Wzorce planowania i projektowania za pomocą Microsoft Foundry (Responses API) (.NET)

## 📋 Cele nauki

Ten notes przedstawia wzorce planowania i projektowania klasy korporacyjnej, służące do tworzenia inteligentnych agentów za pomocą Microsoft Agent Framework w .NET z Microsoft Foundry (Responses API). Nauczysz się tworzyć agentów, którzy potrafią rozkładać złożone problemy na części, planować rozwiązania wieloetapowe i realizować zaawansowane przepływy pracy z wykorzystaniem funkcji korporacyjnych .NET.

## ⚙️ Wymagania wstępne i konfiguracja

Agenci w tym przykładzie działają w procesie. Wywołują projekt Responses API w celu wnioskowania modelu; nie są zarejestrowanymi wersjami agentów w Foundry. Przypięte pakiety SDK oznaczają niektóre typy Responses i narzędzi jako eksperymentalne; przykłady jawnie akceptują te ostrzeżenia diagnostyczne.

**Środowisko programistyczne:**
- .NET 10 SDK lub nowszy
- Visual Studio z obsługą .NET 10 lub VS Code z C# rozszerzeniem
- Subskrypcja platformy Azure z projektem Microsoft Foundry i wdrożeniem modelu obsługującego Responses
- Azure CLI — zaloguj się za pomocą `az login`

**Wymagane zależności:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfiguracja środowiska (plik .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Uruchamianie kodu

Ta lekcja zawiera implementację aplikacji .NET Single File App. Aby ją uruchomić:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Możesz też użyć polecenia dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementacja kodu

Pełna implementacja jest dostępna w `07-dotnet-agent-framework.cs`, która demonstruje:

- Wczytywanie konfiguracji środowiska za pomocą DotNetEnv
- Konfigurowanie klienta Microsoft Foundry i tworzenie agenta AI za pomocą `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definiowanie modeli danych o określonej strukturze (Plan i TravelPlan) z serializacją JSON
- Tworzenie agenta AI z ustrukturyzowanym wyjściem przy użyciu schematu JSON
- Wykonywanie żądań planowania z odpowiedziami bezpiecznymi pod względem typów

## Kluczowe pojęcia

### Ustrukturyzowane planowanie z modelami bezpiecznymi pod względem typów

Agent używa języka C# klas do definiowania struktury wyników planowania:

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

### Schemat JSON dla ustrukturyzowanych wyników

Agent jest skonfigurowany tak, aby zwracać odpowiedzi zgodne ze schematem TravelPlan:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan), inferenceOptions: new()
            {
                TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
            }),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Instrukcje dla agenta planującego

Planista otrzymuje instrukcje dotyczące kierowania za pośrednictwem `ChatOptions.Instructions` i wykorzystuje je do przydzielania podzadań wymienionym poniżej agentom.

- FlightBooking: rezerwowanie lotów i udzielanie informacji o lotach
- HotelBooking: rezerwowanie hoteli i udzielanie informacji o hotelach
- CarRental: rezerwowanie samochodów i udzielanie informacji o wynajmie samochodów
- ActivitiesBooking: rezerwowanie atrakcji i udzielanie informacji o aktywnościach
- DestinationInfo: udzielanie informacji o miejscach docelowych
- DefaultAgent: obsługa ogólnych żądań

## Oczekiwany wynik

Po uruchomieniu agenta z prośbą o zaplanowanie podróży przeanalizuje on żądanie i wygeneruje ustrukturyzowany plan z odpowiednimi zadaniami przypisanymi wyspecjalizowanym agentom, sformatowany jako JSON zgodny ze schematem TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->