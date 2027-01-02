# Microsoft Agent Framework Workflow로 멀티 에이전트 애플리케이션 구축하기

이 튜토리얼에서는 Microsoft Agent Framework를 사용해 멀티 에이전트 애플리케이션을 이해하고 구축하는 방법을 안내합니다. 멀티 에이전트 시스템의 핵심 개념을 살펴보고, 프레임워크의 Workflow 구성 요소 아키텍처를 자세히 알아본 다음, 다양한 워크플로 패턴을 Python과 .NET으로 구현하는 실용적인 예제를 살펴봅니다.

### 조건부 워크플로를 위한 Microsoft Foundry 사전 요구 사항

8과의 조건부 워크플로를 실행하려면 Responses API, 구조화된 출력, 샘플의 기본 제공 도구를 지원하는 배포가 포함된 Foundry 프로젝트가 필요합니다. 또한 유료 **Bing 검색을 통한 그라운딩** 리소스가 프로젝트에 연결되어 있어야 합니다. 로그인한 ID에는 프로젝트에 대한 **Foundry 사용자** 권한과 Bing 연결을 사용할 권한이 필요합니다. 연결을 만들거나 변경하려면 **Foundry 프로젝트 관리자** 권한이 있는 프로젝트 관리자에게 요청하세요. Azure 로그인 및 연결 설정 방법은 [과정 설정](../../../00-course-setup/README.md) 을 참고하세요.

## 1\. 멀티 에이전트 시스템 이해하기

AI 에이전트는 표준 대규모 언어 모델 (LLM)의 기능을 넘어서는 시스템입니다. 에이전트는 환경을 인식하고, 의사 결정을 내리며, 특정 목표를 달성하기 위한 작업을 수행할 수 있습니다. 멀티 에이전트 시스템은 여러 에이전트가 협력하여 단일 에이전트가 혼자 처리하기 어렵거나 불가능한 문제를 해결하는 시스템입니다.

### 일반적인 애플리케이션 시나리오

  * **복잡한 문제 해결**: 대규모 작업 (예: 회사 전체 행사 기획) 을 전문 에이전트가 처리하는 더 작은 하위 작업으로 나눕니다 (예: 예산 에이전트, 물류 에이전트, 마케팅 에이전트).
  * **가상 비서**: 주요 비서 에이전트가 일정 관리, 조사, 예약 등의 작업을 다른 전문 에이전트에 위임합니다.
  * **자동 콘텐츠 제작**: 한 에이전트가 콘텐츠 초안을 작성하고, 다른 에이전트가 정확성과 어조를 검토하며, 세 번째 에이전트가 게시하는 워크플로입니다.

### 멀티 에이전트 패턴

멀티 에이전트 시스템은 여러 패턴으로 구성할 수 있으며, 각 패턴은 에이전트 간 상호 작용 방식을 결정합니다.

  * <strong>순차</strong>: 에이전트가 조립 라인처럼 미리 정해진 순서에 따라 작업합니다. 한 에이전트의 출력이 다음 에이전트의 입력이 됩니다.
  * <strong>동시</strong>: 에이전트가 작업의 서로 다른 부분을 병렬로 처리하고, 마지막에 결과를 취합합니다.
  * <strong>조건부</strong>: 에이전트의 출력에 따라 워크플로의 경로가 달라집니다. if-then-else 문과 유사합니다.

## 2\. Microsoft Agent Framework Workflow 아키텍처

