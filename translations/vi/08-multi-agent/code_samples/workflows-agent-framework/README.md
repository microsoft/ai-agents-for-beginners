# Xây dựng ứng dụng đa tác tử với Microsoft Agent Framework Workflow

Hướng dẫn này sẽ giúp bạn tìm hiểu và xây dựng ứng dụng đa tác tử bằng Microsoft Agent Framework. Chúng ta sẽ khám phá các khái niệm cốt lõi của hệ thống đa tác tử, tìm hiểu sâu về kiến trúc thành phần Workflow của framework, đồng thời xem qua các ví dụ thực tế bằng Python và .NET cho những mẫu quy trình làm việc khác nhau.

### Điều kiện tiên quyết của Microsoft Foundry cho quy trình làm việc có điều kiện

Quy trình làm việc có điều kiện trong Bài học 8 yêu cầu một dự án Foundry có triển khai hỗ trợ Responses API, đầu ra có cấu trúc và các công cụ tích hợp sẵn của ví dụ. Quy trình này cũng yêu cầu một tài nguyên trả phí **Grounding with Bing Search** được kết nối với dự án. Danh tính đã đăng nhập cần có vai trò **Foundry User** trong dự án và quyền sử dụng kết nối Bing. Hãy yêu cầu quản trị viên dự án có vai trò **Foundry Project Manager** tạo hoặc thay đổi kết nối. Hãy làm theo [Thiết lập khóa học](../../../00-course-setup/README.md) để đăng nhập Azure và thiết lập kết nối.

## 1\. Tìm hiểu về hệ thống đa tác tử

Tác tử AI là một hệ thống vượt xa khả năng của Mô hình Ngôn ngữ Lớn tiêu chuẩn (LLM). Nó có thể nhận biết môi trường, đưa ra quyết định và thực hiện hành động để đạt được các mục tiêu cụ thể. Hệ thống đa tác tử gồm nhiều tác tử phối hợp để giải quyết một vấn đề mà một tác tử đơn lẻ khó hoặc không thể tự xử lý.

### Các tình huống ứng dụng phổ biến

  * **Giải quyết vấn đề phức tạp**: Chia một nhiệm vụ lớn (ví dụ: lên kế hoạch cho một sự kiện trên toàn công ty) thành các nhiệm vụ nhỏ hơn do những tác tử chuyên biệt đảm nhiệm (ví dụ: tác tử ngân sách, tác tử hậu cần, tác tử tiếp thị).
  * **Trợ lý ảo**: Một tác tử trợ lý chính giao các nhiệm vụ như lên lịch, nghiên cứu và đặt chỗ cho những tác tử chuyên biệt khác.
  * **Tạo nội dung tự động**: Một quy trình trong đó một tác tử soạn nội dung, tác tử khác kiểm tra độ chính xác và giọng điệu, còn tác tử thứ ba xuất bản nội dung.

### Các mẫu đa tác tử

Hệ thống đa tác tử có thể được tổ chức theo một số mẫu, quyết định cách chúng tương tác:

  * **Tuần tự**: Các tác tử làm việc theo thứ tự định trước, giống như dây chuyền lắp ráp. Đầu ra của một tác tử trở thành đầu vào cho tác tử tiếp theo.
  * **Đồng thời**: Các tác tử làm việc song song trên những phần khác nhau của nhiệm vụ, sau đó kết quả của chúng được tổng hợp.
  * **Có điều kiện**: Quy trình làm việc đi theo các nhánh khác nhau dựa trên đầu ra của một tác tử, tương tự như câu lệnh if-then-else.

## 2\. Kiến trúc Workflow của Microsoft Agent Framework

Hệ thống quy trình làm việc của Agent Framework là một công cụ điều phối nâng cao, được thiết kế để quản lý các tương tác phức tạp giữa nhiều tác tử. Hệ thống được xây dựng trên kiến trúc dựa trên đồ thị, sử dụng [mô hình thực thi kiểu Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), trong đó quá trình xử lý diễn ra theo các bước đồng bộ được gọi là “siêu bước”.

