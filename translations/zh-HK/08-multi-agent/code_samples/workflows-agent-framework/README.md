# 使用 Microsoft Agent Framework Workflow 建置多代理程式應用程式

本教學將引導你了解如何使用 Microsoft Agent Framework 建置多代理程式應用程式。我們會探討多代理程式系統的核心概念，深入了解 Framework 的 Workflow 元件架構，並透過 Python 和 .NET 的實例，逐步講解不同的工作流程模式。

### 條件式工作流程的 Microsoft Foundry 先決條件

第 8 課的條件式工作流程需要一個 Foundry 專案，其部署須支援 Responses API、結構化輸出及範例內建工具。它亦需要已連接至專案的付費 **Grounding with Bing Search** 資源。已登入的身分需要在專案上具有 **Foundry User** 角色，以及使用 Bing 連線的權限。請聯絡具有 **Foundry Project Manager** 角色的專案管理員，以建立或變更連線。請按照 [課程設定](../../../00-course-setup/README.md) 進行 Azure 登入和連線設定。

## 1\. 了解多代理程式系統

AI 代理程式是一種超越標準大型語言模型能力的系統 (LLM)。它可以感知環境、作出決策，並採取行動以達成特定目標。多代理程式系統由多個代理程式組成，彼此協作解決單一代理程式難以或無法獨自處理的問題。

### 常見應用情境

  * <strong>複雜問題解決</strong>: 將大型任務拆解 (（例如規劃公司大型活動）) 為較小的子任務，交由專門代理程式處理 (（例如預算代理程式、物流代理程式、市場推廣代理程式）).
  * <strong>虛擬助理</strong>: 由主要助理代理程式將排程、研究和預訂等工作委派給其他專門代理程式。
  * <strong>自動化內容創作</strong>: 一個由代理程式草擬內容、另一個檢查內容的準確度和語氣，再由第三個代理程式發布的工作流程。

### 多代理程式模式

多代理程式系統可按多種模式組織，而模式會決定代理程式之間的互動方式：

  * <strong>循序</strong>: 代理程式按照預先定義的順序運作，就像裝配線一樣。一個代理程式的輸出會成為下一個代理程式的輸入。
  * <strong>並行</strong>: 代理程式平行處理任務的不同部分，並在最後彙整結果。
  * <strong>條件式</strong>: 工作流程會根據代理程式的輸出採取不同路徑，類似 if-then-else 陳述式。

## 2\. Microsoft Agent Framework Workflow 架構

Agent Framework 的 Workflow 系統是一個進階協調引擎，專為管理多個代理程式之間的複雜互動而設計。它採用以圖表為基礎的架構，並使用 [Pregel 風格的執行模型](https://kowshik.github.io/JPregel/pregel_paper.pdf)，在稱為「超級步驟」的同步步驟中進行處理。

### 核心元件

此架構由三個主要部分組成：

1.  <strong>執行器</strong>: 這些是基本的處理單位。在我們的範例中， `Agent` 是一種執行器。每個執行器可以有多個訊息處理常式，系統會根據收到的訊息類型自動呼叫相應的處理常式。
2.  <strong>邊</strong>: 這些定義訊息在執行器之間傳遞的路徑。邊可以包含條件，讓資訊能在工作流程圖中動態路由。
3.  <strong>工作流程</strong>: 此元件負責協調整個流程，管理執行器、邊及整體執行流程。它會確保訊息按正確次序處理，並串流事件以便觀察執行情況。

*工作流程系統核心元件示意圖.*

這種結構讓你可以使用循序鏈、扇出/扇入式平行處理，以及用於條件流程的 switch-case 邏輯等基本模式，建置穩健且可擴充的應用程式。

## 3\. 實例與程式碼分析

現在，讓我們探討如何使用此 Framework 實作不同的工作流程模式。每個範例都會介紹 Python 和 .NET 程式碼。

### 案例 1：基本循序工作流程

這是最簡單的模式，一個代理程式的輸出會直接傳給另一個代理程式。我們的情境涉及一個酒店 `FrontDesk` 代理程式，它會提出旅遊建議，再由一個 `Concierge` 代理程式審核。

*基本 FrontDesk -\> Concierge 工作流程示意圖.*

#### 情境背景

一位旅客請人推薦巴黎的景點。

1.  該 `FrontDesk` 代理程式的設計着重簡潔，建議旅客參觀羅浮宮。
2.  該 `Concierge` 代理程式重視地道體驗，收到這項建議後會進行審核，並提出意見，建議改去較貼近本地生活、較少遊客的地方。

#### Python 實作分析

在 Python 範例中，我們會先定義並建立兩個代理程式，並為各自設定特定指示。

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

接着，使用 `WorkflowBuilder` 建構圖表。 `front_desk_agent` 會啟動工作流程，並將其回應傳給 `reviewer_agent`。審核者的回應就是工作流程的輸出。

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

最後，使用初始使用者提示執行工作流程。

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) 實作分析

.NET 實作採用非常相近的邏輯。首先，為代理程式的名稱和指示定義常數。

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET 代理程式會共用來自 Microsoft Foundry 專案、以模型為基礎的 Responses 用戶端。 `WorkflowBuilder` 會將前台的建議路由至審核者。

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

然後，工作流程會以使用者訊息執行，並串流傳回結果。

### 案例 2：多步驟循序工作流程

