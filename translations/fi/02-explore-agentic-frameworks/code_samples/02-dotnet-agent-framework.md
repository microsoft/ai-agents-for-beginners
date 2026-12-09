# 🔍 Microsoft Agent Frameworkin tutkiminen – perusagentti (.NET)

## 📋 Oppimistavoitteet

Tässä esimerkissä tutustutaan Microsoft Agent Frameworkin peruskäsitteisiin .NETissä toteutetun perusagentin avulla. Opit agenttisten järjestelmien keskeisiä toimintamalleja ja ymmärrät, miten älykkäät agentit toimivat konepellin alla C#:n ja .NET-ekosysteemin avulla.

### Mitä opit

- 🏗️ **Agentin arkkitehtuuri**: Tekoälyagenttien perusrakenteen ymmärtäminen .NETissä
- 🛠️ **Työkalujen integrointi**: Miten agentit käyttävät ulkoisia funktioita kyvykkyyksiensä laajentamiseen  
- 💬 **Keskustelun kulku**: Monivuoroisten keskustelujen ja kontekstin hallinta istuntojen avulla
- 🔧 **Määritysmallit**: Parhaat käytännöt agenttien määritykseen ja hallintaan .NETissä

## 🎯 Keskeiset käsiteltävät käsitteet

### Agenttisten järjestelmien viitekehyksen periaatteet

- **Autonomia**: Miten agentit tekevät itsenäisiä päätöksiä .NETin tekoälyabstraktioiden avulla
- **Reaktiivisuus**: Ympäristön muutoksiin ja käyttäjän syötteisiin vastaaminen
- **Proaktiivisuus**: Aloitteiden tekeminen tavoitteiden ja kontekstin perusteella
- **Sosiaalisuus**: Vuorovaikutus luonnollisella kielellä agentti-istuntojen avulla

### Tekniset komponentit

- **AIAgent**: Agentin keskeinen orkestrointi ja keskustelunhallinta (.NET)
- **Työkalufunktiot**: Agentin kyvykkyyksien laajentaminen C#-metodeilla ja attribuuteilla
- **Microsoft Foundry -integrointi**: Kielimallien hyödyntäminen Microsoft Foundry Responses API:n kautta
- **Suojattu määritys**: Päätepisteiden hallinta ympäristömuuttujien avulla

## 🔧 Teknologiapino

### Keskeiset teknologiat

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) -integrointi
- Azure.AI.Projects-asiakasohjelmamallit
- Prosessin ympäristöstä luettava ympäristöpohjainen määritys

### Agentin kyvykkyydet

- Luonnollisen kielen ymmärtäminen ja tuottaminen
- Funktiokutsut ja työkalujen käyttö C#-attribuuteilla
- Kontekstin huomioivat vastaukset keskusteluistuntojen avulla
- Laajennettava arkkitehtuuri riippuvuuksien injektointimallien avulla

## 📚 Viitekehysten vertailu

Tässä esimerkissä esitellään Microsoft Agent Frameworkin lähestymistapa verrattuna muihin agenttisiin viitekehyksiin:

| Ominaisuus | Microsoft Agent Framework | Muut viitekehykset |
|---------|-------------------------|------------------|
| **Integrointi** | Natiivi Microsoft-ekosysteemi | Vaihteleva yhteensopivuus |
| **Yksinkertaisuus** | Selkeä ja intuitiivinen API | Usein monimutkainen käyttöönotto |
| **Laajennettavuus** | Työkalujen helppo integrointi | Riippuu viitekehyksestä |
| **Valmis yrityskäyttöön** | Suunniteltu tuotantokäyttöön | Vaihtelee viitekehyksittäin |

## 🚀 Aloittaminen

Tämän esimerkin agentit suoritetaan prosessin sisällä. Ne kutsuvat projektin Responses API:a mallin päättelyä varten; ne eivät ole Foundryyn rekisteröityjä agenttiversioita. Kiinnitettyjen SDK-pakettien jotkin Responses- ja työkalutyypit on merkitty kokeellisiksi; esimerkeissä nämä diagnostiikat otetaan nimenomaisesti käyttöön.

### Edellytykset

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) tai uudempi
- [Azure-tilaus](https://azure.microsoft.com/free/), jossa on Microsoft Foundry -projekti ja Responses-rajapintaa tukeva mallin käyttöönotto
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — kirjaudu sisään komennolla `az login`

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

Suorita koodiesimerkki seuraavasti:

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Tai dotnet CLI:n avulla:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Katso koko koodi tiedostosta [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs).

## 🎓 Keskeiset opit

1. **Agentin arkkitehtuuri**: Microsoft Agent Framework tarjoaa selkeän ja tyyppiturvallisen tavan rakentaa tekoälyagentteja .NETissä
2. **Työkalujen integrointi**: `[Description]`-attribuuteilla koristelluista funktioista tulee agentin käytettävissä olevia työkaluja
3. **Keskustelun konteksti**: Istuntojen hallinta mahdollistaa monivuoroiset keskustelut, joissa koko konteksti huomioidaan
4. **Määritysten hallinta**: Ympäristömuuttujien ja suojatun tunnistetietojen käsittelyn käyttö noudattaa .NETin parhaita käytäntöjä
5. **Microsoft Foundry Responses API**: Agentti käyttää Microsoft Foundry Responses API:a Azure.AI.Projects SDK:n kautta

## 🔗 Lisäresurssit

- [Microsoft Agent Frameworkin dokumentaatio](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK:t](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NETin yksitiedostosovellukset](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->