# 使用 MCP 构建智能体间通信系统

> 此示例使用 MCP Python SDK 2.3.0 演示 Streamable HTTP、进度更新、人类询问以及内存事件存储。它不会在进程重启后持久保存客户端会话。此示例不使用服务器发起的采样；当服务器需要模型生成的内容时，请直接连接模型提供程序。

MCP 提供了一种标准方式，供宿主连接工具和数据。本示例侧重于当前 SDK 中 Streamable HTTP、进度通知和询问功能的用法。有关当前 Agent Framework 集成的指导，请参阅 [MCP SDK 2.x 迁移指南](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)。

独立客户端使用 `ClientSession` 直接演示协议级别的进度和询问回调。这与将低级会话注入 Agent Framework MCP 工具是两回事；对于由框架管理的 MCP 工具，请使用迁移指南中所述的高级 `mcp.Client` 生命周期。

## 智能体/工具误解

随着越来越多的开发者开始探索具有智能体行为的工具（运行时间较长、执行过程中可能需要额外输入等），一种常见的误解是，MCP 不适用，主要原因是早期工具原语示例侧重于简单的请求-响应模式。

当宿主和服务器实现相关协议功能时，MCP 工具可以支持长时间运行的智能体行为：

- <strong>流式传输和部分结果</strong>：执行期间的实时进度更新
- <strong>事件重放</strong>：服务器可以为支持的重新连接流程提供事件存储；本示例的存储位于内存中，不具备持久性。
- <strong>持久性</strong>：由持久存储提供支持时，持久资源可以在服务器重启后保留任务状态。
- <strong>多轮交互</strong>：询问功能允许服务器请求人工输入。对于模型生成的内容，请直接调用提供程序，而不是启动新的服务器发起的采样集成。

这些功能可以组合使用，以支持复杂的智能体应用和多智能体应用，并全部部署在 MCP 协议之上。

作为参考，我们将 MCP 服务器上可用的“工具”称为智能体。这意味着需要有一个宿主应用实现 MCP 客户端，与 MCP 服务器建立会话并调用智能体。

## MCP 工具具备“智能体行为”的条件是什么？

在深入实现之前，我们先明确支持长时间运行的智能体所需的基础设施能力。

> 我们将智能体定义为能够长时间自主运行的实体，能够处理复杂任务；此类任务可能需要多次交互，或根据实时反馈进行调整。

### 1. 流式传输和部分结果

传统的请求-响应模式无法胜任长时间运行的任务。智能体需要提供：

- 实时进度更新
- 中间结果

**MCP 支持**：资源更新通知可以实现部分结果的流式传输，但这需要精心设计，以避免与 JSON-RPC 的 1:1 请求/响应模型发生冲突。

| 功能                    | 用例                                                                                                                                                                       | MCP 支持                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| 实时进度更新 | 用户请求代码库迁移任务。智能体流式传输进度：“10% - 正在分析依赖项……25% - 正在转换 TypeScript 文件……50% - 正在更新导入……”          | ✅ 进度通知                                                                  |
| 部分结果            | “生成一本书”任务流式传输部分结果，例如：1) 故事主线大纲，2) 章节列表，3) 每完成一章就发送该章内容。宿主可以在任何阶段检查、取消或重新定向任务。 | ✅ 通知可以“扩展”以包含部分结果，参见 PR 383、776 上的提案 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>图 1：</strong>此图说明了 MCP 智能体如何在长时间运行的任务期间，向宿主应用流式传输实时进度更新和部分结果，使用户能够实时监控执行情况。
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

### 2. 可恢复性

智能体必须能够妥善处理网络中断：

- （客户端）断开连接后重新连接
- 从中断处继续（消息重新投递）

**MCP 支持**：当服务器提供事件存储时，Streamable HTTP 可以重放已存储的事件。本仓库的 `SimpleEventStore` 位于内存中，因此服务器停止时其内容会丢失。此处的 SDK 2.x 客户端示例涵盖活动连接；它们不会持久保存客户端会话 ID，也不会在客户端进程重启后恢复。

