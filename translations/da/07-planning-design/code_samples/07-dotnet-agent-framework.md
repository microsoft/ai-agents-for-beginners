# 🎯 Planlægning og Designmønstre med Azure OpenAI (Responses API) (.NET)

## 📋 Læringsmål

Denne notesbog demonstrerer virksomhedsklare planlægnings- og designmønstre til at bygge intelligente agenter ved hjælp af Microsoft Agent Framework i .NET med Azure OpenAI (Responses API). Du vil lære at skabe agenter, der kan nedbryde komplekse problemer, planlægge flerstegs løsninger og udføre sofistikerede workflows med .NET's virksomhedsfunktioner.

## ⚙️ Forudsætninger & Opsætning

**Udviklingsmiljø:**
- .NET 9.0 SDK eller højere
- Visual Studio 2022 eller VS Code med C# udvidelsen
- Et Azure abonnement med en Azure OpenAI ressource og en modeludrulning
- Azure CLI — log ind med `az login`

**Nødvendige Afhængigheder:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Miljøkonfiguration (.env fil):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## Køre Koden

Denne lektion inkluderer en .NET Single File App-implementering. For at køre den:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Eller brug dotnet run kommandoen:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Kode Implementering

Den komplette implementering er tilgængelig i `07-dotnet-agent-framework.cs`, som demonstrerer:

- Indlæsning af miljøkonfiguration med DotNetEnv
- Konfiguration af Azure OpenAI klienten og oprettelse af en AI agent ved hjælp af `GetChatClient().AsAIAgent()`
- Definition af strukturerede datamodeller (Plan og TravelPlan) med JSON serialisering
- Oprettelse af en AI agent med struktureret output ved brug af JSON-skema
- Udførelse af planlægningsanmodninger med typesikre svar

## Centrale Begreber

### Struktureret Planlægning med Typesikre Modeller

Agenten bruger C# klasser til at definere strukturen af planlægningsoutput:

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

### JSON-Skema for Strukturerede Output

Agenten er konfigureret til at returnere svar, der matcher TravelPlan-skemaet:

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

### Planlægningsagentens Instruktioner

Plannerens ruteinstruktioner modtages gennem `ChatOptions.Instructions` og bruges til at tildele underopgaver til nedenstående agenter.

- FlightBooking: Til booking af flyrejser og levering af flyinformation
- HotelBooking: Til booking af hoteller og levering af hotelinformation
- CarRental: Til booking af biler og levering af biludlejningsinformation
- ActivitiesBooking: Til booking af aktiviteter og levering af aktivitetsinformation
- DestinationInfo: Til at levere information om destinationer
- DefaultAgent: Til håndtering af generelle forespørgsler

## Forventet Output

Når du kører agenten med en rejseplanlægningsanmodning, vil den analysere anmodningen og generere en struktureret plan med passende opgavefordeling til specialiserede agenter, formateret som JSON i overensstemmelse med TravelPlan-skemaet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->