Agent Framework의 워크플로 시스템은 여러 에이전트 간의 복잡한 상호 작용을 관리하도록 설계된 고급 오케스트레이션 엔진입니다. 이 시스템은 [Pregel 스타일 실행 모델](https://kowshik.github.io/JPregel/pregel_paper.pdf)을 사용하는 그래프 기반 아키텍처로 구축되었으며, 여기서 처리는 "슈퍼스텝"이라는 동기화된 단계로 이루어집니다.

### 핵심 구성 요소

아키텍처는 세 가지 주요 부분으로 구성됩니다.

1.  <strong>실행기</strong>: 이는 기본적인 처리 단위입니다. 예제에서는 `Agent` 가 실행기의 한 유형입니다. 각 실행기에는 여러 메시지 핸들러가 있을 수 있으며, 수신된 메시지 유형에 따라 자동으로 호출됩니다.
2.  <strong>엣지</strong>: 엣지는 실행기 간 메시지 이동 경로를 정의합니다. 엣지에 조건을 설정하면 워크플로 그래프에서 정보를 동적으로 라우팅할 수 있습니다.
3.  <strong>워크플로</strong>: 이 구성 요소는 실행기와 엣지, 전체 실행 흐름을 관리하여 전체 프로세스를 오케스트레이션합니다. 메시지가 올바른 순서로 처리되도록 하고 관찰 가능성을 위한 이벤트를 스트리밍합니다.

*워크플로 시스템의 핵심 구성 요소를 보여 주는 다이어그램.*

이 구조를 사용하면 순차 체인, 팬아웃/병렬 처리를 위한 팬인, 조건부 흐름을 위한 switch-case 로직과 같은 기본 패턴으로 견고하고 확장 가능한 애플리케이션을 구축할 수 있습니다.

## 3\. 실용적인 예제 및 코드 분석

이제 프레임워크를 사용해 다양한 워크플로 패턴을 구현하는 방법을 살펴보겠습니다. 각 예제에서 Python과 .NET 코드를 모두 알아봅니다.

### 사례 1: 기본 순차 워크플로

이는 한 에이전트의 출력이 다른 에이전트에 직접 전달되는 가장 간단한 패턴입니다. 이 시나리오에서는 호텔 `FrontDesk` 에이전트가 여행 추천을 하고, 그 추천을 `Concierge` 에이전트가 검토합니다.

*기본 프런트 데스크 -\> 컨시어지 워크플로 다이어그램.*

#### 시나리오 배경

여행자가 파리에서 추천할 만한 장소를 물어봅니다.

1.  간결한 답변을 하도록 설계된 `FrontDesk` 에이전트는 루브르 박물관 방문을 제안합니다.
2.  진정성 있는 경험을 중시하는 `Concierge` 에이전트는 이 제안을 받습니다. 추천 내용을 검토한 뒤, 보다 현지다운 덜 관광객 취향의 대안을 제안하며 의견을 제공합니다.

#### Python 구현 분석

Python 예제에서는 먼저 각기 다른 지침이 있는 두 에이전트를 정의하고 생성합니다.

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

그다음 `WorkflowBuilder` 을 사용해 그래프를 구성합니다. `front_desk_agent` 은 워크플로를 시작하고 응답을 `reviewer_agent`에 전달합니다. 검토자의 응답이 워크플로 출력이 됩니다.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

마지막으로 초기 사용자 프롬프트를 사용해 워크플로를 실행합니다.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) 구현 분석

.NET 구현도 매우 유사한 로직을 따릅니다. 먼저 에이전트 이름과 지침을 상수로 정의합니다.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET 에이전트는 Microsoft Foundry 프로젝트의 모델 기반 Responses 클라이언트를 공유합니다. `WorkflowBuilder` 은 프런트 데스크의 추천을 검토자에게 라우팅합니다.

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

그런 다음 사용자의 메시지로 워크플로를 실행하고 결과를 스트리밍합니다.

### 사례 2: 다단계 순차 워크플로

이 패턴은 기본 순차 흐름에 에이전트를 추가한 것입니다. 여러 단계의 개선이나 변환이 필요한 프로세스에 적합합니다.

#### 시나리오 배경

사용자가 거실 설명이나 이미지를 바탕으로 가구 견적을 요청합니다.

1.  **영업 에이전트**: 가구 품목을 식별하고 목록을 작성합니다.
2.  **가격 에이전트**: 품목 목록을 받아 예산형, 중간 가격대, 프리미엄 옵션을 포함한 상세 가격 내역을 제공합니다.
3.  **견적 에이전트**: 가격이 포함된 목록을 받아 Markdown 형식의 공식 견적서로 작성합니다.

*영업 -\> 가격 -\> 견적 워크플로 다이어그램.*

#### Python 구현 분석

