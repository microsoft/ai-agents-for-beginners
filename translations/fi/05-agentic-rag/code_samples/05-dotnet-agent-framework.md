# 🔍 Yritystason RAG Microsoft Foundrylla (.NET)

## 📋 Oppimistavoitteet

Käytä Microsoft Agent Frameworkia ja versioitua Microsoft Foundry -agenttia vastataksesi matkavakuutusta koskevaan kysymykseen toimitetun `document.md` perusteella.

- Lataa asiakirja ja odota, kunnes sen indeksointi vektoritietovarastoon on valmis.
- Anna agentille kyseiseen tietovarastoon rajattu File Search -työkalu.
- Pyydä vastausta, jossa on lähdeviitteet. Kokeile aiheeseen liittymätöntä kysymystä ja katso, noudattaako agentti ohjettaan kieltäytyä vastaamasta.
- Poista ladattu tiedosto, tietovarasto ja agentin versio harjoituksen jälkeen.

## 🎯 Yritystason RAG-arkkitehtuuri

### Yritysympäristön keskeiset osat
- **Microsoft Foundry**: Hallittu yritystason tekoälyalusta, jossa on tietoturva- ja vaatimustenmukaisuusominaisuudet
- **Versioidut agentit**: Foundry-agentin deklaratiivinen määritys liittää File Searchin tämän suorituksen vektoritietovarastoon
- **Vektoritietovaraston hallinta**: Yritystason asiakirjojen indeksointi ja haku
- **Identiteetin integrointi**: Microsoft Entra ID -todennus ja roolipohjainen käyttöoikeuksien hallinta

### .NET-ympäristön edut
- **Tyyppiturvallisuus**: RAG-toimintojen ja tietorakenteiden tarkistus käännösaikana
- **Asynkroninen suorituskyky**: Asiakirjojen käsittely ja hakutoiminnot eivät estä muuta suoritusta
- **Muistinhallinta**: Resurssien tehokas käyttö suurissa asiakirjakokoelmissa
- **Integrointimallit**: Azure-palveluiden natiivi integrointi riippuvuusinjektion avulla

## 🏗️ Tekninen arkkitehtuuri

### Yritystason RAG-putki
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### .NET-ympäristön keskeiset osat
- **Azure.AI.Projects**: Luo versioitu agentti ja hanki projektikohtaiset tiedosto-, vektoritietovarasto- ja Responses-asiakasohjelmat.
- **Azure.Identity**: Käytä `AzureCliCredential`-komentoa `az login`-komennon jälkeen.
- **Microsoft Agent Framework**: Sovita versioon sidottu Responses-asiakasohjelma `AIAgent`-muotoon ja esitä kysymys `AgentSession`-muodossa.

## 🔧 Yritysominaisuudet ja niiden edut

Tietoturvaa, skaalautuvuutta ja käyttöönottoa käsittelevissä osioissa kuvataan huomioon otettavia asioita tämän esimerkin laajentamisessa, ei demon toteuttamia hallintakeinoja.

### Tietoturva ja vaatimustenmukaisuus
- **Microsoft Entra ID -integrointi**: Yritystason identiteetinhallinta ja todennus
- **Roolipohjaiset käyttöoikeudet**: Tarkasti rajatut käyttöoikeudet asiakirjoihin ja toimintoihin
- **Tietosuoja**: Arkaluonteisten asiakirjojen salaus levossa ja siirron aikana
- **Tarkastusloki**: Kattava toimintojen seuranta vaatimustenmukaisuutta varten

### Suorituskyky ja skaalautuvuus
- **Yhteyksien allas**: Azure-palveluyhteyksien tehokas hallinta
- **Asynkroninen käsittely**: Toiminnot eivät estä muuta suoritusta suuren läpimenon tilanteissa
- **Välimuististrategiat**: Usein käytettyjen asiakirjojen älykäs välimuistitus
- **Kuormantasaus**: Hajautettu käsittely laajamittaisissa käyttöönotoissa

### Hallinta ja valvonta
- **Kuntotarkistukset**: RAG-järjestelmän osien sisäänrakennettu valvonta
- **Suorituskykymittarit**: Yksityiskohtainen analytiikka haun laadusta ja vasteajoista
- **Virheenkäsittely**: Kattava poikkeusten hallinta uudelleenyrityskäytäntöineen
- **Määritysten hallinta**: Ympäristökohtaiset asetukset ja niiden tarkistus

