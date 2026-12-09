# 🎯 Planungs- und Entwurfsmuster mit Microsoft Foundry (Responses API) (.NET)

## 📋 Lernziele

Dieses Notebook veranschaulicht unternehmenstaugliche Planungs- und Entwurfsmuster zum Erstellen intelligenter Agents mit dem Microsoft Agent Framework in .NET und Microsoft Foundry (Responses API). Sie lernen, Agents zu erstellen, die komplexe Probleme zerlegen, mehrstufige Lösungen planen und anspruchsvolle Workflows mit den Unternehmensfunktionen von .NET ausführen können.

## ⚙️ Voraussetzungen und Einrichtung

Die Agents in diesem Beispiel werden prozessintern ausgeführt. Sie rufen die projektbezogene Responses API für die Modellinferenz auf; sie sind keine registrierten Agentversionen in Foundry. Bei den festgelegten SDK-Paketen sind einige Responses- und Tooltypen experimentell; die Beispiele aktivieren diese Diagnosen ausdrücklich.

**Entwicklungsumgebung:**
- .NET 10 SDK oder höher
- Visual Studio mit .NET 10-Unterstützung oder VS Code mit der C#-Erweiterung
- Ein Azure-Abonnement mit einem Microsoft Foundry-Projekt und einer Responses-fähigen Modellbereitstellung
- Die Azure CLI — melden Sie sich mit `az login` an

**Erforderliche Abhängigkeiten:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Umgebungskonfiguration (Datei .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Ausführen des Codes

Diese Lektion enthält eine .NET-Implementierung als Single-File-App. So führen Sie sie aus:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Oder verwenden Sie den Befehl dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Codeimplementierung

Die vollständige Implementierung ist in `07-dotnet-agent-framework.cs` verfügbar und veranschaulicht Folgendes:

- Laden der Umgebungskonfiguration mit DotNetEnv
- Konfigurieren des Microsoft Foundry-Clients und Erstellen eines KI-Agents mit `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definieren strukturierter Datenmodelle (Plan und TravelPlan) mit JSON-Serialisierung
- Erstellen eines KI-Agents mit strukturierter Ausgabe mithilfe eines JSON-Schemas
- Ausführen von Planungsanforderungen mit typsicheren Antworten

## Zentrale Konzepte

### Strukturierte Planung mit typsicheren Modellen

Der Agent verwendet C#-Klassen, um die Struktur der Planungsausgaben festzulegen:

```csharp
public class Plan
{
    [JsonPropertyName("assigned_agent")]
    public string? Assigned_agent { get; set; }

    [JsonPropertyName("task_details")]
    public string? Task_details { get; set; }
}

public class TravelPlan
{
    [JsonPropertyName("main_task")]
    public string? Main_task { get; set; }

    [JsonPropertyName("subtasks")]
    public IList<Plan> Subtasks { get; set; }
}
```

### JSON-Schema für strukturierte Ausgaben

Der Agent ist so konfiguriert, dass er Antworten zurückgibt, die dem TravelPlan-Schema entsprechen:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan), inferenceOptions: new()
            {
                TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
            }),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Anweisungen für den Planungsagent

Der Planer erhält seine Routinganweisungen über `ChatOptions.Instructions` und verwendet sie, um den unten aufgeführten Agents Teilaufgaben zuzuweisen.

- FlightBooking: Zum Buchen von Flügen und Bereitstellen von Fluginformationen
- HotelBooking: Zum Buchen von Hotels und Bereitstellen von Hotelinformationen
- CarRental: Zum Buchen von Autos und Bereitstellen von Informationen zur Autovermietung
- ActivitiesBooking: Zum Buchen von Aktivitäten und Bereitstellen von Informationen zu Aktivitäten
- DestinationInfo: Zum Bereitstellen von Informationen zu Reisezielen
- DefaultAgent: Zum Bearbeiten allgemeiner Anfragen

## Erwartete Ausgabe

Wenn Sie den Agent mit einer Reiseplanungsanfrage ausführen, analysiert er die Anfrage und erstellt einen strukturierten Plan mit passenden Aufgabenzuweisungen an spezialisierte Agents. Der Plan wird als JSON formatiert und entspricht dem TravelPlan-Schema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->