# 🛠️ Edistynyt työkalujen käyttö Microsoft Foundryssa (Responses API) (.NET)

## 📋 Oppimistavoitteet

Tässä muistikirjassa esitellään yritystason työkalujen integrointimalleja Microsoft Agent Frameworkin avulla .NETissä ja Microsoft Foundryssa (Responses API). Opit rakentamaan kehittyneitä agentteja, joissa on useita erikoistuneita työkaluja, hyödyntäen C##-kielen vahvaa tyypitystä ja .NETin yritystason ominaisuuksia.

### Edistyneet työkalutoiminnot, jotka opit hallitsemaan

- 🔧 **Monityökaluarkkitehtuuri**: Useita erikoistuneita toimintoja sisältävien agenttien rakentaminen
- 🎯 **Tyyppiturvallinen työkalujen suoritus**: C#:n käännösaikainen validointi
- 📊 **Yrityskäyttöön soveltuvat työkalumallit**: Tuotantovalmiit työkalut ja virheenkäsittely
- 🔗 **Työkalujen yhdistäminen**: Työkalujen yhdistäminen monimutkaisia liiketoimintatyönkulkuja varten

## 🎯 .NET-työkaluarkkitehtuurin edut

### Yrityskäyttöön tarkoitetut työkalutoiminnot

- **Käännösaikainen validointi**: Vahva tyypitys varmistaa työkalujen parametrien oikeellisuuden
- **Riippuvuuksien injektointi**: IoC-säilön integrointi työkalujen hallintaan
- **Async/Await-mallit**: Työkalujen suoritus ilman estävää odotusta ja asianmukainen resurssien hallinta
- **Rakenteinen lokitus**: Sisäänrakennettu lokituksen integrointi työkalujen suorituksen valvontaan

### Tuotantovalmiit mallit

- **Poikkeusten käsittely**: Kattava virheiden hallinta tyypitetyillä poikkeuksilla
- **Resurssien hallinta**: Asianmukaiset vapautusmallit ja muistinhallinta
- **Suorituskyvyn valvonta**: Sisäänrakennetut mittarit ja suorituskykylaskurit
- **Määritysten hallinta**: Tyyppiturvalliset määritykset ja validointi

## 🔧 Tekninen arkkitehtuuri

### .NET-työkalujen keskeiset osat

- **Microsoft.Extensions.AI**: Yhtenäinen työkalujen abstraktiokerros
- **Microsoft.Agents.AI**: Yritystason työkalujen orkestrointi
- **Microsoft Foundry (Responses API)**: Suorituskykyinen API-asiakas yhteyksien yhdistämisellä

### Työkalujen suoritusputki

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Työkaluluokat ja mallit

### 1. **Tietojenkäsittelytyökalut**

- **Syötteen validointi**: Vahva tyypitys ja data-annotaatiot
- **Muunnostoiminnot**: Tyyppiturvallinen tietojen muuntaminen ja muotoilu
- **Liiketoimintalogiikka**: Toimialakohtaiset laskenta- ja analyysityökalut
- **Tulosteen muotoilu**: Rakenteisen vastauksen muodostaminen

### 2. **Integrointityökalut** 

- **API-yhdistimet**: REST-palveluiden integrointi HttpClientillä
- **Tietokantatyökalut**: Entity Framework -integrointi tietojen käyttöä varten
- **Tiedostotoiminnot**: Suojatut tiedostojärjestelmätoiminnot validoinnilla
- **Ulkoiset palvelut**: Kolmannen osapuolen palveluiden integrointimallit

### 3. **Aputyökalut**

- **Tekstin käsittely**: Merkkijonojen käsittely- ja muotoiluapuohjelmat
- **Päivämäärä/aikaoperaatiot**: Kulttuuriasetukset huomioivat päivämäärä/aikalaskennat
- **Matemaattiset työkalut**: Tarkkuuslaskenta ja tilastolliset toiminnot
- **Validointityökalut**: Liiketoimintasääntöjen validointi ja tietojen tarkistus

Valmiina rakentamaan .NETissä yritystason agentteja tehokkailla ja tyyppiturvallisilla työkaluilla? Suunnitellaan ammattitason ratkaisuja! 🏢⚡

## 🚀 Aloittaminen

Tämän esimerkin agentit suoritetaan prosessin sisällä. Ne kutsuvat projektin Responses APIa mallipäättelyä varten; niitä ei ole rekisteröity Foundryyn agenttiversioina. Kiinnitetyt SDK-paketit merkitsevät jotkin Responses- ja työkalutyypit kokeellisiksi; esimerkit ottavat nämä diagnostiikat nimenomaisesti käyttöön.

### Edellytykset

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) tai uudempi
- Azure- [tilaus](https://azure.microsoft.com/free/) sekä Microsoft Foundry -projekti ja Responses APIa tukeva mallin käyttöönotto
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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Tai dotnet CLI:n avulla:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Katso [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) koko koodi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->