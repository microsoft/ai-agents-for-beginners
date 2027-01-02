# 🎯 Planning & Design Patterns wit Microsoft Foundry (Responses API) (.NET)

## 📋 Wetin You Go Learn

Dis notebook dey show enterprise-grade planning and design patterns to build smart agents wit Microsoft Agent Framework for .NET and Microsoft Foundry (Responses API). You go learn how to create agents wey fit break complex problems into smaller parts, plan solutions wey get many steps, and run sophisticated workflows wit .NET enterprise features.

## ⚙️ Wetin You Need & Setup

Di agents for dis sample dey run inside di process. Dem dey call di project Responses API for model inference; dem no be agent versions wey dem register for Foundry. Di pinned SDK packages mark some Responses and tool types as experimental; di examples dey opt in to dose diagnostics directly.

**Development Environment:**
- .NET 10 SDK or higher
- Visual Studio wey support .NET 10 or VS Code wit C# extension
- Azure subscription wey get Microsoft Foundry project and Responses-capable model deployment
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

## How to Run Di Code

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

Di complete implementation dey available for `07-dotnet-agent-framework.cs`, wey dey show:

- Loading environment configuration wit DotNetEnv
- Configuring di Microsoft Foundry client and creating AI agent wey dey use `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Defining structured data models (Plan and TravelPlan) wit JSON serialization
- Creating AI agent wit structured output wey dey use JSON schema
- Running planning requests wit type-safe responses

## Main Ideas

### Structured Planning wit Type-Safe Models

Di agent dey use C# classes to define how planning outputs go take look:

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

### Planning Agent Instructions

Di planner dey get im routing instructions through `ChatOptions.Instructions` and e dey use dem assign subtasks to di agents wey dey listed below.

- FlightBooking: To book flights and provide flight information
- HotelBooking: To book hotels and provide hotel information
- CarRental: To book cars and provide car rental information
- ActivitiesBooking: To book activities and provide activity information
- DestinationInfo: To provide information about destinations
- DefaultAgent: To handle general requests

## Wetin You Fit Expect

When you run di agent wit travel planning request, e go analyze di request and generate structured plan wit suitable task assignments to specialized agents, formatted as JSON wey follow di TravelPlan schema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->