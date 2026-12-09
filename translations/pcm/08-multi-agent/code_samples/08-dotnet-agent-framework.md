# 🤝 Enterprise Multi-Agent Workflow Systems (.NET)

## 📋 Wetin You Go Learn

Dis notebook dey show how to build sophisticated enterprise-grade multi-agent systems wit Microsoft Agent Framework for .NET and Microsoft Foundry (Responses API). You go learn how to coordinate plenty specialized agents wey dey work together through structured workflows, while you dey use .NET enterprise features to build solutions wey ready for production.

**Enterprise Multi-Agent Skills Wey You Go Build:**
- 👥 **Agent Collaboration**: Type-safe agent coordination wit compile-time validation
- 🔄 **Workflow Orchestration**: Declarative workflow definition wit .NET async patterns
- 🎭 **Role Specialization**: Strongly-typed agent personalities and expertise domains
- 🏢 **Enterprise Integration**: Production-ready patterns wit monitoring and error handling

## ⚙️ Wetin You Need & Setup

Di agents for dis sample dey run inside di process. Dem dey call di project Responses API to run model inference; dem no be agent versions wey dem register for Foundry. Di pinned SDK packages mark some Responses and tool types as experimental; di examples explicitly opt in to those diagnostics.

**Development Environment:**
- .NET 10 SDK or higher
- Visual Studio wey support .NET 10 or VS Code wit C# extension
- Microsoft Foundry project wey get Responses-capable model deployment; sign in wit `az login`

**NuGet Packages Wey You Need:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Environment configuration** (shell variables or one untracked `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Code Sample

You fit find di complete working code for dis lesson for di C# file wey dey come wit am: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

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

Dis multi-agent workflow system dey create hotel travel recommendation service wit two specialized agents:

1. **FrontDesk Agent**: Travel agent wey dey recommend activities and places
2. **Concierge Agent**: Dey review recommendations to make sure say di experiences dey authentic and no be tourist traps

Di agents dey work together for one workflow wey:
- Di FrontDesk agent dey receive di first travel request
- Di Concierge agent dey review and improve di recommendation
- Di workflow dey send responses as dem dey happen

## Main Ideas

### Agent Coordination
Di sample dey show type-safe agent coordination wey dey use Microsoft Agent Framework wit compile-time validation.

### Workflow Orchestration
E dey use declarative workflow definition wit .NET async patterns to connect plenty agents for one pipeline.

### Streaming Responses
E dey stream agent responses for real time wit async enumerables and event-driven architecture.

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