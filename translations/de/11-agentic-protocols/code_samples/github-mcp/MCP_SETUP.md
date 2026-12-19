# Integrationsleitfaden für MCP-Server

## Voraussetzungen
- Node.js installiert (Version 14 oder höher)
- npm-Paketmanager
- Python-Umgebung mit den erforderlichen Abhängigkeiten

## Einrichtungsschritte

1. **MCP-Serverpaket installieren**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **MCP-Server starten**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Der Server sollte starten und eine Verbindungs-URL anzeigen.

3. **Verbindung überprüfen**
   - Achte auf das Steckersymbol (🔌) in deiner Chainlit-Oberfläche
   - Eine Zahl (1) sollte neben dem Steckersymbol erscheinen und eine erfolgreiche Verbindung anzeigen
   - Die Konsole sollte Folgendes anzeigen: "GitHub plugin setup completed successfully" (sowie zusätzliche Statusmeldungen)

## Fehlerbehebung

### Häufige Probleme

1. **Portkonflikt**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Lösung: Ändere den Port mit folgendem Befehl:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Authentifizierungsprobleme**
   - Stelle sicher, dass die GitHub-Anmeldedaten korrekt konfiguriert sind
   - Prüfe, ob die erforderlichen Tokens in der Datei .env enthalten sind
   - Überprüfe den Zugriff auf die GitHub-API

3. **Verbindung fehlgeschlagen**
   - Vergewissere dich, dass der Server auf dem erwarteten Port läuft
   - Überprüfe die Firewall-Einstellungen
   - Stelle sicher, dass die Python-Umgebung die erforderlichen Pakete enthält

## Verbindung überprüfen

Dein MCP-Server ist korrekt verbunden, wenn:
1. Die Konsole zeigt "GitHub plugin setup completed successfully" an
2. Die Verbindungsprotokolle zeigen "✓ MCP Connection Status: Active" an
3. GitHub-Befehle in der Chat-Oberfläche funktionieren

## Umgebungsvariablen

In deiner .env-Datei erforderlich:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Verbindung testen

Sende diese Testnachricht im Chat:
```
Show me the repositories for username: [GitHub Username]
```
Eine erfolgreiche Antwort zeigt Informationen zum Repository an.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->