# 🎨 Agentische Entwurfsmuster mit Microsoft Foundry (Responses API) (.NET)

## 📋 Lernziele

Dieses Beispiel zeigt Designmuster auf Enterprise-Niveau für die Entwicklung intelligenter Agents mit dem Microsoft Agent Framework in .NET und der Integration von Microsoft Foundry (Responses API). Sie lernen professionelle Muster und Architekturansätze kennen, die Agents produktionsreif, wartbar und skalierbar machen.

### Enterprise-Designmuster

- 🏭 **Factory-Muster**: Standardisierte Agent-Erstellung mit Dependency Injection
- 🔧 **Builder-Muster**: Fluent-Konfiguration und Einrichtung von Agents
- 🧵 **Thread-sichere Muster**: Gleichzeitige Verwaltung von Konversationen
- 📋 **Repository-Muster**: Organisierte Verwaltung von Tools und Fähigkeiten

## 🎯 Architektonische Vorteile speziell für .NET

### Enterprise-Funktionen

- **Starke Typisierung**: Überprüfung zur Kompilierzeit und IntelliSense-Unterstützung
- **Dependency Injection**: Integration des integrierten DI-Containers
- **Konfigurationsverwaltung**: IConfiguration- und Options-Muster
- **Async/Await**: Erstklassige Unterstützung für asynchrone Programmierung

### Produktionsreife Muster

- **Logging-Integration**: Unterstützung für ILogger und strukturiertes Logging
- **Zustandsprüfungen**: Integrierte Überwachung und Diagnose
- **Konfigurationsvalidierung**: Starke Typisierung mit Datenannotationen
- **Fehlerbehandlung**: Strukturierte Ausnahmeverwaltung

## 🔧 Technische Architektur

### Zentrale .NET-Komponenten

- **Microsoft.Extensions.AI**: Einheitliche Abstraktionen für KI-Dienste
- **Microsoft.Agents.AI**: Enterprise-Framework für die Orchestrierung von Agents
- **Microsoft Foundry (Responses API)**: Muster für leistungsstarke API-Clients
- **Konfigurationssystem**: Integration von appsettings.json und Umgebungsvariablen

### Implementierung von Entwurfsmustern

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Gezeigte Enterprise-Muster

### 1. **Erzeugungsmuster**

- **Agent-Factory**: Zentralisierte Agent-Erstellung mit einheitlicher Konfiguration
- **Builder-Muster**: Fluent-API für komplexe Agent-Konfiguration
- **Singleton-Muster**: Verwaltung gemeinsam genutzter Ressourcen und Konfigurationen
- **Dependency Injection**: Geringe Kopplung und Testbarkeit

### 2. **Verhaltensmuster**

- **Strategie-Muster**: Austauschbare Strategien für die Tool-Ausführung
- **Command-Muster**: Gekapselte Agent-Operationen mit Rückgängig/Wiederholen
- **Observer-Muster**: Ereignisgesteuerte Verwaltung des Agent-Lebenszyklus
- **Template-Methode**: Standardisierte Workflows zur Agent-Ausführung

### 3. **Strukturmuster**

- **Adapter-Muster**: Integrationsebene für Microsoft Foundry (Responses API)
- **Decorator-Muster**: Erweiterung der Agent-Fähigkeiten
- **Facade-Muster**: Vereinfachte Schnittstellen für die Interaktion mit Agents
- **Proxy-Muster**: Lazy Loading und Caching zur Leistungssteigerung

## 📚 .NET-Entwurfsprinzipien

### SOLID-Prinzipien

- **Einzelverantwortung**: Jede Komponente hat einen klar definierten Zweck
- **Offen/geschlossen**: Erweiterbar ohne Änderungen
- **Liskovsches Substitutionsprinzip**: Schnittstellenbasierte Tool-Implementierungen
- **Schnittstellentrennung**: Fokussierte, zusammenhängende Schnittstellen
- **Abhängigkeitsumkehr**: Abhängigkeit von Abstraktionen statt von konkreten Implementierungen

### Clean Architecture

- **Domänenschicht**: Zentrale Agent- und Tool-Abstraktionen
- **Anwendungsschicht**: Agent-Orchestrierung und Workflows
- **Infrastrukturschicht**: Integration von Microsoft Foundry (Responses API) und externen Diensten
- **Präsentationsschicht**: Benutzerinteraktion und Formatierung von Antworten

## 🔒 Überlegungen für den Enterprise-Einsatz

### Sicherheit

- **Anmeldedatenverwaltung**: Sicherer Umgang mit API-Schlüsseln mithilfe von IConfiguration
- **Eingabevalidierung**: Starke Typisierung und Validierung durch Datenannotationen
- **Ausgabebereinigung**: Sichere Verarbeitung und Filterung von Antworten
- **Audit-Logging**: Umfassende Nachverfolgung von Vorgängen

### Leistung

- **Async-Muster**: Nicht blockierende E/A-Vorgänge
- **Verbindungspooling**: Effiziente Verwaltung von HTTP-Clients
- **Caching**: Zwischenspeicherung von Antworten für bessere Leistung
- **Ressourcenverwaltung**: Ordnungsgemäße Freigabe und Bereinigung von Ressourcen

### Skalierbarkeit

- **Threadsicherheit**: Unterstützung für die gleichzeitige Ausführung von Agents
- **Ressourcenpooling**: Effiziente Ressourcennutzung
- **Lastverwaltung**: Ratenbegrenzung und Umgang mit Rückstau
- **Überwachung**: Leistungsmetriken und Zustandsprüfungen

## 🚀 Produktionsbereitstellung

- **Konfigurationsverwaltung**: Umgebungsspezifische Einstellungen
- **Logging-Strategie**: Strukturiertes Logging mit Korrelations-IDs
- **Fehlerbehandlung**: Globale Ausnahmebehandlung mit ordnungsgemäßer Wiederherstellung
- **Überwachung**: Application Insights und Leistungsindikatoren
- **Tests**: Muster für Unit-Tests, Integrationstests und Lasttests

Bereit, intelligente Agents auf Enterprise-Niveau mit .NET zu entwickeln? Entwerfen wir etwas Robustes! 🏢✨

## 🚀 Erste Schritte

Die Agents in diesem Beispiel werden im Prozess ausgeführt. Sie rufen die Responses API des Projekts zur Modellinferenz auf; sie sind keine registrierten Agent-Versionen in Foundry. Bei den angehefteten SDK-Paketen sind einige Responses- und Tool-Typen als experimentell gekennzeichnet; die Beispiele aktivieren diese Diagnosen ausdrücklich.

### Voraussetzungen

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) oder höher
- Ein [Azure-Abonnement](https://azure.microsoft.com/free/) mit einem Microsoft Foundry-Projekt und einer Modellbereitstellung, die Responses unterstützt
- Die [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — mit `az login` anmelden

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

So führen Sie das Codebeispiel aus:

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Oder mithilfe der dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Den vollständigen Code finden Sie unter [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->