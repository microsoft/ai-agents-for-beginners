# Xây dựng ứng dụng đa tác tử với Workflow của Microsoft Agent Framework

Hướng dẫn này sẽ giúp bạn tìm hiểu và xây dựng ứng dụng đa tác tử bằng Microsoft Agent Framework. Chúng ta sẽ khám phá các khái niệm cốt lõi của hệ thống đa tác tử, tìm hiểu sâu về kiến trúc thành phần Workflow của framework, đồng thời xem qua các ví dụ thực tế bằng cả Python và .NET cho nhiều mẫu workflow khác nhau.

### Các điều kiện tiên quyết của Microsoft Foundry cho workflow có điều kiện

Workflow có điều kiện ở Bài học 8 yêu cầu một dự án Foundry có triển khai hỗ trợ Responses API, đầu ra có cấu trúc và các công cụ tích hợp sẵn của mẫu. Workflow này cũng yêu cầu một tài nguyên **Grounding with Bing Search** trả phí được kết nối với dự án. Danh tính đã đăng nhập cần có vai trò **Foundry User** trên dự án và quyền sử dụng kết nối Bing. Hãy yêu cầu quản trị viên dự án có vai trò **Foundry Project Manager** tạo hoặc thay đổi kết nối. Làm theo [Thiết lập khóa học](../../../00-course-setup/README.md) để đăng nhập Azure và thiết lập kết nối.

## 1\. Tìm hiểu về hệ thống đa tác tử

Tác tử AI là một hệ thống vượt xa khả năng của Mô hình Ngôn ngữ Lớn (LLM) tiêu chuẩn. Nó có thể nhận biết môi trường, đưa ra quyết định và thực hiện hành động để đạt được các mục tiêu cụ thể. Hệ thống đa tác tử gồm nhiều tác tử cộng tác để giải quyết một vấn đề mà một tác tử đơn lẻ khó hoặc không thể tự giải quyết.

### Các tình huống ứng dụng phổ biến

  * **Giải quyết vấn đề phức tạp**: Chia một nhiệm vụ lớn (ví dụ: lên kế hoạch cho một sự kiện toàn công ty) thành các nhiệm vụ con nhỏ hơn do những tác tử chuyên biệt đảm nhiệm (ví dụ: tác tử ngân sách, tác tử hậu cần, tác tử tiếp thị).
  * **Trợ lý ảo**: Một tác tử trợ lý chính giao các nhiệm vụ như lên lịch, nghiên cứu và đặt chỗ cho những tác tử chuyên biệt khác.
  * **Tạo nội dung tự động**: Một workflow trong đó một tác tử soạn nội dung, một tác tử khác kiểm tra độ chính xác và giọng văn, còn tác tử thứ ba xuất bản nội dung.

### Các mẫu đa tác tử

Hệ thống đa tác tử có thể được tổ chức theo một số mẫu, quyết định cách chúng tương tác:

  * **Tuần tự**: Các tác tử làm việc theo thứ tự được xác định trước, giống như dây chuyền lắp ráp. Đầu ra của một tác tử trở thành đầu vào của tác tử tiếp theo.
  * **Đồng thời**: Các tác tử làm việc song song trên những phần khác nhau của một nhiệm vụ và kết quả của chúng được tổng hợp ở cuối.
  * **Có điều kiện**: Workflow đi theo những nhánh khác nhau tùy vào đầu ra của một tác tử, tương tự như câu lệnh if-then-else.

## 2\. Kiến trúc Workflow của Microsoft Agent Framework

Hệ thống workflow của Agent Framework là một công cụ điều phối nâng cao được thiết kế để quản lý các tương tác phức tạp giữa nhiều tác tử. Hệ thống được xây dựng trên kiến trúc dựa trên đồ thị sử dụng [mô hình thực thi kiểu Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), trong đó quá trình xử lý diễn ra theo các bước được đồng bộ hóa gọi là "siêu bước".

### Các thành phần cốt lõi

Kiến trúc gồm ba phần chính:

1.  **Bộ thực thi**: Đây là các đơn vị xử lý cơ bản. Trong các ví dụ của chúng ta, `Agent` là một loại bộ thực thi. Mỗi bộ thực thi có thể có nhiều trình xử lý thông điệp, được tự động gọi dựa trên loại thông điệp nhận được.
2.  **Cạnh**: Chúng xác định đường đi của thông điệp giữa các bộ thực thi. Cạnh có thể có điều kiện, cho phép định tuyến thông tin linh hoạt qua đồ thị workflow.
3.  **Workflow**: Thành phần này điều phối toàn bộ quy trình, quản lý các bộ thực thi, cạnh và luồng thực thi tổng thể. Thành phần này đảm bảo thông điệp được xử lý theo đúng thứ tự và truyền các sự kiện để hỗ trợ khả năng quan sát.

*Sơ đồ minh họa các thành phần cốt lõi của hệ thống workflow.*

Cấu trúc này cho phép xây dựng các ứng dụng mạnh mẽ và có khả năng mở rộng bằng những mẫu cơ bản như chuỗi tuần tự, tỏa nhánh/thu nhánh để xử lý song song và logic switch-case cho các luồng có điều kiện.

