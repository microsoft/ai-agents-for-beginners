# Exempel på Github MCP Server

## Beskrivning

Detta var en demo som skapades för AI Agents Hackathon, som arrangerades av Microsoft Reactor.

Verktygen används för att rekommendera hackathonprojekt baserade på en användares Github-lagringsplatser.
Detta görs genom att:

1. **Github-agent** - Använder Github MCP Server för att hämta lagringsplatser och information om dem.
2. **Hackathon-agent** - Hämtar data från Github-agenten och kommer på kreativa idéer för hackathonprojekt baserade på projekten, språken som användaren använder och projektspåren för AI Agents Hackathon.
3. **Evenemangsagent** - Baserat på hackathon-agentens förslag rekommenderar evenemangsagenten relevanta evenemang från AI Agent Hackathon-serien.
## Köra koden 

### Installera beroenden

Det här valfria Chainlit-gränssnittet använder Chainlits inbyggda MCP-integrering. Chainlit
2.12.0 kräver för närvarande `mcp<2`, medan kursens övriga MCP-exempel använder
MCP SDK 2.3.0. Kör den här demon i en egen virtuell miljö:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Miljövariabler

Den här demon använder Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server och Azure AI Search.

Se till att du har angett rätt miljövariabler för att använda dessa verktyg:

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

Detta bör starta Chainlit-servern på `localhost:8000` och även fylla ditt Azure AI Search-index med innehållet i `event-descriptions.md`. 

## Ansluta till MCP-servern

För att ansluta till Github MCP Server väljer du ikonen med kontakten under chattrutan "Skriv ditt meddelande här..":

![Anslut till MCP](../../../../../translated_images/sv/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Därifrån kan du klicka på "Connect an MCP" för att lägga till kommandot som ansluter till Github MCP Server:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Ersätt "[YOUR PERSONAL ACCESS TOKEN]" med din faktiska personliga åtkomsttoken. 

När du har anslutit bör du se en (1) bredvid kontaktikonen som bekräftelse på att anslutningen är aktiv. Om inte, försök att starta om Chainlit-servern med `chainlit run app.py -w`.

## Använda demon 

För att starta agenternas arbetsflöde för att rekommendera hackathonprojekt kan du skriva ett meddelande som: 

"Rekommendera hackathonprojekt för Github-användaren koreyspace"

Router-agenten analyserar din begäran och avgör vilken kombination av agenter (GitHub, Hackathon och Evenemang) som bäst kan hantera din fråga. Agenterna samarbetar för att ge omfattande rekommendationer baserade på analys av GitHub-lagringsplatser, projektidéer och relevanta teknikevenemang.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->