此模式在基本循序模式中加入更多代理程式，適用於需要多個階段進行改進或轉換的流程。

#### 情境背景

使用者根據客廳的文字描述或圖片，要求提供家具報價。

1.  <strong>銷售代理程式</strong>: 識別家具項目並建立清單。
2.  <strong>定價代理程式</strong>: 根據項目清單提供詳細價格明細，包括經濟、中價和高級選項。
3.  <strong>報價代理程式</strong>: 接收已定價的項目清單，並將其整理成 Markdown 正式報價文件。

*銷售 -\> 定價 -\> 報價工作流程示意圖.*

#### Python 實作分析

定義三個代理程式，各自負責專門角色。使用 `add_edge` 建立工作流程鏈： `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

輸入是房間的文字描述。每個代理程式都會將回應傳給下一個代理程式。報價代理程式的回應就是工作流程的輸出。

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

.NET 範例與 Python 版本相同，會建立三個代理程式 (`salesAgent`, `priceAgent`, `quoteAgent`) 。使用 `WorkflowBuilder` 將它們依序連接。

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

使用者訊息會同時包含圖片資料 (（以位元組形式）) 和文字提示。 `InProcessExecution.RunStreamingAsync` 方法會啟動工作流程，並從串流中取得最終輸出。

### 案例 3：並行工作流程

當任務可同時執行以節省時間時，便會使用此模式。它會將工作「扇出」給多個代理程式，再「扇入」彙整結果。

#### 情境背景

使用者要求規劃西雅圖之旅。

1.  **派發器 (扇出)**: 使用者的要求會同時傳送給兩個代理程式。
2.  <strong>研究代理程式</strong>: 研究 12 月到西雅圖旅遊的景點、天氣及重要注意事項。
3.  <strong>規劃代理程式</strong>: 獨立制定詳細的逐日旅遊行程。
4.  **彙總器 (扇入)**: 收集研究員和規劃員的輸出，並一併呈現為最終結果。

*並行研究員與規劃員工作流程示意圖.*

#### Python 實作分析

筆記本使用一個 `InputDispatcher` 執行器，將相同要求傳送給兩個代理程式。 `WorkflowBuilder` 接着將訊息扇出，並指定兩個代理程式為輸出執行器：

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

兩個代理程式各自獨立接收原始要求。規劃員會根據該要求制定行程；在這個圖表中，它無法使用研究員的回應。串流工作流程的輸出事件，並使用其 `event.executor_id`標示每個答案；完成次序可能不同，因此不要根據回應的位置判斷其意義。

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

如果規劃員必須使用研究員的結果，請改用循序邊，而非扇出：

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

循序圖表會在規劃員執行前，先將研究員的輸出傳給規劃員。請參閱 [循序工作流程範例](#case-2-multi-step-sequential-workflow) 了解此模式。

#### .NET (C\#) 實作分析

在 .NET 中，此模式需要更明確的定義。會建立自訂執行器 (`ConcurrentStartExecutor` 和 `ConcurrentAggregationExecutor`) 以處理扇出和扇入邏輯。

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

接着， `WorkflowBuilder` 會使用 `AddFanOutEdge` 和 `AddFanInBarrierEdge` 以自訂執行器及代理程式建構圖表。

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### 案例 4：條件式工作流程

條件式工作流程會引入分支邏輯，讓系統根據中間結果採取不同路徑。

#### 情境背景

此工作流程會自動化技術教學內容的建立和發布。

1.  <strong>技術推廣代理程式</strong>: 根據指定的大綱和 URL 撰寫教學內容初稿。
2.  <strong>內容審核代理程式</strong>: 審核初稿，並檢查字數是否超過 200 字。
3.  <strong>條件分支</strong>:
      * **如獲批准 (`Yes`)**: 工作流程會繼續執行至 `Publisher-Agent`.
      * **如不獲批准 (`No`)**: 工作流程會停止，並輸出拒絕原因。
4.  <strong>發布代理程式</strong>: 如果初稿獲批准，此代理程式便會將內容儲存為 Markdown 檔案。

#### Python 實作分析

此範例使用自訂函式 `select_targets`，實作條件邏輯。此函式會傳入 `add_multi_selection_edge_group` ，並根據審核者輸出中的 `review_result` 欄位引導工作流程。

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

使用自訂執行器，例如 `to_reviewer_result` ，解析代理程式的 JSON 輸出，並將其轉換為強型別物件，供選擇函式檢查。

#### .NET (C\#) 實作分析

在 .NET 中，草擬代理程式會使用專案的 Grounding with Bing Search 連線。審核者的結構化回應會成為一個 `ReviewResult`；具型別的邊條件會選擇 Code Interpreter 發布代理程式或修訂通知。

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

只有 `Yes` 會進入 `publishExecutor`; `No` ，並將原因和初稿傳回以供修訂。審核執行器會拒絕任何其他值。

## 結論

Microsoft Agent Framework Workflow 為協調複雜的多代理程式系統提供穩健而靈活的基礎。開發人員可利用其以圖表為基礎的架構和核心元件，在 Python 和 .NET 中設計及實作複雜的工作流程。無論你的應用程式需要簡單的循序處理、平行執行，還是動態條件邏輯，此 Framework 都能提供所需工具，建置強大、可擴充且具型別安全的 AI 解決方案。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->