# 🛠️ Edistynyt työkalujen käyttö Microsoft Foundrylla (Responses API) (.NET)

## 📋 Oppimistavoitteet

Tässä muistikirjassa esitellään yritystason työkalujen integrointimalleja, joissa käytetään Microsoft Agent Frameworkia .NETissä Microsoft Foundryn (Responses API) kanssa. Opit rakentamaan kehittyneitä agentteja, joilla on useita erikoistuneita työkaluja, hyödyntäen C#:n vahvaa tyypitystä ja .NETin yritystason ominaisuuksia.

### Hallitset seuraavat edistyneet työkalutoiminnot

- 🔧 **Monityökaluarkkitehtuuri**: Useita erikoistuneita toimintoja sisältävien agenttien rakentaminen
- 🎯 **Tyyppiturvallinen työkalujen suoritus**: C#:n käännösaikaisen validoinnin hyödyntäminen
- 📊 **Yrityskäyttöön soveltuvat työkalumallit**: Tuotantovalmiiden työkalujen suunnittelu ja virheenkäsittely
- 🔗 **Työkalujen yhdistäminen**: Työkalujen yhdistäminen monimutkaisia liiketoimintatyönkulkuja varten

## 🎯 .NETin työkalujen arkkitehtuurin edut

### Yrityskäyttöön tarkoitetut työkalujen ominaisuudet

- **Käännösaikainen validointi**: Vahva tyypitys varmistaa työkalujen parametrien oikeellisuuden
- **Riippuvuuksien injektointi**: IoC-säilön integrointi työkalujen hallintaan
- **Async/Await-mallit**: Estämätön työkalujen suoritus ja asianmukainen resurssien hallinta
- **Rakenteinen lokikirjaus**: Sisäänrakennettu lokikirjauksen integrointi työkalujen suorituksen valvontaan

### Tuotantovalmiit mallit

- **Poikkeusten käsittely**: Kattava virheiden hallinta tyypitetyillä poikkeuksilla
- **Resurssien hallinta**: Asianmukaiset vapautusmallit ja muistinhallinta
- **Suorituskyvyn valvonta**: Sisäänrakennetut metriikat ja suorituskykylaskurit
- **Määritysten hallinta**: Tyyppiturvallinen määritys ja validointi

## 🔧 Tekninen arkkitehtuuri

### .NETin keskeiset työkalukomponentit

- **Microsoft.Extensions.AI**: Yhtenäinen työkalujen abstraktiokerros
- **Microsoft.Agents.AI**: Yritystason työkalujen orkestrointi
- **Microsoft Foundry (Responses API)**: Suorituskykyinen API-asiakas yhteyspoolauksella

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

## 🛠️ Työkaluluokat ja -mallit

### 1. **Tietojenkäsittelytyökalut**

- **Syötteen validointi**: Vahva tyypitys tietomerkintöjen avulla
- **Muunnot**: Tyyppiturvallinen tietojen muuntaminen ja muotoilu
- **Liiketoimintalogiikka**: Toimialakohtaiset laskenta- ja analysointityökalut
- **Tulosteen muotoilu**: Rakenteisten vastausten luominen

### 2. **Integrointityökalut** 

- **API-liittimet**: RESTful-palveluiden integrointi HttpClientin avulla
- **Tietokantatyökalut**: Entity Framework -integrointi tietojen käyttöä varten
- **Tiedostotoiminnot**: Suojatut tiedostojärjestelmätoiminnot validoinnilla
- **Ulkoiset palvelut**: Kolmannen osapuolen palveluiden integrointimallit

### 3. **Apuohjelmat**

- **Tekstinkäsittely**: Merkkijonojen käsittely- ja muotoiluapuohjelmat
- **Päivämäärä- ja aikatoiminnot**: Kulttuuriasetukset huomioivat päivämäärä- ja aikalaskelmat
- **Matemaattiset työkalut**: Tarkkuuslaskelmat ja tilastolliset toiminnot
- **Validointityökalut**: Liiketoimintasääntöjen validointi ja tietojen tarkistaminen

Oletko valmis rakentamaan .NETissä yritystason agentteja, joilla on tehokkaat ja tyyppiturvalliset työkalutoiminnot? Suunnitellaan ammattitason ratkaisuja! 🏢⚡

## 🚀 Aloittaminen

Tämän esimerkin agentit suoritetaan prosessin sisällä. Ne kutsuvat projektin Responses APIa mallin päättelyä varten; ne eivät ole Foundryyn rekisteröityjä agenttiversioita. Kiinnitetyt SDK-paketit merkitsevät jotkin Responses- ja työkalutyypit kokeellisiksi; esimerkeissä nämä diagnostiikat otetaan erikseen käyttöön.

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

Esimerkkikoodin suorittaminen:

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Tai dotnet CLI:tä käyttäen:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Katso koko koodi: [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->