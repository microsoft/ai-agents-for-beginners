# Building Multi-Agent Applications with Microsoft Agent Framework Workflow

This tutorial will guide you through understanding and building multi-agent applications using the Microsoft Agent Framework. We will explore the core concepts of multi-agent systems, dive into the architecture of the framework's Workflow component, and walk through practical examples in both Python and .NET for different workflow patterns.

### Microsoft Foundry prerequisites for the conditional workflow

The Lesson 8 conditional workflow requires a Foundry project with a deployment that supports the Responses API, structured output, and the sample's built-in tools. It also requires a paid **Grounding with Bing Search** resource connected to the project. The signed-in identity needs **Foundry User** on the project and permission to use the Bing connection. Ask a project administrator with **Foundry Project Manager** to create or change the connection. Follow [Course Setup](../../../00-course-setup/README.md) for Azure sign-in and connection setup.

## 1\. Understanding Multi-Agent Systems

An AI Agent is a system that goes beyond the capabilities of a standard Large Language Model (LLM). It can perceive its environment, make decisions, and take actions to achieve specific goals. A multi-agent system involves several of these agents collaborating to solve a problem that would be difficult or impossible for a single agent to handle alone.

### Common Application Scenarios

  * **Complex Problem Solving**: Breaking down a large task (e.g., planning a company-wide event) into smaller sub-tasks handled by specialized agents (e.g., a budget agent, a logistics agent, a marketing agent).
  * **Virtual Assistants**: A primary assistant agent delegating tasks like scheduling, research, and booking to other specialized agents.
  * **Automated Content Creation**: A workflow where one agent drafts content, another reviews it for accuracy and tone, and a third publishes it.

### Multi-Agent Patterns

Multi-agent systems can be organized in several patterns, which determine how they interact:

  * **Sequential**: Agents work in a predefined order, like an assembly line. The output of one agent becomes the input for the next.
  * **Concurrent**: Agents work in parallel on different parts of a task, and their results are aggregated at the end.
  * **Conditional**: The workflow follows different paths based on the output of an agent, similar to an if-then-else statement.

## 2\. The Microsoft Agent Framework Workflow Architecture

The Agent Framework's workflow system is an advanced orchestration engine designed to manage complex interactions between multiple agents. It is built on a graph-based architecture that uses a [Pregel-style execution model](https://kowshik.github.io/JPregel/pregel_paper.pdf), where processing occurs in synchronized steps called "supersteps."

### Core Components

The architecture is composed of three main parts:

1.  **Executors**: These are the fundamental processing units. In our examples, an `Agent` is a type of executor. Each executor can have multiple message handlers that are automatically invoked based on the type of message received.
2.  **Edges**: These define the path that messages take between executors. Edges can have conditions, allowing for dynamic routing of information through the workflow graph.
3.  **Workflow**: This component orchestrates the entire process, managing the executors, edges, and the overall flow of execution. It ensures that messages are processed in the correct order and streams events for observability.

*A diagram illustrating the core components of the workflow system.*

This structure allows for building robust and scalable applications using fundamental patterns like sequential chains, fan-out/fan-in for parallel processing, and switch-case logic for conditional flows.

## 3\. Practical Examples and Code Analysis

Now, let's explore how to implement different workflow patterns using the framework. We will look at both Python and .NET code for each example.

### Case 1: Basic Sequential Workflow

This is the simplest pattern, where one agent's output is passed directly to another. Our scenario involves a hotel `FrontDesk` agent that makes a travel recommendation, which is then reviewed by a `Concierge` agent.

*Diagram of the basic FrontDesk -\> Concierge workflow.*

#### Scenario Background

A traveler asks for a recommendation in Paris.

1.  The `FrontDesk` agent, designed for brevity, suggests visiting the Louvre Museum.
2.  The `Concierge` agent, who prioritizes authentic experiences, receives this suggestion. It reviews the recommendation and provides feedback, suggesting a more local, less touristy alternative.

#### Python Implementation Analysis

In the Python example, we first define and create the two agents, each with specific instructions.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

Next, the `WorkflowBuilder` is used to construct the graph. The `front_desk_agent` starts the workflow and passes its response to the `reviewer_agent`. The reviewer's response is the workflow output.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Finally, the workflow is executed with the initial user prompt.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Implementation Analysis

The .NET implementation follows a very similar logic. First, constants are defined for the agents' names and instructions.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

The .NET agents share a model-backed Responses client from the Microsoft Foundry project. `WorkflowBuilder` routes the front desk recommendation to the reviewer.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

The workflow is then run with the user's message, and the results are streamed back.

### Case 2: Multi-Step Sequential Workflow

