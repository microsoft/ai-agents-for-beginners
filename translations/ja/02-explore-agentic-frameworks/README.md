[![AIエージェントフレームワークを探る](../../../translated_images/ja/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(上の画像をクリックすると、このレッスンの動画を視聴できます)_

# AIエージェントフレームワークを探る

AIエージェントフレームワークは、AIエージェントの作成、デプロイ、管理を簡素化するために設計されたソフトウェアプラットフォームです。これらのフレームワークは、複雑なAIシステムの開発を効率化する、事前構築済みのコンポーネント、抽象化、ツールを開発者に提供します。

これらのフレームワークは、AIエージェント開発における一般的な課題に標準化された方法で対応することで、開発者がアプリケーション固有の部分に集中できるよう支援します。AIシステムの構築における拡張性、アクセシビリティ、効率性を高めます。

## はじめに 

このレッスンでは、以下の内容を取り上げます。

- AIエージェントフレームワークとは何か。また、開発者はこれを使って何を実現できるのか。
- チームはこれらをどのように活用して、エージェントの機能をすばやくプロトタイプ化し、反復的に改善できるのか。
- Microsoftが作成したフレームワークとツールの違いは何か (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> と <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- 既存のAzureエコシステムのツールを直接統合できますか。それとも、単独で動作するソリューションが必要ですか。
- Microsoft Foundry Agent Serviceとは何か。また、どのように役立つのか。
- どのMicrosoftエージェントタイプがニーズに合うのか。また、Microsoft Copilotハーネスの (プレビューによって) ランタイムはどのように変わるのか。

## 学習目標

このレッスンの目標は、以下を理解できるようになることです。

- AI開発におけるAIエージェントフレームワークの役割。
- AIエージェントフレームワークを活用して、インテリジェントエージェントを構築する方法。
- AIエージェントフレームワークによって実現できる主な機能。
- Microsoft Agent FrameworkとMicrosoft Foundry Agent Serviceの違い。
- オーケストレーションとランタイムを誰が所有するかに基づいてMicrosoftのエージェントタイプを選ぶ方法と、エージェントタイプとMicrosoft Copilotハーネスを区別する方法 (プレビュー).

## AIエージェントフレームワークとは何か。また、開発者はこれを使って何ができるのか。

従来のAIフレームワークを使うと、次のような方法でAIをアプリに統合し、アプリを改善できます。

- <strong>パーソナライズ</strong>: AIはユーザーの行動や好みを分析し、パーソナライズされたおすすめ、コンテンツ、体験を提供できます。
例：Netflixなどのストリーミングサービスは、視聴履歴に基づいて映画や番組を提案し、ユーザーの利用促進と満足度向上につなげています。
- <strong>自動化と効率化</strong>: AIは反復的なタスクを自動化し、ワークフローを効率化して、運用効率を高めることができます。
例：カスタマーサービスアプリでは、AI搭載のチャットボットがよくある問い合わせに対応することで、応答時間を短縮し、より複雑な問題に人間の担当者が対応できるようにしています。
- <strong>ユーザーエクスペリエンスの向上</strong>: AIは、音声認識、自然言語処理、予測入力などのインテリジェントな機能を提供することで、ユーザーエクスペリエンス全体を向上させることができます。
例：SiriやGoogle Assistantなどのバーチャルアシスタントは、AIを使って音声コマンドを理解し、応答するため、ユーザーはデバイスをより簡単に操作できます。

### どれも素晴らしいですね。それなら、なぜAIエージェントフレームワークが必要なのでしょうか。

AIエージェントフレームワークは、単なるAIフレームワーク以上のものです。ユーザー、他のエージェント、環境とやり取りし、特定の目標を達成できるインテリジェントエージェントの作成を可能にするよう設計されています。これらのエージェントは、自律的に動作し、意思決定を行い、状況の変化に適応できます。AIエージェントフレームワークによって実現できる主な機能を見てみましょう。

- <strong>エージェント間の連携と協調</strong>: 複数のAIエージェントを作成し、連携、通信、協調して複雑なタスクを解決できるようにします。
- <strong>タスクの自動化と管理</strong>: 複数のステップから成るワークフローの自動化、タスクの委任、エージェント間の動的なタスク管理を可能にする仕組みを提供します。
- <strong>コンテキストの理解と適応</strong>: エージェントがコンテキストを理解し、変化する環境に適応し、リアルタイムの情報に基づいて意思決定できるようにします。

つまり、エージェントを使うと、より多くのことを実現し、自動化を次のレベルへ引き上げ、環境に適応してそこから学習できる、よりインテリジェントなシステムを作成できます。

## エージェントの機能をすばやくプロトタイプ化し、反復的に改善するには？

この分野は急速に進化していますが、ほとんどのAIエージェントフレームワークに共通する要素がいくつかあり、すばやいプロトタイプ作成と反復的な改善に役立ちます。具体的には、モジュール型コンポーネント、協調ツール、リアルタイム学習です。詳しく見てみましょう。

- <strong>モジュール型コンポーネントを使う</strong>: AI SDKには、AIやメモリのコネクタ、自然言語やコードプラグインを使った関数呼び出し、プロンプトテンプレートなどの事前構築済みコンポーネントが用意されています。
- <strong>協調ツールを活用する</strong>: 特定の役割とタスクを持つエージェントを設計し、協調するワークフローをテストして改良できるようにします。
- <strong>リアルタイムで学習する</strong>: エージェントがやり取りから学習し、動的に動作を調整するフィードバックループを実装します。

### モジュール型コンポーネントを使う

Microsoft Agent FrameworkなどのSDKには、AIコネクタ、ツール定義、エージェント管理などの事前構築済みコンポーネントが用意されています。

<strong>チームでの活用方法</strong>: チームはこれらのコンポーネントをすばやく組み合わせて、ゼロから始めることなく機能するプロトタイプを作成できるため、迅速な実験と反復が可能になります。

<strong>実際の仕組み</strong>: 事前構築済みのパーサーでユーザー入力から情報を抽出し、メモリモジュールでデータを保存・取得し、プロンプトジェネレーターでユーザーとやり取りできます。これらのコンポーネントをゼロから構築する必要はありません。

<strong>コード例</strong>. Microsoft Agent Frameworkを使って、次の例のように、 `FoundryChatClient` ツール呼び出しを使ってモデルにユーザー入力への応答を生成させる方法を見てみましょう。

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

この例からわかるように、事前構築済みのパーサーを活用して、航空券の予約リクエストから出発地、目的地、日付などの重要な情報を抽出できます。このモジュール型のアプローチにより、高レベルのロジックに集中できます。

### 協調ツールを活用する

Microsoft Agent Frameworkなどのフレームワークを使うと、連携して動作する複数のエージェントを作成できます。

<strong>チームでの活用方法</strong>: チームは特定の役割とタスクを持つエージェントを設計し、協調するワークフローをテストして改良することで、システム全体の効率を高められます。

<strong>実際の仕組み</strong>: データ取得、分析、意思決定など、それぞれが専門機能を持つエージェントのチームを作成できます。エージェント同士が通信して情報を共有し、ユーザーの質問への回答やタスクの完了など、共通の目標を達成できます。

**コード例 (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

前のコードからわかるように、複数のエージェントが連携してデータを分析するタスクを作成できます。各エージェントが特定の機能を実行し、エージェントを協調させてタスクを実行することで、期待する結果を達成します。専門的な役割を持つ専用エージェントを作成すれば、タスクの効率とパフォーマンスを高められます。

### リアルタイムで学習する

高度なフレームワークは、コンテキストをリアルタイムで理解し、適応する機能を提供します。

<strong>チームでの活用方法</strong>: チームは、エージェントがやり取りから学習し、動的に動作を調整するフィードバックループを実装できます。これにより、機能を継続的に改善し、洗練させることができます。

<strong>実際の仕組み</strong>: エージェントは、ユーザーのフィードバック、環境データ、タスクの結果を分析し、ナレッジベースを更新したり、意思決定アルゴリズムを調整したり、時間とともにパフォーマンスを向上させたりできます。この反復的な学習プロセスにより、エージェントは状況の変化やユーザーの好みに適応し、システム全体の有効性を高めます。

## Microsoft Agent FrameworkとMicrosoft Foundry Agent Serviceの違いは何か。

これらのアプローチを比較する方法はさまざまですが、設計、機能、対象となるユースケースに関する主な違いを見てみましょう。

## Microsoft Agent Framework (MAF)

Microsoft Agent Frameworkは、エージェントや複数エージェントのワークフローを構築するためのSDKを提供します。 `FoundryChatClient` を使うと、アプリケーションをFoundryプロジェクト内のモデルデプロイメントに接続できます。Foundryが管理するエージェントを作成または公開するものではありません。コードとツールは呼び出し元のプロセスで実行され、Azure IDによってキーを使わずにアクセスできます。

<strong>ユースケース</strong>: ツールの利用、複数ステップのワークフロー、エンタープライズ統合シナリオに対応する、本番環境対応のAIエージェントを構築する。

Microsoft Agent Frameworkの重要な基本概念をいくつか紹介します。

- <strong>エージェント</strong>. `FoundryChatClient` はモデルクライアントです。次を呼び出すと、 `provider.as_agent()` アプリケーション内にAgent Frameworkエージェントが作成され、名前、指示、ツールが設定されます。エージェントは次のことができます。
  - **ユーザーメッセージを処理し、** Foundryプロジェクト内のモデルデプロイメントを使用して応答を生成します。
  - **ツールを呼び出し、** 会話のコンテキストに基づいて自動的に実行します。
  - **会話を続け、** アプリケーションが同じスレッドを再利用したときに、その会話を引き継ぎます。

  エージェントの作成方法を示すコードスニペットは次のとおりです。

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- <strong>ツール</strong>. このフレームワークでは、エージェントが自動的に呼び出せるツールをPython関数として定義できます。エージェントの作成時にツールを登録します。

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- <strong>複数エージェントの協調</strong>. 異なる専門分野を持つ複数のエージェントを作成し、その作業を協調させることができます。

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Azure IDの統合**. このフレームワークは、 `AzureCliCredential` (または `DefaultAzureCredential`) を使って安全なキーレス認証を行うため、APIキーを直接管理する必要がありません。

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (以前のAzure AI Agent Service) は、エージェントの構築、デプロイ、拡張に対応するマネージドプラットフォームです。プロンプトエージェント、音声ベースのプロンプトエージェント、ホステッドエージェントをサポートし、Microsoft Foundryの対応モデルとツールを利用できます。

FoundryはID管理、スケーリング、オブザーバビリティを提供します。エージェントタイプによって、オーケストレーションをFoundryが管理するか、独自のエージェントコードを実行するかが決まります。

メインのPythonノートブックは、エージェントをカーネル内で実行し、プロジェクトのResponses APIにリクエストを送信します。代わりにFoundryでエージェントを実行するには、マネージドプロンプトエージェントを作成するか、フレームワークのコードをホステッドエージェントとしてデプロイします。

### マネージドプロンプトエージェントを作成する

次のものとは異なり、 `provider.as_agent()`, `project.agents.create_version()` プロジェクトにバージョン管理された定義を保存します。この例では、 [コースのセットアップ](../00-course-setup/README.md)の構成を使用します。同じ会話の中でメニューアシスタントに2つの質問をし、最後に作成した会話とバージョンを削除します。

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Microsoft Copilotハーネスでプロンプトエージェントを作成する (プレビュー)

ハーネスは、 <strong>新しいプロンプトエージェント</strong>, 向けのオプションのランタイムであり、別のエージェントタイプではありません。 [ハーネスの作成と呼び出しのサンプル](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) を、 [コースのセットアップ](../00-course-setup/README.md)を完了した後に、リポジトリのルートから実行します。このサンプルは、 `.env`のプロジェクトエンドポイントとモデルデプロイメントを使用し、一意の名前を持つプロンプトエージェントを作成して、エージェント専用のResponsesクライアント経由で呼び出した後、会話とエージェントを削除します。

このサンプルでは、ハーネスに隔離されたワークスペース内で架空の旅程を作成して読み上げるよう依頼します。組み込みのワークスペースツールはデフォルトで有効ですが、モデルやツールの利用可否は、プロジェクトのリージョンとサービスのポリシーによって異なります。プロジェクトには **Foundry User**, ロールが必要です。また、モデルは、ハーネスをサポートするリージョンで、推論とツール呼び出しに対応している必要があります。プレビュー機能は変更される可能性があり、MicrosoftはFoundryハーネスのプレビューを本番環境で使用することを推奨していません。ハーネスでは明示的な会話とエージェント専用エンドポイントが必要です。これをプロジェクトレベルのResponsesエンドポイントや `previous_response_id`.

### ホステッドエージェントをデプロイする

ホステッドエージェントは、Foundry内でフレームワークのコードを実行します。上記のプロンプトエージェントの例とは異なり、この方法ではアプリケーションコードをパッケージ化してデプロイする必要があり、 **Foundry Project Manager** ロール、対応するプロジェクト/モデル [ホステッドエージェントのクイックスタート](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) と、 [Microsoft Agent Framework Responsesのサンプル](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) に従って、最新の作成、デプロイ、呼び出し、クリーンアップの一連の手順を実行してください。

既存の [レッスン14のLangGraph Responsesホスト](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) では、フレームワークのコードをローカルで実行してResponsesプロトコルを提供する方法を示していますが、それ自体はFoundryへのデプロイではありません。 [レッスン16](../16-deploying-scalable-agents/README.md) では、本番環境へのデプロイパターンを説明しています。

### 基本概念

- <strong>エージェントのバージョン</strong>: Foundryに保存されているモデル、指示、ツールです。エージェントを名前で指定すると、サービスは各ターンでその定義を使用します。
- <strong>会話</strong>: 両方の呼び出しで共有される、サービス側の履歴です。そのIDを再利用すると、メニューアシスタントは「それ」が何を指すかを理解できます。
- <strong>応答</strong>: 1ターン分の結果で、テキストやツール呼び出しを含む場合があります。 `output_text` を読み取ると、テキストの回答を取得できます。

サービスのライフサイクルと他言語での例については、 [Microsoft Foundryのプロンプトエージェントのクイックスタート](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) を参照してください。

<strong>ユースケース</strong>: Microsoft Foundry Agent Serviceは、安全で拡張性と柔軟性に優れたAIエージェントのデプロイが求められるエンタープライズアプリケーション向けに設計されています。

## これらのアプローチの違いは何か。
 
重複する部分はあるようですが、設計、機能、対象となるユースケースには、いくつかの重要な違いがあります。
 
- **Microsoft Agent Framework (MAF)**: は、本番環境対応のAIエージェントを構築するためのSDKです。ツール呼び出し、会話管理、Azure ID統合に対応するエージェントを作成する、シンプルなAPIを提供します。
- **Microsoft Foundry Agent Service**: は、Microsoft Foundryにおけるエージェント向けのプラットフォームおよびデプロイサービスです。Azure OpenAI、Azure AI Search、Bing Search、コード実行などのサービスへの組み込み接続を提供します。
 
まだどちらを選ぶべきか迷っていますか。

### ユースケース
 
一般的なユースケースをいくつか取り上げ、選択の参考にしてみましょう。
 
> Q：本番環境向けのAIエージェントアプリケーションを構築しており、すぐに始めたい
>

>A：Microsoft Agent Frameworkがおすすめです。 `FoundryChatClient` を使えば、わずか数行のコードで、ツールと指示を備えたエージェントを定義できる、シンプルでPythonらしいAPIを利用できます。

>Q：Searchやコード実行などのAzure統合を含む、エンタープライズグレードのデプロイが必要です
>
> A：Microsoft Foundry Agent Serviceが最適です。複数のモデル、Azure AI Search、Bing Search、Azure Functionsの組み込み機能を提供するプラットフォームサービスです。Foundry Portalでエージェントを簡単に構築し、大規模にデプロイできます。
 
> Q：まだよく分かりません。選択肢を1つだけ教えてください
>
> A：まずMicrosoft Agent Frameworkでエージェントを構築し、本番環境へのデプロイやスケーリングが必要になったらMicrosoft Foundry Agent Serviceを使いましょう。この方法なら、エージェントのロジックをすばやく改善しながら、エンタープライズ環境へのデプロイにも明確な道筋を確保できます。
 
主な違いを表にまとめます。

| フレームワーク | 主な目的 | 主な概念 | ユースケース |
| --- | --- | --- | --- |
| Microsoft Agent Framework | ツール呼び出しに対応した、シンプルなエージェントSDK | エージェント、ツール、Azure Identity | AIエージェントの構築、ツールの使用、複数ステップのワークフロー |
| Microsoft Foundry Agent Service | 柔軟なモデル、エンタープライズセキュリティ、コード生成、ツール呼び出し | モジュール性、コラボレーション、プロセスオーケストレーション | 安全で、スケーラブルかつ柔軟なAIエージェントのデプロイ |

## Microsoftのエージェントの種類をひと目で確認

Microsoftはプラットフォームごとにエージェントを分類しているため、同じ言葉でも異なる選択肢を指すことがあります。まず、次の問いから始めましょう。 **オーケストレーションとランタイムを担うのは誰か——Microsoftか、それともあなたか?** オーケストレーションとは、次に何をするかを決めることです。モデルを呼び出すのか、ツールを使うのか、作業を委任するのかを判断します。ランタイムとは、これらのステップを実行する環境です。

この問いは、レッスン01で扱った動作に基づくエージェントの種類とは切り分けて考えましょう。目標ベースの旅行アシスタントは、複数の異なるMicrosoftプラットフォームで実現できます。ここで選ぶのは、目標を変えることではなく、構築と実行の方法です。まず、エージェントの実行をどこまで自分で担う必要があるかを決めてから、プラットフォームの選択肢を比較しましょう。

### Microsoft 365 Copilot

ユーザーがMicrosoft 365 Copilotを使う場合は、Copilot独自のエンジンを拡張するか、独自のエンジンを持つエージェントを接続するかを選びます。どちらの方法でも、ユーザーが作業する場所にエージェントを配置できます。重要な違いは、モデルとオーケストレーションを誰が制御するかです。

| 種類 | 概要 | 実行する主体 | 構築方法 |
| --- | --- | --- | --- |
| 宣言型エージェント | Copilotのオーケストレーターとモデルに、独自の指示、ナレッジ、アクションを追加します。Microsoft 365のセキュリティ、コンプライアンス、Responsible AIの要件を継承します。 | Microsoft 365内のエンジンはMicrosoftが実行します。追加のエージェントホスティングは不要です。 | Agent BuilderまたはCopilot Studio。サポート対象のプロコードシナリオでは、Work IQ Dev Toolsが現在推奨されています。 |
| カスタムエンジンエージェント | 複雑なシナリオ、自律的なシナリオ、エージェント間のシナリオに合わせて、モデル、オーケストレーション、ナレッジ、スキルを選択できます。 | 選択したエンジンはCopilotの組み込みオーケストレーションの外部で実行されます。カスタムソリューションにはMicrosoft 365の外部でのホスティングが必要ですが、Copilot Studioにはマネージドオプションがあります。 | Copilot Studio、Microsoft 365 Agents SDK/Toolkit、Microsoft Agent Framework。 |

エージェントが表示されるアプリだけで選ばないでください。TeamsやOutlookで使えるからといって、自動的に宣言型エージェントになるわけではありません。そのエクスペリエンスの裏側で独自のモデルとオーケストレーションが必要なら、カスタムエンジンエージェントを検討してください。カスタムエンジンを使う場合、ソリューションがセキュリティ、コンプライアンス、Responsible AIの要件を満たすようにする責任もあなたにあります。

### Microsoft Foundry Agent Service

AzureのFoundry Agent Serviceでは、構成とコードのどちらを使うか、同様の選択ができます。指示、モデル、ツールで要件を満たせるなら、プロンプトエージェントを選びましょう。アプリケーション側でフレームワークとオーケストレーションを提供する必要があるなら、ホステッドエージェントを選びましょう。

| 種類 | 概要 | 実行する主体 | 選ぶ条件 |
| --- | --- | --- | --- |
| プロンプトエージェント | モデル、指示、ツールをバージョン管理する構成で、Responses APIを通じて呼び出します。 | オーケストレーションとランタイムはFoundryが実行します。 | オーケストレーションコードをデプロイせず、最短で始めたい場合。 |
| Microsoft Copilot harnessを使うプロンプトエージェント (プレビュー) | 同じプロンプトエージェントの種類で、オプションのマネージドharnessランタイムを利用できます。 | harnessと分離されたワークスペースはFoundryが実行します。 | サポート対象の複数ステップのファイル、ツール、スキルの処理が必要で、プレビュー版の制限を受け入れられる場合。 |
| 音声ベースのプロンプトエージェント | Voice Liveを通じて接続されるリアルタイム音声エージェントです。 | 音声のオーケストレーションはFoundryが管理します。 | 音声のオーケストレーションをホストせずに、音声でのやり取りを実現したい場合。 |
| ホステッドエージェント | Microsoft Agent FrameworkやLangGraphなど、コンテナー内で実行する独自のコードとフレームワークです。 | エージェントのロジックはあなたが担い、エンドポイント、ID、スケーリング、可観測性はFoundryが提供します。 | 独自のフレームワーク、状態、ミドルウェア、またはマルチエージェントオーケストレーションが必要な場合。コースのAgent Frameworkコードをデプロイする際の方法です。 |

Foundryを呼び出すために、保存済みエージェントは必須ではありません。アプリケーションがリクエストごとにモデル、指示、ツールを提供する場合は、Responses APIを直接呼び出します。この方法は保存済みプロンプトエージェントとは区別してください。エージェントの定義は、バージョン管理されたFoundryエージェントリソースではなく、アプリケーション内にあります。

> [!NOTE]
> Foundry宣言型ワークフロー (プレビュー) 2026年12月1日に廃止されます。代わりにMicrosoft Agent Frameworkを使ったコードベースのオーケストレーションを使用してください。この廃止は、ホステッドエージェントにおけるコードベースのオーケストレーションには影響しません。詳しくは、次を参照してください。 [ワークフローの移行ガイダンス](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — 新しいエージェントの種類ではなく、ランタイム

harnessとは、エージェントのループを実行するモデル周辺のエンジンです。 **Microsoft Copilot harness (プレビュー)** は実行時に次のステップを決定し、ツールを呼び出し、スキルを適用し、サンドボックス内のファイルを扱い、サブエージェントにタスクを委任します。このループとサンドボックスはMicrosoftが実行し、ナレッジ、スキル、ツールはあなたが提供します。

**Foundryでは (パブリックプレビューで)**, 2026年10月28日に発表されたharnessは、プロンプトエージェント向けのオプションのランタイムです。リソースは引き続きプロンプトエージェントであり、Responses APIを通じて呼び出します。このランタイムを選んでも、エージェントがホステッドエージェントに変わるわけではありません。

組み込みのファイルシステム、シェル、Web取得、サブエージェント用ツールに加え、サポート対象のMCPツールと、フォルダーとしてパッケージ化された再利用可能なスキルが追加されます。 `SKILL.md`。会話ごとに、分離されたサンドボックスワークスペースが用意されます。この考え方は [レッスン12のコンテキストエンジニアリング](../12-context-engineering/README.md)と関連しています。スキルによって、エージェントは作業に役立つ再利用可能な手順と補助的なコンテキストを得られます。

**Copilot Studioでは (プレビュー)**, harnessは標準harnessに代わる選択肢です。明示的な会話トピックを作成するのではなく、自然言語でエージェントを記述します。プロンプトツールの代わりにスキルを、トピックの代わりにフックを使い、コードインタープリターが組み込まれています。メモリ (プレビュー) は過去のやり取りからコンテキストを追加します。メモリの基礎概念については [レッスン13](../13-agent-memory/README.md) を確認してください。これらのエージェントの構築、テスト、評価、使用には、従量課金制によりCopilot Creditsが消費される場合があります。

選択する前に、プレビュー版の制限を確認してください。Foundryではエージェントの作成時にのみharnessを選択でき、既存のエージェントを切り替えることはできません。また、独自のモデルの持ち込みはサポートされていません。Copilot Studioでも作成時に選択しますが、現在のドキュメントでは、標準harnessのエージェントからharness対応エージェントを作成する方法がサポートされています。元に戻すことはできません。2つのプラットフォームで同じ移行方法が使えるとは限らないので注意してください。Microsoftは、Foundry harnessのプレビューを本番環境のワークロードに使用することを推奨していません。

### どれを選べばよいですか？

> Q：エージェントをTeamsまたはOutlookで使い、すべてをMicrosoftに実行してほしい。
>
> A：Microsoft 365 Copilotのエンジンを使う宣言型エージェントを選びましょう。

> Q：Azureで、ガバナンスの効いたエージェントを最速で使いたい。
>
> A：Foundryのプロンプトエージェントから始めましょう。

> Q：プロンプトエージェントに、複数ステップのファイル、ツール、スキルの処理が必要で、プレビュー版でも問題ない。
>
> A：Microsoft Copilot harnessを使うプロンプトエージェントを検討しましょう。 (プレビュー).

> Q：独自のフレームワーク、状態、ミドルウェア、またはマルチエージェントオーケストレーションが必要。
>
> A：Foundryのホステッドエージェントを選びましょう。

> Q：独自のモデルとオーケストレーションが必要だが、ユーザーにはMicrosoft 365 Copilotでエージェントを使ってほしい。
>
> A：カスタムエンジンエージェントを選びましょう。

目安： **頭脳の実行をMicrosoftに任せたいなら、宣言型エージェントまたはプロンプトエージェント。頭脳を自分で担う必要があるなら、カスタムエンジンエージェントまたはホステッドエージェント。.** ここでいう「頭脳」とは、モデルの選択だけでなく、オーケストレーションを指します。

### 理解度チェック

**1. Microsoft Copilot harnessは新しいエージェントの種類ですか？?**

<details>
<summary>回答</summary>

いいえ。これはランタイムの選択肢です。Foundryのプロンプトエージェントは、引き続きプロンプトエージェントです。
</details>

**2. Microsoft Agent FrameworkのコードをデプロイするFoundryエージェントの種類はどれですか？?**

<details>
<summary>回答</summary>

ホステッドエージェントです。
</details>

**3. Copilot独自のオーケストレーターを使うMicrosoft 365エージェントの種類はどれですか？?**

<details>
<summary>回答</summary>

宣言型エージェントです。
</details>

## 既存のAzureエコシステムのツールを直接統合できますか？それとも、単独のソリューションが必要ですか？

はい。特にMicrosoft Foundry Agent Serviceは他のAzureサービスとシームレスに連携するように構築されているため、既存のAzureエコシステムのツールを直接統合できます。たとえば、Bing、Azure AI Search、Azure Functionsを統合できます。Microsoft Foundryとの深い統合もあります。

Microsoft Agent Frameworkも、次を通じてAzureサービスと統合できます。 `FoundryChatClient` とAzure identityを使えば、エージェントのツールからAzureサービスを直接呼び出せます。

## サンプルコード

Foundryのノートブックを使うには、 [コースのセットアップとサインインの確認](../00-course-setup/README.md#verify-your-setup)を完了してください。別のAzure OpenAIノートブックはモデルを直接呼び出しますが、そこで実行が成功しても、Foundryプロジェクトへのアクセスが確認できるわけではありません。

- ポータル演習： [Microsoft Foundryでエージェントを作成する](./azure-ai-foundry-agent-creation.md)
- Python： [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python： [Copilot harnessを使ってFoundryのプロンプトエージェントを作成し、呼び出す (プレビュー)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python： [ホステッドAgent Frameworkエージェントをデプロイする](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python： [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET： [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI Agent Frameworkについて、ほかに質問がありますか？

参加して [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ほかの学習者と交流したり、オフィスアワーに参加したり、AIエージェントに関する質問への回答を得たりしましょう。

## 参考資料

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Frameworkの概要</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilotの宣言型エージェントとカスタムエンジンエージェントの比較</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Serviceの概要</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundryのプロンプトエージェント</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">ホステッドエージェントをデプロイする</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Frameworkのホステッドエージェントのサンプル</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">プロンプトエージェントでMicrosoft Copilot harnessを使う (プレビュー)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">FoundryのMicrosoft Copilot harnessに関する発表 (2026年10月28日)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot StudioのMicrosoft Copilot harness (プレビュー)</a>

## 前のレッスン

[AIエージェントとエージェントのユースケースの概要](../01-intro-to-ai-agents/README.md)

## 次のレッスン

[エージェント型設計パターンを理解する](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->