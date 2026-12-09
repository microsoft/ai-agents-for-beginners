# Xây dựng hệ thống giao tiếp tác tử-với-tác tử bằng MCP

> Ví dụ này sử dụng MCP Python SDK 2.3.0 để minh họa Streamable HTTP, cập nhật tiến độ, yêu cầu người dùng cung cấp thông tin và kho sự kiện trong bộ nhớ. Ví dụ không lưu các phiên máy khách qua những lần khởi động lại tiến trình. Không sử dụng lấy mẫu do máy chủ khởi tạo; hãy kết nối trực tiếp với nhà cung cấp mô hình khi máy chủ cần nội dung do mô hình tạo ra.

MCP cung cấp một phương thức tiêu chuẩn để các máy chủ kết nối với công cụ và dữ liệu. Ví dụ này tập trung vào các mẫu SDK hiện tại cho Streamable HTTP, thông báo tiến độ và yêu cầu người dùng cung cấp thông tin. Để xem hướng dẫn tích hợp Agent Framework hiện tại, hãy tham khảo [hướng dẫn di chuyển MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Máy khách độc lập sử dụng `ClientSession` để minh họa trực tiếp các lệnh gọi lại tiến độ và yêu cầu người dùng cung cấp thông tin ở cấp giao thức. Cách này khác với việc đưa một phiên cấp thấp vào công cụ MCP của Agent Framework; đối với các công cụ MCP do framework quản lý, hãy sử dụng vòng đời cấp cao `mcp.Client` được mô tả trong hướng dẫn di chuyển.

## Quan niệm sai lầm về tác tử/công cụ

Khi ngày càng nhiều nhà phát triển tìm hiểu các công cụ có hành vi kiểu tác tử (chạy trong thời gian dài, có thể cần thêm thông tin đầu vào giữa chừng khi thực thi, v.v.), một quan niệm sai lầm phổ biến là MCP không phù hợp, chủ yếu vì các ví dụ ban đầu về thành phần nguyên thủy công cụ của MCP tập trung vào các mẫu yêu cầu-phản hồi đơn giản.

Công cụ MCP có thể hỗ trợ hành vi tác tử chạy lâu khi máy chủ và máy khách triển khai các tính năng giao thức liên quan:

- **Luồng dữ liệu và kết quả từng phần**: Cập nhật tiến độ theo thời gian thực trong quá trình thực thi
- **Phát lại sự kiện**: Máy chủ có thể cung cấp một kho sự kiện cho các luồng kết nối lại được hỗ trợ; kho trong ví dụ này nằm trong bộ nhớ và không bền vững.
- **Tính bền vững**: Tài nguyên bền vững có thể lưu giữ trạng thái tác vụ qua các lần khởi động lại máy chủ khi được hỗ trợ bởi bộ nhớ lưu trữ bền vững.
- **Nhiều lượt**: Tính năng yêu cầu người dùng cung cấp thông tin cho phép máy chủ yêu cầu con người nhập dữ liệu. Đối với nội dung do mô hình tạo ra, hãy gọi trực tiếp nhà cung cấp thay vì bắt đầu tích hợp lấy mẫu do máy chủ khởi tạo.

Có thể kết hợp những tính năng này để hỗ trợ các ứng dụng tác tử phức tạp và đa tác tử, tất cả đều được triển khai trên giao thức MCP.

Để tiện tham khảo, chúng ta sẽ gọi một tác tử là một "công cụ" có sẵn trên máy chủ MCP. Điều này hàm ý sự tồn tại của một ứng dụng máy chủ triển khai máy khách MCP, thiết lập phiên với máy chủ MCP và có thể gọi tác tử.

## Điều gì khiến một công cụ MCP có tính "tác tử"?

Trước khi đi sâu vào cách triển khai, hãy xác định những khả năng hạ tầng cần thiết để hỗ trợ các tác tử chạy lâu.

> Chúng ta sẽ định nghĩa tác tử là một thực thể có thể hoạt động tự chủ trong thời gian dài, có khả năng xử lý các tác vụ phức tạp vốn có thể cần nhiều lượt tương tác hoặc điều chỉnh dựa trên phản hồi theo thời gian thực.

### 1. Luồng dữ liệu và kết quả từng phần

Các mẫu yêu cầu-phản hồi truyền thống không phù hợp với tác vụ chạy lâu. Tác tử cần cung cấp:

- Cập nhật tiến độ theo thời gian thực
- Kết quả trung gian

**Hỗ trợ của MCP**: Thông báo cập nhật tài nguyên cho phép truyền luồng kết quả từng phần, tuy nhiên cần thiết kế cẩn thận để tránh xung đột với mô hình yêu cầu/phản hồi 1:1 của JSON-RPC.

| Tính năng                    | Trường hợp sử dụng                                                                                                                                                              | Hỗ trợ của MCP                                                                               |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Cập nhật tiến độ theo thời gian thực | Người dùng yêu cầu tác vụ di chuyển cơ sở mã. Tác tử truyền luồng tiến độ: "10% - Đang phân tích các phần phụ thuộc... 25% - Đang chuyển đổi các tệp TypeScript... 50% - Đang cập nhật các lệnh nhập..."          | ✅ Thông báo tiến độ                                                                  |
| Kết quả từng phần            | Tác vụ "Tạo một cuốn sách" truyền luồng kết quả từng phần, ví dụ: 1) Dàn ý cốt truyện, 2) Danh sách chương, 3) Từng chương sau khi hoàn thành. Máy chủ có thể kiểm tra, hủy hoặc định hướng lại ở bất kỳ giai đoạn nào. | ✅ Có thể "mở rộng" thông báo để bao gồm kết quả từng phần; xem các đề xuất trong PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Hình 1:</strong> Sơ đồ này minh họa cách một tác tử MCP truyền luồng cập nhật tiến độ theo thời gian thực và kết quả từng phần đến ứng dụng máy chủ trong khi thực hiện tác vụ chạy lâu, giúp người dùng theo dõi quá trình thực thi theo thời gian thực.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Start long task
    Host->>Server: Call agent_tool()

    loop Progress Updates
        Server-->>Host: Progress + partial results
        Host-->>User: Stream updates
    end

    Server-->>Host: ✅ Final result
    Host-->>User: Complete
