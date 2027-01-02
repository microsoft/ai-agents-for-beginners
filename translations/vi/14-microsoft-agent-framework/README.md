# Khám phá Microsoft Agent Framework

![Agent Framework](../../../translated_images/vi/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Giới thiệu

Bài học này sẽ đề cập đến:

- Tìm hiểu Microsoft Agent Framework: Các tính năng chính và giá trị  
- Khám phá các khái niệm chính của Microsoft Agent Framework
- Các mẫu MAF nâng cao: Quy trình làm việc, middleware và bộ nhớ

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

- Xây dựng các tác nhân AI sẵn sàng cho môi trường sản xuất bằng Microsoft Agent Framework
- Áp dụng các tính năng cốt lõi của Microsoft Agent Framework vào các trường hợp sử dụng tác nhân của bạn
- Sử dụng các mẫu nâng cao bao gồm quy trình làm việc, middleware và khả năng quan sát

## Mẫu mã 

Có thể tìm thấy các mẫu mã cho [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) trong kho lưu trữ này, bên trong các tệp `xx-python-agent-framework` và `xx-dotnet-agent-framework`.

## Tìm hiểu Microsoft Agent Framework

![Giới thiệu về Framework](../../../translated_images/vi/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) là framework hợp nhất của Microsoft để xây dựng các tác nhân AI. Framework này cung cấp sự linh hoạt để đáp ứng nhiều trường hợp sử dụng tác nhân khác nhau trong cả môi trường sản xuất lẫn nghiên cứu, bao gồm:

- **Điều phối tác nhân tuần tự** trong các tình huống cần quy trình làm việc từng bước.
- **Điều phối đồng thời** trong các tình huống các tác nhân cần hoàn thành nhiệm vụ cùng lúc.
- **Điều phối trò chuyện nhóm** trong các tình huống các tác nhân có thể cùng cộng tác để thực hiện một nhiệm vụ.
- **Điều phối bàn giao** trong các tình huống các tác nhân lần lượt bàn giao nhiệm vụ cho nhau khi hoàn thành các nhiệm vụ phụ.
- **Điều phối Magnetic** trong các tình huống một tác nhân quản lý tạo và sửa đổi danh sách nhiệm vụ, đồng thời điều phối các tác nhân phụ để hoàn thành nhiệm vụ.

Để triển khai các tác nhân AI trong môi trường sản xuất, MAF cũng có các tính năng hỗ trợ:

- **Khả năng quan sát** thông qua OpenTelemetry, trong đó mọi hành động của tác nhân AI—bao gồm gọi công cụ, các bước điều phối, luồng suy luận và giám sát hiệu suất—đều được theo dõi qua bảng điều khiển Microsoft Foundry.
- **Bảo mật** bằng cách lưu trữ tác nhân trực tiếp trên Microsoft Foundry, bao gồm các biện pháp kiểm soát bảo mật như quyền truy cập dựa trên vai trò, xử lý dữ liệu riêng tư và tính năng an toàn nội dung tích hợp.
- **Tính bền vững** vì các luồng tác nhân và quy trình làm việc có thể tạm dừng, tiếp tục và khôi phục sau lỗi, cho phép chạy các quy trình kéo dài hơn.
- **Khả năng kiểm soát** nhờ hỗ trợ quy trình có con người tham gia, trong đó các nhiệm vụ được đánh dấu là cần có sự phê duyệt của con người.

Microsoft Agent Framework cũng chú trọng khả năng tương tác thông qua:

- **Không phụ thuộc đám mây** - Tác nhân có thể chạy trong vùng chứa, tại chỗ và trên nhiều nền tảng đám mây khác nhau.
- **Không phụ thuộc nhà cung cấp** - Có thể tạo tác nhân thông qua SDK bạn ưa dùng, bao gồm Azure OpenAI và OpenAI
- **Tích hợp các tiêu chuẩn mở** - Tác nhân có thể sử dụng các giao thức như Agent-to-Agent(A2A) và Model Context Protocol (MCP) để khám phá và sử dụng các tác nhân cũng như công cụ khác.
- **Plugin và trình kết nối** - Có thể kết nối với các dịch vụ dữ liệu và bộ nhớ như Microsoft Fabric, SharePoint, Pinecone và Qdrant.

Hãy cùng xem những tính năng này được áp dụng như thế nào vào một số khái niệm cốt lõi của Microsoft Agent Framework.

Chạy mã Microsoft Agent Framework của bạn trên máy cục bộ, triển khai mã lên Microsoft Foundry dưới dạng tác nhân được lưu trữ hoặc kết nối mã với tác nhân prompt của Foundry. Khi dùng tác nhân prompt, Foundry sẽ chạy phần điều phối của tác nhân đó; còn khi triển khai tác nhân được lưu trữ, mã của bạn đảm nhiệm việc điều phối trong khi Foundry quản lý việc lưu trữ. Xem [Tổng quan về các loại tác nhân của Microsoft trong Bài học 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) để phân biệt lựa chọn framework với lựa chọn môi trường chạy và lưu trữ.

## Các khái niệm chính của Microsoft Agent Framework

### Tác nhân

![Agent Framework](../../../translated_images/vi/agent-components.410a06daf87b4fef.webp)

**Tạo tác nhân**

Việc tạo tác nhân được thực hiện bằng cách xác định dịch vụ suy luận (nhà cung cấp LLM), một
tập hợp chỉ dẫn mà tác nhân AI cần tuân theo và một `name` được chỉ định.
Cài đặt các phần phụ thuộc của khóa học và cấu hình dự án Microsoft Foundry của bạn
theo [hướng dẫn thiết lập khóa học](../00-course-setup/README.md) trước khi chạy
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

Với một endpoint Azure OpenAI độc lập, hãy xem [mẫu Azure OpenAI của Bài học 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework cũng có hai ứng dụng khách OpenAI. Điểm khác biệt giữa chúng là API mà chúng
gọi:

• **`OpenAIChatClient`**: Sử dụng Responses API, API mới hơn mà khóa học này dùng cho tác nhân và công cụ.

• **`OpenAIChatCompletionClient`**: Sử dụng Chat Completions API, API cũ hơn theo kiểu "gửi tin nhắn, nhận lại tin nhắn" mà nhiều ứng dụng hiện có vẫn dùng.

Trong khóa học này, cả hai ứng dụng khách đều kết nối với một lượt triển khai mô hình trong Microsoft Foundry. Bạn truyền
cho chúng `azure_endpoint` và `credential`, sử dụng các giá trị `AZURE_OPENAI_ENDPOINT` và
`AZURE_OPENAI_DEPLOYMENT` trong [hướng dẫn thiết lập khóa học](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Nếu bạn không chắc nên chọn loại nào, hãy chọn `OpenAIChatClient`. Giá trị `model` là
tên lượt triển khai Foundry của bạn, vì vậy nó tuân theo
[lịch ngừng hỗ trợ mô hình của Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
thay vì lịch của OpenAI.

Với endpoint Chat Completions tương thích OpenAI, hãy chỉ định URL cơ sở và mô hình.
Ví dụ [MiniMax](https://platform.minimaxi.com/) này cũng yêu cầu `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Với các tác nhân từ xa sử dụng giao thức A2A, hãy xem [mẫu A2A của Bài học 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Chạy tác nhân**

Dùng `agent.run()` để nhận phản hồi hoàn chỉnh. Để nhận các bản cập nhật ngay khi chúng đến,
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

Mỗi lần chạy tác nhân cũng có thể có các tùy chọn để tùy chỉnh những tham số như `max_tokens` mà tác nhân sử dụng, `tools` mà tác nhân có thể gọi, và thậm chí cả chính `model` được dùng cho tác nhân.

Điều này hữu ích trong các trường hợp cần những mô hình hoặc công cụ cụ thể để hoàn thành nhiệm vụ của người dùng.

**Công cụ**

Có thể định nghĩa công cụ khi định nghĩa tác nhân:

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

cũng như khi chạy tác nhân:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Phiên tác nhân**

Dùng `agent.create_session()` và truyền cùng một phiên vào mỗi lần chạy để duy trì
trạng thái hội thoại giữa các lượt. Lần chạy không có phiên sẽ không chia sẻ ngữ cảnh
với lần chạy sau.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Sau đó, bạn có thể tuần tự hóa phiên để lưu lại dùng sau:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware của tác nhân**

Tác nhân tương tác với công cụ và LLM để hoàn thành nhiệm vụ của người dùng. Trong một số tình huống, chúng ta muốn thực thi hoặc theo dõi các bước trung gian trong những tương tác này. Middleware của tác nhân cho phép thực hiện việc đó thông qua:

*Middleware hàm*

Middleware này cho phép chúng ta thực hiện một hành động giữa tác nhân và hàm/công cụ mà tác nhân sẽ gọi. Ví dụ, bạn có thể dùng middleware này để ghi nhật ký lời gọi hàm.

Trong đoạn mã dưới đây, `next` xác định xem middleware tiếp theo hay hàm thực tế sẽ được gọi.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Middleware chat*

Middleware này cho phép chúng ta thực hiện hoặc ghi nhật ký một hành động giữa tác nhân và các yêu cầu gửi đến LLM.

Middleware này chứa thông tin quan trọng như `messages` được gửi đến dịch vụ AI.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**Bộ nhớ tác nhân**

Trong [bài học về Bộ nhớ tác nhân](../13-agent-memory/README.md), bạn đã tìm hiểu lý do bộ nhớ quan trọng:
bộ nhớ giúp tác nhân ghi nhớ những gì bạn đã nói, để bạn không phải nhắc lại.
Microsoft Agent Framework cung cấp cho bạn ba thành phần cơ bản để xây dựng bộ nhớ, mỗi thành phần
đều dựa trên thành phần trước đó. Bạn không cần dùng cả ba cùng lúc. Hãy bắt đầu với các phiên rồi
bổ sung những thành phần khác khi tác nhân cần đến chúng.

*Bộ nhớ ngắn hạn với các phiên*

Một **phiên** lưu lịch sử của một cuộc hội thoại. Hãy hình dung đó như cuốn sổ ghi chú mà tác nhân
dùng khi trò chuyện với bạn. Bạn đã gặp các phiên ở phần Phiên tác nhân bên trên:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Bạn không cần thiết lập thêm gì. Agent Framework lưu các tin nhắn trong phiên cho
bạn bằng cách sử dụng **trình cung cấp lịch sử** tích hợp sẵn (một thành phần tải và lưu tin nhắn)
có tên `InMemoryHistoryProvider`. Cuốn sổ ghi chú này chỉ tồn tại trong thời gian chương trình chạy.

*Lưu cuộc hội thoại để dùng sau*

Để tiếp tục cuộc hội thoại sau khi ứng dụng khởi động lại, hãy lưu phiên rồi tải lại.
`to_dict()` chuyển phiên, bao gồm cả lịch sử của phiên, thành dữ liệu thuần mà bạn có thể lưu dưới dạng JSON:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

Tác nhân có thể trả lời "Lisbon" vì phiên được khôi phục vẫn chứa các tin nhắn trước đó.
Một ứng dụng thực tế thường lưu riêng một phiên cho mỗi người dùng trong cơ sở dữ liệu,
thay vì trong một tệp cục bộ.

*Bộ nhớ dài hạn với các trình cung cấp ngữ cảnh*

Đôi khi tác nhân cần ghi nhớ một thông tin qua *nhiều* cuộc hội thoại khác nhau, chẳng hạn như
chỗ ngồi yêu thích của một hành khách. **Trình cung cấp ngữ cảnh** đảm nhiệm việc này. Đây là một lớp nhỏ có
hai hook mà Agent Framework gọi ở mỗi lần chạy:

• **`before_run`**: Chạy trước khi gọi mô hình. Dùng nó để bổ sung thông tin tác nhân cần ghi nhớ, chẳng hạn như "Hành khách này thích ghế cạnh cửa sổ".

• **`after_run`**: Chạy sau khi mô hình trả lời. Dùng nó để phát hiện những thông tin mới đáng lưu giữ.

Sau đây là một trình cung cấp nhỏ có thể ghi nhớ một loại tùy chọn:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

Để sử dụng, hãy truyền trình cung cấp vào `as_agent()` cùng với `client` mà bạn đã tạo ở
đầu bài học này:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

Lần chạy thứ hai bắt đầu một phiên mới, vì vậy nó không thể xem cuộc hội thoại đầu tiên. Tác nhân
vẫn đề xuất ghế cạnh cửa sổ vì `before_run` đã thêm tùy chọn đã lưu
vào chỉ dẫn của tác nhân. Các phiên vẫn hoạt động như trước: Agent Framework tự động thêm
trình cung cấp lịch sử tích hợp sẵn, trừ khi bạn cung cấp trình riêng.

Ví dụ này lưu các tùy chọn trong bộ nhớ cho mọi người dùng, phù hợp cho việc học tập.
Trong ứng dụng thực tế, bạn sẽ lưu tùy chọn riêng cho từng người dùng trong cơ sở dữ liệu. Các dịch vụ bộ nhớ có sẵn có thể tích hợp
theo cách tương tự. Ví dụ, gói tùy chọn `agent-framework-mem0` (đang ở phiên bản phát hành trước
tại thời điểm viết bài) cung cấp `Mem0ContextProvider`, lưu trữ ký ức trong
[Mem0](../13-agent-memory/README.md#mem0).

**Khả năng quan sát tác nhân**

Khả năng quan sát rất quan trọng để xây dựng các hệ thống tác nhân đáng tin cậy và dễ bảo trì. MAF tích hợp với OpenTelemetry để cung cấp dữ liệu theo dõi và chỉ số, giúp cải thiện khả năng quan sát.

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

MAF cung cấp các quy trình làm việc gồm những bước được xác định trước để hoàn thành một nhiệm vụ, trong đó có thể bao gồm tác nhân AI như các thành phần ở những bước đó.

Quy trình làm việc được cấu thành từ nhiều thành phần khác nhau, giúp kiểm soát luồng tốt hơn. Quy trình làm việc cũng hỗ trợ **điều phối đa tác nhân** và **tạo điểm kiểm tra** để lưu trạng thái quy trình.

Các thành phần cốt lõi của quy trình làm việc gồm:

**Bộ thực thi**

Bộ thực thi nhận thông điệp đầu vào, thực hiện nhiệm vụ được giao rồi tạo ra thông điệp đầu ra. Quá trình này thúc đẩy quy trình làm việc tiến đến hoàn thành nhiệm vụ lớn hơn. Bộ thực thi có thể là tác nhân AI hoặc logic tùy chỉnh.

**Cạnh**

Cạnh được dùng để xác định luồng thông điệp trong quy trình làm việc. Có thể gồm:

*Cạnh trực tiếp* - Các kết nối đơn giản một-một giữa các bộ thực thi:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Cạnh có điều kiện* - Được kích hoạt sau khi đáp ứng một điều kiện nhất định. Ví dụ, khi phòng khách sạn không còn chỗ, một bộ thực thi có thể đề xuất các lựa chọn khác.

*Cạnh switch-case* - Định tuyến thông điệp đến các bộ thực thi khác nhau dựa trên những điều kiện đã xác định. Ví dụ, nếu khách hàng du lịch có quyền ưu tiên thì nhiệm vụ của họ sẽ được xử lý thông qua một quy trình làm việc khác.

*Cạnh phân nhánh* - Gửi một thông điệp đến nhiều đích.

*Cạnh hợp nhánh* - Thu thập nhiều thông điệp từ các bộ thực thi khác nhau rồi gửi đến một đích.

**Sự kiện**

Kiểm tra `event.type` trên từng `WorkflowEvent` để biết điều gì đã xảy ra:

- `started` - Quá trình thực thi quy trình làm việc bắt đầu
- `output` - Quy trình làm việc tạo đầu ra trong `event.data`
- `failed` - Quy trình làm việc kết thúc do gặp lỗi
- `executor_invoked` - Một bộ thực thi bắt đầu xử lý
- `executor_completed` - Một bộ thực thi hoàn tất xử lý
- `request_info` - Một bộ thực thi yêu cầu đầu vào. Dùng `event.request_id` để gửi câu trả lời.

## Các mẫu MAF nâng cao

Các phần trên trình bày những khái niệm chính của Microsoft Agent Framework. Khi xây dựng các tác nhân phức tạp hơn, bạn có thể cân nhắc một số mẫu nâng cao sau:

- **Kết hợp middleware**: Xâu chuỗi nhiều bộ xử lý middleware (ghi nhật ký, xác thực, giới hạn tốc độ) bằng middleware hàm và chat để kiểm soát hành vi của tác nhân một cách chi tiết.
- **Tạo điểm kiểm tra cho quy trình làm việc**: Dùng các sự kiện và tuần tự hóa quy trình làm việc để lưu và tiếp tục các tiến trình tác nhân chạy trong thời gian dài.
- **Lựa chọn công cụ động**: Kết hợp RAG trên mô tả công cụ với tính năng đăng ký công cụ của MAF để chỉ hiển thị các công cụ phù hợp với từng truy vấn.
- **Bàn giao giữa nhiều tác nhân**: Dùng các cạnh quy trình làm việc và định tuyến có điều kiện để điều phối việc bàn giao giữa các tác nhân chuyên biệt.

## Lưu trữ tác nhân LangChain / LangGraph trên Microsoft Foundry

Microsoft Agent Framework **tương thích với các framework khác** — bạn không bị giới hạn ở các agent được viết bằng MAF. Nếu bạn đã có một agent được xây dựng bằng **LangChain** hoặc **LangGraph**, bạn có thể chạy agent đó dưới dạng **agent được Microsoft Foundry lưu trữ**, để Foundry quản lý runtime, phiên, khả năng mở rộng, danh tính và các endpoint giao thức cho bạn, trong khi logic agent vẫn nằm trong LangGraph.

Việc này được thực hiện bằng gói `langchain_azure_ai.agents.hosting`, cung cấp một đồ thị LangGraph đã biên dịch thông qua cùng các giao thức mà agent được Foundry lưu trữ sử dụng.

**1. Cài đặt tiện ích bổ sung lưu trữ:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Tiện ích bổ sung `hosting` cài đặt các thư viện giao thức của Foundry: `azure-ai-agentserver-responses` (endpoint `/responses` tương thích với OpenAI) và `azure-ai-agentserver-invocations` (endpoint `/invocations` tổng quát).

**2. Chọn giao thức lưu trữ:**

| Giao thức | Lớp lưu trữ | Endpoint | Sử dụng khi |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Bạn muốn có tính năng trò chuyện tương thích với OpenAI, truyền phát, lịch sử phản hồi và phân luồng hội thoại — lựa chọn mặc định được khuyến nghị cho các agent hội thoại. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Bạn cần định dạng JSON tùy chỉnh, endpoint kiểu webhook hoặc xử lý không mang tính hội thoại. |

Vì **Responses API là API chính cho quá trình phát triển theo kiểu agent trong Foundry**, hãy bắt đầu với `ResponsesHostServer` cho hầu hết các agent.

**3. Cấu hình biến môi trường** (`az login` trước để `DefaultAzureCredential` có thể xác thực):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Khi agent sau này chạy dưới dạng agent được lưu trữ trong Foundry, nền tảng sẽ tự động chèn `FOUNDRY_PROJECT_ENDPOINT`.

**4. Đưa một agent LangGraph ra ngoài thông qua giao thức Responses:**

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

**Hành vi chính:**

- **Hội thoại**: Các máy khách tiếp tục một hội thoại bằng cách truyền `previous_response_id` hoặc ID `conversation`. Nếu đồ thị của bạn được biên dịch với trình lưu điểm kiểm tra LangGraph, Foundry sẽ liên kết trạng thái hội thoại với điểm kiểm tra (hãy dùng trình lưu điểm kiểm tra bền vững trong môi trường production; `MemorySaver` phù hợp để kiểm thử cục bộ).
- **Con người tham gia vào vòng lặp**: Nếu đồ thị của bạn sử dụng `interrupt()` của LangGraph, `ResponsesHostServer` sẽ hiển thị ngắt quãng đang chờ dưới dạng mục `function_call` / `mcp_approval_request` của Responses, và máy khách tiếp tục bằng `function_call_output` / `mcp_approval_response` tương ứng.
- **Triển khai lên Foundry**: Ví dụ `ResponsesHostServer` cục bộ này tự nó không phải là mẫu triển khai Foundry. Để triển khai thực tế, hãy làm theo [hướng dẫn bắt đầu nhanh về agent được lưu trữ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) hiện hành, chọn lộ trình LangChain/LangGraph và sử dụng [mẫu agent được Foundry lưu trữ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) được duy trì. Việc triển khai yêu cầu vai trò **Foundry Project Manager** và các điều kiện tiên quyết bổ sung của dự án; hãy xem lại mẫu trước khi cấp phát tài nguyên.

Phiên bản chạy được cục bộ của ví dụ này nằm trong [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Để xem hướng dẫn đầy đủ về cách lưu trữ LangGraph, bao gồm giao thức Invocations, lược đồ yêu cầu tùy chỉnh và cách khắc phục sự cố, hãy xem [Lưu trữ agent LangGraph dưới dạng agent được Foundry lưu trữ](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Mẫu mã 

Bạn có thể tìm thấy các mẫu mã cho Microsoft Agent Framework trong kho lưu trữ này, trong các tệp `xx-python-agent-framework` và `xx-dotnet-agent-framework`.

## Bạn còn câu hỏi nào khác về Microsoft Agent Framework?

Tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và được giải đáp các câu hỏi về AI Agents.
## Bài học trước

[Bộ nhớ cho AI Agents](../13-agent-memory/README.md)

## Bài học tiếp theo

[Xây dựng Agent sử dụng máy tính (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->