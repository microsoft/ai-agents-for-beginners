# MCP-palvelimen integrointiopas

## Vaatimukset
- Node.js asennettuna (versio 14 tai uudempi)
- npm-paketinhallinta
- Python-ympäristö tarvittavine riippuvuuksineen

## Asennusvaiheet

1. **Asenna MCP-palvelinpaketti**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Käynnistä MCP-palvelin**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Palvelimen pitäisi käynnistyä ja näyttää yhteyden URL-osoite.

3. **Varmista yhteys**
   - Etsi liitinkuvake (🔌) Chainlit-käyttöliittymästäsi
   - Numero (1) pitäisi näkyä liitinkuvakkeen vieressä onnistuneen yhteyden merkiksi
   - Konsolissa pitäisi näkyä: "GitHub plugin setup completed successfully" (sekä muita tilarivejä)

## Vianmääritys

### Yleiset ongelmat

1. **Porttiristiriita**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Ratkaisu: Vaihda portti komennolla:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Todennusongelmat**
   - Varmista, että GitHub-tunnistetiedot on määritetty oikein
   - Tarkista, että .env-tiedosto sisältää tarvittavat tunnukset
   - Varmista GitHub API:n käyttöoikeus

3. **Yhteys epäonnistui**
   - Varmista, että palvelin toimii odotetussa portissa
   - Tarkista palomuurin asetukset
   - Varmista, että Python-ympäristössä on tarvittavat paketit

## Yhteyden vahvistaminen

MCP-palvelimesi yhteys toimii oikein, kun:
1. Konsolissa näkyy "GitHub plugin setup completed successfully"
2. Yhteyslokeissa näkyy "✓ MCP Connection Status: Active"
3. GitHub-komennot toimivat chat-käyttöliittymässä

## Ympäristömuuttujat

Vaaditaan .env-tiedostossa:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Yhteyden testaaminen

Lähetä tämä testiviesti chatissa:
```
Show me the repositories for username: [GitHub Username]
```
Onnistunut vastaus näyttää arkiston tiedot.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->