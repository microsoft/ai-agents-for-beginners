# Vejledning til integration af MCP-server

## Forudsætninger
- Node.js installeret (version 14 eller nyere)
- npm-pakkehåndtering
- Python-miljø med nødvendige afhængigheder

## Opsætningstrin

1. **Installer MCP-serverpakken**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Start MCP-serveren**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Serveren bør starte og vise en forbindelses-URL.

3. **Bekræft forbindelsen**
   - Se efter stikikonet (🔌) i din Chainlit-grænseflade
   - Et tal (1) bør vises ved siden af stikikonet for at angive, at forbindelsen er oprettet
   - Konsollen bør vise: "GitHub plugin setup completed successfully" (sammen med yderligere statuslinjer)

## Fejlfinding

### Almindelige problemer

1. **Portkonflikt**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Løsning: Skift porten ved hjælp af:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Problemer med godkendelse**
   - Sørg for, at GitHub-legitimationsoplysningerne er konfigureret korrekt
   - Kontrollér, at .env-filen indeholder de nødvendige tokens
   - Kontrollér adgangen til GitHub API

3. **Forbindelsen mislykkedes**
   - Bekræft, at serveren kører på den forventede port
   - Kontrollér firewallindstillingerne
   - Bekræft, at Python-miljøet har de nødvendige pakker

## Bekræftelse af forbindelse

Din MCP-server er korrekt forbundet, når:
1. Konsollen viser "GitHub plugin setup completed successfully"
2. Forbindelsesloggene viser "✓ MCP Connection Status: Active"
3. GitHub-kommandoer fungerer i chatgrænsefladen

## Miljøvariabler

Påkrævet i din .env-fil:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Test af forbindelse

Send denne testbesked i chatten:
```
Show me the repositories for username: [GitHub Username]
```
Et vellykket svar viser oplysninger om lageret.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->