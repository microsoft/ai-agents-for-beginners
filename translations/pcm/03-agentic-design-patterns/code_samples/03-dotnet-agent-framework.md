# 🎨 Agentic Design Patterns wey use Microsoft Foundry (Responses API) (.NET)

## 📋 Wetin You Go Learn

Dis example dey show enterprise-grade design patterns for building intelligent agents wit Microsoft Agent Framework for .NET and Microsoft Foundry (Responses API) integration. You go learn professional patterns and architecture approaches wey make agents ready for production, easy to maintain, and able to scale.

### Enterprise Design Patterns

- 🏭 **Factory Pattern**: Standard way to create agents wit dependency injection
- 🔧 **Builder Pattern**: Fluent configuration and setup for agents
- 🧵 **Thread-Safe Patterns**: Managing conversations wey happen at di same time
- 📋 **Repository Pattern**: Organized way to manage tools and capabilities

## 🎯 Architecture Benefits Weh .NET Get

### Enterprise Features

- **Strong Typing**: Validation during compile time and IntelliSense support
- **Dependency Injection**: Built-in integration wit DI container
- **Configuration Management**: IConfiguration and Options patterns
- **Async/Await**: Full support for asynchronous programming

### Patterns Wey Ready for Production

- **Logging Integration**: ILogger and structured logging support
- **Health Checks**: Built-in monitoring and diagnostics
- **Configuration Validation**: Strong typing wit data annotations
- **Error Handling**: Structured way to manage exceptions

## 🔧 Technical Architecture

### Main .NET Components

- **Microsoft.Extensions.AI**: Unified abstractions for AI services
- **Microsoft.Agents.AI**: Enterprise framework for agent orchestration
- **Microsoft Foundry (Responses API)**: High-performance patterns for API clients
- **Configuration System**: appsettings.json and environment integration

### How to Implement Design Patterns

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Enterprise Patterns Wey Dis Example Show

### 1. **Creational Patterns**

- **Agent Factory**: Centralized way to create agents wit consistent configuration
- **Builder Pattern**: Fluent API for complex agent configuration
- **Singleton Pattern**: Shared resources and configuration management
- **Dependency Injection**: Loose coupling and easy testing

### 2. **Behavioral Patterns**

- **Strategy Pattern**: Strategies for running tools wey you fit change
- **Command Pattern**: Agent operations wey dey encapsulated and fit undo/redo
- **Observer Pattern**: Event-driven way to manage agent lifecycle
- **Template Method**: Standard workflows for running agents

### 3. **Structural Patterns**

- **Adapter Pattern**: Microsoft Foundry (Responses API) integration layer
- **Decorator Pattern**: Adding more capabilities to agents
- **Facade Pattern**: Simplified interfaces for interacting wit agents
- **Proxy Pattern**: Lazy loading and caching to improve performance

## 📚 .NET Design Principles

### SOLID Principles

- **Single Responsibility**: Each component get one clear purpose
- **Open/Closed**: You fit extend am without modifying am
- **Liskov Substitution**: Tool implementations wey dey use interfaces
- **Interface Segregation**: Interfaces wey focus on one thing and work well together
- **Dependency Inversion**: Depend on abstractions, no be concrete implementations

### Clean Architecture

- **Domain Layer**: Core abstractions for agents and tools
- **Application Layer**: Agent orchestration and workflows
- **Infrastructure Layer**: Microsoft Foundry (Responses API) integration and external services
- **Presentation Layer**: User interaction and response formatting

## 🔒 Things Enterprise Need to Consider

### Security

- **Credential Management**: Secure way to handle API keys wit IConfiguration
- **Input Validation**: Strong typing and validation wit data annotations
- **Output Sanitization**: Secure processing and filtering of responses
- **Audit Logging**: Full tracking of operations

### Performance

- **Async Patterns**: Non-blocking I/O operations
- **Connection Pooling**: Efficient management of HTTP clients
- **Caching**: Cache responses to improve performance
- **Resource Management**: Correct way to dispose and clean up

### Scalability

- **Thread Safety**: Support for running agents concurrently
- **Resource Pooling**: Efficient use of resources
- **Load Management**: Rate limiting and backpressure handling
- **Monitoring**: Performance metrics and health checks

## 🚀 Deployment to Production

- **Configuration Management**: Settings wey dey specific to each environment
- **Logging Strategy**: Structured logging wit correlation IDs
- **Error Handling**: Global exception handling wit proper recovery
- **Monitoring**: Application insights and performance counters
- **Testing**: Patterns for unit tests, integration tests, and load testing

You ready to build intelligent agents wey get enterprise-grade quality wit .NET? Make we design something strong! 🏢✨

## 🚀 How to Start

Di agents for dis sample dey run inside di process. Dem dey call di project Responses API to infer models; dem no be agent versions wey dey registered for Foundry. Some Responses and tool types for di pinned SDK packages dey marked experimental; di examples explicitly opt in to those diagnostics.

### Wetin You Need First

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) or higher
- One [Azure subscription](https://azure.microsoft.com/free/) wit a Microsoft Foundry project and a model deployment wey fit use Responses
- Di [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — sign in wit `az login`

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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Or use di dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

See [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) for di complete code.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->