# Microsoft Agent Frameworkを探る

![Agent Framework](../../../translated_images/ja/lesson-14-thumbnail.90df0065b9d234ee.webp)

### はじめに

このレッスンでは、以下の内容を扱います。

- Microsoft Agent Frameworkの理解：主な機能と価値  
- Microsoft Agent Frameworkの主要な概念
- MAFの高度なパターン：ワークフロー、ミドルウェア、メモリ

## 学習目標

このレッスンを修了すると、次のことができるようになります。

- Microsoft Agent Frameworkを使用して本番環境に対応したAIエージェントを構築する
- Microsoft Agent Frameworkの主要機能をエージェントを活用するユースケースに適用する
- ワークフロー、ミドルウェア、オブザーバビリティなどの高度なパターンを使用する

## コードサンプル 

対象： [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) のコードサンプルは、このリポジトリ内の `xx-python-agent-framework` および `xx-dotnet-agent-framework` ファイルにあります。

## Microsoft Agent Frameworkを理解する

![フレームワークの概要](../../../translated_images/ja/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) は、AIエージェントを構築するためのMicrosoftの統合フレームワークです。本番環境と研究環境の両方で見られる、以下のような多様なエージェントのユースケースに柔軟に対応できます。

- <strong>順次エージェントオーケストレーション</strong> 段階的なワークフローが必要なシナリオで使用します。
- <strong>並行オーケストレーション</strong> エージェントが同時にタスクを完了する必要があるシナリオで使用します。
- <strong>グループチャットオーケストレーション</strong> エージェントが1つのタスクで協力できるシナリオで使用します。
- <strong>ハンドオフオーケストレーション</strong> サブタスクが完了するたびにエージェント間でタスクを引き継ぐシナリオで使用します。
- <strong>マグネティックオーケストレーション</strong> マネージャーエージェントがタスクリストを作成・変更し、タスクを完了するためにサブエージェントを調整するシナリオで使用します。

MAFには、AIエージェントを本番環境で提供するための次の機能も含まれています。

- <strong>オブザーバビリティ</strong> OpenTelemetryを使用して、ツールの呼び出し、オーケストレーションのステップ、推論フローなど、AIエージェントのあらゆるアクションを把握し、Microsoft Foundryのダッシュボードでパフォーマンスを監視できます。
- <strong>セキュリティ</strong> ロールベースのアクセス、プライベートデータの取り扱い、組み込みのコンテンツ安全対策などのセキュリティ制御を備えたMicrosoft Foundry上で、エージェントをネイティブにホストできます。
- <strong>耐久性</strong> エージェントのスレッドとワークフローは一時停止、再開、エラーからの回復が可能なため、長時間実行されるプロセスに対応できます。
- <strong>制御</strong> タスクに人間の承認が必要であることを示す、人間参加型のワークフローをサポートしています。

Microsoft Agent Frameworkは、次のような相互運用性にも重点を置いています。

- <strong>クラウド非依存</strong> エージェントはコンテナー、オンプレミス、複数の異なるクラウドで実行できます。
- <strong>プロバイダー非依存</strong> Azure OpenAIやOpenAIなど、任意のSDKを使用してエージェントを作成できます。
- <strong>オープン標準の統合</strong> エージェントはAgent-to-Agent(A2A) やModel Context Protocol (MCP) などのプロトコルを使用して、他のエージェントやツールを検出し、利用できます。
- <strong>プラグインとコネクター</strong> Microsoft Fabric、SharePoint、Pinecone、Qdrantなどのデータサービスやメモリサービスに接続できます。

これらの機能がMicrosoft Agent Frameworkの主要な概念にどのように適用されるかを見てみましょう。

