# 使用 Microsoft Agent Framework Workflow 构建多智能体应用

本教程将指导你了解如何使用 Microsoft Agent Framework 构建多智能体应用。我们将探讨多智能体系统的核心概念，深入了解该框架 Workflow 组件的架构，并通过 Python 和 .NET 中针对不同工作流模式的实际示例进行讲解。

### 条件工作流的 Microsoft Foundry 先决条件

Lesson 8 条件工作流需要一个 Foundry 项目，以及一个支持 Responses API、结构化输出和示例内置工具的部署。它还需要一个连接到项目的付费 **Grounding with Bing Search** 资源。已登录的身份需要在项目中具有 **Foundry User** 角色，并拥有使用 Bing 连接的权限。请让具有 **Foundry Project Manager** 角色的项目管理员创建或更改连接。请按照[课程设置](../../../00-course-setup/README.md)进行 Azure 登录和连接设置。

## 1\. 了解多智能体系统

AI Agent 是一种超越标准大型语言模型 (LLM) 能力的系统。它能够感知环境、做出决策并采取行动来实现特定目标。多智能体系统由多个这样的智能体组成，它们协作解决单个智能体独自处理起来困难或不可能解决的问题。

### 常见应用场景

  * <strong>复杂问题求解</strong>：将大型任务（例如，规划公司范围的活动）分解为较小的子任务，并交由专门的智能体处理（例如，预算智能体、物流智能体、营销智能体）。
  * <strong>虚拟助手</strong>：由一个主助手智能体将日程安排、研究和预订等任务委派给其他专门的智能体。
  * <strong>自动化内容创作</strong>：一种工作流，其中一个智能体起草内容，另一个智能体检查其准确性和语气，第三个智能体发布内容。

### 多智能体模式

多智能体系统可以按多种模式组织，这些模式决定了智能体之间如何交互：

  * <strong>顺序模式</strong>：智能体按预先定义的顺序工作，如同装配线。一个智能体的输出会成为下一个智能体的输入。
  * <strong>并发模式</strong>：智能体并行处理任务的不同部分，并在最后汇总结果。
  * <strong>条件模式</strong>：工作流根据某个智能体的输出沿不同路径执行，类似于 if-then-else 语句。

## 2\. Microsoft Agent Framework Workflow 架构

