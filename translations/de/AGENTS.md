# AGENTS.md

## Projektübersicht

Dieses Repository enthält „AI Agents for Beginners“ – einen umfassenden Lernkurs, in dem alles vermittelt wird, was zum Erstellen von KI-Agenten benötigt wird. Der Kurs besteht aus 18 Lektionen (nummeriert von 00 bis 18) zu Grundlagen, Entwurfsmustern, Frameworks, Produktivbetrieb, lokalen/auf dem Gerät ausgeführten Agenten und der Sicherheit von KI-Agenten.

**Wichtige Technologien:**
- Python 3.12+
- Jupyter Notebooks für interaktives Lernen
- KI-Frameworks: Microsoft Agent Framework (MAF)
- Cloudplattform: Microsoft Foundry und Microsoft Foundry Agent Service

**Architektur:**
- Lektionenbasierte Struktur (Verzeichnisse 00–18)
- Jede Lektion enthält: README-Dokumentation, Codebeispiele (Jupyter Notebooks) und Bilder
- Mehrsprachige Unterstützung durch ein automatisiertes Übersetzungssystem
- Python-Notebooks in den Lektionen, die hauptsächlich das Microsoft Agent Framework für Cloud-Beispiele verwenden, mit Ausnahmen für bestimmte Anbieter und lokale Laufzeitumgebungen

## Einrichtungsbefehle

### Voraussetzungen
- Python 3.12 oder höher
- Azure-Abonnement (für Microsoft Foundry)
- Azure CLI installiert und authentifiziert (`az login`)

### Ersteinrichtung

1. **Repository klonen oder forken:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Virtuelle Python-Umgebung erstellen und aktivieren:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Abhängigkeiten installieren:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Umgebungsvariablen einrichten:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Erforderliche Umgebungsvariablen

Für **Microsoft Foundry** (erforderlich):
- `AZURE_AI_PROJECT_ENDPOINT` – Microsoft Foundry-Projektendpunkt
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` – Modellbereitstellungsname (z. B. gpt-5-mini)

Für die **optionale Suchintegration in Lektion 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` – Foundry IQ (Azure AI Search)-Dienstendpunkt
- `AZURE_SEARCH_API_KEY` – Abfrageschlüssel für einen vorhandenen Index. Das Python-Notebook in Lektion 05 verwendet Daten im Arbeitsspeicher.

Authentifizierung: Führen Sie `az login` aus, bevor Sie die Notebooks starten (verwendet `AzureCliCredential`).

## Entwicklungsworkflow

### Jupyter Notebooks ausführen

Jede Lektion enthält mehrere Jupyter Notebooks für unterschiedliche Frameworks:

1. **Jupyter starten:**
   ```bash
   jupyter notebook
   ```

2. **Zu einem Lektionsverzeichnis wechseln** (z. B. `01-intro-to-ai-agents/code_samples/`)

