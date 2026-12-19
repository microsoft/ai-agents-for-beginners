# Integrationsguide för MCP-server

## Förutsättningar
- Node.js installerat (version 14 eller senare)
- pakethanteraren npm
- Python-miljö med nödvändiga beroenden

## Installationssteg

1. **Installera MCP-serverpaketet**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Starta MCP-servern**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Servern bör starta och visa en anslutningsadress.

3. **Verifiera anslutningen**
   - Leta efter kontaktikonen (🔌) i ditt Chainlit-gränssnitt
   - En siffra (1) bör visas bredvid kontaktikonen för att ange att anslutningen lyckades
   - Konsolen bör visa: "GitHub plugin setup completed successfully" (tillsammans med ytterligare statusrader)

## Felsökning

### Vanliga problem

1. **Portkonflikt**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Lösning: Ändra porten med:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Autentiseringsproblem**
   - Kontrollera att GitHub-autentiseringsuppgifterna är korrekt konfigurerade
   - Kontrollera att filen .env innehåller de nödvändiga tokenen
   - Verifiera åtkomsten till GitHub API

3. **Anslutningen misslyckades**
   - Bekräfta att servern körs på den förväntade porten
   - Kontrollera brandväggsinställningarna
   - Kontrollera att Python-miljön innehåller de nödvändiga paketen

## Verifiera anslutningen

MCP-servern är korrekt ansluten när:
1. Konsolen visar "GitHub plugin setup completed successfully"
2. Anslutningsloggarna visar "✓ MCP Connection Status: Active"
3. GitHub-kommandon fungerar i chattgränssnittet

## Miljövariabler

Krävs i filen .env:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Testa anslutningen

Skicka det här testmeddelandet i chatten:
```
Show me the repositories for username: [GitHub Username]
```
Ett lyckat svar visar information om databasen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->