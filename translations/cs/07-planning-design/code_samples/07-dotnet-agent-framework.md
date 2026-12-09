# 🎯 Vzory plánování a návrhu s Microsoft Foundry (Responses API) (.NET)

## 📋 Cíle výuky

Tento notebook představuje podnikové vzory plánování a návrhu pro vytváření inteligentních agentů pomocí Microsoft Agent Framework v .NET s Microsoft Foundry (Responses API). Naučíte se vytvářet agenty, kteří dokážou rozkládat složité problémy, plánovat vícekroková řešení a provádět sofistikované pracovní postupy s podnikovými funkcemi .NET.

## ⚙️ Požadavky a nastavení

Agenti v tomto příkladu běží v procesu. Při inferenci modelu volají projektové Responses API; nejde o verze agentů registrované ve Foundry. Připnuté balíčky SDK označují některé typy Responses a nástrojů jako experimentální; příklady tyto diagnostické informace výslovně povolují.

**Vývojové prostředí:**
- .NET 10 SDK nebo novější
- Visual Studio s podporou .NET 10 nebo VS Code s rozšířením C#
- Předplatné Azure s projektem Microsoft Foundry a nasazeným modelem podporujícím Responses
- Azure CLI — přihlaste se pomocí `az login`

**Požadované závislosti:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfigurace prostředí (soubor .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Spuštění kódu

Tato lekce obsahuje implementaci .NET Single File App. Spustíte ji takto:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Nebo použijte příkaz dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementace kódu

Kompletní implementace je k dispozici v `07-dotnet-agent-framework.cs` a ukazuje:

- Načítání konfigurace prostředí pomocí DotNetEnv
- Konfiguraci klienta Microsoft Foundry a vytvoření agenta AI pomocí `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definování strukturovaných datových modelů (Plan a TravelPlan) se serializací JSON
- Vytvoření agenta AI se strukturovaným výstupem pomocí schématu JSON
- Provádění požadavků na plánování s typově bezpečnými odpověďmi

## Klíčové koncepty

### Strukturované plánování s typově bezpečnými modely

Agent používá třídy C# k definování struktury výstupů plánování:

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

### Schéma JSON pro strukturované výstupy

Agent je nakonfigurován tak, aby vracel odpovědi odpovídající schématu TravelPlan:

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

### Pokyny pro plánovacího agenta

Plánovač dostává pokyny k předávání úkolů prostřednictvím `ChatOptions.Instructions` a používá je k přiřazování dílčích úkolů níže uvedeným agentům.

- FlightBooking: Pro rezervaci letů a poskytování informací o letech
- HotelBooking: Pro rezervaci hotelů a poskytování informací o hotelích
- CarRental: Pro rezervaci aut a poskytování informací o pronájmu aut
- ActivitiesBooking: Pro rezervaci aktivit a poskytování informací o aktivitách
- DestinationInfo: Pro poskytování informací o destinacích
- DefaultAgent: Pro vyřizování obecných požadavků

## Očekávaný výstup

Když agenta spustíte s požadavkem na plánování cest, zanalyzuje požadavek a vytvoří strukturovaný plán s vhodným přiřazením úkolů specializovaným agentům ve formátu JSON odpovídajícím schématu TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->