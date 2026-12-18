# Building Agent-to-Agent Communication Systems wit MCP

> Dis example dey use MCP Python SDK 2.3.0 to show Streamable HTTP, progress updates, human elicitation, and in-memory event store. E no dey keep client sessions after process restart. E no dey use server-initiated sampling; connect model provider directly wen server need content wey model generate.

MCP dey provide standard way make hosts connect to tools and data. Dis sample dey focus on current SDK patterns for Streamable HTTP, progress notifications, and elicitation. For current guidance about Agent Framework integration, see di [MCP SDK 2.x migration guide](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Di standalone client dey use `ClientSession` to show protocol-level progress and elicitation callbacks directly. Dis one dey separate from putting low-level session inside Agent Framework MCP tool; for MCP tools wey framework dey manage, use di high-level `mcp.Client` lifecycle wey migration guide describe.

## Di Agent/Tool Misconception

As more developers dey explore tools wey get agent-like behavior (fit run for long time, fit need more input while e dey run, and so on), common misconception na say MCP no fit work mainly because early examples of its tools primitive focus on simple request-response patterns.

MCP tools fit support agent behavior wey dey run long time wen host and server implement di protocol features wey matter:

- **Streaming & Partial Results**: Real-time progress updates while e dey run
- **Event replay**: Server fit provide event store for reconnect flows wey e support; dis sample store dey inside memory and e no dey last permanently.
- **Durability**: Persistent resources fit hold task state across server restarts wen durable storage dey back dem up.
- **Multi-turn**: Elicitation dey let server ask human for input. For content wey model go generate, call provider directly instead of starting new server-initiated sampling integrations.

You fit combine dese features to support complex agentic and multi-agent apps, all of dem deployed on MCP protocol.

For reference, we go call agent a "tool" wey dey available on MCP server. Dis mean say host application dey exist, e implement MCP client wey establish session with MCP server, and e fit call di agent.

## Wetin Make MCP Tool "Agentic"?

Before we enter implementation, make we set out di infrastructure abilities wey long-running agents need.

> We go define agent as entity wey fit work on its own for long periods, and fit handle complex tasks wey fit need plenty interactions or changes based on real-time feedback.

### 1. Streaming & Partial Results

Traditional request-response patterns no dey work for tasks wey dey run long time. Agents need to provide:

- Real-time progress updates
- Results wey dey come out along di way

**MCP Support**: Resource update notifications dey allow streaming of partial results, but e need careful design to avoid clashes with JSON-RPC 1:1 request/response model.

| Feature                    | Use Case                                                                                                                                                                       | MCP Support                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Real-time Progress Updates | User ask for codebase migration task. Agent dey stream progress: "10% - Dey analyze dependencies... 25% - Dey convert TypeScript files... 50% - Dey update imports..."          | ✅ Progress notifications                                                                  |
| Partial Results            | "Generate a book" task dey stream partial results, for example, 1) Story arc outline, 2) Chapter list, 3) Each chapter as dem complete am. Host fit inspect, cancel, or redirect am for any stage. | ✅ Notifications fit dey "extended" make dem include partial results; see proposals on PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 1:</strong> Dis diagram dey show how MCP agent dey stream real-time progress updates and partial results to host application while task dey run for long time, so user fit monitor execution as e dey happen.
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

### 2. Resumability

Agents need to handle network interruptions well:

- Reconnect after (client) disconnect
- Continue from where dem stop (message redelivery)

**MCP Support**: Streamable HTTP fit replay stored events wen server provide event store. Dis repository `SimpleEventStore` dey inside memory, so wetin e contain go lost wen server stop. SDK 2.x client examples here cover active connections; dem no dey keep client session IDs or resume client process after restart.

| Feature      | Use Case                                                                                                                                                   | MCP Support                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Event replay | Client reconnect while server still dey run and request events wey come after stored event ID. | ✅ Streamable HTTP fit replay events wen dem configure event store; dis sample dey use in-memory storage. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 2:</strong> Dis diagram dey show server-side event replay pattern. Di in-memory store for dis sample no go survive server restart, and its client no dey keep session state.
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

### 3. Durability

Agents wey dey run long time need persistent state:

- Results still dey after server restart
- Dem fit retrieve status separately
- Track progress across sessions

**MCP Support**: MCP don now support Resource link return type for tool calls. One possible pattern now na to design tool wey dey create resource and return resource link immediately. Di tool fit continue to handle di task for background and update di resource. Di client fit choose to poll di state of dis resource to get partial or full results (based on di resource updates wey server dey provide) or subscribe to di resource to get update notifications.

