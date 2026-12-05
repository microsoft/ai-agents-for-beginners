# 🎯 Suunnittelumallit ja suunnittelu Azure OpenAI:n (Responses API) kanssa (.NET)

## 📋 Oppimistavoitteet

Tämä muistikirja esittelee yritystason suunnittelu- ja arkkitehtuurimallit älykkäiden agenttien rakentamiseen Microsoft Agent Frameworkilla .NET:ssä ja Azure OpenAI:lla (Responses API). Opit luomaan agentteja, jotka pystyvät hajottamaan monimutkaisia ongelmia, suunnittelemaan monivaiheisia ratkaisuja ja suorittamaan kehittyneitä työnkulkuja .NET:n yritysominaisuuksilla.

## ⚙️ Vaatimukset ja käyttöönotto

**Kehitysympäristö:**
- .NET 9.0 SDK tai uudempi
- Visual Studio 2022 tai VS Code C#-laajennuksella
- Azure-tilaus, jossa on Azure OpenAI -resurssi ja mallin käyttöönotto
- Azure CLI — kirjaudu sisään `az login` avulla

**Vaaditut riippuvuudet:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Ympäristöasetukset (.env-tiedosto):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## Koodin suoritus

Tässä oppitunnissa on .NET Single File App -toteutus. Suorita se näin:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Tai käytä komentoa dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Koodin toteutus

Täydellinen toteutus löytyy tiedostosta `07-dotnet-agent-framework.cs`, jossa demonstroidaan:

- Ympäristöasetusten lataaminen DotNetEnvillä
- Azure OpenAI -asiakasohjelman konfigurointi ja tekoälyagentin luominen käyttäen `GetChatClient().AsAIAgent()`
- Rakenteellisten tietomallien määrittely (Plan ja TravelPlan) JSON-serialisoinnilla
- Rakenteellisen ulostulon tekoälyagentin luominen JSON-skeeman avulla
- Suunnittelupyyntöjen suorittaminen tyyppiturvallisilla vastauksilla

## Keskeiset käsitteet

### Rakenteellinen suunnittelu tyyppiturvallisilla malleilla

Agentti käyttää C#-luokkia määrittelemään suunnittelun ulostulon rakenteen:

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

### JSON-skeema rakenteellisille ulostuloille

Agentti on konfiguroitu palauttamaan vastauksia, jotka vastaavat TravelPlan-skeemaa:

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

### Suunnitteluagentin ohjeet

Suunnittelija saa reititysohjeensa `ChatOptions.Instructions` kautta ja käyttää niitä määrittäessään alitehtäviä alla listatuille agenteille.

- FlightBooking: Lentojen varaamiseen ja lentotietojen tarjoamiseen
- HotelBooking: Hotellien varaamiseen ja hotellitietojen tarjoamiseen
- CarRental: Autonvuokraukseen ja autonvuokraustietojen tarjoamiseen
- ActivitiesBooking: Aktiviteettien varaamiseen ja aktiviteettitietojen tarjoamiseen
- DestinationInfo: Kohdetietojen tarjoamiseen
- DefaultAgent: Yleisten pyyntöjen käsittelyyn

## Odotettu tulos

Kun suoritat agentin matkasuunnitelmapyyntöjen kanssa, se analysoi pyynnön ja luo rakenteellisen suunnitelman asianmukaisine tehtävänjakoineen erikoistuneille agenteille, JSON-muodossa ja TravelPlan-skeeman mukaisesti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->