# 🤝 Yrityskäyttöön tarkoitetut moniagenttiset työnkulkujärjestelmät (.NET)

## 📋 Oppimistavoitteet

Tässä muistikirjassa näytetään, miten Microsoft Agent Frameworkin avulla rakennetaan kehittyneitä yritystason moniagenttijärjestelmiä .NETissä ja käytetään Microsoft Foundry (Responses APIa). Opit orkestroimaan useita erikoistuneita agentteja, jotka työskentelevät yhdessä jäsenneltyjen työnkulkujen avulla, ja hyödyntämään .NETin yrityskäyttöön tarkoitettuja ominaisuuksia tuotantovalmiiden ratkaisujen luomisessa.

**Tässä rakennettavat yrityskäyttöön tarkoitetut moniagenttitoiminnot:**
- 👥 **Agenttien yhteistyö**: Tyyppiturvallinen agenttien koordinointi käännösaikaisella validoinnilla
- 🔄 **Työnkulun orkestrointi**: Työnkulun deklaratiivinen määritys .NETin asynkronisilla malleilla
- 🎭 **Roolien erikoistuminen**: Vahvasti tyypitetyt agenttipersoonallisuudet ja osaamisalueet
- 🏢 **Yritysjärjestelmiin integrointi**: Tuotantovalmiit mallit, joissa on valvonta ja virheenkäsittely

## ⚙️ Edellytykset ja käyttöönotto

Tämän esimerkin agentit toimivat prosessin sisällä. Ne kutsuvat projektin Responses APIa mallin päättelyä varten; niitä ei ole rekisteröity Foundryn agenttiversioiksi. Lukitut SDK-paketit merkitsevät osan Responses- ja työkalutyypeistä kokeellisiksi; esimerkeissä nämä diagnostiikat otetaan nimenomaisesti käyttöön.

**Kehitysympäristö:**
- .NET 10 SDK tai uudempi
- Visual Studio, jossa on .NET 10 -tuki, tai VS Code, jossa on C# #-laajennus
- Microsoft Foundry -projekti, jossa on Responses-yhteensopiva mallin käyttöönotto; kirjaudu sisään käyttäen `az login`

**Vaaditut NuGet-paketit:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Ympäristöasetukset** (shell-muuttujilla tai versionhallintaan lisäämättömällä `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Koodiesimerkki

Tämän oppitunnin täydellinen toimiva koodi on saatavilla mukana toimitetussa C# #-tiedostossa: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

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

Tässä moniagenttisessa työnkulkujärjestelmässä luodaan hotellimatkojen suosituspalvelu, jossa on kaksi erikoistunutta agenttia:

1. **FrontDesk-agentti**: Matka-agentti, joka antaa suosituksia aktiviteeteista ja kohteista
2. **Concierge-agentti**: Arvioi suositukset ja varmistaa, että kokemukset ovat aitoja eivätkä turistirysämäisiä

Agentit työskentelevät yhdessä työnkulussa, jossa:
- FrontDesk-agentti vastaanottaa alkuperäisen matkapyynnön
- Concierge-agentti arvioi suosituksen ja viimeistelee sen
- Työnkulku välittää vastaukset reaaliaikaisesti

## Keskeiset käsitteet

### Agenttien koordinointi
Esimerkissä havainnollistetaan tyyppiturvallista agenttien koordinointia Microsoft Agent Frameworkin avulla ja käännösaikaisella validoinnilla.

### Työnkulun orkestrointi
Useita agentteja yhdistetään käsittelyputkeksi deklaratiivisen työnkulun määrityksen ja .NETin asynkronisten mallien avulla.

### Vastausten suoratoisto
Agenttien vastaukset välitetään reaaliaikaisesti asynkronisten lueteltavien kokoelmien ja tapahtumapohjaisen arkkitehtuurin avulla.

### Yritysjärjestelmiin integrointi
Esimerkissä esitellään tuotantovalmiita käytäntöjä, kuten:
- Ympäristömuuttujien määritys
- Suojattu tunnistetietojen hallinta
- Virheenkäsittely
- Asynkroninen tapahtumien käsittely

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->