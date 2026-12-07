# 🔍 Enterprise RAG with Microsoft Foundry (.NET)

## 📋 Learning Objectives

Use Microsoft Agent Framework and a versioned Microsoft Foundry agent to answer a travel insurance question from the supplied `document.md`.

- Upload the document and wait for it to finish indexing in a vector store.
- Give the agent a File Search tool scoped to that store.
- Ask for a cited answer. Try an unrelated question to see whether the agent follows its instruction to decline.
- Remove the uploaded file, store and agent version after the exercise.

## 🎯 Enterprise RAG Architecture

### Core Enterprise Components
- **Microsoft Foundry**: Managed enterprise AI platform with security and compliance
- **Versioned agents**: A declarative Foundry agent definition binds File Search to this run’s vector store
- **Vector Store Management**: Enterprise-grade document indexing and retrieval
- **Identity Integration**: Microsoft Entra ID authentication and role-based access control

### .NET Enterprise Benefits
- **Type Safety**: Compile-time validation for RAG operations and data structures
- **Async Performance**: Non-blocking document processing and search operations
- **Memory Management**: Efficient resource utilization for large document collections
- **Integration Patterns**: Native Azure service integration with dependency injection

## 🏗️ Technical Architecture

### Enterprise RAG Pipeline
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Core .NET Components
- **Azure.AI.Projects**: Create a versioned agent and obtain project-scoped file, vector store, and Responses clients.
- **Azure.Identity**: Use `AzureCliCredential` after `az login`.
- **Microsoft Agent Framework**: Adapt the version-bound Responses client to an `AIAgent` and ask the question in an `AgentSession`.

## 🔧 Enterprise Features & Benefits

The sections on security, scaling and deployment describe considerations for extending this sample, not controls implemented by the demo.

### Security & Compliance
- **Microsoft Entra ID Integration**: Enterprise identity management and authentication
- **Role-Based Access**: Fine-grained permissions for document access and operations
- **Data Protection**: Encryption at rest and in transit for sensitive documents
- **Audit Logging**: Comprehensive activity tracking for compliance requirements

### Performance & Scalability
- **Connection Pooling**: Efficient Azure service connection management
- **Async Processing**: Non-blocking operations for high-throughput scenarios
- **Caching Strategies**: Intelligent caching for frequently accessed documents
- **Load Balancing**: Distributed processing for large-scale deployments

### Management & Monitoring
- **Health Checks**: Built-in monitoring for RAG system components
- **Performance Metrics**: Detailed analytics on search quality and response times
- **Error Handling**: Comprehensive exception management with retry policies
- **Configuration Management**: Environment-specific settings with validation

## ⚙️ Prerequisites & Setup

Run from `05-agentic-rag/code_samples` so that `document.md` resolves. Use a C# (.NET Interactive) kernel for the notebook. The pinned SDK packages mark some Responses and tool types experimental; the examples opt in to those diagnostics explicitly.

**Development Environment:**
- .NET 10 SDK or higher
- Visual Studio with .NET 10 support or VS Code with C# extension
- Azure subscription with Microsoft Foundry access

**Required NuGet Packages:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Environment and permissions:** Sign in with `az login`. Your identity needs the **Foundry User** role on the project to create the agent version and use File Search. Follow [Course Setup](../../00-course-setup/README.md) to verify project access. Set these shell variables or put them in an untracked `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

The deployment must support Responses and File Search. The app uploads only the supplied `document.md`, waits for indexing, then queries the version it created. It attempts to delete that version, vector store and uploaded file in `finally`. If a run is interrupted, check the project for leftovers.

## 📊 Enterprise RAG Patterns

### Document Management Patterns
- **Bulk Upload**: Efficient processing of large document collections
- **Incremental Updates**: Real-time document addition and modification
- **Version Control**: Document versioning and change tracking
- **Metadata Management**: Rich document attributes and taxonomy

### Search & Retrieval Patterns
- **Hybrid Search**: Combining semantic and keyword search for optimal results
- **Faceted Search**: Multi-dimensional filtering and categorization
- **Relevance Tuning**: Custom scoring algorithms for domain-specific needs
- **Result Ranking**: Advanced ranking with business logic integration

### Security Patterns
- **Document-Level Security**: Fine-grained access control per document
- **Data Classification**: Automatic sensitivity labeling and protection
- **Audit Trails**: Comprehensive logging of all RAG operations
- **Privacy Protection**: PII detection and redaction capabilities

## 🔒 Enterprise Security Features

### Authentication & Authorization
`AIProjectClient` uses your Azure CLI identity. Project role assignments, not instructions in the prompt, control who can create agents or read uploaded files.

### Data Protection
- **Encryption**: End-to-end encryption for documents and search indices
- **Access Controls**: Integration with Microsoft Entra ID for user and group permissions
- **Data Residency**: Geographic data location controls for compliance
- **Backup & Recovery**: Automated backup and disaster recovery capabilities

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
- **Streaming Processing**: Handle large documents without memory issues
- **Resource Pooling**: Efficient reuse of expensive resources
- **Garbage Collection**: Optimized memory allocation patterns
- **Connection Management**: Proper Azure service connection lifecycle

### Caching Strategies
- **Query Caching**: Cache frequently executed searches
- **Document Caching**: In-memory caching for hot documents
- **Index Caching**: Optimized vector index caching
- **Result Caching**: Intelligent caching of generated responses

## 📊 Enterprise Use Cases

### Knowledge Management
- **Corporate Wiki**: Intelligent search across company knowledge bases
- **Policy & Procedures**: Automated compliance and procedure guidance
- **Training Materials**: Intelligent learning and development assistance
- **Research Databases**: Academic and research paper analysis systems

### Customer Support
- **Support Knowledge Base**: Automated customer service responses
- **Product Documentation**: Intelligent product information retrieval
- **Troubleshooting Guides**: Contextual problem-solving assistance
- **FAQ Systems**: Dynamic FAQ generation from document collections

### Regulatory Compliance
- **Legal Document Analysis**: Contract and legal document intelligence
- **Compliance Monitoring**: Automated regulatory compliance checking
- **Risk Assessment**: Document-based risk analysis and reporting
- **Audit Support**: Intelligent document discovery for audits

## 🚀 Production Deployment

### Monitoring & Observability
- **Application Insights**: Detailed telemetry and performance monitoring
- **Custom Metrics**: Business-specific KPI tracking and alerting
- **Distributed Tracing**: End-to-end request tracking across services
- **Health Dashboards**: Real-time system health and performance visualization

### Scalability & Reliability
- **Auto-Scaling**: Automatic scaling based on load and performance metrics
- **High Availability**: Multi-region deployment with failover capabilities
- **Load Testing**: Performance validation under enterprise load conditions
- **Disaster Recovery**: Automated backup and recovery procedures

Ready to build enterprise-grade RAG systems that can handle sensitive documents at scale? Let's architect intelligent knowledge systems for the enterprise! 🏢📖✨

## Code Implementation

[Notebook edition](./05-dotnet-agent-framework.ipynb) · [File-based app](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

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

The code demonstrates:

1. **Package Installation**: Installing required NuGet packages for Azure AI Agents
2. **Environment Configuration**: Loading Microsoft Foundry endpoint and model settings
3. **Document Upload**: Uploading a document for RAG processing
4. **Vector Store Creation**: Creating a vector store for semantic search
5. **Agent Configuration**: Setting up an AI agent with file search capabilities
6. **Query Execution**: Running queries against the uploaded document

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->