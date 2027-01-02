# Eksempel på GitHub MCP-server

## Beskrivelse

Dette var en demo laget for AI Agents Hackathon, som ble arrangert av Microsoft Reactor.

Verktøyet brukes til å anbefale hackathon-prosjekter basert på brukerens GitHub-repoer.
Dette gjøres ved å:

1. **GitHub-agent** – Bruke GitHub MCP-serveren til å hente repoer og informasjon om dem.
2. **Hackathon-agent** – Hente data fra GitHub-agenten og komme opp med kreative hackathon-prosjektideer basert på prosjektene, språkene brukeren bruker, og prosjektsporene for AI Agents Hackathon.
3. **Arrangementsagent** – Basert på anbefalingen fra hackathon-agenten foreslår arrangementsagenten relevante arrangementer fra AI Agent Hackathon-serien.
## Kjøre koden 

### Installer avhengigheter

Dette valgfrie Chainlit-grensesnittet bruker Chainlits innebygde MCP-integrasjon. Chainlit
2.12.0 krever for øyeblikket `mcp<2`, mens de andre MCP-eksemplene i kurset bruker
MCP SDK 2.3.0. Hold denne demoen i sitt eget virtuelle miljø:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Miljøvariabler

Denne demoen bruker Microsoft Agent Framework, Azure OpenAI Service, GitHub MCP-serveren og Azure AI Search.

Sørg for at du har angitt de riktige miljøvariablene for å bruke disse verktøyene:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Kjøre Chainlit-serveren

For å koble til MCP-serveren bruker denne demoen Chainlit som et chatgrensesnitt. 

Kjør følgende kommando i terminalen for å starte serveren:

```bash
chainlit run app.py -w
```

Dette skal starte Chainlit-serveren på `localhost:8000` og samtidig fylle Azure AI Search-indeksen din med `event-descriptions.md` innholdet. 

## Koble til MCP-serveren

For å koble til GitHub MCP-serveren velger du «plugg»-ikonet under chatfeltet «Skriv meldingen din her..»:

![MCP-tilkobling](../../../../../translated_images/no/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Derfra kan du klikke på «Koble til en MCP» for å legge til kommandoen som kobler til GitHub MCP-serveren:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Erstatt «[YOUR PERSONAL ACCESS TOKEN]» med ditt faktiske personlige tilgangstoken. 

Etter tilkobling skal du se en (1) ved siden av pluggikonet som bekreftelse på at tilkoblingen er opprettet. Hvis ikke kan du prøve å starte Chainlit-serveren på nytt med `chainlit run app.py -w`.

## Bruke demoen 

For å starte agentarbeidsflyten for anbefaling av hackathon-prosjekter kan du skrive en melding som: 

«Anbefal hackathon-prosjekter for GitHub-brukeren koreyspace»

Ruteragenten analyserer forespørselen din og avgjør hvilken kombinasjon av agenter (GitHub, Hackathon og arrangementer) som er best egnet til å håndtere forespørselen din. Agentene samarbeider om å gi omfattende anbefalinger basert på analyse av GitHub-repoer, idéutvikling for prosjekter og relevante teknologiske arrangementer.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->