3. **Notebooks öffnen und ausführen:**
   - `*-python-agent-framework.ipynb` – Mit Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` – Mit Microsoft Agent Framework (.NET)

### Arbeiten mit Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Erfordert ein Azure-Abonnement
- Verwendet `FoundryChatClient` für die Responses API des Projekts; `as_agent()` erstellt einen prozessinternen Agenten, keine Portalressource.
- Produktionsbereit mit integrierter Beobachtbarkeit
- Dateimuster: `*-python-agent-framework.ipynb`

## Testanweisungen

Dies ist ein Bildungsrepository mit Beispielcode statt Produktionscode mit automatisierten Tests. So können Sie Ihre Einrichtung und Änderungen überprüfen:

### Manuelle Tests

1. **Python-Umgebung testen:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Ausführung der Notebooks testen:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Umgebungsvariablen überprüfen:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Einzelne Notebooks ausführen

Öffnen Sie Notebooks in Jupyter und führen Sie die Zellen der Reihe nach aus. Jedes Notebook ist eigenständig und enthält:
- Importanweisungen
- Laden der Konfiguration
- Beispielimplementierungen von Agenten
- Erwartete Ausgaben in Markdown-Zellen

### Smoke-Tests für bereitgestellte Agenten

Für Lektionen, in denen ein Agent als gehosteter Microsoft Foundry-Agent bereitgestellt wird (01, 04, 05, 16), enthält das Repository Smoke-Testkataloge unter `tests/`, die vom Workflow `.github/workflows/smoke-test.yml` über die Aktion [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) ausgeführt werden. Diese dienen als einfache Prüfung nach der Bereitstellung (ist der Agent erreichbar und hält er sich an grundlegende Prompt-Erwartungen?) und ergänzen die Evaluierungspipeline in den Lektionen 10 und 16. Eine Zuordnung von Katalogen zu Lektionen und Agenten finden Sie unter [tests/README.md](./tests/README.md). Lektion 17 wird lokal mit Foundry Local ausgeführt und verfügt über keinen gehosteten Endpunkt. Daher wird sie durch direktes Ausführen des Notebooks überprüft.

## Codestil

### Python-Konventionen

- **Python-Version**: 3.12+
- **Codestil**: Halten Sie sich an die üblichen Python-PEP-8-Konventionen
- **Notebooks**: Verwenden Sie klare Markdown-Zellen, um Konzepte zu erläutern
- **Importe**: Gruppieren Sie Importe aus der Standardbibliothek, von Drittanbietern und lokale Importe

### Konventionen für Jupyter Notebooks

- Fügen Sie vor Codezellen beschreibende Markdown-Zellen ein
- Fügen Sie zur Referenz Beispielausgaben in Notebooks ein
- Verwenden Sie aussagekräftige Variablennamen, die zu den Konzepten der Lektion passen
- Halten Sie die Ausführungsreihenfolge der Notebooks linear (Zelle 1 → 2 → 3...)

### Dateiorganisation

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Build und Bereitstellung

### Dokumentation erstellen

Dieses Repository verwendet Markdown für die Dokumentation:
- README.md-Dateien in jedem Lektionsordner
- Hauptdatei README.md im Stammverzeichnis des Repositorys
- Automatisiertes Übersetzungssystem über GitHub Actions

### CI/CD-Pipeline

Befindet sich unter `.github/workflows/`:

1. **co-op-translator.yml** – Automatische Übersetzung in über 50 Sprachen
2. **welcome-issue.yml** – Begrüßt neue Ersteller von Issues
3. **welcome-pr.yml** – Begrüßt neue Mitwirkende an Pull Requests

### Bereitstellung

Dies ist ein Bildungsrepository – es gibt keinen Bereitstellungsprozess. Nutzer:
1. Forken oder klonen das Repository
2. Führen Notebooks lokal oder in GitHub Codespaces aus
3. Lernen, indem sie Beispiele ändern und damit experimentieren

## Richtlinien für Pull Requests

### Vor dem Einreichen

1. **Testen Sie Ihre Änderungen:**
   - Führen Sie die betroffenen Notebooks vollständig aus
   - Vergewissern Sie sich, dass alle Zellen fehlerfrei ausgeführt werden
   - Prüfen Sie, ob die Ausgaben angemessen sind

2. **Dokumentationsaktualisierungen:**
   - Aktualisieren Sie README.md, wenn Sie neue Konzepte hinzufügen
   - Fügen Sie bei komplexem Code Kommentare in Notebooks hinzu
   - Stellen Sie sicher, dass Markdown-Zellen den Zweck erläutern

3. **Dateiänderungen:**
   - Vermeiden Sie das Einchecken von `.env`-Dateien (verwenden Sie `.env.example`)
   - Checken Sie keine Verzeichnisse `venv/` oder `__pycache__/` ein
   - Behalten Sie Notebook-Ausgaben bei, wenn sie Konzepte veranschaulichen
   - Entfernen Sie temporäre Dateien und Sicherungskopien von Notebooks (`*-backup.ipynb`)

### PR-Titelformat

Verwenden Sie aussagekräftige Titel:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Erforderliche Prüfungen

- Notebooks sollten fehlerfrei ausgeführt werden
- README-Dateien sollten klar und korrekt sein
- Befolgen Sie die vorhandenen Codemuster im Repository
- Achten Sie auf Konsistenz mit den anderen Lektionen

## Zusätzliche Hinweise

### Häufige Fallstricke

1. **Abweichende Python-Version:**
   - Stellen Sie sicher, dass Python 3.12+ verwendet wird
   - Einige Pakete funktionieren möglicherweise nicht mit älteren Versionen
   - Verwenden Sie `python3 -m venv`, um die Python-Version explizit anzugeben

2. **Umgebungsvariablen:**
   - Erstellen Sie immer `.env` aus `.env.example`
   - Checken Sie die Datei `.env` nicht ein (sie ist in `.gitignore` aufgeführt)
   - Melden Sie sich mit `az login` für die kennwortlose Entra ID-Authentifizierung an

3. **Paketkonflikte:**
   - Verwenden Sie eine neue virtuelle Umgebung
   - Installieren Sie Pakete aus `requirements.txt` statt einzelner Pakete
   - Für einige Notebooks sind möglicherweise zusätzliche Pakete erforderlich, die in den Markdown-Zellen erwähnt werden

4. **Azure-Dienste:**
   - Azure AI-Dienste erfordern ein aktives Abonnement
   - Einige Funktionen sind regionsspezifisch
   - Stellen Sie sicher, dass Ihre Azure OpenAI-Modellbereitstellung die Responses API unterstützt

### Lernpfad

Empfohlene Reihenfolge für die Lektionen:
1. **00-course-setup** – Beginnen Sie hier mit der Einrichtung der Umgebung
2. **01-intro-to-ai-agents** – Grundlagen von KI-Agenten verstehen
3. **02-explore-agentic-frameworks** – Verschiedene Frameworks kennenlernen
4. **03-agentic-design-patterns** – Zentrale Entwurfsmuster
5. Fahren Sie der Reihe nach mit den nummerierten Lektionen fort

### Framework auswählen

Wählen Sie Framework und Laufzeitumgebung entsprechend Ihren Zielen:
- **Die meisten Python-Cloud-Beispiele**: Microsoft Agent Framework (MAF) mit `FoundryChatClient`; `as_agent()` erstellt einen prozessinternen Agenten.
- **Ausnahmen**: Einige Beispiele rufen Azure OpenAI direkt auf, und Lektion 17 verwendet Foundry Local. In der README der jeweiligen Lektion finden Sie die Voraussetzungen.
- **Serverseitige Prompt-Agenten** erfordern einen expliziten Aufruf zum Erstellen einer Agent-Version. Das Hosten von Framework-Code ist ein separater Bereitstellungsschritt; siehe Lektionen 02 und 16.

### Hilfe erhalten

- Treten Sie dem [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord) bei
- Lesen Sie die README-Dateien der Lektionen, um spezifische Hinweise zu erhalten
- Sehen Sie sich die Hauptdatei [README.md](./README.md) an, um einen Kursüberblick zu erhalten
- Lesen Sie [Course Setup](./00-course-setup/README.md) für ausführliche Einrichtungsanweisungen

### Mitwirken

Dies ist ein offenes Bildungsprojekt. Beiträge sind willkommen:
- Codebeispiele verbessern
- Tippfehler oder Fehler beheben
- Erläuternde Kommentare hinzufügen
- Neue Themen für Lektionen vorschlagen
- In weitere Sprachen übersetzen

Aktuelle Bedarfe finden Sie unter [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues).

## Projektspezifischer Kontext

### Mehrsprachige Unterstützung

Dieses Repository verwendet ein automatisiertes Übersetzungssystem:
- Unterstützung für über 50 Sprachen
- Übersetzungen in Verzeichnissen unter `/translations/<lang-code>/`
- Der GitHub Actions-Workflow verarbeitet Übersetzungsaktualisierungen
- Quelldateien liegen im Stammverzeichnis des Repositorys auf Englisch vor

### Lektionsstruktur

Jede Lektion folgt einem einheitlichen Muster:
1. Video-Miniaturbild mit Link
2. Schriftlicher Lektionsinhalt (README.md)
3. Codebeispiele für mehrere Frameworks
4. Lernziele und Voraussetzungen
5. Verlinkte zusätzliche Lernressourcen

### Benennung von Codebeispielen

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` – Lektion 1, MAF Python
- `14-sequential.ipynb` – Lektion 14, fortgeschrittene MAF-Muster
- `16-python-agent-framework.ipynb` – Lektion 16, produktionsreifer Kundensupport-Agent
- `17-local-agent-foundry-local.ipynb` – Lektion 17, lokaler Agent mit Foundry Local + Qwen

### Besondere Verzeichnisse

- `translated_images/` – Lokalisierte Bilder für Übersetzungen
- `images/` – Originalbilder für englische Inhalte
- `.devcontainer/` – Konfiguration des VS Code-Entwicklungscontainers
- `.github/` – GitHub Actions-Workflows und Vorlagen

### Abhängigkeiten

Wichtige Pakete aus `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` – Microsoft Agent Framework und Integrationen des Kurses
- `azure-ai-projects` – Microsoft Foundry-Projekte und Agent-Versionen
- `azure-identity` – Azure-Authentifizierung (AzureCliCredential)
- `azure-search-documents` – Azure AI Search-Integration
- `mcp[cli]` – Unterstützung für das Model Context Protocol

Optionale Remote-A2A-Clients verwenden `agent-framework-a2a` und `a2a-sdk`, die separat in `11-agentic-protocols/code_samples/requirements-a2a.txt` festgelegt sind.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->