# Eksempel på Github MCP Server

## Beskrivelse

Dette var en demo laget for AI Agents Hackathon, arrangert gjennom Microsoft Reactor.

Verktøyene brukes til å anbefale hackathon-prosjekter basert på en brukers Github-repoer.
Dette gjøres ved å:

1. **Github-agent** - Bruker Github MCP Server til å hente repoer og informasjon om dem.
2. **Hackathon-agent** - Henter dataene fra Github-agenten og utarbeider kreative ideer til hackathon-prosjekter basert på prosjektene, språkene brukeren benytter og prosjektsporene for AI Agents Hackathon.
3. **Arrangementsagent** - Basert på hackathon-agentens forslag anbefaler arrangementsagenten relevante arrangementer fra AI Agent Hackathon-serien.
## Kjøre koden 

### Installere avhengigheter

Dette valgfrie Chainlit-grensesnittet bruker Chainlits innebygde MCP-integrasjon. Chainlit
2.12.0 krever for øyeblikket `mcp<2`, mens de andre MCP-eksemplene i kurset bruker
MCP SDK 2.3.0. Kjør denne demoen i sitt eget virtuelle miljø:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Miljøvariabler

Denne demoen bruker Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server og Azure AI Search.

Sørg for at du har angitt de riktige miljøvariablene for å bruke disse verktøyene:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Kjøre Chainlit-serveren

For å koble til MCP-serveren bruker denne demoen Chainlit som chatgrensesnitt. 

Kjør følgende kommando i terminalen for å starte serveren:

```bash
chainlit run app.py -w
```

Dette skal starte Chainlit-serveren på `localhost:8000` og fylle Azure AI Search-indeksen med innholdet i `event-descriptions.md`. 

## Koble til MCP-serveren

For å koble til Github MCP Server velger du «plugg»-ikonet under chatfeltet «Skriv meldingen din her..»:

![MCP-tilkobling](../../../../../translated_images/no/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Derfra kan du klikke på «Connect an MCP» for å legge til kommandoen som kobler til Github MCP Server:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Erstatt «[YOUR PERSONAL ACCESS TOKEN]» med ditt faktiske Personal Access Token. 

Etter tilkoblingen skal du se et (1) ved siden av pluggikonet som bekreftelse på at du er tilkoblet. Hvis ikke, kan du prøve å starte chainlit-serveren på nytt med `chainlit run app.py -w`.

## Bruke demoen 

For å starte agentarbeidsflyten som anbefaler hackathon-prosjekter, kan du skrive en melding som: 

«Anbefal hackathon-prosjekter for Github-brukeren koreyspace»

Ruteragenten analyserer forespørselen din og avgjør hvilken kombinasjon av agenter (GitHub, Hackathon og arrangementer) som passer best til å håndtere den. Agentene samarbeider for å gi omfattende anbefalinger basert på analyse av GitHub-repoer, idéutvikling for prosjekter og relevante teknologiar­rangementer.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->