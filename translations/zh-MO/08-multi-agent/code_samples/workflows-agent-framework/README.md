# 使用 Microsoft Agent Framework Workflow 建立多代理程式應用程式

本教學將引導你了解如何使用 Microsoft Agent Framework 建立多代理程式應用程式。我們會探討多代理程式系統的核心概念，深入了解此框架 Workflow 元件的架構，並透過 Python 和 .NET 的實用範例，逐步講解不同的工作流程模式。

### 條件式工作流程的 Microsoft Foundry 先決條件

第 8 課的條件式工作流程需要一個 Foundry 專案，並具備支援 Responses API、結構化輸出及範例內建工具的部署項目。它亦需要連接至專案的付費 **Grounding with Bing Search** 資源。已登入的身分需要在專案中具備 **Foundry User** 角色，並獲准使用 Bing 連線。請聯絡具備 **Foundry Project Manager** 角色的專案管理員，以建立或變更連線。請按照[課程設定](../../../00-course-setup/README.md)進行 Azure 登入及連線設定。

## 1\. 了解多代理程式系統

AI 代理程式是一種超越標準大型語言模型 (LLM) 能力的系統。它可以感知環境、作出決策並採取行動，以達成特定目標。多代理程式系統由多個代理程式組成，這些代理程式會協作解決單一代理程式難以或無法獨自處理的問題。

### 常見應用場景

  * <strong>解決複雜問題</strong>：將大型任務（例如策劃公司全體活動）拆分成較小的子任務，交由專門的代理程式處理（例如預算代理程式、物流代理程式、市場推廣代理程式）。
  * <strong>虛擬助理</strong>：由主要助理代理程式將排程、研究及預訂等任務委派給其他專門的代理程式。
  * <strong>自動化內容創作</strong>：一個工作流程中，一個代理程式負責撰寫內容，另一個負責審核內容的準確度和語氣，第三個則負責發布內容。

### 多代理程式模式

多代理程式系統可以按數種模式組織，而這些模式會決定代理程式如何互動：

  * <strong>循序</strong>：代理程式按預先定義的順序工作，如同生產線。一個代理程式的輸出會成為下一個代理程式的輸入。
  * <strong>並行</strong>：代理程式同時處理任務的不同部分，並在最後彙總結果。
  * <strong>條件式</strong>：工作流程會根據代理程式的輸出採取不同路徑，類似 if-then-else 陳述式。

## 2\. Microsoft Agent Framework Workflow 架構