One limitation here be say polling resources or subscribing for updates fit use resources, and dis fit affect performance as e scale. One open community proposal dey (wey include #992) wey dey explore whether dem fit include webhooks or triggers wey server fit call to notify client/host application about updates.

| Feature    | Use Case                                                                                                                                        | MCP Support                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Durability | Server crash while data migration task dey run. Results and progress still dey after restart, and client fit check status and continue from persistent resource. | ✅ Resource links wit persistent storage and status notifications |

One common pattern now na to design tool wey dey create resource and return resource link immediately. Di tool fit handle di task for background, send resource notifications wey serve as progress updates or include partial results, and update di content for resource as e need.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 3:</strong> Dis diagram dey show how MCP agents dey use persistent resources and status notifications to make sure say tasks wey dey run long time still dey after server restarts, so clients fit check progress and collect results even after failures.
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

### 4. Multi-Turn Interactions

Agents often need more input while dem dey run:

- Human clarification or approval
- AI help for complex decisions
- Change parameters as things dey happen

**MCP Support**: Elicitation dey support human input. Agent Framework migration guide dey deprecate new server-initiated sampling integrations; call model provider directly from server wen AI-generated content dey needed.

| Feature                 | Use Case                                                                                                                                     | MCP Support                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Multi-Turn Interactions | Travel booking agent dey ask user to confirm price before e complete booking transaction. | ✅ Elicitation for human input |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 4:</strong> Dis diagram dey show how MCP server fit ask human for input while e dey run; responsibility for model calls dey with di application/provider.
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

## How to Implement Long-Running Agents on MCP - Code Overview

Dis sample dey use MCP Python SDK 2.3.0 wit Streamable HTTP. E dey show progress notifications and elicitation; server get in-memory event store too to show event replay. Di interactive client no dey keep session IDs or resume after process restart.

Specifically, we dey build server wit two main agent tools:

- **Travel Agent** - E dey simulate travel booking service wit price confirmation through elicitation
- **Research Agent** - E dey simulate research workflow and report say e no dey query sources or model

Both tools dey show progress updates. Di travel tool dey also request human confirmation through elicitation. Di research tool dey avoid server-initiated sampling on purpose; production servers suppose call their model provider directly.

### Main Implementation Concepts

Di sections wey follow dey show server-side agent implementation and client-side host handling for each ability:

#### Streaming & Progress Updates - Real-Time Task Status

Streaming dey allow agents to provide real-time progress updates while long-running tasks dey happen, so users go know task status and results wey dey come out along di way.

**Server Implementation (agent dey send progress notifications):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Client Implementation (host dey receive progress updates):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Elicitation - Requesting User Input

Elicitation dey allow agents to ask users for input while dem dey run. Dis one important for confirmations, clarifications, or approvals during long-running tasks.

**Server Implementation (agent dey request confirmation):**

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

**Client Implementation (host dey provide elicitation callback):**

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

#### Model calls

Di research tool for dis sample na protocol demo, e no be AI researcher: e dey simulate progress and clearly report say e no query sources or model. Wen server need content wey model generate, call di provider wey e configure directly. Current Agent Framework migration guide dey deprecate new server-initiated MCP sampling integrations.

#### Event replay wit event store

Di server dey pass an `EventStore` to `MCPServer.streamable_http_app` so transport fit replay stored events. `SimpleEventStore` dey inside memory and e dey last only as long as server process dey run. SDK 2.x clients for dis sample no dey keep session IDs or resume after client process restart.

**Event Store Implementation (server dey hold session state):**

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

Host application fit reconnect and request replay wen e keep di transport state wey e need. Dis sample no dey implement client-side state persistence on purpose; production apps suppose use current SDK lifecycle and durable task store instead of copying old token-file pattern.

### Code Organization

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figure 5:</strong> Architecture of MCP-based agent system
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

**Main Files:**

- **`server/server.py`** - MCP server wit travel confirmation, simulated research, progress updates, and optional event storage
- **`client/client.py`** - Interactive MCP SDK 2.x client wit current Streamable HTTP, progress, and elicitation APIs
- **`client/long_running_client.py`** - Non-interactive progress-notification demo
- **`server/event_store.py`** - In-memory and SQLite event-store implementations

## How to Extend am to Multi-Agent Communication on MCP

You fit extend di implementation above to multi-agent systems by making host application's intelligence and scope bigger:

- **Intelligent Task Decomposition**: Host dey analyze complex user requests and break dem into subtasks for different specialized agents
- **Multi-Server Coordination**: Host dey maintain connections to plenty MCP servers, each one dey expose different agent abilities
- **Task State Management**: Host dey track progress across plenty agent tasks wey dey happen at di same time, and handle dependencies and sequence
- **Resilience & Retries**: Host dey manage failures, set up retry logic, and send tasks to another place wen agents no dey available
- **Result Synthesis**: Host dey combine results from plenty agents into final results wey make sense together

Host dey change from simple client to intelligent orchestrator, coordinating agent abilities wey dey distributed while e still dey use di same MCP protocol foundation.

## Conclusion

MCP tools fit show progress and ask user for input without taking over host's responsibility for model provider. Make client/server state clear, and use durable storage wen task suppose survive process restarts.

## How to Start

You ready to build your own agent2agent system? Follow dese steps:

### 1. Run di Demo

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Commands wey dey available for interactive mode:**

- `travel_agent` - Book travel wit price confirmation through elicitation
- `research_agent` - Simulate research workflow (no sources or model dey queried)
- `list` - Show all tools wey dey available
- `help` - Show detailed command help
- `quit` - Exit di client

Run short progress demo for another terminal wit:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Di in-memory event store dey lost wen server stop. Dis sample no dey resume client after process restart.

### 2. Explore and Extend

- **Explore di examples**: Check out dis [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Join di community**: Take part for MCP discussions on GitHub
- **Experiment**: Start wit simple tool and add progress notifications, elicitation, and multi-agent coordination

Dis dey show how MCP dey make intelligent agent behavior possible while e still keep di simplicity of using tools.

Overall, di MCP protocol spec dey change fast; dem dey encourage readers to check di official documentation website for di latest updates - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->