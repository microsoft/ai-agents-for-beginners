# 🎨 Agentische Designmuster mit Microsoft Foundry (Responses API) (.NET)

## 📋 Lernziele

Dieses Beispiel zeigt unternehmenstaugliche Designmuster zum Erstellen intelligenter Agents mit dem Microsoft Agent Framework in .NET und der Microsoft Foundry (Responses API) Integration. Sie lernen professionelle Muster und Architekturansätze kennen, die Agents produktionsreif, wartbar und skalierbar machen.

### Unternehmenstaugliche Designmuster

- 🏭 **Factory-Muster**: Standardisierte Agent-Erstellung mit Dependency Injection
- 🔧 **Builder-Muster**: Fluent-Konfiguration und Einrichtung von Agents
- 🧵 **Thread-sichere Muster**: Gleichzeitige Verwaltung von Konversationen
- 📋 **Repository-Muster**: Strukturierte Verwaltung von Tools und Funktionen

## 🎯 Architektonische Vorteile speziell für .NET

### Unternehmensfunktionen

- **Starke Typisierung**: Validierung zur Kompilierzeit und IntelliSense-Unterstützung
- **Dependency Injection**: Integration mit dem integrierten DI-Container
- **Konfigurationsverwaltung**: IConfiguration- und Options-Muster
- **Async/Await**: Erstklassige Unterstützung für asynchrone Programmierung

### Produktionsreife Muster

- **Integration der Protokollierung**: Unterstützung für ILogger und strukturierte Protokollierung
- **Integritätsprüfungen**: Integrierte Überwachung und Diagnose
- **Konfigurationsvalidierung**: Starke Typisierung mit Datenannotationen
- **Fehlerbehandlung**: Strukturierte Ausnahmebehandlung

## 🔧 Technische Architektur

### Zentrale .NET-Komponenten

- **Microsoft.Extensions.AI**: Einheitliche Abstraktionen für KI-Dienste
- **Microsoft.Agents.AI**: Framework zur Orchestrierung von Agents für Unternehmen
- **Microsoft Foundry (Responses API)**: Leistungsstarke API-Client-Muster
- **Konfigurationssystem**: Integration mit appsettings.json und Umgebungsvariablen

### Implementierung von Designmustern

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Vorgestellte Unternehmensmuster

### 1. **Erzeugungsmuster**

- **Agent Factory**: Zentralisierte Agent-Erstellung mit einheitlicher Konfiguration
- **Builder-Muster**: Fluent-API für die komplexe Agent-Konfiguration
- **Singleton-Muster**: Gemeinsam genutzte Ressourcen und Konfigurationsverwaltung
- **Dependency Injection**: Lose Kopplung und Testbarkeit

### 2. **Verhaltensmuster**

- **Strategy-Muster**: Austauschbare Strategien zur Tool-Ausführung
- **Command-Muster**: Gekapselte Agent-Operationen mit Rückgängig-Funktion/Wiederholen
- **Observer-Muster**: Ereignisgesteuerte Verwaltung des Agent-Lebenszyklus
- **Template Method**: Standardisierte Workflows zur Agent-Ausführung

### 3. **Strukturmuster**

- **Adapter-Muster**: Microsoft Foundry (Responses API) Integrationsschicht
- **Decorator-Muster**: Erweiterung der Agent-Funktionen
- **Facade-Muster**: Vereinfachte Schnittstellen zur Interaktion mit Agents
- **Proxy-Muster**: Verzögertes Laden und Caching für bessere Leistung

## 📚 .NET-Designprinzipien

### SOLID-Prinzipien

- **Einzelverantwortung**: Jede Komponente hat einen klar definierten Zweck
- **Offen/geschlossen**: Erweiterbar ohne Änderungen
- **Liskovsches Substitutionsprinzip**: Schnittstellenbasierte Tool-Implementierungen
- **Schnittstellentrennung**: Fokussierte, kohäsive Schnittstellen
- **Abhängigkeitsumkehr**: Von Abstraktionen statt von konkreten Implementierungen abhängig sein

### Clean Architecture

- **Domänenschicht**: Zentrale Abstraktionen für Agents und Tools
- **Anwendungsschicht**: Agent-Orchestrierung und Workflows
- **Infrastrukturschicht**: Microsoft Foundry (Responses API) Integration und externe Dienste
- **Präsentationsschicht**: Benutzerinteraktion und Formatierung von Antworten

## 🔒 Überlegungen für Unternehmen

### Sicherheit

- **Verwaltung von Anmeldedaten**: Sichere Handhabung von API-Schlüsseln mit IConfiguration
- **Eingabevalidierung**: Starke Typisierung und Validierung von Datenannotationen
- **Bereinigung der Ausgabe**: Sichere Verarbeitung und Filterung von Antworten
- **Audit-Protokollierung**: Umfassende Nachverfolgung von Vorgängen

### Leistung

- **Async-Muster**: Nicht blockierende I/O-Vorgänge
- **Verbindungspooling**: Effiziente Verwaltung von HTTP-Clients
- **Caching**: Caching von Antworten zur Leistungsverbesserung
- **Ressourcenverwaltung**: Ordnungsgemäße Freigabe- und Bereinigungsmuster

### Skalierbarkeit

- **Thread-Sicherheit**: Unterstützung für die gleichzeitige Ausführung von Agents
- **Ressourcenpooling**: Effiziente Ressourcennutzung
- **Lastverwaltung**: Ratenbegrenzung und Umgang mit Rückstau
- **Überwachung**: Leistungsmetriken und Integritätsprüfungen

## 🚀 Produktivbereitstellung

- **Konfigurationsverwaltung**: Umgebungsspezifische Einstellungen
- **Protokollierungsstrategie**: Strukturierte Protokollierung mit Korrelations-IDs
- **Fehlerbehandlung**: Globale Ausnahmebehandlung mit angemessener Wiederherstellung
- **Überwachung**: Application Insights und Leistungsindikatoren
- **Tests**: Muster für Unit-Tests, Integrationstests und Lasttests

Bereit, unternehmenstaugliche intelligente Agents mit .NET zu erstellen? Entwerfen wir eine robuste Lösung! 🏢✨

## 🚀 Erste Schritte

Die Agents in diesem Beispiel werden prozessintern ausgeführt. Sie rufen für die Modellinferenz die projektbezogene Responses API auf; es handelt sich nicht um registrierte Agent-Versionen in Foundry. Bei den festgelegten SDK-Paketen sind einige Responses- und Tooltypen als experimentell gekennzeichnet; in den Beispielen wird diesen Diagnosen ausdrücklich zugestimmt.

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

Führen Sie das Codebeispiel aus mit

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Oder mit der dotnet-CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Siehe [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) für den vollständigen Code.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->