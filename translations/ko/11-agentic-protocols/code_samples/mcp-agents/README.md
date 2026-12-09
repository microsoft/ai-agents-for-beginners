# MCP로 에이전트 간 통신 시스템 구축하기

> 이 예제에서는 MCP Python SDK 2.3.0을 사용해 Streamable HTTP, 진행률 업데이트, 사용자 입력 요청, 메모리 내 이벤트 저장소를 보여 줍니다. 프로세스가 재시작되어도 클라이언트 세션을 유지하지는 않습니다. 서버에서 시작하는 샘플링은 사용하지 않습니다. 서버에서 모델이 생성한 콘텐츠가 필요한 경우 모델 제공자에 직접 연결하세요.

MCP는 호스트가 도구 및 데이터에 연결하는 표준 방식을 제공합니다. 이 샘플은 Streamable HTTP, 진행률 알림, 사용자 입력 요청에 대한 현재 SDK 패턴에 중점을 둡니다. 최신 Agent Framework 통합 지침은 [MCP SDK 2.x 마이그레이션 가이드](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)를 참조하세요.

독립 실행형 클라이언트는 `ClientSession`을 사용하여 프로토콜 수준의 진행률 및 사용자 입력 요청 콜백을 직접 보여 줍니다. 이는 저수준 세션을 Agent Framework MCP 도구에 주입하는 것과 별개입니다. 프레임워크가 관리하는 MCP 도구의 경우 마이그레이션 가이드에 설명된 고수준 `mcp.Client` 수명 주기를 사용하세요.

## 에이전트/도구에 대한 오해

에이전트형 동작을 하는 도구(장시간 실행되거나 실행 중 추가 입력이 필요할 수 있는 도구 등)를 살펴보는 개발자가 늘면서, 초기 도구 기본 요소 예제가 단순한 요청-응답 패턴에 초점을 맞췄다는 이유로 MCP가 적합하지 않다는 오해가 흔히 생깁니다.

호스트와 서버가 관련 프로토콜 기능을 구현하면 MCP 도구도 장시간 실행되는 에이전트 동작을 지원할 수 있습니다.

- **스트리밍 및 부분 결과**: 실행 중 실시간 진행률 업데이트
- **이벤트 재생**: 서버는 지원되는 재연결 흐름을 위해 이벤트 저장소를 제공할 수 있습니다. 이 샘플의 저장소는 메모리 내 저장소이며 영구적이지 않습니다.
- <strong>내구성</strong>: 영구 저장소를 기반으로 하면 영구 리소스가 서버 재시작 후에도 작업 상태를 유지할 수 있습니다.
- **다중 턴**: 사용자 입력 요청 기능을 통해 서버가 사람의 입력을 요청할 수 있습니다. 모델이 생성한 콘텐츠가 필요한 경우 서버에서 새로 서버가 시작하는 샘플링 통합을 구축하는 대신 제공자를 직접 호출하세요.

이러한 기능을 결합하면 MCP 프로토콜을 기반으로 배포되는 복잡한 에이전트형 및 다중 에이전트 애플리케이션을 구현할 수 있습니다.

참고로, 여기서는 MCP 서버에서 사용할 수 있는 "도구"를 에이전트라고 부릅니다. 이는 MCP 클라이언트를 구현하여 MCP 서버와 세션을 설정하고 에이전트를 호출할 수 있는 호스트 애플리케이션이 있음을 의미합니다.

## MCP 도구를 "에이전트형"으로 만드는 요소는 무엇인가요?

구현에 들어가기 전에, 장시간 실행되는 에이전트를 지원하는 데 필요한 인프라 기능을 살펴보겠습니다.

> 여기서 에이전트란 장시간 자율적으로 작동하고, 실시간 피드백을 바탕으로 여러 차례 상호작용하거나 조정해야 할 수 있는 복잡한 작업을 처리할 수 있는 엔터티로 정의합니다.

### 1. 스트리밍 및 부분 결과

기존 요청-응답 패턴은 장시간 실행되는 작업에 적합하지 않습니다. 에이전트는 다음을 제공해야 합니다.

- 실시간 진행률 업데이트
- 중간 결과

**MCP 지원**: 리소스 업데이트 알림을 통해 부분 결과를 스트리밍할 수 있지만, JSON-RPC의 1:1 요청/응답 모델과 충돌하지 않도록 신중하게 설계해야 합니다.

