# 🎯 Planning & Design Patterns wit Azure OpenAI (Responses API) (.NET)

## 📋 Wetin You Go Learn

Dis notebook dey show how to plan and design beta beta system for build smart agents wey dey use Microsoft Agent Framework inside .NET with Azure OpenAI (Responses API). You go sabi how to make agents wey fit break down hard wahala, plan step by step solution, plus run correct koko workflow with .NET enterprise features.

## ⚙️ Wetin You Need & How To Setup

**Wetin You Need for Development:**
- .NET 9.0 SDK or any beta version wey pass am
- Visual Studio 2022 or VS Code wey get C# extension
- An Azure subscription wey get Azure OpenAI resource and model deployment
- The Azure CLI — make sure you sign in with `az login`

**Dependencies wey dem need:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Environment Setup (.env file):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## How To Run The Code

Dis lesson get .NET Single File App implementation. To run am:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Or you fit use dotnet run command:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## How We Take Do The Code

Full implementation dey for `07-dotnet-agent-framework.cs`, wey dey show:

- How to load environment setup with DotNetEnv
- How to configure Azure OpenAI client and create AI agent with `GetChatClient().AsAIAgent()`
- How to define structured data models (Plan and TravelPlan) with JSON serialization
- How to create AI agent wey get structured output using JSON schema
- How to run planning requests wey get type-safe responses

## Important Concepts

### Structured Planning wit Type-Safe Models

The agent dey use C# classes to define how planning outputs go be:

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

### JSON Schema Wey Dey Arrange Di Output

Agent dey configured to return response wey follow TravelPlan schema:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan)),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Planning Agent Instructions

Planner dey get im routing instructions through `ChatOptions.Instructions` and e go use am to divide small small task to agents wey dem list below.

- FlightBooking: For booking flights and giving flight info
- HotelBooking: For booking hotels and giving hotel info
- CarRental: For booking car and giving car rental info
- ActivitiesBooking: For booking activities and giving activity info
- DestinationInfo: For giving information about destinations
- DefaultAgent: For handling general request dem

## Wetin You Fit Expect Make E Show

When you run the agent with travel planning request, e go check the request well well, then e go generate structured plan with correct task assignment to specialized agents, wey go format as JSON wey match the TravelPlan schema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->