## 3\. Ví dụ thực tế và phân tích mã

Bây giờ, hãy cùng tìm hiểu cách triển khai các mẫu workflow khác nhau bằng framework. Chúng ta sẽ xem mã Python và .NET cho từng ví dụ.

### Trường hợp 1: Workflow tuần tự cơ bản

Đây là mẫu đơn giản nhất, trong đó đầu ra của một tác tử được chuyển trực tiếp cho tác tử khác. Tình huống của chúng ta gồm một tác tử `FrontDesk` của khách sạn đưa ra đề xuất du lịch, sau đó đề xuất này được một tác tử `Concierge` xem xét.

*Sơ đồ workflow FrontDesk -\> Concierge cơ bản.*

#### Bối cảnh tình huống

Một du khách hỏi xin gợi ý ở Paris.

1.  Tác tử `FrontDesk`, được thiết kế để trả lời ngắn gọn, đề xuất ghé thăm Bảo tàng Louvre.
2.  Tác tử `Concierge`, ưu tiên những trải nghiệm chân thực, nhận được gợi ý này. Tác tử xem xét đề xuất và đưa ra phản hồi, gợi ý một lựa chọn mang tính địa phương hơn và ít thu hút khách du lịch hơn.

#### Phân tích triển khai Python

Trong ví dụ Python, trước tiên chúng ta định nghĩa và tạo hai tác tử, mỗi tác tử có hướng dẫn cụ thể.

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

