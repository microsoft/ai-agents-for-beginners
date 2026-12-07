#!/usr/bin/dotnet run
#:package Azure.AI.Projects@3.0.0
#:package Azure.Identity@1.21.0
#:package Microsoft.Extensions.AI.OpenAI@10.11.0
#:package Microsoft.Agents.AI.Workflows@1.28.0
#:package DotNetEnv@3.2.0
#:property PublishAot=false

using System;
using System.Text.Json;
using System.Text.Json.Serialization;
using Microsoft.Extensions.AI;
using Microsoft.Agents.AI;
using Microsoft.Agents.AI.Workflows;
using Azure.AI.Projects;
using Azure.Identity;
using ChatMessage = Microsoft.Extensions.AI.ChatMessage;
using DotNetEnv;

// Load environment variables
Env.NoClobber().TraversePath().Load();

// Use the Microsoft Foundry project endpoint, not the resource or deployment URL.
var projectEndpoint = Environment.GetEnvironmentVariable("AZURE_AI_PROJECT_ENDPOINT")
    ?? throw new InvalidOperationException("AZURE_AI_PROJECT_ENDPOINT is not set.");
var deployment = Environment.GetEnvironmentVariable("AZURE_AI_MODEL_DEPLOYMENT_NAME")
    ?? throw new InvalidOperationException("AZURE_AI_MODEL_DEPLOYMENT_NAME is not set.");

var project = new AIProjectClient(new Uri(projectEndpoint), new AzureCliCredential());
// The pinned SDKs mark the Responses adapters experimental.
#pragma warning disable AAIP002, OPENAI001
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
#pragma warning restore AAIP002, OPENAI001

// Define agent roles and instructions
const string REVIEWER_NAME = "Concierge";
const string REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers.
    The goal is to determine if the front desk travel agent has recommended the best non-touristy experience for a traveler.
    If so, state that it is approved.
    If not, provide insight on how to refine the recommendation without using a specific example. 
    """;

const string FRONTDESK_NAME = "FrontDesk";
const string FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity as you deal with many customers.
    The goal is to provide the best activities and locations for a traveler to visit.
    Only provide a single recommendation per response.
    You're laser focused on the goal at hand.
    Don't waste time with chit chat.
    Consider suggestions when refining an idea.
    """;

// Create agent options
ChatClientAgentOptions frontdeskAgentOptions = new()
{
    Name = FRONTDESK_NAME,
    ChatOptions = new() { Instructions = FRONTDESK_INSTRUCTIONS }
};
ChatClientAgentOptions reviewerAgentOptions = new()
{
    Name = REVIEWER_NAME, 
    ChatOptions = new() { Instructions = REVIEWER_INSTRUCTIONS }
};

// Create agents
AIAgent reviewerAgent = chatClient
    .AsAIAgent(reviewerAgentOptions);
AIAgent frontdeskAgent = chatClient
    .AsAIAgent(frontdeskAgentOptions);

// Build workflow with agent coordination
var workflow = new WorkflowBuilder(frontdeskAgent)
            .AddEdge(frontdeskAgent, reviewerAgent)
            .Build();

// Execute workflow with streaming
StreamingRun run = await InProcessExecution.RunStreamingAsync(workflow, new ChatMessage(ChatRole.User, "I would like to go to Paris."));

await run.TrySendMessageAsync(new TurnToken(emitEvents: true));

string strResult = "";

// Process streaming events
await foreach (WorkflowEvent evt in run.WatchStreamAsync().ConfigureAwait(false))
{
    if (evt is AgentResponseUpdateEvent executorComplete)
    {
        strResult += executorComplete.Data;
        Console.WriteLine($"{executorComplete.ExecutorId}: {executorComplete.Data}");
    }
}

// Display final result
Console.WriteLine("\nFinal Result:");
Console.WriteLine(strResult);
