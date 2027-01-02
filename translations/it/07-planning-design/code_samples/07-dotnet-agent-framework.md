# 🎯 Pianificazione e pattern di progettazione con Microsoft Foundry (Responses API) (.NET)

## 📋 Obiettivi di apprendimento

Questo notebook illustra pattern di pianificazione e progettazione di livello enterprise per creare agenti intelligenti con Microsoft Agent Framework in .NET e Microsoft Foundry (Responses API). Imparerai a creare agenti in grado di scomporre problemi complessi, pianificare soluzioni articolate in più passaggi ed eseguire flussi di lavoro sofisticati con le funzionalità enterprise di .NET.

## ⚙️ Prerequisiti e configurazione

Gli agenti di questo esempio vengono eseguiti in-process. Chiamano la Responses API del progetto per l'inferenza del modello; non sono versioni di agenti registrate in Foundry. Alcuni tipi di Responses e degli strumenti nei pacchetti SDK bloccati su una versione specifica sono contrassegnati come sperimentali; gli esempi abilitano esplicitamente tali diagnostiche.

**Ambiente di sviluppo:**
- .NET 10 SDK o versione successiva
- Visual Studio con supporto per .NET 10 oppure VS Code con C# estensione
- Una sottoscrizione Azure con un progetto Microsoft Foundry e una distribuzione di modello compatibile con Responses
- Azure CLI — accedi con `az login`

**Dipendenze richieste:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configurazione dell'ambiente (file .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Esecuzione del codice

Questa lezione include un'implementazione .NET Single File App. Per eseguirla:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

In alternativa, usa il comando dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementazione del codice

L'implementazione completa è disponibile in `07-dotnet-agent-framework.cs`, dove vengono illustrate:

- Il caricamento della configurazione dell'ambiente con DotNetEnv
- La configurazione del client Microsoft Foundry e la creazione di un agente AI usando `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- La definizione di modelli di dati strutturati (Plan e TravelPlan) con serializzazione JSON
- La creazione di un agente AI con output strutturato usando uno schema JSON
- L'esecuzione di richieste di pianificazione con risposte tipizzate in modo sicuro

## Concetti chiave

### Pianificazione strutturata con modelli tipizzati in modo sicuro

L'agente usa C# classi per definire la struttura degli output di pianificazione:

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

### Schema JSON per output strutturati

L'agente è configurato per restituire risposte conformi allo schema TravelPlan:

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

### Istruzioni dell'agente di pianificazione

Il planner riceve le istruzioni di instradamento tramite `ChatOptions.Instructions` e le usa per assegnare sottoattività agli agenti elencati di seguito.

- FlightBooking: per prenotare voli e fornire informazioni sui voli
- HotelBooking: per prenotare hotel e fornire informazioni sugli hotel
- CarRental: per prenotare auto e fornire informazioni sul noleggio
- ActivitiesBooking: per prenotare attività e fornire informazioni sulle attività
- DestinationInfo: per fornire informazioni sulle destinazioni
- DefaultAgent: per gestire richieste generiche

## Output previsto

Quando esegui l'agente con una richiesta di pianificazione di un viaggio, analizzerà la richiesta e genererà un piano strutturato con le assegnazioni di attività appropriate ad agenti specializzati, formattato come JSON conforme allo schema TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->