### Các thành phần cốt lõi

Kiến trúc gồm ba phần chính:

1.  **Bộ thực thi**: Đây là các đơn vị xử lý cơ bản. Trong ví dụ của chúng ta, một `Agent` là một loại bộ thực thi. Mỗi bộ thực thi có thể có nhiều trình xử lý thông điệp, được tự động gọi dựa trên loại thông điệp nhận được.
2.  **Cạnh**: Các cạnh xác định đường đi của thông điệp giữa các bộ thực thi. Cạnh có thể có điều kiện, cho phép định tuyến thông tin linh hoạt qua đồ thị quy trình làm việc.
3.  **Workflow**: Thành phần này điều phối toàn bộ quy trình, quản lý các bộ thực thi, cạnh và luồng thực thi tổng thể. Thành phần đảm bảo thông điệp được xử lý theo đúng thứ tự và truyền các sự kiện để phục vụ việc quan sát.

*Sơ đồ minh họa các thành phần cốt lõi của hệ thống quy trình làm việc.*

Cấu trúc này cho phép xây dựng các ứng dụng mạnh mẽ và có khả năng mở rộng bằng những mẫu cơ bản như chuỗi tuần tự, phân nhánh/và tổng hợp để xử lý song song, cũng như logic switch-case cho các luồng có điều kiện.

## 3\. Ví dụ thực tế và phân tích mã

Bây giờ, hãy cùng tìm hiểu cách triển khai các mẫu quy trình làm việc khác nhau bằng framework. Chúng ta sẽ xem mã Python và .NET cho từng ví dụ.

### Trường hợp 1: Quy trình tuần tự cơ bản

Đây là mẫu đơn giản nhất, trong đó đầu ra của một tác tử được chuyển trực tiếp cho tác tử khác. Tình huống của chúng ta có một tác tử `FrontDesk` khách sạn đưa ra đề xuất du lịch, sau đó được một tác tử `Concierge` đánh giá.

*Sơ đồ quy trình FrontDesk -\> Concierge cơ bản.*

#### Bối cảnh tình huống

Một du khách yêu cầu gợi ý về một địa điểm ở Paris.

1.  Tác tử `FrontDesk` được thiết kế để trả lời ngắn gọn, đề xuất tham quan Bảo tàng Louvre.
2.  Tác tử `Concierge` ưu tiên những trải nghiệm chân thực nhận được đề xuất này. Tác tử xem xét đề xuất và đưa ra phản hồi, gợi ý một lựa chọn mang tính địa phương hơn, ít thu hút khách du lịch hơn.

#### Phân tích triển khai Python

Trong ví dụ Python, trước tiên chúng ta định nghĩa và tạo hai tác tử, mỗi tác tử có chỉ dẫn riêng.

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

Tiếp theo, `WorkflowBuilder` được dùng để xây dựng đồ thị. Thành phần `front_desk_agent` khởi chạy quy trình làm việc và chuyển phản hồi của nó cho `reviewer_agent`. Phản hồi của tác tử đánh giá là đầu ra của quy trình làm việc.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Cuối cùng, quy trình làm việc được thực thi với lời nhắc ban đầu của người dùng.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Phân tích triển khai

Phần triển khai .NET tuân theo logic rất tương tự. Trước tiên, các hằng số được định nghĩa cho tên và chỉ dẫn của các tác tử.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Các tác tử .NET dùng chung một Responses client dựa trên mô hình từ dự án Microsoft Foundry. `WorkflowBuilder` định tuyến đề xuất của nhân viên lễ tân đến tác tử đánh giá.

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

Sau đó, quy trình làm việc được chạy với thông điệp của người dùng và kết quả được truyền về.

### Trường hợp 2: Quy trình tuần tự nhiều bước

