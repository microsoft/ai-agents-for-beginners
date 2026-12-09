# 使用 MCP 建置代理程式對代理程式通訊系統

> 此範例使用 MCP Python SDK 2.3.0 示範 Streamable HTTP、進度更新、人工引導輸入，以及記憶體內事件儲存區。它不會在處理程序重新啟動後保留用戶端工作階段。此範例未使用伺服器啟動的取樣；當伺服器需要模型產生的內容時，請直接連接模型提供者。

MCP 提供主機連線至工具和資料的標準方式。此範例著重於 Streamable HTTP、進度通知和引導輸入的目前 SDK 模式。如需目前的 Agent Framework 整合指引，請參閱 [MCP SDK 2.x 移轉指南](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)。

獨立用戶端使用 `ClientSession` 直接示範通訊協定層級的進度和引導輸入回呼。這與將低階工作階段注入 Agent Framework MCP 工具不同；對於由架構管理的 MCP 工具，請使用移轉指南中說明的高階 `mcp.Client` 生命週期。

## 代理程式／工具的迷思

隨著越來越多開發人員探索具有代理行為的工具（執行時間較長、執行期間可能需要額外輸入等），常見的迷思是認為 MCP 不適合這類情境，主要是因為早期的工具原語範例著重於簡單的請求－回應模式。

當主機和伺服器實作相關通訊協定功能時，MCP 工具便能支援長時間執行的代理行為：

- <strong>串流與部分結果</strong>：執行期間即時更新進度
- <strong>事件重播</strong>：伺服器可為支援的重新連線流程提供事件儲存區；此範例的儲存區位於記憶體中，並非持久性儲存。
- <strong>持久性</strong>：以持久性儲存為後盾時，持久性資源可在伺服器重新啟動後保留工作狀態。
- <strong>多輪互動</strong>：引導輸入功能可讓伺服器請求人類輸入。若要產生模型內容，請直接呼叫提供者，而不是啟動新的伺服器端取樣整合。

這些功能可組合運用，以支援複雜的代理式和多代理程式應用程式，並全部部署在 MCP 通訊協定上。

作為參考，我們會將 MCP 伺服器上可用的「工具」稱為代理程式。這表示有一個主機應用程式會實作 MCP 用戶端，與 MCP 伺服器建立工作階段，並呼叫代理程式。

## MCP 工具如何具備「代理能力」？

在深入探討實作之前，先來了解支援長時間執行代理程式所需的基礎架構能力。

> 我們將代理程式定義為能夠長時間自主運作的實體，能處理複雜工作，並可根據即時回饋進行多次互動或調整。

### 1. 串流與部分結果

傳統的請求－回應模式不適用於長時間執行的工作。代理程式需要提供：

- 即時進度更新
- 中間結果

**MCP 支援**：資源更新通知可啟用部分結果串流，但需要謹慎設計，以避免與 JSON-RPC 的 1:1 請求／回應模式衝突。

| 功能                       | 使用情境                                                                                                                                                                        | MCP 支援                                                                                  |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| 即時進度更新               | 使用者要求進行程式碼庫移轉工作。代理程式串流傳送進度：「10% - 正在分析相依性... 25% - 正在轉換 TypeScript 檔案... 50% - 正在更新匯入項目...」          | ✅ 進度通知                                                                                |
| 部分結果                   | 「產生一本書」的工作會串流傳送部分結果，例如：1) 故事主軸大綱，2) 章節清單，3) 每完成一章便傳送該章內容。主機可在任何階段檢視、取消或重新導向。 | ✅ 可「擴充」通知以納入部分結果，請參閱 PR 383、776 的提案 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 1：</strong>此圖說明 MCP 代理程式如何在長時間執行的工作期間，將即時進度更新和部分結果串流傳送至主機應用程式，讓使用者能即時監控執行狀況。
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

代理程式必須能妥善處理網路中斷：

- 用戶端中斷連線後重新連線
- 從中斷處繼續執行（重新傳遞訊息）

**MCP 支援**：當伺服器提供事件儲存區時，Streamable HTTP 可重播已儲存的事件。此儲存庫中的 `SimpleEventStore` 位於記憶體中，因此伺服器停止時其中的內容便會遺失。此處的 SDK 2.x 用戶端範例涵蓋作用中的連線；它們不會在用戶端處理程序重新啟動後保留用戶端工作階段 ID 或恢復工作階段。

