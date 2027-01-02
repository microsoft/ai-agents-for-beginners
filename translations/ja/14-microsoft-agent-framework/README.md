# Microsoft Agent Frameworkを探る

![Agent Framework](../../../translated_images/ja/lesson-14-thumbnail.90df0065b9d234ee.webp)

### はじめに

このレッスンでは、次の内容を扱います。

- Microsoft Agent Frameworkの理解：主な機能と価値  
- Microsoft Agent Frameworkの主要概念を探る
- 高度なMAFパターン：ワークフロー、ミドルウェア、メモリ

## 学習目標

このレッスンを終えると、次のことができるようになります。

- Microsoft Agent Frameworkを使用して、本番環境に対応したAIエージェントを構築する
- Microsoft Agent Frameworkの中核機能を、エージェント型のユースケースに適用する
- ワークフロー、ミドルウェア、可観測性などの高度なパターンを使用する

## コードサンプル 

次のコードサンプルは [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) のリポジトリ内にある `xx-python-agent-framework` と `xx-dotnet-agent-framework` ファイルを参照してください。

## Microsoft Agent Frameworkを理解する

![Agent Frameworkの概要](../../../translated_images/ja/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) は、AIエージェントを構築するためのMicrosoftの統合フレームワークです。本番環境と研究環境の両方で見られる多様なエージェント型ユースケースに対応できる柔軟性を備えており、次のような用途に利用できます。

- <strong>順次エージェントオーケストレーション</strong> 段階的なワークフローが必要なシナリオに適しています。
- <strong>並行オーケストレーション</strong> エージェントが同時にタスクを完了する必要があるシナリオに適しています。
- <strong>グループチャットオーケストレーション</strong> エージェントが1つのタスクで協力できるシナリオに適しています。
- <strong>引き継ぎオーケストレーション</strong> サブタスクの完了に応じて、エージェント同士でタスクを引き継ぐシナリオに適しています。
- <strong>マグネティックオーケストレーション</strong> マネージャーエージェントがタスクリストを作成・変更し、サブエージェントがタスクを完了できるよう連携を担当するシナリオに適しています。

本番環境でAIエージェントを提供するため、MAFには次の機能も含まれています。

- <strong>可観測性</strong> OpenTelemetryを使用することで、ツールの呼び出し、オーケストレーションの各ステップ、推論の流れなど、AIエージェントのあらゆる動作を追跡でき、Microsoft Foundryのダッシュボードでパフォーマンスを監視できます。
- <strong>セキュリティ</strong> Microsoft Foundry上でエージェントをネイティブにホストすることで、ロールベースのアクセス、プライベートデータの取り扱い、組み込みのコンテンツセーフティなどのセキュリティ制御を利用できます。
- <strong>永続性</strong> エージェントのスレッドとワークフローは一時停止、再開、エラーからの復旧が可能で、長時間実行されるプロセスに対応できます。
- <strong>制御</strong> タスクを人間の承認が必要なものとしてマークできる、人間参加型のワークフローに対応しています。

Microsoft Agent Frameworkは、次の方法で相互運用性を実現することにも重点を置いています。

- <strong>クラウドに依存しない</strong> - エージェントはコンテナー、オンプレミス、複数の異なるクラウドで実行できます。
- <strong>プロバイダーに依存しない</strong> - Azure OpenAIやOpenAIを含む、お好みのSDKを使ってエージェントを作成できます。
- <strong>オープン標準との統合</strong> - エージェントは、Agent-to-Agentなどのプロトコル(A2A) やModel Context Protocol (MCP) を利用して、ほかのエージェントやツールを検出し、使用できます。
- <strong>プラグインとコネクター</strong> - Microsoft Fabric、SharePoint、Pinecone、Qdrantなどのデータサービスやメモリサービスに接続できます。

これらの機能が、Microsoft Agent Frameworkの主要概念にどのように適用されるかを見ていきましょう。

