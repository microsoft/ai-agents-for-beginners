# Eksempel på Github MCP-server

## Beskrivelse

Dette var en demo, der blev udviklet til AI Agents Hackathon, som blev afholdt hos Microsoft Reactor.

Værktøjerne bruges til at anbefale hackathonprojekter baseret på brugerens Github-repositories.
Det foregår sådan:

1. **Github-agent** - Bruger Github MCP-serveren til at hente repositories og oplysninger om dem.
2. **Hackathon-agent** - Bruger dataene fra Github-agenten til at finde på kreative idéer til hackathonprojekter baseret på projekterne, de sprog brugeren har anvendt, og projektsporene til AI Agents Hackathon.
3. **Events-agent** - Baseret på hackathon-agentens forslag anbefaler events-agenten relevante begivenheder fra AI Agent Hackathon-serien.
## Sådan kører du koden 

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

## Sådan kører du Chainlit-serveren

For at oprette forbindelse til MCP-serveren bruger denne demo Chainlit som chatgrænseflade. 

Kør følgende kommando i terminalen for at starte serveren:

```bash
chainlit run app.py -w
```

Dette skulle starte din Chainlit-server på `localhost:8000` og samtidig udfylde dit Azure AI Search-indeks med `event-descriptions.md` indholdet. 

## Opret forbindelse til MCP-serveren

Hvis du vil oprette forbindelse til Github MCP-serveren, skal du vælge ikonet med "stikket" under chatfeltet "Skriv din besked her..":

![MCP-forbindelse](../../../../../translated_images/da/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Derfra kan du klikke på "Connect an MCP" for at tilføje kommandoen til at oprette forbindelse til Github MCP-serveren:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Erstat "[YOUR PERSONAL ACCESS TOKEN]" med dit faktiske personlige adgangstoken. 

Når forbindelsen er oprettet, bør du se et (1) ved siden af stikikonet som bekræftelse på, at der er oprettet forbindelse. Hvis ikke, kan du prøve at genstarte Chainlit-serveren med `chainlit run app.py -w`.

## Brug af demoen 

Du kan starte agentarbejdsgangen, der anbefaler hackathonprojekter, ved at skrive en besked som: 

"Anbefal hackathonprojekter til Github-brugeren koreyspace"

Router-agenten analyserer din anmodning og afgør, hvilken kombination af agenter (GitHub, Hackathon og Events) der er bedst egnet til at håndtere din forespørgsel. Agenterne arbejder sammen om at give omfattende anbefalinger baseret på analyse af GitHub-repositories, idéudvikling til projekter og relevante teknologibegivenheder.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->