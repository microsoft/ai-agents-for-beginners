# MCPを使ったエージェント間通信システムの構築

> この例ではMCP Python SDK 2.3.0を使用して、Streamable HTTP、進捗更新、人による情報入力要求、インメモリーのイベントストアを紹介します。プロセスの再起動をまたいでクライアントセッションを永続化するものではありません。サーバー起点のサンプリングは使用しません。サーバーがモデル生成コンテンツを必要とする場合は、モデルプロバイダーに直接接続してください。

MCPは、ホストがツールやデータに接続するための標準的な方法を提供します。このサンプルでは、Streamable HTTP、進捗通知、情報入力要求に関する最新のSDKパターンを紹介します。Agent Frameworkとの連携に関する最新のガイダンスは、 [MCP SDK 2.x移行ガイド](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

スタンドアロンのクライアントでは、 `ClientSession` を使用して、プロトコルレベルの進捗通知コールバックと情報入力要求コールバックを直接紹介します。これは、低レベルのセッションをAgent FrameworkのMCPツールに注入する方法とは別のものです。フレームワーク管理のMCPツールには、移行ガイドで説明されている高レベルの `mcp.Client` ライフサイクルを使用してください。

## エージェントと/ツールに関する誤解

エージェント的な動作をするツールを試す開発者が増えるにつれて (長時間動作し、実行中に追加の入力が必要になる場合があるなど)、ツールの初期の例が単純な要求と応答のパターンに重点を置いていたことから、MCPは主にエージェントには不向きだという誤解がよく見られます。

ホストとサーバーが関連するプロトコル機能を実装すれば、MCPツールは長時間動作するエージェントの動作をサポートできます。

- <strong>ストリーミングと部分的な結果</strong>: 実行中のリアルタイムな進捗更新
- <strong>イベントの再生</strong>: サーバーは、サポート対象の再接続フロー向けにイベントストアを提供できます。このサンプルのストアはインメモリーであり、永続的ではありません。
- <strong>永続性</strong>: 永続リソースは、耐久性のあるストレージをバックエンドにすることで、サーバーの再起動をまたいでタスク状態を保持できます。
- <strong>複数ターンのやり取り</strong>: 情報入力要求を使うと、サーバーから人間に入力を求めることができます。モデル生成コンテンツには、新たなサーバー起点のサンプリング連携を開始するのではなく、プロバイダーを直接呼び出してください。

これらの機能を組み合わせることで、MCPプロトコル上にデプロイされる複雑なエージェント型アプリケーションやマルチエージェントアプリケーションを実現できます。

参考までに、ここではエージェントを、MCPサーバー上で利用できる「ツール」として扱います。これは、MCPクライアントを実装し、MCPサーバーとのセッションを確立してエージェントを呼び出せるホストアプリケーションが存在することを前提としています。

## MCPツールを「エージェント的」にするものとは？

実装に入る前に、長時間動作するエージェントをサポートするために必要なインフラ機能を確認しましょう。

> エージェントとは、長時間にわたって自律的に動作し、複数回のやり取りやリアルタイムのフィードバックに基づく調整が必要となる複雑なタスクを処理できるものと定義します。

### 1. ストリーミングと部分的な結果

従来の要求と応答のパターンでは、長時間かかるタスクに対応できません。エージェントには次の機能が必要です。

- リアルタイムの進捗更新
- 中間結果

**MCPのサポート**: リソース更新通知を使うと部分的な結果をストリーミングできますが、JSON-RPCの1対1の要求と/応答モデルとの競合を避けるため、慎重な設計が必要です。

| 機能                    | ユースケース                                                                                                                                                                       | MCPのサポート                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| リアルタイムの進捗更新 | ユーザーがコードベースの移行タスクを依頼します。エージェントは進捗をストリーミングします。「10% - 依存関係を分析中... 25% - TypeScriptファイルを変換中... 50% - インポートを更新中...」          | ✅ 進捗通知                                                                  |
| 部分的な結果            | 「本を生成する」タスクでは、部分的な結果をストリーミングします。例：1) あらすじの概要、2) 章の一覧、3) 各章の完成に応じた出力。ホストはどの段階でも内容を確認し、キャンセルし、方向を変更できます。 | ✅ 通知を「拡張」して部分的な結果を含めることができます。PR 383、776の提案を参照してください。 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>図1：</strong> この図は、長時間のタスク中にMCPエージェントがリアルタイムの進捗更新と部分的な結果をホストアプリケーションにストリーミングし、ユーザーが実行状況をリアルタイムで監視できる仕組みを示しています。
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

### 2. 再開可能性

エージェントはネットワークの中断に適切に対処する必要があります。

- 再接続 (クライアントの) 切断後
- 中断した箇所から続行 (メッセージの再配信)

**MCPのサポート**: サーバーがイベントストアを提供している場合、Streamable HTTPは保存済みイベントを再生できます。このリポジトリの `SimpleEventStore` はインメモリーのため、サーバーが停止すると内容は失われます。ここで紹介するSDK 2.xのクライアント例は、アクティブな接続を扱うものです。クライアントのセッションIDを永続化したり、再起動後にクライアントプロセスを再開したりするものではありません。

