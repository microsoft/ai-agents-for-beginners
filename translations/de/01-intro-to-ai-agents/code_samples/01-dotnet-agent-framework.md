# 🌍 KI-Reiseagent mit Microsoft Agent Framework (.NET)

## 📋 Szenarioübersicht

Dieses Beispiel zeigt, wie sich mit dem Microsoft Agent Framework für .NET ein intelligenter Reiseplanungsagent erstellen lässt. Der Agent kann automatisch personalisierte Tagesausflugspläne für zufällige Reiseziele auf der ganzen Welt erstellen.

### Hauptfunktionen:

- 🎲 **Zufällige Auswahl des Reiseziels**: Verwendet ein benutzerdefiniertes Tool, um Urlaubsziele auszuwählen
- 🗺️ **Intelligente Reiseplanung**: Erstellt detaillierte Tagespläne
- 🔄 **Echtzeit-Streaming**: Unterstützt sowohl sofortige als auch gestreamte Antworten
- 🛠️ **Integration benutzerdefinierter Tools**: Zeigt, wie sich die Fähigkeiten eines Agents erweitern lassen

## 🔧 Technische Architektur

### Kerntechnologien

- **Microsoft Agent Framework**: Neueste .NET-Implementierung für die Entwicklung von KI-Agents
- **Microsoft Foundry (Responses API)**: Verwendet die Microsoft Foundry Responses API für die Modellinferenz
- **Azure Identity**: Sichere Anmeldung über `AzureCliCredential` (`az login`)
- **Sichere Konfiguration**: Umgebungsbasierte Verwaltung von Endpunkten

### Hauptkomponenten

1. **AIAgent**: Der zentrale Agent-Orchestrator, der den Gesprächsablauf steuert
2. **Benutzerdefinierte Tools**: `GetRandomDestination()`-Funktion, die dem Agent zur Verfügung steht
3. **Responses-Client**: Eine auf Microsoft Foundry Responses basierende Gesprächsschnittstelle
4. **Streaming-Unterstützung**: Funktionen zur Generierung von Antworten in Echtzeit

### Integrationsmuster

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Erste Schritte

Die Agents in diesem Beispiel werden prozessintern ausgeführt. Sie rufen für die Modellinferenz die Responses API des Projekts auf; sie sind keine registrierten Agent-Versionen in Foundry. Bei den angehefteten SDK-Paketen sind einige Responses- und Tool-Typen als experimentell gekennzeichnet; die Beispiele aktivieren diese Diagnosen ausdrücklich.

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

Führen Sie das Codebeispiel wie folgt aus:

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Oder über die dotnet-CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Den vollständigen Code finden Sie unter [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs).

## 🎓 Zentrale Erkenntnisse

1. **Agent-Architektur**: Das Microsoft Agent Framework bietet einen klaren, typsicheren Ansatz für die Entwicklung von KI-Agents in .NET
2. **Tool-Integration**: Mit `[Description]`-Attributen versehene Funktionen stehen dem Agent als Tools zur Verfügung
3. **Konfigurationsverwaltung**: Umgebungsvariablen und der sichere Umgang mit Anmeldeinformationen entsprechen den .NET-Best Practices
4. **Microsoft Foundry Responses API**: Der Agent verwendet die Microsoft Foundry Responses API über das Azure.AI.Projects-SDK

## 🔗 Zusätzliche Ressourcen

- [Dokumentation zum Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET-Single-File-Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->