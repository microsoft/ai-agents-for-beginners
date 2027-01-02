# 使用 Microsoft Agent Framework Workflow 建立多代理應用程式

本教學將引導你了解如何使用 Microsoft Agent Framework 建立多代理應用程式。我們會探討多代理系統的核心概念，深入了解框架中 Workflow 元件的架構，並透過 Python 和 .NET 的實用範例，逐步介紹不同的工作流程模式。

### 條件式工作流程的 Microsoft Foundry 先決條件

第 8 課的條件式工作流程需要一個 Foundry 專案，並具備支援 Responses API、結構化輸出和範例內建工具的部署。此外，亦需要連接至專案的付費 **Grounding with Bing Search** 資源。已登入的身分需要在專案中具備 **Foundry User** 角色，並獲准使用 Bing 連線。請聯絡具備 **Foundry Project Manager** 角色的專案管理員建立或變更連線。請參閱 [課程設定](../../../00-course-setup/README.md) 以了解 Azure 登入和連線設定。

## 1\. 了解多代理系統

AI 代理是一種超越標準大型語言模型 (LLM)能力的系統。它可以感知周遭環境、作出決策，並採取行動以達成特定目標。多代理系統由多個代理協作組成，用以解決單一代理難以或無法獨自處理的問題。

### 常見應用情境

  * <strong>複雜問題解決</strong>: 將大型工作拆分 (例如，規劃公司大型活動) 成由專責代理處理的較小子工作 (例如，預算代理、物流代理、市場推廣代理).
  * <strong>虛擬助理</strong>: 由主要助理代理將排程、研究和預訂等工作，委派給其他專責代理。
  * <strong>自動化內容創作</strong>: 一個由某個代理撰寫內容、另一個代理審核其準確性和語氣，第三個代理負責發佈的工作流程。

### 多代理模式

多代理系統可以採用多種模式組織，這些模式會決定代理之間的互動方式：

  * <strong>循序</strong>: 代理按預先定義的次序工作，如同生產線。某個代理的輸出會成為下一個代理的輸入。
  * <strong>並行</strong>: 代理平行處理工作的不同部分，並在最後匯總結果。
  * <strong>條件式</strong>: 工作流程會根據代理的輸出採取不同路徑，類似 if-then-else 陳述式。

## 2\. Microsoft Agent Framework Workflow 架構

Agent Framework 的工作流程系統是一個進階協調引擎，專為管理多個代理之間的複雜互動而設計。它採用圖形架構，並使用 [Pregel 風格的執行模型](https://kowshik.github.io/JPregel/pregel_paper.pdf)，處理程序會以稱為「超步」的同步步驟進行。

### 核心元件

此架構由三個主要部分組成：

1.  <strong>執行器</strong>: 這些是基本的處理單位。在我們的範例中， `Agent` 是一種執行器。每個執行器可以有多個訊息處理常式，系統會根據收到的訊息類型自動呼叫相應的處理常式。
2.  <strong>邊</strong>: 這些定義訊息在執行器之間傳遞的路徑。邊可以設有條件，讓資訊在工作流程圖中動態路由。
3.  <strong>工作流程</strong>: 此元件會協調整個程序，管理執行器、邊，以及整體執行流程。它會確保訊息按正確次序處理，並串流事件以便觀察執行情況。

*說明工作流程系統核心元件的示意圖.*

這種結構可運用循序鏈、扇出/扇入並行處理，以及用於條件流程的 switch-case 邏輯等基本模式，建立穩健且可擴展的應用程式。

## 3\. 實用範例與程式碼分析

現在，讓我們探討如何使用此框架實作不同的工作流程模式。每個範例都會介紹 Python 和 .NET 程式碼。

### 案例 1：基本循序工作流程

這是最簡單的模式，一個代理的輸出會直接傳遞給另一個代理。我們的情境涉及一個酒店 `FrontDesk` 代理，負責提出旅遊建議，再由一個 `Concierge` 代理審核。

*基本 FrontDesk -\> Concierge 工作流程示意圖.*

#### 情境背景

一位旅客請人推薦巴黎的景點。

1.  這個 `FrontDesk` 代理以簡潔為設計目標，建議遊覽羅浮宮博物館。
2.  這個 `Concierge` 代理重視地道體驗，收到建議後會進行審核，並提供意見，建議改去更具本地特色、較少遊客的地方。

#### Python 實作分析

在 Python 範例中，我們首先定義並建立兩個代理，並為各自設定特定指示。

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

接着，使用 `WorkflowBuilder` 建構圖形。 `front_desk_agent` 會啟動工作流程，並將其回應傳遞給 `reviewer_agent`。審核代理的回應就是工作流程的輸出。

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

最後，使用初始使用者提示來執行工作流程。

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) 實作分析

.NET 實作採用非常相似的邏輯。首先，為代理的名稱和指示定義常數。

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET 代理會共用一個由 Microsoft Foundry 專案提供模型支援的 Responses 用戶端。 `WorkflowBuilder` 會將前台的建議傳遞給審核代理。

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

然後使用使用者的訊息執行工作流程，並串流傳回結果。

### 案例 2：多步驟循序工作流程

此模式是在基本循序流程中加入更多代理。它非常適合需要多個階段進行完善或轉換的程序。

#### 情境背景

