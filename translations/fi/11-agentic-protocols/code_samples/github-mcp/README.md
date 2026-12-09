# GitHub MCP -palvelimen esimerkki

## Kuvaus

Tämä demo luotiin Microsoft Reactorin järjestämässä AI Agents Hackathonissa.

Työkaluja käytetään hackathon-projektien suosittelemiseen käyttäjän GitHub-repositorioiden perusteella.
Tämä tapahtuu seuraavasti:

1. **GitHub-agentti** - Käyttää GitHub MCP -palvelinta repositorioiden ja niitä koskevien tietojen noutamiseen.
2. **Hackathon-agentti** - Saa tiedot GitHub-agentilta ja keksii luovia hackathon-projekti-ideoita käyttäjän projektien, käyttämien ohjelmointikielten ja AI Agents Hackathonin projektiraitojen perusteella.
3. **Tapahtuma-agentti** - Hackathon-agentin ehdotuksen perusteella tapahtuma-agentti suosittelee sopivia tapahtumia AI Agent Hackathon -sarjasta.
## Koodin suorittaminen 

### Riippuvuuksien asentaminen

Tämä valinnainen Chainlit-käyttöliittymä käyttää Chainlitin sisäänrakennettua MCP-integraatiota. Chainlit
2.12.0 edellyttää tällä hetkellä `mcp<2`, kun taas kurssin muut MCP-esimerkit käyttävät
MCP SDK 2.3.0:aa. Pidä tämä demo omassa virtuaaliympäristössään:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Ympäristömuuttujat

Tämä demo käyttää Microsoft Agent Frameworkia, Azure OpenAI Serviceä, GitHub MCP -palvelinta ja Azure AI Searchia.

Varmista, että olet määrittänyt oikeat ympäristömuuttujat näiden työkalujen käyttämistä varten:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit-palvelimen suorittaminen

MCP-palvelimeen yhdistämistä varten tämä demo käyttää Chainlitiä keskustelukäyttöliittymänä. 

Suorita palvelin käyttämällä päätelaitteessa seuraavaa komentoa:

```bash
chainlit run app.py -w
```

Tämän pitäisi käynnistää Chainlit-palvelin osoitteessa `localhost:8000` sekä täyttää Azure AI Search -indeksi sisällöllä `event-descriptions.md`. 

## Yhdistäminen MCP-palvelimeen

Yhdistä GitHub MCP -palvelimeen valitsemalla keskusteluruudun "Kirjoita viestisi tähän.." -tekstin alla oleva "liitin"-kuvake:

![MCP-yhteys](../../../../../translated_images/fi/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Voit sitten lisätä GitHub MCP -palvelimeen yhdistävän komennon napsauttamalla "Yhdistä MCP-palvelimeen":

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Korvaa "[YOUR PERSONAL ACCESS TOKEN]" omalla henkilökohtaisella käyttöoikeustunnuksellasi. 

Yhdistämisen jälkeen liitinkuvakkeen vieressä pitäisi näkyä (1), mikä vahvistaa yhteyden muodostumisen. Jos näin ei ole, kokeile käynnistää Chainlit-palvelin uudelleen komennolla `chainlit run app.py -w`.

## Demon käyttäminen 

Voit käynnistää hackathon-projektien suositteluun tarkoitetun agenttityönkulun kirjoittamalla esimerkiksi seuraavan viestin: 

"Suosittele hackathon-projekteja GitHub-käyttäjälle koreyspace"

Reititinagentti analysoi pyyntösi ja määrittää, mikä agenttien yhdistelmä (GitHub, Hackathon ja Tapahtumat) soveltuu parhaiten kyselyysi vastaamiseen. Agentit tekevät yhteistyötä tarjotakseen kattavia suosituksia GitHub-repositorioiden analyysin, projekti-ideoiden kehittelyn ja sopivien teknologiatapahtumien perusteella.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->