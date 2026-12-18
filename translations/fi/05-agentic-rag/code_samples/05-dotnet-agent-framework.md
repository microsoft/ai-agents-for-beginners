# 🔍 Yritystason RAG Microsoft Foundrylla (.NET)

## 📋 Oppimistavoitteet

Käytä Microsoft Agent Frameworkia ja versioitua Microsoft Foundry -agenttia vastataksesi toimitetun `document.md`.

- Lataa asiakirja ja odota, että sen indeksointi vektoritallennukseen valmistuu.
- Anna agentille File Search -työkalu, jonka käyttö rajataan kyseiseen tallennukseen.
- Pyydä lähdeviitteillä varustettua vastausta. Kokeile asiaankuulumatonta kysymystä ja katso, kieltäytyykö agentti ohjeensa mukaisesti vastaamasta.
- Poista ladattu tiedosto, tallennus ja agenttiversio harjoituksen jälkeen.

## 🎯 Yritystason RAG-arkkitehtuuri

### Yritystason keskeiset komponentit
- **Microsoft Foundry**: Hallittu yrityskäyttöön tarkoitettu tekoälyalusta, jossa on tietoturva- ja vaatimustenmukaisuusominaisuudet
- **Versioidut agentit**: Foundry-agentin deklaratiivinen määrittely kytkee File Searchin tämän suorituskerran vektoritallennukseen
- **Vektoritallennuksen hallinta**: Yritystason asiakirjojen indeksointi ja haku
- **Identiteetti-integraatio**: Microsoft Entra ID -todennus ja roolipohjainen käyttöoikeuksien hallinta

### .NETin edut yrityskäytössä
- **Tyyppiturvallisuus**: RAG-toimintojen ja tietorakenteiden käännösaikainen validointi
- **Asynkroninen suorituskyky**: Asiakirjojen käsittely ja haku ilman kutsuvan säikeen estymistä
- **Muistinhallinta**: Suurten asiakirjakokoelmien resurssien tehokas käyttö
- **Integraatiomallit**: Azure-palveluiden natiivi integraatio riippuvuusinjektion avulla

## 🏗️ Tekninen arkkitehtuuri

### Yritystason RAG-prosessi
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### .NETin keskeiset komponentit
- **Azure.AI.Projects**: Luo versioitu agentti ja hanki projektiin rajatut tiedosto-, vektoritallennus- ja Responses-asiakasoliot.
- **Azure.Identity**: Käytä `AzureCliCredential` jälkeen `az login`.
- **Microsoft Agent Framework**: Sovita versioon sidottu Responses-asiakasolio käytettäväksi `AIAgent` ja esitä kysymys `AgentSession`.

## 🔧 Yritystason ominaisuudet ja edut

Tietoturvaa, skaalausta ja käyttöönottoa käsittelevissä osioissa kuvataan näkökohtia tämän esimerkin laajentamiseen, ei demon toteuttamia hallintatoimia.

### Tietoturva ja vaatimustenmukaisuus
- **Microsoft Entra ID -integraatio**: Yrityksen identiteetinhallinta ja todennus
- **Roolipohjaiset käyttöoikeudet**: Asiakirjojen käytön ja toimintojen tarkkarajaiset käyttöoikeudet
- **Tietosuoja**: Arkaluonteisten asiakirjojen salaus tallennettaessa ja siirrettäessä
- **Tarkastusloki**: Kattava toimintojen seuranta vaatimustenmukaisuuden tarpeisiin

### Suorituskyky ja skaalautuvuus
- **Yhteyksien yhdistäminen**: Azure-palveluyhteyksien tehokas hallinta
- **Asynkroninen käsittely**: Toiminnot, jotka eivät estä suoritusta suuren läpimenon tilanteissa
- **Välimuististrategiat**: Usein käytettyjen asiakirjojen älykäs välimuistitus
- **Kuormantasaus**: Hajautettu käsittely suurissa käyttöönotoissa

### Hallinta ja valvonta
- **Kuntotarkistukset**: RAG-järjestelmän komponenttien sisäänrakennettu valvonta
- **Suorituskykymittarit**: Yksityiskohtainen analytiikka haun laadusta ja vastausajoista
- **Virheenkäsittely**: Kattava poikkeusten hallinta uudelleenyrityskäytäntöineen
- **Kokoonpanon hallinta**: Ympäristökohtaiset asetukset ja niiden validointi

