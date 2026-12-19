# Integratiehandleiding voor MCP-server

## Vereisten
- Node.js geïnstalleerd (versie 14 of hoger)
- npm-pakketbeheerder
- Python-omgeving met de vereiste afhankelijkheden

## Installatiestappen

1. **MCP-serverpakket installeren**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **MCP-server starten**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   De server zou moeten starten en een verbindings-URL moeten weergeven.

3. **Verbinding controleren**
   - Zoek naar het stekkerpictogram (🔌) in uw Chainlit-interface
   - Een getal (1) zou naast het stekkerpictogram moeten verschijnen om aan te geven dat de verbinding is geslaagd
   - De console zou het volgende moeten weergeven: "GitHub plugin setup completed successfully" (samen met aanvullende statusregels)

## Probleemoplossing

### Veelvoorkomende problemen

1. **Poortconflict**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Oplossing: wijzig de poort met:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Problemen met verificatie**
   - Controleer of de GitHub-inloggegevens correct zijn geconfigureerd
   - Controleer of het .env-bestand de vereiste tokens bevat
   - Controleer de toegang tot de GitHub-API

3. **Verbinding mislukt**
   - Controleer of de server op de verwachte poort actief is
   - Controleer de firewallinstellingen
   - Controleer of de Python-omgeving de vereiste pakketten bevat

## Verbinding controleren

Uw MCP-server is correct verbonden wanneer:
1. De console "GitHub plugin setup completed successfully" weergeeft
2. De verbindingslogboeken "✓ MCP Connection Status: Active" weergeven
3. GitHub-opdrachten werken in de chatinterface

## Omgevingsvariabelen

Vereist in uw .env-bestand:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Verbinding testen

Stuur dit testbericht in de chat:
```
Show me the repositories for username: [GitHub Username]
```
Een geslaagde reactie toont informatie over de repository.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->