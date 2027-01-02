# 使用 MCP 建立代理程式對代理程式通訊系統

> 此範例使用 MCP Python SDK 2.3.0 示範 Streamable HTTP、進度更新、人為徵詢，以及記憶體內事件儲存庫。用戶端工作階段不會在程序重新啟動後保留。此範例不使用伺服器發起的取樣；當伺服器需要模型生成的內容時，請直接連接模型供應商。

MCP 提供標準方式，讓主機連接工具和資料。此範例著重於 Streamable HTTP、進度通知及徵詢的最新 SDK 模式。如需 Agent Framework 整合的最新指引，請參閱 [MCP SDK 2.x 遷移指南](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

獨立用戶端使用 `ClientSession` 直接示範協定層級的進度及徵詢回呼。這與將低階工作階段注入 Agent Framework MCP 工具不同；如要使用由框架管理的 MCP 工具，請採用遷移指南所述的高階 `mcp.Client` 生命週期。

## 代理程式/工具的誤解

隨着更多開發者探索具有代理行為的工具 (運行時間較長、執行期間可能需要額外輸入等)，一個常見的誤解是，MCP 主要因為其工具原語的早期範例着重於簡單的請求－回應模式，所以不適合這類用途。

只要主機和伺服器實作相關協定功能，MCP 工具便可支援長時間運行的代理行為：

- <strong>串流及部分結果</strong>: 執行期間的即時進度更新
- <strong>事件重播</strong>: 伺服器可為受支援的重新連線流程提供事件儲存庫；此範例的儲存庫位於記憶體內，並非持久性儲存。
- <strong>持久性</strong>: 由持久性儲存支援時，持久性資源可在伺服器重新啟動後保留任務狀態。
- <strong>多輪互動</strong>: 徵詢功能讓伺服器可請求人為輸入。如需模型生成的內容，請直接呼叫供應商，而不要開始新的伺服器發起取樣整合。

這些功能可組合使用，以支援複雜的代理及多代理程式應用程式，並全部部署於 MCP 協定之上。

作為參考，我們會將代理程式稱為 MCP 伺服器上可用的「工具」。這表示有一個主機應用程式實作 MCP 用戶端，與 MCP 伺服器建立工作階段並呼叫代理程式。

## 甚麼令 MCP 工具具備「代理性」？

在深入探討實作之前，先了解支援長時間運行代理程式所需的基礎設施功能。

> 我們將代理程式定義為一個可在長時間內自主運作的實體，能夠處理複雜任務，而這些任務可能需要多次互動，或根據即時回饋作出調整。

### 1. 串流及部分結果

傳統的請求－回應模式並不適用於長時間運行的任務。代理程式需要提供：

- 即時進度更新
- 中間結果

**MCP 支援**: 資源更新通知可啟用部分結果串流，但必須仔細設計，以避免與 JSON-RPC 的一對一請求/回應模式產生衝突。

| 功能                    | 使用情境                                                                                                                                                                       | MCP 支援                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| 即時進度更新 | 用戶要求執行程式碼庫遷移任務。代理程式會串流傳送進度：「10% - 正在分析相依項目……25% - 正在轉換 TypeScript 檔案……50% - 正在更新匯入項目……」          | ✅ 進度通知                                                                  |
| 部分結果            | 「生成一本書」的任務會串流傳送部分結果，例如 1) 故事大綱、2) 章節清單、3) 每章完成後即時傳送。主機可在任何階段檢視、取消或重新導向任務。 | ✅ 通知可作「擴充」以包含部分結果；請參閱 PR 383、776 上的提案 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 1：</strong> 此示意圖說明 MCP 代理程式如何在長時間運行的任務期間，向主機應用程式串流傳送即時進度更新及部分結果，讓用戶能即時監察執行情況。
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

代理程式必須能妥善處理網絡中斷：

- 重新連線（在 (用戶端) 中斷連線後）
- 從中斷處繼續 (重新傳送訊息)

**MCP 支援**: 如果伺服器提供事件儲存庫，Streamable HTTP 便可重播已儲存的事件。此儲存庫 `SimpleEventStore` 位於記憶體內，因此伺服器停止時，內容亦會遺失。此處的 SDK 2.x 用戶端範例涵蓋作用中的連線；它們不會保留用戶端工作階段 ID，也不會在重新啟動後恢復用戶端程序。

