# Eksempel på Github MCP-server

## Beskrivelse

Dette var en demo, der blev oprettet til AI Agents Hackathon, som blev afholdt gennem Microsoft Reactor.

Værktøjerne bruges til at anbefale hackathonprojekter baseret på en brugers Github-repositorier.
Dette gøres ved at:

1. **Github-agent** - Bruger Github MCP-serveren til at hente repositorier og oplysninger om dem.
2. **Hackathon-agent** - Modtager data fra Github-agenten og finder på kreative idéer til hackathonprojekter baseret på projekterne, de sprog brugeren anvender, og projektsporene for AI Agents Hackathon.
3. **Event-agent** - Baseret på hackathon-agentens forslag anbefaler event-agenten relevante events fra AI Agent Hackathon-serien.
## Kørsel af koden 

### Installer afhængigheder

Denne valgfrie Chainlit-brugergrænseflade bruger Chainlits indbyggede MCP-integration. Chainlit
2.12.0 kræver i øjeblikket `mcp<2`, mens kursets øvrige MCP-eksempler bruger
MCP SDK 2.3.0. Kør denne demo i sit eget virtuelle miljø:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Miljøvariabler

Denne demo bruger Microsoft Agent Framework, Azure OpenAI Service, Github MCP-serveren og Azure AI Search.

Sørg for, at de korrekte miljøvariabler er angivet, så du kan bruge disse værktøjer:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Kørsel af Chainlit-serveren

For at oprette forbindelse til MCP-serveren bruger denne demo Chainlit som chatgrænseflade. 

Kør serveren med følgende kommando i din terminal:

```bash
chainlit run app.py -w
```

Dette bør starte din Chainlit-server på `localhost:8000` og samtidig udfylde dit Azure AI Search-indeks med indholdet fra `event-descriptions.md`. 

## Opret forbindelse til MCP-serveren

For at oprette forbindelse til Github MCP-serveren skal du vælge ikonet med "stikket" under chatfeltet "Skriv din besked her..":

![MCP Connect](../../../../../translated_images/da/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Derfra kan du klikke på "Connect an MCP" for at tilføje kommandoen, der opretter forbindelse til Github MCP-serveren:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Erstat "[YOUR PERSONAL ACCESS TOKEN]" med dit faktiske personlige adgangstoken. 

Når du har oprettet forbindelse, bør du se et (1) ved siden af stikikonet som bekræftelse på, at forbindelsen er oprettet. Hvis ikke, kan du prøve at genstarte Chainlit-serveren med `chainlit run app.py -w`.

## Brug af demoen 

For at starte agentarbejdsgangen, der anbefaler hackathonprojekter, kan du skrive en besked som: 

"Anbefal hackathonprojekter til Github-brugeren koreyspace"

Router-agenten analyserer din anmodning og afgør, hvilken kombination af agenter (GitHub, Hackathon og Events) der er bedst egnet til at håndtere din forespørgsel. Agenterne arbejder sammen om at give omfattende anbefalinger baseret på analyse af GitHub-repositorier, idéudvikling til projekter og relevante teknologibegivenheder.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->