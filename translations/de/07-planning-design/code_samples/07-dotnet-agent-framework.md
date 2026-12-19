# 🎯 Planung und Entwurfsmuster mit Microsoft Foundry (Responses API) (.NET)

## 📋 Lernziele

Dieses Notebook veranschaulicht unternehmenstaugliche Planungs- und Entwurfsmuster für die Entwicklung intelligenter Agenten mit dem Microsoft Agent Framework in .NET und Microsoft Foundry (Responses API). Sie lernen, Agenten zu erstellen, die komplexe Probleme in Teilaufgaben zerlegen, mehrstufige Lösungen planen und anspruchsvolle Workflows mit den Funktionen von .NET für Unternehmen ausführen können.

## ⚙️ Voraussetzungen und Einrichtung

Die Agenten in diesem Beispiel werden prozessintern ausgeführt. Für die Modellinferenz rufen sie die Responses API des Projekts auf; sie sind keine registrierten Agentenversionen in Foundry. Einige Responses- und Tooltypen sind in den festgelegten SDK-Paketen als experimentell gekennzeichnet; die Beispiele aktivieren die entsprechenden Diagnosen ausdrücklich.

**Entwicklungsumgebung:**
- .NET 10 SDK oder höher
- Visual Studio mit Unterstützung für .NET 10 oder VS Code mit der C# Erweiterung
- Ein Azure-Abonnement mit einem Microsoft Foundry-Projekt und einer Responses-fähigen Modelldeployment
- Azure CLI – Anmeldung mit `az login`

**Erforderliche Abhängigkeiten:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Umgebungskonfiguration (.env-Datei):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Code ausführen

Diese Lektion umfasst eine Implementierung als .NET Single File App. So führen Sie sie aus:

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

Die vollständige Implementierung finden Sie in `07-dotnet-agent-framework.cs`. Sie veranschaulicht Folgendes:

- Laden der Umgebungskonfiguration mit DotNetEnv
- Konfigurieren des Microsoft Foundry-Clients und Erstellen eines KI-Agenten mithilfe von `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definieren strukturierter Datenmodelle (Plan und TravelPlan) mit JSON-Serialisierung
- Erstellen eines KI-Agenten mit strukturierter Ausgabe mithilfe eines JSON-Schemas
- Ausführen von Planungsanfragen mit typsicheren Antworten

## Zentrale Konzepte

### Strukturierte Planung mit typsicheren Modellen

Der Agent verwendet C# -Klassen, um die Struktur der Planungsausgaben festzulegen:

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

### Anweisungen für den Planungsagenten

Der Planer erhält seine Routing-Anweisungen über `ChatOptions.Instructions` und verwendet sie, um den unten aufgeführten Agenten Teilaufgaben zuzuweisen.

- FlightBooking: Zum Buchen von Flügen und Bereitstellen von Fluginformationen
- HotelBooking: Zum Buchen von Hotels und Bereitstellen von Hotelinformationen
- CarRental: Zum Buchen von Autos und Bereitstellen von Informationen zur Autovermietung
- ActivitiesBooking: Zum Buchen von Aktivitäten und Bereitstellen von Informationen zu Aktivitäten
- DestinationInfo: Zum Bereitstellen von Informationen zu Reisezielen
- DefaultAgent: Zur Bearbeitung allgemeiner Anfragen

## Erwartete Ausgabe

Wenn Sie den Agenten mit einer Reiseplanungsanfrage ausführen, analysiert er die Anfrage und erstellt einen strukturierten Plan mit passenden Aufgaben, die spezialisierten Agenten zugewiesen werden. Die Ausgabe ist als JSON formatiert und entspricht dem TravelPlan-Schema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->