# 🔍 Exploring Microsoft Agent Framework - Basic Agent (.NET)

## 📋 Learning Objectives

This example explores the fundamental concepts of the Microsoft Agent Framework through a basic agent implementation in .NET. You'll learn core agentic patterns and understand how intelligent agents work under the hood using C# and the .NET ecosystem.

### What You'll Discover

- 🏗️ **Agent Architecture**: Understanding the basic structure of AI agents in .NET
- 🛠️ **Tool Integration**: How agents use external functions to extend capabilities  
- 💬 **Conversation Flow**: Managing multi-turn conversations and context with session management
- 🔧 **Configuration Patterns**: Best practices for agent setup and management in .NET

## 🎯 Key Concepts Covered

### Agentic Framework Principles

- **Autonomy**: How agents make independent decisions using .NET AI abstractions
- **Reactivity**: Responding to environmental changes and user inputs
- **Proactivity**: Taking initiative based on goals and context
- **Social Ability**: Interacting through natural language with agent sessions

### Technical Components

- **AIAgent**: Core agent orchestration and conversation management (.NET)
- **Tool Functions**: Extending agent capabilities with C# methods and attributes
- **Microsoft Foundry Integration**: Leveraging language models through the Microsoft Foundry Responses API
- **Secure Configuration**: Environment-based endpoint management

## 🔧 Technical Stack

### Core Technologies

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) integration
- Azure.AI.Projects client patterns
- Environment-based configuration from the process environment

### Agent Capabilities

- Natural language understanding and generation
- Function calling and tool usage with C# attributes
- Context-aware responses with conversation sessions
- Extensible architecture with dependency injection patterns

## 📚 Framework Comparison

This example demonstrates the Microsoft Agent Framework approach compared to other agentic frameworks:

| Feature | Microsoft Agent Framework | Other Frameworks |
|---------|-------------------------|------------------|
| **Integration** | Native Microsoft ecosystem | Varied compatibility |
| **Simplicity** | Clean, intuitive API | Often complex setup |
| **Extensibility** | Easy tool integration | Framework-dependent |
| **Enterprise Ready** | Built for production | Varies by framework |

## 🚀 Getting Started

The agents in this sample run in process. They call the project Responses API for model inference; they are not registered agent versions in Foundry. The pinned SDK packages mark some Responses and tool types experimental; the examples opt in to those diagnostics explicitly.

### Prerequisites

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) or higher
- An [Azure subscription](https://azure.microsoft.com/free/) with a Microsoft Foundry project and a Responses-capable model deployment
- The [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — sign in with `az login`

### Required Environment Variables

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Or using the dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

See [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) for the complete code.

## 🎓 Key Takeaways

1. **Agent Architecture**: The Microsoft Agent Framework provides a clean, type-safe approach to building AI agents in .NET
2. **Tool Integration**: Functions decorated with `[Description]` attributes become available tools for the agent
3. **Conversation Context**: Session management enables multi-turn conversations with full context awareness
4. **Configuration Management**: Environment variables and secure credential handling follow .NET best practices
5. **Microsoft Foundry Responses API**: The agent uses the Microsoft Foundry Responses API through the Azure.AI.Projects SDK

## 🔗 Additional Resources

- [Microsoft Agent Framework Documentation](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->