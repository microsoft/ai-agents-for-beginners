# 🤝 Enterprise Multi-Agent Workflow Systems (.NET)

## 📋 Wetin You Go Learn

Dis notebook go show you how to build sophisticated enterprise-grade multi-agent systems wit Microsoft Agent Framework for .NET and Microsoft Foundry (Responses API). You go learn how to coordinate plenty specialized agents wey dey work together through structured workflows, using .NET enterprise features to build solutions wey ready for production.

**Enterprise Multi-Agent Capabilities Wey You Go Build:**
- 👥 **Agent Collaboration**: Agent coordination wey get type safety and compile-time validation
- 🔄 **Workflow Orchestration**: Declarative workflow definition wey use .NET async patterns
- 🎭 **Role Specialization**: Agent personalities and areas of expertise wey get strong types
- 🏢 **Enterprise Integration**: Patterns wey ready for production, with monitoring and error handling

## ⚙️ Wetin You Need and Setup

Di agents for dis sample dey run inside di process. Dem dey call di project Responses API to make model inference; dem no be registered agent versions for Foundry. Di SDK packages wey dem pin mark some Responses and tool types as experimental; di examples explicitly opt in to those diagnostics.

**Development Environment:**
- .NET 10 SDK or higher
- Visual Studio wey support .NET 10 or VS Code wey get C# extension
- Microsoft Foundry project wey get model deployment wey fit use Responses; sign in wit `az login`

**NuGet Packages Wey You Need:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Environment configuration** (shell variables or an untracked `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Code Sample

Di complete working code for dis lesson dey inside di accompanying C# file: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

To run di sample:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Or use .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Wetin Dis Sample Dey Show

Dis multi-agent workflow system dey create hotel travel recommendation service wey get two specialized agents:

1. **FrontDesk Agent**: Travel agent wey dey recommend activities and places
2. **Concierge Agent**: E dey review recommendations to make sure say dem genuine and no be tourist-trap experiences

Di agents dey work together for one workflow wey:
- Di FrontDesk agent dey receive di first travel request
- Di Concierge agent dey review and improve di recommendation
- Di workflow dey stream responses as dem happen

## Main Concepts

### Agent Coordination
Dis sample dey show agent coordination wey get type safety, using Microsoft Agent Framework with compile-time validation.

### Workflow Orchestration
E dey use declarative workflow definition with .NET async patterns to connect plenty agents for one pipeline.

### Streaming Responses
E dey make agent responses stream in real time, using async enumerables and event-driven architecture.

### Enterprise Integration
E dey show patterns wey ready for production, including:
- Environment variable configuration
- Secure credential management
- Error handling
- Asynchronous event processing

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->