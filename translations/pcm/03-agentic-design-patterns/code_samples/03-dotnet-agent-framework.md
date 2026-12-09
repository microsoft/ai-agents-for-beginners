# 🎨 Design Pattern wey Agent dey Use wit Microsoft Foundry (Responses API) (.NET)

## 📋 Wetin You Go Learn

Dis example dey show professional design pattern dem for build smart agent dem wit Microsoft Agent Framework for .NET, wey connect wit Microsoft Foundry (Responses API). You go learn professional pattern dem and architecture approach dem wey go make agent dem ready for production, easy to maintain, and able to grow.

### Enterprise Design Pattern Dem

- 🏭 **Factory Pattern**: Standard way to create agent dem wit dependency injection
- 🔧 **Builder Pattern**: Easy way to configure and set up agent dem
- 🧵 **Thread-Safe Pattern Dem**: Manage conversation dem wey dey happen at the same time
- 📋 **Repository Pattern**: Arrange tool dem and wetin dem fit do

## 🎯 Special Architecture Benefit for .NET

### Enterprise Feature Dem

- **Strong Typing**: Check code as you dey compile am and support IntelliSense
- **Dependency Injection**: E dey work wit built-in DI container
- **Configuration Management**: IConfiguration and Options pattern dem
- **Async/Await**: Full support for asynchronous programming

### Pattern Dem Wey Ready for Production

- **Logging Integration**: ILogger and structured logging support
- **Health Checks**: Monitoring and diagnostics wey dey inside already
- **Configuration Validation**: Strong typing wit data annotation dem
- **Error Handling**: Manage exception dem in organized way

## 🔧 Technical Architecture

### Main .NET Component Dem

- **Microsoft.Extensions.AI**: One set of AI service abstraction dem
- **Microsoft.Agents.AI**: Enterprise framework to arrange how agent dem work
- **Microsoft Foundry (Responses API)**: Pattern dem for API client wey dey perform well
- **Configuration System**: appsettings.json and environment connection

### How Dem Use Design Pattern

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Enterprise Pattern Dem Wey Dis Show

### 1. **Creational Pattern Dem**

- **Agent Factory**: One place to create agent dem wit consistent configuration
- **Builder Pattern**: Fluent API to configure agent dem wey get plenty detail
- **Singleton Pattern**: Manage shared resource dem and configuration
- **Dependency Injection**: Loose coupling and easy testing

### 2. **Behavioral Pattern Dem**

- **Strategy Pattern**: Different strategy dem wey you fit swap to run tool dem
- **Command Pattern**: Agent work wey dey packaged and fit undo or redo
- **Observer Pattern**: Manage agent life cycle wit event dem
- **Template Method**: Standard way to run agent workflow dem

### 3. **Structural Pattern Dem**

- **Adapter Pattern**: Microsoft Foundry (Responses API) connection layer
- **Decorator Pattern**: Make agent fit do more thing
- **Facade Pattern**: Make agent interaction interface dem simple
- **Proxy Pattern**: Load and cache things only when dem need am, to improve performance

## 📚 .NET Design Principle Dem

### SOLID Principle Dem

- **Single Responsibility**: Each component get one clear work
- **Open/Closed**: You fit add new thing without changing wetin don dey
- **Liskov Substitution**: Tool implementation dem wey dey use interface
- **Interface Segregation**: Interface dem wey focus on related thing
- **Dependency Inversion**: Depend on abstraction, no be concrete thing

### Clean Architecture

- **Domain Layer**: Main agent and tool abstraction dem
- **Application Layer**: How agent dem dey arranged and workflow dem
- **Infrastructure Layer**: Microsoft Foundry (Responses API) connection and outside service dem
- **Presentation Layer**: How user dey interact and how response dem dey arranged

## 🔒 Enterprise Matter Dem

### Security

- **Credential Management**: Handle API key dem securely wit IConfiguration
- **Input Validation**: Strong typing and data annotation validation
- **Output Sanitization**: Process and filter response dem securely
- **Audit Logging**: Track operation dem well-well

### Performance

- **Async Pattern Dem**: I/O operation dem wey no dey block
- **Connection Pooling**: Manage HTTP client dem well
- **Caching**: Cache response dem to improve performance
- **Resource Management**: Dispose and clean up things the right way

### Scalability

- **Thread Safety**: Support agent dem wey dey run at the same time
- **Resource Pooling**: Use resource dem well
- **Load Management**: Control request rate and handle backpressure
- **Monitoring**: Performance measurement and health check dem

## 🚀 Put Am for Production

- **Configuration Management**: Settings for different environment dem
- **Logging Strategy**: Structured logging wit correlation ID dem
- **Error Handling**: Handle exception dem everywhere and recover well
- **Monitoring**: Application insights and performance counter dem
- **Testing**: Unit test dem, integration test dem, and load testing pattern dem

You ready to build smart agent dem wey fit work for enterprise wit .NET? Make we design something wey strong! 🏢✨

## 🚀 How to Start

The agent dem for dis sample dey run inside the process. Dem dey call the project Responses API to make the model inference; dem no be agent version dem wey register for Foundry. The SDK package versions wey dem pin mark some Responses and tool type dem as experimental; the examples dey opt in to those diagnostics directly.

### Wetin You Need First

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) or newer
- One [Azure subscription](https://azure.microsoft.com/free/) wey get Microsoft Foundry project and model deployment wey fit use Responses
- The [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — sign in wit `az login`

### Environment Variable Dem Wey You Need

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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Or use the dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Check [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) to see the complete code.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->