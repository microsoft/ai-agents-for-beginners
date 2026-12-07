#!/usr/bin/dotnet run
#:package Azure.AI.Projects@3.0.0
#:package Azure.Identity@1.21.0
#:package Microsoft.Agents.AI.Workflows@1.28.0
#:package DotNetEnv@3.2.0
#:property PublishAot=false

using System.Text.Json;
using System.Text.Json.Serialization;
using Azure.AI.Extensions.OpenAI;
using Azure.AI.Projects;
using Azure.AI.Projects.Agents;
using Azure.Identity;
using DotNetEnv;
using Microsoft.Agents.AI.Workflows;
using Microsoft.Extensions.AI;
using OpenAI.Responses;

// These stable packages still mark their project Responses and built-in tool APIs experimental.
#pragma warning disable AAIP002, OPENAI001

Env.NoClobber().TraversePath().Load();
string Required(string key) => Environment.GetEnvironmentVariable(key)
    ?? throw new InvalidOperationException($"{key} is not set.");

var project = new AIProjectClient(new Uri(Required("AZURE_AI_PROJECT_ENDPOINT")), new AzureCliCredential());
var deployment = Required("AZURE_AI_MODEL_DEPLOYMENT_NAME");
var bingConnectionId = Required("BING_CONNECTION_ID");
var agents = project.AgentAdministrationClient;
var versions = new List<ProjectsAgentVersion>();

// Bind each Responses client to the exact agent version created for this workflow.
async Task<ProjectResponsesClient> CreateAgentAsync(string name, DeclarativeAgentDefinition definition)
{
    ProjectsAgentVersion version = await agents.CreateAgentVersionAsync(name, new ProjectsAgentVersionCreationOptions(definition));
    versions.Add(version);
    return project.ProjectOpenAIClient.GetProjectResponsesClientForAgent(new AgentReference(version.Name, version.Version));
}

ResponseTextOptions JsonOutput<T>()
{
    var schema = AIJsonUtilities.CreateJsonSchema(typeof(T), inferenceOptions: new()
    {
        TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
    });
    return new() { TextFormat = ResponseTextFormat.CreateJsonSchemaFormat(typeof(T).Name, BinaryData.FromString(schema.GetRawText()), jsonSchemaIsStrict: true) };
}

var draftDefinition = new DeclarativeAgentDefinition(deployment)
{
    Instructions = """
        Write a Markdown tutorial of more than 200 words based on the outline. Use Grounding with
        Bing Search to research each topic and cite the sources. Include a title and sections;
        do not include sample code. Return the tutorial in draft_content.
        """,
    Tools = { new BingGroundingTool(new BingGroundingSearchToolOptions(
        searchConfigurations: [new BingGroundingSearchOptions(projectConnectionId: bingConnectionId)])) },
    TextOptions = JsonOutput<ContentResult>()
};
var reviewDefinition = new DeclarativeAgentDefinition(deployment)
{
    Instructions = """
        Review the tutorial. If the draft is more than 200 words, set review_result to Yes;
        otherwise set it to No. Give a reason and return the original draft_content unchanged.
        """,
    TextOptions = JsonOutput<ReviewResult>()
};
var publisherDefinition = new DeclarativeAgentDefinition(deployment)
{
    Instructions = """
        Use Code Interpreter to save the approved tutorial unchanged as a timestamped Markdown
        file. Include a download link to the generated .md file in your response.
        """,
    Tools = { ResponseTool.CreateCodeInterpreterTool(new CodeInterpreterToolContainer(
        CodeInterpreterToolContainerConfiguration.CreateAutomaticContainerConfiguration([]))) }
};

const string outline = """
    # Introduce AI agents
    - What is an AI agent? https://github.com/microsoft/ai-agents-for-beginners/tree/main/01-intro-to-ai-agents
    - Microsoft Foundry Agent Service: https://learn.microsoft.com/azure/foundry/agents/overview
    - Microsoft Agent Framework: https://learn.microsoft.com/agent-framework/overview/
    """;

