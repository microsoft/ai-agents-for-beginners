# 🎯 Plannen en ontwerppatronen met Microsoft Foundry (Responses API) (.NET)

## 📋 Leerdoelen

Dit notebook demonstreert plannings- en ontwerppatronen op enterprise-niveau voor het bouwen van intelligente agents met het Microsoft Agent Framework in .NET en Microsoft Foundry (Responses API). Je leert agents maken die complexe problemen kunnen opsplitsen, oplossingen in meerdere stappen kunnen plannen en geavanceerde workflows kunnen uitvoeren met de enterprise-functies van .NET.

## ⚙️ Vereisten en configuratie

De agents in dit voorbeeld worden in-process uitgevoerd. Ze gebruiken de Responses API van het project voor modelinferentie; het zijn geen geregistreerde agentversies in Foundry. De vastgezette SDK-pakketten markeren sommige typen voor Responses en tools als experimenteel; in de voorbeelden wordt expliciet aangegeven dat deze diagnostische meldingen worden geaccepteerd.

**Ontwikkelomgeving:**
- .NET 10 SDK of hoger
- Visual Studio met ondersteuning voor .NET 10 of VS Code met C# extensie
- Een Azure-abonnement met een Microsoft Foundry-project en een modelimplementatie die Responses ondersteunt
- De Azure CLI — meld u aan met `az login`

**Vereiste afhankelijkheden:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Omgevingsconfiguratie (.env-bestand):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## De code uitvoeren

Deze les bevat een implementatie als .NET Single File App. Zo voert u deze uit:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Of gebruik de opdracht dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Code-implementatie

De volledige implementatie is beschikbaar in `07-dotnet-agent-framework.cs`, waarin het volgende wordt gedemonstreerd:

- Omgevingsconfiguratie laden met DotNetEnv
- De Microsoft Foundry-client configureren en een AI-agent maken met `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Gestructureerde datamodellen definiëren (Plan en TravelPlan) met JSON-serialisatie
- Een AI-agent maken met gestructureerde uitvoer aan de hand van een JSON-schema
- Planningsverzoeken uitvoeren met typeveilige antwoorden

## Kernconcepten

### Gestructureerde planning met typeveilige modellen

De agent gebruikt C# -klassen om de structuur van de planningsuitvoer te definiëren:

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

### JSON-schema voor gestructureerde uitvoer

De agent is geconfigureerd om antwoorden te retourneren die overeenkomen met het TravelPlan-schema:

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

### Instructies voor de planningsagent

De planner ontvangt zijn routeringsinstructies via `ChatOptions.Instructions` en gebruikt deze om subtaken toe te wijzen aan de hieronder vermelde agents.

- FlightBooking: Voor het boeken van vluchten en het verstrekken van vluchtinformatie
- HotelBooking: Voor het boeken van hotels en het verstrekken van hotelinformatie
- CarRental: Voor het boeken van auto's en het verstrekken van informatie over autoverhuur
- ActivitiesBooking: Voor het boeken van activiteiten en het verstrekken van informatie over activiteiten
- DestinationInfo: Voor het verstrekken van informatie over bestemmingen
- DefaultAgent: Voor het afhandelen van algemene verzoeken

## Verwachte uitvoer

Wanneer u de agent uitvoert met een verzoek om een reis te plannen, analyseert deze het verzoek en genereert hij een gestructureerd plan met passende taaktoewijzingen aan gespecialiseerde agents, opgemaakt als JSON dat voldoet aan het TravelPlan-schema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->