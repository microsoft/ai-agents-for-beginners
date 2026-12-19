# Khám phá Microsoft Agent Framework

![Agent Framework](../../../translated_images/vi/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Giới thiệu

Bài học này sẽ đề cập đến:

- Tìm hiểu Microsoft Agent Framework: các tính năng và giá trị chính  
- Khám phá các khái niệm chính của Microsoft Agent Framework
- Các mẫu MAF nâng cao: quy trình làm việc, middleware và bộ nhớ

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

- Xây dựng các tác nhân AI sẵn sàng cho môi trường production bằng Microsoft Agent Framework
- Áp dụng các tính năng cốt lõi của Microsoft Agent Framework cho các trường hợp sử dụng tác nhân của bạn
- Sử dụng các mẫu nâng cao, bao gồm quy trình làm việc, middleware và khả năng quan sát

## Mã mẫu 

Có thể tìm thấy mã mẫu cho [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) trong kho lưu trữ này, tại các thư mục `xx-python-agent-framework` và `xx-dotnet-agent-framework` tệp.

## Tìm hiểu Microsoft Agent Framework

![Giới thiệu về Framework](../../../translated_images/vi/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) là framework hợp nhất của Microsoft để xây dựng các tác nhân AI. Framework này linh hoạt, đáp ứng nhiều trường hợp sử dụng tác nhân trong cả môi trường production lẫn nghiên cứu, bao gồm:

- **Điều phối tác nhân tuần tự** trong các tình huống cần quy trình làm việc từng bước.
- **Điều phối đồng thời** trong các tình huống cần các tác nhân hoàn thành nhiệm vụ cùng lúc.
- **Điều phối trò chuyện nhóm** trong các tình huống các tác nhân có thể cùng cộng tác thực hiện một nhiệm vụ.
- **Điều phối bàn giao** trong các tình huống các tác nhân lần lượt bàn giao nhiệm vụ cho nhau khi hoàn thành các nhiệm vụ con.
- **Điều phối linh hoạt** trong các tình huống một tác nhân quản lý tạo và sửa đổi danh sách nhiệm vụ, đồng thời điều phối các tác nhân con để hoàn thành nhiệm vụ.

Để triển khai tác nhân AI trong môi trường production, MAF cũng cung cấp các tính năng:

- **Khả năng quan sát** thông qua OpenTelemetry, cho phép theo dõi mọi hoạt động của tác nhân AI, bao gồm gọi công cụ, các bước điều phối, luồng suy luận và giám sát hiệu năng qua bảng điều khiển Microsoft Foundry.
- **Bảo mật** bằng cách lưu trữ tác nhân trực tiếp trên Microsoft Foundry, nền tảng có các biện pháp kiểm soát bảo mật như quyền truy cập dựa trên vai trò, xử lý dữ liệu riêng tư và tính năng an toàn nội dung tích hợp.
- **Tính bền vững** vì các luồng tác nhân và quy trình làm việc có thể tạm dừng, tiếp tục và khôi phục sau lỗi, cho phép chạy các quy trình lâu hơn.
- **Khả năng kiểm soát** vì các quy trình có người tham gia được hỗ trợ, trong đó nhiệm vụ có thể được đánh dấu là cần con người phê duyệt.

Microsoft Agent Framework cũng chú trọng khả năng tương tác thông qua:

- **Không phụ thuộc vào đám mây** - Tác nhân có thể chạy trong container, tại chỗ và trên nhiều đám mây khác nhau.
- **Không phụ thuộc vào nhà cung cấp** - Có thể tạo tác nhân bằng SDK bạn ưu tiên, bao gồm Azure OpenAI và OpenAI
- **Tích hợp các tiêu chuẩn mở** - Tác nhân có thể sử dụng các giao thức như Agent-to-Agent(A2A) và Model Context Protocol (MCP) để tìm và sử dụng các tác nhân cũng như công cụ khác.
- **Plugin và bộ kết nối** - Có thể kết nối với các dịch vụ dữ liệu và bộ nhớ như Microsoft Fabric, SharePoint, Pinecone và Qdrant.

Hãy cùng tìm hiểu cách áp dụng những tính năng này vào một số khái niệm cốt lõi của Microsoft Agent Framework.

Chạy mã Microsoft Agent Framework cục bộ, triển khai mã lên Microsoft Foundry dưới dạng tác nhân được lưu trữ hoặc kết nối mã với tác nhân prompt của Foundry. Khi dùng tác nhân prompt, Foundry điều phối tác nhân đó; còn khi triển khai tác nhân được lưu trữ, mã của bạn đảm nhiệm việc điều phối trong khi Foundry quản lý việc lưu trữ. Hãy xem [Tổng quan các loại tác nhân Microsoft trong Bài học 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) để phân biệt lựa chọn framework với lựa chọn môi trường chạy và lưu trữ.

## Các khái niệm chính của Microsoft Agent Framework

### Tác nhân

![Agent Framework](../../../translated_images/vi/agent-components.410a06daf87b4fef.webp)

**Tạo tác nhân**

Việc tạo tác nhân được thực hiện bằng cách xác định dịch vụ suy luận (nhà cung cấp LLM), một
tập hợp chỉ dẫn để tác nhân AI làm theo và một `name`.
Cài đặt các phần phụ thuộc của khóa học và cấu hình dự án Microsoft Foundry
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

Đối với một điểm cuối Azure OpenAI độc lập, hãy xem [mẫu Azure OpenAI ở Bài học 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework cũng có hai ứng dụng khách OpenAI. Điểm khác biệt giữa chúng là API
mà chúng gọi:

• **`OpenAIChatClient`**: Sử dụng Responses API, API mới hơn mà khóa học này dùng cho tác nhân và công cụ.

• **`OpenAIChatCompletionClient`**: Sử dụng Chat Completions API, API cũ hơn theo kiểu “gửi tin nhắn, nhận lại tin nhắn”, hiện vẫn được nhiều ứng dụng dùng.

Trong khóa học này, cả hai ứng dụng khách đều kết nối với một model deployment trong Microsoft Foundry. Bạn truyền cho
chúng `azure_endpoint` và `credential`, bằng cách sử dụng các giá trị `AZURE_OPENAI_ENDPOINT` và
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

Nếu chưa chắc nên chọn loại nào, hãy chọn `OpenAIChatClient`. Giá trị `model` là
tên deployment Foundry của bạn, vì vậy nó tuân theo
[lịch ngừng hỗ trợ model của Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
chứ không phải của OpenAI.

Đối với điểm cuối Chat Completions tương thích với OpenAI, hãy chỉ định URL cơ sở và model.
Ví dụ [MiniMax](https://platform.minimaxi.com/) này cũng yêu cầu `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Đối với tác nhân từ xa sử dụng giao thức A2A, hãy xem [mẫu A2A ở Bài học 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Chạy tác nhân**

Dùng `agent.run()` để nhận phản hồi hoàn chỉnh. Để nhận các cập nhật ngay khi chúng đến, hãy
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

Mỗi lần chạy tác nhân cũng có thể có các tùy chọn để tùy chỉnh tham số, chẳng hạn như `max_tokens` được tác nhân sử dụng, `tools` tác nhân đó có thể gọi và thậm chí cả `model` được dùng cho chính tác nhân.

Điều này hữu ích trong trường hợp cần các model hoặc công cụ cụ thể để hoàn thành nhiệm vụ của người dùng.

**Công cụ**

Có thể xác định công cụ khi định nghĩa tác nhân:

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

và cả khi chạy tác nhân:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Phiên tác nhân**

Dùng `agent.create_session()` và truyền cùng một phiên cho mỗi lần chạy để duy trì
trạng thái hội thoại qua các lượt. Lần chạy không có phiên sẽ không chia sẻ ngữ cảnh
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

Tác nhân tương tác với công cụ và LLM để hoàn thành nhiệm vụ của người dùng. Trong một số tình huống, chúng ta muốn thực thi hoặc theo dõi các tương tác này. Middleware của tác nhân cho phép thực hiện việc đó thông qua:

*Middleware hàm*

Middleware này cho phép thực thi một hành động giữa tác nhân và một hàm/công cụ mà tác nhân sẽ gọi. Ví dụ, bạn có thể dùng tính năng này để ghi nhật ký lệnh gọi hàm.

Trong đoạn mã dưới đây, `next` xác định liệu có nên gọi middleware tiếp theo hay chính hàm đó.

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

*Middleware trò chuyện*

Middleware này cho phép thực thi hoặc ghi nhật ký một hành động giữa tác nhân và các yêu cầu gửi đến LLM.

Phần này chứa thông tin quan trọng như `messages` được gửi đến dịch vụ AI.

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

**Bộ nhớ tác nhân**

Trong [bài học về Bộ nhớ tác nhân](../13-agent-memory/README.md), bạn đã thấy vì sao bộ nhớ quan trọng:
nó giúp tác nhân nhớ những gì bạn đã nói, để bạn không phải nhắc lại.
Microsoft Agent Framework cung cấp ba khối xây dựng bộ nhớ, mỗi khối
được xây dựng dựa trên khối trước đó. Bạn không cần dùng cả ba cùng lúc. Hãy bắt đầu với phiên rồi
bổ sung các thành phần khác khi tác nhân cần.

*Bộ nhớ ngắn hạn với phiên*

Một **phiên** lưu giữ lịch sử của một cuộc hội thoại. Hãy hình dung đó là cuốn sổ ghi chú mà tác nhân
duy trì trong khi bạn trò chuyện. Bạn đã gặp các phiên trong phần Phiên tác nhân ở trên:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Không cần thiết lập gì thêm. Agent Framework lưu các tin nhắn trong phiên cho
bạn bằng một **nhà cung cấp lịch sử** (là thành phần tải và lưu tin nhắn)
có tên `InMemoryHistoryProvider`. Cuốn sổ ghi chú này chỉ tồn tại trong lúc chương trình chạy.

*Lưu cuộc hội thoại để dùng sau*

Để tiếp tục cuộc hội thoại sau khi ứng dụng khởi động lại, hãy lưu phiên rồi tải lại.
`to_dict()` chuyển phiên, bao gồm cả lịch sử, thành dữ liệu thuần có thể lưu dưới dạng JSON:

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

Tác nhân có thể trả lời “Lisbon” vì phiên được khôi phục vẫn chứa các
tin nhắn trước đó. Ứng dụng thực tế thường lưu một phiên cho mỗi người dùng trong cơ sở dữ liệu thay
vì trong tệp cục bộ.

*Bộ nhớ dài hạn với nhà cung cấp ngữ cảnh*

Đôi khi tác nhân cần nhớ một sự thật qua nhiều *cuộc* hội thoại, chẳng hạn như
chỗ ngồi yêu thích của một du khách. Một **nhà cung cấp ngữ cảnh** đảm nhiệm việc này. Đây là một lớp nhỏ với
hai hook mà Agent Framework gọi trong mỗi lần chạy:

• **`before_run`**: Chạy trước khi gọi model. Dùng hook này để bổ sung những điều tác nhân cần nhớ, chẳng hạn “Du khách này thích ghế cạnh cửa sổ”.

• **`after_run`**: Chạy sau khi model trả lời. Dùng hook này để phát hiện thông tin mới đáng lưu giữ.

Dưới đây là một nhà cung cấp đơn giản ghi nhớ một loại sở thích:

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

Để dùng, hãy truyền nhà cung cấp vào `as_agent()` cùng với `client` mà bạn đã tạo ở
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

Lần chạy thứ hai bắt đầu một phiên mới nên không thể xem cuộc hội thoại đầu tiên. Tuy vậy,
tác nhân vẫn gợi ý ghế cạnh cửa sổ vì `before_run` đã thêm sở thích đã lưu
vào chỉ dẫn của nó. Các phiên vẫn hoạt động như trước: Agent Framework tự động thêm nhà cung cấp lịch sử tích hợp
trừ khi bạn cung cấp nhà cung cấp riêng.

Ví dụ này lưu sở thích trong bộ nhớ cho mọi người dùng, phù hợp để học tập.
Trong ứng dụng thực tế, bạn sẽ lưu sở thích riêng cho từng người dùng trong cơ sở dữ liệu. Các dịch vụ bộ nhớ có sẵn cũng tích hợp
theo cách tương tự. Ví dụ, gói `agent-framework-mem0` tùy chọn (ở trạng thái phát hành trước
tại thời điểm viết bài) cung cấp `Mem0ContextProvider`, lưu trữ ký ức trong
[Mem0](../13-agent-memory/README.md#mem0).

**Khả năng quan sát tác nhân**

Khả năng quan sát rất quan trọng để xây dựng các hệ thống tác nhân đáng tin cậy và dễ bảo trì. MAF tích hợp với OpenTelemetry để cung cấp tracing và các chỉ số, giúp tăng khả năng quan sát.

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

MAF cung cấp các quy trình làm việc gồm những bước được xác định trước để hoàn thành nhiệm vụ, trong đó tác nhân AI là thành phần của các bước đó.

Quy trình làm việc được tạo thành từ nhiều thành phần khác nhau giúp kiểm soát luồng tốt hơn. Quy trình làm việc cũng cho phép **điều phối nhiều tác nhân** và **tạo điểm kiểm tra** để lưu trạng thái quy trình làm việc.

Các thành phần cốt lõi của quy trình làm việc gồm:

**Bộ thực thi**

Bộ thực thi nhận thông điệp đầu vào, thực hiện nhiệm vụ được giao rồi tạo thông điệp đầu ra. Việc này đưa quy trình làm việc tiến tới hoàn thành nhiệm vụ lớn hơn. Bộ thực thi có thể là tác nhân AI hoặc logic tùy chỉnh.

**Cạnh**

Cạnh được dùng để xác định luồng thông điệp trong quy trình làm việc. Các loại cạnh gồm:

*Cạnh trực tiếp* - Kết nối đơn giản một-một giữa các bộ thực thi:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Cạnh có điều kiện* - Được kích hoạt khi thỏa mãn một điều kiện nhất định. Ví dụ, khi không còn phòng khách sạn, một bộ thực thi có thể đề xuất lựa chọn khác.

*Cạnh switch-case* - Định tuyến thông điệp đến các bộ thực thi khác nhau dựa trên điều kiện đã xác định. Ví dụ: nếu khách hàng đi du lịch có quyền ưu tiên, nhiệm vụ của họ sẽ được xử lý qua một quy trình làm việc khác.

*Cạnh phân nhánh* - Gửi một thông điệp đến nhiều đích.

*Cạnh hợp nhất* - Thu thập nhiều thông điệp từ các bộ thực thi khác nhau rồi gửi đến một đích.

**Sự kiện**

Để tăng khả năng quan sát quy trình làm việc, MAF cung cấp các sự kiện thực thi tích hợp, bao gồm:

- `WorkflowStartedEvent`  - Bắt đầu thực thi quy trình làm việc
- `WorkflowOutputEvent` - Quy trình làm việc tạo đầu ra
- `WorkflowErrorEvent` - Quy trình làm việc gặp lỗi
- `ExecutorInvokeEvent`  - Bộ thực thi bắt đầu xử lý
- `ExecutorCompleteEvent`  - Bộ thực thi hoàn tất xử lý
- `RequestInfoEvent` - Một yêu cầu được phát đi

## Các mẫu MAF nâng cao

Các phần trên trình bày những khái niệm chính của Microsoft Agent Framework. Khi xây dựng tác nhân phức tạp hơn, bạn có thể cân nhắc các mẫu nâng cao sau:

- **Kết hợp middleware**: Kết nối nhiều trình xử lý middleware thành chuỗi (ghi nhật ký, xác thực, giới hạn tốc độ) bằng middleware hàm và middleware trò chuyện để kiểm soát hành vi tác nhân một cách chi tiết.
- **Tạo điểm kiểm tra cho quy trình làm việc**: Dùng sự kiện quy trình làm việc và tuần tự hóa để lưu và tiếp tục các quy trình tác nhân chạy lâu.
- **Lựa chọn công cụ động**: Kết hợp RAG trên phần mô tả công cụ với tính năng đăng ký công cụ của MAF để chỉ hiển thị các công cụ phù hợp với từng truy vấn.
- **Bàn giao giữa nhiều tác nhân**: Dùng cạnh quy trình làm việc và định tuyến có điều kiện để điều phối việc bàn giao giữa các tác nhân chuyên biệt.

## Lưu trữ tác nhân LangChain / và LangGraph trên Microsoft Foundry

Microsoft Agent Framework là **tương thích giữa các framework** — bạn không bị giới hạn ở các tác nhân được viết bằng MAF. Nếu bạn đã xây dựng một tác nhân bằng **LangChain** hoặc **LangGraph**, thì bạn có thể chạy tác nhân đó dưới dạng **tác nhân được lưu trữ trên Microsoft Foundry** để Foundry quản lý môi trường chạy, phiên, khả năng mở rộng, danh tính và các điểm cuối giao thức cho bạn, trong khi logic của tác nhân vẫn nằm trong LangGraph.

Việc này được thực hiện bằng gói `langchain_azure_ai.agents.hosting` , gói này cung cấp một đồ thị LangGraph đã biên dịch qua cùng các giao thức mà tác nhân được lưu trữ trên Foundry sử dụng.

**1. Cài đặt phần bổ sung lưu trữ:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Phần `hosting` bổ sung này cài đặt các thư viện giao thức của Foundry: `azure-ai-agentserver-responses` (tương thích với OpenAI `/responses` điểm cuối) và `azure-ai-agentserver-invocations` (chung `/invocations` điểm cuối).

**2. Chọn giao thức lưu trữ:**

| Giao thức | Lớp máy chủ | Điểm cuối | Sử dụng khi |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Bạn muốn có tính năng trò chuyện tương thích với OpenAI, truyền phát, lịch sử phản hồi và phân luồng hội thoại — lựa chọn mặc định được khuyến nghị cho các tác nhân hội thoại. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Bạn cần cấu trúc JSON tùy chỉnh, điểm cuối kiểu webhook hoặc xử lý không mang tính hội thoại. |

Vì **Responses API là API chính để phát triển tác nhân trên Foundry**, hãy bắt đầu với `ResponsesHostServer` cho hầu hết các tác nhân.

**3. Cấu hình biến môi trường** (`az login` trước để `DefaultAzureCredential` có thể xác thực):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Khi tác nhân sau đó chạy dưới dạng tác nhân được lưu trữ trên Foundry, nền tảng sẽ tự động đưa vào `FOUNDRY_PROJECT_ENDPOINT` tự động.

**4. Đưa tác nhân LangGraph ra ngoài qua giao thức Responses:**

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

- **Hội thoại**: Các ứng dụng khách tiếp tục hội thoại bằng cách truyền `previous_response_id` hoặc một `conversation` ID. Nếu đồ thị của bạn được biên dịch với một trình kiểm tra điểm LangGraph, Foundry liên kết trạng thái hội thoại với điểm kiểm tra (hãy dùng trình kiểm tra điểm bền vững trong môi trường sản xuất; `MemorySaver` phù hợp để thử nghiệm cục bộ).
- **Có sự tham gia của con người**: Nếu đồ thị của bạn sử dụng LangGraph `interrupt()`, `ResponsesHostServer` hiển thị gián đoạn đang chờ dưới dạng một mục `function_call` / `mcp_approval_request` và ứng dụng khách tiếp tục bằng một mục tương ứng `function_call_output` / `mcp_approval_response`.
- **Triển khai lên Foundry**: Ví dụ cục bộ này `ResponsesHostServer` tự nó không phải là mẫu triển khai Foundry. Để triển khai thực tế, hãy làm theo [hướng dẫn bắt đầu nhanh về tác nhân được lưu trữ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)lộ trình LangGraph và sử dụng mẫu/được duy trì [mẫu tác nhân được lưu trữ trên Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Việc triển khai yêu cầu vai trò **Foundry Project Manager** và các điều kiện tiên quyết khác của dự án; hãy xem lại mẫu trước khi cấp phát tài nguyên.

Phiên bản có thể chạy cục bộ của ví dụ này nằm trong [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Để xem hướng dẫn đầy đủ về lưu trữ LangGraph, bao gồm giao thức Invocations, lược đồ yêu cầu tùy chỉnh và cách khắc phục sự cố, hãy xem [Lưu trữ tác nhân LangGraph dưới dạng tác nhân được lưu trữ trên Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Mẫu mã 

Bạn có thể tìm thấy các mẫu mã dành cho Microsoft Agent Framework trong kho lưu trữ này, bên dưới `xx-python-agent-framework` và `xx-dotnet-agent-framework` tệp.

## Bạn còn câu hỏi nào khác về Microsoft Agent Framework không?

Tham gia [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và được giải đáp các câu hỏi về tác nhân AI.
## Bài học trước

[Bộ nhớ cho tác nhân AI](../13-agent-memory/README.md)

## Bài học tiếp theo

[Xây dựng tác nhân điều khiển máy tính (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->