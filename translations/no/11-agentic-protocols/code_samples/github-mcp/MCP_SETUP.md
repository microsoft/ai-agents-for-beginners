# Veiledning for integrering av MCP-server

## Forutsetninger
- Node.js installert (versjon 14 eller nyere)
- npm-pakkehåndterer
- Python-miljø med nødvendige avhengigheter

## Konfigureringstrinn

1. **Installer MCP-serverpakken**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Start MCP-serveren**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Serveren skal starte og vise en tilkoblingsadresse.

3. **Bekreft tilkoblingen**
   - Se etter plug-ikonet (🔌) i Chainlit-grensesnittet ditt
   - Et tall (1) skal vises ved siden av plug-ikonet for å angi at tilkoblingen er opprettet
   - Konsollen skal vise: "GitHub plugin setup completed successfully" (sammen med flere statuslinjer)

## Feilsøking

### Vanlige problemer

1. **Portkonflikt**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Løsning: Endre porten ved å bruke:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Problemer med autentisering**
   - Kontroller at GitHub-legitimasjonen er riktig konfigurert
   - Kontroller at .env-filen inneholder nødvendige tilgangstokener
   - Bekreft tilgang til GitHub API

3. **Tilkobling mislyktes**
   - Bekreft at serveren kjører på forventet port
   - Kontroller brannmurinnstillingene
   - Kontroller at Python-miljøet har de nødvendige pakkene

## Bekreftelse av tilkobling

MCP-serveren er riktig tilkoblet når:
1. Konsollen viser "GitHub plugin setup completed successfully"
2. Tilkoblingsloggene viser "✓ MCP Connection Status: Active"
3. GitHub-kommandoer fungerer i chatgrensesnittet

## Miljøvariabler

Kreves i .env-filen din:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Teste tilkoblingen

Send denne testmeldingen i chatten:
```
Show me the repositories for username: [GitHub Username]
```
Et vellykket svar viser informasjon om repositoriet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->