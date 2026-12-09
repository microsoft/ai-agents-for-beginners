# 🔍 Enterprise RAG wit Microsoft Foundry (.NET)

## 📋 Wetin You Go Learn

Use Microsoft Agent Framework and one versioned Microsoft Foundry agent to answer question about travel insurance from the supplied `document.md`.

- Upload the document and wait make e finish indexing for vector store.
- Give the agent one File Search tool wey fit use only that store.
- Ask for answer wey get citations. Try question wey no relate to am to see whether the agent go follow instruction to decline.
- Remove the uploaded file, store and agent version after the exercise.

## 🎯 Enterprise RAG Architecture

### Main Enterprise Components
- **Microsoft Foundry**: Managed enterprise AI platform wey get security and compliance
- **Versioned agents**: One declarative Foundry agent definition connect File Search to the vector store for this run
- **Vector Store Management**: Document indexing and retrieval wey meet enterprise standards
- **Identity Integration**: Microsoft Entra ID authentication and access control wey depend on role

### Benefits of .NET for Enterprise
- **Type Safety**: Validation during compilation for RAG operations and data structures
- **Async Performance**: Document processing and search operations wey no block
- **Memory Management**: Efficient use of resources for large document collections
- **Integration Patterns**: Native integration wit Azure services through dependency injection

## 🏗️ Technical Architecture

### Enterprise RAG Pipeline
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Main .NET Components
- **Azure.AI.Projects**: Create one versioned agent and get project-scoped clients for files, vector stores, and Responses.
- **Azure.Identity**: Use `AzureCliCredential` after `az login`.
- **Microsoft Agent Framework**: Adapt the version-bound Responses client to an `AIAgent` and ask the question inside an `AgentSession`.

## 🔧 Enterprise Features & Benefits

The sections about security, scaling and deployment talk about things to consider when you extend this sample; dem no be controls wey the demo implement.

### Security & Compliance
- **Microsoft Entra ID Integration**: Enterprise identity management and authentication
- **Role-Based Access**: Detailed permissions for document access and operations
- **Data Protection**: Encryption for sensitive documents when dem dey stored and when dem dey sent
- **Audit Logging**: Full tracking of activities to meet compliance requirements

### Performance & Scalability
- **Connection Pooling**: Efficient management of Azure service connections
- **Async Processing**: Operations wey no block for situations wey need high throughput
- **Caching Strategies**: Smart caching for documents people dey access often
- **Load Balancing**: Processing wey spread across systems for large deployments

### Management & Monitoring
- **Health Checks**: Monitoring wey dey inside for RAG system components
- **Performance Metrics**: Detailed analysis of search quality and response times
- **Error Handling**: Full exception management with retry policies
- **Configuration Management**: Settings for each environment with validation

## ⚙️ Wetin You Need & Setup

Run am from `05-agentic-rag/code_samples` so `document.md` go fit resolve. Use C# (.NET Interactive) kernel for the notebook. The SDK packages wey dem pin mark some Responses and tool types as experimental; the examples explicitly opt in to those diagnostics.

**Development Environment:**
- .NET 10 SDK or higher
- Visual Studio wey support .NET 10 or VS Code with C# extension
- Azure subscription wey get Microsoft Foundry access

**NuGet Packages You Need:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Environment and permissions:** Sign in with `az login`. Your identity need the **Foundry User** role for the project to create the agent version and use File Search. Follow [Course Setup](../../00-course-setup/README.md) to confirm say you get access to the project. Set these shell variables or put dem inside one `.env` wey no dey tracked:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

The deployment must support Responses and File Search. The app only uploads the supplied `document.md`, waits for indexing, then asks the version wey e create. E go try delete that version, vector store and uploaded file inside `finally`. If the run stop halfway, check the project for leftover files.

## 📊 Enterprise RAG Patterns

### Document Management Patterns
- **Bulk Upload**: Process large document collections efficiently
- **Incremental Updates**: Add and modify documents in real time
- **Version Control**: Document versioning and tracking of changes
- **Metadata Management**: Detailed document attributes and taxonomy

### Search & Retrieval Patterns
- **Hybrid Search**: Combine semantic search and keyword search to get the best results
- **Faceted Search**: Filter and group things across many dimensions
- **Relevance Tuning**: Custom scoring algorithms for needs wey specific to one field
- **Result Ranking**: Advanced ranking wey business logic join

### Security Patterns
- **Document-Level Security**: Detailed access control for each document
- **Data Classification**: Automatic sensitivity labeling and protection
- **Audit Trails**: Full logging of all RAG operations
- **Privacy Protection**: Ability to detect and redact PII

## 🔒 Enterprise Security Features

### Authentication & Authorization
`AIProjectClient` dey use your Azure CLI identity. Project role assignments—not instructions for the prompt—control who fit create agents or read uploaded files.

### Data Protection
- **Encryption**: End-to-end encryption for documents and search indices
- **Access Controls**: Integration wit Microsoft Entra ID for user and group permissions
- **Data Residency**: Controls for where data dey located geographically to meet compliance
- **Backup & Recovery**: Automatic backup and disaster recovery abilities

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
- **Resource Pooling**: Reuse expensive resources efficiently
- **Garbage Collection**: Optimized ways to allocate memory
- **Connection Management**: Manage the lifecycle of Azure service connections well

### Caching Strategies
- **Query Caching**: Cache searches wey people run often
- **Document Caching**: Cache popular documents in memory
- **Index Caching**: Cache vector indices in an optimized way
- **Result Caching**: Smart caching of generated responses

## 📊 Enterprise Use Cases

### Knowledge Management
- **Corporate Wiki**: Smart search across company knowledge bases
- **Policy & Procedures**: Automatic compliance and guidance on procedures
- **Training Materials**: Smart help with learning and development
- **Research Databases**: Systems to analyze academic and research papers

### Customer Support
- **Support Knowledge Base**: Automatic responses for customer service
- **Product Documentation**: Smart retrieval of product information
- **Troubleshooting Guides**: Help to solve problems based on context
- **FAQ Systems**: Create FAQs dynamically from document collections

### Regulatory Compliance
- **Legal Document Analysis**: Smart analysis of contracts and legal documents
- **Compliance Monitoring**: Automatic checking of regulatory compliance
- **Risk Assessment**: Risk analysis and reporting based on documents
- **Audit Support**: Smart document discovery for audits

## 🚀 Production Deployment

### Monitoring & Observability
- **Application Insights**: Detailed telemetry and performance monitoring
- **Custom Metrics**: Tracking and alerts for business-specific KPIs
- **Distributed Tracing**: Track requests from beginning to end across services
- **Health Dashboards**: Show system health and performance in real time

### Scalability & Reliability
- **Auto-Scaling**: Scale automatically based on load and performance metrics
- **High Availability**: Deploy across multiple regions with failover abilities
- **Load Testing**: Check performance under enterprise load conditions
- **Disaster Recovery**: Automatic backup and recovery procedures

You ready to build enterprise-grade RAG systems wey fit handle sensitive documents at scale? Make we design smart knowledge systems for enterprise! 🏢📖✨

## Code Implementation

[Notebook version](./05-dotnet-agent-framework.ipynb) · [App wey use files](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

To run the example:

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

The code dey show:

1. **Package Installation**: Install the NuGet packages wey Azure AI Agents need
2. **Environment Configuration**: Load Microsoft Foundry endpoint and model settings
3. **Document Upload**: Upload one document for RAG processing
4. **Vector Store Creation**: Create one vector store for semantic search
5. **Agent Configuration**: Set up one AI agent wey fit search files
6. **Query Execution**: Run queries against the document wey you upload

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->