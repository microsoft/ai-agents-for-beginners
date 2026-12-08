# 🔍 Make We Explore Microsoft Agent Framework - Basic Agent (.NET)

## 📋 Wetin You Go Learn

Dis example dey explore di basic ideas of Microsoft Agent Framework through one basic agent wey dem build for .NET. You go learn di main agentic patterns and understand how intelligent agents dey work under di hood using C# and di .NET ecosystem.

### Wetin You Go Discover

- 🏗️ **Agent Architecture**: Understand di basic structure of AI agents for .NET
- 🛠️ **Tool Integration**: How agents dey use external functions to add more abilities  
- 💬 **Conversation Flow**: Manage conversation wey get many turns and context with session management
- 🔧 **Configuration Patterns**: Better ways to set up and manage agents for .NET

## 🎯 Main Ideas Wey Dis Example Cover

### Agentic Framework Principles

- **Autonomy**: How agents dey make their own decisions using .NET AI abstractions
- **Reactivity**: Respond to changes for di environment and wetin users input
- **Proactivity**: Take initiative based on goals and context
- **Social Ability**: Communicate with natural language through agent sessions

### Technical Components

- **AIAgent**: Main agent orchestration and conversation management (.NET)
- **Tool Functions**: Add more agent abilities with C# methods and attributes
- **Microsoft Foundry Integration**: Use language models through Microsoft Foundry Responses API
- **Secure Configuration**: Manage endpoints based on environment

## 🔧 Technical Stack

### Main Technologies

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) integration
- Azure.AI.Projects client patterns
- Configuration based on di process environment

### Wetin Agent Fit Do

- Understand and generate natural language
- Call functions and use tools with C# attributes
- Give responses wey understand context with conversation sessions
- Architecture wey fit grow, with dependency injection patterns

## 📚 Framework Comparison

Dis example show how Microsoft Agent Framework dey work compared to other agentic frameworks:

| Feature | Microsoft Agent Framework | Other Frameworks |
|---------|-------------------------|------------------|
| **Integration** | E dey work naturally with Microsoft ecosystem | Compatibility dey different |
| **Simplicity** | Clean, easy-to-understand API | Setup dey often complex |
| **Extensibility** | Easy to add tools | E depend on di framework |
| **Enterprise Ready** | Dem build am for production | E dey different from framework to framework |

## 🚀 How to Start

Di agents for dis sample dey run inside di process. Dem dey call di project Responses API to make model predictions; dem no be registered agent versions for Foundry. Di SDK packages wey dem pin mark some Responses and tool types as experimental; di examples choose to opt in to those diagnostics directly.

### Wetin You Need Before You Start

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) or newer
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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Or use di dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

See [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) to see di complete code.

## 🎓 Main Things to Remember

1. **Agent Architecture**: Microsoft Agent Framework give clean, type-safe way to build AI agents for .NET
2. **Tool Integration**: Functions wey get `[Description]` attributes become tools wey di agent fit use
3. **Conversation Context**: Session management make conversation fit get many turns and still remember all di context
4. **Configuration Management**: Environment variables and secure credential handling follow .NET best practices
5. **Microsoft Foundry Responses API**: Di agent dey use Microsoft Foundry Responses API through Azure.AI.Projects SDK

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