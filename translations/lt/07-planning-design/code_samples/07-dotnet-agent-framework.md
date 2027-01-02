# 🎯 Planavimas ir projektavimo šablonai naudojant Microsoft Foundry (Responses API) (.NET)

## 📋 Mokymosi tikslai

Šiame bloknote pateikiami įmonėms skirti planavimo ir projektavimo šablonai, skirti išmaniesiems agentams kurti naudojant Microsoft Agent Framework su .NET ir Microsoft Foundry (Responses API). Išmoksite kurti agentus, kurie gali išskaidyti sudėtingas problemas, planuoti kelių žingsnių sprendimus ir vykdyti sudėtingas darbo eigas, pasitelkdami .NET įmonėms skirtas funkcijas.

## ⚙️ Būtinosios sąlygos ir sąranka

Šiame pavyzdyje pateikti agentai veikia tame pačiame procese. Jie iškviečia projekto Responses API modelio išvadoms gauti; Foundry jie nėra užregistruoti kaip agentų versijos. Kai kurie prisegtų SDK paketų Responses ir įrankių tipai yra eksperimentiniai; pavyzdžiuose šios diagnostikos parinktys aiškiai įjungiamos.

**Kūrimo aplinka:**
- .NET 10 SDK arba naujesnė versija
- Visual Studio su .NET 10 palaikymu arba VS Code su C# plėtinys
- Azure prenumerata su Microsoft Foundry projektu ir Responses palaikančiu modelio dieginiu
- Azure CLI — prisijunkite naudodami `az login`

**Būtinos priklausomybės:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Aplinkos konfigūracija (.env failas):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Kodo paleidimas

Šioje pamokoje pateikiamas .NET vieno failo programos sprendimas. Norėdami jį paleisti:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Arba naudokite komandą dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Kodo įgyvendinimas

Visas įgyvendinimas pateiktas faile `07-dotnet-agent-framework.cs`, kuriame demonstruojama:

- Aplinkos konfigūracijos įkėlimas naudojant DotNetEnv
- Microsoft Foundry kliento konfigūravimas ir DI agento kūrimas naudojant `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Struktūrizuotų duomenų modelių apibrėžimas (Plan ir TravelPlan) su JSON serializavimu
- DI agento su struktūrizuota išvestimi kūrimas naudojant JSON schemą
- Planavimo užklausų vykdymas naudojant tipizuotus atsakymus

## Pagrindinės sąvokos

### Struktūrizuotas planavimas naudojant tipizuotus modelius

Agentas naudoja C# klases planavimo išvesties struktūrai apibrėžti:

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

### JSON schema struktūrizuotai išvestiai

Agentas sukonfigūruotas grąžinti atsakymus, atitinkančius TravelPlan schemą:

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

### Planavimo agento instrukcijos

Planavimo agentas maršruto parinkimo instrukcijas gauna per `ChatOptions.Instructions` ir naudoja jas užduotims toliau išvardytiems agentams priskirti.

- FlightBooking: skrydžiams užsakyti ir informacijai apie skrydžius pateikti
- HotelBooking: viešbučiams užsakyti ir informacijai apie viešbučius pateikti
- CarRental: automobiliams užsakyti ir informacijai apie automobilių nuomą pateikti
- ActivitiesBooking: veikloms užsakyti ir informacijai apie veiklas pateikti
- DestinationInfo: informacijai apie kelionės vietas pateikti
- DefaultAgent: bendro pobūdžio užklausoms tvarkyti

## Numatoma išvestis

Paleidus agentą su kelionės planavimo užklausa, jis ją išanalizuos ir sugeneruos struktūrizuotą planą, kuriame užduotys bus tinkamai priskirtos specializuotiems agentams. Planas bus suformatuotas kaip JSON ir atitiks TravelPlan schemą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->