| 功能         | 使用情境                                                                                                                                                   | MCP 支援                                                                    |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| 事件重播     | 用戶端在伺服器仍執行時重新連線，並要求取得指定已儲存事件 ID 之後的事件。 | ✅ 設定事件儲存區後，Streamable HTTP 可重播事件；此範例使用記憶體內儲存區。 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 2：</strong>此圖展示伺服器端的事件重播模式。此範例的記憶體內儲存區無法在伺服器重新啟動後保留，而其用戶端也不會保留工作階段狀態。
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

長時間執行的代理程式需要持久狀態：

- 結果在伺服器重新啟動後仍會保留
- 可透過其他管道擷取狀態
- 跨工作階段追蹤進度

**MCP 支援**：MCP 現在支援將 Resource 連結作為工具呼叫的傳回類型。目前，一種可行模式是設計一個建立資源並立即傳回資源連結的工具。該工具可在背景中繼續處理工作並更新資源。接著，用戶端可選擇輪詢此資源的狀態，以取得部分或完整結果（取決於伺服器提供哪些資源更新），或訂閱資源以接收更新通知。

其中一項限制是，輪詢資源或訂閱更新可能會消耗資源，並在大規模運作時產生影響。目前有一項開放的社群提案（包括 #992）正在探討加入 Webhook 或觸發程序的可能性，讓伺服器可呼叫它們，通知用戶端／主機應用程式有更新。

| 功能       | 使用情境                                                                                                                                         | MCP 支援                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| 持久性     | 伺服器在資料移轉工作期間當機。結果和進度在重新啟動後仍會保留，用戶端可檢查狀態，並從持久性資源繼續工作。 | ✅ 搭配持久性儲存和狀態通知的資源連結 |

目前常見的模式是設計一個建立資源並立即傳回資源連結的工具。該工具可在背景中處理工作、發出作為進度更新或包含部分結果的資源通知，並視需要更新資源中的內容。

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 3：</strong>此圖示範 MCP 代理程式如何使用持久性資源和狀態通知，確保長時間執行的工作在伺服器重新啟動後仍能保留，讓用戶端即使在發生故障後也能檢查進度並擷取結果。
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

代理程式通常需要在執行期間取得額外輸入：

- 人類澄清或核准
- AI 協助做出複雜決策
- 動態調整參數

**MCP 支援**：引導輸入功能支援人類輸入。Agent Framework 移轉指南已將新的伺服器啟動取樣整合標示為已棄用；需要 AI 產生的內容時，請直接從伺服器呼叫模型提供者。

| 功能                     | 使用情境                                                                                                                                      | MCP 支援                                      |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| 多輪互動                 | 旅遊預訂代理程式在完成預訂交易前，向使用者確認價格。 | ✅ 引導輸入以取得人類輸入 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 4：</strong>此圖描繪 MCP 伺服器如何在執行期間請求人類輸入；模型呼叫仍由應用程式／提供者負責。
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

## 在 MCP 上實作長時間執行的代理程式 - 程式碼概觀

此範例使用 MCP Python SDK 2.3.0 搭配 Streamable HTTP。它示範進度通知和引導輸入；伺服器也包含記憶體內事件儲存區，以說明事件重播。互動式用戶端不會保留工作階段 ID，也不會在處理程序重新啟動後恢復工作階段。

具體而言，我們實作了一個包含兩個主要代理程式工具的伺服器：

- <strong>旅遊代理程式</strong> - 模擬透過引導輸入確認價格的旅遊預訂服務
- <strong>研究代理程式</strong> - 模擬研究工作流程，並回報它不會查詢來源或模型

這兩個工具都會示範進度更新。旅遊工具也會透過引導輸入請求人類確認。研究工具刻意避免伺服器啟動取樣；正式環境中的伺服器應直接呼叫其模型提供者。

### 主要實作概念

以下各節將說明每項功能的伺服器端代理程式實作和用戶端主機處理方式：

#### 串流與進度更新 - 即時工作狀態

串流可讓代理程式在長時間執行的工作期間提供即時進度更新，讓使用者掌握工作狀態和中間結果。

