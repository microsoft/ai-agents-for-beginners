# 使用 Microsoft Agent Framework Workflow 构建多智能体应用

本教程将引导你了解如何使用 Microsoft Agent Framework 构建多智能体应用。我们将探讨多智能体系统的核心概念，深入了解框架中 Workflow 组件的架构，并通过 Python 和 .NET 的实际示例，逐步讲解不同的工作流模式。

### 条件工作流的 Microsoft Foundry 先决条件

第 8 课中的条件工作流需要一个 Foundry 项目，并且项目部署支持 Responses API、结构化输出和示例内置工具。此外，还需要一个付费的 **Bing Search Grounding** 资源连接到该项目。已登录的身份需要拥有项目上的 **Foundry 用户** 角色，并且有权使用 Bing 连接。请联系具有 **Foundry 项目管理员** 角色的项目管理员来创建或更改该连接。请参阅 [课程设置](../../../00-course-setup/README.md) 了解 Azure 登录和连接设置。

## 1\. 了解多智能体系统

AI 代理是一种超越标准大型语言模型 (LLM)能力的系统。它能够感知环境、做出决策并采取行动以实现特定目标。多智能体系统由多个代理协作组成，用于解决单个代理独自处理时困难重重甚至无法解决的问题。

### 常见应用场景

  * <strong>复杂问题求解</strong>: 将一项大型任务拆分 (例如，筹办公司级活动) 为由专用代理处理的较小子任务 (例如，预算代理、后勤代理、营销代理).
  * <strong>虚拟助手</strong>: 由一个主助手代理将日程安排、研究和预订等任务委派给其他专用代理。
  * <strong>自动化内容创建</strong>: 一种工作流：一个代理起草内容，另一个代理检查其准确性和语气，第三个代理负责发布。

### 多智能体模式

多智能体系统可以采用多种模式组织，这些模式决定了代理之间的交互方式：

  * <strong>顺序</strong>: 代理按照预定义的顺序工作，如同装配线。一个代理的输出会成为下一个代理的输入。
  * <strong>并发</strong>: 代理并行处理任务的不同部分，并在最后汇总结果。
  * <strong>条件</strong>: 工作流根据代理的输出沿不同路径运行，类似于 if-then-else 语句。

## 2\. Microsoft Agent Framework Workflow 架构

Agent Framework 的工作流系统是一种先进的编排引擎，旨在管理多个代理之间的复杂交互。它基于图架构构建，并采用 [Pregel 风格的执行模型](https://kowshik.github.io/JPregel/pregel_paper.pdf)，处理过程以称为“超步”的同步步骤进行。

### 核心组件

该架构由三个主要部分组成：

1.  <strong>执行器</strong>: 这是基本的处理单元。在我们的示例中， `Agent` 是一种执行器。每个执行器可以有多个消息处理程序，系统会根据收到的消息类型自动调用相应的处理程序。
2.  <strong>边</strong>: 这些定义了消息在执行器之间传递的路径。边可以带有条件，从而允许信息在工作流图中动态路由。
3.  <strong>工作流</strong>: 此组件负责编排整个过程，管理执行器、边以及整体执行流程。它确保按正确顺序处理消息，并流式传输事件以便进行观测。

*展示工作流系统核心组件的示意图.*

这种结构支持使用顺序链、扇出/并行处理的扇入，以及用于条件流程的 switch-case 逻辑等基本模式，构建稳健且可扩展的应用。

## 3\. 实践示例与代码分析

现在，让我们了解如何使用该框架实现不同的工作流模式。每个示例都将介绍 Python 和 .NET 代码。

### 案例 1：基本顺序工作流

这是最简单的模式，一个代理的输出会直接传递给另一个代理。我们的场景中有一位酒店 `FrontDesk` 代理会提供旅行建议，然后由一位 `Concierge` 代理进行审核。

*基本前台 -\> 礼宾部工作流示意图.*

#### 场景背景

一位旅行者请求推荐巴黎的游览地点。

1.  这位 `FrontDesk` 代理以简洁为目标，建议参观卢浮宫博物馆。
2.  这位 `Concierge` 代理注重真实的体验，收到建议后会进行审核并提供反馈，推荐一个更本地化、游客较少的替代选项。

#### Python 实现分析

在 Python 示例中，我们首先定义并创建两个代理，并为每个代理指定特定指令。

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

接下来，使用 `WorkflowBuilder` 来构建图。 `front_desk_agent` 会启动工作流，并将其响应传递给 `reviewer_agent`。审核代理的响应就是工作流的输出。

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

最后，使用初始用户提示运行工作流。

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) 实现分析

.NET 实现采用了非常相似的逻辑。首先，为代理名称和指令定义常量。

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET 代理共享一个由 Microsoft Foundry 项目提供、由模型支持的 Responses 客户端。 `WorkflowBuilder` 会将前台的建议路由给审核代理。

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

随后，使用用户消息运行工作流，并流式返回结果。

### 案例 2：多步骤顺序工作流

