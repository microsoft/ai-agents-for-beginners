# 🎯 Suunnittelu ja suunnittelumallit Microsoft Foundrylla (Responses API) (.NET)

## 📋 Oppimistavoitteet

Tässä muistikirjassa esitellään yritystason suunnittelu- ja suunnittelumalleja älykkäiden agenttien rakentamiseen Microsoft Agent Frameworkilla .NETissä ja Microsoft Foundrylla (Responses API). Opit luomaan agentteja, jotka pystyvät pilkkomaan monimutkaisia ongelmia, suunnittelemaan monivaiheisia ratkaisuja ja suorittamaan edistyneitä työnkulkuja .NETin yritystason ominaisuuksien avulla.

## ⚙️ Edellytykset ja käyttöönotto

Tämän esimerkin agentit suoritetaan prosessin sisällä. Ne kutsuvat projektin Responses APIa mallipäättelyä varten; ne eivät ole Foundryyn rekisteröityjä agenttiversioita. Lukitut SDK-paketit merkitsevät jotkin Responses- ja työkalutyypit kokeellisiksi; esimerkeissä nämä diagnostiikkailmoitukset hyväksytään eksplisiittisesti.

**Kehitysympäristö:**
- .NET 10 SDK tai uudempi
- Visual Studio .NET 10 -tuella tai VS Code C# laajennus
- Azure-tilaus, jossa on Microsoft Foundry -projekti ja Responses-yhteensopiva mallin käyttöönotto
- Azure CLI — kirjaudu sisään komennolla `az login`

**Vaaditut riippuvuudet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Ympäristön määritys (.env-tiedosto):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Koodin suorittaminen

Tämä oppitunti sisältää .NET Single File App -toteutuksen. Suorita se näin:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Tai käytä dotnet run -komentoa:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Koodin toteutus

Koko toteutus on saatavilla tiedostossa `07-dotnet-agent-framework.cs`, joka havainnollistaa seuraavia asioita:

- Ympäristön määrityksen lataaminen DotNetEnvillä
- Microsoft Foundry -asiakasohjelman määrittäminen ja tekoälyagentin luominen käyttämällä `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Rakenteisten tietomallien määrittäminen (Plan ja TravelPlan) JSON-sarjoituksen avulla
- Tekoälyagentin luominen rakenteisella tulosteella JSON-skeemaa käyttäen
- Suunnittelupyyntöjen suorittaminen tyyppiturvallisilla vastauksilla

## Keskeiset käsitteet

### Rakenteinen suunnittelu tyyppiturvallisilla malleilla

Agentti käyttää C# -luokkia suunnittelutulosteiden rakenteen määrittämiseen:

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

### JSON-skeema rakenteisille tulosteille

Agentti on määritetty palauttamaan TravelPlan-skeemaa vastaavia vastauksia:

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

### Suunnitteluagentin ohjeet

Suunnittelija saa reititysohjeensa tiedostosta `ChatOptions.Instructions` ja käyttää niitä tehtävien osoittamiseen alla luetelluille agenteille.

- FlightBooking: Lentojen varaamiseen ja lentotietojen antamiseen
- HotelBooking: Hotellien varaamiseen ja hotellitietojen antamiseen
- CarRental: Auton vuokraamiseen ja autonvuokraustietojen antamiseen
- ActivitiesBooking: Aktiviteettien varaamiseen ja niihin liittyvien tietojen antamiseen
- DestinationInfo: Kohteita koskevien tietojen antamiseen
- DefaultAgent: Yleisten pyyntöjen käsittelyyn

## Odotettu tuloste

Kun suoritat agentin matkan suunnittelupyynnöllä, se analysoi pyynnön ja luo rakenteisen suunnitelman, jossa tehtävät osoitetaan asianmukaisille erikoistuneille agenteille ja joka on muotoiltu TravelPlan-skeeman mukaiseksi JSONiksi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->