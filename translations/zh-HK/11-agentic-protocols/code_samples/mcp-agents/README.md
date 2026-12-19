# 使用 MCP 建置代理對代理通訊系統

> 此範例使用 MCP Python SDK 2.3.0 示範 Streamable HTTP、進度更新、人工徵詢，以及記憶體內事件儲存區。它不會在程序重新啟動後保留用戶端工作階段。此範例不使用伺服器發起的取樣；當伺服器需要模型生成的內容時，請直接連接模型供應商。

MCP 提供一種標準方式，讓主機連接工具和資料。此範例着重示範目前 SDK 中 Streamable HTTP、進度通知及徵詢的模式。如需目前 Agent Framework 整合指引，請參閱 [MCP SDK 2.x 遷移指南](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

獨立用戶端使用 `ClientSession` 直接示範協定層級的進度及徵詢回呼。這與將低階工作階段注入 Agent Framework MCP 工具不同；對於由框架管理的 MCP 工具，請使用遷移指南所述的高階 `mcp.Client` 生命週期。

## 代理/工具迷思

隨着更多開發人員探索具代理行為的工具 (運作時間較長，可能需要在執行期間輸入額外資料等)，一個常見的誤解是：MCP 並不適用，主要是因為早期工具原語範例着重簡單的請求－回應模式。

當主機和伺服器實作相關協定功能時，MCP 工具可以支援長時間運作的代理行為：

- <strong>串流及部分結果</strong>: 執行期間即時更新進度
- <strong>事件重播</strong>: 伺服器可為受支援的重新連線流程提供事件儲存區；此範例的儲存區只存在於記憶體中，並非持久儲存。
- <strong>持久性</strong>: 以持久儲存作後端的持久資源，可在伺服器重新啟動後保留任務狀態。
- <strong>多輪互動</strong>: 徵詢功能可讓伺服器要求使用者輸入。如需模型生成的內容，請直接呼叫供應商，而非新增伺服器發起的取樣整合。

這些功能可以組合使用，以支援複雜的代理及多代理應用程式，並全部部署於 MCP 協定之上。

為方便說明，我們會將可在 MCP 伺服器上使用的代理稱為「工具」。這表示有一個主機應用程式實作 MCP 用戶端，與 MCP 伺服器建立工作階段，並可呼叫該代理。

## MCP 工具如何才算具有「代理性」？

開始實作前，先了解支援長時間運作代理所需的基礎設施功能。

> 我們將代理定義為可長時間自主運作的實體，能處理複雜任務；這些任務可能需要多次互動，或根據即時回饋作出調整。

### 1. 串流及部分結果

傳統的請求－回應模式並不適用於長時間運作的任務。代理需要提供：

- 即時進度更新
- 中間結果

**MCP 支援**: 資源更新通知可啟用部分結果串流，但需要仔細設計，避免與 JSON-RPC 的一對一請求/回應模式衝突。

| 功能                    | 使用案例                                                                                                                                                                       | MCP 支援                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| 即時進度更新 | 使用者要求執行程式碼庫遷移任務。代理會串流顯示進度：「10%－正在分析相依項目……25%－正在轉換 TypeScript 檔案……50%－正在更新匯入……」          | ✅ 進度通知                                                                  |
| 部分結果            | 「生成一本書」任務會串流傳送部分結果，例如：1) 故事情節大綱，2) 章節清單，3) 每章完成後逐一傳送。主機可在任何階段檢視、取消或重新導向任務。 | ✅ 通知可經「擴充」以包含部分結果，請參閱 PR 383、776 上的提案 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 1：</strong> 此圖示說明 MCP 代理如何在長時間運作的任務期間，向主機應用程式串流傳送即時進度更新及部分結果，讓使用者能即時監察執行狀況。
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

### 2. 可恢復性

代理必須能妥善處理網絡中斷：

- 重新連線（在 (用戶端) 中斷連線後）
- 從中斷處繼續 (重新傳送訊息)

**MCP 支援**: 如果伺服器提供事件儲存區，Streamable HTTP 可重播已儲存的事件。此儲存庫的 `SimpleEventStore` 只存在於記憶體中，因此伺服器停止時內容便會遺失。此處的 SDK 2.x 用戶端範例涵蓋作用中的連線，但不會保留用戶端工作階段 ID，也不會在用戶端程序重新啟動後恢復工作階段。

