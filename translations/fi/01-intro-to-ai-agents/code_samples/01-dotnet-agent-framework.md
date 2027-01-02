# 🌍 Tekoälymatkaopas Microsoft Agent Frameworkilla (.NET)

## 📋 Skenaarion yleiskatsaus

Tämä esimerkki havainnollistaa, miten Microsoft Agent Framework for .NET -kehyksen avulla voidaan rakentaa älykäs matkan suunnitteluagentti. Agentti voi luoda automaattisesti yksilöllisiä päiväretkisuunnitelmia satunnaisiin kohteisiin ympäri maailmaa.

### Keskeiset ominaisuudet:

- 🎲 **Satunnaisen kohteen valinta**: Valitsee lomakohteita mukautetun työkalun avulla
- 🗺️ **Älykäs matkan suunnittelu**: Luo yksityiskohtaiset päiväkohtaiset matkasuunnitelmat
- 🔄 **Reaaliaikainen suoratoisto**: Tukee sekä välittömiä että suoratoistettavia vastauksia
- 🛠️ **Mukautettujen työkalujen integrointi**: Havainnollistaa, miten agentin ominaisuuksia voidaan laajentaa

## 🔧 Tekninen arkkitehtuuri

### Keskeiset teknologiat

- **Microsoft Agent Framework**: Uusin .NET-toteutus tekoälyagenttien kehittämiseen
- **Microsoft Foundry (Responses API)**: Käyttää mallin päättelyyn Microsoft Foundryn Responses APIa
- **Azure Identity**: Suojattu kirjautuminen käyttämällä `AzureCliCredential` (`az login`)
- **Suojattu määritys**: Ympäristöpohjainen päätepisteiden hallinta

### Keskeiset osat

1. **AIAgent**: Agentin pääorkestroija, joka hallitsee keskustelun kulkua
2. **Mukautetut työkalut**: `GetRandomDestination()` agentin käytettävissä oleva funktio
3. **Responses-asiakasohjelma**: Microsoft Foundry Responses -pohjainen keskustelurajapinta
4. **Suoratoiston tuki**: Reaaliaikaisen vastausten luomisen ominaisuudet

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

Tämän esimerkin agentit suoritetaan prosessin sisällä. Ne kutsuvat projektin Responses APIa mallin päättelyä varten; ne eivät ole Foundryyn rekisteröityjä agenttiversioita. Kiinnitetyt SDK-paketit määrittävät osan Responses- ja työkalutyypeistä kokeellisiksi; esimerkit ottavat nämä diagnostiikkailmoitukset nimenomaisesti käyttöön.

### Edellytykset

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) tai uudempi
- Azure- [tilaus](https://azure.microsoft.com/free/) jossa on Microsoft Foundry -projekti ja Responses-rajapintaa tukeva mallin käyttöönotto
- Azure [CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — kirjaudu sisään komennolla `az login`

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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Tai käytä dotnet CLI:tä:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Katso [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) koko koodi.

## 🎓 Keskeiset opit

1. **Agentin arkkitehtuuri**: Microsoft Agent Framework tarjoaa selkeän ja tyyppiturvallisen tavan rakentaa tekoälyagentteja .NETissä
2. **Työkalujen integrointi**: Funktioista, jotka on merkitty `[Description]` määritteillä, tulee agentin käytettävissä olevia työkaluja
3. **Määritysten hallinta**: Ympäristömuuttujien käyttö ja tunnistetietojen turvallinen käsittely noudattavat .NETin parhaita käytäntöjä
4. **Microsoft Foundry Responses API**: Agentti käyttää Microsoft Foundryn Responses APIa Azure.AI.Projects SDK:n kautta

## 🔗 Lisäresurssit

- [Microsoft Agent Frameworkin dokumentaatio](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundryn SDK:t](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->