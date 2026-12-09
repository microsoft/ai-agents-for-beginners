# 🛠️ Advanced Tool Use wit Microsoft Foundry (Responses API) (.NET)

## 📋 Wetin You Go Learn

Dis notebook dey show enterprise-level tool integration patterns wey dey use Microsoft Agent Framework for .NET wit Microsoft Foundry (Responses API). You go learn how to build sophisticated agents wey get plenty specialized tools, dey use C# strong typing and .NET enterprise features.

### Advanced Tool Skills Wey You Go Master

- 🔧 **Multi-Tool Architecture**: How to build agents wey get plenty specialized abilities
- 🎯 **Type-Safe Tool Execution**: How to use C# compile-time validation
- 📊 **Enterprise Tool Patterns**: Tool design and error handling wey ready for production
- 🔗 **Tool Composition**: How to join tools together for complex business workflows

## 🎯 Benefits of .NET Tool Architecture

### Enterprise Tool Features

- **Compile-Time Validation**: Strong typing dey make sure say tool parameters correct
- **Dependency Injection**: IoC container integration to manage tools
- **Async/Await Patterns**: Tool execution wey no dey block, wit proper resource management
- **Structured Logging**: Logging integration wey dey inside to monitor tool execution

### Patterns Wey Ready for Production

- **Exception Handling**: Complete error management wit typed exceptions
- **Resource Management**: Proper disposal patterns and memory management
- **Performance Monitoring**: Metrics and performance counters wey dey inside
- **Configuration Management**: Type-safe configuration wey get validation

## 🔧 Technical Architecture

### Main .NET Tool Components

- **Microsoft.Extensions.AI**: Unified tool abstraction layer
- **Microsoft.Agents.AI**: Enterprise-level tool orchestration
- **Microsoft Foundry (Responses API)**: High-performance API client wey get connection pooling

### Tool Execution Pipeline

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Tool Categories & Patterns

### 1. **Data Processing Tools**

- **Input Validation**: Strong typing wey get data annotations
- **Transform Operations**: Type-safe data conversion and formatting
- **Business Logic**: Domain-specific calculation and analysis tools
- **Output Formatting**: How to generate structured responses

### 2. **Integration Tools** 

- **API Connectors**: RESTful service integration wit HttpClient
- **Database Tools**: Entity Framework integration for data access
- **File Operations**: Secure file system operations wey get validation
- **External Services**: Patterns for third-party service integration

### 3. **Utility Tools**

- **Text Processing**: String manipulation and formatting utilities
- **Date/Time Operations**: Culture-aware date/time calculations
- **Mathematical Tools**: Precise calculations and statistical operations
- **Validation Tools**: Business rule validation and data verification

You ready to build enterprise-level agents wey get powerful, type-safe tool abilities for .NET? Make we design some professional-level solutions! 🏢⚡

## 🚀 How to Start

The agents for dis sample dey run inside the process. Dem dey call the project Responses API for model inference; dem no be agent versions wey dem register for Foundry. The SDK packages wey get pinned versions mark some Responses and tool types as experimental; the examples opt in to those diagnostics directly.

### Wetin You Need Before You Start

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) or higher
- An [Azure subscription](https://azure.microsoft.com/free/) wey get Microsoft Foundry project and a model deployment wey fit use Responses
- The [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — sign in wit `az login`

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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Or use the dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

See [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) for all the code.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->