Mẫu này mở rộng chuỗi cơ bản để bao gồm nhiều tác tử hơn. Mẫu này phù hợp với các quy trình cần nhiều giai đoạn tinh chỉnh hoặc chuyển đổi.

#### Bối cảnh tình huống

Người dùng yêu cầu báo giá đồ nội thất dựa trên mô tả hoặc hình ảnh phòng khách.

1.  **Tác tử bán hàng**: Nhận diện các món đồ nội thất và tạo danh sách.
2.  **Tác tử định giá**: Nhận danh sách các món đồ và cung cấp bảng phân tích giá chi tiết, bao gồm các lựa chọn tiết kiệm, tầm trung và cao cấp.
3.  **Tác tử báo giá**: Nhận danh sách đã định giá và định dạng thành tài liệu báo giá chính thức bằng Markdown.

*Sơ đồ quy trình Bán hàng -\> Định giá -\> Báo giá.*

#### Phân tích triển khai Python

Ba tác tử được định nghĩa, mỗi tác tử có một vai trò chuyên biệt. Quy trình làm việc được xây dựng bằng `add_edge` để tạo thành một chuỗi: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Đầu vào là mô tả căn phòng bằng văn bản. Mỗi tác tử chuyển phản hồi của mình cho tác tử tiếp theo. Phản hồi của tác tử báo giá là đầu ra của quy trình làm việc.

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

#### .NET (C\#) Phân tích triển khai

Ví dụ .NET tương tự phiên bản Python. Ba tác tử (`salesAgent`, `priceAgent`, `quoteAgent`) được tạo. Thành phần `WorkflowBuilder` liên kết chúng theo trình tự.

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

Thông điệp của người dùng được tạo với cả dữ liệu hình ảnh (dưới dạng byte) và lời nhắc văn bản. Phương thức `InProcessExecution.RunStreamingAsync` khởi chạy quy trình làm việc và đầu ra cuối cùng được thu thập từ luồng.

### Trường hợp 3: Quy trình đồng thời

Mẫu này được dùng khi các nhiệm vụ có thể được thực hiện đồng thời để tiết kiệm thời gian. Mẫu này bao gồm việc “phân nhánh” đến nhiều tác tử và “tổng hợp” kết quả.

#### Bối cảnh tình huống

Người dùng yêu cầu lập kế hoạch cho chuyến đi đến Seattle.

1.  **Tác tử điều phối (Phân nhánh)**: Yêu cầu của người dùng được gửi đến hai tác tử cùng lúc.
2.  **Tác tử nghiên cứu**: Nghiên cứu các điểm tham quan, thời tiết và những điều cần lưu ý khi đi Seattle vào tháng 12.
3.  **Tác tử lập kế hoạch**: Độc lập tạo lịch trình du lịch chi tiết theo từng ngày.
4.  **Tác tử tổng hợp (Tổng hợp)**: Đầu ra từ cả tác tử nghiên cứu và tác tử lập kế hoạch được thu thập rồi trình bày cùng nhau thành kết quả cuối cùng.

*Sơ đồ quy trình đồng thời của tác tử Nghiên cứu và Lập kế hoạch.*

#### Phân tích triển khai Python

Sổ tay sử dụng một `InputDispatcher` bộ thực thi để gửi cùng một yêu cầu đến cả hai tác tử. `WorkflowBuilder` sau đó phân nhánh thông điệp đó và chỉ định cả hai tác tử làm bộ thực thi đầu ra:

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

