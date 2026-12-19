# 🎨 Agenttiset suunnittelumallit Microsoft Foundryssa (Responses API) (.NET)

## 📋 Oppimistavoitteet

Tässä esimerkissä esitellään yritystason suunnittelumalleja älykkäiden agenttien rakentamiseen Microsoft Agent Frameworkilla .NETissä ja Microsoft Foundrylla (Responses API) -integraation avulla. Opit ammattimaisia malleja ja arkkitehtuurisia lähestymistapoja, joiden ansiosta agentit ovat valmiita tuotantoon, ylläpidettäviä ja skaalautuvia.

### Yritystason suunnittelumallit

- 🏭 **Tehdasmalli**: Agenttien luonnin yhdenmukaistaminen riippuvuusinjektiolla
- 🔧 **Rakentajamalli**: Sujuva agentin määritys ja käyttöönotto
- 🧵 **Säieturvalliset mallit**: Samanaikaisten keskustelujen hallinta
- 📋 **Tietovarastomalli**: Työkalujen ja toimintojen hallittu organisointi

## 🎯 .NET-kohtaiset arkkitehtuuriset edut

### Yrityskäyttöön tarkoitetut ominaisuudet

- **Vahva tyypitys**: Käännösaikainen validointi ja IntelliSense-tuki
- **Riippuvuusinjektio**: Sisäänrakennettu DI-säilön integrointi
- **Määritysten hallinta**: IConfiguration- ja Options-mallit
- **Async/Await**: Ensiluokkainen tuki asynkroniselle ohjelmoinnille

### Tuotantovalmiit mallit

- **Lokituksen integrointi**: ILogger- ja rakenteisen lokituksen tuki
- **Kuntotarkistukset**: Sisäänrakennettu valvonta ja diagnostiikka
- **Määritysten validointi**: Vahva tyypitys data-annotaatioiden avulla
- **Virheenkäsittely**: Poikkeusten jäsennelty hallinta

## 🔧 Tekninen arkkitehtuuri

### Keskeiset .NET-komponentit

- **Microsoft.Extensions.AI**: Yhtenäiset tekoälypalveluiden abstraktiot
- **Microsoft.Agents.AI**: Yrityskäyttöön tarkoitettu agenttien orkestrointikehys
- **Microsoft Foundry (Responses API)**: Suorituskykyiset API-asiakasmallit
- **Määritysjärjestelmä**: appsettings.json- ja ympäristöintegraatio

### Suunnittelumallien toteutus

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Esitellyt yritystason mallit

### 1. **Luontimallit**

- **Agenttitehdas**: Agenttien keskitetty luonti yhdenmukaisilla määrityksillä
- **Rakentajamalli**: Sujuva API monimutkaisten agenttien määritykseen
- **Singleton-malli**: Jaettujen resurssien ja määritysten hallinta
- **Riippuvuusinjektio**: Löyhä kytkentä ja testattavuus

### 2. **Käyttäytymismallit**

- **Strategiamalli**: Vaihdettavissa olevat työkalujen suoritusstrategiat
- **Komentomalli**: Kapseloidut agenttitoiminnot, joissa on kumoamisominaisuus/uudelleen tekeminen
- **Tarkkailijamalli**: Tapahtumapohjainen agentin elinkaaren hallinta
- **Templaattimenetelmä**: Agentin suoritusprosessien yhdenmukaistaminen

### 3. **Rakennemallit**

- **Sovitinmalli**: Microsoft Foundry (Responses API) integrointikerros
- **Koristemalli**: Agentin toimintojen laajentaminen
- **Julkisivumalli**: Yksinkertaistetut agenttien käyttöliittymät
- **Välityspalvelinmalli**: Laiska lataus ja välimuistin käyttö suorituskyvyn parantamiseksi

## 📚 .NET-suunnitteluperiaatteet

### SOLID-periaatteet

- **Yhden vastuun periaate**: Jokaisella komponentilla on yksi selkeä tarkoitus
- **Avoin/Suljettu**: Laajennettavissa ilman muutoksia
- **Liskovin korvausperiaate**: Rajapintoihin perustuvat työkalutoteutukset
- **Rajapintojen eriyttämisperiaate**: Tarkkarajaiset, yhtenäiset rajapinnat
- **Riippuvuuksien kääntämisperiaate**: Riippuvuuksien tulee kohdistua abstraktioihin, ei konkreettisiin toteutuksiin

### Puhdas arkkitehtuuri

- **Toimialuekerros**: Agenttien ja työkalujen keskeiset abstraktiot
- **Sovelluskerros**: Agenttien orkestrointi ja työnkulut
- **Infrastruktuurikerros**: Microsoft Foundry (Responses API) integrointi ja ulkoiset palvelut
- **Esityskerros**: Käyttäjän vuorovaikutus ja vastausten muotoilu

## 🔒 Yrityskäytön huomioitavat seikat

### Tietoturva

- **Tunnistetietojen hallinta**: API-avainten turvallinen käsittely IConfigurationilla
- **Syötteen validointi**: Vahva tyypitys ja data-annotaatioihin perustuva validointi
- **Tulosteen puhdistaminen**: Vastausten turvallinen käsittely ja suodatus
- **Auditointilokitus**: Toimintojen kattava seuranta

### Suorituskyky

- **Async-mallit**: Estämättömät I/O-operaatiot
- **Yhteyksien poolaus**: HTTP-asiakkaiden tehokas hallinta
- **Välimuisti**: Vastausten tallentaminen välimuistiin suorituskyvyn parantamiseksi
- **Resurssien hallinta**: Asianmukaiset vapautus- ja siivousmallit

### Skaalautuvuus

- **Säieturvallisuus**: Samanaikaisen agenttisuorituksen tuki
- **Resurssien poolaus**: Resurssien tehokas hyödyntäminen
- **Kuormituksen hallinta**: Nopeusrajoitus ja taustapaineen hallinta
- **Valvonta**: Suorituskykymittarit ja kuntotarkistukset

## 🚀 Tuotantoon käyttöönotto

- **Määritysten hallinta**: Ympäristökohtaiset asetukset
- **Lokitusstrategia**: Rakenteinen lokitus korrelaatiotunnisteilla
- **Virheenkäsittely**: Poikkeusten yleinen käsittely ja asianmukainen palautuminen
- **Valvonta**: Sovelluksen suorituskykytiedot ja suorituskykylaskurit
- **Testaus**: Yksikkötestit, integrointitestit ja kuormitustestauksen mallit

Valmis rakentamaan yritystason älykkäitä agentteja .NETillä? Suunnitellaan kestävä ratkaisu! 🏢✨

## 🚀 Aloittaminen

Tämän esimerkin agentit suoritetaan prosessin sisällä. Ne kutsuvat projektin Responses API:a mallin päättelyä varten; ne eivät ole Foundryyn rekisteröityjä agenttiversioita. Kiinnitetyt SDK-paketit merkitsevät osan Responses- ja työkalutyypeistä kokeellisiksi; esimerkeissä nämä diagnostiikkailmoitukset hyväksytään eksplisiittisesti.

### Edellytykset

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) tai uudempi
- Azure- [tilaus](https://azure.microsoft.com/free/) jossa on Microsoft Foundry -projekti ja Responses-yhteensopiva mallin käyttöönotto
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

Katso [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) koko koodi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->