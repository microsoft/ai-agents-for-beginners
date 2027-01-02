# 🤝 Enterprise-Multi-Agent-Workflow-Systeme (.NET)

## 📋 Lernziele

Dieses Notebook zeigt, wie Sie mit dem Microsoft Agent Framework in .NET und der Microsoft Foundry (Responses API). anspruchsvolle Multi-Agent-Systeme für Unternehmen entwickeln. Sie lernen, mehrere spezialisierte Agenten mithilfe strukturierter Workflows zusammenarbeiten zu lassen und dabei die Enterprise-Funktionen von .NET für produktionsreife Lösungen zu nutzen.

**Funktionen für Enterprise-Multi-Agent-Systeme, die Sie entwickeln werden:**
- 👥 **Agentenzusammenarbeit**: Typsichere Agentenkoordination mit Validierung zur Kompilierzeit
- 🔄 **Workflow-Orchestrierung**: Deklarative Workflow-Definition mit den asynchronen Mustern von .NET
- 🎭 **Rollenspezialisierung**: Stark typisierte Agentenpersönlichkeiten und Fachgebiete
- 🏢 **Enterprise-Integration**: Produktionsreife Muster mit Überwachung und Fehlerbehandlung

## ⚙️ Voraussetzungen und Einrichtung

Die Agenten in diesem Beispiel laufen innerhalb des Prozesses. Für die Modellinferenz rufen sie die Responses API des Projekts auf; sie sind keine in Foundry registrierten Agentenversionen. Bei den festgelegten SDK-Paketen sind einige Responses- und Tool-Typen als experimentell gekennzeichnet; in den Beispielen werden diese Diagnosen ausdrücklich zugelassen.

**Entwicklungsumgebung:**
- .NET 10 SDK oder höher
- Visual Studio mit .NET 10-Unterstützung oder VS Code mit C-# Erweiterung
- Microsoft Foundry-Projekt mit einer Responses-fähigen Modellbereitstellung; melden Sie sich an mit `az login`

**Erforderliche NuGet-Pakete:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Umgebungskonfiguration** (Shell-Variablen oder eine nicht versionierte `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Codebeispiel

Der vollständige funktionsfähige Code für diese Lektion ist in der begleitenden C# Datei: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

So führen Sie das Beispiel aus:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Oder über die .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Was dieses Beispiel zeigt

Dieses Multi-Agent-Workflow-System erstellt einen Reiseservice mit Hotelempfehlungen und zwei spezialisierten Agenten:

1. **FrontDesk-Agent**: Ein Reiseagent, der Empfehlungen zu Aktivitäten und Orten gibt
2. **Concierge-Agent**: Prüft die Empfehlungen, damit authentische Erlebnisse abseits der Touristenpfade empfohlen werden

Die Agenten arbeiten in einem Workflow zusammen, in dem:
- Der FrontDesk-Agent die ursprüngliche Reiseanfrage erhält
- Der Concierge-Agent die Empfehlung prüft und verfeinert
- Der Workflow Antworten in Echtzeit streamt

## Wichtige Konzepte

### Agentenkoordination
Das Beispiel zeigt typsichere Agentenkoordination mit dem Microsoft Agent Framework und Validierung zur Kompilierzeit.

### Workflow-Orchestrierung
Verwendet deklarative Workflow-Definitionen mit den asynchronen Mustern von .NET, um mehrere Agenten in einer Pipeline zu verbinden.

### Gestreamte Antworten
Implementiert das Streaming von Agentenantworten in Echtzeit mithilfe asynchroner Enumerables und einer ereignisgesteuerten Architektur.

### Enterprise-Integration
Zeigt produktionsreife Muster, darunter:
- Konfiguration über Umgebungsvariablen
- Sichere Verwaltung von Anmeldeinformationen
- Fehlerbehandlung
- Asynchrone Ereignisverarbeitung

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->