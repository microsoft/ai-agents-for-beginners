# 🎯 Planning & Design Patterns with Microsoft Foundry (Responses API) (.NET)

## 📋 Learning Objectives

This notebook demonstrates enterprise-grade planning and design patterns for building intelligent agents using the Microsoft Agent Framework in .NET with Microsoft Foundry (Responses API). You'll learn to create agents that can decompose complex problems, plan multi-step solutions, and execute sophisticated workflows with .NET's enterprise features.

## ⚙️ Prerequisites & Setup

The agents in this sample run in process. They call the project Responses API for model inference; they are not registered agent versions in Foundry. The pinned SDK packages mark some Responses and tool types experimental; the examples opt in to those diagnostics explicitly.

**Development Environment:**
- .NET 10 SDK or higher
- Visual Studio with .NET 10 support or VS Code with the C# extension
- An Azure subscription with a Microsoft Foundry project and a Responses-capable model deployment
- The Azure CLI — sign in with `az login`

**Required Dependencies:**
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

## Running the Code

This lesson includes a .NET Single File App implementation. To run it:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Or use the dotnet run command:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Code Implementation

The complete implementation is available in `07-dotnet-agent-framework.cs`, which demonstrates:

- Loading environment configuration with DotNetEnv
- Configuring the Microsoft Foundry client and creating an AI agent using `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Defining structured data models (Plan and TravelPlan) with JSON serialization
- Creating an AI agent with structured output using JSON schema
- Executing planning requests with type-safe responses

## Key Concepts

### Structured Planning with Type-Safe Models

The agent uses C# classes to define the structure of planning outputs:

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

The agent is configured to return responses matching the TravelPlan schema:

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

The planner receives its routing instructions through `ChatOptions.Instructions` and uses them to assign subtasks to the agents listed below.

- FlightBooking: For booking flights and providing flight information
- HotelBooking: For booking hotels and providing hotel information
- CarRental: For booking cars and providing car rental information
- ActivitiesBooking: For booking activities and providing activity information
- DestinationInfo: For providing information about destinations
- DefaultAgent: For handling general requests

## Expected Output

When you run the agent with a travel planning request, it will analyze the request and generate a structured plan with appropriate task assignments to specialized agents, formatted as JSON conforming to the TravelPlan schema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->