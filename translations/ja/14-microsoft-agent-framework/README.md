# Microsoft Agent Frameworkを探る

![Agent Framework](../../../translated_images/ja/lesson-14-thumbnail.90df0065b9d234ee.webp)

### はじめに

このレッスンでは、次の内容を学びます。

- Microsoft Agent Frameworkの理解：主な機能と価値  
- Microsoft Agent Frameworkの主要概念を探る
- 高度なMAFパターン：ワークフロー、ミドルウェア、メモリ

## 学習目標

このレッスンを終えると、次のことができるようになります。

- Microsoft Agent Frameworkを使用して、本番環境向けのAIエージェントを構築する
- Microsoft Agent Frameworkの中核機能を、エージェント型のユースケースに適用する
- ワークフロー、ミドルウェア、可観測性などの高度なパターンを使用する

## コードサンプル 

次のコードサンプルは、 [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) このリポジトリの `xx-python-agent-framework` と `xx-dotnet-agent-framework` ファイルにあります。

## Microsoft Agent Frameworkを理解する

![Frameworkの概要](../../../translated_images/ja/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) は、AIエージェントを構築するためのMicrosoftの統合フレームワークです。本番環境と研究環境の両方に見られる幅広いエージェント型ユースケースに対応できる柔軟性を備えており、次のような用途に利用できます。

- <strong>順次型のエージェントオーケストレーション</strong> 段階的なワークフローが必要なシナリオに適しています。
- <strong>並行オーケストレーション</strong> エージェントが同時にタスクを完了する必要があるシナリオに適しています。
- <strong>グループチャットオーケストレーション</strong> エージェントが1つのタスクで協力できるシナリオに適しています。
- <strong>ハンドオフオーケストレーション</strong> サブタスクが完了するたびに、エージェント間でタスクを引き継ぐシナリオに適しています。
- <strong>マグネティックオーケストレーション</strong> マネージャーエージェントがタスクリストを作成・変更し、サブエージェントがタスクを完了できるよう調整するシナリオに適しています。

本番環境でAIエージェントを提供するため、MAFには次の機能も含まれています。

- <strong>可観測性</strong> OpenTelemetryを利用することで、ツールの呼び出し、オーケストレーションの各ステップ、推論の流れなど、AIエージェントのあらゆる動作を追跡し、Microsoft Foundryのダッシュボードでパフォーマンスを監視できます。
- <strong>セキュリティ</strong> エージェントをMicrosoft Foundry上でネイティブにホストすることで、ロールベースのアクセス、プライベートデータの取り扱い、組み込みのコンテンツ安全対策などのセキュリティ制御を利用できます。
- <strong>永続性</strong> エージェントのスレッドとワークフローは一時停止、再開、エラーからの復旧が可能なため、長時間にわたる処理を実行できます。
- <strong>制御</strong> 人間による承認が必要なタスクを指定できるため、人間が関与するワークフローをサポートします。

Microsoft Agent Frameworkは、次の方法で相互運用性を実現することにも重点を置いています。

- <strong>クラウドに依存しない</strong> - エージェントは、コンテナー内、オンプレミス、および複数の異なるクラウドで実行できます。
- <strong>プロバイダーに依存しない</strong> - Azure OpenAIやOpenAIなど、お好みのSDKを使ってエージェントを作成できます。
- <strong>オープン標準との統合</strong> - エージェントは、Agent-to-Agentなどのプロトコルを利用して、(A2A) やModel Context Protocol（ (MCP) ）を介し、ほかのエージェントやツールを検出して利用できます。
- <strong>プラグインとコネクター</strong> - Microsoft Fabric、SharePoint、Pinecone、Qdrantなどのデータサービスやメモリサービスに接続できます。

これらの機能が、Microsoft Agent Frameworkの主要概念にどのように適用されるかを見ていきましょう。

Microsoft Agent Frameworkのコードはローカルで実行し、Microsoft Foundryにホストエージェントとしてデプロイするか、Foundryのプロンプトエージェントに接続できます。プロンプトエージェントを使う場合はFoundryがそのエージェントのオーケストレーションを実行します。ホストエージェントとしてデプロイする場合は、コードがオーケストレーションを担い、Foundryがホスティングを管理します。 [レッスン02の「Microsoftエージェントの種類の概要」を確認して、](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) フレームワークの選択と、ランタイムやホスティングの選択を区別してください。

## Microsoft Agent Frameworkの主要概念

### エージェント

![Agent Framework](../../../translated_images/ja/agent-components.410a06daf87b4fef.webp)

<strong>エージェントの作成</strong>