This pattern extends the basic sequence to include more agents. It's ideal for processes that require multiple stages of refinement or transformation.

#### Scenario Background

A user asks for a furniture quote based on a description or image of a living room.

1.  **Sales-Agent**: Identifies the furniture items and creates a list.
2.  **Price-Agent**: Takes the list of items and provides a detailed price breakdown, including budget, mid-range, and premium options.
3.  **Quote-Agent**: Receives the priced list and formats it into a formal quote document in Markdown.

*Diagram of the Sales -\> Price -\> Quote workflow.*

#### Python Implementation Analysis

Three agents are defined, each with a specialized role. The workflow is constructed using `add_edge` to create a chain: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

The input is a text description of the room. Each agent passes its response to the next agent. The quote agent's response is the workflow output.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) Implementation Analysis

The .NET example mirrors the Python version. Three agents (`salesAgent`, `priceAgent`, `quoteAgent`) are created. The `WorkflowBuilder` links them sequentially.

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

The user's message is constructed with both the image data (as bytes) and the text prompt. The `InProcessExecution.RunStreamingAsync` method initiates the workflow, and the final output is captured from the stream.

### Case 3: Concurrent Workflow

This pattern is used when tasks can be performed simultaneously to save time. It involves a "fan-out" to multiple agents and a "fan-in" to aggregate the results.

#### Scenario Background

A user asks to plan a trip to Seattle.

1.  **Dispatcher (Fan-Out)**: The user's request is sent to two agents at the same time.
2.  **Researcher-Agent**: Researches attractions, weather, and key considerations for a trip to Seattle in December.
3.  **Plan-Agent**: Independently creates a detailed day-by-day travel itinerary.
4.  **Aggregator (Fan-In)**: The outputs from both the researcher and the planner are collected and presented together as the final result.

*Diagram of the concurrent Researcher and Planner workflow.*

#### Python Implementation Analysis

The notebook uses an `InputDispatcher` executor to send the same request to both agents. `WorkflowBuilder` then fans that message out and designates both agents as output executors:

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

Both agents receive the original request independently. The planner creates an itinerary from that request; it cannot use the researcher's response in this graph. Stream the workflow's output events to label each answer with its `event.executor_id`; completion order can vary, so don't assign meaning based on response position.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

If the planner must use the researcher's findings, use a sequential edge instead of fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

The sequential graph passes the researcher's output to the planner before the planner runs. See the [sequential workflow example](#case-2-multi-step-sequential-workflow) for the pattern.

#### .NET (C\#) Implementation Analysis

In .NET, this pattern requires a more explicit definition. Custom executors (`ConcurrentStartExecutor` and `ConcurrentAggregationExecutor`) are created to handle the fan-out and fan-in logic.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

The `WorkflowBuilder` then uses `AddFanOutEdge` and `AddFanInBarrierEdge` to construct the graph with these custom executors and the agents.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Case 4: Conditional Workflow

Conditional workflows introduce branching logic, allowing the system to take different paths based on intermediate results.

#### Scenario Background

This workflow automates the creation and publication of a technical tutorial.

1.  **Evangelist-Agent**: Writes a draft of the tutorial based on a given outline and URLs.
2.  **ContentReviewer-Agent**: Reviews the draft. It checks if the word count is over 200 words.
3.  **Conditional Branch**:
      * **If Approved (`Yes`)**: The workflow proceeds to the `Publisher-Agent`.
      * **If Rejected (`No`)**: The workflow stops and outputs the reason for rejection.
4.  **Publisher-Agent**: If the draft is approved, this agent saves the content to a Markdown file.

#### Python Implementation Analysis

This example uses a custom function, `select_targets`, to implement the conditional logic. This function is passed to `add_multi_selection_edge_group` and directs the workflow based on the `review_result` field from the reviewer's output.

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

Custom executors like `to_reviewer_result` are used to parse the JSON output from the agents and convert it into strongly-typed objects that the selection function can inspect.

#### .NET (C\#) Implementation Analysis

In .NET, the drafter uses a project Grounding with Bing Search connection. The reviewer's structured response becomes a `ReviewResult`; typed edge conditions select the Code Interpreter publisher or the revision notice.

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

Only `Yes` reaches `publishExecutor`; `No` sends the reason and draft back for revision. The review executor rejects any other value.

## Conclusion

The Microsoft Agent Framework Workflow provides a robust and flexible foundation for orchestrating complex, multi-agent systems. By leveraging its graph-based architecture and core components, developers can design and implement sophisticated workflows in both Python and .NET. Whether your application requires simple sequential processing, parallel execution, or dynamic conditional logic, the framework offers the tools to build powerful, scalable, and type-safe AI-powered solutions.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->