| 功能      | 使用案例                                                                                                                                                   | MCP 支援                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| 事件重播 | 用戶端在伺服器仍在執行時重新連線，並要求取得指定已儲存事件 ID 之後的事件。 | ✅ 設定事件儲存區後，Streamable HTTP 可重播事件；此範例使用記憶體內儲存。 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 2：</strong> 此圖展示伺服器端的事件重播模式。範例中的記憶體內儲存區無法在伺服器重新啟動後保留資料，而其用戶端亦不會保留工作階段狀態。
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

長時間運作的代理需要持久狀態：

- 結果在伺服器重新啟動後仍會保留
- 可透過其他方式查詢狀態
- 跨工作階段追蹤進度

**MCP 支援**: MCP 現已支援將 Resource 連結作為工具呼叫的回傳類型。目前可行的模式之一，是設計一個建立資源並即時回傳資源連結的工具。該工具可在背景繼續處理任務並更新資源。接着，用戶端可選擇輪詢此資源的狀態，以取得部分或完整結果 (視乎伺服器提供哪些資源更新而定) 或訂閱資源以接收更新通知。

其中一項限制是，輪詢資源或訂閱更新可能會消耗資源，並在大規模應用時帶來影響。目前有一項社群提案 (當中包括 #992) 探討加入 webhook 或觸發器的可能性，讓伺服器可呼叫它們以通知用戶端/主機應用程式有更新。

| 功能    | 使用案例                                                                                                                                        | MCP 支援                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| 持久性 | 資料遷移任務期間伺服器當機。結果和進度在重新啟動後仍會保留，用戶端可查詢狀態，並從持久資源繼續任務。 | ✅ 使用持久儲存及狀態通知的資源連結 |

目前常見的模式是設計一個建立資源並即時回傳資源連結的工具。工具可在背景處理任務、發出作為進度更新的資源通知或包含部分結果，並按需要更新資源中的內容。

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 3：</strong> 此圖示範 MCP 代理如何使用持久資源及狀態通知，確保長時間運作的任務在伺服器重新啟動後仍能保留，讓用戶端即使在故障後仍可查詢進度及擷取結果。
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

### 4. 多輪互動

代理往往需要在執行期間取得額外輸入：

- 人工作出澄清或批准
- AI 協助處理複雜決策
- 動態調整參數

**MCP 支援**: 徵詢功能支援取得人類輸入。Agent Framework 遷移指南已棄用新增伺服器發起的取樣整合；如需 AI 生成的內容，請直接從伺服器呼叫模型供應商。

| 功能                 | 使用案例                                                                                                                                     | MCP 支援                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| 多輪互動 | 旅遊預訂代理在完成預訂交易前，向使用者要求確認價格。 | ✅ 透過徵詢取得人類輸入 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 4：</strong> 此圖描繪 MCP 伺服器如何在執行期間要求人類輸入；模型呼叫仍由應用程式/供應商負責。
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

## 在 MCP 上實作長時間運作的代理－程式碼概覽

此範例使用 MCP Python SDK 2.3.0 及 Streamable HTTP，示範進度通知和徵詢；伺服器亦包含記憶體內事件儲存區，以說明事件重播。互動式用戶端不會保留工作階段 ID，也不會在程序重新啟動後恢復工作階段。

具體而言，我們會實作一個伺服器，提供兩個主要代理工具：

- <strong>旅遊代理</strong> －模擬旅遊預訂服務，並透過徵詢確認價格
- <strong>研究代理</strong> －模擬研究工作流程，並說明它不會查詢來源或模型

兩個工具都會示範進度更新。旅遊工具亦會透過徵詢要求使用者確認。研究工具刻意避免伺服器發起的取樣；正式環境的伺服器應直接呼叫其模型供應商。

### 主要實作概念

以下各節會展示伺服器端代理實作，以及用戶端主機如何處理各項功能：

#### 串流及進度更新－即時任務狀態

串流功能讓代理在長時間運作的任務期間提供即時進度更新，使使用者掌握任務狀態及中間結果。

**伺服器實作 (代理傳送進度通知):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**用戶端實作 (主機接收進度更新):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### 徵詢－要求使用者輸入

徵詢功能讓代理在執行期間要求使用者輸入。這對於長時間運作任務中的確認、澄清或批准至關重要。

**伺服器實作 (代理要求確認):**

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

**用戶端實作 (主機提供徵詢回呼):**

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

#### 模型呼叫

此範例中的研究工具是協定示範，並非 AI 研究員：它會模擬進度，並明確表示沒有查詢任何來源或模型。如伺服器需要模型生成的內容，請直接呼叫其設定的供應商。目前的 Agent Framework 遷移指南已棄用新增伺服器發起的 MCP 取樣整合。

#### 使用事件儲存區重播事件

伺服器會傳入一個 `EventStore` 至 `MCPServer.streamable_http_app` ，讓傳輸層可以重播已儲存的事件。 `SimpleEventStore` 只存在於記憶體中，並且只會在伺服器程序的生命週期內保留。此範例中的 SDK 2.x 用戶端不會保留工作階段 ID，也不會在用戶端程序重新啟動後恢復工作階段。

**事件儲存區實作 (伺服器保留工作階段狀態):**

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

主機應用程式在保留所需傳輸狀態的情況下，可重新連線並要求重播。此範例刻意不實作用戶端狀態持久化；正式應用程式應使用目前的 SDK 生命週期及持久任務儲存區，而非照搬舊式權杖檔案模式。

### 程式碼結構

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 5：</strong> 以 MCP 為基礎的代理系統架構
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

**主要檔案:**

- **`server/server.py`** －包含旅遊確認、模擬研究、進度更新及選用事件儲存功能的 MCP 伺服器
- **`client/client.py`** －使用目前 Streamable HTTP、進度及徵詢 API 的互動式 MCP SDK 2.x 用戶端
- **`client/long_running_client.py`** －非互動式進度通知示範
- **`server/event_store.py`** －記憶體內及 SQLite 事件儲存區實作

## 擴展至 MCP 上的多代理通訊

透過提升主機應用程式的智能及範圍，可將上述實作擴展至多代理系統：

- <strong>智能任務分解</strong>: 主機分析複雜的使用者要求，並將其拆解成子任務，交由不同的專用代理處理
- <strong>多伺服器協調</strong>: 主機維持與多個 MCP 伺服器的連線，每個伺服器都提供不同的代理功能
- <strong>任務狀態管理</strong>: 主機追蹤多個並行代理任務的進度，並處理相依關係及執行次序
- <strong>韌性及重試</strong>: 主機處理故障、實作重試邏輯，並在代理無法使用時重新路由任務
- <strong>結果綜合</strong>: 主機將多個代理的輸出整合成連貫的最終結果

主機會從簡單的用戶端演變為智能協調器，在維持相同 MCP 協定基礎的同時，協調分散式代理功能。

## 總結

MCP 工具可提供進度並要求使用者輸入，而無須接管主機的模型供應商職責。請明確管理用戶端/與伺服器狀態；如任務必須在程序重新啟動後仍然保留，請使用持久儲存。

## 開始使用

準備好建立自己的代理對代理系統了嗎？請依照以下步驟：

### 1. 執行示範

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**互動模式中可用的指令:**

- `travel_agent` －透過徵詢確認價格以預訂旅遊
- `research_agent` －模擬研究工作流程 (不會查詢來源或模型)
- `list` －顯示所有可用工具
- `help` －顯示詳細指令說明
- `quit` －結束用戶端

在另一個終端機執行簡短的進度示範：

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

伺服器停止時，記憶體內事件儲存區便會遺失。此範例不會在程序重新啟動後恢復用戶端工作階段。

### 2. 探索及擴展

- <strong>探索範例</strong>: 請參閱此 [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- <strong>加入社群</strong>: 參與 GitHub 上的 MCP 討論
- <strong>動手試驗</strong>: 從簡單的工具開始，再加入進度通知、徵詢及多代理協調

這展示了 MCP 如何在維持以工具為本的簡潔性的同時，實現智能代理行為。

總括而言，MCP 協定規格正迅速演進；建議讀者瀏覽官方文件網站，以了解最新更新 - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->