**伺服器實作（代理程式傳送進度通知）：**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**用戶端實作（主機接收進度更新）：**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### 引導輸入 - 請求使用者輸入

引導輸入可讓代理程式在執行期間請求使用者輸入。這對長時間執行工作中的確認、澄清或核准至關重要。

**伺服器實作（代理程式請求確認）：**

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

**用戶端實作（主機提供引導輸入回呼）：**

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

此範例中的研究工具是通訊協定示範，不是 AI 研究員：它會模擬進度，並明確回報自己沒有查詢來源或模型。當伺服器需要模型產生的內容時，請直接呼叫其設定的提供者。目前的 Agent Framework 移轉指南已將新的伺服器啟動 MCP 取樣整合標示為已棄用。

#### 使用事件儲存區進行事件重播

伺服器會將 `EventStore` 傳遞給 `MCPServer.streamable_http_app`，以便傳輸層重播已儲存的事件。`SimpleEventStore` 位於記憶體中，僅在伺服器處理程序執行期間有效。此範例中的 SDK 2.x 用戶端不會保留工作階段 ID，也不會在用戶端處理程序重新啟動後恢復工作階段。

**事件儲存區實作（伺服器保留工作階段狀態）：**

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

主機應用程式可在保留必要傳輸狀態時重新連線並要求重播。此範例刻意不實作用戶端狀態持續性；正式環境中的應用程式應使用目前的 SDK 生命週期和持久性工作儲存區，而不是照搬舊版的權杖檔案模式。

### 程式碼組織

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>圖 5：</strong>以 MCP 為基礎的代理程式系統架構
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

**主要檔案：**

- **`server/server.py`** - MCP 伺服器，包含旅遊確認、模擬研究、進度更新和選用的事件儲存功能
- **`client/client.py`** - 互動式 MCP SDK 2.x 用戶端，使用目前的 Streamable HTTP、進度和引導輸入 API
- **`client/long_running_client.py`** - 非互動式進度通知示範
- **`server/event_store.py`** - 記憶體內和 SQLite 事件儲存區實作

## 擴充為 MCP 上的多代理程式通訊

透過強化主機應用程式的智慧和範圍，可將上述實作擴充為多代理程式系統：

- <strong>智慧工作分解</strong>：主機分析複雜的使用者請求，並將其拆解為不同專業代理程式的子工作
- <strong>多伺服器協調</strong>：主機維持與多個 MCP 伺服器的連線，每個伺服器都提供不同的代理程式能力
- <strong>工作狀態管理</strong>：主機追蹤多個並行代理程式工作的進度，並處理相依性和執行順序
- <strong>復原能力與重試</strong>：主機管理故障、實作重試邏輯，並在代理程式無法使用時重新分派工作
- <strong>結果整合</strong>：主機將多個代理程式的輸出整合為一致的最終結果

主機會從簡單的用戶端演進為智慧協調器，在維持相同 MCP 通訊協定基礎的同時，協調分散式代理程式的能力。

## 結論

MCP 工具可呈現進度並請求使用者輸入，而不必接管主機的模型提供者職責。請明確管理用戶端／伺服器狀態，並在工作必須於處理程序重新啟動後保留時使用持久性儲存。

## 開始使用

準備好建置自己的代理程式對代理程式系統了嗎？請依照下列步驟操作：

### 1. 執行示範

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**互動模式中可用的命令：**

- `travel_agent` - 透過引導輸入確認價格來預訂旅遊
- `research_agent` - 模擬研究工作流程（不會查詢來源或模型）
- `list` - 顯示所有可用工具
- `help` - 顯示詳細命令說明
- `quit` - 結束用戶端

在另一個終端機中執行簡短的進度示範：

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

伺服器停止時，記憶體內事件儲存區便會遺失。此範例不會在處理程序重新啟動後恢復用戶端。

### 2. 探索與擴充

- <strong>探索範例</strong>：查看此 [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- <strong>加入社群</strong>：參與 GitHub 上的 MCP 討論
- <strong>進行實驗</strong>：從簡單的工具開始，加入進度通知、引導輸入和多代理程式協調

這說明 MCP 如何在維持以工具為基礎的簡潔性的同時，實現智慧代理程式行為。

整體而言，MCP 通訊協定規格正快速演進；建議讀者前往官方文件網站查看最新更新 - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->