此模式扩展了基本顺序流程，加入了更多代理。它非常适合需要多个阶段进行改进或转换的流程。

#### 场景背景

用户根据客厅的描述或图片请求家具报价。

1.  <strong>销售代理</strong>: 识别家具，并创建清单。
2.  <strong>价格代理</strong>: 根据家具清单提供详细的价格明细，包括经济型、中档和高端选项。
3.  <strong>报价代理</strong>: 接收已标价的清单，并将其整理为 Markdown 格式的正式报价单。

*销售 -\> 价格 -\> 报价工作流示意图.*

#### Python 实现分析

定义了三个代理，每个代理都担任专门的角色。使用 `add_edge` 构建工作流链： `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

输入是对房间的文字描述。每个代理都会将其响应传递给下一个代理。报价代理的响应就是工作流的输出。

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

#### .NET (C\#) 实现分析

.NET 示例与 Python 版本相对应。创建了三个代理 (`salesAgent`, `priceAgent`, `quoteAgent`) 。使用 `WorkflowBuilder` 将它们按顺序连接起来。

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

用户消息由图像数据 (（字节形式）) 和文本提示共同构成。 `InProcessExecution.RunStreamingAsync` 方法会启动工作流，并从流中捕获最终输出。

### 案例 3：并发工作流

当任务可以同时执行以节省时间时，就可以使用此模式。它将任务“扇出”给多个代理，并通过“扇入”汇总结果。

#### 场景背景

用户请求规划一次西雅图之旅。

1.  **分派器 (扇出)**: 用户的请求同时发送给两个代理。
2.  <strong>研究代理</strong>: 研究 12 月前往西雅图旅行的景点、天气和重要注意事项。
3.  <strong>规划代理</strong>: 独立制定详细的逐日旅行行程。
4.  **汇总器 (扇入)**: 收集研究代理和规划代理的输出，并将其一并呈现为最终结果。

*研究代理与规划代理并发工作流示意图.*

#### Python 实现分析

该笔记本使用一个 `InputDispatcher` 执行器，将相同的请求发送给两个代理。 `WorkflowBuilder` 随后将该消息扇出，并将两个代理指定为输出执行器：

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

两个代理各自独立接收原始请求。规划代理根据该请求制定行程；在此图中，它无法使用研究代理的响应。流式传输工作流的输出事件，并用其 `event.executor_id`标记每个答案；完成顺序可能不同，因此不要根据响应位置来判断答案的含义。

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

如果规划代理必须使用研究结果，请改用顺序边，而不是扇出：

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

此顺序图会先将研究代理的输出传递给规划代理，然后再运行规划代理。请参阅 [顺序工作流示例](#case-2-multi-step-sequential-workflow) 了解该模式。

#### .NET (C\#) 实现分析

在 .NET 中，此模式需要更明确的定义。创建自定义执行器 (`ConcurrentStartExecutor` 和 `ConcurrentAggregationExecutor`) 来处理扇出和扇入逻辑。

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

随后， `WorkflowBuilder` 使用 `AddFanOutEdge` 和 `AddFanInBarrierEdge` 将这些自定义执行器与代理构建成图。

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### 案例 4：条件工作流

条件工作流引入分支逻辑，使系统能够根据中间结果选择不同的执行路径。

#### 场景背景

此工作流可自动创建并发布技术教程。

1.  <strong>技术布道代理</strong>: 根据给定的大纲和 URL 撰写教程草稿。
2.  <strong>内容审核代理</strong>: 审核草稿，并检查字数是否超过 200 字。
3.  <strong>条件分支</strong>:
      * **如果获批 (`Yes`)**: 工作流将继续到 `Publisher-Agent`.
      * **如果未通过 (`No`)**: 工作流将停止，并输出未通过的原因。
4.  <strong>发布代理</strong>: 如果草稿获批，此代理会将内容保存到 Markdown 文件。

#### Python 实现分析

此示例使用自定义函数 `select_targets`来实现条件逻辑。该函数会传递给 `add_multi_selection_edge_group` ，并根据审核员输出中的 `review_result` 字段来决定工作流的走向。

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

自定义执行器（例如 `to_reviewer_result` ）用于解析代理的 JSON 输出，并将其转换为强类型对象，以供选择函数检查。

#### .NET (C\#) 实现分析

在 .NET 中，起草代理使用项目的 Grounding with Bing Search 连接。审核员的结构化响应会变为一个 `ReviewResult`；类型化的边条件会选择 Code Interpreter 发布器或修订通知。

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

只有 `Yes` 才会到达 `publishExecutor`; `No` ，将原因和草稿发回以供修订。审核执行器会拒绝其他任何值。

## 结论

Microsoft Agent Framework Workflow 为编排复杂的多智能体系统提供了稳健而灵活的基础。借助其基于图的架构和核心组件，开发人员可以在 Python 和 .NET 中设计并实现复杂的工作流。无论应用需要简单的顺序处理、并行执行，还是动态条件逻辑，该框架都能提供相应工具，帮助构建强大、可扩展且类型安全的 AI 解决方案。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->