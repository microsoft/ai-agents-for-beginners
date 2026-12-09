# 🤝 Yritystason moniagenttiset työnkulkujärjestelmät (.NET)

## 📋 Oppimistavoitteet

Tässä muistikirjassa näytetään, kuinka Microsoft Agent Frameworkin avulla rakennetaan kehittyneitä yritystason moniagenttijärjestelmiä .NETissä Microsoft Foundrya (Responses API) käyttäen. Opit orkestroimaan useita erikoistuneita agentteja, jotka työskentelevät yhdessä jäsenneltyjen työnkulkujen kautta ja hyödyntävät .NETin yrityskäyttöön suunniteltuja ominaisuuksia tuotantovalmiiden ratkaisujen luomiseksi.

**Rakennettavat yrityskäyttöön tarkoitetut moniagenttitoiminnot:**
- 👥 **Agenttien yhteistyö**: Tyyppiturvallinen agenttien koordinointi käännösaikaisella validoinnilla
- 🔄 **Työnkulun orkestrointi**: Työnkulun deklaratiivinen määrittely .NETin asynkronisia malleja käyttäen
- 🎭 **Roolien erikoistuminen**: Vahvasti tyypitetyt agenttipersoonallisuudet ja asiantuntemusalueet
- 🏢 **Yritysjärjestelmiin integrointi**: Tuotantovalmiit mallit valvonnalla ja virheenkäsittelyllä

## ⚙️ Edellytykset ja käyttöönotto

Tämän esimerkin agentit suoritetaan prosessin sisällä. Ne kutsuvat projektin Responses APIa mallin päättelyä varten; ne eivät ole Foundryyn rekisteröityjä agenttiversioita. Kiinnitetyt SDK-paketit merkitsevät jotkin Responses- ja työkalutyypit kokeellisiksi; esimerkeissä nämä diagnostiikat otetaan nimenomaisesti käyttöön.

**Kehitysympäristö:**
- .NET 10 SDK tai uudempi
- Visual Studio, jossa on .NET 10 -tuki, tai VS Code ja C#-laajennus
- Microsoft Foundry -projekti, jossa on Responses-yhteensopiva mallin käyttöönotto; kirjaudu sisään tunnuksella `az login`

**Vaaditut NuGet-paketit:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Ympäristön määritys** (komentotulkin muuttujat tai versionhallintaan lisäämätön `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Koodiesimerkki

Tämän oppitunnin täydellinen toimiva koodi on saatavilla oheisessa C#-tiedostossa: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Esimerkin suorittaminen:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Tai .NET CLI:tä käyttäen:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Mitä tämä esimerkki havainnollistaa

Tämä moniagenttinen työnkulkujärjestelmä luo hotellimatkojen suosituspalvelun, jossa on kaksi erikoistunutta agenttia:

1. **FrontDesk-agentti**: Matka-agentti, joka antaa suosituksia aktiviteeteista ja kohteista
2. **Concierge-agentti**: Tarkistaa suositukset varmistaakseen, että kokemukset ovat aitoja eivätkä turistirysiä

Agentit työskentelevät yhdessä työnkulussa, jossa:
- FrontDesk-agentti vastaanottaa alkuperäisen matkapyynnön
- Concierge-agentti tarkistaa ja viimeistelee suosituksen
- Työnkulku välittää vastaukset reaaliaikaisesti suoratoistona

## Keskeiset käsitteet

### Agenttien koordinointi
Esimerkissä havainnollistetaan tyyppiturvallista agenttien koordinointia Microsoft Agent Frameworkilla käännösaikaisen validoinnin avulla.

### Työnkulun orkestrointi
Käyttää työnkulun deklaratiivista määrittelyä .NETin asynkronisilla malleilla useiden agenttien yhdistämiseksi putkeksi.

### Vastausten suoratoisto
Toteuttaa agenttien vastausten reaaliaikaisen suoratoiston asynkronisilla lueteltavilla kokoelmilla ja tapahtumapohjaisella arkkitehtuurilla.

### Yritysjärjestelmiin integrointi
Esittelee tuotantovalmiita malleja, kuten:
- Ympäristömuuttujien määritys
- Suojattu tunnistetietojen hallinta
- Virheenkäsittely
- Asynkroninen tapahtumien käsittely

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->