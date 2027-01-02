# GitHub MCP -palvelimen esimerkki

## Kuvaus

Tämä demo luotiin Microsoft Reactorin järjestämässä AI Agents Hackathonissa.

Työkalua käytetään hackathon-projektien suosittelemiseen käyttäjän GitHub-repositorioiden perusteella.
Tämä tehdään seuraavasti:

1. **GitHub-agentti** - Käyttää GitHub MCP -palvelinta repositorioiden ja niitä koskevien tietojen hakemiseen.
2. **Hackathon-agentti** - Hyödyntää GitHub-agentin tietoja ja kehittää luovia hackathon-projekti-ideoita käyttäjän projektien, käyttämien ohjelmointikielten ja AI Agents Hackathonin projektiteemojen perusteella.
3. **Tapahtuma-agentti** - Hackathon-agentin ehdotuksen perusteella tapahtuma-agentti suosittelee sopivia tapahtumia AI Agent Hackathon -sarjasta.
## Koodin suorittaminen 

### Asenna riippuvuudet

Tässä valinnaisessa Chainlit-käyttöliittymässä käytetään Chainlitin sisäänrakennettua MCP-integraatiota. Chainlit
2.12.0 edellyttää tällä hetkellä `mcp<2`, kun taas kurssin muissa MCP-esimerkeissä käytetään
MCP SDK 2.3.0:aa. Pidä tämä demo omassa virtuaaliympäristössään:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Ympäristömuuttujat

Tässä demossa käytetään Microsoft Agent Frameworkia, Azure OpenAI Serviceä, GitHub MCP -palvelinta ja Azure AI Searchia.

Varmista, että tarvittavat ympäristömuuttujat on asetettu näiden työkalujen käyttöä varten:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit-palvelimen käynnistäminen

MCP-palvelimeen yhdistämiseen tässä demossa käytetään Chainlitiä keskustelukäyttöliittymänä. 

Käynnistä palvelin suorittamalla terminaalissa seuraava komento:

```bash
chainlit run app.py -w
```

Tämän pitäisi käynnistää Chainlit-palvelimesi osoitteessa `localhost:8000` ja lisäksi täyttää Azure AI Search -indeksisi seuraavalla `event-descriptions.md` sisällöllä. 

## Yhdistäminen MCP-palvelimeen

Yhdistä GitHub MCP -palvelimeen valitsemalla chat-ruudun ”Type your message here..” -kentän alapuolella oleva ”plug”-kuvake:

![MCP-yhteys](../../../../../translated_images/fi/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Sieltä voit lisätä GitHub MCP -palvelimeen yhdistävän komennon napsauttamalla ”Connect an MCP”:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Korvaa ”[YOUR PERSONAL ACCESS TOKEN]” omalla Personal Access Tokenillasi. 

Yhdistämisen jälkeen sinun pitäisi nähdä (1) pistokekuvakkeen vieressä vahvistuksena siitä, että yhteys on muodostettu. Ellei näin ole, kokeile käynnistää Chainlit-palvelin uudelleen komennolla `chainlit run app.py -w`.

## Demon käyttäminen 

Voit käynnistää hackathon-projekteja suosittelevan agenttityönkulun kirjoittamalla esimerkiksi: 

”Suosittele hackathon-projekteja GitHub-käyttäjälle koreyspace”

Reititinagentti analysoi pyyntösi ja määrittää, mikä agenttien yhdistelmä (GitHub, Hackathon ja Events) soveltuu parhaiten kyselyysi vastaamiseen. Agentit työskentelevät yhdessä ja tarjoavat kattavia suosituksia GitHub-repositorioiden analyysin, projekti-ideoiden kehittelyn ja asiaankuuluvien teknologiatapahtumien perusteella.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->