각각 전문 역할을 맡는 세 에이전트를 정의합니다. 워크플로는 `add_edge` 을 사용해 체인을 구성합니다. `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

입력은 방에 대한 텍스트 설명입니다. 각 에이전트는 응답을 다음 에이전트에 전달합니다. 견적 에이전트의 응답이 워크플로 출력이 됩니다.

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

#### .NET (C\#) 구현 분석

.NET 예제는 Python 버전과 동일한 구조입니다. 에이전트 세 개를 (`salesAgent`, `priceAgent`, `quoteAgent`) 생성합니다. `WorkflowBuilder` 은 에이전트를 순차적으로 연결합니다.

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

사용자의 메시지는 이미지 데이터 ((바이트 형식)) 와 텍스트 프롬프트를 모두 포함해 구성됩니다. `InProcessExecution.RunStreamingAsync` 메서드는 워크플로를 시작하고, 스트림에서 최종 출력을 가져옵니다.

### 사례 3: 동시 워크플로

이 패턴은 시간을 절약하기 위해 작업을 동시에 수행할 수 있을 때 사용합니다. 여러 에이전트로 작업을 "팬아웃"하고 결과를 취합하는 "팬인" 과정으로 이루어집니다.

#### 시나리오 배경

사용자가 시애틀 여행 계획을 요청합니다.

1.  **디스패처 (팬아웃)**: 사용자의 요청을 두 에이전트에 동시에 전송합니다.
2.  **조사 에이전트**: 12월 시애틀 여행을 위한 명소, 날씨 및 주요 고려 사항을 조사합니다.
3.  **계획 에이전트**: 상세한 일별 여행 일정을 독립적으로 작성합니다.
4.  **집계기 (팬인)**: 조사 담당자와 계획 담당자의 출력을 모아 최종 결과로 함께 제시합니다.

*동시 실행되는 조사 및 계획 워크플로 다이어그램.*

#### Python 구현 분석

노트북에서는 `InputDispatcher` 실행기를 사용해 두 에이전트에 동일한 요청을 보냅니다. `WorkflowBuilder` 는 메시지를 팬아웃하고 두 에이전트를 모두 출력 실행기로 지정합니다.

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

두 에이전트는 원래 요청을 각각 독립적으로 받습니다. 계획 에이전트는 해당 요청으로 일정을 만들며, 이 그래프에서는 조사 에이전트의 응답을 사용할 수 없습니다. 워크플로의 출력 이벤트를 스트리밍하여 각 답변에 해당 `event.executor_id`을 표시하세요. 완료 순서는 달라질 수 있으므로 응답의 위치에 의미를 부여하지 마세요.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

계획 에이전트가 조사 결과를 사용해야 한다면 팬아웃 대신 순차 엣지를 사용하세요.

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

순차 그래프는 계획 에이전트가 실행되기 전에 조사 에이전트의 출력을 계획 에이전트에 전달합니다. 패턴은 [순차 워크플로 예제](#case-2-multi-step-sequential-workflow) 를 참고하세요.

#### .NET (C\#) 구현 분석

.NET에서는 이 패턴을 더 명시적으로 정의해야 합니다. 팬아웃 및 팬인 로직을 처리하기 위해 사용자 지정 실행기 (`ConcurrentStartExecutor` 와 `ConcurrentAggregationExecutor`) 를 만듭니다.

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

그런 다음 `WorkflowBuilder` 을 사용하여 `AddFanOutEdge` 와 `AddFanInBarrierEdge` 를 통해 이러한 사용자 지정 실행기와 에이전트로 그래프를 구성합니다.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### 사례 4: 조건부 워크플로

조건부 워크플로에는 분기 로직이 도입되어, 중간 결과에 따라 시스템이 서로 다른 경로를 따를 수 있습니다.

#### 시나리오 배경

이 워크플로는 기술 튜토리얼의 작성 및 게시를 자동화합니다.

1.  **에반젤리스트 에이전트**: 주어진 개요와 URL을 바탕으로 튜토리얼 초안을 작성합니다.
2.  **콘텐츠 검토 에이전트**: 초안을 검토하고 단어 수가 200단어를 초과하는지 확인합니다.
3.  **조건부 분기**:
      * **승인된 경우 (`Yes`)**: 워크플로는 `Publisher-Agent`.
      * **거부된 경우 (`No`)**: 워크플로가 중단되고 거부 사유를 출력합니다.
4.  **게시 에이전트**: 초안이 승인되면 이 에이전트가 콘텐츠를 Markdown 파일에 저장합니다.

#### Python 구현 분석

이 예제에서는 사용자 지정 함수인 `select_targets`를 사용해 조건부 로직을 구현합니다. 이 함수는 `add_multi_selection_edge_group` 에 전달되어 검토 결과의 `review_result` 필드를 기준으로 워크플로를 진행합니다.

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

와 같은 사용자 지정 실행기를 사용해 `to_reviewer_result` 에이전트의 JSON 출력을 구문 분석하고, 선택 함수가 검사할 수 있는 강력한 형식의 객체로 변환합니다.

#### .NET (C\#) 구현 분석

.NET에서 초안 작성기는 프로젝트의 Bing 검색을 통한 그라운딩 연결을 사용합니다. 검토자의 구조화된 응답은 `ReviewResult`이 됩니다. 형식이 지정된 엣지 조건에 따라 Code Interpreter 게시자 또는 수정 안내를 선택합니다.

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

오직 `Yes` 만 `publishExecutor`; `No` 은 수정할 수 있도록 사유와 초안을 돌려보냅니다. 검토 실행기는 다른 모든 값을 거부합니다.

## 결론

Microsoft Agent Framework Workflow는 복잡한 멀티 에이전트 시스템을 오케스트레이션하기 위한 견고하고 유연한 기반을 제공합니다. 개발자는 그래프 기반 아키텍처와 핵심 구성 요소를 활용해 Python과 .NET 모두에서 정교한 워크플로를 설계하고 구현할 수 있습니다. 애플리케이션에 간단한 순차 처리, 병렬 실행 또는 동적 조건부 로직이 필요하든, 이 프레임워크는 강력하고 확장 가능하며 형식 안전성을 갖춘 AI 기반 솔루션을 구축하는 데 필요한 도구를 제공합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->