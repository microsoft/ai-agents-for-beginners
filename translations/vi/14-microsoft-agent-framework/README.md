# Khám phá Microsoft Agent Framework

![Agent Framework](../../../translated_images/vi/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Giới thiệu

Bài học này sẽ đề cập đến:

- Tìm hiểu Microsoft Agent Framework: Các tính năng và giá trị chính  
- Khám phá các khái niệm chính của Microsoft Agent Framework
- Các mẫu MAF nâng cao: Quy trình, middleware và bộ nhớ

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

- Xây dựng các AI Agent sẵn sàng cho môi trường production bằng Microsoft Agent Framework
- Áp dụng các tính năng cốt lõi của Microsoft Agent Framework cho các trường hợp sử dụng agentic của bạn
- Sử dụng các mẫu nâng cao bao gồm quy trình, middleware và khả năng quan sát

## Mẫu mã

Bạn có thể tìm thấy các mẫu mã cho [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) trong kho lưu trữ này, trong các tệp `xx-python-agent-framework` và `xx-dotnet-agent-framework`.

## Tìm hiểu Microsoft Agent Framework

![Framework Intro](../../../translated_images/vi/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) là framework hợp nhất của Microsoft để xây dựng các AI Agent. Framework này cung cấp tính linh hoạt để đáp ứng nhiều trường hợp sử dụng agentic trong cả môi trường production lẫn nghiên cứu, bao gồm:

- **Điều phối Agent tuần tự** trong các tình huống cần quy trình từng bước.
- **Điều phối đồng thời** trong các tình huống cần các agent hoàn thành tác vụ cùng lúc.
- **Điều phối trò chuyện nhóm** trong các tình huống các agent có thể cộng tác với nhau để thực hiện một tác vụ.
- **Điều phối bàn giao** trong các tình huống các agent bàn giao tác vụ cho nhau khi hoàn thành các tác vụ con.
- **Điều phối Magnetic** trong các tình huống một agent quản lý tạo và sửa đổi danh sách tác vụ, đồng thời điều phối các agent con để hoàn thành tác vụ.

Để triển khai AI Agent trong môi trường production, MAF cũng có các tính năng:

- **Khả năng quan sát** thông qua OpenTelemetry, cho phép theo dõi mọi hành động của AI Agent, bao gồm gọi công cụ, các bước điều phối, luồng suy luận và giám sát hiệu suất thông qua bảng điều khiển Microsoft Foundry.
- **Bảo mật** bằng cách lưu trữ agent nguyên bản trên Microsoft Foundry, bao gồm các biện pháp kiểm soát bảo mật như quyền truy cập dựa trên vai trò, xử lý dữ liệu riêng tư và tính năng an toàn nội dung tích hợp.
- **Độ bền** vì các luồng hội thoại và quy trình của Agent có thể tạm dừng, tiếp tục và khôi phục sau lỗi, cho phép các quy trình chạy lâu hơn.
- **Kiểm soát** vì các quy trình có sự tham gia của con người được hỗ trợ, trong đó các tác vụ được đánh dấu là cần con người phê duyệt.

Microsoft Agent Framework cũng chú trọng khả năng tương tác thông qua:

- **Không phụ thuộc vào đám mây** - Agent có thể chạy trong container, tại chỗ và trên nhiều đám mây khác nhau.
- **Không phụ thuộc vào nhà cung cấp** - Có thể tạo agent bằng SDK bạn ưu tiên, bao gồm Azure OpenAI và OpenAI
- **Tích hợp các tiêu chuẩn mở** - Agent có thể sử dụng các giao thức như Agent-to-Agent(A2A) và Model Context Protocol (MCP) để khám phá và sử dụng các agent cũng như công cụ khác.
- **Plugin và bộ kết nối** - Có thể kết nối với các dịch vụ dữ liệu và bộ nhớ như Microsoft Fabric, SharePoint, Pinecone và Qdrant.

Hãy cùng xem các tính năng này được áp dụng như thế nào vào một số khái niệm cốt lõi của Microsoft Agent Framework.

Chạy mã Microsoft Agent Framework của bạn cục bộ, triển khai mã lên Microsoft Foundry dưới dạng hosted agent hoặc kết nối mã với Foundry prompt agent. Sử dụng prompt agent nghĩa là Foundry chạy phần điều phối của agent đó; triển khai hosted agent nghĩa là mã của bạn đảm nhiệm phần điều phối, còn Foundry quản lý việc lưu trữ. Xem [các loại agent của Microsoft tổng quan trong Bài học 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) để phân biệt lựa chọn framework với lựa chọn môi trường chạy và lưu trữ.

## Các khái niệm chính của Microsoft Agent Framework

### Agent

![Agent Framework](../../../translated_images/vi/agent-components.410a06daf87b4fef.webp)

**Tạo Agent**

Việc tạo agent được thực hiện bằng cách xác định dịch vụ suy luận (nhà cung cấp LLM),
một tập hợp hướng dẫn để AI Agent làm theo và một `name` được chỉ định.
Cài đặt các phần phụ thuộc của khóa học và cấu hình dự án Microsoft Foundry
bằng [hướng dẫn thiết lập khóa học](../00-course-setup/README.md) trước khi chạy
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

Để sử dụng một điểm cuối Azure OpenAI độc lập, hãy xem [mẫu Azure OpenAI ở Bài học 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Nếu bạn cũng sử dụng OpenAI, hãy đặt `OPENAI_API_KEY` trong môi trường của bạn. `OpenAIChatClient`
sử dụng Responses API và `OpenAIChatCompletionClient` sử dụng Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Đối với điểm cuối Chat Completions tương thích với OpenAI, hãy chỉ định URL cơ sở và mô hình.
Ví dụ [MiniMax](https://platform.minimaxi.com/) này cũng yêu cầu `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Để sử dụng agent từ xa qua giao thức A2A, hãy xem [mẫu A2A ở Bài học 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Chạy Agent**

Dùng `agent.run()` để nhận phản hồi đầy đủ. Để nhận các bản cập nhật khi chúng đến,
hãy lặp qua `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Mỗi lần chạy agent cũng có thể có các tùy chọn để tùy chỉnh tham số, chẳng hạn như `max_tokens` được agent sử dụng, `tools` mà agent có thể gọi, và thậm chí cả chính `model` được agent sử dụng.

Điều này hữu ích trong các trường hợp cần mô hình hoặc công cụ cụ thể để hoàn thành tác vụ của người dùng.

**Công cụ**

Có thể xác định công cụ khi định nghĩa agent:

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

và cả khi chạy agent:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Phiên Agent**

Dùng `agent.create_session()` và truyền cùng một phiên vào mỗi lần chạy để duy trì
trạng thái hội thoại qua các lượt. Lần chạy không có phiên sẽ không chia sẻ ngữ cảnh
với lần chạy sau.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Sau đó, bạn có thể tuần tự hóa phiên để lưu trữ và sử dụng sau:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware của Agent**

Agent tương tác với công cụ và LLM để hoàn thành tác vụ của người dùng. Trong một số tình huống, chúng ta muốn thực thi hoặc theo dõi các hoạt động diễn ra giữa những tương tác này. Middleware của agent cho phép thực hiện điều đó thông qua:

*Middleware của hàm*

Middleware này cho phép thực thi một hành động giữa agent và hàm/công cụ mà agent sẽ gọi. Ví dụ về trường hợp sử dụng là khi bạn muốn ghi nhật ký cho lệnh gọi hàm.

Trong mã bên dưới, `next` xác định liệu middleware tiếp theo hay hàm thực tế sẽ được gọi.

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

*Middleware chat*

Middleware này cho phép thực thi hoặc ghi nhật ký một hành động giữa agent và các yêu cầu gửi đến LLM.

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

Như đã đề cập trong bài học `Agentic Memory`, bộ nhớ là yếu tố quan trọng giúp agent hoạt động trong các ngữ cảnh khác nhau. MAF cung cấp một số loại bộ nhớ:

*Lưu trữ trong bộ nhớ*

Đây là bộ nhớ được lưu trong các phiên trong thời gian ứng dụng chạy.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Thông điệp bền vững*

Bộ nhớ này được dùng để lưu lịch sử hội thoại qua các phiên khác nhau. Bộ nhớ được định nghĩa bằng `chat_message_store_factory` :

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

Bộ nhớ này được thêm vào ngữ cảnh trước khi chạy agent. Những bộ nhớ này có thể được lưu trữ trong các dịch vụ bên ngoài như mem0:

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

**Khả năng quan sát Agent**

Khả năng quan sát rất quan trọng để xây dựng các hệ thống agentic đáng tin cậy và dễ bảo trì. MAF tích hợp với OpenTelemetry để cung cấp tính năng truy vết và số liệu đo lường, giúp tăng khả năng quan sát.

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

### Quy trình

MAF cung cấp các quy trình gồm những bước được xác định trước để hoàn thành tác vụ và có AI Agent làm thành phần trong các bước đó.

Quy trình được tạo thành từ nhiều thành phần khác nhau, giúp kiểm soát luồng tốt hơn. Quy trình cũng hỗ trợ **điều phối nhiều agent** và **checkpointing** để lưu trạng thái quy trình.

Các thành phần cốt lõi của quy trình là:

**Executor**

Executor nhận thông điệp đầu vào, thực hiện các tác vụ được giao rồi tạo thông điệp đầu ra. Điều này giúp quy trình tiến tới hoàn thành tác vụ lớn hơn. Executor có thể là AI Agent hoặc logic tùy chỉnh.

**Cạnh**

Cạnh được dùng để xác định luồng thông điệp trong quy trình. Các loại cạnh bao gồm:

*Cạnh trực tiếp* - Kết nối đơn giản một-một giữa các executor:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Cạnh có điều kiện* - Được kích hoạt khi đáp ứng một điều kiện nhất định. Ví dụ, khi không còn phòng khách sạn, một executor có thể đề xuất các lựa chọn khác.

*Cạnh switch-case* - Định tuyến thông điệp đến các executor khác nhau dựa trên những điều kiện đã xác định. Ví dụ: nếu khách hàng đi du lịch có quyền ưu tiên thì các tác vụ của họ sẽ được xử lý thông qua một quy trình khác.

*Cạnh phân nhánh* - Gửi một thông điệp đến nhiều đích.

*Cạnh hội tụ* - Thu thập nhiều thông điệp từ các executor khác nhau và gửi đến một đích.

**Sự kiện**

Để tăng khả năng quan sát quy trình, MAF cung cấp các sự kiện tích hợp sẵn cho quá trình thực thi, bao gồm:

- `WorkflowStartedEvent`  - Quá trình thực thi quy trình bắt đầu
- `WorkflowOutputEvent` - Quy trình tạo ra đầu ra
- `WorkflowErrorEvent` - Quy trình gặp lỗi
- `ExecutorInvokeEvent`  - Executor bắt đầu xử lý
- `ExecutorCompleteEvent`  -  Executor hoàn tất xử lý
- `RequestInfoEvent` - Một yêu cầu được đưa ra

## Các mẫu MAF nâng cao

Các phần trên trình bày những khái niệm chính của Microsoft Agent Framework. Khi xây dựng các agent phức tạp hơn, bạn có thể cân nhắc một số mẫu nâng cao sau:

- **Kết hợp Middleware**: Kết nối nhiều trình xử lý middleware (ghi nhật ký, xác thực, giới hạn tốc độ) bằng middleware của hàm và chat để kiểm soát chi tiết hành vi của agent.
- **Checkpointing quy trình**: Sử dụng sự kiện quy trình và tuần tự hóa để lưu và tiếp tục các tiến trình agent chạy lâu.
- **Lựa chọn công cụ động**: Kết hợp RAG trên mô tả công cụ với tính năng đăng ký công cụ của MAF để chỉ hiển thị các công cụ phù hợp cho từng truy vấn.
- **Bàn giao giữa nhiều Agent**: Sử dụng cạnh quy trình và định tuyến có điều kiện để điều phối việc bàn giao giữa các agent chuyên biệt.

## Lưu trữ Agent LangChain / LangGraph trên Microsoft Foundry

Microsoft Agent Framework **tương tác được với các framework khác** — bạn không bị giới hạn ở các agent được viết bằng MAF. Nếu đã có agent được xây dựng bằng **LangChain** hoặc **LangGraph**, bạn có thể chạy agent đó dưới dạng **hosted agent của Microsoft Foundry** để Foundry quản lý môi trường chạy, phiên, khả năng mở rộng, danh tính và các điểm cuối giao thức, trong khi logic agent vẫn nằm trong LangGraph.

Việc này được thực hiện bằng gói `langchain_azure_ai.agents.hosting`, cung cấp một đồ thị LangGraph đã biên dịch thông qua cùng các giao thức mà hosted agent của Foundry sử dụng.

**1. Cài đặt phần bổ sung lưu trữ:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Phần bổ sung `hosting` cài đặt các thư viện giao thức Foundry: `azure-ai-agentserver-responses` (điểm cuối `/responses` tương thích với OpenAI) và `azure-ai-agentserver-invocations` (điểm cuối `/invocations` tổng quát).

**2. Chọn giao thức lưu trữ:**

| Giao thức | Lớp host | Điểm cuối | Sử dụng khi |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Bạn muốn có chat tương thích với OpenAI, truyền trực tuyến, lịch sử phản hồi và luồng hội thoại — lựa chọn mặc định được khuyến nghị cho các agent hội thoại. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Bạn cần cấu trúc JSON tùy chỉnh, điểm cuối kiểu webhook hoặc xử lý không theo hội thoại. |

Vì **Responses API là API chính để phát triển agent trên Foundry**, hãy bắt đầu với `ResponsesHostServer` cho hầu hết agent.

**3. Cấu hình biến môi trường** (`az login` trước để `DefaultAzureCredential` có thể xác thực):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Khi agent chạy dưới dạng hosted agent trên Foundry, nền tảng sẽ tự động đưa `FOUNDRY_PROJECT_ENDPOINT` vào.

**4. Cung cấp agent LangGraph qua giao thức Responses:**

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

Chạy cục bộ bằng `python main.py`, sau đó gửi yêu cầu Responses đến `http://localhost:8088/responses`.

**Các hành vi chính:**

- **Hội thoại**: Client tiếp tục một hội thoại bằng cách truyền `previous_response_id` hoặc ID `conversation`. Nếu đồ thị của bạn được biên dịch với LangGraph checkpointer, Foundry sẽ liên kết trạng thái hội thoại với checkpoint (hãy dùng checkpointer bền vững trong môi trường production; `MemorySaver` phù hợp để kiểm thử cục bộ).
- **Có sự tham gia của con người**: Nếu đồ thị của bạn sử dụng LangGraph `interrupt()`, `ResponsesHostServer` hiển thị interrupt đang chờ dưới dạng mục Responses `function_call` / `mcp_approval_request`, và client tiếp tục bằng `function_call_output` / `mcp_approval_response` tương ứng.
- **Triển khai lên Foundry**: Ví dụ `ResponsesHostServer` cục bộ này tự nó không phải là mẫu triển khai Foundry. Để triển khai thực tế, hãy làm theo [hướng dẫn bắt đầu nhanh về hosted agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) hiện hành, chọn lộ trình LangChain/LangGraph và sử dụng [mẫu hosted agent của Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) được duy trì. Việc triển khai yêu cầu vai trò **Foundry Project Manager** và các điều kiện tiên quyết bổ sung của dự án; hãy xem lại mẫu trước khi cấp phát tài nguyên.

Phiên bản có thể chạy cục bộ của ví dụ này nằm trong [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Để xem hướng dẫn đầy đủ về lưu trữ LangGraph, bao gồm giao thức Invocations, các lược đồ yêu cầu tùy chỉnh và cách khắc phục sự cố, hãy xem [Lưu trữ các tác tử LangGraph dưới dạng tác tử được lưu trữ trên Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Mẫu mã

Bạn có thể tìm thấy các mẫu mã cho Microsoft Agent Framework trong kho lưu trữ này, bên dưới các tệp `xx-python-agent-framework` và `xx-dotnet-agent-framework`.

## Bạn còn câu hỏi nào về Microsoft Agent Framework không?

Tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và được giải đáp các câu hỏi về Tác tử AI.
## Bài học trước

[Bộ nhớ cho Tác tử AI](../13-agent-memory/README.md)

## Bài học tiếp theo

[Xây dựng Tác tử sử dụng máy tính (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->