## ⚙️ Edellytykset ja käyttöönotto

Suorita komento kohteesta `05-agentic-rag/code_samples`, jotta `document.md` ratkeaa oikein. Käytä muistikirjassa C#-ydintä (.NET Interactive). Kiinnitetyt SDK-paketit merkitsevät jotkin Responses- ja työkalutyypit kokeellisiksi; esimerkeissä nämä diagnostiikat otetaan käyttöön erikseen.

**Kehitysympäristö:**
- .NET 10 SDK tai uudempi
- Visual Studio, jossa on .NET 10 -tuki, tai VS Code ja C#-laajennus
- Azure-tilaus, jolla on Microsoft Foundry -käyttöoikeus

**Vaaditut NuGet-paketit:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Ympäristö ja käyttöoikeudet:** Kirjaudu sisään käyttäen `az login`-tunnistetietoja. Identiteetilläsi on oltava projektissa **Foundry User** -rooli, jotta voit luoda agentin version ja käyttää File Searchia. Vahvista projektin käyttöoikeus noudattamalla [Kurssin käyttöönotto-ohjeita](../../00-course-setup/README.md). Aseta nämä komentotulkin muuttujat tai lisää ne versionhallintaan jättämättömään `.env`-tiedostoon:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Käyttöönoton on tuettava Responses- ja File Search -toimintoja. Sovellus lataa vain toimitetun `document.md`-tiedoston, odottaa indeksoinnin valmistumista ja tekee sitten kyselyn luomallaan versiolla. Se yrittää poistaa kyseisen version, vektoritietovaraston ja ladatun tiedoston kohdassa `finally`. Jos suoritus keskeytyy, tarkista projektista jäljelle jääneet resurssit.

## 📊 Yritystason RAG-mallit

### Asiakirjojen hallintamallit
- **Joukkolataus**: Suurten asiakirjakokoelmien tehokas käsittely
- **Inkrementaaliset päivitykset**: Asiakirjojen lisääminen ja muokkaaminen reaaliajassa
- **Versiohallinta**: Asiakirjojen versiointi ja muutosten seuranta
- **Metatietojen hallinta**: Monipuoliset asiakirjamääritteet ja taksonomia

### Haku- ja noutomallit
- **Yhdistelmähaku**: Semanttisen haun ja avainsanahaun yhdistäminen parhaiden tulosten saamiseksi
- **Fasettihaku**: Moniulotteinen suodatus ja luokittelu
- **Relevanssin säätö**: Mukautetut pisteytysalgoritmit toimialakohtaisiin tarpeisiin
- **Tulosten järjestäminen**: Edistynyt järjestäminen liiketoimintalogiikkaa hyödyntäen

### Tietoturvamallit
- **Asiakirjakohtainen tietoturva**: Tarkasti rajattu käyttöoikeuksien hallinta asiakirjakohtaisesti
- **Tietojen luokittelu**: Arkaluonteisuuden automaattinen merkitseminen ja tietojen suojaus
- **Tarkastusketjut**: Kaikkien RAG-toimintojen kattava lokikirjaus
- **Yksityisyyden suoja**: Henkilötietojen tunnistus ja peittäminen

## 🔒 Yritystason tietoturvaominaisuudet

### Todennus ja valtuutus
`AIProjectClient` käyttää Azure CLI -identiteettiäsi. Projektin roolimäärittelyt, eivät kehotteen ohjeet, määräävät, kuka voi luoda agentteja tai lukea ladattuja tiedostoja.

### Tietosuoja
- **Salaus**: Asiakirjojen ja hakuindeksien päästä päähän -salaus
- **Käyttöoikeuksien hallinta**: Microsoft Entra ID -integrointi käyttäjien ja ryhmien käyttöoikeuksia varten
- **Tietojen sijainti**: Maantieteellisen tietojen sijainnin hallinta vaatimustenmukaisuuden varmistamiseksi
- **Varmuuskopiointi ja palautus**: Automaattiset varmuuskopiointi- ja palautustoiminnot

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
- **Virtauskäsittely**: Suurten asiakirjojen käsittely ilman muistiongelmia
- **Resurssien allas**: Kalliiden resurssien tehokas uudelleenkäyttö
- **Roskienkeruu**: Optimoidut muistinvarausmallit
- **Yhteyksien hallinta**: Azure-palveluyhteyksien elinkaaren asianmukainen hallinta