```

### 2. Khả năng tiếp tục

Tác tử phải xử lý ổn thỏa các gián đoạn mạng:

- Kết nối lại sau khi máy khách ngắt kết nối
- Tiếp tục từ nơi đã dừng lại (gửi lại thông điệp)

**Hỗ trợ của MCP**: Streamable HTTP có thể phát lại các sự kiện đã lưu khi máy chủ cung cấp kho sự kiện. `SimpleEventStore` của kho mã này nằm trong bộ nhớ, vì vậy nội dung sẽ mất khi máy chủ dừng. Các ví dụ máy khách SDK 2.x ở đây bao quát các kết nối đang hoạt động; chúng không lưu mã định danh phiên máy khách hoặc tiếp tục tiến trình máy khách sau khi khởi động lại.

| Tính năng      | Trường hợp sử dụng                                                                                                                                                   | Hỗ trợ của MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Phát lại sự kiện | Máy khách kết nối lại trong khi máy chủ vẫn đang chạy và yêu cầu các sự kiện sau mã định danh sự kiện đã lưu. | ✅ Streamable HTTP có thể phát lại sự kiện khi đã cấu hình kho sự kiện; ví dụ này dùng bộ nhớ trong. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Hình 2:</strong> Sơ đồ này cho thấy mẫu phát lại sự kiện phía máy chủ. Kho lưu trữ trong bộ nhớ của ví dụ không tồn tại sau khi máy chủ khởi động lại, và máy khách không lưu trạng thái phiên.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant Store as Event Store

    User->>Host: Start task
    Host->>Server: Call tool [session: abc123]
    Server->>Store: Save events

    Note over Host,Server: 💥 Connection lost

    Host->>Server: Reconnect [session: abc123]
    Store-->>Server: Replay events
    Server-->>Host: Catch up + continue
    Host-->>User: ✅ Complete
```

