# 🌍 Tekoälymatkaopas Microsoft Agent Frameworkilla (.NET)

## 📋 Skenaarion yleiskatsaus

Tämä esimerkki havainnollistaa, miten Microsoft Agent Framework for .NET -kehyksen avulla voidaan rakentaa älykäs matkan suunnitteluagentti. Agentti voi luoda automaattisesti henkilökohtaisia päiväretkisuunnitelmia satunnaisiin kohteisiin ympäri maailmaa.

### Keskeiset ominaisuudet:

- 🎲 **Satunnaisen kohteen valinta**: Käyttää mukautettua työkalua lomakohteiden valintaan
- 🗺️ **Älykäs matkan suunnittelu**: Laatii yksityiskohtaisia päiväkohtaisia matkasuunnitelmia
- 🔄 **Reaaliaikainen suoratoisto**: Tukee sekä välittömiä että suoratoistettuja vastauksia
- 🛠️ **Mukautettujen työkalujen integrointi**: Havainnollistaa, miten agentin ominaisuuksia voidaan laajentaa

## 🔧 Tekninen arkkitehtuuri

### Keskeiset teknologiat

- **Microsoft Agent Framework**: Uusin .NET-toteutus tekoälyagenttien kehittämiseen
- **Microsoft Foundry (Responses API)**: Käyttää Microsoft Foundryn Responses API:a mallin päättelyyn
- **Azure Identity**: Suojattu sisäänkirjautuminen käyttäen `AzureCliCredential` (`az login`)
- **Suojattu määritys**: Ympäristöön perustuva päätepisteiden hallinta

### Keskeiset osat

1. **AIAgent**: Agentin pääorkestroija, joka hallitsee keskustelun kulkua
2. **Mukautetut työkalut**: Agentin käytettävissä oleva `GetRandomDestination()`-funktio
3. **Responses-asiakasohjelma**: Microsoft Foundryn Responses-palveluun perustuva keskustelurajapinta
4. **Suoratoiston tuki**: Reaaliaikaiset vastausten luontiominaisuudet

### Integrointimalli

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Aloittaminen

Tämän esimerkin agentit suoritetaan prosessin sisällä. Ne kutsuvat projektin Responses API:a mallin päättelyyn; ne eivät ole Foundryyn rekisteröityjä agenttiversioita. Kiinnitettyjen SDK-pakettien jotkin Responses- ja työkalutyypit on merkitty kokeellisiksi; esimerkeissä nämä diagnostiikkailmoitukset otetaan erikseen käyttöön.

### Edellytykset

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) tai uudempi
- [Azure-tilaus](https://azure.microsoft.com/free/), jossa on Microsoft Foundry -projekti ja Responses-yhteensopiva mallin käyttöönotto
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

Voit suorittaa koodiesimerkin seuraavasti:

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Tai dotnet CLI:tä käyttäen:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Katso täydellinen koodi: [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs).

## 🎓 Tärkeimmät opit

1. **Agenttiarkkitehtuuri**: Microsoft Agent Framework tarjoaa selkeän ja tyyppiturvallisen tavan rakentaa tekoälyagentteja .NETissä
2. **Työkalujen integrointi**: `[Description]`-määritteillä merkityt funktiot tulevat agentin käytettävissä oleviksi työkaluiksi
3. **Määritysten hallinta**: Ympäristömuuttujien ja tunnistetietojen turvallinen käsittely noudattavat .NETin parhaita käytäntöjä
4. **Microsoft Foundryn Responses API**: Agentti käyttää Microsoft Foundryn Responses API:a Azure.AI.Projects SDK:n kautta

## 🔗 Lisäresurssit

- [Microsoft Agent Frameworkin dokumentaatio](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry -SDK:t](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NETin yhden tiedoston sovellukset](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->