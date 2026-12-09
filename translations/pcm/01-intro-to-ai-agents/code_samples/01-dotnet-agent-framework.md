# 🌍 AI Travel Agent wit Microsoft Agent Framework (.NET)

## 📋 Scenario Overview

Dis example dey show how to build smart travel planning agent wey dey use Microsoft Agent Framework for .NET. Di agent fit automatically create personal day-trip plans for random places around di world.

### Main Things Wey E Fit Do:

- 🎲 **Choose Random Place**: E dey use custom tool to choose holiday places
- 🗺️ **Smart Trip Planning**: E dey create detailed plans for each day
- 🔄 **Real-time Streaming**: E support both quick and streaming responses
- 🛠️ **Custom Tool Integration**: E dey show how to add more abilities to agent

## 🔧 Technical Architecture

### Main Technologies

- **Microsoft Agent Framework**: Di latest .NET implementation for AI agent development
- **Microsoft Foundry (Responses API)**: E dey use Microsoft Foundry Responses API for model inference
- **Azure Identity**: Secure sign-in through `AzureCliCredential` (`az login`)
- **Secure Configuration**: Environment-based endpoint management

### Main Components

1. **AIAgent**: Di main agent orchestrator wey dey handle conversation flow
2. **Custom Tools**: `GetRandomDestination()` function wey agent fit use
3. **Responses Client**: Conversation interface wey dey use Microsoft Foundry Responses
4. **Streaming Support**: E fit generate responses in real time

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

Di agents for dis sample dey run inside di process. Dem dey call di project Responses API for model inference; dem no be registered agent versions for Foundry. Di SDK packages wey dem pin dey mark some Responses and tool types as experimental; di examples dey opt in to those diagnostics directly.

### Wetin You Need

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) or higher
- One [Azure subscription](https://azure.microsoft.com/free/) wey get Microsoft Foundry project and model deployment wey fit use Responses
- Di [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — sign in with `az login`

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

To run di code example,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Or use di dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

See [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) to see di complete code.

## 🎓 Main Lessons

1. **Agent Architecture**: Microsoft Agent Framework dey provide clean, type-safe way to build AI agents for .NET
2. **Tool Integration**: Functions wey get `[Description]` attributes dey become tools wey agent fit use
3. **Configuration Management**: Environment variables and secure credential handling dey follow .NET best practices
4. **Microsoft Foundry Responses API**: Di agent dey use Microsoft Foundry Responses API through Azure.AI.Projects SDK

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