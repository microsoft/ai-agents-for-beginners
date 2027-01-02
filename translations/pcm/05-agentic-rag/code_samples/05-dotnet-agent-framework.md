# 🔍 Enterprise RAG wey use Microsoft Foundry (.NET)

## 📋 Wetin You Go Learn

Use Microsoft Agent Framework and one versioned Microsoft Foundry agent to answer question about travel insurance from di `document.md`.

- Upload di document and wait make e finish indexing inside vector store.
- Give di agent File Search tool wey go work only with dat store.
- Ask for answer wey get citation. Try question wey no relate to see whether di agent go follow instruction to decline.
- After di exercise, remove di uploaded file, store and agent version.

## 🎯 Enterprise RAG Architecture

### Main Enterprise Components
- **Microsoft Foundry**: Managed enterprise AI platform wey get security and compliance
- **Versioned agents**: Declarative Foundry agent definition dey connect File Search to di vector store for dis run
- **Vector Store Management**: Document indexing and retrieval wey meet enterprise standards
- **Identity Integration**: Microsoft Entra ID authentication and role-based access control

### .NET Enterprise Benefits
- **Type Safety**: Compile-time validation for RAG operations and data structures
- **Async Performance**: Document processing and search operations wey no block
- **Memory Management**: Efficient use of resources for large document collections
- **Integration Patterns**: Native Azure service integration wey use dependency injection

## 🏗️ Technical Architecture

### Enterprise RAG Pipeline
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Main .NET Components
- **Azure.AI.Projects**: Create versioned agent and get project-scoped file, vector store, and Responses clients.
- **Azure.Identity**: Use `AzureCliCredential` after `az login`.
- **Microsoft Agent Framework**: Adapt di Responses client wey get version binding to one `AIAgent` and ask di question inside one `AgentSession`.

## 🔧 Enterprise Features & Benefits

Di sections about security, scaling and deployment explain wetin to consider when you extend dis sample; dem no be controls wey di demo don implement.

### Security & Compliance
- **Microsoft Entra ID Integration**: Enterprise identity management and authentication
- **Role-Based Access**: Detailed permissions for document access and operations
- **Data Protection**: Encryption of sensitive documents when dem dey stored and when dem dey transferred
- **Audit Logging**: Full activity tracking for compliance requirements

### Performance & Scalability
- **Connection Pooling**: Efficient management of Azure service connections
- **Async Processing**: Operations wey no block for high-throughput situations
- **Caching Strategies**: Smart caching for documents wey people access often
- **Load Balancing**: Distributed processing for large-scale deployments

### Management & Monitoring
- **Health Checks**: Built-in monitoring for RAG system components
- **Performance Metrics**: Detailed analysis of search quality and response times
- **Error Handling**: Full exception management wey get retry policies
- **Configuration Management**: Settings for different environments, with validation

## ⚙️ Prerequisites & Setup

Run from `05-agentic-rag/code_samples` so dat `document.md` go fit resolve. Use C# (.NET Interactive) kernel for di notebook. Di pinned SDK packages mark some Responses and tool types as experimental; di examples opt in to those diagnostics directly.

**Development Environment:**
- .NET 10 SDK or higher
- Visual Studio wey support .NET 10 or VS Code wey get C# extension
- Azure subscription wey get Microsoft Foundry access