Tiếp theo, `WorkflowBuilder` được dùng để xây dựng đồ thị. `front_desk_agent` được đặt làm điểm bắt đầu và một cạnh được tạo để kết nối đầu ra của nó với `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Cuối cùng, workflow được thực thi với lời nhắc ban đầu của người dùng.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Phân tích triển khai .NET (C\#)

Phần triển khai .NET tuân theo logic rất tương tự. Trước tiên, các hằng số được định nghĩa cho tên và hướng dẫn của các tác tử.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Các tác tử .NET dùng chung một máy khách Responses được hỗ trợ bởi mô hình từ dự án Microsoft Foundry. `WorkflowBuilder` định tuyến đề xuất của lễ tân đến tác tử đánh giá.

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

Sau đó, workflow được chạy với thông điệp của người dùng và kết quả được truyền trực tuyến trở lại.

### Trường hợp 2: Workflow tuần tự nhiều bước

Mẫu này mở rộng chuỗi cơ bản để bao gồm nhiều tác tử hơn. Mẫu này phù hợp với các quy trình cần nhiều giai đoạn tinh chỉnh hoặc chuyển đổi.

#### Bối cảnh tình huống

Người dùng cung cấp hình ảnh phòng khách và yêu cầu báo giá đồ nội thất.

1.  **Sales-Agent**: Nhận diện các món đồ nội thất trong hình ảnh và lập danh sách.
2.  **Price-Agent**: Nhận danh sách các món đồ và cung cấp bảng phân tích giá chi tiết, bao gồm các lựa chọn tiết kiệm, tầm trung và cao cấp.
3.  **Quote-Agent**: Nhận danh sách có giá và định dạng thành tài liệu báo giá chính thức bằng Markdown.

*Sơ đồ workflow Sales -\> Price -\> Quote.*

#### Phân tích triển khai Python

Ba tác tử được định nghĩa, mỗi tác tử có một vai trò chuyên biệt. Workflow được xây dựng bằng `add_edge` để tạo thành chuỗi: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Đầu vào là một `ChatMessage` bao gồm cả văn bản và URI hình ảnh. Framework xử lý việc chuyển đầu ra của từng tác tử cho tác tử tiếp theo trong chuỗi cho đến khi tạo ra báo giá cuối cùng.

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

#### Phân tích triển khai .NET (C\#)

Ví dụ .NET tương tự như phiên bản Python. Ba tác tử (`salesAgent`, `priceAgent`, `quoteAgent`) được tạo. `WorkflowBuilder` liên kết chúng theo trình tự.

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

Thông điệp của người dùng được tạo với cả dữ liệu hình ảnh (dưới dạng byte) và lời nhắc văn bản. Phương thức `InProcessExecution.RunStreamingAsync` khởi chạy workflow và đầu ra cuối cùng được lấy từ luồng.

### Trường hợp 3: Workflow đồng thời

Mẫu này được sử dụng khi các nhiệm vụ có thể thực hiện đồng thời để tiết kiệm thời gian. Mẫu này gồm bước "tỏa nhánh" đến nhiều tác tử và bước "thu nhánh" để tổng hợp kết quả.

#### Bối cảnh tình huống

Người dùng yêu cầu lên kế hoạch cho chuyến đi đến Seattle.

1.  **Dispatcher (Tỏa nhánh)**: Yêu cầu của người dùng được gửi đến hai tác tử cùng lúc.
2.  **Researcher-Agent**: Nghiên cứu các điểm tham quan, thời tiết và những điều cần lưu ý khi đi Seattle vào tháng 12.
3.  **Plan-Agent**: Độc lập tạo lịch trình du lịch chi tiết theo từng ngày.
4.  **Aggregator (Thu nhánh)**: Đầu ra của cả tác tử nghiên cứu và tác tử lập kế hoạch được thu thập và trình bày cùng nhau thành kết quả cuối cùng.

*Sơ đồ workflow đồng thời của Researcher và Planner.*

#### Phân tích triển khai Python

Sổ tay sử dụng bộ thực thi `InputDispatcher` để gửi cùng một yêu cầu đến cả hai tác tử. Sau đó, `WorkflowBuilder` tỏa thông điệp đó đến các tác tử và chỉ định cả hai làm bộ thực thi đầu ra:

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

Cả hai tác tử nhận yêu cầu ban đầu một cách độc lập. Tác tử lập kế hoạch tạo lịch trình từ yêu cầu đó; tác tử này không thể sử dụng phản hồi của tác tử nghiên cứu trong đồ thị này. Hãy truyền trực tuyến các sự kiện đầu ra của workflow để gắn nhãn mỗi câu trả lời bằng `event.executor_id` tương ứng; thứ tự hoàn tất có thể thay đổi, vì vậy đừng diễn giải dựa trên vị trí của phản hồi.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Nếu tác tử lập kế hoạch cần sử dụng các phát hiện của tác tử nghiên cứu, hãy dùng cạnh tuần tự thay vì tỏa nhánh:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Đồ thị tuần tự chuyển đầu ra của tác tử nghiên cứu cho tác tử lập kế hoạch trước khi tác tử lập kế hoạch chạy. Xem [ví dụ workflow tuần tự](#case-2-multi-step-sequential-workflow) để biết mẫu này.

#### Phân tích triển khai .NET (C\#)

Trong .NET, mẫu này cần được định nghĩa tường minh hơn. Các bộ thực thi tùy chỉnh (`ConcurrentStartExecutor` và `ConcurrentAggregationExecutor`) được tạo để xử lý logic tỏa nhánh và thu nhánh.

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

Sau đó, `WorkflowBuilder` sử dụng `AddFanOutEdge` và `AddFanInBarrierEdge` để xây dựng đồ thị với các bộ thực thi tùy chỉnh và các tác tử này.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Trường hợp 4: Workflow có điều kiện

Workflow có điều kiện đưa logic phân nhánh vào hệ thống, cho phép hệ thống đi theo các đường dẫn khác nhau dựa trên kết quả trung gian.

#### Bối cảnh tình huống

Workflow này tự động hóa việc tạo và xuất bản hướng dẫn kỹ thuật.

1.  **Evangelist-Agent**: Viết bản nháp hướng dẫn dựa trên dàn ý và các URL được cung cấp.
2.  **ContentReviewer-Agent**: Đánh giá bản nháp. Tác tử kiểm tra xem số từ có vượt quá 200 từ hay không.
3.  **Nhánh có điều kiện**:
      * **Nếu được phê duyệt (`Yes`)**: Workflow tiếp tục đến `Publisher-Agent`.
      * **Nếu bị từ chối (`No`)**: Workflow dừng và xuất lý do từ chối.
4.  **Publisher-Agent**: Nếu bản nháp được phê duyệt, tác tử này lưu nội dung vào một tệp Markdown.

#### Phân tích triển khai Python

Ví dụ này sử dụng một hàm tùy chỉnh, `select_targets`, để triển khai logic có điều kiện. Hàm này được truyền cho `add_multi_selection_edge_group` và điều hướng workflow dựa trên trường `review_result` trong đầu ra của tác tử đánh giá.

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

Các bộ thực thi tùy chỉnh như `to_reviewer_result` được dùng để phân tích đầu ra JSON từ các tác tử và chuyển đổi đầu ra thành các đối tượng có kiểu mạnh mà hàm lựa chọn có thể kiểm tra.

#### Phân tích triển khai .NET (C\#)

Trong .NET, tác tử soạn thảo sử dụng kết nối Grounding with Bing Search của dự án. Phản hồi có cấu trúc của tác tử đánh giá trở thành một `ReviewResult`; các điều kiện cạnh có kiểu sẽ chọn tác tử xuất bản Code Interpreter hoặc thông báo yêu cầu chỉnh sửa.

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

Chỉ `Yes` mới đến được `publishExecutor`; `No` gửi lý do và bản nháp trở lại để chỉnh sửa. Bộ thực thi đánh giá từ chối mọi giá trị khác.

## Kết luận

Microsoft Agent Framework Workflow cung cấp nền tảng linh hoạt và mạnh mẽ để điều phối các hệ thống đa tác tử phức tạp. Bằng cách tận dụng kiến trúc dựa trên đồ thị và các thành phần cốt lõi, nhà phát triển có thể thiết kế và triển khai các workflow tinh vi bằng cả Python và .NET. Dù ứng dụng của bạn cần xử lý tuần tự đơn giản, thực thi song song hay logic có điều kiện linh hoạt, framework đều cung cấp công cụ để xây dựng các giải pháp mạnh mẽ, có khả năng mở rộng và an toàn về kiểu, được hỗ trợ bởi AI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->