# 🎯 Planering och designmönster med Microsoft Foundry (Responses API) (.NET)

## 📋 Lärandemål

Den här anteckningsboken demonstrerar planerings- och designmönster på företagsnivå för att bygga intelligenta agenter med Microsoft Agent Framework i .NET och Microsoft Foundry (Responses API). Du får lära dig att skapa agenter som kan dela upp komplexa problem, planera lösningar med flera steg och utföra avancerade arbetsflöden med .NET:s företagsfunktioner.

## ⚙️ Förutsättningar och konfiguration

Agenterna i det här exemplet körs i processen. De anropar projektets Responses API för modellinferens; de är inte registrerade agentversioner i Foundry. De låsta SDK-paketen markerar vissa Responses- och verktygstyper som experimentella; exemplen väljer uttryckligen att aktivera dessa diagnostikmeddelanden.

**Utvecklingsmiljö:**
- .NET 10 SDK eller senare
- Visual Studio med stöd för .NET 10 eller VS Code med C#-tillägget
- En Azure-prenumeration med ett Microsoft Foundry-projekt och en modellimplementering som stöder Responses
- Azure CLI — logga in med `az login`

**Obligatoriska beroenden:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Miljökonfiguration (filen .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Köra koden

Den här lektionen innehåller en implementation som en .NET Single File App. Så här kör du den:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Eller använd kommandot dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Kodimplementation

Den fullständiga implementationen finns i `07-dotnet-agent-framework.cs`, som demonstrerar:

- Inläsning av miljökonfiguration med DotNetEnv
- Konfiguration av Microsoft Foundry-klienten och skapande av en AI-agent med `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definition av strukturerade datamodeller (Plan och TravelPlan) med JSON-serialisering
- Skapande av en AI-agent med strukturerad utdata med JSON Schema
- Körning av planeringsförfrågningar med typsäkra svar

## Centrala begrepp

### Strukturerad planering med typsäkra modeller

Agenten använder C#-klasser för att definiera strukturen för planeringsresultat:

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

### JSON Schema för strukturerade utdata

Agenten är konfigurerad att returnera svar som följer TravelPlan-schemat:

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

### Instruktioner för planeringsagenten

Planeraren får sina routningsinstruktioner via `ChatOptions.Instructions` och använder dem för att tilldela deluppgifter till agenterna nedan.

- FlightBooking: För att boka flyg och tillhandahålla flyginformation
- HotelBooking: För att boka hotell och tillhandahålla hotellinformation
- CarRental: För att boka bilar och tillhandahålla information om biluthyrning
- ActivitiesBooking: För att boka aktiviteter och tillhandahålla aktivitetsinformation
- DestinationInfo: För att tillhandahålla information om resmål
- DefaultAgent: För att hantera allmänna förfrågningar

## Förväntat resultat

När du kör agenten med en reseplaneringsförfrågan analyserar den förfrågan och genererar en strukturerad plan med lämpliga uppgiftstilldelningar till specialiserade agenter, formaterad som JSON enligt TravelPlan-schemat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->