### 3. Tính bền vững

Tác tử chạy lâu cần trạng thái bền vững:

- Kết quả vẫn còn sau khi máy chủ khởi động lại
- Có thể truy xuất trạng thái từ bên ngoài
- Theo dõi tiến độ qua các phiên

**Hỗ trợ của MCP**: MCP hiện hỗ trợ kiểu trả về Resource link cho các lệnh gọi công cụ. Hiện nay, một mẫu khả thi là thiết kế công cụ tạo tài nguyên rồi lập tức trả về liên kết tài nguyên. Công cụ có thể tiếp tục xử lý tác vụ trong nền và cập nhật tài nguyên. Khi đó, máy khách có thể chọn thăm dò trạng thái của tài nguyên này để nhận kết quả từng phần hoặc toàn bộ (tùy thuộc vào các bản cập nhật tài nguyên mà máy chủ cung cấp), hoặc đăng ký nhận thông báo cập nhật tài nguyên.

Một hạn chế ở đây là việc thăm dò tài nguyên hoặc đăng ký nhận cập nhật có thể tiêu tốn tài nguyên, gây ảnh hưởng khi mở rộng quy mô. Có một đề xuất cộng đồng đang được thảo luận (bao gồm #992), xem xét khả năng bổ sung webhook hoặc trình kích hoạt để máy chủ có thể gọi và thông báo cho ứng dụng máy khách/máy chủ về các cập nhật.

| Tính năng    | Trường hợp sử dụng                                                                                                                                        | Hỗ trợ của MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Tính bền vững | Máy chủ gặp sự cố trong lúc di chuyển dữ liệu. Kết quả và tiến độ vẫn được giữ lại sau khi khởi động lại; máy khách có thể kiểm tra trạng thái và tiếp tục từ tài nguyên bền vững. | ✅ Liên kết tài nguyên với bộ nhớ lưu trữ bền vững và thông báo trạng thái |

Hiện nay, một mẫu phổ biến là thiết kế công cụ tạo tài nguyên rồi lập tức trả về liên kết tài nguyên. Công cụ có thể xử lý tác vụ trong nền, gửi thông báo tài nguyên dùng làm cập nhật tiến độ hoặc chứa kết quả từng phần, rồi cập nhật nội dung trong tài nguyên khi cần.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Hình 3:</strong> Sơ đồ này minh họa cách các tác tử MCP sử dụng tài nguyên bền vững và thông báo trạng thái để đảm bảo các tác vụ chạy lâu vẫn tồn tại sau khi máy chủ khởi động lại, cho phép máy khách kiểm tra tiến độ và truy xuất kết quả ngay cả sau sự cố.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant DB as Persistent Storage

    User->>Host: Start task
    Host->>Server: Call tool
    Server->>DB: Create resource + updates
    Server-->>Host: 🔗 Resource link

    Note over Server: 💥 Server restart

    User->>Host: Check status
    Host->>Server: Get resource
    Server->>DB: Load state
    Server-->>Host: Current progress
    Server->>DB: Complete + notify
    Host-->>User: ✅ Complete
```

### 4. Tương tác nhiều lượt

Tác tử thường cần thêm thông tin đầu vào giữa chừng khi thực thi:

- Yêu cầu con người làm rõ hoặc phê duyệt
- Hỗ trợ AI cho các quyết định phức tạp
- Điều chỉnh tham số linh hoạt

**Hỗ trợ của MCP**: Tính năng yêu cầu người dùng cung cấp thông tin hỗ trợ việc nhập dữ liệu từ con người. Hướng dẫn di chuyển Agent Framework không còn khuyến nghị các tích hợp lấy mẫu do máy chủ khởi tạo mới; hãy gọi trực tiếp nhà cung cấp mô hình từ máy chủ khi cần nội dung do AI tạo ra.

| Tính năng                 | Trường hợp sử dụng                                                                                                                                     | Hỗ trợ của MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Tương tác nhiều lượt | Tác tử đặt vé du lịch yêu cầu người dùng xác nhận giá trước khi hoàn tất giao dịch đặt vé. | ✅ Tính năng yêu cầu người dùng cung cấp thông tin |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Hình 4:</strong> Sơ đồ này mô tả cách máy chủ MCP có thể yêu cầu người dùng nhập thông tin giữa chừng khi thực thi; các lệnh gọi mô hình vẫn thuộc trách nhiệm của ứng dụng/nhà cung cấp.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Book flight
    Host->>Server: Call travel_agent

    Server->>Host: Elicitation: "Confirm $500?"
    Note over Host: Elicitation callback (if available)
    Host->>User: 💰 Confirm price?
    User->>Host: "Yes"
    Host->>Server: Confirmed

    Server->>Host: ✅ Flight booked
```

## Triển khai tác tử chạy lâu trên MCP - Tổng quan mã

Ví dụ này sử dụng MCP Python SDK 2.3.0 với Streamable HTTP. Ví dụ minh họa thông báo tiến độ và yêu cầu người dùng cung cấp thông tin; máy chủ cũng có kho sự kiện trong bộ nhớ để minh họa việc phát lại sự kiện. Máy khách tương tác không lưu mã định danh phiên hoặc tiếp tục sau khi tiến trình khởi động lại.

Cụ thể, chúng ta triển khai một máy chủ với hai công cụ tác tử chính:

- **Tác tử Du lịch** - Mô phỏng dịch vụ đặt vé du lịch với xác nhận giá thông qua tính năng yêu cầu người dùng cung cấp thông tin
- **Tác tử Nghiên cứu** - Mô phỏng quy trình nghiên cứu và thông báo rằng nó không truy vấn nguồn hoặc mô hình nào

Cả hai công cụ đều minh họa cập nhật tiến độ. Công cụ du lịch cũng yêu cầu người dùng xác nhận thông qua tính năng yêu cầu người dùng cung cấp thông tin. Công cụ nghiên cứu chủ động không sử dụng lấy mẫu do máy chủ khởi tạo; máy chủ dùng trong môi trường sản xuất nên gọi trực tiếp nhà cung cấp mô hình của mình.

### Các khái niệm triển khai chính

Các phần sau trình bày cách triển khai tác tử phía máy chủ và cách xử lý phía máy khách/máy chủ cho từng khả năng:

#### Luồng dữ liệu và cập nhật tiến độ - Trạng thái tác vụ theo thời gian thực

Luồng dữ liệu cho phép tác tử cung cấp cập nhật tiến độ theo thời gian thực trong khi thực hiện các tác vụ chạy lâu, giúp người dùng nắm được trạng thái tác vụ và kết quả trung gian.

**Triển khai phía máy chủ (tác tử gửi thông báo tiến độ):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Triển khai phía máy khách (máy chủ nhận cập nhật tiến độ):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Yêu cầu người dùng cung cấp thông tin - Yêu cầu dữ liệu đầu vào từ người dùng

Tính năng yêu cầu người dùng cung cấp thông tin cho phép tác tử yêu cầu người dùng nhập dữ liệu giữa chừng khi thực thi. Đây là điều thiết yếu để xác nhận, làm rõ hoặc phê duyệt trong các tác vụ chạy lâu.

**Triển khai phía máy chủ (tác tử yêu cầu xác nhận):**

```python
# From server/server.py - Travel agent requesting price confirmation
elicit_result = await ctx.elicit(
    message=f"Please confirm the estimated price of $1200 for your trip to {destination}",
    schema=PriceConfirmationSchema,
)

if elicit_result.action == "accept":
    # Continue with booking
    logger.info("User confirmed price: %s", elicit_result.data)
elif elicit_result.action == "decline":
    # Cancel the booking
    booking_cancelled = True
```

**Triển khai phía máy khách (máy chủ cung cấp lệnh gọi lại yêu cầu người dùng nhập thông tin):**

```python
# From client/client.py - Client handling elicitation requests
async def elicitation_callback(context, params):
    console.print(f"💬 Server is asking for confirmation:")
    console.print(f"   {params.message}")

    response = console.input("Do you accept? (y/n): ").strip().lower()

    if response in ['y', 'yes']:
        return types.ElicitResult(
            action="accept",
            content={"confirm": True, "notes": "Confirmed by user"}
        )
    else:
        return types.ElicitResult(action="decline")

# Register the callback when creating the session
async with ClientSession(
    read_stream, write_stream,
    elicitation_callback=elicitation_callback
) as session:
```

#### Lệnh gọi mô hình

Công cụ nghiên cứu trong ví dụ này là bản minh họa giao thức, không phải nhà nghiên cứu AI: công cụ mô phỏng tiến độ và thông báo rõ rằng nó không truy vấn nguồn hay mô hình nào. Khi máy chủ cần nội dung do mô hình tạo ra, hãy gọi trực tiếp nhà cung cấp đã cấu hình. Hướng dẫn di chuyển Agent Framework hiện tại không còn khuyến nghị các tích hợp lấy mẫu MCP do máy chủ khởi tạo mới.

#### Phát lại sự kiện bằng kho sự kiện

Máy chủ truyền `EventStore` cho `MCPServer.streamable_http_app` để tầng truyền tải có thể phát lại các sự kiện đã lưu. `SimpleEventStore` nằm trong bộ nhớ và chỉ tồn tại trong vòng đời tiến trình máy chủ. Các máy khách SDK 2.x trong ví dụ này không lưu mã định danh phiên hoặc tiếp tục sau khi tiến trình máy khách khởi động lại.

**Triển khai kho sự kiện (máy chủ lưu trạng thái phiên):**

```python
# From server/event_store.py - Simple in-memory event store
class SimpleEventStore(EventStore):
    def __init__(self):
        self._events: list[tuple[StreamId, EventId, JSONRPCMessage]] = []
        self._event_id_counter = 0

    async def store_event(self, stream_id: StreamId, message: JSONRPCMessage) -> EventId:
        """Store an event and return its ID."""
        self._event_id_counter += 1
        event_id = str(self._event_id_counter)
        self._events.append((stream_id, event_id, message))
        return event_id

    async def replay_events_after(self, last_event_id: EventId, send_callback: EventCallback) -> StreamId | None:
        """Replay events after the specified ID for resumption."""
        start_index = None
        stream_id = None
        for index, (event_stream_id, event_id, _) in enumerate(self._events):
            if event_id == last_event_id:
                start_index = index + 1
                stream_id = event_stream_id
                break

        if start_index is None:
            return None

        # Replay only later events from the session's original stream.
        for event_stream_id, event_id, message in self._events[start_index:]:
            if event_stream_id != stream_id:
                continue
            await send_callback(EventMessage(message, event_id))

        return stream_id

# From server/server.py - Passing the event store to MCPServer
def create_server_app(event_store: EventStore | None = None) -> Starlette:
    server = ResumableServer()
    return server.streamable_http_app(
        event_store=event_store,
        json_response=False,
        transport_security=security_settings,
    )

# Usage: Initialize with event store
event_store = SimpleEventStore()
app = create_server_app(event_store)
```

Ứng dụng máy chủ có thể kết nối lại và yêu cầu phát lại khi lưu giữ trạng thái truyền tải cần thiết. Ví dụ này chủ ý không triển khai việc lưu trạng thái phía máy khách; các ứng dụng dùng trong môi trường sản xuất nên sử dụng vòng đời SDK hiện tại và kho tác vụ bền vững thay vì sao chép mẫu tệp token cũ.

### Tổ chức mã

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Hình 5:</strong> Kiến trúc hệ thống tác tử dựa trên MCP
</div>

```mermaid
graph LR
    User([User]) -->|"Task"| Host["Host<br/>(MCP Client)"]
    Host -->|list tools| Server[MCP Server]
    Server -->|Exposes| AgentsTools[Agents as Tools]
    AgentsTools -->|Task| AgentA[Travel Agent]
    AgentsTools -->|Task| AgentB[Research Agent]

    Host -->|Monitors| StateUpdates[Progress & State Updates]
    Server -->|Publishes| StateUpdates

    class User user;
    class AgentA,AgentB agent;
    class Host,Server,StateUpdates core;
```

**Các tệp chính:**

- **`server/server.py`** - Máy chủ MCP với xác nhận du lịch, mô phỏng nghiên cứu, cập nhật tiến độ và lưu trữ sự kiện tùy chọn
- **`client/client.py`** - Máy khách MCP SDK 2.x tương tác với các API Streamable HTTP, tiến độ và yêu cầu người dùng cung cấp thông tin hiện tại
- **`client/long_running_client.py`** - Bản minh họa thông báo tiến độ không tương tác
- **`server/event_store.py`** - Các cách triển khai kho sự kiện trong bộ nhớ và SQLite

## Mở rộng sang giao tiếp đa tác tử trên MCP

Có thể mở rộng cách triển khai trên thành các hệ thống đa tác tử bằng cách nâng cao năng lực và phạm vi của ứng dụng máy chủ:

- **Phân rã tác vụ thông minh**: Máy chủ phân tích các yêu cầu phức tạp của người dùng và chia chúng thành các tác vụ con cho những tác tử chuyên biệt khác nhau
- **Điều phối nhiều máy chủ**: Máy chủ duy trì kết nối đến nhiều máy chủ MCP, mỗi máy chủ cung cấp các năng lực tác tử khác nhau
- **Quản lý trạng thái tác vụ**: Máy chủ theo dõi tiến độ của nhiều tác vụ tác tử đồng thời, xử lý các phần phụ thuộc và sắp xếp thứ tự
- **Khả năng phục hồi và thử lại**: Máy chủ quản lý lỗi, triển khai logic thử lại và chuyển hướng tác vụ khi tác tử không khả dụng
- **Tổng hợp kết quả**: Máy chủ kết hợp đầu ra từ nhiều tác tử thành kết quả cuối cùng mạch lạc

Máy chủ phát triển từ một máy khách đơn giản thành một bộ điều phối thông minh, phối hợp các năng lực tác tử phân tán trong khi vẫn duy trì nền tảng giao thức MCP như cũ.

## Kết luận

Công cụ MCP có thể cung cấp tiến độ và yêu cầu người dùng nhập thông tin mà không đảm nhận trách nhiệm của máy chủ về nhà cung cấp mô hình. Hãy xác định rõ trạng thái máy khách/máy chủ và sử dụng bộ nhớ lưu trữ bền vững khi tác vụ cần tồn tại qua các lần khởi động lại tiến trình.

## Bắt đầu

Sẵn sàng xây dựng hệ thống agent2agent của riêng bạn? Hãy làm theo các bước sau:

### 1. Chạy bản minh họa

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Các lệnh có sẵn trong chế độ tương tác:**

- `travel_agent` - Đặt vé du lịch với xác nhận giá thông qua tính năng yêu cầu người dùng cung cấp thông tin
- `research_agent` - Mô phỏng quy trình nghiên cứu (không truy vấn nguồn hoặc mô hình nào)
- `list` - Hiển thị tất cả công cụ hiện có
- `help` - Hiển thị trợ giúp chi tiết về lệnh
- `quit` - Thoát khỏi máy khách

Chạy bản minh họa tiến độ ngắn trong một cửa sổ dòng lệnh khác bằng lệnh:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Kho sự kiện trong bộ nhớ sẽ mất khi máy chủ dừng. Ví dụ này không tiếp tục máy khách sau khi tiến trình khởi động lại.

### 2. Khám phá và mở rộng

- **Khám phá các ví dụ**: Xem [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents) này
- **Tham gia cộng đồng**: Tham gia thảo luận về MCP trên GitHub
- **Thử nghiệm**: Bắt đầu với một công cụ đơn giản rồi thêm thông báo tiến độ, yêu cầu người dùng cung cấp thông tin và điều phối đa tác tử

Điều này cho thấy MCP cho phép các tác nhân hoạt động thông minh trong khi vẫn giữ được sự đơn giản dựa trên công cụ.

Nhìn chung, đặc tả giao thức MCP đang phát triển nhanh chóng; người đọc được khuyến khích xem lại trang web tài liệu chính thức để cập nhật những thông tin mới nhất - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->