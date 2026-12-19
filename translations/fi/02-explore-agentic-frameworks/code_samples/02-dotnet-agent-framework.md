# 🔍 Tutustuminen Microsoft Agent Frameworkiin – perusagentti (.NET)

## 📋 Oppimistavoitteet

Tässä esimerkissä tutustutaan Microsoft Agent Frameworkin peruskäsitteisiin toteuttamalla perusagentti .NETissä. Opit agenttien keskeisiä toimintamalleja ja ymmärrät, miten älykkäät agentit toimivat konepellin alla käyttäen C# ja .NET-ekosysteemiä.

### Mitä opit

- 🏗️ **Agentin arkkitehtuuri**: Tekoälyagenttien perusrakenteen ymmärtäminen .NETissä
- 🛠️ **Työkalujen integrointi**: Miten agentit käyttävät ulkoisia funktioita kyvykkyyksiensä laajentamiseen  
- 💬 **Keskustelun kulku**: Monikierroksisten keskustelujen ja kontekstin hallinta istuntojen avulla
- 🔧 **Määritysmallit**: Parhaat käytännöt agenttien käyttöönottoon ja hallintaan .NETissä

## 🎯 Keskeiset käsiteltävät käsitteet

### Agenttikehyksen periaatteet

- **Autonomia**: Miten agentit tekevät itsenäisiä päätöksiä .NETin tekoälyabstraktioiden avulla
- **Reaktiivisuus**: Reagointi ympäristön muutoksiin ja käyttäjän syötteisiin
- **Proaktiivisuus**: Aloitteellisuus tavoitteiden ja kontekstin perusteella
- **Sosiaalinen kyvykkyys**: Vuorovaikutus luonnollisella kielellä agentti-istuntojen kautta

### Tekniset komponentit

- **AIAgent**: Agentin orkestrointi ja keskustelunhallinta (.NET)
- **Työkalufunktiot**: Agentin kyvykkyyksien laajentaminen C# menetelmillä ja määritteillä
- **Microsoft Foundry -integrointi**: Kielimallien hyödyntäminen Microsoft Foundry Responses API:n kautta
- **Suojattu määritys**: Ympäristöön perustuva päätepisteiden hallinta

## 🔧 Teknologiapino

### Keskeiset teknologiat

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) -integrointi
- Azure.AI.Projects-asiakasohjelman toimintamallit
- Prosessiympäristöön perustuva määritys

### Agentin kyvykkyydet

- Luonnollisen kielen ymmärtäminen ja tuottaminen
- Funktiokutsut ja työkalujen käyttö C# määritteillä
- Kontekstin huomioivat vastaukset keskusteluistuntojen avulla
- Laajennettava arkkitehtuuri riippuvuusinjektion toimintamalleilla

## 📚 Kehysten vertailu

Tässä esimerkissä esitellään Microsoft Agent Frameworkin lähestymistapa verrattuna muihin agenttikehyksiin:

| Ominaisuus | Microsoft Agent Framework | Muut kehykset |
|---------|-------------------------|------------------|
| **Integrointi** | Natiivi Microsoft-ekosysteemi | Yhteensopivuus vaihtelee |
| **Yksinkertaisuus** | Selkeä ja intuitiivinen ohjelmointirajapinta | Usein monimutkainen käyttöönotto |
| **Laajennettavuus** | Työkalujen helppo integrointi | Riippuu kehyksestä |
| **Valmis yrityskäyttöön** | Suunniteltu tuotantokäyttöön | Vaihtelee kehyksen mukaan |

## 🚀 Aloittaminen

Tämän esimerkin agentit suoritetaan prosessin sisällä. Ne kutsuvat projektin Responses APIa mallipäättelyä varten; niitä ei rekisteröidä Foundryyn agenttiversioina. Kiinnitetyt SDK-paketit merkitsevät jotkin Responses- ja työkalutyypit kokeellisiksi; esimerkeissä nämä diagnostiikkailmoitukset ohitetaan nimenomaisesti.

### Edellytykset

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) tai uudempi
- Azure- [tilaus](https://azure.microsoft.com/free/) sekä Microsoft Foundry -projekti ja Responses-rajapintaa tukeva mallin käyttöönotto
- Azure- [CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — kirjaudu sisään komennolla `az login`

### Vaaditut ympäristömuuttujat

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### Esimerkkikoodi

Suorita koodiesimerkki

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Tai käytä dotnet CLI:tä:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Katso [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) koko koodi.

## 🎓 Keskeiset opit

1. **Agentin arkkitehtuuri**: Microsoft Agent Framework tarjoaa selkeän ja tyypitetysti turvallisen tavan rakentaa tekoälyagentteja .NETissä
2. **Työkalujen integrointi**: Funktiot, jotka on koristeltu määritteillä `[Description]` ovat agentin käytettävissä olevia työkaluja
3. **Keskustelukonteksti**: Istuntojen hallinta mahdollistaa monikierroksiset keskustelut, joissa koko konteksti huomioidaan
4. **Määritysten hallinta**: Ympäristömuuttujien käyttö ja tunnistetietojen turvallinen käsittely noudattavat .NETin parhaita käytäntöjä
5. **Microsoft Foundry Responses API**: Agentti käyttää Microsoft Foundry Responses APIa Azure.AI.Projects SDK:n kautta

## 🔗 Lisäresurssit

- [Microsoft Agent Frameworkin dokumentaatio](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK:t](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->