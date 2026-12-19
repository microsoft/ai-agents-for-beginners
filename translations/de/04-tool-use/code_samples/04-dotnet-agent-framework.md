# 🛠️ Erweiterte Toolnutzung mit Microsoft Foundry (Responses API) (.NET)

## 📋 Lernziele

Dieses Notebook zeigt unternehmensgerechte Muster zur Toolintegration mit dem Microsoft Agent Framework in .NET und Microsoft Foundry (Responses API). Sie lernen, anspruchsvolle Agents mit mehreren spezialisierten Tools zu entwickeln und dabei#die starke Typisierung von C# und die Enterprise-Funktionen von .NET zu nutzen.

### Erweiterte Toolfunktionen, die Sie kennenlernen

- 🔧 **Multi-Tool-Architektur**: Agents mit mehreren spezialisierten Funktionen entwickeln
- 🎯 **Typsichere Toolausführung**: Nutzung von C#mit Kompilierzeitvalidierung
- 📊 **Toolmuster für Unternehmen**: Produktionsreifes Tooldesign und Fehlerbehandlung
- 🔗 **Toolkomposition**: Tools für komplexe Geschäftsabläufe kombinieren

## 🎯 Vorteile der .NET-Toolarchitektur

### Toolfunktionen für Unternehmen

- **Validierung zur Kompilierzeit**: Starke Typisierung gewährleistet korrekte Toolparameter
- **Dependency Injection**: Integration in den IoC-Container für die Verwaltung von Tools
- **Async/Await-Muster**: Nicht blockierende Toolausführung mit ordnungsgemäßer Ressourcenverwaltung
- **Strukturierte Protokollierung**: Integrierte Protokollierungsintegration zur Überwachung der Toolausführung

### Produktionsreife Muster

- **Ausnahmebehandlung**: Umfassende Fehlerverwaltung mit typisierten Ausnahmen
- **Ressourcenverwaltung**: Ordnungsgemäße Freigabemuster und Speicherverwaltung
- **Leistungsüberwachung**: Integrierte Metriken und Leistungsindikatoren
- **Konfigurationsverwaltung**: Typsichere Konfiguration mit Validierung

## 🔧 Technische Architektur

### Zentrale .NET-Toolkomponenten

- **Microsoft.Extensions.AI**: Einheitliche Toolabstraktionsebene
- **Microsoft.Agents.AI**: Toolorchestrierung für Unternehmen
- **Microsoft Foundry (Responses API)**: Hochleistungsfähiger API-Client mit Verbindungspooling

### Toolausführungspipeline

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

## 🛠️ Toolkategorien und -muster

### 1. **Datenverarbeitungstools**

- **Eingabevalidierung**: Starke Typisierung mit Datenannotationen
- **Transformationsvorgänge**: Typsichere Datenkonvertierung und -formatierung
- **Geschäftslogik**: Fachspezifische Berechnungs- und Analysetools
- **Ausgabeformatierung**: Generierung strukturierter Antworten

### 2. **Integrationstools** 

- **API-Konnektoren**: RESTful-Serviceintegration mit HttpClient
- **Datenbanktools**: Entity-Framework-Integration für den Datenzugriff
- **Dateivorgänge**: Sichere Dateisystemvorgänge mit Validierung
- **Externe Dienste**: Integrationsmuster für Drittanbieterdienste

### 3. **Dienstprogrammtools**

- **Textverarbeitung**: Hilfsfunktionen zur Zeichenfolgenbearbeitung und -formatierung
- **Datums-/und Uhrzeitvorgänge**: kulturabhängige Datums-/und Uhrzeitberechnungen
- **Mathematische Tools**: Präzisionsberechnungen und statistische Vorgänge
- **Validierungstools**: Validierung von Geschäftsregeln und Datenprüfung

Bereit, unternehmensgerechte Agents mit leistungsstarken, typsicheren Toolfunktionen in .NET zu entwickeln? Entwerfen wir professionelle Lösungen! 🏢⚡

## 🚀 Erste Schritte

Die Agents in diesem Beispiel werden prozessintern ausgeführt. Für die Modellinferenz rufen sie die Responses API des Projekts auf; sie sind keine in Foundry registrierten Agentversionen. Bei den festgelegten SDK-Paketen sind einige Responses- und Tooltypen als experimentell gekennzeichnet; in den Beispielen wird diesen Diagnosen ausdrücklich zugestimmt.

### Voraussetzungen

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) oder höher
- Ein [Azure-Abonnement](https://azure.microsoft.com/free/) mit einem Microsoft Foundry-Projekt und einer Bereitstellung eines Responses-fähigen Modells
- Die [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — melden Sie sich an mit `az login`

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

Führen Sie zum Ausführen des Codebeispiels

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Oder mit der dotnet-CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Siehe [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) für den vollständigen Code.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->