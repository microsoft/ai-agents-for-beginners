# How to Build Multi-Agent Applications wit Microsoft Agent Framework Workflow

Dis tutorial go guide you make you understand and build multi-agent applications wey dey use Microsoft Agent Framework. We go explore di main ideas of multi-agent systems, look well into di architecture of di framework Workflow component, and go through practical examples for both Python and .NET for different workflow patterns.

### Microsoft Foundry requirements for di conditional workflow

Lesson 8 conditional workflow need Foundry project wey get deployment wey support Responses API, structured output, and di sample built-in tools. E still need paid **Grounding with Bing Search** resource wey connect to di project. Di identity wey sign in need **Foundry User** for di project and permission to use di Bing connection. Ask project administrator wey get **Foundry Project Manager** make dem create or change di connection. Follow [Course Setup](../../../00-course-setup/README.md) for Azure sign-in and connection setup.

## 1\. Understand Multi-Agent Systems

AI Agent na system wey fit do pass wetin normal Large Language Model fit do (LLM). E fit perceive di environment, make decisions, and take actions to achieve specific goals. Multi-agent system get several of dis agents wey dey work together to solve problem wey one agent alone go find hard or impossible to handle.

### Common Ways to Use Am

  * **Solve Complex Problems**: Break one big task (for example, plan company-wide event) into smaller sub-tasks wey specialized agents go handle (for example, budget agent, logistics agent, marketing agent).
  * **Virtual Assistants**: One main assistant agent dey hand over tasks like scheduling, research, and booking to other specialized agents.
  * **Automated Content Creation**: Na workflow wey one agent dey draft content, another one dey check say e correct and get di right tone, and third one dey publish am.

### Multi-Agent Patterns

You fit arrange multi-agent systems with different patterns, and di patterns decide how dem go interact:

  * **Sequential**: Agents dey work one after another for order wey dem set beforehand, like assembly line. Wetin one agent produce go become wetin di next one use as input.
  * **Concurrent**: Agents dey work at di same time on different parts of task, then dem go gather all di results together for di end.
  * **Conditional**: Di workflow dey follow different paths based on wetin one agent produce, like if-then-else statement.

## 2\. Microsoft Agent Framework Workflow Architecture