| 機能      | ユースケース                                                                                                                                                   | MCPのサポート                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| イベントの再生 | サーバーが稼働している間にクライアントが再接続し、保存されたイベントID以降のイベントを要求します。 | ✅ イベントストアが設定されていれば、Streamable HTTPでイベントを再生できます。このサンプルではインメモリーストレージを使用します。 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>図2：</strong> この図は、サーバー側でイベントを再生するパターンを示しています。サンプルのインメモリーストアはサーバーの再起動後も保持されず、クライアントもセッション状態を永続化しません。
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

### 3. 永続性

長時間動作するエージェントには、永続的な状態が必要です。

- サーバーの再起動後も結果が保持される
- ステータスを別途取得できる
- セッションをまたいだ進捗追跡

**MCPのサポート**: MCPでは、ツール呼び出しの戻り値としてResource link型がサポートされるようになりました。現在考えられるパターンの1つは、リソースを作成してリソースリンクをすぐに返すツールを設計することです。ツールはバックグラウンドでタスクを続行し、リソースを更新できます。それに応じてクライアントは、このリソースの状態をポーリングして、サーバーから提供されるリソース更新に応じた部分的または完全な結果を取得したり、 (サーバーが提供するリソース更新に基づいて) リソースを購読して更新通知を受け取ったりできます。

