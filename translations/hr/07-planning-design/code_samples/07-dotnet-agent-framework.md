# 🎯 Obrasci planiranja i dizajna uz Microsoft Foundry (Responses API) (.NET)

## 📋 Ciljevi učenja

Ova bilježnica prikazuje obrasce planiranja i dizajna na razini poduzeća za izradu inteligentnih agenata pomoću okvira Microsoft Agent Framework u .NET-u uz Microsoft Foundry (Responses API). Naučit ćete izrađivati agente koji mogu razložiti složene probleme, planirati rješenja u više koraka i izvršavati sofisticirane tijekove rada pomoću značajki .NET-a za poduzeća.

## ⚙️ Preduvjeti i postavljanje

Agenti u ovom primjeru pokreću se unutar procesa. Pozivaju projektni Responses API radi izvođenja modela; nisu registrirane verzije agenata u Foundryju. Prikvačeni paketi SDK-a označavaju neke vrste Responses i alata kao eksperimentalne; primjeri izričito omogućuju te dijagnostičke poruke.

**Razvojno okruženje:**
- .NET 10 SDK ili noviji
- Visual Studio s podrškom za .NET 10 ili VS Code s C# proširenjem
- Pretplata na Azure s projektom Microsoft Foundry i implementacijom modela koja podržava Responses
- Azure CLI — prijavite se pomoću `az login`

**Potrebne ovisnosti:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfiguracija okruženja (.env datoteka):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Pokretanje koda

Ova lekcija sadrži implementaciju .NET Single File App. Da biste je pokrenuli:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Ili upotrijebite naredbu dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementacija koda

Cjelovita implementacija dostupna je u `07-dotnet-agent-framework.cs`, a prikazuje:

- Učitavanje konfiguracije okruženja pomoću DotNetEnv
- Konfiguriranje klijenta Microsoft Foundry i stvaranje AI agenta pomoću `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definiranje strukturiranih podatkovnih modela (Plan i TravelPlan) uz serijalizaciju JSON-a
- Stvaranje AI agenta sa strukturiranim izlazom pomoću JSON sheme
- Izvršavanje zahtjeva za planiranje uz tipski sigurne odgovore

## Ključni koncepti

### Strukturirano planiranje uz tipski sigurne modele

Agent upotrebljava C# # klase za definiranje strukture izlaza planiranja:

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

### JSON shema za strukturirane izlaze

Agent je konfiguriran tako da vraća odgovore koji odgovaraju shemi TravelPlan:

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

### Upute za agenta za planiranje

Planer prima upute za usmjeravanje putem `ChatOptions.Instructions` i koristi ih za dodjelu podzadataka agentima navedenima u nastavku.

- FlightBooking: za rezervaciju letova i pružanje informacija o letovima
- HotelBooking: za rezervaciju hotela i pružanje informacija o hotelima
- CarRental: za rezervaciju automobila i pružanje informacija o najmu automobila
- ActivitiesBooking: za rezervaciju aktivnosti i pružanje informacija o aktivnostima
- DestinationInfo: za pružanje informacija o odredištima
- DefaultAgent: za obradu općih zahtjeva

## Očekivani izlaz

Kada pokrenete agenta sa zahtjevom za planiranje putovanja, on će analizirati zahtjev i generirati strukturirani plan s odgovarajućim dodjelama zadataka specijaliziranim agentima, oblikovan kao JSON u skladu sa shemom TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->