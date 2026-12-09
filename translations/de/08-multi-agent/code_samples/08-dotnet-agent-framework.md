# 🤝 Enterprise-Multi-Agenten-Workflow-Systeme (.NET)

## 📋 Lernziele

Dieses Notebook zeigt, wie sich mit dem Microsoft Agent Framework in .NET und Microsoft Foundry (Responses API) anspruchsvolle Multi-Agenten-Systeme auf Enterprise-Niveau erstellen lassen. Sie lernen, mehrere spezialisierte Agenten zu orchestrieren, die über strukturierte Workflows zusammenarbeiten, und dabei die Enterprise-Funktionen von .NET für produktionsreife Lösungen zu nutzen.

**Funktionen für Enterprise-Multi-Agenten, die Sie entwickeln werden:**
- 👥 **Agentenzusammenarbeit**: Typsichere Agentenkoordination mit Validierung zur Kompilierzeit
- 🔄 **Workflow-Orchestrierung**: Deklarative Workflow-Definition mit den asynchronen Mustern von .NET
- 🎭 **Rollenspezialisierung**: Stark typisierte Agentenpersönlichkeiten und Fachgebiete
- 🏢 **Enterprise-Integration**: Produktionsreife Muster mit Überwachung und Fehlerbehandlung

## ⚙️ Voraussetzungen & Einrichtung

Die Agenten in diesem Beispiel werden prozessintern ausgeführt. Sie rufen die Responses API des Projekts für Modellinferenz auf; sie sind keine registrierten Agentenversionen in Foundry. Die festgelegten SDK-Pakete kennzeichnen einige Responses- und Tooltypen als experimentell; in den Beispielen werden diese Diagnosen ausdrücklich zugelassen.

**Entwicklungsumgebung:**
- .NET 10 SDK oder höher
- Visual Studio mit .NET 10-Unterstützung oder VS Code mit der C#-Erweiterung
- Microsoft Foundry-Projekt mit einer Responses-fähigen Modellbereitstellung; melden Sie sich mit `az login` an

**Erforderliche NuGet-Pakete:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Umgebungskonfiguration** (Shell-Variablen oder eine nicht nachverfolgte Datei `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Codebeispiel

Der vollständige, funktionsfähige Code für diese Lektion ist in der zugehörigen C#-Datei verfügbar: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

So führen Sie das Beispiel aus:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Oder mit der .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Was dieses Beispiel zeigt

Dieses Multi-Agenten-Workflow-System erstellt einen Hotel-Reiseempfehlungsdienst mit zwei spezialisierten Agenten:

1. **FrontDesk-Agent**: Ein Reiseagent, der Aktivitäten und Orte empfiehlt
2. **Concierge-Agent**: Prüft die Empfehlungen, um authentische, nicht touristische Erlebnisse sicherzustellen

Die Agenten arbeiten in einem Workflow zusammen, in dem:
- Der FrontDesk-Agent die ursprüngliche Reiseanfrage erhält
- Der Concierge-Agent die Empfehlung prüft und verfeinert
- Der Workflow Antworten in Echtzeit streamt

## Zentrale Konzepte

### Agentenkoordination
Das Beispiel veranschaulicht typsichere Agentenkoordination mit dem Microsoft Agent Framework und Validierung zur Kompilierzeit.

### Workflow-Orchestrierung
Verwendet eine deklarative Workflow-Definition mit den asynchronen Mustern von .NET, um mehrere Agenten in einer Pipeline zu verbinden.

### Gestreamte Antworten
Implementiert das Streaming von Agentenantworten in Echtzeit mithilfe asynchroner Enumerables und einer ereignisgesteuerten Architektur.

### Enterprise-Integration
Zeigt produktionsreife Muster, darunter:
- Konfiguration über Umgebungsvariablen
- Sichere Verwaltung von Anmeldedaten
- Fehlerbehandlung
- Asynchrone Ereignisverarbeitung

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->