# How to Build Multi-Agent Applications with Microsoft Agent Framework Workflow

Dis tutorial go guide you make you understand and build multi-agent applications wit Microsoft Agent Framework. We go explore di main ideas of multi-agent systems, look well well into di architecture of di framework Workflow component, and go through practical examples for both Python and .NET for different workflow patterns.

### Wetin you need from Microsoft Foundry for conditional workflow

Di Lesson 8 conditional workflow need Foundry project wey get deployment wey support Responses API, structured output, and di sample built-in tools. E still need paid **Grounding with Bing Search** resource wey connect to di project. Di identity wey don sign in need **Foundry User** for di project and permission to use di Bing connection. Ask project administrator wey get **Foundry Project Manager** to create or change di connection. Follow [Course Setup](../../../00-course-setup/README.md) for Azure sign-in and connection setup.

## 1\. Understand Multi-Agent Systems

AI Agent na system wey fit do pass wetin normal Large Language Model (LLM) fit do. E fit notice wetin dey happen around am, make decisions, and take actions to achieve special goals. Multi-agent system get plenty of dese agents wey dey work together to solve problem wey go hard or no go possible for one agent to handle alone.

### Common ways wey people dey use am

  * **Solve Hard Problems**: Break big task (e.g., plan event for di whole company) into smaller sub-tasks wey special agents go handle (e.g., budget agent, logistics agent, marketing agent).
  * **Virtual Assistants**: One main assistant agent dey give tasks like scheduling, research, and booking to other special agents.
  * **Automatic Content Creation**: Workflow wey one agent dey write content, another dey check if e correct and get di right tone, and third one dey publish am.

### Multi-Agent Patterns

People fit arrange multi-agent systems in different patterns, and na dem dey determine how di agents go work together:

  * **One-by-One**: Agents dey work in order wey dem don set before, like assembly line. Wetin one agent produce go become wetin di next agent receive.
  * **At Di Same Time**: Agents dey work together on different parts of one task, then dem go join all di results together at di end.
  * **Conditional**: Di workflow dey follow different paths based on wetin one agent produce, like if-then-else statement.

## 2\. Di Microsoft Agent Framework Workflow Architecture

