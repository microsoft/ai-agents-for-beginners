# Voorbeeld van een GitHub MCP-server

## Beschrijving

Dit was een demo die is gemaakt voor de AI Agents Hackathon, georganiseerd door de Microsoft Reactor.

De tools worden gebruikt om hackathonprojecten aan te bevelen op basis van de GitHub-repositories van een gebruiker.
Dit gebeurt als volgt:

1. **GitHub-agent** - Gebruikt de GitHub MCP-server om repositories en informatie over die repositories op te halen.
2. **Hackathonagent** - Gebruikt de gegevens van de GitHub-agent om creatieve ideeën voor hackathonprojecten te bedenken op basis van de projecten, de gebruikte programmeertalen en de projecttracks voor de AI Agents Hackathon.
3. **Evenementenagent** - Op basis van de suggestie van de hackathonagent beveelt de evenementenagent relevante evenementen uit de AI Agent Hackathon-serie aan.
## De code uitvoeren 

### Afhankelijkheden installeren

Deze optionele Chainlit-gebruikersinterface gebruikt de ingebouwde MCP-integratie van Chainlit. Chainlit
2.12.0 vereist momenteel `mcp<2`, terwijl de andere MCP-voorbeelden van de cursus MCP SDK 2.3.0 gebruiken. Houd deze demo in een eigen virtuele omgeving:


```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Omgevingsvariabelen

Deze demo gebruikt Microsoft Agent Framework, Azure OpenAI Service, de GitHub MCP-server en Azure AI Search.

Zorg ervoor dat de juiste omgevingsvariabelen zijn ingesteld om deze tools te gebruiken:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## De Chainlit-server uitvoeren

Om verbinding te maken met de MCP-server, gebruikt deze demo Chainlit als chatinterface. 

Gebruik de volgende opdracht in je terminal om de server uit te voeren:

```bash
chainlit run app.py -w
```

Hiermee start je de Chainlit-server op `localhost:8000` en wordt de Azure AI Search-index gevuld met de inhoud van `event-descriptions.md`. 

## Verbinding maken met de MCP-server

Selecteer het 'stekkerpictogram' onder het chatvak 'Typ hier je bericht...' om verbinding te maken met de GitHub MCP-server:

![MCP-verbinding](../../../../../translated_images/nl/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Klik vervolgens op 'Een MCP verbinden' om de opdracht toe te voegen waarmee je verbinding maakt met de GitHub MCP-server:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Vervang '[YOUR PERSONAL ACCESS TOKEN]' door je daadwerkelijke persoonlijke toegangstoken. 

Na het verbinden zie je een (1) naast het stekkerpictogram ter bevestiging dat de verbinding tot stand is gebracht. Zo niet, probeer dan de Chainlit-server opnieuw te starten met `chainlit run app.py -w`.

## De demo gebruiken 

Om de agentworkflow voor het aanbevelen van hackathonprojecten te starten, kun je een bericht typen zoals: 

"Beveel hackathonprojecten aan voor de GitHub-gebruiker koreyspace"

De routeragent analyseert je verzoek en bepaalt welke combinatie van agents (GitHub, Hackathon en Evenementen) het meest geschikt is om je vraag af te handelen. De agents werken samen om uitgebreide aanbevelingen te doen op basis van analyses van GitHub-repositories, het bedenken van projectideeën en relevante technologie-evenementen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->