| 功能      | 用例                                                                                                                                                   | MCP 支持                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| 事件重放 | 客户端在服务器仍运行时重新连接，并请求某个已存储事件 ID 之后的事件。 | ✅ 配置事件存储后，Streamable HTTP 可以重放事件；此示例使用内存存储。 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>图 2：</strong>此图展示了服务器端的事件重放模式。示例中的内存存储无法在服务器重启后保留，客户端也不会持久保存会话状态。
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

### 3. 持久性

长时间运行的智能体需要持久状态：

- 服务器重启后仍保留结果
- 可以通过带外方式检索状态
- 跨会话跟踪进度

**MCP 支持**：MCP 现在支持工具调用返回资源链接类型。目前，一种可行的模式是设计一个创建资源并立即返回资源链接的工具。该工具可以在后台继续处理任务并更新资源。随后，客户端可以选择轮询该资源的状态以获取部分或完整结果（具体取决于服务器提供哪些资源更新），也可以订阅该资源以接收更新通知。

这里的一个局限是，轮询资源或订阅更新会消耗资源，并可能影响规模化运行。社区中有一项公开提案（包括 #992），正在探讨是否加入 Webhook 或触发器，由服务器调用这些机制来通知客户端/宿主应用发生了更新。

| 功能    | 用例                                                                                                                                        | MCP 支持                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| 持久性 | 数据迁移任务期间服务器崩溃。重启后结果和进度仍然保留，客户端可以检查状态并从持久资源继续处理。 | ✅ 带有持久存储和状态通知的资源链接 |

目前，一种常见模式是设计一个创建资源并立即返回资源链接的工具。该工具可以在后台处理任务，发送用作进度更新或包含部分结果的资源通知，并根据需要更新资源中的内容。

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>图 3：</strong>此图展示了 MCP 智能体如何使用持久资源和状态通知，确保长时间运行的任务在服务器重启后仍然保留，让客户端即使在发生故障后也能检查进度并获取结果。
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

### 4. 多轮交互

智能体通常在执行过程中需要额外输入：

- 人工澄清或批准
- 为复杂决策提供 AI 辅助
- 动态调整参数

**MCP 支持**：询问功能支持人工输入。Agent Framework 迁移指南不再推荐新的服务器发起的采样集成；需要 AI 生成的内容时，请从服务器直接调用模型提供程序。

| 功能                 | 用例                                                                                                                                     | MCP 支持                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| 多轮交互 | 旅行预订智能体在完成预订交易之前，向用户请求确认价格。 | ✅ 用于人工输入的询问功能 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>图 4：</strong>此图描述了 MCP 服务器如何在执行过程中请求人工输入；模型调用仍由应用/提供程序负责。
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

## 在 MCP 上实现长时间运行的智能体 - 代码概览

此示例使用 MCP Python SDK 2.3.0 和 Streamable HTTP。它演示了进度通知和询问功能；服务器还包含一个内存事件存储，用于说明事件重放。交互式客户端不会持久保存会话 ID，也不会在进程重启后恢复。

具体来说，我们实现了一个包含两个主要智能体工具的服务器：

- <strong>旅行智能体</strong> - 模拟旅行预订服务，通过询问功能确认价格
- <strong>研究智能体</strong> - 模拟研究工作流，并报告其不会查询来源或模型

两个工具都会演示进度更新。旅行工具还会通过询问功能请求人工确认。研究工具有意避免服务器发起的采样；生产环境中的服务器应直接调用其模型提供程序。

### 关键实现概念

以下各节将介绍每项功能对应的服务器端智能体实现和客户端宿主处理方式：

#### 流式传输和进度更新 - 实时任务状态

流式传输使智能体能够在长时间运行的任务期间提供实时进度更新，让用户了解任务状态和中间结果。

