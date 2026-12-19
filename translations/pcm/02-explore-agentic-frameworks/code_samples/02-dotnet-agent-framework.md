# 🔍 Tọ Explore Microsoft Agent Framework - Basic Agent (.NET)

## 📋 Wetin You Go Learn

Dis example dey explore di basic concepts of Microsoft Agent Framework tru one basic agent implementation for .NET. You go learn core agentic patterns and sabi how intelligent agents dey work under di hood using C# and di .NET ecosystem.

### Wetin You Go Discover

- 🏗️ **Agent Architecture**: Sabi di basic structure of AI agents for .NET
- 🛠️ **Tool Integration**: How agents dey use external functions to add more capabilities  
- 💬 **Conversation Flow**: How to manage conversations wey get many turns and context wit session management
- 🔧 **Configuration Patterns**: Best practices to set up and manage agents for .NET

## 🎯 Key Concepts Wey Dis Example Cover

### Agentic Framework Principles

- **Autonomy**: How agents dey make decisions by demself using .NET AI abstractions
- **Reactivity**: Responding to changes for di environment and wetin users input
- **Proactivity**: Taking initiative based on goals and context
- **Social Ability**: Interacting through natural language wit agent sessions

### Technical Components

- **AIAgent**: Main agent orchestration and conversation management (.NET)
- **Tool Functions**: Adding more agent capabilities wit C# methods and attributes
- **Microsoft Foundry Integration**: Using language models through Microsoft Foundry Responses API
- **Secure Configuration**: Managing endpoints based on environment

## 🔧 Technical Stack

### Core Technologies

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) integration
- Azure.AI.Projects client patterns
- Configuration wey dey use values from di process environment

### Agent Capabilities

- Understanding and generating natural language
- Function calling and tool use wit C# attributes
- Responses wey understand context wit conversation sessions
- Architecture wey you fit extend using dependency injection patterns

## 📚 Framework Comparison

Dis example show how di Microsoft Agent Framework approach dey compare wit other agentic frameworks:

| Feature | Microsoft Agent Framework | Other Frameworks |
|---------|-------------------------|------------------|
| **Integration** | Native Microsoft ecosystem | Compatibility dey vary |
| **Simplicity** | Clean, easy-to-understand API | Setup often dey complex |
| **Extensibility** | Easy tool integration | E dey depend on di framework |
| **Ready for Enterprise** | Dem build am for production | E dey vary from one framework to another |

## 🚀 How to Start

Di agents for dis sample dey run inside di process. Dem dey call di project Responses API for model inference; dem no be agent versions wey dem register for Foundry. Some Responses and tool types for di pinned SDK packages dey experimental; di examples explicitly opt in to those diagnostics.

### Wetin You Need First

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) or newer
- One [Azure subscription](https://azure.microsoft.com/free/) wey get Microsoft Foundry project and model deployment wey support Responses
- Di [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — sign in wit `az login`

### Environment Variables Wey You Must Set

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

See [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) for di complete code.

## 🎓 Main Tings to Remember

1. **Agent Architecture**: Microsoft Agent Framework dey provide one clean, type-safe way to build AI agents for .NET
2. **Tool Integration**: Functions wey get `[Description]` attributes fit become tools wey di agent go use
3. **Conversation Context**: Session management dey make conversations wey get many turns possible, wit full context awareness
4. **Configuration Management**: Environment variables and secure credential handling dey follow .NET best practices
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