Agent Framework workflow system na advanced orchestration engine wey dem design to manage complex interactions between plenty agents. E use graph-based architecture wey dey follow [Pregel-style execution model](https://kowshik.github.io/JPregel/pregel_paper.pdf), where processing dey happen for synchronized steps wey dem dey call “supersteps.”

### Main Components

Three main parts make up di architecture:

1.  **Executors**: Dem na di basic units wey dey process things. For our examples, one `Agent` na type of executor. Each executor fit get plenty message handlers wey go run automatically based on di type of message wey e receive.
2.  **Edges**: Dem dey show di path wey messages dey follow between executors. Edges fit get conditions, so information fit follow different routes through di workflow graph.
3.  **Workflow**: Dis component dey coordinate di whole process, manage di executors and edges, and control di overall flow of execution. E dey make sure say dem process messages for di correct order and stream events so people fit monitor am.

*Diagram wey dey show di main components of di workflow system.*

Dis structure dey make am possible to build strong and scalable applications with basic patterns like sequential chains, fan-out/fan-in for parallel processing, and switch-case logic for conditional flows.

## 3\. Practical Examples and Code Analysis

Now, make we see how to implement different workflow patterns with di framework. We go look Python and .NET code for each example.

### Case 1: Basic Sequential Workflow

Na di simplest pattern, where dem dey pass one agent output straight to another one. Our example get hotel `FrontDesk` agent wey dey recommend travel, then one `Concierge` agent dey review di recommendation.

*Diagram of di basic FrontDesk -\> Concierge workflow.*

#### Background of di Example

One traveler ask for recommendation for Paris.

1.  Di `FrontDesk` agent, wey dem design to keep am brief, suggest say make dem visit Louvre Museum.
2.  Di `Concierge` agent, wey dey prefer authentic experiences, receive dis suggestion. E review di recommendation and give feedback, suggest another place wey dey more local and no too full of tourists.

#### Python Implementation Analysis

For di Python example, we first define and create di two agents, each with their own instructions.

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

Next, dem use di `WorkflowBuilder` to build di graph. Di `front_desk_agent` start di workflow and pass im response to di `reviewer_agent`. Di reviewer response na di workflow output.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Finally, dem run di workflow with di first user prompt.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Implementation Analysis

Di .NET implementation follow almost di same logic. First, dem define constants for di agents names and instructions.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Di .NET agents dey share Responses client wey use model from Microsoft Foundry project. `WorkflowBuilder` dey send di front desk recommendation go to di reviewer.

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

Dem go run di workflow with di user message, then stream di results back.

### Case 2: Multi-Step Sequential Workflow

Dis pattern add more agents to di basic sequence. E good for processes wey need plenty stages of improvement or transformation.

#### Background of di Example

One user ask for furniture quote based on description or image of living room.

1.  **Sales-Agent**: E identify di furniture items and make list.
2.  **Price-Agent**: E take di item list and give detailed price breakdown, including budget, mid-range, and premium options.
3.  **Quote-Agent**: E receive di list wey get prices and format am as formal quote document for Markdown.

*Diagram of di Sales -\> Price -\> Quote workflow.*

#### Python Implementation Analysis

Dem define three agents, each with special role. Dem build di workflow with `add_edge` to create chain: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Di input na text description of di room. Each agent dey pass im response to di next agent. Di quote agent response na di workflow output.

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

Di .NET example dey follow di Python version. Dem create three agents (`salesAgent`, `priceAgent`, `quoteAgent`) . Di `WorkflowBuilder` connect dem one after another.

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

Dem create di user message with both di image data (as bytes) and di text prompt. Di `InProcessExecution.RunStreamingAsync` method start di workflow, and dem collect di final output from di stream.

### Case 3: Concurrent Workflow

Dem dey use dis pattern when tasks fit happen at di same time to save time. E involve “fan-out” to plenty agents and “fan-in” to gather di results.

#### Background of di Example

One user ask to plan trip go Seattle.

1.  **Dispatcher (Fan-Out)**: Dem send di user request to two agents at di same time.
2.  **Researcher-Agent**: E research attractions, weather, and important things to consider for trip go Seattle for December.
3.  **Plan-Agent**: By itself, e create detailed travel plan for each day.
4.  **Aggregator (Fan-In)**: Dem gather wetin both di researcher and planner produce and present am together as di final result.

*Diagram of di concurrent Researcher and Planner workflow.*

#### Python Implementation Analysis

Di notebook use one `InputDispatcher` executor to send di same request to both agents. `WorkflowBuilder` then send di message to both agents and mark dem as output executors:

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

Both agents receive di original request on their own. Di planner create travel plan from dat request; e no fit use di researcher response for dis graph. Stream di workflow output events to show which answer come from `event.executor_id`; di order wey dem finish fit change, so no use where di response appear to decide wetin e mean.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

If di planner must use wetin di researcher find, use sequential edge instead of fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Di sequential graph dey pass di researcher output to di planner before di planner start. See di [sequential workflow example](#case-2-multi-step-sequential-workflow) to see di pattern.

#### .NET (C\#) Implementation Analysis

For .NET, dis pattern need clearer definition. Dem create custom executors (`ConcurrentStartExecutor` and `ConcurrentAggregationExecutor`) to handle di fan-out and fan-in logic.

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

Di `WorkflowBuilder` then use `AddFanOutEdge` and `AddFanInBarrierEdge` to build di graph with dis custom executors and di agents.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Case 4: Conditional Workflow

Conditional workflows add branching logic, wey allow di system to follow different paths based on results wey come out along di way.

#### Background of di Example

Dis workflow dey automate how dem create and publish technical tutorial.

1.  **Evangelist-Agent**: E write tutorial draft based on outline and URLs wey dem provide.
2.  **ContentReviewer-Agent**: E review di draft. E check whether di word count pass 200 words.
3.  **Conditional Branch**:
      * **If Dem Approve Am (`Yes`)**: Di workflow go continue to di `Publisher-Agent`.
      * **If Dem Reject Am (`No`)**: Di workflow go stop and show di reason for rejection.
4.  **Publisher-Agent**: If dem approve di draft, dis agent go save di content to Markdown file.

#### Python Implementation Analysis

Dis example use custom function, `select_targets`, to set up di conditional logic. Dem pass dis function to `add_multi_selection_edge_group` and e direct di workflow based on di `review_result` field from di reviewer output.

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

Dem use custom executors like `to_reviewer_result` to read di JSON output from agents and change am to strongly-typed objects wey di selection function fit inspect.

#### .NET (C\#) Implementation Analysis

For .NET, di drafter dey use Grounding with Bing Search connection for di project. Di reviewer structured response go become `ReviewResult`; typed edge conditions go choose either Code Interpreter publisher or di revision notice.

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

Na only `Yes` go reach `publishExecutor`; `No` send di reason and draft back for revision. Di review executor go reject any other value.

## Conclusion

Microsoft Agent Framework Workflow dey provide strong and flexible foundation to coordinate complex multi-agent systems. Developers fit use im graph-based architecture and main components to design and implement advanced workflows for both Python and .NET. Whether your application need simple sequential processing, parallel execution, or dynamic conditional logic, di framework get tools to build powerful, scalable, and type-safe solutions wey AI dey power.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->