| 기능                       | 사용 사례                                                                                                                                                                       | MCP 지원                                                                                   |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| 실시간 진행률 업데이트       | 사용자가 코드베이스 마이그레이션 작업을 요청합니다. 에이전트는 진행률을 스트리밍합니다. "10% - 종속성 분석 중... 25% - TypeScript 파일 변환 중... 50% - 가져오기 구문 업데이트 중..." | ✅ 진행률 알림                                                                             |
| 부분 결과                   | "책 생성" 작업에서 부분 결과를 스트리밍합니다. 예: 1) 이야기 구성 개요, 2) 장 목록, 3) 완성된 각 장. 호스트는 어느 단계에서든 내용을 살펴보고, 취소하거나, 방향을 변경할 수 있습니다. | ✅ 알림을 확장하여 부분 결과를 포함할 수 있습니다. PR 383, 776의 제안 참조 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>그림 1:</strong> 이 다이어그램은 장시간 실행되는 작업 중 MCP 에이전트가 호스트 애플리케이션에 실시간 진행률 업데이트와 부분 결과를 스트리밍하여 사용자가 실행 상태를 실시간으로 모니터링할 수 있게 하는 과정을 보여 줍니다.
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

### 2. 재개 가능성

에이전트는 네트워크 중단을 원활하게 처리해야 합니다.

- (클라이언트) 연결이 끊어진 후 재연결
- 중단된 지점부터 계속 진행(메시지 재전달)

**MCP 지원**: 서버가 이벤트 저장소를 제공하면 Streamable HTTP가 저장된 이벤트를 재생할 수 있습니다. 이 저장소는 메모리 내 저장소인 이 리포지토리의 `SimpleEventStore`이므로 서버가 중지되면 내용이 사라집니다. 여기에 포함된 SDK 2.x 클라이언트 예제는 활성 연결을 다룹니다. 클라이언트 세션 ID를 유지하거나 재시작 후 클라이언트 프로세스를 재개하지는 않습니다.

| 기능         | 사용 사례                                                                                                                                                   | MCP 지원                                                                    |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| 이벤트 재생   | 서버가 계속 실행되는 동안 클라이언트가 재연결하고 저장된 이벤트 ID 이후의 이벤트를 요청합니다. | ✅ 이벤트 저장소를 구성하면 Streamable HTTP가 이벤트를 재생할 수 있습니다. 이 샘플은 메모리 내 저장소를 사용합니다. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>그림 2:</strong> 이 다이어그램은 서버 측 이벤트 재생 패턴을 보여 줍니다. 샘플의 메모리 내 저장소는 서버를 재시작하면 유지되지 않으며 클라이언트도 세션 상태를 유지하지 않습니다.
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

### 3. 내구성

장시간 실행되는 에이전트에는 영구 상태가 필요합니다.

- 서버를 재시작해도 결과가 유지됩니다.
- 별도 경로를 통해 상태를 조회할 수 있습니다.
- 세션 전반에서 진행률을 추적할 수 있습니다.

**MCP 지원**: 이제 MCP는 도구 호출의 반환 유형으로 Resource 링크를 지원합니다. 현재 가능한 패턴 중 하나는 리소스를 생성하고 즉시 리소스 링크를 반환하는 도구를 설계하는 것입니다. 도구는 백그라운드에서 작업을 계속 처리하고 리소스를 업데이트할 수 있습니다. 그러면 클라이언트는 리소스 상태를 폴링하여 부분 또는 전체 결과를 가져오거나(서버가 제공하는 리소스 업데이트에 따라 다름), 리소스를 구독하여 업데이트 알림을 받을 수 있습니다.