### Välimuististrategiat
- **Kyselyvälimuisti**: Usein suoritettujen hakujen välimuistitus
- **Asiakirjavälimuisti**: Usein käytettyjen asiakirjojen välimuistitus muistiin
- **Indeksivälimuisti**: Vektori-indeksin välimuistin optimointi
- **Tulosvälimuisti**: Luotujen vastausten älykäs välimuistitus

## 📊 Yritystason käyttötapaukset

### Tiedonhallinta
- **Yrityswiki**: Älykäs haku yrityksen tietämyskannoista
- **Käytännöt ja menettelytavat**: Automaattinen vaatimustenmukaisuus- ja menettelyohjeistus
- **Koulutusmateriaalit**: Älykäs tuki oppimiseen ja osaamisen kehittämiseen
- **Tutkimustietokannat**: Tieteellisten ja tutkimusjulkaisujen analysointijärjestelmät

### Asiakastuki
- **Tuen tietämyskanta**: Automaattiset asiakaspalveluvastaukset
- **Tuotedokumentaatio**: Älykäs tuotetietojen haku
- **Vianmääritysoppaat**: Tilannekohtainen apu ongelmien ratkaisemiseen
- **UKK-järjestelmät**: Dynaamisten usein kysyttyjen kysymysten luominen asiakirjakokoelmista

### Sääntelyn noudattaminen
- **Oikeudellisten asiakirjojen analyysi**: Sopimusten ja oikeudellisten asiakirjojen älykäs analysointi
- **Vaatimustenmukaisuuden valvonta**: Sääntelyvaatimusten automaattinen tarkistaminen
- **Riskien arviointi**: Asiakirjoihin perustuva riskianalyysi ja raportointi
- **Tarkastusten tuki**: Älykäs asiakirjahaku tarkastuksia varten

## 🚀 Tuotantokäyttöönotto

### Valvonta ja havainnoitavuus
- **Application Insights**: Yksityiskohtainen telemetria ja suorituskyvyn valvonta
- **Mukautetut mittarit**: Liiketoimintakohtaisten KPI-mittareiden seuranta ja hälytykset
- **Hajautettu jäljitys**: Pyyntöjen päästä päähän -seuranta palveluiden välillä
- **Kuntokoontinäytöt**: Järjestelmän kunnon ja suorituskyvyn reaaliaikainen visualisointi

### Skaalautuvuus ja luotettavuus
- **Automaattinen skaalautuminen**: Automaattinen skaalaus kuormituksen ja suorituskykymittareiden perusteella
- **Korkea käytettävyys**: Monialuekäyttöönotto ja vikasietoisuus
- **Kuormitustestaus**: Suorituskyvyn varmennus yritystason kuormitusolosuhteissa
- **Hätäpalautus**: Automaattiset varmuuskopiointi- ja palautusmenettelyt

Oletko valmis rakentamaan yritystason RAG-järjestelmiä, jotka pystyvät käsittelemään arkaluonteisia asiakirjoja laajassa mittakaavassa? Suunnitellaan älykkäitä tietojärjestelmiä yrityksille! 🏢📖✨

## Koodin toteutus

[Muistikirjaversio](./05-dotnet-agent-framework.ipynb) · [Tiedostopohjainen sovellus](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Esimerkin suorittaminen:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Tai käytä suoraan komentoa `dotnet run`:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Koodi havainnollistaa seuraavia vaiheita:

1. **Pakettien asennus**: Azure AI Agents -sovelluksen tarvitsemien NuGet-pakettien asennus
2. **Ympäristön määritys**: Microsoft Foundry -päätepisteen ja malliasetusten lataaminen
3. **Asiakirjan lataus**: Asiakirjan lataaminen RAG-käsittelyä varten
4. **Vektoritietovaraston luominen**: Vektoritietovaraston luominen semanttista hakua varten
5. **Agentin määritys**: Tekoälyagentin määrittäminen tiedostohakutoiminnoilla
6. **Kyselyn suorittaminen**: Kyselyjen suorittaminen ladattua asiakirjaa vasten

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->