# 🎯 Plánování a návrhové vzory s Microsoft Foundry (Responses API) (.NET)

## 📋 Cíle výuky

Tento notebook ukazuje podnikové vzory plánování a návrhu pro vytváření inteligentních agentů pomocí Microsoft Agent Framework v .NET s Microsoft Foundry (Responses API). Naučíte se vytvářet agenty, kteří dokážou rozložit složité problémy na dílčí úkoly, naplánovat vícekroková řešení a provádět sofistikované pracovní postupy s podnikovými funkcemi .NET.

## ⚙️ Předpoklady a nastavení

Agenti v této ukázce běží v rámci procesu. Pro odvozování modelu volají projektové rozhraní Responses API; v Foundry nejde o registrované verze agentů. Některé typy Responses a nástrojů jsou v připnutých balíčcích SDK označeny jako experimentální; ukázky tyto diagnostické zprávy výslovně potlačují.

**Vývojové prostředí:**
- .NET 10 SDK nebo novější
- Visual Studio s podporou .NET 10 nebo VS Code s# rozšířením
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

**Konfigurace prostředí (souboru .env):**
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

Úplná implementace je k dispozici v `07-dotnet-agent-framework.cs`, která demonstruje:

- Načítání konfigurace prostředí pomocí DotNetEnv
- Konfigurace klienta Microsoft Foundry a vytvoření agenta AI pomocí `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definování strukturovaných datových modelů (Plan a TravelPlan) se serializací JSON
- Vytvoření agenta AI se strukturovaným výstupem pomocí schématu JSON
- Provádění požadavků na plánování s typově bezpečnými odpověďmi

## Klíčové koncepty

### Strukturované plánování pomocí typově bezpečných modelů

Agent používá třídy C# # k definování struktury výstupů plánování:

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

### Pokyny pro agenta plánování

Agent plánovače dostává pokyny k směrování prostřednictvím `ChatOptions.Instructions` a používá je k přiřazování dílčích úkolů níže uvedeným agentům.

- FlightBooking: Rezervace letů a poskytování informací o letech
- HotelBooking: Rezervace hotelů a poskytování informací o hotelech
- CarRental: Rezervace vozů a poskytování informací o pronájmu vozů
- ActivitiesBooking: Rezervace aktivit a poskytování informací o aktivitách
- DestinationInfo: Poskytování informací o destinacích
- DefaultAgent: Zpracování obecných požadavků

## Očekávaný výstup

Když agenta spustíte s požadavkem na plánování cesty, analyzuje požadavek a vytvoří strukturovaný plán s vhodným přiřazením úkolů specializovaným agentům, naformátovaný jako JSON odpovídající schématu TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->