try
{
    var draftExecutor = new DraftExecutor(await CreateAgentAsync("Evangelist", draftDefinition));
    var contentReviewerExecutor = new ContentReviewExecutor(await CreateAgentAsync("ContentReviewer", reviewDefinition));
    var publishExecutor = new PublishExecutor(await CreateAgentAsync("Publisher", publisherDefinition), project.ProjectOpenAIClient);
    var sendReviewerExecutor = new SendReviewExecutor();

    var workflow = new WorkflowBuilder(draftExecutor)
        .AddEdge(draftExecutor, contentReviewerExecutor)
        .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
        .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
        .WithOutputFrom(publishExecutor, sendReviewerExecutor)
        .Build();

    await using var run = await InProcessExecution.RunStreamingAsync(workflow, outline);
    await foreach (WorkflowEvent evt in run.WatchStreamAsync())
    {
        if (evt is WorkflowOutputEvent output) Console.WriteLine(output.Data);
        if (evt is WorkflowErrorEvent error) throw new InvalidOperationException("Workflow failed.", error.Exception);
    }
}
finally
{
    foreach (var version in versions)
        await agents.DeleteAgentVersionAsync(version.Name, version.Version);
}

public record ContentResult([property: JsonPropertyName("draft_content")] string DraftContent);
public record ReviewResult(
    [property: JsonPropertyName("review_result")] string Result,
    [property: JsonPropertyName("reason")] string Reason,
    [property: JsonPropertyName("draft_content")] string DraftContent);

public class DraftExecutor(ProjectResponsesClient writer) : Executor<string, ContentResult>("DraftExecutor")
{
    public override async ValueTask<ContentResult> HandleAsync(string outline, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        ResponseResult response = await writer.CreateResponseAsync(outline, cancellationToken: cancellationToken);
        var draft = JsonSerializer.Deserialize<ContentResult>(response.GetOutputText()) ?? throw new JsonException("Missing draft.");
        var sources = response.OutputItems.OfType<MessageResponseItem>().SelectMany(m => m.Content)
            .SelectMany(c => c.OutputTextAnnotations).OfType<UriCitationMessageAnnotation>()
            .Select(a => $"- [{a.Title}]({a.Uri})").Distinct().ToArray();
        return sources.Length == 0 ? draft : new ContentResult(draft.DraftContent + "\n\nSources:\n" + string.Join("\n", sources));
    }
}

public class ContentReviewExecutor(ProjectResponsesClient reviewer) : Executor<ContentResult, ReviewResult>("ContentReviewExecutor")
{
    public override async ValueTask<ReviewResult> HandleAsync(ContentResult draft, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        ResponseResult response = await reviewer.CreateResponseAsync(draft.DraftContent, cancellationToken: cancellationToken);
        var review = JsonSerializer.Deserialize<ReviewResult>(response.GetOutputText());
        if (review?.Result is not ("Yes" or "No")) throw new JsonException("Expected a Yes or No review.");
        return review with { DraftContent = draft.DraftContent };
    }
}

[YieldsOutput(typeof(string))]
public class PublishExecutor(ProjectResponsesClient publisher, ProjectOpenAIClient projectOpenAI) : Executor<ReviewResult>("PublishExecutor")
{
    public override async ValueTask HandleAsync(ReviewResult review, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        ResponseResult response = await publisher.CreateResponseAsync(review.DraftContent, cancellationToken: cancellationToken);
        var file = response.OutputItems.OfType<MessageResponseItem>().SelectMany(m => m.Content)
            .SelectMany(c => c.OutputTextAnnotations).OfType<ContainerFileCitationMessageAnnotation>()
            .FirstOrDefault(a => a.Filename.EndsWith(".md", StringComparison.OrdinalIgnoreCase))
            ?? throw new InvalidOperationException("The publisher did not return a Markdown file.");
        BinaryData markdown = await projectOpenAI.GetContainerClient().DownloadContainerFileAsync(file.ContainerId, file.FileId, cancellationToken);
        // Use a local name, not a model-supplied path. Keep generated content outside the repo.
        var path = Path.Combine(Path.GetTempPath(), $"tutorial-{DateTime.UtcNow:yyyyMMddHHmmssfff}.md");
        using var output = new FileStream(path, FileMode.CreateNew, FileAccess.Write);
        await output.WriteAsync(markdown.ToMemory(), cancellationToken);
        await context.YieldOutputAsync($"Published: {path}", cancellationToken);
    }
}

[YieldsOutput(typeof(string))]
public class SendReviewExecutor() : Executor<ReviewResult>("SendReviewExecutor")
{
    public override async ValueTask HandleAsync(ReviewResult review, IWorkflowContext context, CancellationToken cancellationToken = default) =>
        await context.YieldOutputAsync($"Draft sent for revision: {review.Reason}\n\n{review.DraftContent}", cancellationToken);
}
