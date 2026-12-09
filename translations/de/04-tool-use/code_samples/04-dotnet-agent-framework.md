# 🛠️ Erweiterte Tool-Nutzung mit Microsoft Foundry (Responses API) (.NET)

## 📋 Lernziele

Dieses Notebook demonstriert unternehmensgerechte Muster für die Tool-Integration mit dem Microsoft Agent Framework in .NET und Microsoft Foundry (Responses API). Sie lernen, anspruchsvolle Agents mit mehreren spezialisierten Tools zu erstellen und dabei die starke Typisierung von C# sowie die Enterprise-Funktionen von .NET zu nutzen.

### Erweiterte Tool-Funktionen, die Sie meistern werden

- 🔧 **Multi-Tool-Architektur**: Agents mit mehreren spezialisierten Funktionen erstellen
- 🎯 **Typsichere Tool-Ausführung**: Die Validierung zur Kompilierzeit von C# nutzen
- 📊 **Enterprise-Tool-Muster**: Produktionsreifes Tool-Design und Fehlerbehandlung
- 🔗 **Tool-Komposition**: Tools für komplexe Geschäftsabläufe kombinieren

## 🎯 Vorteile der .NET-Tool-Architektur

### Enterprise-Tool-Funktionen

- **Validierung zur Kompilierzeit**: Starke Typisierung stellt die Korrektheit von Tool-Parametern sicher
- **Dependency Injection**: Integration des IoC-Containers für die Tool-Verwaltung
- **Async/Await-Muster**: Nicht blockierende Tool-Ausführung mit ordnungsgemäßer Ressourcenverwaltung
- **Strukturiertes Logging**: Integrierte Logging-Integration zur Überwachung der Tool-Ausführung

### Produktionsreife Muster

- **Ausnahmebehandlung**: Umfassende Fehlerverwaltung mit typisierten Ausnahmen
- **Ressourcenverwaltung**: Ordnungsgemäße Freigabemuster und Speicherverwaltung
- **Leistungsüberwachung**: Integrierte Metriken und Leistungsindikatoren
- **Konfigurationsverwaltung**: Typsichere Konfiguration mit Validierung

## 🔧 Technische Architektur

### Zentrale .NET-Tool-Komponenten

- **Microsoft.Extensions.AI**: Einheitliche Abstraktionsebene für Tools
- **Microsoft.Agents.AI**: Orchestrierung von Tools auf Enterprise-Niveau
- **Microsoft Foundry (Responses API)**: Hochleistungs-API-Client mit Verbindungspooling

### Tool-Ausführungspipeline

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Tool-Kategorien und -Muster

### 1. **Datenverarbeitungstools**

- **Eingabevalidierung**: Starke Typisierung mit Datenannotationen
- **Transformationsvorgänge**: Typsichere Datenkonvertierung und -formatierung
- **Geschäftslogik**: Domänenspezifische Berechnungs- und Analysetools
- **Ausgabeformatierung**: Erzeugung strukturierter Antworten

### 2. **Integrationstools** 

- **API-Konnektoren**: Integration von RESTful-Diensten mit HttpClient
- **Datenbanktools**: Entity-Framework-Integration für den Datenzugriff
- **Dateivorgänge**: Sichere Dateisystemvorgänge mit Validierung
- **Externe Dienste**: Integrationsmuster für Dienste von Drittanbietern

### 3. **Dienstprogrammtools**

- **Textverarbeitung**: Dienstprogramme zur Zeichenfolgenmanipulation und -formatierung
- **Datums-/Uhrzeitvorgänge**: Kulturabhängige Datums-/Uhrzeitberechnungen
- **Mathematische Tools**: Präzisionsberechnungen und statistische Vorgänge
- **Validierungstools**: Validierung von Geschäftsregeln und Datenüberprüfung

Bereit, in .NET Agents auf Enterprise-Niveau mit leistungsstarken, typsicheren Tool-Funktionen zu erstellen? Entwickeln wir einige professionelle Lösungen! 🏢⚡

## 🚀 Erste Schritte

Die Agents in diesem Beispiel werden prozessintern ausgeführt. Für die Modellinferenz rufen sie die Responses API des Projekts auf; sie sind keine registrierten Agent-Versionen in Foundry. Die angehefteten SDK-Pakete kennzeichnen einige Responses- und Tool-Typen als experimentell; in den Beispielen wird diesen Diagnosen ausdrücklich zugestimmt.

### Voraussetzungen

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) oder höher
- Ein [Azure-Abonnement](https://azure.microsoft.com/free/) mit einem Microsoft Foundry-Projekt und einer Responses-fähigen Model-Bereitstellung
- Die [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — anmelden mit `az login`

### Erforderliche Umgebungsvariablen

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### Beispielcode

Um das Codebeispiel auszuführen,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Oder mit der dotnet-CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Den vollständigen Code finden Sie unter [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->