エージェントは、推論サービス (LLMプロバイダー)、AIエージェントが従う指示のセット、および割り当てられた
を定義して作成します。 `name`.
コースの依存関係をインストールし、Microsoft Foundryプロジェクトを構成してから、
を使用して [コースのセットアップガイド](../00-course-setup/README.md) を実行する前に、
これらの例を実行してください。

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

Agent Frameworkには、2種類のOpenAIクライアントも含まれています。違いは、呼び出す
APIにあります。

• **`OpenAIChatClient`**: このコースでエージェントやツールに使用する、新しいResponses APIを使用します。

• **`OpenAIChatCompletionClient`**: 既存の多くのアプリで今も使われている、古い「メッセージを送信して応答を受け取る」APIであるChat Completions APIを使用します。

このコースでは、どちらのクライアントもMicrosoft Foundryのモデルデプロイに接続します。次の値を渡します。
それらに `azure_endpoint` および `credential`を使用します。 `AZURE_OPENAI_ENDPOINT` と
`AZURE_OPENAI_DEPLOYMENT` 次の値を [コースのセットアップガイド](../00-course-setup/README.md):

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

どちらを選べばよいかわからない場合は、 `OpenAIChatClient`を選択してください。 `model` の値は
Foundryデプロイの名前なので、OpenAIのものではなく、
[Foundryモデルの廃止スケジュール](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
に従います。

OpenAI互換のChat Completionsエンドポイントを使用する場合は、ベースURLとモデルを指定します。
この [MiniMax](https://platform.minimaxi.com/) の例では、さらに `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2Aプロトコルを使用するリモートエージェントについては、 [レッスン11のA2Aサンプル](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

<strong>エージェントの実行</strong>

を使用すると、応答全体を取得できます。到着した更新を受け取るには、 `agent.run()` を使用します。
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

各エージェントの実行では、次のようなパラメーターをカスタマイズするオプションも指定できます。 `max_tokens` エージェントが使用する `tools` そのエージェントが呼び出せる `model` 、およびエージェント自体に使用する

これは、ユーザーのタスクを完了するために特定のモデルやツールが必要な場合に役立ちます。

<strong>ツール</strong>

エージェントの定義時にツールを指定できます。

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

を使用し、同じセッションを各実行に渡すことで、 `agent.create_session()` ターンをまたいで会話の状態を保持します。セッションなしで実行すると、コンテキストは後続の実行と共有され
ません。
その後、セッションをシリアル化して、後で使えるように保存できます。

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

セッションをシリアル化して、後で使えるように保存できます。

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

<strong>エージェントミドルウェア</strong>

エージェントは、ユーザーのタスクを完了するためにツールやLLMとやり取りします。状況によっては、こうしたやり取りの間に処理を実行したり、追跡したりしたい場合があります。エージェントミドルウェアを使うと、次の方法で実現できます。

<em>関数ミドルウェア</em>

このミドルウェアを使うと、エージェントと呼び出される関数/ツールの間で処理を実行できます。たとえば、関数呼び出しをログに記録する場合に使用できます。

以下のコードでは、 `next` 次のミドルウェアを呼び出すか、実際の関数を呼び出すかを指定します。

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

<em>チャットミドルウェア</em>

このミドルウェアを使うと、エージェントとLLMへのリクエストの間で処理を実行したり、ログを記録したりできます。

ここには、AIサービスに送信される `messages` などの重要な情報が含まれます。

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

<strong>エージェントメモリ</strong>

「 [エージェントメモリ」のレッスン](../13-agent-memory/README.md)では、メモリが重要な理由を学びました。
エージェントが伝えた内容を覚えておけるため、同じことを繰り返し伝える必要がなくなります。
Microsoft Agent Frameworkには、メモリを構成する3つの要素があります。それぞれ、
前の要素を基盤として構築されます。一度に3つすべてを使う必要はありません。セッションから始め、
エージェントに必要になったら、ほかの要素を追加してください。

<em>セッションによる短期記憶</em>

1つの会話の履歴を保持する <strong>セッション</strong> を、エージェントが会話中に使うメモ帳のようなものと考えてください。エージェントはそのメモ帳を
会話中に保持します。セッションについては、上の「エージェントセッション」セクションで説明しました。

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

特別な設定は必要ありません。Agent Frameworkは、組み込みの
履歴プロバイダー **を使用して、セッション内のメッセージを** (読み込み、保存するコンポーネントを)
呼び出します。 `InMemoryHistoryProvider`このメモ帳は、プログラムの実行中だけ保持されます。

<em>会話を後で使えるように保存する</em>

アプリの再起動後も会話を続けるには、セッションを保存して再度読み込みます。
`to_dict()` セッションとその履歴を、JSONとして保存できるプレーンデータに変換します。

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

復元されたセッションに以前のメッセージが残っているため、エージェントは「リスボン」と答えられます。
実際のアプリでは通常、ローカルファイルではなくデータベースに、
ユーザーごとに保存したセッションを保持します。

<em>コンテキストプロバイダーによる長期記憶</em>

たとえば、 <em>別の</em> 会話にまたがって、エージェントに覚えておいてほしい情報もあります。たとえば、
旅行者のお気に入りの座席です。 <strong>コンテキストプロバイダー</strong> がこれを処理します。Agent Frameworkが実行のたびに呼び出す
2つのフックを持つ小さなクラスです。

• **`before_run`**: モデルの呼び出し前に実行されます。「この旅行者は窓側の席を好む」のように、エージェントが覚えておくべき情報を追加するために使います。

• **`after_run`**: モデルの応答後に実行されます。保持する価値のある新しい情報を見つけるために使います。

ここでは、1種類の好みを記憶する簡単なプロバイダーを紹介します。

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

使用するには、プロバイダーを `as_agent()` に渡し、同じ `client` を使います。これは、レッスンの
冒頭で作成したものです。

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

2回目の実行では新しいセッションが開始されるため、最初の会話を見ることはできません。それでも
エージェントが窓側の席を提案するのは、 `before_run` 保存された好みが
指示に追加されたためです。セッションもこれまでどおり機能します。独自のプロバイダーを指定しない限り、Agent Frameworkは組み込みの
履歴プロバイダーを自動的に追加します。

この例では、すべてのユーザーの好みをメモリに保持していますが、学習用であれば問題ありません。
実際のアプリでは、データベースにユーザーごとに保存します。既成のメモリサービスも同じ方法で接続できます。
たとえば、オプションの `agent-framework-mem0` パッケージは、執筆時点では (プレリリース版で、
メモリを提供します。) この機能を提供し、 `Mem0ContextProvider`にメモリを保存します。
[Mem0](../13-agent-memory/README.md#mem0).

<strong>エージェントの可観測性</strong>

信頼性が高く保守しやすいエージェント型システムを構築するには、可観測性が重要です。MAFはOpenTelemetryと統合され、トレースやメトリックを提供して可観測性を高めます。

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

MAFでは、タスクを完了するための事前定義された手順をワークフローとして提供し、その手順の構成要素としてAIエージェントを組み込めます。

ワークフローは、制御フローをより適切に管理するためのさまざまなコンポーネントで構成されます。また、ワークフローでは <strong>マルチエージェントオーケストレーション</strong> と <strong>チェックポイント機能</strong> を利用して、ワークフローの状態を保存できます。

ワークフローの主要コンポーネントは次のとおりです。

<strong>エグゼキューター</strong>

エグゼキューターは入力メッセージを受け取り、割り当てられたタスクを実行してから、出力メッセージを生成します。これによりワークフローが進み、大きなタスクの完了に近づきます。エグゼキューターには、AIエージェントまたはカスタムロジックを使用できます。

<strong>エッジ</strong>

エッジは、ワークフロー内のメッセージの流れを定義します。次の種類があります。

<em>ダイレクトエッジ</em> - エグゼキューター間のシンプルな1対1の接続です。

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

<em>条件付きエッジ</em> - 特定の条件が満たされた後に有効になります。たとえば、ホテルの部屋が空いていない場合、エグゼキューターがほかの選択肢を提案できます。

*Switch-caseエッジ* - 定義された条件に基づいて、メッセージを異なるエグゼキューターに振り分けます。たとえば、優先アクセス権を持つ旅行者のタスクを、別のワークフローで処理できます。

<em>ファンアウトエッジ</em> - 1つのメッセージを複数の宛先に送信します。

<em>ファンインエッジ</em> - 異なるエグゼキューターから複数のメッセージを集め、1つの宛先に送信します。

<strong>イベント</strong>

各 `event.type` で `WorkflowEvent` を確認すると、何が起きたかを把握できます。

- `started` - ワークフローの実行が開始される
- `output` - ワークフローが出力を生成する `event.data`
- `failed` - ワークフローがエラーで終了する
- `executor_invoked` - エグゼキューターが処理を開始する
- `executor_completed` - エグゼキューターが処理を完了する
- `request_info` - エグゼキューターが入力を要求する。 `event.request_id` を使って回答を送信します。

## 高度なMAFパターン

上のセクションでは、Microsoft Agent Frameworkの主要概念を説明しました。より複雑なエージェントを構築する際に検討できる、高度なパターンをいくつか紹介します。

- <strong>ミドルウェアの構成</strong>: 複数のミドルウェアハンドラーを連結し、 (ロギング、認証、レート制限) などを、関数ミドルウェアとチャットミドルウェアで組み合わせて、エージェントの動作を細かく制御します。
- <strong>ワークフローのチェックポイント</strong>: ワークフローイベントとシリアル化を使って、長時間実行されるエージェント処理を保存・再開します。
- <strong>動的なツール選択</strong>: ツールの説明に対するRAGとMAFのツール登録を組み合わせ、クエリごとに関連するツールだけを提示します。
- <strong>マルチエージェントのハンドオフ</strong>: ワークフローのエッジと条件付きルーティングを使って、専門エージェント間の引き継ぎをオーケストレーションします。

## LangChainエージェントのホスティング / Microsoft Foundry上のLangGraphエージェント

Microsoft Agent Framework は <strong>フレームワーク間で相互運用可能</strong> です。MAF で作成されたエージェントだけに限定されません。すでにエージェントを構築していて **LangChain** または **LangGraph**, いる場合は、 **Microsoft Foundry のホステッド エージェント** として実行できます。Foundry がランタイム、セッション、スケーリング、ID、プロトコルのエンドポイントを管理し、エージェントのロジックは LangGraph に残ります。

これは `langchain_azure_ai.agents.hosting` パッケージを使って行います。このパッケージを使うと、コンパイル済みの LangGraph グラフを、Foundry のホステッド エージェントが使用するものと同じプロトコルで公開できます。

**1. ホスティング用の追加パッケージをインストールする:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

この `hosting` 追加パッケージは Foundry のプロトコル ライブラリをインストールします。 `azure-ai-agentserver-responses` (OpenAI 互換の `/responses` エンドポイント) と `azure-ai-agentserver-invocations` (汎用の `/invocations` エンドポイント).

**2. ホスティング プロトコルを選択する:**

| プロトコル | ホスト クラス | エンドポイント | 用途 |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI 互換のチャット、ストリーミング、応答履歴、会話のスレッド管理が必要な場合。会話型エージェントに推奨される既定の選択肢です。 |
| **Invocations** | `InvocationsHostServer` | `/invocations` | カスタム JSON 形式、Webhook スタイルのエンドポイント、または会話型ではない処理が必要な場合。 |

この **Responses API は Foundry でエージェントを開発する際の主要な API であるため**, ほとんどのエージェントでは、まず `ResponsesHostServer` を使用してください。

**3. 環境変数を設定する** (`az login` まず `DefaultAzureCredential` 認証できるようにします):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

エージェントを後で Foundry のホステッド エージェントとして実行すると、プラットフォームが `FOUNDRY_PROJECT_ENDPOINT` 自動的に挿入します。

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

次のコマンドでローカルに実行し、 `python main.py`の後、 `http://localhost:8088/responses`.

**主な動作:**

- <strong>会話</strong>: クライアントは、 `previous_response_id` または `conversation` ID を渡して会話を続けます。グラフが LangGraph のチェックポインターを使ってコンパイルされている場合、Foundry はチェックポイントに会話状態を紐付けます。 (本番環境では永続的なチェックポインターを使用してください。 `MemorySaver` はローカル テストに適しています).
- **Human-in-the-loop**: グラフで LangGraph の `interrupt()`, `ResponsesHostServer` 保留中の割り込みを Responses の `function_call` / `mcp_approval_request` 項目として公開し、クライアントは対応する `function_call_output` / `mcp_approval_response`.
- **Foundry にデプロイする**: このローカル `ResponsesHostServer` サンプルは、それ単体では Foundry のデプロイ用テンプレートではありません。実際にデプロイするには、最新の [ホステッド エージェントのクイックスタート](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)を参照し、LangChain の/LangGraph の手順を選択して、保守されている [Foundry ホステッド エージェントのサンプル](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)を使用してください。デプロイには **Foundry Project Manager** ロールと、その他のプロジェクト要件が必要です。リソースをプロビジョニングする前にテンプレートを確認してください。

このサンプルの実行可能なローカル版は、 [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)にあります。Invocations プロトコル、カスタム リクエスト スキーマ、トラブルシューティングを含む LangGraph ホスティングの詳しい手順については、 [LangGraph エージェントを Foundry のホステッド エージェントとしてホストする](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## コード サンプル 

Microsoft Agent Framework のコード サンプルは、このリポジトリの `xx-python-agent-framework` および `xx-dotnet-agent-framework` ファイルにあります。

## Microsoft Agent Framework について、ほかに質問はありますか？

ぜひご参加ください： [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 他の学習者と交流したり、オフィスアワーに参加したり、AI エージェントに関する質問への回答を得たりできます。
## 前のレッスン

[AI エージェントのメモリ](../13-agent-memory/README.md)

## 次のレッスン

[コンピューター操作エージェントの構築 (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->