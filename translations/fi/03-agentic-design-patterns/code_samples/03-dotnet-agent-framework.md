# 🎨 Agenttisuunnittelun mallit Microsoft Foundryn avulla (Responses API) (.NET)

## 📋 Oppimistavoitteet

Tämä esimerkki esittelee yritystason suunnittelumalleja älykkäiden agenttien rakentamiseen .NETissä Microsoft Agent Frameworkin avulla ja integroimiseen Microsoft Foundryyn (Responses API). Opit ammattimaisia malleja ja arkkitehtuuritapoja, joiden avulla agenteista tulee tuotantovalmiita, ylläpidettäviä ja skaalautuvia.

### Yritystason suunnittelumallit

- 🏭 **Factory-malli**: Agenttien yhdenmukainen luominen riippuvuusinjektion avulla
- 🔧 **Builder-malli**: Agenttien sujuva määritys ja käyttöönotto
- 🧵 **Säieturvalliset mallit**: Samanaikaisten keskustelujen hallinta
- 📋 **Repository-malli**: Työkalujen ja ominaisuuksien järjestelmällinen hallinta

## 🎯 .NET-kohtaiset arkkitehtuuriedut

### Yritystason ominaisuudet

- **Vahva tyypitys**: Käännösaikainen validointi ja IntelliSense-tuki
- **Riippuvuusinjektio**: Sisäänrakennettu DI-säilöintegraatio
- **Määritysten hallinta**: IConfiguration- ja Options-mallit
- **Async/Await**: Ensiluokkainen tuki asynkroniselle ohjelmoinnille

### Tuotantovalmiit mallit

- **Lokituksen integrointi**: ILogger- ja rakenteisen lokituksen tuki
- **Kuntotarkistukset**: Sisäänrakennettu valvonta ja diagnostiikka
- **Määritysten validointi**: Vahva tyypitys tietomerkintöjen avulla
- **Virheenkäsittely**: Jäsennelty poikkeusten hallinta

## 🔧 Tekninen arkkitehtuuri

### .NETin ydinkomponentit

- **Microsoft.Extensions.AI**: Yhtenäiset tekoälypalveluiden abstraktiot
- **Microsoft.Agents.AI**: Yritystason agenttien orkestrointikehys
- **Microsoft Foundry (Responses API)**: Tehokkaat API-asiakasmallit
- **Määritysjärjestelmä**: appsettings.json- ja ympäristöintegraatio

### Suunnittelumallien toteutus

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Esiteltävät yritystason mallit

### 1. **Luontimallit**

- **Agent Factory**: Agenttien keskitetty luominen yhdenmukaisilla määrityksillä
- **Builder-malli**: Sujuva API agenttien monimutkaiseen määritykseen
- **Singleton-malli**: Jaetut resurssit ja määritysten hallinta
- **Riippuvuusinjektio**: Löyhä kytkentä ja testattavuus

### 2. **Toimintamallit**

- **Strategy-malli**: Vaihdettavissa olevat työkalujen suoritustavat
- **Command-malli**: Kapseloidut agenttitoiminnot, joissa on kumoa- ja tee uudelleen -toiminnot
- **Observer-malli**: Tapahtumapohjainen agentin elinkaaren hallinta
- **Template Method -malli**: Agenttien suoritusprosessien yhdenmukaistaminen

### 3. **Rakennemallit**

- **Adapter-malli**: Microsoft Foundryn (Responses API) integrointikerros
- **Decorator-malli**: Agentin ominaisuuksien laajentaminen
- **Facade-malli**: Yksinkertaistetut agenttien vuorovaikutusrajapinnat
- **Proxy-malli**: Laiska lataus ja välimuistitus suorituskyvyn parantamiseksi

## 📚 .NETin suunnitteluperiaatteet

### SOLID-periaatteet

- **Yksi vastuu**: Jokaisella komponentilla on yksi selkeä tarkoitus
- **Avoin/suljettu**: Laajennettavissa ilman muutoksia
- **Liskovin korvausperiaate**: Rajapintoihin perustuvat työkalutoteutukset
- **Rajapintojen eriyttäminen**: Rajatut ja yhtenäiset rajapinnat
- **Riippuvuuksien kääntäminen**: Riippuvuus abstraktioista, ei konkreettisista toteutuksista

### Puhdas arkkitehtuuri

- **Toimialuekerros**: Agenttien ja työkalujen keskeiset abstraktiot
- **Sovelluskerros**: Agenttien orkestrointi ja työnkulut
- **Infrastruktuurikerros**: Microsoft Foundryn (Responses API) integrointi ja ulkoiset palvelut
- **Esityskerros**: Käyttäjän vuorovaikutus ja vastausten muotoilu

## 🔒 Yritystason huomioitavaa

### Tietoturva

- **Tunnistetietojen hallinta**: API-avainten turvallinen käsittely IConfigurationin avulla
- **Syötteiden validointi**: Vahva tyypitys ja tietomerkintöihin perustuva validointi
- **Tulosteiden puhdistaminen**: Vastausten turvallinen käsittely ja suodatus
- **Tarkastuslokitus**: Kattava toimintojen seuranta

### Suorituskyky

- **Asynkroniset mallit**: Estämättömät I/O-toiminnot
- **Yhteyksien yhdistäminen**: HTTP-asiakkaiden tehokas hallinta
- **Välimuistitus**: Vastausten välimuistitus suorituskyvyn parantamiseksi
- **Resurssien hallinta**: Asianmukaiset vapautus- ja siivousmallit

### Skaalautuvuus

- **Säieturvallisuus**: Samanaikaisen agenttien suorituksen tuki
- **Resurssien yhdistäminen**: Resurssien tehokas käyttö
- **Kuormituksen hallinta**: Nopeusrajoitukset ja taustapaineen käsittely
- **Valvonta**: Suorituskykymittarit ja kuntotarkistukset

## 🚀 Tuotantoon käyttöönotto

- **Määritysten hallinta**: Ympäristökohtaiset asetukset
- **Lokitusstrategia**: Rakenteinen lokitus korrelaatiotunnisteiden avulla
- **Virheenkäsittely**: Poikkeusten globaali käsittely ja asianmukainen palautuminen
- **Valvonta**: Sovelluksen suorituskykyhavainnot ja suorituskykylaskurit
- **Testaus**: Yksikkötestit, integraatiotestit ja kuormitustestausmallit

Oletko valmis rakentamaan yritystason älykkäitä agentteja .NETillä? Suunnitellaan jotain kestävää! 🏢✨

## 🚀 Aloittaminen

Tämän esimerkin agentit suoritetaan prosessin sisällä. Ne kutsuvat projektin Responses APIa mallin päättelyä varten; ne eivät ole Foundryyn rekisteröityjä agenttiversioita. Kiinnitetyt SDK-paketit merkitsevät osan Responses- ja työkalutyypeistä kokeellisiksi; esimerkit ottavat kyseiset diagnostiikat käyttöön erikseen.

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

Koodiesimerkin suorittaminen:

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Tai dotnet CLI:n avulla:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Katso täydellinen koodi kohdasta [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->