Di Agent Framework workflow system na advanced orchestration engine wey dem design to manage complex interactions between plenty agents. Dem build am on graph-based architecture wey dey use [Pregel-style execution model](https://kowshik.github.io/JPregel/pregel_paper.pdf), where processing dey happen in steps wey dem synchronize, wey dem dey call "supersteps."

### Main Components

Three main parts dey make up di architecture:

1.  **Executors**: Na dem be di main units wey dey process things. For our examples, `Agent` na one kind executor. Each executor fit get plenty message handlers wey system go call automatically based on di kind message wey e receive.
2.  **Edges**: Dem dey show di path wey messages dey follow between executors. Edges fit get conditions, so dem fit route information through di workflow graph in different ways.
3.  **Workflow**: Dis component dey organize di whole process, manage di executors, edges, and di general flow of execution. E dey make sure say dem process messages in di correct order and dey send events as stream so people fit observe wetin dey happen.

*Diagram wey dey show di main components of di workflow system.*

Dis structure dey make am possible to build strong applications wey fit grow, using basic patterns like one-by-one chains, fan-out/fan-in for parallel processing, and switch-case logic for conditional flows.

## 3\. Practical Examples and Code Analysis

Now make we look how to use di framework implement different workflow patterns. We go check Python and .NET code for each example.

### Case 1: Basic One-by-One Workflow

Dis na di simplest pattern, where one agent dey pass wetin e produce straight to another agent. Our example na hotel `FrontDesk` agent wey dey recommend where person fit travel go, and `Concierge` agent go check di recommendation.

*Diagram of di basic FrontDesk -\> Concierge workflow.*

#### Background of Di Example

One traveler ask for recommendation for Paris.

1.  Di `FrontDesk` agent, wey dem design to talk short, recommend say make dem visit Louvre Museum.
2.  Di `Concierge` agent, wey dey put real local experiences first, receive di suggestion. E check di recommendation and give feedback, recommend another place wey local people dey go more and tourists no too dey visit.

#### Python Implementation Analysis

For di Python example, we first define and create di two agents, and give each one special instructions.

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

Next, dem use `WorkflowBuilder` to build di graph. Dem set `front_desk_agent` as di starting point, and create edge wey connect wetin e produce to `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Last, dem run di workflow with di first prompt from di user.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Implementation Analysis

Di .NET implementation dey follow almost di same logic. First, dem define constants for di agents' names and instructions.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Di .NET agents dey share Responses client wey dey use model from di Microsoft Foundry project. `WorkflowBuilder` dey send di front desk recommendation go to di person wey dey review am.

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

Den dem run di workflow with di user's message, and send di results back as stream.

### Case 2: One-by-One Workflow with Plenty Steps

Dis pattern add more agents to di basic sequence. E good for processes wey need plenty stages to improve or change something.

#### Background of Di Example

User send picture of sitting room and ask for furniture price quote.

1.  **Sales-Agent**: E identify di furniture items for di picture and make list.
2.  **Price-Agent**: E take di list of items and provide detailed price breakdown, with budget, mid-range, and premium choices.
3.  **Quote-Agent**: E receive di list with prices and arrange am as formal quote document in Markdown.

*Diagram of di Sales -\> Price -\> Quote workflow.*

#### Python Implementation Analysis

Dem define three agents, and give each one special work. Dem build di workflow with `add_edge` to make chain: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Di input na `ChatMessage` wey get both text and image URI. Di framework dey pass wetin each agent produce to di next one in di sequence, until e generate di final quote.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) Implementation Analysis

Di .NET example dey follow di Python version. Dem create three agents (`salesAgent`, `priceAgent`, `quoteAgent`). Di `WorkflowBuilder` dey connect dem one after another.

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

Dem build di user's message with both di image data (as bytes) and di text prompt. Di `InProcessExecution.RunStreamingAsync` method dey start di workflow, and dem collect di final output from di stream.

### Case 3: Concurrent Workflow

Dem dey use dis pattern when agents fit do tasks at di same time to save time. E get "fan-out" to plenty agents, and "fan-in" to join all di results.

#### Background of Di Example

User ask dem to plan trip to Seattle.

1.  **Dispatcher (Fan-Out)**: Dem send di user's request to two agents at di same time.
2.  **Researcher-Agent**: E research places to visit, weather, and important things to consider for trip to Seattle for December.
3.  **Plan-Agent**: E dey create detailed travel plan for each day by itself.
4.  **Aggregator (Fan-In)**: Dem collect wetin both di researcher and di planner produce and present dem together as di final result.

*Diagram of di concurrent Researcher and Planner workflow.*

#### Python Implementation Analysis

Di notebook dey use `InputDispatcher` executor to send di same request to both agents. `WorkflowBuilder` come send dat message to both agents and choose dem both as output executors:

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

Both agents dey receive di original request separately. Di planner dey make travel plan from dat request; e no fit use di researcher's response for dis graph. Stream di workflow output events to show which answer come from which `event.executor_id`; dem fit finish in different order, so no use di position of response to decide wetin e mean.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

If di planner must use wetin di researcher discover, use sequential edge instead of fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Di sequential graph dey pass wetin di researcher produce to di planner before di planner start work. See di [sequential workflow example](#case-2-multi-step-sequential-workflow) for di pattern.

#### .NET (C\#) Implementation Analysis

For .NET, dem need define dis pattern more clearly. Dem create custom executors (`ConcurrentStartExecutor` and `ConcurrentAggregationExecutor`) to handle di fan-out and fan-in logic.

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

Di `WorkflowBuilder` come use `AddFanOutEdge` and `AddFanInBarrierEdge` to build di graph with dese custom executors and agents.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Case 4: Conditional Workflow

Conditional workflows dey add branching logic, wey allow di system to follow different paths based on results wey come out in di middle of di process.

#### Background of Di Example

Dis workflow dey automate how to create and publish technical tutorial.

1.  **Evangelist-Agent**: E dey write first draft of di tutorial based on outline and URLs dem give am.
2.  **ContentReviewer-Agent**: E dey check di draft. E dey see if di word count pass 200 words.
3.  **Conditional Branch**:
      * **If Dem Approve (`Yes`)**: Di workflow go continue to di `Publisher-Agent`.
      * **If Dem Reject (`No`)**: Di workflow go stop and show di reason why dem reject am.
4.  **Publisher-Agent**: If dem approve di draft, dis agent go save di content as Markdown file.

#### Python Implementation Analysis

Dis example dey use custom function, `select_targets`, to do di conditional logic. Dem dey pass dis function to `add_multi_selection_edge_group` and e dey direct di workflow based on di `review_result` field from wetin di reviewer produce.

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
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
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

Dem dey use custom executors like `to_reviewer_result` to read JSON output from di agents and change am to strongly-typed objects wey di selection function fit check.

#### .NET (C\#) Implementation Analysis

For .NET, di person wey dey write di first draft dey use Grounding with Bing Search connection from di project. Di reviewer's structured response go become `ReviewResult`; typed edge conditions dey choose either Code Interpreter publisher or di notice to revise am.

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

Na only `Yes` dey reach `publishExecutor`; `No` dey send di reason and draft back make dem revise am. Di review executor dey reject any other value.

## Conclusion

Microsoft Agent Framework Workflow dey provide strong and flexible foundation to organize complex multi-agent systems. When developers use di graph-based architecture and main components, dem fit design and build advanced workflows for both Python and .NET. Whether your application need simple one-by-one processing, parallel execution, or conditional logic wey fit change as e dey run, di framework get tools to build powerful, scalable, and type-safe AI-powered solutions.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->