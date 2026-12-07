# 🎯 Planavimas ir dizaino šablonai su Azure OpenAI (Responses API) (.NET)

## 📋 Mokymosi Tikslai

Šiame užraše demonstruojami įmonės lygio planavimo ir dizaino šablonai, skirti protingiems agentams kurti naudojant Microsoft Agent Framework .NET aplinkoje su Azure OpenAI (Responses API). Išmoksite kurti agentus, kurie gali išskaidyti sudėtingas problemas, planuoti daugiasluoksnius sprendimus ir vykdyti sudėtingus darbo procesus naudodami .NET įmonės funkcijas.

## ⚙️ Reikalingos sąlygos ir nustatymas

**Vystymo aplinka:**
- .NET 9.0 SDK arba naujesnė versija
- Visual Studio 2022 arba VS Code su C# plėtiniu
- Azure prenumerata su Azure OpenAI resursu ir modelio diegimu
- Azure CLI — prisijunkite naudojant `az login`

**Reikalingi priklausomybių paketai:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Aplinkos konfigūracija (.env failas):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## Kodo vykdymas

Ši pamoka apima .NET vieno failo programos įgyvendinimą. Norėdami ją vykdyti:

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

Pilna įgyvendinimo versija yra pateikta `07-dotnet-agent-framework.cs`, kurioje demonstruojama:

- Aplinkos konfigūracijos užkėlimas naudojant DotNetEnv
- Azure OpenAI kliento konfigūravimas ir AI agente sukūrimas naudojant `GetChatClient().AsAIAgent()`
- Struktūrinių duomenų modelių (Plan ir TravelPlan) apibrėžimas su JSON serializacija
- AI agento kūrimas su struktūruotu išvesties formatu naudojant JSON schemą
- Planavimo užklausų vykdymas su tipo saugiomis atsakomis

## Pagrindinės sąvokos

### Struktūruotas planavimas su tipo saugiais modeliais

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

### JSON schema struktūruotoms išvestims

Agentas yra konfigūruotas grąžinti atsakymus, atitinkančius TravelPlan schemą:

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

### Planavimo agento instrukcijos

Planavimo agentas gauna savo maršruto instrukcijas per `ChatOptions.Instructions` ir naudoja jas priskirdamas užduotis žemiau išvardintiems agentams.

- FlightBooking: skrydžių užsakymui ir skrydžių informacijos teikimui
- HotelBooking: viešbučių užsakymui ir viešbučių informacijos teikimui
- CarRental: automobilių nuomai ir automobilių nuomos informacijos teikimui
- ActivitiesBooking: veiklų užsakymui ir veiklų informacijos teikimui
- DestinationInfo: kelionės tikslų informacijos teikimui
- DefaultAgent: bendrai užklausų apdorojimui

## Tikėtina išvestis

Vykdydami agentą su kelionės planavimo užklausa, agentas analizuos užklausą ir sugeneruos struktūruotą planą su tinkamu užduočių priskyrimu specializuotiems agentams, pateiktą kaip JSON pagal TravelPlan schemą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->