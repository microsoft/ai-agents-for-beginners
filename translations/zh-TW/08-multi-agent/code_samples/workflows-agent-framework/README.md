# 使用 Microsoft Agent Framework Workflow 建置多代理程式應用程式

本教學將引導您了解如何使用 Microsoft Agent Framework 建置多代理程式應用程式。我們將探討多代理程式系統的核心概念，深入了解此架構中 Workflow 元件的架構，並透過 Python 和 .NET 的實例，逐步說明不同的工作流程模式。

### 條件式工作流程的 Microsoft Foundry 先決條件

第 8 課的條件式工作流程需要一個 Foundry 專案，並部署支援 Responses API、結構化輸出及範例內建工具的模型。此外，還需要付費的 **Grounding with Bing Search** 資源連線至專案。已登入的身分必須具備 **Foundry User** 專案角色，並擁有使用 Bing 連線的權限。請具有 **Foundry Project Manager** 角色的專案管理員建立或變更連線。請依照 [課程設定](../../../00-course-setup/README.md) 完成 Azure 登入和連線設定。

## 1\. 了解多代理程式系統

AI 代理程式是一種超越標準大型語言模型能力的系統 (LLM)。它能感知周遭環境、做出決策，並採取行動以達成特定目標。多代理程式系統由多個代理程式組成，彼此合作解決單一代理程式難以或無法獨自處理的問題。

### 常見的應用情境

  * <strong>複雜問題解決</strong>: 將大型任務拆解 (例如，規劃公司活動) 成較小的子任務，再交由專門的代理程式處理 (例如，預算代理程式、物流代理程式、行銷代理程式).
  * <strong>虛擬助理</strong>: 由主要助理代理程式將排程、研究和預訂等任務委派給其他專門的代理程式。
  * <strong>自動化內容創作</strong>: 一種工作流程：由一個代理程式撰寫內容，另一個代理程式檢查內容的準確性與語氣，第三個代理程式則負責發布。

### 多代理程式模式

多代理程式系統可以採用數種模式組織，這些模式會決定代理程式彼此互動的方式：

  * <strong>循序</strong>: 代理程式依預先定義的順序運作，就像生產線一樣。一個代理程式的輸出會成為下一個代理程式的輸入。
  * <strong>並行</strong>: 代理程式平行處理任務的不同部分，並在最後彙整結果。
  * <strong>條件式</strong>: 工作流程會依據代理程式的輸出採取不同路徑，類似 if-then-else 陳述式。

## 2\. Microsoft Agent Framework Workflow 架構