## ⚙️ Edellytykset ja käyttöönotto

Suorita kohteesta `05-agentic-rag/code_samples` niin, että `document.md` ratkeaa. Käytä muistikirjassa C# (.NET Interactive) -ydintä. Kiinnitetyt SDK-paketit merkitsevät osan Responses- ja työkalutyypeistä kokeellisiksi; esimerkeissä näihin diagnostiikkailmoituksiin suostutaan erikseen.

**Kehitysympäristö:**
- .NET 10 SDK tai uudempi
- Visual Studio, jossa on .NET 10 -tuki, tai VS Code ja C-# laajennus
- Azure-tilaus ja Microsoft Foundry -käyttöoikeus

**Vaaditut NuGet-paketit:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Ympäristö ja käyttöoikeudet:** Kirjaudu sisään komennolla `az login`. Identiteetilläsi on oltava projektissa **Foundry User** -rooli, jotta voit luoda agenttiversion ja käyttää File Searchia. Varmista projektin käyttöoikeudet noudattamalla ohjeita kohdassa [Kurssin käyttöönotto](../../00-course-setup/README.md) . Määritä nämä komentotulkin muuttujat tai lisää ne seuraamattomaan `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Käyttöönoton on tuettava Responses- ja File Search -toimintoja. Sovellus lataa vain toimitetun `document.md`-tiedoston, odottaa indeksoinnin valmistumista ja tekee sitten kyselyn luomallaan versiolla. Se yrittää poistaa kyseisen version, vektoritallennuksen ja ladatun tiedoston `finally`-hakemistossa. Jos suoritus keskeytyy, tarkista, onko projektiin jäänyt ylimääräisiä resursseja.

## 📊 Yritystason RAG-mallit

### Asiakirjahallinnan mallit
- **Joukkolataus**: Suurten asiakirjakokoelmien tehokas käsittely
- **Inkrementaaliset päivitykset**: Asiakirjojen lisääminen ja muokkaaminen reaaliajassa
- **Versiohallinta**: Asiakirjojen versiointi ja muutosten seuranta
- **Metatietojen hallinta**: Monipuoliset asiakirjamääritteet ja luokittelu

### Haku- ja noutomallit
- **Yhdistelmähaku**: Semanttisen haun ja avainsanahaun yhdistäminen optimaalisten tulosten saamiseksi
- **Fasettihaku**: Moniulotteinen suodatus ja luokittelu
- **Relevanssin hienosäätö**: Mukautetut pisteytysalgoritmit toimialakohtaisiin tarpeisiin
- **Tulosten järjestäminen**: Edistynyt järjestäminen ja liiketoimintalogiikan integrointi

### Tietoturvamallit
- **Asiakirjakohtainen tietoturva**: Asiakirjakohtainen tarkkarajainen käyttöoikeuksien hallinta
- **Tietojen luokittelu**: Automaattinen arkaluonteisuusmerkintä ja suojaus
- **Tarkastusketjut**: Kaikkien RAG-toimintojen kattava lokikirjaus
- **Yksityisyyden suoja**: Henkilötietojen tunnistus- ja peittomahdollisuudet

## 🔒 Yritystason tietoturvaominaisuudet

### Todennus ja valtuutus
`AIProjectClient` käyttää Azure CLI -identiteettiäsi. Projektin roolimäärittelyt, eivät kehotteen ohjeet, määräävät, kuka voi luoda agentteja tai lukea ladattuja tiedostoja.

### Tietosuoja
- **Salaus**: Asiakirjojen ja hakuindeksien päästä päähän -salaus
- **Käyttöoikeuksien hallinta**: Microsoft Entra ID:n integrointi käyttäjä- ja ryhmäkäyttöoikeuksien hallintaan
- **Tietojen sijainti**: Maantieteellistä tietojen sijaintia koskevat vaatimustenmukaisuuden hallintakeinot
- **Varmuuskopiointi ja palautus**: Automaattiset varmuuskopiointi- ja palautumistoiminnot

## 📈 Suorituskyvyn optimointi

### Asynkronisen käsittelyn mallit
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Muistinhallinta
- **Tietojen käsittely virtoina**: Käsittele suuria asiakirjoja ilman muistiongelmia
- **Resurssien yhdistäminen**: Kalliiden resurssien tehokas uudelleenkäyttö
- **Roskienkeruu**: Optimoidut muistinvarausmallit
- **Yhteyksien hallinta**: Azure-palveluyhteyksien elinkaaren asianmukainen hallinta

### Välimuististrategiat
- **Kyselyvälimuisti**: Usein suoritettujen hakujen välimuistitus
- **Asiakirjavälimuisti**: Usein käytettyjen asiakirjojen välimuistitus muistissa
- **Indeksivälimuisti**: Optimoitu vektori-indeksin välimuistitus
- **Tulosvälimuisti**: Luotujen vastausten älykäs välimuistitus

## 📊 Yritystason käyttötapaukset

### Tietämyksen hallinta
- **Yrityksen wiki**: Älykäs haku yrityksen tietämyskannoista
- **Käytännöt ja menettelyt**: Automaattinen vaatimustenmukaisuus- ja menettelyohjeistus
- **Koulutusmateriaalit**: Älykäs oppimisen ja kehittymisen tuki
- **Tutkimustietokannat**: Tieteellisten ja tutkimusartikkelien analysointijärjestelmät

### Asiakastuki
- **Tuen tietämyskanta**: Automaattiset asiakaspalveluvastaukset
- **Tuotedokumentaatio**: Älykäs tuotetietojen haku
- **Vianmääritysoppaat**: Kontekstuaalinen ongelmanratkaisun tuki
- **UKK-järjestelmät**: Dynaaminen UKK:n luonti asiakirjakokoelmista

### Säädösten noudattaminen
- **Oikeudellisten asiakirjojen analysointi**: Sopimusten ja oikeudellisten asiakirjojen älykäs käsittely
- **Vaatimustenmukaisuuden valvonta**: Säädösten noudattamisen automaattinen tarkistus
- **Riskien arviointi**: Asiakirjoihin perustuva riskianalyysi ja raportointi
- **Tarkastusten tuki**: Älykäs asiakirjahaku tarkastuksia varten

## 🚀 Tuotantokäyttöönotto

### Valvonta ja havainnoitavuus
- **Application Insights**: Yksityiskohtainen telemetria ja suorituskyvyn valvonta
- **Mukautetut mittarit**: Liiketoimintakohtaisten KPI-mittareiden seuranta ja hälytykset
- **Hajautettu jäljitys**: Pyyntöjen päästä päähän -seuranta palveluiden välillä
- **Kuntokoontinäytöt**: Järjestelmän kunnon ja suorituskyvyn visualisointi reaaliajassa

### Skaalautuvuus ja luotettavuus
- **Automaattinen skaalaus**: Automaattinen skaalaus kuormituksen ja suorituskykymittareiden perusteella
- **Korkea käytettävyys**: Monialueinen käyttöönotto ja vikasietotoiminnot
- **Kuormitustestaus**: Suorituskyvyn validointi yritystason kuormituksella
- **Hätäpalautuminen**: Automaattiset varmuuskopiointi- ja palautusmenettelyt

Valmis rakentamaan yritystason RAG-järjestelmiä, jotka käsittelevät arkaluonteisia asiakirjoja suuressa mittakaavassa? Suunnitellaan älykkäitä yrityksen tietämysjärjestelmiä! 🏢📖✨

## Koodin toteutus

[Muistikirjaversio](./05-dotnet-agent-framework.ipynb) · [Tiedostopohjainen sovellus](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Esimerkin suorittaminen:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Tai käytä `dotnet run` suoraan:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Koodi havainnollistaa seuraavia asioita:

1. **Pakettien asennus**: Azure AI Agentsin vaadittujen NuGet-pakettien asentaminen
2. **Ympäristön määritys**: Microsoft Foundry -päätepisteen ja malliasetusten lataaminen
3. **Asiakirjan lataus**: Asiakirjan lataaminen RAG-käsittelyä varten
4. **Vektoritallennuksen luonti**: Vektoritallennuksen luonti semanttista hakua varten
5. **Agentin määritys**: Tekoälyagentin määritys tiedostohakutoiminnoilla
6. **Kyselyn suoritus**: Kyselyjen suorittaminen ladattua asiakirjaa vasten

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->