使用者根據客廳的文字描述或圖片，要求提供家具報價。

1.  <strong>銷售代理</strong>: 識別家具項目並建立清單。
2.  <strong>價格代理</strong>: 接收項目清單，並提供詳細價格明細，包括經濟、中階和高級選項。
3.  <strong>報價代理</strong>: 接收已列出價格的項目，並將其整理成 Markdown 格式的正式報價文件。

*銷售 -\> 價格 -\> 報價工作流程示意圖.*

#### Python 實作分析

此處定義了三個代理，各自負責專門的工作。使用 `add_edge` 建立鏈結，以建構工作流程： `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

輸入是對房間的文字描述。每個代理都會將其回應傳遞給下一個代理。報價代理的回應就是工作流程的輸出。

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

#### .NET (C\#) 實作分析

.NET 範例與 Python 版本相似。建立了三個代理 (`salesAgent`, `priceAgent`, `quoteAgent`) 。 `WorkflowBuilder` 會依序將它們連接起來。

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

使用者的訊息會同時包含圖片資料 (（以位元組形式）) 和文字提示。 `InProcessExecution.RunStreamingAsync` 方法會啟動工作流程，並從串流中擷取最終輸出。

### 案例 3：並行工作流程

當工作可以同時執行以節省時間時，便會採用此模式。此模式會將工作「扇出」至多個代理，再「扇入」匯總結果。

#### 情境背景

使用者要求規劃一趟西雅圖之旅。

1.  **派發器 (扇出)**: 使用者的要求會同時傳送給兩個代理。
2.  <strong>研究代理</strong>: 研究西雅圖景點、天氣，以及 12 月出遊的主要注意事項。
3.  <strong>行程規劃代理</strong>: 獨立制定詳細的逐日旅遊行程。
4.  **匯總器 (扇入)**: 收集研究代理和規劃代理的輸出，並將兩者一併呈現為最終結果。

*並行研究代理與行程規劃代理工作流程示意圖.*

#### Python 實作分析

筆記本使用一個 `InputDispatcher` 執行器，將相同要求傳送給兩個代理。 `WorkflowBuilder` 接着會將訊息扇出，並指定兩個代理為輸出執行器：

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

兩個代理會各自獨立接收原始要求。行程規劃代理會根據該要求建立行程；在此圖形中，它無法使用研究代理的回應。串流工作流程的輸出事件，並為每個答案標示其 `event.executor_id`；完成次序可能不同，因此不要根據回應的位置判斷其含義。

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

如果行程規劃代理必須使用研究代理的結果，請改用循序邊，而非扇出：

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

循序圖形會先將研究代理的輸出傳遞給行程規劃代理，再由後者執行。模式請參閱 [循序工作流程範例](#case-2-multi-step-sequential-workflow) 。

#### .NET (C\#) 實作分析

在 .NET 中，此模式需要更明確的定義。建立自訂執行器 (`ConcurrentStartExecutor` 和 `ConcurrentAggregationExecutor`) ，以處理扇出和扇入邏輯。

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

接着， `WorkflowBuilder` 會使用 `AddFanOutEdge` 和 `AddFanInBarrierEdge` ，以這些自訂執行器和代理建構圖形。

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### 案例 4：條件式工作流程

條件式工作流程會加入分支邏輯，讓系統根據中間結果採取不同路徑。

#### 情境背景

此工作流程會自動建立及發佈技術教學內容。

1.  <strong>技術推廣代理</strong>: 根據指定的大綱和 URL 撰寫教學內容草稿。
2.  <strong>內容審核代理</strong>: 審核草稿，並檢查字數是否超過 200 字。
3.  <strong>條件式分支</strong>:
      * **如獲批准 (`Yes`)**: 工作流程會繼續執行至 `Publisher-Agent`.
      * **如不獲批准 (`No`)**: 工作流程會停止，並輸出不獲批准的原因。
4.  <strong>發佈代理</strong>: 如果草稿獲得批准，此代理便會將內容儲存至 Markdown 檔案。

#### Python 實作分析

此範例使用自訂函式 `select_targets`實作條件式邏輯。此函式會傳遞給 `add_multi_selection_edge_group` ，並根據審核者輸出中的 `review_result` 欄位，決定工作流程的走向。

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

自訂執行器，例如 `to_reviewer_result` ，會用來剖析代理輸出的 JSON，並將其轉換為強型別物件，讓選擇函式能夠檢查這些物件。

#### .NET (C\#) 實作分析

在 .NET 中，草稿撰寫代理會使用專案中的 Grounding with Bing Search 連線。審核者的結構化回應會成為一個 `ReviewResult`；具型別的邊條件會選擇 Code Interpreter 發佈代理，或修訂通知。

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

只有 `Yes` 會進入 `publishExecutor`; `No` ，將原因和草稿傳回以供修訂。審核執行器會拒絕任何其他值。

## 結論

Microsoft Agent Framework Workflow 為協調複雜的多代理系統提供穩健而靈活的基礎。透過運用其圖形架構和核心元件，開發人員可以使用 Python 和 .NET 設計及實作複雜的工作流程。無論應用程式需要簡單的循序處理、平行執行，還是動態條件式邏輯，此框架都能提供所需工具，助你建立強大、可擴展且具型別安全的 AI 解決方案。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->