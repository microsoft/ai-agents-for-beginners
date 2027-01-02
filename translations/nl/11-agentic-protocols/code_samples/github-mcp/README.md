# Voorbeeld van een Github MCP Server

## Beschrijving

Dit is een demo die is gemaakt voor de AI Agents Hackathon, georganiseerd via Microsoft Reactor.

De tools worden gebruikt om hackathonprojecten aan te bevelen op basis van de Github-repositories van een gebruiker.
Dit gebeurt als volgt:

1. **Github-agent** - Gebruikt de Github MCP Server om repositories en informatie over die repositories op te halen.
2. **Hackathon-agent** - Gebruikt de gegevens van de Github-agent om creatieve ideeën voor hackathonprojecten te bedenken op basis van de projecten, de door de gebruiker gebruikte programmeertalen en de projectthema's van de AI Agents Hackathon.
3. **Evenementenagent** - Op basis van de suggesties van de hackathon-agent beveelt de evenementenagent relevante evenementen uit de AI Agent Hackathon-reeks aan.
## De code uitvoeren 

### Afhankelijkheden installeren

Deze optionele Chainlit UI gebruikt de ingebouwde MCP-integratie van Chainlit. Chainlit
2.12.0 vereist momenteel `mcp<2`, terwijl de andere MCP-voorbeelden van de cursus gebruikmaken van
MCP SDK 2.3.0. Houd deze demo in een eigen virtuele omgeving:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Omgevingsvariabelen

Deze demo gebruikt Microsoft Agent Framework, Azure OpenAI Service, de Github MCP Server en Azure AI Search.

Zorg ervoor dat de juiste omgevingsvariabelen zijn ingesteld om deze tools te gebruiken:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## De Chainlit-server uitvoeren

Om verbinding te maken met de MCP-server, gebruikt deze demo Chainlit als chatinterface. 

Voer de volgende opdracht uit in je terminal om de server te starten:

```bash
chainlit run app.py -w
```

Hiermee start je de Chainlit-server op `localhost:8000` en wordt ook je Azure AI Search-index gevuld met de `event-descriptions.md` inhoud. 

## Verbinding maken met de MCP-server

Selecteer het pictogram met de stekker onder het chatvak 'Typ hier je bericht...' om verbinding te maken met de Github MCP Server:

![MCP-verbinding](../../../../../translated_images/nl/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Van daaruit kun je op 'Een MCP verbinden' klikken om de opdracht toe te voegen waarmee je verbinding maakt met de Github MCP Server:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Vervang "[YOUR PERSONAL ACCESS TOKEN]" door je eigen Personal Access Token. 

Na het verbinden zou je een (1) naast het stekkerpictogram moeten zien om te bevestigen dat de verbinding actief is. Zo niet, probeer dan de Chainlit-server opnieuw te starten met `chainlit run app.py -w`.

## De demo gebruiken 

Om de agentworkflow voor het aanbevelen van hackathonprojecten te starten, kun je een bericht typen zoals: 

"Beveel hackathonprojecten aan voor de Github-gebruiker koreyspace"

De routeragent analyseert je verzoek en bepaalt welke combinatie van agents (GitHub, Hackathon en Evenementen) het meest geschikt is om je vraag te behandelen. De agents werken samen om uitgebreide aanbevelingen te geven op basis van analyses van GitHub-repositories, het bedenken van projectideeën en relevante tech-evenementen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->