여기서 한 가지 한계는 리소스를 폴링하거나 업데이트를 구독하는 데 리소스가 소비되어 규모가 커질수록 영향이 생길 수 있다는 점입니다. 서버가 업데이트를 클라이언트/호스트 애플리케이션에 알리기 위해 호출할 수 있는 웹후크나 트리거를 포함하는 방안을 살펴보는 커뮤니티 제안(#992 포함)이 진행 중입니다.

| 기능       | 사용 사례                                                                                                                                        | MCP 지원                                                            |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| 내구성     | 데이터 마이그레이션 작업 중 서버가 충돌합니다. 결과와 진행률은 재시작 후에도 유지되고, 클라이언트는 상태를 확인한 뒤 영구 리소스에서 작업을 이어갈 수 있습니다. | ✅ 영구 저장소 및 상태 알림이 포함된 리소스 링크 |

현재 일반적인 패턴은 리소스를 생성하고 즉시 리소스 링크를 반환하는 도구를 설계하는 것입니다. 도구는 백그라운드에서 작업을 처리하고, 진행률 업데이트 역할을 하거나 부분 결과를 포함하는 리소스 알림을 전송하며, 필요에 따라 리소스의 콘텐츠를 업데이트할 수 있습니다.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>그림 3:</strong> 이 다이어그램은 MCP 에이전트가 영구 리소스와 상태 알림을 사용해 장시간 실행되는 작업이 서버 재시작 후에도 유지되도록 하는 방법을 보여 줍니다. 이를 통해 클라이언트는 장애 발생 후에도 진행률을 확인하고 결과를 가져올 수 있습니다.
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

### 4. 다중 턴 상호작용

에이전트는 실행 도중 추가 입력이 필요한 경우가 많습니다.

- 사람의 설명이나 승인
- 복잡한 의사결정을 위한 AI 지원
- 동적 매개변수 조정

**MCP 지원**: 사용자 입력 요청 기능은 사람의 입력을 지원합니다. Agent Framework 마이그레이션 가이드에서는 새로운 서버 시작형 샘플링 통합을 더 이상 권장하지 않습니다. AI가 생성한 콘텐츠가 필요한 경우 서버에서 모델 제공자를 직접 호출하세요.

| 기능                   | 사용 사례                                                                                                                                     | MCP 지원                    |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| 다중 턴 상호작용         | 여행 예약 에이전트가 예약 거래를 완료하기 전에 사용자에게 가격 확인을 요청합니다. | ✅ 사람의 입력을 위한 사용자 입력 요청 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>그림 4:</strong> 이 다이어그램은 MCP 서버가 실행 도중 사용자 입력을 요청하는 모습을 보여 줍니다. 모델 호출은 애플리케이션/제공자의 책임으로 남습니다.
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

## MCP에서 장시간 실행되는 에이전트 구현 - 코드 개요

이 샘플은 Streamable HTTP와 함께 MCP Python SDK 2.3.0을 사용합니다. 진행률 알림과 사용자 입력 요청 기능을 보여 주며, 이벤트 재생을 설명하기 위해 메모리 내 이벤트 저장소도 서버에 포함되어 있습니다. 대화형 클라이언트는 세션 ID를 유지하거나 프로세스 재시작 후 재개하지 않습니다.

구체적으로 다음 두 가지 주요 에이전트 도구를 갖춘 서버를 구현합니다.

- **여행 에이전트** - 사용자 입력 요청을 통한 가격 확인 기능이 포함된 여행 예약 서비스를 시뮬레이션합니다.
- **조사 에이전트** - 조사 워크플로를 시뮬레이션하고 출처나 모델에 질의하지 않았다고 알립니다.

두 도구 모두 진행률 업데이트를 보여 줍니다. 여행 도구는 사용자 입력 요청을 통해 사용자의 확인도 요청합니다. 조사 도구는 의도적으로 서버 시작형 샘플링을 사용하지 않습니다. 실제 운영 서버는 모델 제공자를 직접 호출해야 합니다.

### 주요 구현 개념

다음 섹션에서는 각 기능에 대한 서버 측 에이전트 구현과 클라이언트 측 호스트 처리를 보여 줍니다.

#### 스트리밍 및 진행률 업데이트 - 실시간 작업 상태

스트리밍을 사용하면 에이전트가 장시간 실행되는 작업 중 실시간 진행률 업데이트를 제공하여 사용자에게 작업 상태와 중간 결과를 알릴 수 있습니다.

**서버 구현(에이전트가 진행률 알림 전송):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**클라이언트 구현(호스트가 진행률 업데이트 수신):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### 사용자 입력 요청 - 사용자 입력 요청하기

사용자 입력 요청 기능을 사용하면 에이전트가 실행 중간에 사용자 입력을 요청할 수 있습니다. 장시간 실행되는 작업 중 확인, 설명 또는 승인을 받을 때 필수적입니다.

**서버 구현(에이전트가 확인 요청):**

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

**클라이언트 구현(호스트가 사용자 입력 요청 콜백 제공):**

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

#### 모델 호출

이 샘플의 조사 도구는 AI 조사원이 아니라 프로토콜 데모입니다. 진행률을 시뮬레이션하고 출처나 모델에 질의하지 않았다고 명시적으로 알립니다. 서버에서 모델이 생성한 콘텐츠가 필요한 경우 구성된 제공자를 직접 호출하세요. 최신 Agent Framework 마이그레이션 가이드에서는 새로운 서버 시작형 MCP 샘플링 통합을 더 이상 권장하지 않습니다.

#### 이벤트 저장소를 사용한 이벤트 재생

서버는 `EventStore`을 `MCPServer.streamable_http_app`에 전달하여 전송 계층이 저장된 이벤트를 재생할 수 있게 합니다. `SimpleEventStore`은 메모리 내 저장소이며 서버 프로세스가 실행되는 동안에만 유지됩니다. 이 샘플의 SDK 2.x 클라이언트는 세션 ID를 유지하거나 클라이언트 프로세스 재시작 후 재개하지 않습니다.

**이벤트 저장소 구현(서버가 세션 상태 보유):**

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

호스트 애플리케이션은 필요한 전송 상태를 보유하고 있다면 재연결하여 재생을 요청할 수 있습니다. 이 샘플은 클라이언트 측 상태 지속성을 의도적으로 구현하지 않습니다. 실제 운영 애플리케이션에서는 레거시 토큰 파일 패턴을 복사하는 대신 최신 SDK 수명 주기와 내구성이 있는 작업 저장소를 사용해야 합니다.

### 코드 구성

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>그림 5:</strong> MCP 기반 에이전트 시스템 아키텍처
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

**주요 파일:**

- **`server/server.py`** - 여행 예약 확인, 시뮬레이션된 조사, 진행률 업데이트, 선택적 이벤트 저장 기능을 갖춘 MCP 서버
- **`client/client.py`** - 최신 Streamable HTTP, 진행률, 사용자 입력 요청 API를 사용하는 대화형 MCP SDK 2.x 클라이언트
- **`client/long_running_client.py`** - 비대화형 진행률 알림 데모
- **`server/event_store.py`** - 메모리 내 및 SQLite 이벤트 저장소 구현

## MCP에서 다중 에이전트 통신으로 확장하기

위 구현은 호스트 애플리케이션의 지능과 범위를 확장하여 다중 에이전트 시스템으로 확장할 수 있습니다.

- **지능형 작업 분해**: 호스트가 복잡한 사용자 요청을 분석하고 여러 전문 에이전트가 처리할 하위 작업으로 분할합니다.
- **다중 서버 조정**: 호스트가 서로 다른 에이전트 기능을 각각 노출하는 여러 MCP 서버에 연결을 유지합니다.
- **작업 상태 관리**: 호스트가 여러 에이전트 작업의 동시 진행률을 추적하고 종속성과 순서를 처리합니다.
- **복원력 및 재시도**: 호스트가 장애를 관리하고 재시도 로직을 구현하며 에이전트를 사용할 수 없게 되면 작업을 다른 곳으로 전달합니다.
- **결과 종합**: 호스트가 여러 에이전트의 출력을 일관성 있는 최종 결과로 결합합니다.

호스트는 단순한 클라이언트에서 지능형 오케스트레이터로 발전하여 동일한 MCP 프로토콜 기반을 유지하면서 분산된 에이전트 기능을 조정합니다.

## 결론

MCP 도구는 호스트의 모델 제공자 책임을 대신하지 않으면서 진행률을 노출하고 사용자 입력을 요청할 수 있습니다. 클라이언트/서버 상태를 명시적으로 관리하고, 작업이 프로세스 재시작 후에도 유지되어야 한다면 내구성 있는 저장소를 사용하세요.

## 시작하기

직접 에이전트 간 시스템을 구축할 준비가 되셨나요? 다음 단계를 따르세요.

### 1. 데모 실행

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**대화형 모드에서 사용할 수 있는 명령:**

- `travel_agent` - 사용자 입력 요청을 통한 가격 확인 기능으로 여행 예약
- `research_agent` - 조사 워크플로 시뮬레이션(출처나 모델에 질의하지 않음)
- `list` - 사용 가능한 모든 도구 표시
- `help` - 자세한 명령 도움말 표시
- `quit` - 클라이언트 종료

다른 터미널에서 다음 명령으로 짧은 진행률 데모를 실행하세요.

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

서버가 중지되면 메모리 내 이벤트 저장소가 사라집니다. 이 샘플은 프로세스 재시작 후 클라이언트를 재개하지 않습니다.

### 2. 살펴보고 확장하기

- **예제 살펴보기**: [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)를 확인하세요.
- **커뮤니티 참여하기**: GitHub에서 MCP 토론에 참여하세요.
- <strong>실험하기</strong>: 간단한 도구부터 시작해 진행률 알림, 사용자 입력 요청, 다중 에이전트 조정을 추가하세요.

이는 MCP가 도구 기반의 단순성을 유지하면서 지능형 에이전트 동작을 가능하게 하는 방식을 보여줍니다.

전반적으로 MCP 프로토콜 사양은 빠르게 발전하고 있으므로, 독자는 최신 업데이트를 확인하기 위해 공식 문서 웹사이트를 살펴보는 것이 좋습니다 - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->