**服务器实现（智能体发送进度通知）：**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**客户端实现（宿主接收进度更新）：**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### 询问 - 请求用户输入

询问功能使智能体能够在执行过程中请求用户输入。这对于长时间运行的任务中的确认、澄清或批准至关重要。

**服务器实现（智能体请求确认）：**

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

**客户端实现（宿主提供询问回调）：**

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

#### 模型调用

本示例中的研究工具是协议演示，并非 AI 研究员：它会模拟进度，并明确报告没有查询来源或模型。当服务器需要模型生成的内容时，请直接调用其已配置的提供程序。当前的 Agent Framework 迁移指南不再推荐新的服务器发起的 MCP 采样集成。

#### 使用事件存储进行事件重放

服务器将 `EventStore` 传递给 `MCPServer.streamable_http_app`，以便传输层能够重放已存储的事件。`SimpleEventStore` 位于内存中，只在服务器进程的生命周期内有效。此示例中的 SDK 2.x 客户端不会持久保存会话 ID，也不会在客户端进程重启后恢复。

**事件存储实现（服务器保存会话状态）：**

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

宿主应用在保留所需传输状态时，可以重新连接并请求重放。本示例有意不实现客户端状态持久化；生产应用应使用当前 SDK 生命周期和持久化任务存储，而不是照搬旧版令牌文件模式。

### 代码组织

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>图 5：</strong>基于 MCP 的智能体系统架构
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

**关键文件：**

- **`server/server.py`** - MCP 服务器，包含旅行确认、模拟研究、进度更新和可选事件存储
- **`client/client.py`** - 交互式 MCP SDK 2.x 客户端，使用当前的 Streamable HTTP、进度和询问 API
- **`client/long_running_client.py`** - 非交互式进度通知演示
- **`server/event_store.py`** - 内存和 SQLite 事件存储实现

## 扩展为基于 MCP 的多智能体通信

通过增强宿主应用的智能能力和范围，可以将上述实现扩展为多智能体系统：

- <strong>智能任务分解</strong>：宿主分析复杂的用户请求，并将其拆分为由不同专业智能体处理的子任务
- <strong>多服务器协调</strong>：宿主与多个 MCP 服务器保持连接，每个服务器提供不同的智能体能力
- <strong>任务状态管理</strong>：宿主跟踪多个并发智能体任务的进度，并处理依赖关系和执行顺序
- <strong>弹性和重试</strong>：宿主管理故障、实现重试逻辑，并在智能体不可用时重新路由任务
- <strong>结果综合</strong>：宿主将多个智能体的输出整合为连贯的最终结果

宿主从简单客户端演变为智能编排器，在维护相同 MCP 协议基础的同时协调分布式智能体能力。

## 结论

MCP 工具可以公开进度并请求用户输入，而无需接管宿主的模型提供程序职责。明确管理客户端/服务器状态，并在任务必须经受进程重启时使用持久存储。

## 开始使用

准备好构建自己的智能体间系统了吗？请按以下步骤操作：

### 1. 运行演示

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**交互模式下可用的命令：**

- `travel_agent` - 通过询问功能确认价格并预订旅行
- `research_agent` - 模拟研究工作流（不查询来源或模型）
- `list` - 显示所有可用工具
- `help` - 显示详细的命令帮助
- `quit` - 退出客户端

在另一个终端中运行简短的进度演示：

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

服务器停止时，内存事件存储会丢失。本示例不会在进程重启后恢复客户端。

### 2. 探索和扩展

- <strong>探索示例</strong>：查看此 [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- <strong>加入社区</strong>：参与 GitHub 上的 MCP 讨论
- <strong>进行实验</strong>：从简单工具开始，然后添加进度通知、询问功能和多智能体协调

这展示了 MCP 如何在保持基于工具的简洁性的同时，实现智能代理行为。

总体而言，MCP 协议规范正在快速演进；建议读者查看官方文档网站以获取最新更新 - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->