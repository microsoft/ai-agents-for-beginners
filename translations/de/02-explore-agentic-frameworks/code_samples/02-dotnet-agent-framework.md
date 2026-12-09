# 🔍 Microsoft Agent Framework erkunden – Einfacher Agent (.NET)

## 📋 Lernziele

In diesem Beispiel werden die grundlegenden Konzepte des Microsoft Agent Framework anhand einer einfachen Agent-Implementierung in .NET erkundet. Sie lernen grundlegende agentische Muster kennen und erfahren, wie intelligente Agents unter der Oberfläche mit C# und dem .NET-Ökosystem funktionieren.

### Das lernen Sie kennen

- 🏗️ **Agent-Architektur**: Die grundlegende Struktur von KI-Agents in .NET verstehen
- 🛠️ **Tool-Integration**: Wie Agents externe Funktionen zur Erweiterung ihrer Fähigkeiten nutzen  
- 💬 **Gesprächsablauf**: Mehrere Gesprächsrunden und den Kontext mit Sitzungsverwaltung verwalten
- 🔧 **Konfigurationsmuster**: Bewährte Methoden für die Einrichtung und Verwaltung von Agents in .NET

## 🎯 Behandelte Schlüsselkonzepte

### Prinzipien agentischer Frameworks

- **Autonomie**: Wie Agents mithilfe von .NET-KI-Abstraktionen unabhängige Entscheidungen treffen
- **Reaktivität**: Auf Veränderungen in der Umgebung und Benutzereingaben reagieren
- **Proaktivität**: Auf Grundlage von Zielen und Kontext die Initiative ergreifen
- **Soziale Fähigkeit**: Über Agentsitzungen in natürlicher Sprache interagieren

### Technische Komponenten

- **AIAgent**: Zentrale Agent-Orchestrierung und Gesprächsverwaltung (.NET)
- **Tool-Funktionen**: Agent-Funktionen mit C#-Methoden und -Attributen erweitern
- **Microsoft Foundry-Integration**: Sprachmodelle über die Microsoft Foundry Responses API nutzen
- **Sichere Konfiguration**: Endpunktverwaltung auf Basis von Umgebungsvariablen

## 🔧 Technologiestack

### Kerntechnologien

- Microsoft Agent Framework (.NET)
- Integration mit Microsoft Foundry (Responses API)
- Azure.AI.Projects-Clientmuster
- Konfiguration auf Basis der Prozessumgebung

### Agent-Funktionen

- Verständnis und Generierung natürlicher Sprache
- Funktionsaufrufe und Tool-Nutzung mit C#-Attributen
- Kontextbezogene Antworten mit Gesprächssitzungen
- Erweiterbare Architektur mit Dependency-Injection-Mustern

## 📚 Frameworkvergleich

Dieses Beispiel veranschaulicht den Ansatz des Microsoft Agent Framework im Vergleich zu anderen agentischen Frameworks:

| Funktion | Microsoft Agent Framework | Andere Frameworks |
|---------|-------------------------|------------------|
| **Integration** | Natives Microsoft-Ökosystem | Unterschiedliche Kompatibilität |
| **Einfachheit** | Saubere, intuitive API | Oft komplexe Einrichtung |
| **Erweiterbarkeit** | Einfache Tool-Integration | Abhängig vom Framework |
| **Unternehmenstauglichkeit** | Für den Produktiveinsatz entwickelt | Je nach Framework unterschiedlich |

## 🚀 Erste Schritte

Die Agents in diesem Beispiel werden im Prozess ausgeführt. Sie rufen für die Modellinferenz die Responses API des Projekts auf; sie sind keine in Foundry registrierten Agent-Versionen. Bei den festgelegten SDK-Paketen sind einige Responses- und Tool-Typen als experimentell gekennzeichnet; in den Beispielen werden diese Diagnosen ausdrücklich zugelassen.

### Voraussetzungen

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) oder höher
- Ein [Azure-Abonnement](https://azure.microsoft.com/free/) mit einem Microsoft Foundry-Projekt und einer Responses-fähigen Modellbereitstellung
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

So führen Sie das Codebeispiel aus:

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Oder mit der dotnet-CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Den vollständigen Code finden Sie unter [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs).

## 🎓 Wichtigste Erkenntnisse

1. **Agent-Architektur**: Das Microsoft Agent Framework bietet einen klaren, typsicheren Ansatz zum Erstellen von KI-Agents in .NET
2. **Tool-Integration**: Mit `[Description]`-Attributen versehene Funktionen werden für den Agent als verfügbare Tools bereitgestellt
3. **Gesprächskontext**: Die Sitzungsverwaltung ermöglicht Gespräche über mehrere Runden mit vollständiger Kontextberücksichtigung
4. **Konfigurationsverwaltung**: Umgebungsvariablen und der sichere Umgang mit Anmeldedaten entsprechen den bewährten Methoden von .NET
5. **Microsoft Foundry Responses API**: Der Agent verwendet die Microsoft Foundry Responses API über das Azure.AI.Projects-SDK

## 🔗 Weitere Ressourcen

- [Dokumentation zum Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry-SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET-Einzeldatei-Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->