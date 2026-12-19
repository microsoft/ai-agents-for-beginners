# MCP serverio integravimo vadovas

## Būtinosios sąlygos
- Įdiegtas Node.js (14 arba naujesnė versija)
- npm paketų tvarkyklė
- Python aplinka su reikiamomis priklausomybėmis

## Sąrankos veiksmai

1. **Įdiekite MCP serverio paketą**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Paleiskite MCP serverį**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Serveris turėtų pasileisti ir parodyti prisijungimo URL.

3. **Patikrinkite ryšį**
   - Ieškokite kištuko piktogramos (🔌) savo Chainlit sąsajoje
   - Skaičius (1) turėtų būti rodomas šalia kištuko piktogramos ir nurodyti, kad prisijungta sėkmingai
   - Konsolėje turėtų būti rodoma: „GitHub įskiepio sąranka sėkmingai užbaigta“ (kartu su papildomomis būsenos eilutėmis)

## Trikčių šalinimas

### Dažniausios problemos

1. **Prievadų konfliktas**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Sprendimas: pakeiskite prievadą naudodami:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Autentifikavimo problemos**
   - Įsitikinkite, kad GitHub prisijungimo duomenys tinkamai sukonfigūruoti
   - Patikrinkite, ar .env faile yra reikiami prieigos raktai
   - Patikrinkite GitHub API prieigą

3. **Nepavyko prisijungti**
   - Patvirtinkite, kad serveris veikia numatytame prievade
   - Patikrinkite užkardos nustatymus
   - Patikrinkite, ar Python aplinkoje yra reikiami paketai

## Ryšio patikrinimas

MCP serveris prijungtas tinkamai, kai:
1. Konsolėje rodoma „GitHub įskiepio sąranka sėkmingai užbaigta“
2. Ryšio žurnaluose rodoma „✓ MCP ryšio būsena: aktyvus“
3. GitHub komandos veikia pokalbio sąsajoje

## Aplinkos kintamieji

Reikalingi jūsų .env faile:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Ryšio testavimas

Išsiųskite šią bandomąją žinutę pokalbyje:
```
Show me the repositories for username: [GitHub Username]
```
Sėkmingo atsakymo pavyzdyje bus pateikta saugyklos informacija.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->