Microsoft Agent Frameworkのコードをローカルで実行したり、ホスト型エージェントとしてMicrosoft Foundryにデプロイしたり、Foundryのプロンプトエージェントに接続したりできます。プロンプトエージェントを使用すると、Foundryがそのエージェントのオーケストレーションを実行します。ホスト型エージェントをデプロイする場合は、コードがオーケストレーションを担当し、Foundryがホスティングを管理します。次を確認してください。 [レッスン02の「Microsoftのエージェントの種類の概要」](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) フレームワークの選択と、ランタイムおよびホスティングの選択を区別するために参照してください。

## Microsoft Agent Frameworkの主要概念

### エージェント

![Agent Framework](../../../translated_images/ja/agent-components.410a06daf87b4fef.webp)

<strong>エージェントの作成</strong>

エージェントを作成するには、推論サービス (LLMプロバイダー)、AIエージェントが従う指示一式、および割り当てられた
を定義します。 `name`.
コースの依存関係をインストールし、Microsoft Foundryプロジェクトを構成してから
を使用して [コースのセットアップガイド](../00-course-setup/README.md) 実行してください。
これらの例を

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

スタンドアロンのAzure OpenAIエンドポイントについては、 [レッスン2のAzure OpenAIサンプル](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Frameworkには2種類のOpenAIクライアントも含まれています。両者の違いは、呼び出す
APIにあります。

• **`OpenAIChatClient`**: Responses APIを使用します。これは新しいAPIで、このコースではエージェントとツールに使用します。

• **`OpenAIChatCompletionClient`**: Chat Completions APIを使用します。これは、今も多くの既存アプリで使われている、古い「メッセージを送信して応答を受け取る」APIです。

このコースでは、どちらのクライアントもMicrosoft Foundryのモデルデプロイに接続します。
それらに `azure_endpoint` と `credential`を渡します。これらの値は、 `AZURE_OPENAI_ENDPOINT` と
`AZURE_OPENAI_DEPLOYMENT` コースのセットアップガイド [から取得します。](../00-course-setup/README.md):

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

どちらを選ぶか迷ったら、 `OpenAIChatClient`を選んでください。 `model` の値は
Foundryデプロイの名前なので、OpenAIのものではなく、次の
[Foundryモデルの廃止スケジュール](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
に従います。

OpenAI互換のChat Completionsエンドポイントを使用するには、そのベースURLとモデルを指定します。
この [MiniMax](https://platform.minimaxi.com/) の例では、さらに次の設定も必要です。 `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2Aプロトコルを使用するリモートエージェントについては、 [レッスン11のA2Aサンプル](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

<strong>エージェントの実行</strong>

を使用すると、完全な応答を取得できます。到着した更新を順次受け取るには、 `agent.run()` を使用します。
を反復処理します。 `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

エージェントの各実行では、次のようなパラメーターをカスタマイズするオプションも指定できます。 `max_tokens` エージェントが使用する `tools` そのエージェントが呼び出せる `model` およびエージェントに使用される

ユーザーのタスクを完了するために、特定のモデルやツールが必要な場合に便利です。

<strong>ツール</strong>

ツールは、エージェントの定義時に指定できます。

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

エージェントの実行時にも指定できます。

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

<strong>エージェントセッション</strong>

を使用し、各実行で同じセッションを渡すことで、 `agent.create_session()` ターンをまたいだ会話の状態を維持できます。セッションなしで実行すると、後続の実行とコンテキストは共有されません。
また、後で使えるようにセッションをシリアル化して保存できます。
次のようにします。

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

その後、セッションをシリアル化して、後で使用できるように保存できます。

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

<strong>エージェントミドルウェア</strong>

エージェントは、ユーザーのタスクを完了するためにツールやLLMとやり取りします。特定のシナリオでは、こうしたやり取りの途中で処理を実行したり、追跡したりしたい場合があります。エージェントミドルウェアを使うと、次の方法でそれを実現できます。

<em>関数ミドルウェア</em>

このミドルウェアを使うと、エージェントと、エージェントが呼び出す関数との間でアクションを実行できます。/たとえば、関数呼び出しをログに記録したい場合に使用できます。

次のコードでは、 `next` によって、次のミドルウェアを呼び出すか、実際の関数を呼び出すかを決定します。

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

<em>チャットミドルウェア</em>

このミドルウェアを使うと、エージェントとLLMへのリクエストの間でアクションを実行したり、ログに記録したりできます。

ここには、AIサービスに送信される `messages` などの重要な情報が含まれます。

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

<strong>エージェントメモリ</strong>

「 [エージェントメモリのレッスン](../13-agent-memory/README.md)」では、メモリが重要な理由を学びました。
メモリがあればエージェントが伝えたことを覚えているため、同じことを繰り返し伝える必要がありません。
Microsoft Agent Frameworkは、メモリのための3つの構成要素を提供しており、それぞれが
前の構成要素を土台としています。3つすべてを一度に使う必要はありません。まずセッションから始め、
エージェントに必要になったら、ほかの構成要素を追加しましょう。

<em>セッションによる短期メモリ</em>

1つの <strong>セッション</strong> には、1つの会話の履歴が保存されます。エージェントが会話中に使うメモ帳のようなものです。
上の「エージェントセッション」セクションでセッションを学びました。

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

特別な設定は必要ありません。Agent Frameworkがセッション内にメッセージを保存します。
組み込みの <strong>履歴プロバイダー</strong> (（メッセージを読み込み、保存するコンポーネント）を)
使用します。これは `InMemoryHistoryProvider`と呼ばれます。このメモ帳はプログラムの実行中だけ保持されます。

<em>会話を後で保存する</em>

アプリの再起動後も会話を続けるには、セッションを保存して、再度読み込みます。
`to_dict()` を使うと、履歴を含むセッションを、JSONとして保存できるプレーンデータに変換できます。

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

復元されたセッションには以前のメッセージが残っているため、エージェントは「リスボン」と答えることができます。
実際のアプリでは通常、ローカルファイルではなく、ユーザーごとに保存したセッションをデータベースに保持します。
そのように保存します。

<em>コンテキストプロバイダーによる長期メモリ</em>

エージェントが、 <em>異なる</em> 会話をまたいで、
旅行者の好みの座席のような情報を覚えておくべき場合もあります。 <strong>コンテキストプロバイダー</strong> がこれを担います。これは、
Agent Frameworkが実行ごとに呼び出す2つのフックを持つ小さなクラスです。

• **`before_run`**: モデルの呼び出し前に実行されます。「この旅行者は窓側の席を好む」のように、エージェントが覚えておくべき情報を追加するために使います。

• **`after_run`**: モデルの応答後に実行されます。保存する価値のある新しい情報を見つけるために使います。

ここでは、1種類の好みを記憶する小さなプロバイダーを紹介します。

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

使用するには、プロバイダーを `as_agent()` に渡します。同じ `client` を、レッスンの
冒頭で作成したものを使ってください。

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

2回目の実行では新しいセッションが開始されるため、最初の会話を見ることはできません。それでもエージェントが窓側の席を提案するのは、
が保存済みの好みを `before_run` 指示に追加したからです。
セッションもこれまでどおり機能します。独自のものを指定しない限り、Agent Frameworkは組み込みの履歴プロバイダーを自動的に追加します。
そのため、セッションも引き続き使用できます。

この例では、すべてのユーザーの好みをメモリに保持しています。学習用としては問題ありません。
実際のアプリでは、ユーザーごとにデータベースへ保存するでしょう。すぐに使えるメモリサービスも同じ方法で組み込めます。
たとえば、オプションの `agent-framework-mem0` パッケージは (執筆時点では
プレリリース版で、) を提供します。これはメモリを `Mem0ContextProvider`に保存します。
[Mem0](../13-agent-memory/README.md#mem0).

<strong>エージェントの可観測性</strong>

信頼性と保守性に優れたエージェント型システムを構築するには、可観測性が重要です。MAFはOpenTelemetryと統合し、トレースやメトリックを提供して可観測性を高めます。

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

### ワークフロー

MAFは、タスクを完了するための事前定義された手順を提供するワークフローを備えており、各手順の構成要素としてAIエージェントを含めることができます。

ワークフローは、制御フローをより適切に管理できるさまざまなコンポーネントで構成されます。また、ワークフローでは <strong>マルチエージェントオーケストレーション</strong> と <strong>チェックポイント</strong> を使用して、ワークフローの状態を保存できます。

ワークフローの中核となるコンポーネントは次のとおりです。

<strong>エグゼキューター</strong>

エグゼキューターは入力メッセージを受け取り、割り当てられたタスクを実行して、出力メッセージを生成します。これによりワークフローが進み、より大きなタスクの完了に近づきます。エグゼキューターにはAIエージェントもカスタムロジックも使用できます。

<strong>エッジ</strong>

エッジは、ワークフロー内のメッセージの流れを定義するために使用します。次の種類があります。

<em>ダイレクトエッジ</em> - エグゼキューター間の単純な1対1の接続です。

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

<em>条件付きエッジ</em> - 特定の条件が満たされた後に有効になります。たとえば、ホテルの部屋が空いていない場合、エグゼキューターが別の選択肢を提案できます。

<em>スイッチケースエッジ</em> - 定義された条件に基づいて、メッセージを異なるエグゼキューターに振り分けます。たとえば、優先アクセス権を持つ旅行者のタスクを別のワークフローで処理する場合に使います。

<em>ファンアウトエッジ</em> - 1つのメッセージを複数の送信先に送ります。

<em>ファンインエッジ</em> - 異なるエグゼキューターから複数のメッセージを収集し、1つの送信先に送ります。

<strong>イベント</strong>

ワークフローの可観測性を高めるため、MAFには実行状況を示す次のような組み込みイベントがあります。

- `WorkflowStartedEvent`  - ワークフローの実行開始
- `WorkflowOutputEvent` - ワークフローが出力を生成
- `WorkflowErrorEvent` - ワークフローでエラーが発生
- `ExecutorInvokeEvent`  - エグゼキューターが処理を開始
- `ExecutorCompleteEvent`  - エグゼキューターが処理を完了
- `RequestInfoEvent` - リクエストが発行

## 高度なMAFパターン

上のセクションでは、Microsoft Agent Frameworkの主要概念を取り上げました。より複雑なエージェントを構築する際には、次の高度なパターンを検討してください。

- <strong>ミドルウェアの構成</strong>: 複数のミドルウェアハンドラーを連結し、 (ログ記録、認証、レート制限などを) 関数ミドルウェアとチャットミドルウェアを使って、エージェントの動作をきめ細かく制御します。
- <strong>ワークフローのチェックポイント</strong>: ワークフローのイベントとシリアル化を使って、長時間実行されるエージェントのプロセスを保存し、再開します。
- <strong>動的なツール選択</strong>: ツールの説明に対するRAGとMAFのツール登録を組み合わせ、各クエリに関連するツールのみを提示します。
- <strong>マルチエージェントの引き継ぎ</strong>: ワークフローのエッジと条件付きルーティングを使って、専門エージェント間の引き継ぎを調整します。

## LangChainエージェントのホスティング / Microsoft Foundry上のLangGraphエージェント

Microsoft Agent Framework は <strong>フレームワーク間で相互運用可能</strong> — MAF で作成したエージェントに限定されません。すでに次のものを使ってエージェントを構築している場合でも、 **LangChain** または **LangGraph**, それを **Microsoft Foundry ホステッド エージェント** として実行できます。Foundry がランタイム、セッション、スケーリング、ID、プロトコル エンドポイントを管理し、エージェントのロジックは LangGraph に残ります。

これは次の `langchain_azure_ai.agents.hosting` パッケージで実現します。このパッケージを使うと、コンパイル済みの LangGraph グラフを、Foundry ホステッド エージェントが使用するものと同じプロトコル上で公開できます。

**1. ホスティング用追加機能をインストールする:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

次の `hosting` 追加機能により、Foundry のプロトコル ライブラリがインストールされます。 `azure-ai-agentserver-responses` (OpenAI 互換の `/responses` エンドポイント) と `azure-ai-agentserver-invocations` (汎用の `/invocations` エンドポイント).

**2. ホスティング プロトコルを選択する:**

| プロトコル | ホスト クラス | エンドポイント | 使用する場面 |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI 互換のチャット、ストリーミング、応答履歴、会話のスレッド化が必要な場合。会話型エージェントに推奨されるデフォルトです。 |
| **Invocations** | `InvocationsHostServer` | `/invocations` | カスタム JSON 形式、Webhook 形式のエンドポイント、または会話以外の処理が必要な場合。 |

Foundry でのエージェント開発における主要な API は **Responses API なので**, ほとんどのエージェントでは、まず `ResponsesHostServer` を使用してください。

**3. 環境変数を設定する** (`az login` まず `DefaultAzureCredential` を設定して認証できるようにします):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

エージェントを後で Foundry のホステッド エージェントとして実行すると、プラットフォームが `FOUNDRY_PROJECT_ENDPOINT` を自動的に挿入します。

**4. Responses プロトコルで LangGraph エージェントを公開する:**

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

次のコマンドでローカル実行し `python main.py`、その後、次の宛先に Responses リクエストを送信します `http://localhost:8088/responses`.

**主な動作:**

- <strong>会話</strong>: クライアントは、次の値を渡して会話を続けます。 `previous_response_id` または `conversation` ID。グラフが LangGraph チェックポインターとともにコンパイルされている場合、Foundry は会話の状態をチェックポイント (本番環境では永続的なチェックポインターを使用してください。 `MemorySaver` ローカル テストにはこれで十分です).
- **Human-in-the-loop**: グラフで LangGraph の `interrupt()`, `ResponsesHostServer` が使用されている場合、保留中の中断を Responses の `function_call` / `mcp_approval_request` 項目として提示し、クライアントは対応する `function_call_output` / `mcp_approval_response`.
- **Foundry にデプロイする**: このローカル `ResponsesHostServer` 例は、それ単独では Foundry のデプロイ用テンプレートではありません。実際にデプロイするには、最新の [ホステッド エージェントのクイックスタート](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)を参照し、その LangChain の/LangGraph パスを選択して、保守されている [Foundry ホステッド エージェントのサンプル](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)を使用してください。デプロイには **Foundry Project Manager** ロールと、追加のプロジェクト前提条件が必要です。リソースをプロビジョニングする前に、テンプレートを確認してください。

この例の実行可能なローカル版は、 [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)にあります。Invocations プロトコル、カスタム リクエスト スキーマ、トラブルシューティングを含む LangGraph ホスティングの完全な手順については、次を参照してください。 [LangGraph エージェントを Foundry ホステッド エージェントとしてホストする](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## コード サンプル 

Microsoft Agent Framework のコード サンプルは、このリポジトリ内の `xx-python-agent-framework` および `xx-dotnet-agent-framework` ファイルにあります。

## Microsoft Agent Framework について、ほかに質問がありますか？

参加して [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ほかの学習者と交流したり、オフィスアワーに参加したり、AI エージェントについて質問したりしましょう。
## 前のレッスン

[AI エージェントのメモリ](../13-agent-memory/README.md)

## 次のレッスン

[コンピューター操作エージェントの構築 (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->