ただし、リソースのポーリングや更新の購読はリソースを消費し、大規模な運用では影響が生じる可能性があります。現在、コミュニティでは (を含む #992) サーバーからクライアントに更新を通知するために呼び出せるWebhookやトリガーを導入する可能性を検討する/提案が公開されています。

| 機能    | ユースケース                                                                                                                                        | MCPのサポート                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| 永続性 | データ移行タスクの実行中にサーバーがクラッシュします。結果と進捗は再起動後も保持され、クライアントは永続リソースからステータスを確認して続行できます。 | ✅ 永続ストレージとステータス通知を備えたリソースリンク |

現在よく使われるパターンは、リソースを作成してリソースリンクをすぐに返すツールを設計することです。ツールはバックグラウンドでタスクを処理し、進捗更新となるリソース通知を発行したり、部分的な結果を含めたりしながら、必要に応じてリソースの内容を更新できます。

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>図3：</strong> この図は、MCPエージェントが永続リソースとステータス通知を使い、長時間のタスクをサーバーの再起動後も継続できるようにする仕組みを示しています。これにより、障害後でもクライアントは進捗を確認し、結果を取得できます。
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

### 4. 複数ターンのやり取り

エージェントは実行中に追加の入力を必要とすることがよくあります。

- 人間による確認や承認
- 複雑な判断に対するAIの支援
- パラメーターの動的な調整

**MCPのサポート**: 情報入力要求を使うと、人間から入力を得られます。Agent Framework移行ガイドでは、新たなサーバー起点のサンプリング連携は非推奨とされています。AI生成コンテンツが必要な場合は、サーバーからモデルプロバイダーを直接呼び出してください。

| 機能                 | ユースケース                                                                                                                                     | MCPのサポート                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| 複数ターンのやり取り | 旅行予約エージェントは、予約手続きを完了する前にユーザーに料金の確認を求めます。 | ✅ 人間からの入力に対する情報入力要求 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>図4：</strong> この図は、MCPサーバーが実行中に人間からの入力を要求できることを示しています。モデル呼び出しはアプリケーションの/プロバイダーが担います。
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

## MCPで長時間動作するエージェントを実装する - コードの概要

このサンプルは、MCP Python SDK 2.3.0とStreamable HTTPを使用しています。進捗通知と情報入力要求を紹介し、イベント再生を示すためのインメモリーイベントストアもサーバーに含まれています。対話型クライアントはセッションIDを永続化せず、プロセスの再起動後に再開もしません。

具体的には、2つの主要なエージェントツールを備えたサーバーを実装します。

- <strong>旅行エージェント</strong> - 情報入力要求による料金確認を含む旅行予約サービスをシミュレートします
- <strong>リサーチエージェント</strong> - リサーチのワークフローをシミュレートし、情報源やモデルに問い合わせていないことを報告します

どちらのツールも進捗更新を紹介します。旅行ツールは情報入力要求を通じて人間に確認も求めます。リサーチツールは意図的にサーバー起点のサンプリングを避けています。本番環境のサーバーでは、モデルプロバイダーを直接呼び出してください。

### 主な実装の概念

以下のセクションでは、それぞれの機能について、サーバー側のエージェント実装とクライアント側のホスト処理を説明します。

#### ストリーミングと進捗更新 - リアルタイムのタスク状況

ストリーミングを利用すると、エージェントは長時間のタスク中にリアルタイムで進捗を更新できるため、ユーザーはタスクの状況や中間結果を把握できます。

**サーバーの実装 (エージェントが進捗通知を送信):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**クライアントの実装 (ホストが進捗更新を受信):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### 情報入力要求 - ユーザー入力を要求する

情報入力要求を利用すると、エージェントは実行中にユーザー入力を求めることができます。長時間のタスク中に確認、明確化、承認を得るために不可欠です。

**サーバーの実装 (エージェントが確認を要求):**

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

**クライアントの実装 (ホストが情報入力要求コールバックを提供):**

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

#### モデル呼び出し

このサンプルのリサーチツールはプロトコルのデモであり、AIリサーチャーではありません。進捗をシミュレートし、情報源やモデルに問い合わせていないことを明示的に報告します。サーバーがモデル生成コンテンツを必要とする場合は、設定済みのプロバイダーを直接呼び出してください。Agent Frameworkの最新の移行ガイドでは、新たなサーバー起点のMCPサンプリング連携は非推奨とされています。

#### イベントストアを使ったイベント再生

サーバーは `EventStore` を `MCPServer.streamable_http_app` に渡し、トランスポートが保存済みイベントを再生できるようにします。 `SimpleEventStore` はインメモリーであり、サーバープロセスの存続期間中のみ保持されます。このサンプルのSDK 2.xクライアントはセッションIDを永続化せず、クライアントプロセスの再起動後に再開もしません。

**イベントストアの実装 (サーバーがセッション状態を保持):**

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

必要なトランスポート状態を保持していれば、ホストアプリケーションは再接続してイベントの再生を要求できます。このサンプルでは、意図的にクライアント側の状態永続化を実装していません。本番アプリケーションでは、古いトークンファイル方式を模倣するのではなく、現在のSDKライフサイクルと耐久性のあるタスクストアを使用してください。

### コード構成

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>図5：</strong> MCPベースのエージェントシステムのアーキテクチャ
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

**主なファイル:**

- **`server/server.py`** - 旅行の確認、シミュレートされたリサーチ、進捗更新、任意のイベントストレージを備えたMCPサーバー
- **`client/client.py`** - 最新のStreamable HTTP、進捗、情報入力要求APIを使用する対話型MCP SDK 2.xクライアント
- **`client/long_running_client.py`** - 非対話型の進捗通知デモ
- **`server/event_store.py`** インメモリーおよびSQLiteのイベントストア実装

## MCPでのマルチエージェント通信への拡張

上記の実装は、ホストアプリケーションのインテリジェンスと対応範囲を拡張することで、マルチエージェントシステムに発展させられます。

- <strong>インテリジェントなタスク分解</strong>: ホストが複雑なユーザー要求を分析し、専門性の異なるエージェント向けのサブタスクに分割します
- <strong>複数サーバーの連携</strong>: ホストは、それぞれ異なるエージェント機能を公開する複数のMCPサーバーへの接続を維持します
- <strong>タスク状態管理</strong>: ホストは複数のエージェントタスクの進捗を同時に追跡し、依存関係と順序を管理します
- <strong>耐障害性と再試行</strong>: ホストは障害を管理し、再試行ロジックを実装して、エージェントが利用できない場合にタスクを再割り当てします
- <strong>結果の統合</strong>: ホストは複数のエージェントの出力を、まとまりのある最終結果に統合します

ホストは単純なクライアントからインテリジェントなオーケストレーターへと進化し、同じMCPプロトコル基盤を維持しながら、分散したエージェント機能を調整します。

## まとめ

MCPツールは、ホストがモデルプロバイダーを管理する役割を引き受けることなく、進捗を公開してユーザー入力を求めることができます。クライアントと/サーバーの状態を明示し、プロセスの再起動後もタスクを存続させる必要がある場合は、耐久性のあるストレージを使用してください。

## 始め方

独自のagent2agentシステムを構築してみませんか？次の手順に従ってください。

### 1. デモを実行する

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**対話モードで使用できるコマンド:**

- `travel_agent` - 情報入力要求による料金確認を行って旅行を予約
- `research_agent` - リサーチのワークフローをシミュレート (情報源やモデルへの問い合わせは行いません)
- `list` - 利用可能なすべてのツールを表示
- `help` - コマンドの詳細なヘルプを表示
- `quit` - クライアントを終了

別のターミナルで、次のコマンドを使って短い進捗デモを実行します。

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

サーバーが停止すると、インメモリーのイベントストアは失われます。このサンプルでは、プロセスの再起動後にクライアントを再開しません。

### 2. 調査して拡張する

- <strong>サンプルを確認する</strong>: こちらを確認してください： [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- <strong>コミュニティに参加する</strong>: GitHubでMCPに関する議論に参加する
- <strong>試してみる</strong>: シンプルなツールから始めて、進捗通知、情報入力要求、マルチエージェント連携を追加してください

これは、MCPがツールベースのシンプルさを保ちながら、インテリジェントなエージェントの振る舞いをどのように実現するかを示しています。

全体として、MCPプロトコルの仕様は急速に進化しているため、最新情報については公式ドキュメントサイトを確認することをお勧めします - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->