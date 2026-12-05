# Khám phá Microsoft Agent Framework

![Agent Framework](../../../translated_images/vi/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Giới thiệu

Bài học này sẽ bao gồm:

- Hiểu về Microsoft Agent Framework: Các tính năng chính và giá trị
- Khám phá các Khái niệm Chính của Microsoft Agent Framework
- Các Mẫu nâng cao của MAF: Quy trình làm việc, Middleware, và Bộ nhớ

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

- Xây dựng các Trợ lý AI sẵn sàng đưa vào sản xuất sử dụng Microsoft Agent Framework
- Áp dụng các tính năng cốt lõi của Microsoft Agent Framework vào các trường hợp sử dụng Agentic của bạn
- Sử dụng các mẫu nâng cao bao gồm quy trình làm việc, middleware và khả năng quan sát

## Ví dụ mã

Các ví dụ mã cho [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) có thể được tìm thấy trong kho lưu trữ này dưới các tệp `xx-python-agent-framework` và `xx-dotnet-agent-framework`.

## Hiểu về Microsoft Agent Framework

![Framework Intro](../../../translated_images/vi/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) là framework thống nhất của Microsoft để xây dựng các trợ lý AI. Nó cung cấp sự linh hoạt để giải quyết đa dạng các trường hợp sử dụng agentic xuất hiện trong môi trường sản xuất và nghiên cứu bao gồm:

- **Điều phối Agent tuần tự** trong các tình huống cần quy trình theo bước.
- **Điều phối đồng thời** trong các tình huống yêu cầu các agent hoàn thành nhiệm vụ cùng lúc.
- **Điều phối trò chuyện nhóm** trong các tình huống các agent có thể hợp tác với nhau trên một nhiệm vụ.
- **Điều phối chuyển giao** trong các tình huống các agent chuyển giao nhiệm vụ cho nhau khi các công việc con được hoàn tất.
- **Điều phối Magnetic** trong các tình huống agent quản lý tạo và chỉnh sửa danh sách nhiệm vụ và xử lý phối hợp các agent phụ để hoàn thành nhiệm vụ.

Để triển khai Trợ lý AI trong Sản xuất, MAF còn bao gồm các tính năng:

- **Khả năng quan sát** thông qua việc sử dụng OpenTelemetry, mọi hành động của Agent AI bao gồm gọi công cụ, các bước điều phối, luồng suy luận và theo dõi hiệu suất qua bảng điều khiển Microsoft Foundry.
- **Bảo mật** bằng cách lưu trữ agent trực tiếp trên Microsoft Foundry với các kiểm soát bảo mật như truy cập dựa trên vai trò, xử lý dữ liệu riêng tư và an toàn nội dung tích hợp.
- **Độ bền** khi các luồng agent và quy trình làm việc có thể tạm dừng, tiếp tục và khôi phục lỗi, cho phép quy trình chạy lâu hơn.
- **Kiểm soát** khi các quy trình làm việc có sự tham gia của con người được hỗ trợ, các tác vụ đánh dấu yêu cầu phê duyệt của con người.

Microsoft Agent Framework cũng tập trung vào tính tương tác bằng cách:

- **Không phụ thuộc vào đám mây** - Agent có thể chạy trong container, on-prem và trên nhiều đám mây khác nhau.
- **Không phụ thuộc vào nhà cung cấp** - Agent có thể được tạo qua SDK ưa thích của bạn bao gồm Azure OpenAI và OpenAI
- **Tích hợp chuẩn mở** - Agent có thể sử dụng các giao thức như Agent-to-Agent(A2A) và Model Context Protocol (MCP) để khám phá và sử dụng các agent và công cụ khác.
- **Plugin và Connector** - Kết nối được thiết lập với dịch vụ dữ liệu và bộ nhớ như Microsoft Fabric, SharePoint, Pinecone và Qdrant.

Hãy cùng xem các tính năng này được áp dụng vào một số khái niệm cốt lõi của Microsoft Agent Framework như thế nào.

Chạy mã Microsoft Agent Framework của bạn cục bộ, triển khai nó lên Microsoft Foundry dưới dạng agent được lưu trữ, hoặc kết nối nó với agent khởi tạo Foundry. Sử dụng agent khởi tạo có nghĩa là Foundry điều hành điều phối của agent đó; triển khai agent được lưu trữ nghĩa là mã của bạn kiểm soát điều phối trong khi Foundry quản lý việc lưu trữ. Xem [Các loại agent Microsoft tổng quan trong Bài 02](../02-explore-agentic-frameworks/README.md#các-loại-đại-lý-microsoft-trong-nháy-mắt) để tách biệt lựa chọn framework của bạn với lựa chọn runtime và hosting.

## Khái niệm chính của Microsoft Agent Framework

### Agents

![Agent Framework](../../../translated_images/vi/agent-components.410a06daf87b4fef.webp)

**Tạo Agents**

Việc tạo agent được thực hiện bằng cách định nghĩa dịch vụ suy luận (Nhà cung cấp LLM), một
tập hợp các hướng dẫn cho AI Agent tuân theo, và một `name` được phân công.
Cài đặt các phụ thuộc của khóa học và cấu hình dự án Microsoft Foundry của bạn
sử dụng [hướng dẫn thiết lập khóa học](../00-course-setup/README.md) trước khi chạy
các ví dụ này.

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

Với một điểm cuối Azure OpenAI độc lập, xem [Ví dụ Azure OpenAI Bài 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Nếu bạn cũng dùng OpenAI, thiết lập `OPENAI_API_KEY` trong môi trường của bạn. `OpenAIChatClient`
sử dụng API Responses và `OpenAIChatCompletionClient` sử dụng API Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Với điểm cuối Chat Completions tương thích OpenAI, chỉ định URL cơ sở và mẫu.
Ví dụ [MiniMax](https://platform.minimaxi.com/) cũng yêu cầu `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Với agent từ xa sử dụng giao thức A2A, xem [Ví dụ A2A Bài 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Chạy Agents**

Sử dụng `agent.run()` để nhận phản hồi đầy đủ. Để nhận cập nhật khi chúng đến,
lặp qua `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Mỗi lần chạy agent cũng có thể có các tùy chọn để tùy chỉnh các tham số như `max_tokens` được agent sử dụng, `tools` mà agent đó có thể gọi, và thậm chí cả chính `model` được dùng cho agent.

Điều này hữu ích trong các trường hợp cần mô hình hoặc công cụ cụ thể để hoàn thành nhiệm vụ của người dùng.

**Công cụ**

Công cụ có thể được định nghĩa cả khi định nghĩa agent:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

và cũng khi chạy agent:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Phiên làm việc của Agent**

Sử dụng `agent.create_session()` và truyền cùng một phiên cho mỗi lần chạy để giữ
trạng thái cuộc trò chuyện qua các lượt. Một lần chạy không có phiên không chia sẻ ngữ cảnh
với lần chạy sau.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Bạn sau đó có thể tuần tự hóa phiên để lưu trữ dùng sau:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware của Agent**

Agents tương tác với công cụ và LLM để hoàn thành nhiệm vụ của người dùng. Trong một số tình huống, ta muốn thực thi hoặc theo dõi các tương tác ở giữa các bước này. Middleware của Agent cho phép làm điều đó thông qua:

*Middleware Hàm*

Middleware này cho phép thực thi một hành động giữa agent và một hàm/công cụ mà nó sẽ gọi. Ví dụ khi bạn muốn ghi lại log cho các cuộc gọi hàm.

Trong đoạn mã dưới đây `next` xác định middleware tiếp theo hay hàm thực sự sẽ được gọi.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Middleware Chat*

Middleware này cho phép thực thi hoặc ghi lại log một hành động giữa agent và các yêu cầu với LLM.

Middleware này chứa thông tin quan trọng như `messages` được gửi đến dịch vụ AI.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**Bộ nhớ Agent**

Như đã đề cập trong bài học `Agentic Memory`, bộ nhớ là yếu tố quan trọng giúp agent hoạt động trên nhiều ngữ cảnh khác nhau. MAF cung cấp nhiều loại bộ nhớ khác nhau:

*Bộ nhớ trong phiên*

Đây là bộ nhớ được lưu trong các phiên trong thời gian chạy ứng dụng.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Thông điệp bền vững*

Bộ nhớ này dùng để lưu lịch sử hội thoại qua các phiên khác nhau. Nó được định nghĩa sử dụng `chat_message_store_factory` :

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*Bộ nhớ động*

Bộ nhớ này được thêm vào ngữ cảnh trước khi chạy agent. Các bộ nhớ này có thể được lưu trong dịch vụ bên ngoài như mem0:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**Khả năng quan sát của Agent**

Khả năng quan sát quan trọng để xây dựng hệ thống agent đáng tin cậy và dễ bảo trì. MAF tích hợp với OpenTelemetry để cung cấp tracing và meter cho việc quan sát tốt hơn.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### Quy trình làm việc

MAF cung cấp các quy trình làm việc là các bước được định nghĩa trước để hoàn thành một nhiệm vụ và bao gồm các agent AI như các thành phần trong các bước đó.

Quy trình làm việc bao gồm các thành phần khác nhau giúp kiểm soát luồng tốt hơn. Quy trình làm việc cũng cho phép **điều phối đa agent** và **lưu điểm kiểm tra** để lưu trạng thái quy trình làm việc.

Các thành phần cốt lõi của quy trình làm việc là:

**Executor**

Executor nhận các thông điệp đầu vào, thực hiện nhiệm vụ được giao, rồi tạo ra thông điệp đầu ra. Điều này giúp quy trình làm việc tiến về phía hoàn thành nhiệm vụ lớn hơn. Executor có thể là agent AI hoặc logic tùy chỉnh.

**Edges**

Edges dùng để định nghĩa luồng thông điệp trong quy trình làm việc. Bao gồm:

*Edges trực tiếp* - Kết nối một đối một đơn giản giữa các executor:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Edges điều kiện* - Kích hoạt khi điều kiện nhất định được thỏa mãn. Ví dụ, khi phòng khách sạn không có sẵn, một executor có thể đề xuất lựa chọn khác.

*Edges switch-case* - Điều hướng thông điệp tới các executor khác nhau dựa trên điều kiện định nghĩa. Ví dụ, nếu khách du lịch có quyền ưu tiên thì nhiệm vụ của họ sẽ được xử lý qua một quy trình làm việc khác.

*Edges fan-out* - Gửi một thông điệp đến nhiều đích.

*Edges fan-in* - Thu thập nhiều thông điệp từ các executor khác nhau và gửi đến một đích.

**Sự kiện**

Để cung cấp khả năng quan sát tốt hơn cho các quy trình làm việc, MAF cung cấp các sự kiện tích hợp sẵn cho việc thực thi bao gồm:

- `WorkflowStartedEvent`  - Bắt đầu thực thi quy trình làm việc
- `WorkflowOutputEvent` - Quy trình sản xuất đầu ra
- `WorkflowErrorEvent` - Quy trình gặp lỗi
- `ExecutorInvokeEvent`  - Executor bắt đầu xử lý
- `ExecutorCompleteEvent`  - Executor kết thúc xử lý
- `RequestInfoEvent` - Một yêu cầu được gửi đi

## Mẫu nâng cao của MAF

Các phần trên bao phủ các khái niệm chính của Microsoft Agent Framework. Khi bạn xây dựng các agent phức tạp hơn, đây là một số mẫu nâng cao cần xem xét:

- **Kết hợp Middleware**: Chuỗi nhiều handler middleware (ghi log, xác thực, giới hạn tần suất) dùng middleware hàm và chat để kiểm soát chi tiết hành vi agent.
- **Lưu điểm kiểm tra quy trình làm việc**: Dùng sự kiện quy trình làm việc và tuần tự hóa để lưu và tiếp tục các quy trình agent chạy lâu.
- **Lựa chọn công cụ động**: Kết hợp RAG trên mô tả công cụ với đăng ký công cụ của MAF để chỉ trình bày các công cụ liên quan cho mỗi truy vấn.
- **Chuyển giao đa agent**: Dùng edges quy trình làm việc và điều hướng theo điều kiện để điều phối chuyển giao giữa các agent chuyên môn.

## Lưu trữ Agents LangChain / LangGraph trên Microsoft Foundry

Microsoft Agent Framework là **tương thích framework** — bạn không giới hạn với các agent viết bằng MAF. Nếu bạn đã có một agent xây dựng bằng **LangChain** hoặc **LangGraph**, bạn có thể chạy nó như một **agent lưu trữ Microsoft Foundry** để Foundry quản lý runtime, phiên, mở rộng, định danh và các endpoint giao thức cho bạn, trong khi logic agent của bạn vẫn ở LangGraph.

Điều này được thực hiện với gói `langchain_azure_ai.agents.hosting`, gói này phơi bày một đồ thị LangGraph đã biên dịch qua cùng các giao thức mà các agent lưu trữ Foundry sử dụng.

**1. Cài đặt phần mở rộng hosting:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Phần mở rộng `hosting` cài đặt các thư viện giao thức Foundry: `azure-ai-agentserver-responses` (điểm cuối `/responses` tương thích OpenAI) và `azure-ai-agentserver-invocations` (điểm cuối `/invocations` chung).

**2. Chọn giao thức hosting:**

| Giao thức | Lớp lưu trữ | Endpoint | Sử dụng khi |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Bạn muốn chat tương thích OpenAI, streaming, lịch sử phản hồi, và threading hội thoại — mặc định được khuyến nghị cho agent hội thoại. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Bạn cần dạng JSON tùy chỉnh, điểm cuối webhook, hoặc xử lý không hội thoại. |

Vì **API Responses là API chính cho phát triển kiểu agent trong Foundry**, hãy bắt đầu với `ResponsesHostServer` cho hầu hết các agent.

**3. Cấu hình biến môi trường** (`az login` trước để `DefaultAzureCredential` xác thực):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Khi agent chạy dưới dạng agent lưu trữ trong Foundry, nền tảng sẽ tự động tiêm `FOUNDRY_PROJECT_ENDPOINT`.

**4. Phơi bày agent LangGraph qua giao thức Responses:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

Chạy cục bộ với `python main.py`, sau đó gửi yêu cầu Responses tới `http://localhost:8088/responses`.

**Hành vi chính:**

- **Hội thoại**: Client tiếp tục hội thoại bằng cách truyền `previous_response_id` hoặc ID `conversation`. Nếu đồ thị của bạn được biên dịch với bộ lưu kiểm tra LangGraph, Foundry khóa trạng thái hội thoại với điểm kiểm tra (dùng bộ lưu kiểm tra bền trong sản xuất; `MemorySaver` ổn cho thử nghiệm cục bộ).
- **Có con người trong vòng lặp**: Nếu đồ thị của bạn dùng LangGraph `interrupt()`, `ResponsesHostServer` hiển thị gián đoạn đang chờ như một mục `function_call` / `mcp_approval_request` của Responses, và client tiếp tục với một `function_call_output` / `mcp_approval_response` phù hợp.
- **Triển khai lên Foundry**: Dùng Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (cục bộ, yêu cầu Docker), rồi `azd provision` và `azd deploy`. Triển khai agent lưu trữ yêu cầu vai trò **Foundry Project Manager**.

Phiên bản chạy được của ví dụ này nằm trong [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Để xem hướng dẫn đầy đủ (giao thức Invocations, schema yêu cầu tùy chỉnh, và xử lý sự cố), xem [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Ví dụ mã

Các mẫu mã cho Microsoft Agent Framework có thể được tìm thấy trong kho lưu trữ này trong các tệp `xx-python-agent-framework` và `xx-dotnet-agent-framework`.

## Còn Thắc Mắc Gì Về Microsoft Agent Framework?

Tham gia [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ làm việc và nhận trả lời các câu hỏi về AI Agents của bạn.
## Bài Học Trước

[Bộ Nhớ cho AI Agents](../13-agent-memory/README.md)

## Bài Học Tiếp Theo

[Xây Dựng Các Agent Sử Dụng Máy Tính (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->