Microsoft Agent Frameworkのコードは、ローカルで実行したり、ホスト型エージェントとしてMicrosoft Foundryにデプロイしたり、Foundryのプロンプトエージェントに接続したりできます。プロンプトエージェントを使用する場合はFoundryがそのエージェントのオーケストレーションを実行し、ホスト型エージェントをデプロイする場合はコードがオーケストレーションを担い、Foundryがホスティングを管理します。 [レッスン02のMicrosoftエージェントの種類の概要](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) を確認し、フレームワークの選択とランタイムおよびホスティングの選択を分けて考えましょう。

## Microsoft Agent Frameworkの主要な概念

### エージェント

![Agent Framework](../../../translated_images/ja/agent-components.410a06daf87b4fef.webp)

<strong>エージェントの作成</strong>

エージェントは、推論サービス (LLMプロバイダー)、
AIエージェントが従う一連の指示、および割り当てる次の項目を定義して作成します： `name`.
これらの例を実行する前に、コースの依存関係をインストールし、Microsoft Foundryプロジェクトを構成してください。
手順は [コースのセットアップガイド](../00-course-setup/README.md) を参照してから、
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

スタンドアロンのAzure OpenAIエンドポイントについては、 [レッスン2のAzure OpenAIサンプルを参照してください](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
OpenAIも使用する場合は、次の値を設定してください： `OPENAI_API_KEY` 環境内で設定します。 `OpenAIChatClient`
はResponses APIを使用し、 `OpenAIChatCompletionClient` はChat Completions APIを使用します。

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI互換のChat Completionsエンドポイントでは、ベースURLとモデルを指定します。
この [MiniMax](https://platform.minimaxi.com/) の例には、次の項目も必要です： `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2Aプロトコルを使用するリモートエージェントについては、 [レッスン11のA2Aサンプルを参照してください](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

<strong>エージェントの実行</strong>

完全な応答を取得するには、 `agent.run()` を使用します。更新を到着次第受け取るには、
次の項目を反復処理します： `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

各エージェント実行には、エージェントが使用する `max_tokens` 、エージェントが呼び出せる `tools` 、さらにはエージェントに使用する `model` 自体などのパラメーターをカスタマイズするオプションを指定できます。

これは、ユーザーのタスクを完了するために特定のモデルやツールが必要な場合に役立ちます。

<strong>ツール</strong>

ツールはエージェントの定義時に定義できます。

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

また、エージェントの実行時にも定義できます。

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

<strong>エージェントセッション</strong>

次の項目を使用し、 `agent.create_session()` 同じセッションを各実行に渡すことで、
ターン間で会話の状態を維持できます。セッションを指定しない実行では、
後続の実行とコンテキストが共有されません。

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

その後、セッションをシリアル化して保存し、後で使用できます。

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

<strong>エージェントミドルウェア</strong>

エージェントはユーザーのタスクを完了するために、ツールやLLMとやり取りします。状況によっては、これらのやり取りの間に処理を実行したり追跡したりする必要があります。エージェントミドルウェアでは、次の方法でこれを実現できます。

<em>関数ミドルウェア</em>

このミドルウェアを使用すると、エージェントと、呼び出し先の関数/ツールとの間でアクションを実行できます。例えば、関数呼び出しをログに記録したい場合に使用します。

以下のコードでは、 `next` が、次のミドルウェアと実際の関数のどちらを呼び出すかを決定します。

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

このミドルウェアを使用すると、エージェントとLLMへのリクエストとの間でアクションを実行したり、ログに記録したりできます。

ここには、次のような重要な情報が含まれます： `messages` これらはAIサービスに送信されます。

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

次のレッスンで説明したように、 `Agentic Memory` メモリはエージェントがさまざまなコンテキストで動作するための重要な要素です。MAFには、いくつかの異なる種類のメモリがあります。

<em>インメモリストレージ</em>

アプリケーションの実行中にセッション内に保存されるメモリです。

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

<em>永続メッセージ</em>

異なるセッション間で会話履歴を保存する際に使用するメモリです。次の項目を使用して定義します： `chat_message_store_factory` :

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

<em>動的メモリ</em>

エージェントの実行前にコンテキストに追加されるメモリです。このメモリはmem0などの外部サービスに保存できます。

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

<strong>エージェントのオブザーバビリティ</strong>

オブザーバビリティは、信頼性と保守性の高いエージェントシステムの構築に重要です。MAFはOpenTelemetryと統合され、オブザーバビリティを高めるためのトレースとメーターを提供します。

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

MAFは、タスクを完了するための定義済みステップで構成され、各ステップのコンポーネントとしてAIエージェントを含むワークフローを提供します。

ワークフローは、より適切な制御フローを実現するさまざまなコンポーネントで構成されます。また、ワークフローでは <strong>マルチエージェントオーケストレーション</strong> と <strong>チェックポイント</strong> によるワークフロー状態の保存が可能です。

ワークフローの主要なコンポーネントは次のとおりです。

<strong>エグゼキューター</strong>

エグゼキューターは入力メッセージを受け取り、割り当てられたタスクを実行して、出力メッセージを生成します。これにより、より大きなタスクの完了に向けてワークフローが進みます。エグゼキューターにはAIエージェントまたはカスタムロジックを使用できます。

<strong>エッジ</strong>

エッジは、ワークフロー内のメッセージの流れを定義するために使用します。次の種類があります。

<em>直接エッジ</em> エグゼキューター間の単純な1対1の接続です。

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

<em>条件付きエッジ</em> 特定の条件が満たされると有効になります。例えば、ホテルの部屋が空いていない場合に、エグゼキューターが別の選択肢を提案できます。

<em>スイッチケースエッジ</em> 定義された条件に基づいて、メッセージを異なるエグゼキューターに振り分けます。例えば、旅行者に優先アクセス権がある場合、そのタスクを別のワークフローで処理できます。

<em>ファンアウトエッジ</em> 1つのメッセージを複数の宛先に送信します。

<em>ファンインエッジ</em> 異なるエグゼキューターからの複数のメッセージを収集し、1つの宛先に送信します。

<strong>イベント</strong>

MAFはワークフローのオブザーバビリティを高めるため、次のような実行時の組み込みイベントを提供します。

- `WorkflowStartedEvent`  ワークフローの実行開始
- `WorkflowOutputEvent` ワークフローによる出力の生成
- `WorkflowErrorEvent` ワークフローでのエラー発生
- `ExecutorInvokeEvent`  エグゼキューターによる処理の開始
- `ExecutorCompleteEvent`  エグゼキューターによる処理の完了
- `RequestInfoEvent` リクエストの発行

## MAFの高度なパターン

上記のセクションでは、Microsoft Agent Frameworkの主要な概念を説明しました。より複雑なエージェントを構築する際には、次の高度なパターンを検討してください。

- <strong>ミドルウェアの組み合わせ</strong>: 複数のミドルウェアハンドラーを連結し (ログ記録、認証、レート制限) 、関数ミドルウェアとチャットミドルウェアを使用してエージェントの動作をきめ細かく制御します。
- <strong>ワークフローのチェックポイント</strong>: ワークフローイベントとシリアル化を使用して、長時間実行されるエージェントプロセスを保存・再開します。
- <strong>動的なツール選択</strong>: ツールの説明を対象としたRAGとMAFのツール登録を組み合わせ、クエリごとに関連するツールだけを提示します。
- <strong>マルチエージェントハンドオフ</strong>: ワークフローエッジと条件付きルーティングを使用して、専門化されたエージェント間の引き継ぎをオーケストレーションします。

## LangChain / LangGraphエージェントをMicrosoft Foundryでホストする

Microsoft Agent Frameworkには <strong>フレームワーク間の相互運用性</strong> があり、MAFで作成されたエージェントに限定されません。すでに **LangChain** または **LangGraph**, で構築したエージェントがある場合は、それを **Microsoft Foundryのホスト型エージェント** として実行できます。これにより、エージェントのロジックをLangGraphに残したまま、Foundryがランタイム、セッション、スケーリング、ID、プロトコルエンドポイントを管理します。

これは次のパッケージを使用して行います： `langchain_azure_ai.agents.hosting` このパッケージは、Foundryのホスト型エージェントが使用するものと同じプロトコルで、コンパイル済みのLangGraphグラフを公開します。

**1. ホスティング用の追加依存関係をインストールする:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

次の `hosting` 追加依存関係によって、Foundryのプロトコルライブラリがインストールされます： `azure-ai-agentserver-responses` (OpenAI互換の `/responses` エンドポイント) および `azure-ai-agentserver-invocations` (汎用の `/invocations` エンドポイント).

**2. ホスティングプロトコルを選択する:**

| プロトコル | ホストクラス | エンドポイント | 使用する場面 |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI互換のチャット、ストリーミング、応答履歴、会話のスレッド管理が必要な場合。会話型エージェントの推奨デフォルトです。 |
| **Invocations** | `InvocationsHostServer` | `/invocations` | カスタムのJSON形式、Webhook形式のエンドポイント、または非会話型の処理が必要な場合。 |

次の理由により、 **Responses APIはFoundryでのエージェント型開発における主要なAPIであるため**, 、ほとんどのエージェントでは `ResponsesHostServer` から始めてください。

**3. 環境変数を構成する** (`az login` を先に設定し、 `DefaultAzureCredential` が認証できるようにします):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

後でエージェントをFoundryのホスト型エージェントとして実行すると、プラットフォームが次の値を `FOUNDRY_PROJECT_ENDPOINT` 自動的に注入します。

**4. ResponsesプロトコルでLangGraphエージェントを公開する:**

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

次のコマンドでローカル実行し、 `python main.py`、次の宛先にResponsesリクエストを送信します： `http://localhost:8088/responses`.

**主な動作:**

- <strong>会話</strong>: クライアントは次の項目、 `previous_response_id` または次の `conversation` IDを渡して会話を続行します。グラフがLangGraphのチェックポインターを使用してコンパイルされている場合、Foundryは会話の状態をチェックポイントに関連付けます (本番環境では永続的なチェックポインターを使用してください。 `MemorySaver` はローカルテストに適しています).
- <strong>人間参加型</strong>: グラフがLangGraphの次の機能を使用している場合、 `interrupt()`, `ResponsesHostServer` は保留中の割り込みをResponsesの次の項目として公開し、 `function_call` / `mcp_approval_request` クライアントは対応する次の項目を使って再開します： `function_call_output` / `mcp_approval_response`.
- **Foundryへのデプロイ**: このローカルの `ResponsesHostServer` 例は、それ自体がFoundryのデプロイテンプレートではありません。実際のデプロイでは、最新の [ホスト型エージェントのクイックスタート](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)に従い、LangChain/LangGraphのパスを選択して、保守されている [Foundryホスト型エージェントのサンプル](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)を使用してください。デプロイには **Foundry Project Manager** ロールと追加のプロジェクト前提条件が必要です。リソースをプロビジョニングする前にテンプレートを確認してください。

この例の実行可能なローカル版は [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)。Invocations プロトコル、カスタムリクエストスキーマ、トラブルシューティングを含む LangGraph のホスティングの詳細な手順については、 [LangGraph エージェントを Foundry ホステッドエージェントとしてホストする](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## コードサンプル 

Microsoft Agent Framework のコードサンプルは、このリポジトリ内の `xx-python-agent-framework` および `xx-dotnet-agent-framework` のファイルにあります。

## Microsoft Agent Framework について、ほかに質問はありますか？

参加して [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 他の学習者と交流したり、オフィスアワーに参加したり、AIエージェントに関する質問への回答を得たりしましょう。
## 前のレッスン

[AIエージェントのメモリ](../13-agent-memory/README.md)

## 次のレッスン

[コンピューター操作エージェントの構築 (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->