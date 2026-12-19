# Exempel på Github MCP Server

## Beskrivning

Det här var en demo som skapades för AI Agents Hackathon, som anordnades via Microsoft Reactor.

Verktyget används för att rekommendera hackathonprojekt baserat på användarens Github-repon.
Detta görs på följande sätt:

1. **Github Agent** – Hämtar repon och information om dem med hjälp av Github MCP Server.
2. **Hackathon Agent** – Hämtar data från Github Agent och tar fram kreativa idéer till hackathonprojekt baserat på projekten, de språk användaren använder och projektspåren för AI Agents Hackathon.
3. **Events Agent** – Baserat på förslagen från hackathonagenten rekommenderar eventsagenten relevanta evenemang från AI Agent Hackathon-serien.
## Köra koden 

### Installera beroenden

Det här valfria Chainlit-gränssnittet använder Chainlits inbyggda MCP-integrering. Chainlit
2.12.0 kräver för närvarande `mcp<2`, medan de andra MCP-exemplen i kursen använder
MCP SDK 2.3.0. Kör den här demon i en egen virtuell miljö:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Miljövariabler

Den här demon använder Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server och Azure AI Search.

Se till att du har angett rätt miljövariabler för att använda de här verktygen:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Köra Chainlit-servern

För att ansluta till MCP-servern använder den här demon Chainlit som chattgränssnitt. 

Kör följande kommando i terminalen för att starta servern:

```bash
chainlit run app.py -w
```

Detta bör starta Chainlit-servern på `localhost:8000` och samtidigt fylla ditt Azure AI Search-index med `event-descriptions.md` innehållet. 

## Ansluta till MCP-servern

Anslut till Github MCP Server genom att välja ikonen med en ”kontakt” under chattrutan ”Skriv ditt meddelande här..”:

![MCP-anslutning](../../../../../translated_images/sv/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Därefter kan du klicka på ”Connect an MCP” för att lägga till kommandot som ansluter till Github MCP Server:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Ersätt ”[YOUR PERSONAL ACCESS TOKEN]” med din faktiska personliga åtkomsttoken. 

När du har anslutit bör du se en (1) bredvid kontaktikonen som bekräftelse på att anslutningen är upprättad. Om inte kan du försöka starta om chainlit-servern med `chainlit run app.py -w`.

## Använda demon 

För att starta agentarbetsflödet som rekommenderar hackathonprojekt kan du skriva ett meddelande som: 

”Rekommendera hackathonprojekt för Github-användaren koreyspace”

Router Agent analyserar din förfrågan och avgör vilken kombination av agenter (GitHub, Hackathon och Events) som passar bäst för att hantera din fråga. Agenterna samarbetar för att ge utförliga rekommendationer baserade på analys av GitHub-repon, idéutveckling kring projekt och relevanta teknikrelaterade evenemang.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->