Cả hai tác tử đều nhận yêu cầu ban đầu một cách độc lập. Tác tử lập kế hoạch tạo lịch trình từ yêu cầu đó; trong đồ thị này, tác tử không thể sử dụng phản hồi của tác tử nghiên cứu. Hãy truyền các sự kiện đầu ra của quy trình làm việc để gắn nhãn mỗi câu trả lời theo `event.executor_id`; thứ tự hoàn tất có thể thay đổi, vì vậy đừng gán ý nghĩa dựa trên vị trí phản hồi.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Nếu tác tử lập kế hoạch cần sử dụng các kết quả nghiên cứu, hãy dùng cạnh tuần tự thay vì phân nhánh:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Đồ thị tuần tự chuyển đầu ra của tác tử nghiên cứu cho tác tử lập kế hoạch trước khi tác tử này chạy. Xem [ví dụ về quy trình tuần tự](#case-2-multi-step-sequential-workflow) để biết mẫu này.

#### .NET (C\#) Phân tích triển khai

Trong .NET, mẫu này cần được định nghĩa rõ ràng hơn. Các bộ thực thi tùy chỉnh (`ConcurrentStartExecutor` và `ConcurrentAggregationExecutor`) được tạo để xử lý logic phân nhánh và tổng hợp.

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

Thành phần `WorkflowBuilder` sau đó sử dụng `AddFanOutEdge` và `AddFanInBarrierEdge` để xây dựng đồ thị với các bộ thực thi tùy chỉnh này và các tác tử.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Trường hợp 4: Quy trình có điều kiện

Quy trình làm việc có điều kiện bổ sung logic phân nhánh, cho phép hệ thống đi theo các hướng khác nhau dựa trên kết quả trung gian.

#### Bối cảnh tình huống

Quy trình làm việc này tự động hóa việc tạo và xuất bản hướng dẫn kỹ thuật.

1.  **Tác tử truyền bá kiến thức**: Viết bản nháp hướng dẫn dựa trên dàn ý và các URL được cung cấp.
2.  **Tác tử đánh giá nội dung**: Đánh giá bản nháp. Tác tử kiểm tra xem số từ có vượt quá 200 từ hay không.
3.  **Nhánh có điều kiện**:
      * **Nếu được duyệt (`Yes`)**: Quy trình làm việc tiếp tục đến `Publisher-Agent`.
      * **Nếu bị từ chối (`No`)**: Quy trình làm việc dừng lại và xuất lý do từ chối.
4.  **Tác tử xuất bản**: Nếu bản nháp được duyệt, tác tử này lưu nội dung vào tệp Markdown.

#### Phân tích triển khai Python

Ví dụ này dùng một hàm tùy chỉnh, `select_targets`, để triển khai logic có điều kiện. Hàm này được truyền cho `add_multi_selection_edge_group` và điều hướng quy trình làm việc dựa trên trường `review_result` trong đầu ra của tác tử đánh giá.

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

Các bộ thực thi tùy chỉnh như `to_reviewer_result` được dùng để phân tích đầu ra JSON từ các tác tử và chuyển đổi thành các đối tượng có kiểu mạnh mà hàm lựa chọn có thể kiểm tra.

#### .NET (C\#) Phân tích triển khai

Trong .NET, tác tử soạn thảo sử dụng kết nối Grounding with Bing Search của dự án. Phản hồi có cấu trúc của tác tử đánh giá trở thành một `ReviewResult`; các điều kiện cạnh có kiểu sẽ chọn tác tử xuất bản bằng Code Interpreter hoặc thông báo yêu cầu chỉnh sửa.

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

Chỉ `Yes` đến được `publishExecutor`; `No` sẽ gửi lý do và bản nháp trở lại để chỉnh sửa. Bộ thực thi đánh giá từ chối mọi giá trị khác.

## Kết luận

Microsoft Agent Framework Workflow cung cấp nền tảng mạnh mẽ và linh hoạt để điều phối các hệ thống đa tác tử phức tạp. Bằng cách tận dụng kiến trúc dựa trên đồ thị và các thành phần cốt lõi, nhà phát triển có thể thiết kế và triển khai các quy trình làm việc tinh vi bằng cả Python và .NET. Dù ứng dụng của bạn cần xử lý tuần tự đơn giản, thực thi song song hay logic điều kiện linh hoạt, framework đều cung cấp các công cụ để xây dựng giải pháp ứng dụng AI mạnh mẽ, có khả năng mở rộng và an toàn về kiểu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->