# 🎯 Planlegging og designmønstre med Microsoft Foundry (Responses API) (.NET)

## 📋 Læringsmål

Denne notatblokken demonstrerer planleggings- og designmønstre på bedriftsnivå for å bygge intelligente agenter med Microsoft Agent Framework i .NET og Microsoft Foundry (Responses API). Du lærer å opprette agenter som kan dele opp komplekse problemer, planlegge løsninger med flere trinn og utføre avanserte arbeidsflyter med bedriftsfunksjonene i .NET.

## ⚙️ Forutsetninger og oppsett

Agentene i dette eksemplet kjører i prosessen. De kaller prosjektets Responses API for modellinferens; de er ikke registrerte agentversjoner i Foundry. De låste SDK-pakkene markerer enkelte Responses- og verktøytyper som eksperimentelle; eksemplene slår uttrykkelig på disse diagnostikkmeldingene.

**Utviklingsmiljø:**
- .NET 10 SDK eller nyere
- Visual Studio med støtte for .NET 10 eller VS Code med C# utvidelsen
- Et Azure-abonnement med et Microsoft Foundry-prosjekt og en modelldistribusjon som støtter Responses
- Azure CLI – logg på med `az login`

**Nødvendige avhengigheter:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Miljøkonfigurasjon (.env-fil):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Kjøring av koden

Denne leksjonen inneholder en implementasjon som .NET Single File App. Slik kjører du den:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Eller bruk kommandoen dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Kodeimplementering

Den fullstendige implementasjonen finnes i `07-dotnet-agent-framework.cs`, og demonstrerer:

- Innlasting av miljøkonfigurasjon med DotNetEnv
- Konfigurering av Microsoft Foundry-klienten og opprettelse av en AI-agent ved hjelp av `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definering av strukturerte datamodeller (Plan og TravelPlan) med JSON-serialisering
- Opprettelse av en AI-agent med strukturert utdata ved hjelp av JSON-skjema
- Utføring av planleggingsforespørsler med typesikre svar

## Viktige konsepter

### Strukturert planlegging med typesikre modeller

Agenten bruker C# klasser til å definere strukturen til planleggingsutdataene:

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

### JSON-skjema for strukturert utdata

Agenten er konfigurert til å returnere svar som samsvarer med TravelPlan-skjemaet:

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

### Instruksjoner for planleggingsagenten

Planleggeren mottar rutingsinstruksjonene sine via `ChatOptions.Instructions` og bruker dem til å tildele deloppgaver til agentene nedenfor.

- FlightBooking: For å bestille flyreiser og gi flyinformasjon
- HotelBooking: For å bestille hoteller og gi hotellinformasjon
- CarRental: For å bestille biler og gi informasjon om bilutleie
- ActivitiesBooking: For å bestille aktiviteter og gi informasjon om aktiviteter
- DestinationInfo: For å gi informasjon om reisemål
- DefaultAgent: For å håndtere generelle forespørsler

## Forventet utdata

Når du kjører agenten med en forespørsel om reiseplanlegging, analyserer den forespørselen og genererer en strukturert plan med passende oppgavetildelinger til spesialiserte agenter, formatert som JSON i samsvar med TravelPlan-skjemaet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->