**NuGet Packages Wey You Need:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Environment and permissions:** Sign in with `az login`. Your identity need di **Foundry User** role for di project to create di agent version and use File Search. Follow [Course Setup](../../00-course-setup/README.md) to check say you get access to di project. Set these shell variables or put dem inside one untracked `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Di deployment must support Responses and File Search. Di app go upload only di supplied `document.md`, wait make indexing finish, then query di version wey e create. E go try delete dat version, vector store and uploaded file inside `finally`. If run stop halfway, check di project for things wey remain.

## 📊 Enterprise RAG Patterns

### Document Management Patterns
- **Bulk Upload**: Efficient processing of large document collections
- **Incremental Updates**: Add and modify documents in real time
- **Version Control**: Document versioning and change tracking
- **Metadata Management**: Detailed document attributes and taxonomy

### Search & Retrieval Patterns
- **Hybrid Search**: Combine semantic and keyword search to get better results
- **Faceted Search**: Filter and categorize across multiple dimensions
- **Relevance Tuning**: Custom scoring algorithms for domain-specific needs
- **Result Ranking**: Advanced ranking wey business logic dey join

### Security Patterns
- **Document-Level Security**: Detailed access control for each document
- **Data Classification**: Automatic sensitivity labeling and protection
- **Audit Trails**: Full logging of all RAG operations
- **Privacy Protection**: PII detection and redaction features

## 🔒 Enterprise Security Features

### Authentication & Authorization
`AIProjectClient` dey use your Azure CLI identity. Na project role assignments, no be instructions for di prompt, dey control who fit create agents or read uploaded files.

### Data Protection
- **Encryption**: End-to-end encryption for documents and search indices
- **Access Controls**: Integration with Microsoft Entra ID for user and group permissions
- **Data Residency**: Geographic data location controls for compliance
- **Backup & Recovery**: Automatic backup and disaster recovery features

## 📈 Performance Optimization

### Async Processing Patterns
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Memory Management
- **Streaming Processing**: Handle large documents without memory problems
- **Resource Pooling**: Reuse costly resources efficiently
- **Garbage Collection**: Optimized memory allocation patterns
- **Connection Management**: Proper lifecycle management for Azure service connections

### Caching Strategies
- **Query Caching**: Cache searches wey people run often
- **Document Caching**: In-memory caching for documents wey people use often
- **Index Caching**: Optimized vector index caching
- **Result Caching**: Smart caching of generated responses

## 📊 Enterprise Use Cases

### Knowledge Management
- **Corporate Wiki**: Smart search across company knowledge bases
- **Policy & Procedures**: Automatic guidance for compliance and procedures
- **Training Materials**: Smart help for learning and development
- **Research Databases**: Systems to analyze academic and research papers

### Customer Support
- **Support Knowledge Base**: Automatic replies for customer service
- **Product Documentation**: Smart retrieval of product information
- **Troubleshooting Guides**: Context-based help to solve problems
- **FAQ Systems**: Create FAQs dynamically from document collections

### Regulatory Compliance
- **Legal Document Analysis**: Smart analysis of contracts and legal documents
- **Compliance Monitoring**: Automatic checks for regulatory compliance
- **Risk Assessment**: Risk analysis and reporting based on documents
- **Audit Support**: Smart document discovery for audits

## 🚀 Production Deployment

### Monitoring & Observability
- **Application Insights**: Detailed telemetry and performance monitoring
- **Custom Metrics**: Track and alert on business-specific KPIs
- **Distributed Tracing**: Track requests from end to end across services
- **Health Dashboards**: See system health and performance in real time

### Scalability & Reliability
- **Auto-Scaling**: Scale automatically based on load and performance metrics
- **High Availability**: Deploy across multiple regions with failover features
- **Load Testing**: Check performance under enterprise-level load
- **Disaster Recovery**: Automatic backup and recovery procedures

You ready to build enterprise-grade RAG systems wey fit handle sensitive documents at scale? Make we design intelligent knowledge systems for enterprise! 🏢📖✨

## Code Implementation

[Notebook version](./05-dotnet-agent-framework.ipynb) · [App wey dey use files](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

To run di example:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Or use `dotnet run` directly:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Di code dey show:

1. **Package Installation**: Install di NuGet packages wey Azure AI Agents need
2. **Environment Configuration**: Load Microsoft Foundry endpoint and model settings
3. **Document Upload**: Upload document for RAG processing
4. **Vector Store Creation**: Create vector store for semantic search
5. **Agent Configuration**: Set up AI agent wey fit search files
6. **Query Execution**: Run queries against di uploaded document

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->