Agent Framework 的工作流程系統是一個進階協調引擎，旨在管理多個代理程式之間的複雜互動。它採用以圖形為基礎的架構，使用 [Pregel 風格的執行模型](https://kowshik.github.io/JPregel/pregel_paper.pdf)，在稱為「超步驟」的同步步驟中進行處理。

### 核心元件

此架構由三個主要部分組成：

1.  <strong>執行器</strong>：這些是基本的處理單位。在我們的範例中，`Agent` 是一種執行器。每個執行器可以有多個訊息處理常式，並會根據收到的訊息類型自動呼叫。
2.  <strong>邊</strong>：這些定義訊息在執行器之間傳遞的路徑。邊可以設有條件，讓資訊能在工作流程圖中動態路由。
3.  <strong>工作流程</strong>：此元件負責協調整個流程，管理執行器、邊及整體執行流程。它會確保訊息按正確次序處理，並串流傳送事件以便觀察。

*工作流程系統核心元件的示意圖。*

此結構讓你可以使用循序鏈結、用於平行處理的扇出／扇入，以及用於條件式流程的 switch-case 邏輯等基本模式，建立穩健且可擴充的應用程式。

## 3\. 實用範例與程式碼分析

現在，讓我們探討如何使用此框架實作不同的工作流程模式。我們會逐一查看每個範例的 Python 和 .NET 程式碼。

### 案例 1：基本循序工作流程

這是最簡單的模式，一個代理程式的輸出會直接傳遞給另一個代理程式。我們的場景涉及一個酒店 `FrontDesk` 代理程式，負責提供旅遊建議，然後由 `Concierge` 代理程式審核。

*基本 FrontDesk -\> Concierge 工作流程示意圖。*

#### 場景背景

一名旅客詢問巴黎的旅遊建議。

1.  `FrontDesk` 代理程式以簡潔為設計原則，建議遊覽羅浮宮博物館。
2.  `Concierge` 代理程式重視地道體驗，因此收到這項建議後，會審核該建議並提供意見，建議選擇較地道、遊客較少的替代景點。

#### Python 實作分析

在 Python 範例中，我們先定義並建立兩個代理程式，並為它們各自設定特定指示。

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

接著，使用 `WorkflowBuilder` 建構圖形。將 `front_desk_agent` 設為起點，並建立一條邊，將其輸出連接至 `reviewer_agent`。

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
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

.NET 實作採用非常相似的邏輯。首先，為代理程式的名稱和指示定義常數。

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET 代理程式共用一個由 Microsoft Foundry 專案提供模型支援的 Responses 用戶端。`WorkflowBuilder` 會將前台的建議路由至審核代理程式。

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

然後使用使用者的訊息執行工作流程，並將結果串流傳回。

### 案例 2：多步驟循序工作流程

此模式在基本循序流程中加入更多代理程式，適用於需要經過多個階段進行改善或轉換的流程。

#### 場景背景

使用者提供一張客廳的圖片，並要求報價。

1.  **Sales-Agent**：識別圖片中的家具項目，並建立清單。
2.  **Price-Agent**：接收家具項目清單，並提供詳細價格明細，包括經濟型、中檔及高檔選項。
3.  **Quote-Agent**：接收已列出價格的清單，並將其整理成 Markdown 格式的正式報價文件。

*Sales -\> Price -\> Quote 工作流程示意圖。*

#### Python 實作分析

這裡定義了三個代理程式，各自負責專門的角色。使用 `add_edge` 建構工作流程以建立鏈結：`sales_agent` -\> `price_agent` -\> `quote_agent`。

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

輸入是包含文字和圖片 URI 的 `ChatMessage`。此框架會將每個代理程式的輸出依序傳遞給下一個代理程式，直至產生最終報價。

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

#### .NET (C\#) 實作分析

.NET 範例與 Python 版本相同。它會建立三個代理程式（`salesAgent`、`priceAgent`、`quoteAgent`），並使用 `WorkflowBuilder` 將它們循序連接。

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

使用者的訊息同時包含圖片資料（以位元組形式）和文字提示。`InProcessExecution.RunStreamingAsync` 方法會啟動工作流程，並從串流擷取最終輸出。

### 案例 3：並行工作流程

當任務可以同時執行以節省時間時，便會使用此模式。它會將工作「扇出」至多個代理程式，再透過「扇入」彙總結果。

#### 場景背景

使用者要求規劃前往西雅圖的旅程。

1.  **Dispatcher (Fan-Out)**：同時將使用者的要求傳送給兩個代理程式。
2.  **Researcher-Agent**：研究 12 月前往西雅圖旅行的景點、天氣及重要注意事項。
3.  **Plan-Agent**：獨立建立詳細的逐日旅遊行程。
4.  **Aggregator (Fan-In)**：收集研究代理程式和規劃代理程式的輸出，並一併呈現為最終結果。

*Researcher 和 Planner 並行工作流程示意圖。*

#### Python 實作分析

筆記本會使用 `InputDispatcher` 執行器，將相同要求傳送給兩個代理程式。接著，`WorkflowBuilder` 會將該訊息扇出，並將兩個代理程式指定為輸出執行器：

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

兩個代理程式會各自收到原始要求。規劃代理程式會根據該要求建立行程；在此圖形中，它無法使用研究代理程式的回覆。請串流傳送工作流程的輸出事件，並以各答案的 `event.executor_id` 作標示；完成次序可能有所不同，因此不要根據回覆的位置來判斷其含義。

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

如果規劃代理程式必須使用研究代理程式的調查結果，請改用循序邊，而非扇出：

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

循序圖形會先將研究代理程式的輸出傳遞給規劃代理程式，然後才執行規劃代理程式。如需了解此模式，請參閱[循序工作流程範例](#case-2-multi-step-sequential-workflow)。

#### .NET (C\#) 實作分析

在 .NET 中，此模式需要更明確的定義。建立自訂執行器（`ConcurrentStartExecutor` 和 `ConcurrentAggregationExecutor`）來處理扇出和扇入邏輯。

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

接著，`WorkflowBuilder` 使用 `AddFanOutEdge` 和 `AddFanInBarrierEdge`，以這些自訂執行器及代理程式建構圖形。

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### 案例 4：條件式工作流程

條件式工作流程引入分支邏輯，讓系統可以根據中間結果採取不同路徑。

#### 場景背景

此工作流程會自動建立及發布技術教學內容。

1.  **Evangelist-Agent**：根據指定的大綱和 URL 撰寫教學內容草稿。
2.  **ContentReviewer-Agent**：審核草稿，並檢查字數是否超過 200 字。
3.  <strong>條件分支</strong>：
      * **如獲批准 (`Yes`)**：工作流程會繼續執行 `Publisher-Agent`。
      * **如遭拒絕 (`No`)**：工作流程會停止，並輸出拒絕原因。
4.  **Publisher-Agent**：如果草稿獲批，此代理程式會將內容儲存至 Markdown 檔案。

#### Python 實作分析

此範例使用自訂函式 `select_targets` 實作條件邏輯。此函式會傳遞給 `add_multi_selection_edge_group`，並根據審核代理程式輸出中的 `review_result` 欄位指引工作流程。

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

自訂執行器（例如 `to_reviewer_result`）用於剖析代理程式的 JSON 輸出，並將其轉換為選擇函式可檢查的強型別物件。

#### .NET (C\#) 實作分析

在 .NET 中，草稿撰寫代理程式會使用專案的 Grounding with Bing Search 連線。審核代理程式的結構化回應會成為 `ReviewResult`；具型別的邊條件會選擇 Code Interpreter 發布器，或是修訂通知。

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

只有 `Yes` 會到達 `publishExecutor`；`No` 會傳回原因和草稿以供修訂。審核執行器會拒絕任何其他值。

## 結論

Microsoft Agent Framework Workflow 為協調複雜的多代理程式系統提供穩健而靈活的基礎。開發人員可以運用其圖形架構和核心元件，在 Python 和 .NET 中設計及實作精密的工作流程。無論你的應用程式需要簡單的循序處理、平行執行，還是動態條件邏輯，此框架都能提供所需工具，協助你建立強大、可擴充且具型別安全的 AI 解決方案。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->