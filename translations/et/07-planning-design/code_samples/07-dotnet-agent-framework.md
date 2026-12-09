# 🎯 Microsoft Foundry (Responses API) planeerimis- ja disainimustrid (.NET)

## 📋 Õpieesmärgid

Selles märkmikus tutvustatakse ettevõttekvaliteediga planeerimis- ja disainimustreid intelligentsete agentide loomiseks, kasutades .NET-is Microsoft Agent Frameworki ja Microsoft Foundryt (Responses API). Õpid looma agente, mis suudavad keerukaid probleeme osadeks jaotada, kavandada mitmeetapilisi lahendusi ning käivitada keerukaid töövooge .NET-i ettevõtetele mõeldud funktsioonide abil.

## ⚙️ Eeltingimused ja seadistamine

Selle näite agendid töötavad protsessi sees. Mudeli järelduste tegemiseks kutsuvad nad projekti Responses API-t; need pole Foundrys registreeritud agendiversioonid. Lukustatud SDK paketid märgivad mõned Responses- ja tööriistatüübid eksperimentaalseteks; näidetes lubatakse nende diagnostika selgesõnaliselt.

**Arenduskeskkond:**
- .NET 10 SDK või uuem
- Visual Studio .NET 10 toega või VS Code koos C# laiendiga
- Azure'i tellimus Microsoft Foundry projektiga ja Responsesi toega mudelijuurutusega
- Azure CLI — logi sisse käsuga `az login`

**Nõutavad sõltuvused:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Keskkonna konfigureerimine (.env-fail):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Koodi käivitamine

See õppetund sisaldab .NET Single File Appi teostust. Selle käivitamiseks:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Või kasuta käsku dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Koodi teostus

Täielik teostus on saadaval failis `07-dotnet-agent-framework.cs`, mis näitab järgmist:

- Keskkonna konfiguratsiooni laadimine DotNetEnv abil
- Microsoft Foundry kliendi konfigureerimine ja tehisintellekti agendi loomine, kasutades `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Struktureeritud andmemudelite (Plan ja TravelPlan) määratlemine JSON-i serialiseerimisega
- Struktureeritud väljundiga tehisintellekti agendi loomine JSON-skeemi abil
- Planeerimispäringute käivitamine tüübikindlate vastustega

## Põhimõisted

### Struktureeritud planeerimine tüübikindlate mudelitega

Agent kasutab C# klasse planeerimisväljundite struktuuri määratlemiseks:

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

### JSON-skeem struktureeritud väljundite jaoks

Agent on konfigureeritud tagastama TravelPlan-skeemile vastavaid vastuseid:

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

### Planeerimisagendi juhised

Planeerija saab marsruutimisjuhised `ChatOptions.Instructions` kaudu ja kasutab neid allpool loetletud agentidele alamülesannete määramiseks.

- FlightBooking: lendude broneerimiseks ja lennuinfo esitamiseks
- HotelBooking: hotellide broneerimiseks ja hotellide kohta teabe esitamiseks
- CarRental: autode broneerimiseks ja autorendi kohta teabe esitamiseks
- ActivitiesBooking: tegevuste broneerimiseks ja tegevuste kohta teabe esitamiseks
- DestinationInfo: sihtkohtade kohta teabe esitamiseks
- DefaultAgent: üldiste päringute käsitlemiseks

## Eeldatav väljund

Kui käivitad agendi reisi planeerimise päringuga, analüüsib see päringut ja koostab struktureeritud plaani, määrates ülesanded sobivatele spetsialiseerunud agentidele. Plaan vormindatakse JSON-ina, mis vastab TravelPlan-skeemile.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->