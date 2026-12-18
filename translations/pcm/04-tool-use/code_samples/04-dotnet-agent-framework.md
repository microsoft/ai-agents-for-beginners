# 🛠️ Advanced Tool Use wit Microsoft Foundry (Responses API) (.NET)

## 📋 Wetin You Go Learn

Dis notebook dey show enterprise-grade tool integration patterns wey dey use Microsoft Agent Framework for .NET wit Microsoft Foundry (Responses API). You go learn how to build advanced agents wit plenty specialized tools, as you dey use C#'s strong typing and .NET enterprise features.

### Advanced Tool Capabilities Wey You Go Master

- 🔧 **Multi-Tool Architecture**: Building agents wey get plenty specialized abilities
- 🎯 **Type-Safe Tool Execution**: Using C#'s compile-time validation
- 📊 **Enterprise Tool Patterns**: Tool design wey ready for production and error handling
- 🔗 **Tool Composition**: Combining tools for complex business workflows

## 🎯 Benefits of .NET Tool Architecture

### Enterprise Tool Features

- **Compile-Time Validation**: Strong typing dey make sure say tool parameters correct
- **Dependency Injection**: IoC container integration for managing tools
- **Async/Await Patterns**: Tool execution wey no dey block, wit correct resource management
- **Structured Logging**: Logging integration wey dey inside for monitoring tool execution

### Patterns Wey Ready for Production

- **Exception Handling**: Full error management wit typed exceptions
- **Resource Management**: Correct disposal patterns and memory management
- **Performance Monitoring**: Metrics and performance counters wey dey inside
- **Configuration Management**: Type-safe configuration wit validation

## 🔧 Technical Architecture

### Main .NET Tool Components

- **Microsoft.Extensions.AI**: Unified tool abstraction layer
- **Microsoft.Agents.AI**: Enterprise-grade tool orchestration
- **Microsoft Foundry (Responses API)**: High-performance API client wit connection pooling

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

- **Input Validation**: Strong typing wit data annotations
- **Transform Operations**: Type-safe data conversion and formatting
- **Business Logic**: Calculation and analysis tools wey dey specific to the domain
- **Output Formatting**: Structured response generation

### 2. **Integration Tools** 

- **API Connectors**: RESTful service integration wit HttpClient
- **Database Tools**: Entity Framework integration for data access
- **File Operations**: Secure file system operations wit validation
- **External Services**: Patterns for third-party service integration

### 3. **Utility Tools**

- **Text Processing**: String manipulation and formatting utilities
- **Date/Time Operations**: Date calculations wey dey follow culture settings/time calculations
- **Mathematical Tools**: Precise calculations and statistical operations
- **Validation Tools**: Business rule validation and data verification

You ready to build enterprise-grade agents wit powerful, type-safe tool abilities for .NET? Make we design some professional-grade solutions! 🏢⚡

## 🚀 How to Start

The agents wey dey dis sample dey run inside the process. Dem dey call the project Responses API for model inference; dem no be registered agent versions for Foundry. The pinned SDK packages mark some Responses and tool types as experimental; the examples dey opt in to those diagnostics directly.

### Wetin You Need First

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) or higher
- One [Azure subscription](https://azure.microsoft.com/free/) wit a Microsoft Foundry project and a Responses-capable model deployment
- The [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — sign in wit `az login`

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

See [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) for the complete code.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->