Agent Framework 的工作流系统是一种先进的编排引擎，旨在管理多个智能体之间的复杂交互。它基于图架构构建，采用 [Pregel 风格的执行模型](https://kowshik.github.io/JPregel/pregel_paper.pdf)，在称为“superstep”的同步步骤中进行处理。

### 核心组件

该架构由三个主要部分组成：

1.  <strong>执行器</strong>：这些是基本的处理单元。在我们的示例中，`Agent` 是一种执行器。每个执行器可以有多个消息处理程序，它们会根据收到的消息类型自动调用。
2.  <strong>边</strong>：这些定义了消息在执行器之间传递的路径。边可以包含条件，从而允许信息在工作流图中动态路由。
3.  <strong>工作流</strong>：此组件负责编排整个过程，管理执行器、边以及整体执行流程。它确保消息按正确顺序处理，并流式传输事件以便进行可观测性分析。

*展示工作流系统核心组件的示意图。*

这种结构支持使用顺序链、用于并行处理的扇出/扇入以及用于条件流的 switch-case 逻辑等基本模式，构建稳健且可扩展的应用程序。

## 3\. 实例与代码分析

现在，让我们来看看如何使用该框架实现不同的工作流模式。对于每个示例，我们都会查看 Python 和 .NET 代码。

### 案例 1：基本顺序工作流

这是最简单的模式，一个智能体的输出会直接传递给另一个智能体。我们的场景涉及一位酒店 `FrontDesk` 智能体，它会提供旅行建议，然后由 `Concierge` 智能体进行审核。

*基本的前台 -\> 礼宾工作流示意图。*

#### 场景背景

一位旅行者请求推荐巴黎的游览地点。

1.  `FrontDesk` 智能体旨在简洁地给出建议，它推荐参观卢浮宫博物馆。
2.  `Concierge` 智能体优先考虑真实地道的体验，它收到这条建议后会进行审核并提供反馈，推荐一个更本地化、游客较少的替代地点。

#### Python 实现分析

在 Python 示例中，我们首先定义并创建两个智能体，每个智能体都有特定的指令。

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

接下来，使用 `WorkflowBuilder` 构建图。将 `front_desk_agent` 设置为起点，并创建一条边，将其输出连接到 `reviewer_agent`。

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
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

.NET 实现遵循非常相似的逻辑。首先，为智能体的名称和指令定义常量。

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET 智能体共享一个来自 Microsoft Foundry 项目的模型支持型 Responses 客户端。`WorkflowBuilder` 将前台的建议路由给审核者。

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

然后使用用户消息运行工作流，并将结果流式传回。

### 案例 2：多步骤顺序工作流

此模式扩展了基本顺序流程，加入了更多智能体。它非常适合需要多个阶段进行优化或转换的流程。

#### 场景背景

用户提供一张客厅图片，并请求家具报价。

1.  <strong>销售智能体</strong>：识别图片中的家具，并创建清单。
2.  <strong>价格智能体</strong>：接收家具清单并提供详细的价格明细，包括经济型、中档和高端选项。
3.  <strong>报价智能体</strong>：接收已标价的清单，并将其整理成正式的 Markdown 报价文档。

*销售 -\> 价格 -\> 报价工作流示意图。*

#### Python 实现分析

这里定义了三个智能体，每个智能体都有专门的职责。使用 `add_edge` 构建工作流，创建如下链：`sales_agent` -\> `price_agent` -\> `quote_agent`。

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

输入是一个 `ChatMessage`，其中包含文本和图像 URI。框架负责将每个智能体的输出传递给顺序中的下一个智能体，直到生成最终报价。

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

#### .NET (C\#) 实现分析

.NET 示例与 Python 版本相似。创建三个智能体（`salesAgent`、`priceAgent`、`quoteAgent`）。`WorkflowBuilder` 按顺序将它们连接起来。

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

用户消息由图像数据（以字节形式）和文本提示共同构建。`InProcessExecution.RunStreamingAsync` 方法启动工作流，并从流中捕获最终输出。

### 案例 3：并发工作流

当任务可以同时执行以节省时间时，就会使用此模式。它涉及将请求“扇出”给多个智能体，并将结果“扇入”汇总。

#### 场景背景

用户请求规划一次西雅图之旅。

1.  **分发器（扇出）**：同时将用户的请求发送给两个智能体。
2.  <strong>研究智能体</strong>：研究 12 月前往西雅图旅行的景点、天气和重要注意事项。
3.  <strong>规划智能体</strong>：独立制定详细的逐日旅行行程。
4.  **聚合器（扇入）**：收集研究智能体和规划智能体的输出，并将它们一起作为最终结果呈现。

*研究者和规划者并发工作流示意图。*

#### Python 实现分析

该笔记本使用 `InputDispatcher` 执行器将同一个请求发送给两个智能体。然后，`WorkflowBuilder` 将该消息扇出，并将两个智能体指定为输出执行器：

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

两个智能体都会独立接收原始请求。规划者根据该请求制定行程；在此图中，它无法使用研究者的响应。将工作流的输出事件流式传出，以便使用各自的 `event.executor_id` 标记答案；完成顺序可能不同，因此不要根据响应的位置赋予其含义。

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

如果规划者必须使用研究者的发现，请使用顺序边而不是扇出：

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

顺序图会先将研究者的输出传递给规划者，然后规划者才开始运行。有关此模式，请参阅[顺序工作流示例](#case-2-multi-step-sequential-workflow)。

#### .NET (C\#) 实现分析

在 .NET 中，此模式需要更明确的定义。需要创建自定义执行器（`ConcurrentStartExecutor` 和 `ConcurrentAggregationExecutor`）来处理扇出和扇入逻辑。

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

然后，`WorkflowBuilder` 使用 `AddFanOutEdge` 和 `AddFanInBarrierEdge`，通过这些自定义执行器和智能体构建图。

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### 案例 4：条件工作流

条件工作流引入了分支逻辑，使系统能够根据中间结果选择不同的执行路径。

#### 场景背景

此工作流可自动创建并发布技术教程。

1.  <strong>布道者智能体</strong>：根据给定的大纲和 URL 撰写教程草稿。
2.  <strong>内容审核者智能体</strong>：审核草稿，并检查字数是否超过 200 个单词。
3.  <strong>条件分支</strong>：
      * **如果通过 (`Yes`)**：工作流继续进入 `Publisher-Agent`。
      * **如果未通过 (`No`)**：工作流停止并输出未通过的原因。
4.  <strong>发布者智能体</strong>：如果草稿通过审核，此智能体会将内容保存到 Markdown 文件。

#### Python 实现分析

此示例使用自定义函数 `select_targets` 实现条件逻辑。该函数被传递给 `add_multi_selection_edge_group`，并根据审核者输出中的 `review_result` 字段来指引工作流。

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

使用 `to_reviewer_result` 等自定义执行器来解析智能体的 JSON 输出，并将其转换为强类型对象，以便选择函数检查这些对象。

#### .NET (C\#) 实现分析

在 .NET 中，起草者使用项目的 Grounding with Bing Search 连接。审核者的结构化响应会成为 `ReviewResult`；带类型的边条件会选择 Code Interpreter 发布者或修改通知。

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

只有 `Yes` 会到达 `publishExecutor`；`No` 会将原因和草稿发送回去进行修改。审核执行器会拒绝任何其他值。

## 结论

Microsoft Agent Framework Workflow 为编排复杂的多智能体系统提供了稳健而灵活的基础。借助其基于图的架构和核心组件，开发者可以使用 Python 和 .NET 设计并实现复杂的工作流。无论你的应用需要简单的顺序处理、并行执行还是动态条件逻辑，该框架都提供了构建功能强大、可扩展且类型安全的 AI 驱动解决方案所需的工具。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->