| 功能      | 使用情境                                                                                                                                                   | MCP 支援                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| 事件重播 | 用戶端在伺服器仍運行時重新連線，並要求取得某個已儲存事件 ID 之後的事件。 | ✅ 設定事件儲存庫後，Streamable HTTP 可重播事件；此範例使用記憶體內儲存。 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 2：</strong> 此示意圖展示伺服器端的事件重播模式。此範例的記憶體內儲存庫無法在伺服器重新啟動後保留，而其用戶端亦不會保留工作階段狀態。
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

長時間運行的代理程式需要持久性狀態：

- 伺服器重新啟動後，結果仍會保留
- 可透過非同步方式取得狀態
- 跨工作階段追蹤進度

**MCP 支援**: MCP 現已支援在工具呼叫中以 Resource link 作為回傳類型。目前可採用的一種模式，是設計一個建立資源並立即回傳資源連結的工具。該工具可在背景繼續處理任務並更新資源。用戶端則可選擇輪詢此資源的狀態，以取得部分或完整結果 (具體取決於伺服器提供哪些資源更新) 或訂閱該資源以接收更新通知。

此處的一項限制是，輪詢資源或訂閱更新可能會消耗資源，並在大規模使用時造成影響。目前有一項社群提案仍在討論中， (其中包括 #992) 探討加入 webhook 或觸發器的可能性，讓伺服器可呼叫它們以通知用戶端/主機應用程式有更新。

| 功能    | 使用情境                                                                                                                                        | MCP 支援                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| 持久性 | 資料遷移任務期間伺服器當機。結果和進度在重新啟動後仍會保留，用戶端可檢查狀態，並從持久性資源繼續任務。 | ✅ 使用持久性儲存及狀態通知的資源連結 |

目前常見的模式，是設計一個建立資源並立即回傳資源連結的工具。該工具可在背景處理任務、發出用作進度更新或包含部分結果的資源通知，並按需要更新資源中的內容。

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 3：</strong> 此示意圖展示 MCP 代理程式如何使用持久性資源及狀態通知，確保長時間運行的任務在伺服器重新啟動後仍能繼續，讓用戶端即使在發生故障後亦可檢查進度並取得結果。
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

代理程式在執行期間往往需要額外輸入：

- 人為澄清或核准
- 複雜決策所需的 AI 協助
- 動態調整參數

**MCP 支援**: 徵詢功能支援人為輸入。Agent Framework 遷移指南已不建議新增伺服器發起的取樣整合；需要 AI 生成內容時，請從伺服器直接呼叫模型供應商。

| 功能                 | 使用情境                                                                                                                                     | MCP 支援                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| 多輪互動 | 旅行預訂代理程式在完成預訂交易前，會向用戶確認價格。 | ✅ 用於人為輸入的徵詢功能 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 4：</strong> 此示意圖描繪 MCP 伺服器如何在執行期間請求人為輸入；模型呼叫仍由應用程式/供應商負責。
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

## 在 MCP 上實作長時間運行的代理程式 - 程式碼概覽

此範例使用 MCP Python SDK 2.3.0 和 Streamable HTTP。它示範進度通知及徵詢功能；伺服器亦包含記憶體內事件儲存庫，以說明事件重播。互動式用戶端不會保留工作階段 ID，也不會在程序重新啟動後恢復。

具體而言，我們實作了一個伺服器，提供兩個主要代理工具：

- <strong>旅行代理程式</strong> - 模擬旅行預訂服務，並透過徵詢功能確認價格
- <strong>研究代理程式</strong> - 模擬研究工作流程，並回報未有查詢來源或模型

兩個工具均會示範進度更新。旅行工具亦會透過徵詢功能請求人為確認。研究工具刻意避免伺服器發起的取樣；正式環境中的伺服器應直接呼叫其模型供應商。

### 主要實作概念

以下各節會展示伺服器端代理程式實作，以及用戶端主機如何處理各項功能：

#### 串流及進度更新 - 即時任務狀態

串流功能讓代理程式可在長時間運行的任務期間提供即時進度更新，讓用戶掌握任務狀態及中間結果。

**伺服器實作 (代理程式傳送進度通知):**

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

#### 徵詢 - 請求用戶輸入

徵詢功能讓代理程式可在執行期間請求用戶輸入。對於長時間運行任務中的確認、澄清或核准，這項功能十分重要。

**伺服器實作 (代理程式請求確認):**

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

此範例中的研究工具是協定示範，而非 AI 研究員：它會模擬進度，並明確回報未有查詢來源或模型。當伺服器需要模型生成的內容時，請直接呼叫其已設定的供應商。現行 Agent Framework 遷移指南已不建議新增伺服器發起的 MCP 取樣整合。

#### 使用事件儲存庫進行事件重播

伺服器會傳入一個 `EventStore` 至 `MCPServer.streamable_http_app` 以便傳輸層重播已儲存的事件。 `SimpleEventStore` 位於記憶體內，僅在伺服器程序存續期間有效。此範例中的 SDK 2.x 用戶端不會保留工作階段 ID，也不會在用戶端程序重新啟動後恢復。

**事件儲存庫實作 (伺服器保留工作階段狀態):**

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

主機應用程式可在保留所需傳輸狀態的情況下重新連線並請求重播。此範例刻意不實作用戶端狀態持久化；正式應用程式應使用現行 SDK 生命週期及持久性任務儲存庫，而非照搬過時的權杖檔案模式。

### 程式碼組織

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 5：</strong> 以 MCP 為基礎的代理程式系統架構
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

- **`server/server.py`** - MCP 伺服器，提供旅行確認、模擬研究、進度更新及可選的事件儲存
- **`client/client.py`** - 使用現行 Streamable HTTP、進度及徵詢 API 的互動式 MCP SDK 2.x 用戶端
- **`client/long_running_client.py`** - 非互動式進度通知示範
- **`server/event_store.py`** - 記憶體內及 SQLite 事件儲存庫實作

## 擴展至 MCP 上的多代理程式通訊

透過提升主機應用程式的智能及範圍，可將上述實作擴展至多代理程式系統：

- <strong>智能任務分解</strong>: 主機分析複雜的用戶請求，並將其拆分為多個子任務，交由不同的專業代理程式處理
- <strong>多伺服器協調</strong>: 主機維持與多個 MCP 伺服器的連線，每個伺服器提供不同的代理程式功能
- <strong>任務狀態管理</strong>: 主機追蹤多個並行代理程式任務的進度，並處理相依關係及執行順序
- <strong>韌性及重試</strong>: 主機管理故障、實作重試邏輯，並在代理程式無法使用時重新分配任務
- <strong>結果綜合</strong>: 主機將多個代理程式的輸出整合為連貫的最終結果

主機會由簡單的用戶端演進為智能協調器，在維持相同 MCP 協定基礎的同時，協調分散式代理程式功能。

## 結論

MCP 工具可提供進度並請求用戶輸入，而無須接管主機的模型供應商職責。請明確管理用戶端和/伺服器狀態；若任務必須在程序重新啟動後繼續，請使用持久性儲存。

## 開始使用

準備好建立自己的代理程式對代理程式系統了嗎？請依照以下步驟操作：

### 1. 執行示範

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**互動模式中可用的指令:**

- `travel_agent` - 透過徵詢功能確認價格並預訂旅行
- `research_agent` - 模擬研究工作流程 (不會查詢來源或模型)
- `list` - 顯示所有可用工具
- `help` - 顯示詳細指令說明
- `quit` - 結束用戶端

在另一個終端機中執行簡短的進度示範：

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

伺服器停止時，記憶體內事件儲存庫便會遺失。此範例不會在程序重新啟動後恢復用戶端。

### 2. 探索及擴展

- <strong>探索範例</strong>: 請參閱此 [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- <strong>加入社群</strong>: 參與 GitHub 上的 MCP 討論
- <strong>動手試驗</strong>: 從簡單工具開始，逐步加入進度通知、徵詢及多代理程式協調功能

這展示了 MCP 如何在保持基於工具的簡潔性的同時，實現智能代理行為。

總括而言，MCP 協定規格正迅速演進；建議讀者查閱官方文件網站，以取得最新更新 - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->