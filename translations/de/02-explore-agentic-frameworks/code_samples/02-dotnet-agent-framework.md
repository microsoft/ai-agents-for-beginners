# 🔍 Microsoft Agent Framework erkunden – Einfacher Agent (.NET)

## 📋 Lernziele

In diesem Beispiel werden die grundlegenden Konzepte des Microsoft Agent Framework anhand einer einfachen Agentenimplementierung in .NET untersucht. Sie lernen grundlegende agentische Muster kennen und erfahren, wie intelligente Agenten unter der Haube mithilfe von C# und dem .NET-Ökosystem funktionieren.

### Das erwartet Sie

- 🏗️ **Agentenarchitektur**: Die grundlegende Struktur von KI-Agenten in .NET verstehen
- 🛠️ **Tool-Integration**: Wie Agenten externe Funktionen nutzen, um ihre Fähigkeiten zu erweitern  
- 💬 **Konversationsablauf**: Mehrstufige Konversationen und Kontext mithilfe der Sitzungsverwaltung handhaben
- 🔧 **Konfigurationsmuster**: Bewährte Vorgehensweisen für die Einrichtung und Verwaltung von Agenten in .NET

## 🎯 Behandelte Schlüsselkonzepte

### Prinzipien agentischer Frameworks

- **Autonomie**: Wie Agenten mithilfe von .NET-KI-Abstraktionen eigenständige Entscheidungen treffen
- **Reaktivität**: Auf Veränderungen in der Umgebung und Eingaben von Benutzern reagieren
- **Proaktivität**: Auf Grundlage von Zielen und Kontext die Initiative ergreifen
- **Soziale Kompetenz**: Über Agentensitzungen in natürlicher Sprache interagieren

### Technische Komponenten

- **AIAgent**: Zentrale Agentenorchestrierung und Konversationsverwaltung (.NET)
- **Tool-Funktionen**: Erweiterung der Agentenfunktionen mit C# Methoden und Attribute
- **Integration mit Microsoft Foundry**: Sprachmodelle über die Microsoft Foundry Responses API nutzen
- **Sichere Konfiguration**: Endpunktverwaltung auf Basis von Umgebungsvariablen

## 🔧 Technologiestack

### Kerntechnologien

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) Integration
- Azure.AI.Projects-Clientmuster
- Umgebungsbasierte Konfiguration aus der Prozessumgebung

### Agentenfunktionen

- Verstehen und Generieren natürlicher Sprache
- Funktionsaufrufe und Tool-Nutzung mit C# Attributen
- Kontextbezogene Antworten mit Konversationssitzungen
- Erweiterbare Architektur mit Mustern für Dependency Injection

## 📚 Frameworkvergleich

Dieses Beispiel veranschaulicht den Ansatz des Microsoft Agent Framework im Vergleich zu anderen agentischen Frameworks:

| Funktion | Microsoft Agent Framework | Andere Frameworks |
|---------|-------------------------|------------------|
| **Integration** | Natives Microsoft-Ökosystem | Unterschiedliche Kompatibilität |
| **Einfachheit** | Saubere, intuitive API | Oft komplexe Einrichtung |
| **Erweiterbarkeit** | Einfache Tool-Integration | Vom Framework abhängig |
| **Unternehmenstauglichkeit** | Für den Produktionseinsatz entwickelt | Je nach Framework unterschiedlich |

## 🚀 Erste Schritte

Die Agenten in diesem Beispiel werden prozessintern ausgeführt. Für die Modellinferenz rufen sie die Responses API des Projekts auf; sie sind keine registrierten Agentenversionen in Foundry. Bei den festgelegten SDK-Paketen sind einige Responses- und Tool-Typen experimentell; in den Beispielen wird diesen Diagnosen ausdrücklich zugestimmt.

### Voraussetzungen

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) oder höher
- Ein [Azure-Abonnement](https://azure.microsoft.com/free/) mit einem Microsoft-Foundry-Projekt und einer Bereitstellung eines Responses-fähigen Modells
- Die [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) – melden Sie sich an mit `az login`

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Oder mit der dotnet-CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Den [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) vollständigen Code finden Sie hier.

## 🎓 Wichtigste Erkenntnisse

1. **Agentenarchitektur**: Das Microsoft Agent Framework bietet einen klaren, typsicheren Ansatz zur Erstellung von KI-Agenten in .NET
2. **Tool-Integration**: Mit `[Description]` Attributen dekorierte Funktionen stehen dem Agenten als Tools zur Verfügung
3. **Konversationskontext**: Die Sitzungsverwaltung ermöglicht mehrstufige Konversationen mit vollständigem Kontextverständnis
4. **Konfigurationsverwaltung**: Umgebungsvariablen und der sichere Umgang mit Anmeldedaten entsprechen den bewährten Vorgehensweisen für .NET
5. **Microsoft Foundry Responses API**: Der Agent verwendet die Microsoft Foundry Responses API über das Azure.AI.Projects-SDK

## 🔗 Weitere Ressourcen

- [Dokumentation zum Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET-Single-File-Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->