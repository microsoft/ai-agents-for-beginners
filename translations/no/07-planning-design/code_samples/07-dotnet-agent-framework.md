# 🎯 Planlegging og designmønstre med Azure OpenAI (Responses API) (.NET)

## 📋 Læringsmål

Denne notatboken demonstrerer bedriftsnivå planleggings- og designmønstre for å bygge intelligente agenter ved bruk av Microsoft Agent Framework i .NET med Azure OpenAI (Responses API). Du vil lære å lage agenter som kan dele opp komplekse problemer, planlegge flerstegs løsninger og utføre sofistikerte arbeidsflyter med .NETs bedriftsfunksjoner.

## ⚙️ Forutsetninger og oppsett

**Utviklingsmiljø:**
- .NET 9.0 SDK eller nyere
- Visual Studio 2022 eller VS Code med C#-utvidelse
- Et Azure-abonnement med en Azure OpenAI-ressurs og en modellutrulling
- Azure CLI — logg inn med `az login`

**Nødvendige avhengigheter:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Miljøkonfigurasjon (.env-fil):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## Kjøre koden

Denne leksjonen inkluderer en .NET Single File App-implementering. For å kjøre den:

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

## Kodeimplementasjon

Den komplette implementasjonen finnes i `07-dotnet-agent-framework.cs`, som demonstrerer:

- Lasting av miljøkonfigurasjon med DotNetEnv
- Konfigurering av Azure OpenAI-klienten og oppretting av en AI-agent med `GetChatClient().AsAIAgent()`
- Definering av strukturerte datamodeller (Plan og TravelPlan) med JSON-serialisering
- Oppretting av en AI-agent med strukturert utdata ved hjelp av JSON-skjema
- Utførelse av planleggingsforespørsler med typesikre svar

## Nøkkelkonsepter

### Strukturert planlegging med typesikre modeller

Agenten bruker C#-klasser for å definere strukturen til planleggingsutdata:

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

### JSON-skjema for strukturerte utdata

Agenten er konfigurert til å returnere svar som samsvarer med TravelPlan-skjemaet:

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

### Instruksjoner for planleggingsagenten

Planleggeren mottar sine rutingsinstruksjoner gjennom `ChatOptions.Instructions` og bruker dem til å tildele deloppgaver til agentene som er listet nedenfor.

- FlightBooking: For å bestille flyvninger og gi flyinformasjon
- HotelBooking: For å bestille hoteller og gi hotellinformasjon
- CarRental: For å bestille biler og gi informasjon om bilutleie
- ActivitiesBooking: For å bestille aktiviteter og gi aktivitetsinformasjon
- DestinationInfo: For å gi informasjon om reisemål
- DefaultAgent: For å håndtere generelle forespørsler

## Forventet utdata

Når du kjører agenten med en forespørsel om reiseplanlegging, vil den analysere forespørselen og generere en strukturert plan med passende oppgavefordeling til spesialiserte agenter, formatert som JSON i samsvar med TravelPlan-skjemaet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->