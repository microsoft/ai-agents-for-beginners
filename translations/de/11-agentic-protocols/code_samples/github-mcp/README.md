# Beispiel für einen GitHub-MCP-Server

## Beschreibung

Dies war eine Demo, die für den AI Agents Hackathon entwickelt wurde, der vom Microsoft Reactor veranstaltet wurde.

Das Tool wird verwendet, um Hackathon-Projekte auf Grundlage der GitHub-Repositories eines Benutzers zu empfehlen.
Dies geschieht durch:

1. **GitHub-Agent** – Verwendet den GitHub-MCP-Server, um Repositories und Informationen zu diesen Repositories abzurufen.
2. **Hackathon-Agent** – Verarbeitet die Daten des GitHub-Agenten und entwickelt kreative Ideen für Hackathon-Projekte, basierend auf den Projekten, den vom Benutzer verwendeten Sprachen und den Themenbereichen des AI Agents Hackathons.
3. **Events-Agent** – Basierend auf dem Vorschlag des Hackathon-Agenten empfiehlt der Events-Agent passende Veranstaltungen aus der AI Agent Hackathon-Reihe.
## Code ausführen 

### Abhängigkeiten installieren

Diese optionale Chainlit-Benutzeroberfläche verwendet die integrierte MCP-Integration von Chainlit. Chainlit
2.12.0 erfordert derzeit `mcp<2`, während in den anderen MCP-Beispielen des Kurses
MCP SDK 2.3.0 verwendet wird. Verwende für diese Demo eine eigene virtuelle Umgebung:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Umgebungsvariablen

Diese Demo verwendet Microsoft Agent Framework, Azure OpenAI Service, den GitHub-MCP-Server und Azure AI Search.

Stelle sicher, dass die erforderlichen Umgebungsvariablen für die Verwendung dieser Tools festgelegt sind:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit-Server ausführen

Um eine Verbindung zum MCP-Server herzustellen, verwendet diese Demo Chainlit als Chat-Oberfläche. 

Führe den folgenden Befehl in deinem Terminal aus, um den Server zu starten:

```bash
chainlit run app.py -w
```

Dadurch sollte dein Chainlit-Server gestartet werden auf `localhost:8000` und außerdem dein Azure AI Search-Index mit dem `event-descriptions.md` Inhalt befüllt werden. 

## Verbindung zum MCP-Server herstellen

Um eine Verbindung zum GitHub-MCP-Server herzustellen, wähle das „Stecker“-Symbol unter dem Chatfeld „Nachricht eingeben …“ aus:

![MCP verbinden](../../../../../translated_images/de/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Anschließend kannst du auf „MCP verbinden“ klicken, um den Befehl zum Herstellen einer Verbindung zum GitHub-MCP-Server hinzuzufügen:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Ersetze „[YOUR PERSONAL ACCESS TOKEN]“ durch dein persönliches Zugriffstoken. 

Nach dem Herstellen der Verbindung solltest du neben dem Stecker-Symbol ein (1) sehen, das die Verbindung bestätigt. Falls nicht, versuche, den Chainlit-Server mit `chainlit run app.py -w`.

## Demo verwenden 

Um den Agenten-Workflow zum Empfehlen von Hackathon-Projekten zu starten, kannst du eine Nachricht wie diese eingeben: 

„Empfiehl Hackathon-Projekte für den GitHub-Benutzer koreyspace“

Der Router-Agent analysiert deine Anfrage und bestimmt, welche Kombination von Agenten (GitHub, Hackathon und Events) sich am besten für deine Anfrage eignet. Die Agenten arbeiten zusammen, um umfassende Empfehlungen zu geben, die auf der Analyse von GitHub-Repositories, der Ideenfindung für Projekte und relevanten Tech-Veranstaltungen basieren.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->