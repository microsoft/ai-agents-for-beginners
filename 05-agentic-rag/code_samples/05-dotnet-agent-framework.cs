#!/usr/bin/dotnet run
#:package Azure.AI.Projects@3.0.0
#:package Azure.Identity@1.21.0
#:package Microsoft.Extensions.AI.OpenAI@10.11.0
#:package Microsoft.Agents.AI@1.28.0
#:package DotNetEnv@3.2.0
#:property PublishAot=false

using Azure.AI.Extensions.OpenAI;
using Azure.AI.Projects;
using Azure.AI.Projects.Agents;
using Azure.Identity;
using DotNetEnv;
using Microsoft.Agents.AI;
using Microsoft.Extensions.AI;
using OpenAI.Files;
using OpenAI.Responses;
using OpenAI.VectorStores;

// The stable SDK packages mark their vector store and project Responses APIs experimental.
#pragma warning disable AAIP002, OPENAI001

Env.NoClobber().TraversePath().Load();
var endpoint = Environment.GetEnvironmentVariable("AZURE_AI_PROJECT_ENDPOINT")
    ?? throw new InvalidOperationException("AZURE_AI_PROJECT_ENDPOINT is not set.");
var deployment = Environment.GetEnvironmentVariable("AZURE_AI_MODEL_DEPLOYMENT_NAME")
    ?? throw new InvalidOperationException("AZURE_AI_MODEL_DEPLOYMENT_NAME is not set.");

var project = new AIProjectClient(new Uri(endpoint), new AzureCliCredential());
var files = project.ProjectOpenAIClient.GetOpenAIFileClient();
var stores = project.ProjectOpenAIClient.GetVectorStoreClient();
var agents = project.AgentAdministrationClient;

// File search is asynchronous: wait for this file, not just creation of the store.
async Task IndexDocumentAsync(string storeId, string fileId)
{
    using var timeout = new CancellationTokenSource(TimeSpan.FromMinutes(5));
    VectorStoreFile entry = await stores.AddFileToVectorStoreAsync(storeId, fileId, timeout.Token);
    while (entry.Status == VectorStoreFileStatus.InProgress)
    {
        await Task.Delay(TimeSpan.FromSeconds(2), timeout.Token);
        entry = await stores.GetVectorStoreFileAsync(storeId, fileId, timeout.Token);
    }
    if (entry.Status != VectorStoreFileStatus.Completed)
        throw new InvalidOperationException($"File indexing ended with status {entry.Status}.");
}

const string instructions = """
    Answer only from the uploaded document. Cite it explicitly when it supports the answer.
    Do not use general knowledge or make assumptions. If the document does not answer the
    question, say "I'm sorry, but the uploaded document does not contain the necessary
    information to answer that question."
    """;

OpenAIFile? file = null;
VectorStore? store = null;
ProjectsAgentVersion? version = null;
try
{
    file = await files.UploadFileAsync("document.md", FileUploadPurpose.Assistants);
    store = await stores.CreateVectorStoreAsync(new VectorStoreCreationOptions());
    await IndexDocumentAsync(store.Id, file.Id);

    var definition = new DeclarativeAgentDefinition(deployment)
    {
        Instructions = instructions,
        Tools = { ResponseTool.CreateFileSearchTool(vectorStoreIds: [store.Id]) }
    };
    version = await agents.CreateAgentVersionAsync("DotNetRAGAgent", new ProjectsAgentVersionCreationOptions(definition));
    var responses = project.ProjectOpenAIClient.GetProjectResponsesClientForAgent(
        new AgentReference(version.Name, version.Version));
    AIAgent agent = responses.AsIChatClient().AsAIAgent();
    AgentSession session = await agent.CreateSessionAsync();
    Console.WriteLine(await agent.RunAsync("Can you explain Contoso's travel insurance coverage?", session));
}
finally
{
    // Delete only resources created by this run, not other versions of the agent.
    if (version is not null) await agents.DeleteAgentVersionAsync(version.Name, version.Version);
    if (store is not null) await stores.DeleteVectorStoreAsync(store.Id);
    if (file is not null) await files.DeleteFileAsync(file.Id);
}
