# 🌍 AI Travel Agent wey use Microsoft Agent Framework (.NET)

## 📋 Scenario Overview

Dis example show how to build smart travel-planning agent wey dey use Microsoft Agent Framework for .NET. The agent fit automatically create personalized day-trip plans for random destinations around the world.

### Wetin E Fit Do:

- 🎲 **Choose Random Destination**: E dey use custom tool to pick holiday spots
- 🗺️ **Plan Trip Intelligently**: E dey create detailed itinerary for each day
- 🔄 **Stream Responses Live**: E support both instant and streaming responses
- 🛠️ **Connect Custom Tools**: E show how to add more abilities to the agent

## 🔧 Technical Architecture

### Main Technologies

- **Microsoft Agent Framework**: The latest .NET implementation for developing AI agents
- **Microsoft Foundry (Responses API)**: E dey use Microsoft Foundry Responses API to run model inference
- **Azure Identity**: Sign in securely through `AzureCliCredential` (`az login`)
- **Secure Configuration**: Manage endpoints based on environment

### Main Components

1. **AIAgent**: The main agent coordinator wey dey manage how conversation flow
2. **Custom Tools**: `GetRandomDestination()` function wey the agent fit use
3. **Responses Client**: Conversation interface wey dey use Microsoft Foundry Responses
4. **Streaming Support**: Ability to generate responses live

### Integration Pattern

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 How to Start

The agents for dis sample dey run inside the process. Dem dey call the project Responses API to run model inference; dem no be registered agent versions for Foundry. The SDK packages wey get pinned versions mark some Responses and tool types as experimental; the examples explicitly opt in to those diagnostics.

### Wetin You Need First

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) or newer
- An [Azure subscription](https://azure.microsoft.com/free/) wey get Microsoft Foundry project and Responses-capable model deployment
- The [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — sign in with `az login`

### Environment Variables Wey You Need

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

### Sample Code

To run the code example,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Or use the dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

See [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) to see the complete code.

## 🎓 Main Things to Remember

1. **Agent Architecture**: Microsoft Agent Framework dey provide clean, type-safe way to build AI agents for .NET
2. **Tool Integration**: Functions wey dem decorate with `[Description]` attributes go become tools wey the agent fit use
3. **Configuration Management**: Environment variables and secure credential handling dey follow .NET best practices
4. **Microsoft Foundry Responses API**: The agent dey use Microsoft Foundry Responses API through the Azure.AI.Projects SDK

## 🔗 More Resources

- [Microsoft Agent Framework Documentation](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->