Agent Framework 的工作流程系統是一種進階協調引擎，專為管理多個代理程式之間的複雜互動而設計。它採用以圖形為基礎的架構，並使用 [Pregel 式執行模型](https://kowshik.github.io/JPregel/pregel_paper.pdf)，以稱為「超步」的同步步驟進行處理。

### 核心元件

此架構由三個主要部分組成：

1.  <strong>執行器</strong>: 這些是基本的處理單位。在我們的範例中， `Agent` 是執行器的一種類型。每個執行器可以有多個訊息處理常式，系統會依收到的訊息類型自動呼叫相應的處理常式。
2.  <strong>邊</strong>: 這些定義訊息在執行器之間傳遞的路徑。邊可以設有條件，讓資訊能在工作流程圖中動態路由。
3.  <strong>工作流程</strong>: 此元件負責協調整個流程，管理執行器、邊以及整體執行流程。它確保訊息依正確順序處理，並串流事件以利觀察。

*說明工作流程系統核心元件的示意圖.*

這種結構可運用循序鏈結、扇出/扇入平行處理，以及條件式流程的 switch-case 邏輯等基本模式，建置穩健且可擴充的應用程式。

## 3\. 實作範例與程式碼分析

接著，我們將探討如何使用此架構實作不同的工作流程模式。每個範例都會介紹 Python 和 .NET 程式碼。

### 案例 1：基本循序工作流程

這是最簡單的模式：一個代理程式的輸出會直接傳遞給另一個代理程式。我們的情境包含一個飯店 `FrontDesk` 代理程式，負責提供旅遊建議，接著由一個 `Concierge` 代理程式進行審查。

*FrontDesk -\> Concierge 基本工作流程示意圖.*

#### 情境背景

一位旅客詢問巴黎的旅遊建議。

1.  這個 `FrontDesk` 代理程式為求簡潔，建議造訪羅浮宮博物館。
2.  這個 `Concierge` 代理程式重視道地的體驗，因此收到此建議後會進行審查並提供意見，建議改去更在地、較不觀光化的地點。

#### Python 實作分析

在 Python 範例中，我們首先定義並建立兩個代理程式，並為各自設定特定指示。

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

接著，使用 `WorkflowBuilder` 建構圖形。 `front_desk_agent` 會啟動工作流程，並將其回應傳遞給 `reviewer_agent`。審查者的回應就是工作流程的輸出。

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

.NET 實作遵循非常相似的邏輯。首先，為代理程式的名稱和指示定義常數。

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET 代理程式共用一個由 Microsoft Foundry 專案支援的模型用戶端 Responses。 `WorkflowBuilder` 會將 FrontDesk 的建議路由至審查者。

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

接著，以使用者訊息執行工作流程，並串流傳回結果。

### 案例 2：多步驟循序工作流程

此模式擴展了基本的循序流程，納入更多代理程式。它非常適合需要多個階段來精修或轉換內容的流程。

#### 情境背景

使用者根據客廳的描述或影像，詢問家具報價。

1.  **Sales-Agent**: 辨識家具項目並建立清單。
2.  **Price-Agent**: 根據項目清單提供詳細的價格明細，包括經濟、中階和高階選項。
3.  **Quote-Agent**: 接收含價格的清單，並將其整理成 Markdown 格式的正式報價文件。

*Sales -\> Price -\> Quote 工作流程示意圖.*

#### Python 實作分析

定義了三個代理程式，各自負責專門的角色。使用 `add_edge` 建立鏈結，建構工作流程： `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

輸入內容是房間的文字描述。每個代理程式都會將回應傳遞給下一個代理程式。報價代理程式的回應就是工作流程的輸出。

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

.NET 範例與 Python 版本相仿。建立了三個代理程式 (`salesAgent`, `priceAgent`, `quoteAgent`) 。 `WorkflowBuilder` 會依序連結這些代理程式。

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

使用者訊息會同時以影像資料 (作為位元組) 以及文字提示來建構。 `InProcessExecution.RunStreamingAsync` 方法會啟動工作流程，並從串流中擷取最終輸出。

### 案例 3：並行工作流程

當任務可以同時執行以節省時間時，就會使用此模式。它會將工作「扇出」給多個代理程式，再「扇入」彙整結果。

#### 情境背景

使用者要求規劃一趟西雅圖之旅。

1.  **Dispatcher (扇出)**: 使用者的要求會同時傳送給兩個代理程式。
2.  **Researcher-Agent**: 研究西雅圖景點、天氣，以及 12 月出遊時需要注意的事項。
3.  **Plan-Agent**: 獨立建立詳細的逐日旅遊行程。
4.  **Aggregator (扇入)**: 收集研究員和規劃者的輸出，並一併呈現為最終結果。

*Researcher 和 Planner 並行工作流程示意圖.*

#### Python 實作分析

此筆記本使用一個 `InputDispatcher` 執行器，將相同的要求傳送給兩個代理程式。 `WorkflowBuilder` 接著將該訊息扇出，並指定兩個代理程式為輸出執行器：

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

兩個代理程式會各自收到原始要求。規劃者會根據該要求建立行程；在此圖形中，它無法使用研究員的回應。串流工作流程的輸出事件，並為每個答案標示其 `event.executor_id`；完成順序可能不同，因此請勿根據回應的位置判斷其意義。

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

若規劃者必須使用研究員的發現，請改用循序邊，而非扇出：

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

循序圖形會先將研究員的輸出傳遞給規劃者，再執行規劃者。模式請參閱 [循序工作流程範例](#case-2-multi-step-sequential-workflow) 。

#### .NET (C\#) 實作分析

在 .NET 中，此模式需要更明確的定義。會建立自訂執行器 (`ConcurrentStartExecutor` 和 `ConcurrentAggregationExecutor`) 來處理扇出與扇入邏輯。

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

接著， `WorkflowBuilder` 使用 `AddFanOutEdge` 和 `AddFanInBarrierEdge` ，以這些自訂執行器和代理程式建構圖形。

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### 案例 4：條件式工作流程

條件式工作流程會引入分支邏輯，讓系統能根據中間結果採取不同路徑。

#### 情境背景

此工作流程可自動建立並發布技術教學課程。

1.  **Evangelist-Agent**: 根據指定的大綱和 URL 撰寫教學課程草稿。
2.  **ContentReviewer-Agent**: 審查草稿，並檢查字數是否超過 200 字。
3.  <strong>條件分支</strong>:
      * **核准時 (`Yes`)**: 工作流程會繼續進入 `Publisher-Agent`.
      * **拒絕時 (`No`)**: 工作流程會停止，並輸出拒絕原因。
4.  **Publisher-Agent**: 如果草稿獲得核准，此代理程式會將內容儲存至 Markdown 檔案。

#### Python 實作分析

此範例使用自訂函式 `select_targets`來實作條件邏輯。此函式會傳遞給 `add_multi_selection_edge_group` ，並根據審查者輸出中的 `review_result` 欄位來指引工作流程。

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

自訂執行器，例如 `to_reviewer_result` ，可用來剖析代理程式的 JSON 輸出，並將其轉換成強型別物件，供選擇函式檢查。

#### .NET (C\#) 實作分析

在 .NET 中，草稿撰寫者會使用專案中的 Grounding with Bing Search 連線。審查者的結構化回應會成為 `ReviewResult`；具型別的邊條件會選取 Code Interpreter 發布者或修訂通知。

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

只有 `Yes` 才會到達 `publishExecutor`; `No` 會將原因和草稿送回進行修訂。審查執行器會拒絕任何其他值。

## 結論

Microsoft Agent Framework Workflow 為協調複雜的多代理程式系統提供穩健且彈性的基礎。開發人員可以運用其圖形架構和核心元件，以 Python 和 .NET 設計及實作複雜的工作流程。無論應用程式需要簡單的循序處理、平行執行，或動態條件邏輯，此架構都提供所需工具，協助建置功能強大、可擴充且具型別安全性的 AI 解決方案。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->