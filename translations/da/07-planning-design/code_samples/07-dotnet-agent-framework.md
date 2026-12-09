# 🎯 Planlægnings- og designmønstre med Microsoft Foundry (Responses API) (.NET)

## 📋 Læringsmål

Denne notesbog demonstrerer planlægnings- og designmønstre i virksomhedsklasse til opbygning af intelligente agenter ved hjælp af Microsoft Agent Framework i .NET med Microsoft Foundry (Responses API). Du lærer at oprette agenter, der kan opdele komplekse problemer, planlægge løsninger med flere trin og udføre avancerede arbejdsgange med .NET's virksomhedsfunktioner.

## ⚙️ Forudsætninger og konfiguration

Agenterne i dette eksempel kører i processen. De kalder projektets Responses API for modelinferens; de er ikke registrerede agentversioner i Foundry. De fastlåste SDK-pakker markerer nogle Responses- og værktøjstyper som eksperimentelle; eksemplerne tilvælger eksplicit disse diagnosticeringer.

**Udviklingsmiljø:**
- .NET 10 SDK eller nyere
- Visual Studio med understøttelse af .NET 10 eller VS Code med C#-udvidelsen
- Et Azure-abonnement med et Microsoft Foundry-projekt og en modelinstallation, der understøtter Responses
- Azure CLI — log ind med `az login`

**Påkrævede afhængigheder:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Miljøkonfiguration (.env-fil):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Kørsel af koden

Denne lektion indeholder en implementering af .NET Single File App. Sådan kører du den:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Eller brug kommandoen dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Kodeimplementering

Den komplette implementering findes i `07-dotnet-agent-framework.cs`, som demonstrerer:

- Indlæsning af miljøkonfiguration med DotNetEnv
- Konfiguration af Microsoft Foundry-klienten og oprettelse af en AI-agent ved hjælp af `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definition af strukturerede datamodeller (Plan og TravelPlan) med JSON-serialisering
- Oprettelse af en AI-agent med struktureret output ved hjælp af JSON Schema
- Udførelse af planlægningsanmodninger med typesikre svar

## Nøglebegreber

### Struktureret planlægning med typesikre modeller

Agenten bruger C#-klasser til at definere strukturen af planlægningsoutput:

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

### JSON Schema til strukturerede output

Agenten er konfigureret til at returnere svar, der matcher TravelPlan-skemaet:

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

### Instruktioner til planlægningsagenten

Planlæggeren modtager sine instruktioner til routing via `ChatOptions.Instructions` og bruger dem til at tildele underopgaver til agenterne nedenfor.

- FlightBooking: Til booking af flyrejser og levering af flyoplysninger
- HotelBooking: Til booking af hoteller og levering af hoteloplysninger
- CarRental: Til booking af biler og levering af oplysninger om biludlejning
- ActivitiesBooking: Til booking af aktiviteter og levering af aktivitetsoplysninger
- DestinationInfo: Til levering af oplysninger om destinationer
- DefaultAgent: Til håndtering af generelle anmodninger

## Forventet output

Når du kører agenten med en anmodning om rejseplanlægning, analyserer den anmodningen og genererer en struktureret plan med passende opgavetildelinger til specialiserede agenter, formateret som JSON i overensstemmelse med TravelPlan-skemaet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->