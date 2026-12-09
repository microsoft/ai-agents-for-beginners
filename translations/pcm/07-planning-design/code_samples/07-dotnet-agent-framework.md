# 🎯 Planing & Design Patterns wit Microsoft Foundry (Responses API) (.NET)

## 📋 Wetin You Go Learn

Dis notebook dey show enterprise-level planing and design patterns wey you fit use build intelligent agents wit Microsoft Agent Framework for .NET and Microsoft Foundry (Responses API). You go learn how to create agents wey fit break complex problems into smaller parts, plan solutions wey get plenty steps, and carry out sophisticated workflows wit .NET enterprise features.

## ⚙️ Wetin You Need & Setup

The agents for dis sample dey run inside di process. Dem dey call di project Responses API to infer model results; dem no be agent versions wey register for Foundry. Some Responses and tool types for di SDK packages wey get fixed versions dey marked as experimental; di examples explicitly opt in to those diagnostics.

**Development Environment:**
- .NET 10 SDK or higher
- Visual Studio wey support .NET 10 or VS Code wit C# extension
- Azure subscription wey get Microsoft Foundry project and model deployment wey support Responses
- Azure CLI — sign in wit `az login`

**Dependencies Wey You Need:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Environment Configuration (.env file):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## How to Run the Code

Dis lesson get .NET Single File App implementation. To run am:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Or use di dotnet run command:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Code Implementation

You fit see di complete implementation for `07-dotnet-agent-framework.cs`, wey dey show:

- How to load environment configuration wit DotNetEnv
- How to configure Microsoft Foundry client and create AI agent wit `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- How to define structured data models (Plan and TravelPlan) wit JSON serialization
- How to create AI agent wey dey use JSON schema for structured output
- How to carry out planning requests wit type-safe responses

## Important Ideas

### Structured Planning wit Type-Safe Models

Di agent dey use C# classes to define di structure of planning outputs:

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

### JSON Schema for Structured Outputs

Dem configure di agent to return responses wey match di TravelPlan schema:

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

### Instructions for Planning Agent

Di planner dey get instructions on how to route requests through `ChatOptions.Instructions`, and e dey use dem assign subtasks to di agents wey dey list below.

- FlightBooking: For booking flights and giving flight information
- HotelBooking: For booking hotels and giving hotel information
- CarRental: For booking cars and giving car rental information
- ActivitiesBooking: For booking activities and giving activity information
- DestinationInfo: For giving information about destinations
- DefaultAgent: For handling general requests

## Wetin You Go See

When you run di agent wit travel planning request, e go analyze di request and create structured plan wey assign tasks to di correct specialized agents, formatted as JSON wey follow di TravelPlan schema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->