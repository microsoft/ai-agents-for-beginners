# GitHub-MCP-Server-Beispiel

## Beschreibung

Dies war eine Demo, die für den AI Agents Hackathon entwickelt wurde, der vom Microsoft Reactor veranstaltet wurde.

Die Tools werden verwendet, um Hackathon-Projekte basierend auf den Github-Repositories eines Benutzers zu empfehlen.
Dies geschieht folgendermaßen:

1. **GitHub-Agent** - Verwendet den GitHub-MCP-Server, um Repositories und Informationen zu diesen Repositories abzurufen.
2. **Hackathon-Agent** - Verwendet die Daten des GitHub-Agenten, um kreative Hackathon-Projektideen zu entwickeln, die auf den Projekten, den vom Benutzer verwendeten Sprachen und den Projektbereichen des AI Agents Hackathon basieren.
3. **Events-Agent** - Basierend auf dem Vorschlag des Hackathon-Agenten empfiehlt der Events-Agent relevante Veranstaltungen aus der AI Agent Hackathon-Reihe.
## Code ausführen 

### Abhängigkeiten installieren

Diese optionale Chainlit-Benutzeroberfläche verwendet die integrierte MCP-Integration von Chainlit. Chainlit
2.12.0 erfordert derzeit `mcp<2`, während die anderen MCP-Beispiele des Kurses
das MCP-SDK 2.3.0 verwenden. Führen Sie diese Demo in einer eigenen virtuellen Umgebung aus:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Umgebungsvariablen

Diese Demo verwendet Microsoft Agent Framework, Azure OpenAI Service, den GitHub-MCP-Server und Azure AI Search.

Stellen Sie sicher, dass die richtigen Umgebungsvariablen für die Verwendung dieser Tools festgelegt sind:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit-Server ausführen

Um eine Verbindung zum MCP-Server herzustellen, verwendet diese Demo Chainlit als Chat-Oberfläche. 

Führen Sie zum Starten des Servers den folgenden Befehl in Ihrem Terminal aus:

```bash
chainlit run app.py -w
```

Dadurch sollte Ihr Chainlit-Server unter `localhost:8000` gestartet und Ihr Azure-AI-Search-Index mit dem Inhalt von `event-descriptions.md` gefüllt werden. 

## Verbindung zum MCP-Server herstellen

Um eine Verbindung zum GitHub-MCP-Server herzustellen, wählen Sie das „Stecker“-Symbol unter dem Chatfeld „Geben Sie hier Ihre Nachricht ein..“:

![MCP-Verbindung](../../../../../translated_images/de/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Dort können Sie auf „MCP verbinden“ klicken, um den Befehl zum Herstellen einer Verbindung zum GitHub-MCP-Server hinzuzufügen:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Ersetzen Sie „[YOUR PERSONAL ACCESS TOKEN]“ durch Ihr tatsächliches Personal Access Token. 

Nach dem Verbinden sollte neben dem Stecker-Symbol eine (1) angezeigt werden, um zu bestätigen, dass die Verbindung hergestellt ist. Falls nicht, versuchen Sie, den Chainlit-Server mit `chainlit run app.py -w` neu zu starten.

## Demo verwenden 

Um den Agenten-Workflow zum Empfehlen von Hackathon-Projekten zu starten, können Sie eine Nachricht wie diese eingeben: 

„Empfiehl Hackathon-Projekte für den Github-Benutzer koreyspace“

Der Router-Agent analysiert Ihre Anfrage und ermittelt, welche Kombination von Agenten (GitHub, Hackathon und Events) sich am besten für die Bearbeitung Ihrer Anfrage eignet. Die Agenten arbeiten zusammen, um umfassende Empfehlungen auf der Grundlage der Analyse von GitHub-Repositories, der Ideenfindung für Projekte und relevanter Technologieveranstaltungen zu geben.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->