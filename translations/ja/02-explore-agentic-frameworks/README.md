[![AIエージェントフレームワークを探る](../../../translated_images/ja/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(上の画像をクリックすると、このレッスンの動画を視聴できます)_

# AIエージェントフレームワークを探る

AIエージェントフレームワークは、AIエージェントの作成、デプロイ、管理を簡素化するために設計されたソフトウェアプラットフォームです。これらのフレームワークは、事前構築済みのコンポーネント、抽象化、ツールを開発者に提供し、複雑なAIシステムの開発を効率化します。

これらのフレームワークは、AIエージェント開発でよくある課題に対する標準的なアプローチを提供することで、開発者がアプリケーション固有の要素に集中できるようにします。AIシステムの構築における拡張性、アクセシビリティ、効率性を高めます。

## はじめに 

このレッスンでは、次の内容を扱います。

- AIエージェントフレームワークとは何であり、開発者は何を実現できるのでしょうか？
- チームはこれらをどのように活用して、エージェントの機能をすばやくプロトタイプ化し、反復的に改善できるでしょうか？
- Microsoftが作成したフレームワークとツールには、どのような違いがあるのでしょうか (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> と <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- 既存のAzureエコシステムのツールを直接統合できますか？それとも、単独で動作するソリューションが必要ですか？
- Microsoft Foundry Agent Serviceとは何ですか？また、どのように役立つのでしょうか？
- どのMicrosoftエージェントの種類がニーズに合うのでしょうか。また、Microsoft Copilotハーネスの (プレビューによって) ランタイムはどのように変わるのでしょうか？

## 学習目標

このレッスンの目標は、次の内容を理解することです。

- AI開発におけるAIエージェントフレームワークの役割。
- AIエージェントフレームワークを活用してインテリジェントエージェントを構築する方法。
- AIエージェントフレームワークによって実現できる主要な機能。
- Microsoft Agent FrameworkとMicrosoft Foundry Agent Serviceの違い。
- オーケストレーションとランタイムの所有者に基づいてMicrosoftのエージェントの種類を選択し、エージェントの種類とMicrosoft Copilotハーネスの (プレビュー).

## AIエージェントフレームワークとは何であり、開発者は何を実現できるのでしょうか？

従来のAIフレームワークは、次のような方法でAIをアプリに統合し、アプリを改善するのに役立ちます。

- <strong>パーソナライズ</strong>: AIはユーザーの行動や好みを分析し、パーソナライズされたおすすめ、コンテンツ、体験を提供できます。
例：Netflixなどのストリーミングサービスは、視聴履歴に基づいて映画や番組を提案し、ユーザーのエンゲージメントと満足度を高めています。
- <strong>自動化と効率化</strong>: AIは反復作業を自動化し、ワークフローを効率化して、業務効率を向上させることができます。
例：カスタマーサービスアプリでは、AI搭載チャットボットがよくある問い合わせに対応することで、応答時間を短縮し、より複雑な問題に人間の担当者が対応できるようにします。
- <strong>ユーザー体験の向上</strong>: AIは、音声認識、自然言語処理、予測入力などのインテリジェントな機能を提供することで、ユーザー体験全体を向上させることができます。
例：SiriやGoogle Assistantなどのバーチャルアシスタントは、AIを使って音声コマンドを理解し、応答するため、ユーザーはデバイスをより簡単に操作できます。

### どれも素晴らしいですね。それでは、なぜAIエージェントフレームワークが必要なのでしょうか？

AIエージェントフレームワークは、単なるAIフレームワーク以上のものです。特定の目標を達成するために、ユーザー、他のエージェント、環境とやり取りできるインテリジェントエージェントの作成を可能にするよう設計されています。こうしたエージェントは、自律的に動作し、意思決定を行い、状況の変化に適応できます。AIエージェントフレームワークによって実現できる主な機能を見てみましょう。

- <strong>エージェント間の連携と調整</strong>: 複雑なタスクを解決するために、複数のAIエージェントが協力、通信、連携できる仕組みを作成できます。
- <strong>タスクの自動化と管理</strong>: 複数段階のワークフローの自動化、タスクの委任、エージェント間の動的なタスク管理のための仕組みを提供します。
- <strong>コンテキストの理解と適応</strong>: エージェントがコンテキストを理解し、変化する環境に適応し、リアルタイムの情報に基づいて意思決定できるようにします。

つまり、エージェントを使うと、より多くのことを実現でき、自動化を次のレベルへ引き上げ、環境に適応して学習できる、よりインテリジェントなシステムを作成できます。

## エージェントの機能をすばやくプロトタイプ化し、反復的に改善するには？

この分野は急速に進化していますが、ほとんどのAIエージェントフレームワークに共通する要素がいくつかあり、すばやいプロトタイプ作成と反復的な開発に役立ちます。具体的には、モジュール型コンポーネント、共同作業ツール、リアルタイム学習です。それぞれ詳しく見ていきましょう。

- <strong>モジュール型コンポーネントを活用する</strong>: AI SDKには、AIやメモリのコネクタ、自然言語またはコードプラグインによる関数呼び出し、プロンプトテンプレートなどの事前構築済みコンポーネントが用意されています。
- <strong>共同作業ツールを活用する</strong>: 特定の役割とタスクを持つエージェントを設計し、共同作業のワークフローをテストして改良できるようにします。
- <strong>リアルタイムで学習する</strong>: エージェントがやり取りから学び、動的に動作を調整するフィードバックループを実装します。

### モジュール型コンポーネントを活用する

Microsoft Agent FrameworkなどのSDKには、AIコネクタ、ツール定義、エージェント管理などの事前構築済みコンポーネントが用意されています。

<strong>チームでの活用方法</strong>: チームはこれらのコンポーネントをすばやく組み合わせて、ゼロから作り始めることなく機能するプロトタイプを作成し、迅速な実験と反復を進められます。

<strong>実際の仕組み</strong>: 事前構築済みのパーサーでユーザー入力から情報を抽出し、メモリモジュールでデータを保存・取得し、プロンプトジェネレーターでユーザーとやり取りできます。これらのコンポーネントを一から構築する必要はありません。

<strong>コード例</strong>. Microsoft Agent Frameworkを `FoundryChatClient` 使って、ツール呼び出しを伴うユーザー入力への応答をモデルに行わせる例を見てみましょう。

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

この例では、事前構築済みのパーサーを活用して、航空券予約のリクエストに含まれる出発地、目的地、日付などの重要な情報をユーザー入力から抽出する方法がわかります。このモジュール型のアプローチにより、高レベルのロジックに集中できます。

### 共同作業ツールを活用する

Microsoft Agent Frameworkなどのフレームワークは、複数のエージェントが協力して動作する仕組みの作成を容易にします。

<strong>チームでの活用方法</strong>: チームは特定の役割とタスクを持つエージェントを設計して、共同作業のワークフローをテスト、改良し、システム全体の効率を高められます。

<strong>実際の仕組み</strong>: データの取得、分析、意思決定など、それぞれが専門的な機能を持つエージェントのチームを作成できます。エージェントは情報を共有しながら通信して、ユーザーの質問への回答やタスクの完了といった共通の目標を達成できます。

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

前のコードでは、複数のエージェントが連携してデータを分析するタスクを作成する方法がわかります。各エージェントが特定の機能を実行し、エージェントを連携させて目的の結果を得ることでタスクが実行されます。専門的な役割を持つ専用のエージェントを作成すると、タスクの効率とパフォーマンスを向上させることができます。

### リアルタイムで学習する

高度なフレームワークは、コンテキストをリアルタイムで理解し、適応する機能を提供します。

<strong>チームでの活用方法</strong>: チームは、エージェントがやり取りから学び、動的に動作を調整するフィードバックループを実装できます。これにより、機能を継続的に改善、改良できます。

<strong>実際の仕組み</strong>: エージェントは、ユーザーからのフィードバック、環境データ、タスクの結果を分析し、ナレッジベースを更新したり、意思決定アルゴリズムを調整したり、時間の経過とともにパフォーマンスを改善したりできます。この反復学習プロセスによって、エージェントは変化する状況やユーザーの好みに適応でき、システム全体の有効性が高まります。

## Microsoft Agent FrameworkとMicrosoft Foundry Agent Serviceの違いは何ですか？

これらのアプローチを比較する方法はさまざまですが、設計、機能、対象となるユースケースに関する主な違いを見てみましょう。

## Microsoft Agent Framework (MAF)

Microsoft Agent Frameworkは、エージェントやマルチエージェントワークフローを構築するためのSDKを提供します。 `FoundryChatClient` は、アプリケーションをFoundryプロジェクトのモデルデプロイに接続します。Foundryが管理するエージェントを作成または公開するものではありません。コードとツールは呼び出し元のプロセス内で実行され、Azure IDによってキーを使わずにアクセスできます。

<strong>ユースケース</strong>: ツールの使用、複数段階のワークフロー、エンタープライズ統合のシナリオに対応する、本番運用可能なAIエージェントの構築。

Microsoft Agent Frameworkの重要な基本概念をいくつか紹介します。

- <strong>エージェント</strong>. `FoundryChatClient` はモデルクライアントです。 `provider.as_agent()` を呼び出すと、名前、指示、ツールを設定したAgent Frameworkエージェントがアプリケーション内に作成されます。エージェントは次のことができます。
  - **ユーザーメッセージを処理し、** Foundryプロジェクトのモデルデプロイを使って応答を生成する。
  - **ツールを呼び出す。** 会話のコンテキストに基づいて自動的に実行します。
  - **会話を継続する。** アプリケーションで同じスレッドを再利用した場合に継続できます。

  エージェントの作成方法を示すコードスニペットを次に示します。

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

- <strong>マルチエージェントの調整</strong>. 異なる専門分野を持つ複数のエージェントを作成し、それぞれの作業を連携させることができます。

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

- **Azure IDの統合**. このフレームワークは `AzureCliCredential` (または `DefaultAzureCredential`) を使用して安全なキー不要の認証を行うため、APIキーを直接管理する必要がありません。

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (旧称 Azure AI Agent Service) は、エージェントの構築、デプロイ、スケーリングを行うためのマネージドプラットフォームです。プロンプトエージェント、音声ベースのプロンプトエージェント、ホステッドエージェントをサポートし、Microsoft Foundryの対応モデルとツールを利用できます。

FoundryはID管理、スケーリング、可観測性を提供します。選択するエージェントの種類によって、オーケストレーションをFoundryが管理するか、独自のエージェントコードを実行するかが決まります。

メインのPythonノートブックでは、エージェントをカーネル内で実行し、プロジェクトのResponses APIにリクエストを送信します。代わりにFoundryでエージェントを実行するには、マネージドプロンプトエージェントを作成するか、フレームワークのコードをホステッドエージェントとしてデプロイします。

### マネージドプロンプトエージェントを作成する

とは異なり、 `provider.as_agent()`, `project.agents.create_version()` では、バージョン管理された定義がプロジェクトに保存されます。この例では、 [コースのセットアップ](../00-course-setup/README.md)の構成を使用します。メニューアシスタントに同じ会話内で2つの質問をし、その後、会話と作成したバージョンを削除します。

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

### Microsoft Copilotハーネスを使ってプロンプトエージェントを作成する (プレビュー)

ハーネスは、 <strong>新しいプロンプトエージェント</strong>, 向けの任意のランタイムであり、別のエージェントの種類ではありません。リポジトリのルートから、 [ハーネスの作成と呼び出しのサンプル](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) を、 [コースのセットアップ](../00-course-setup/README.md)の完了後に実行します。プロジェクトのエンドポイントとモデルデプロイを `.env`で使用し、一意の名前を持つプロンプトエージェントを作成します。エージェント専用のResponsesクライアントを通じて呼び出した後、会話とエージェントを削除します。

このサンプルでは、ハーネスに対して、分離されたワークスペース内で架空の旅程を作成し、読み取るように指示します。組み込みのワークスペースツールは既定で有効ですが、モデルやツールを利用できるかどうかは、プロジェクトのリージョンとサービスのポリシーによって異なります。プロジェクトには **Foundry User**, が必要であり、モデルはハーネスをサポートするリージョンで、推論とツール呼び出しをサポートしている必要があります。プレビュー機能は変更される可能性があるため、MicrosoftはFoundryハーネスのプレビューを本番環境で使用することを推奨していません。ハーネスには明示的な会話とエージェント専用エンドポイントが必要です。プロジェクトレベルのResponsesエンドポイントや `previous_response_id`.

### ホステッドエージェントをデプロイする

ホステッドエージェントはFoundry内でフレームワークのコードを実行します。前述のプロンプトエージェントの例とは異なり、この方法ではアプリケーションコードをパッケージ化してデプロイする必要があり、 **Foundry Project Manager** ロール、互換性のあるプロジェクト/モデル、Application Insightsなどのホステッドエージェントの前提条件が必要です。最新のエンドツーエンドの作成、デプロイ、呼び出し、クリーンアップの手順については、 [ホステッドエージェントのクイックスタート](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) と、その [Microsoft Agent Framework Responsesサンプル](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) に従ってください。

既存の [Lesson 14 LangGraph Responsesホスト](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) は、フレームワークのコードをローカルでResponsesプロトコルに対応させる方法を示すものであり、それ自体はFoundryへのデプロイではありません。本番環境へのデプロイパターンについては、 [Lesson 16](../16-deploying-scalable-agents/README.md) を参照してください。

### 基本概念

- <strong>エージェントのバージョン</strong>: Foundryに保存されたモデル、指示、ツールです。エージェントを名前で参照すると、サービスは各ターンでその定義を使用します。
- <strong>会話</strong>: 両方の呼び出しで共有される、サービス側の履歴です。IDを再利用すると、メニューアシスタントは「それ」が何を指すのかを理解できます。
- <strong>応答</strong>: 1ターン分の結果で、テキストやツール呼び出しが含まれる場合があります。テキストの回答を読み取るには `output_text` を使用します。

サービスのライフサイクルと他言語での例については、 [Microsoft Foundryプロンプトエージェントのクイックスタート](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) を参照してください。

<strong>ユースケース</strong>: Microsoft Foundry Agent Serviceは、安全でスケーラブルかつ柔軟なAIエージェントのデプロイを必要とするエンタープライズアプリケーション向けに設計されています。

## これらのアプローチにはどのような違いがあるのでしょうか？
 
重複する部分はありますが、設計、機能、対象となるユースケースには主な違いがいくつかあります。
 
- **Microsoft Agent Framework (MAF)**: は、本番運用可能なAIエージェントを構築するためのSDKです。ツール呼び出し、会話管理、Azure IDとの統合を備えたエージェントを作成するための、簡潔なAPIを提供します。
- **Microsoft Foundry Agent Service**: は、Microsoft Foundry内でエージェントを扱うためのプラットフォーム兼デプロイサービスです。Azure OpenAI、Azure AI Search、Bing Search、コード実行などのサービスとの組み込み接続を提供します。
 
どちらを選べばよいか、まだ迷っていますか？

### ユースケース
 
よくあるユースケースをいくつか見ながら、選択の参考にしてみましょう。
 
> 質問：本番環境向けのAIエージェントアプリケーションを構築しており、すぐに始めたいです
>

>回答：Microsoft Agent Frameworkがおすすめです。 `FoundryChatClient` を通じて、数行のコードでツールと指示を備えたエージェントを定義できる、シンプルでPythonらしいAPIを提供します。

>質問：Searchやコード実行などのAzure統合を備えた、エンタープライズグレードのデプロイが必要です
>
> A: Microsoft Foundry Agent Service が最適です。複数のモデル、Azure AI Search、Bing Search、Azure Functions の組み込み機能を提供するプラットフォームサービスです。Foundry Portal でエージェントを簡単に構築し、大規模にデプロイできます。
 
> Q: まだよく分かりません。選択肢を1つだけ教えてください
>
> A: まず Microsoft Agent Framework でエージェントを構築し、本番環境でのデプロイとスケーリングが必要になったら Microsoft Foundry Agent Service を使いましょう。この方法なら、エージェントのロジックを素早く改善しながら、エンタープライズ環境へのデプロイに向けた明確な道筋を確保できます。
 
主な違いを表にまとめます。

| フレームワーク | 重点分野 | 主な概念 | ユースケース |
| --- | --- | --- | --- |
| Microsoft Agent Framework | ツール呼び出しに対応した、合理化されたエージェント SDK | エージェント、ツール、Azure Identity | AI エージェントの構築、ツールの使用、複数ステップのワークフロー |
| Microsoft Foundry Agent Service | 柔軟なモデル、エンタープライズ セキュリティ、コード生成、ツール呼び出し | モジュール性、コラボレーション、プロセス オーケストレーション | 安全でスケーラブル、かつ柔軟な AI エージェントのデプロイ |

## Microsoft のエージェントの種類を一目で確認

Microsoft はプラットフォームごとにエージェントを分類しているため、同じ言葉が異なる選択肢を指すことがあります。まず、次の点を考えてみましょう。 **オーケストレーションとランタイムを管理するのは、Microsoft か、それともあなたか?** オーケストレーションとは、モデルを呼び出す、ツールを使う、作業を委任するなど、次に何をするかを決定することです。ランタイムは、こうした手順を実行する環境です。

この問いは、レッスン 01 で扱った、動作に基づくエージェントの種類とは分けて考えましょう。目標ベースの旅行アシスタントは、複数の異なる Microsoft プラットフォームを利用できます。ここで選ぶのは、構築と実行の方法であり、目標を変えることではありません。まず、エージェントの実行をどの程度自分で管理する必要があるかを決めてから、プラットフォームの選択肢を比較しましょう。

### Microsoft 365 Copilot

ユーザーが Microsoft 365 Copilot で作業する場合、Copilot 独自のエンジンを拡張する方法と、独自のエンジンを持つエージェントを接続する方法から選べます。どちらの方法でも、ユーザーが作業する場所でエージェントを利用できます。重要な違いは、モデルとオーケストレーションを誰が制御するかです。

| 種類 | 概要 | 実行者 | 構築方法 |
| --- | --- | --- | --- |
| 宣言型エージェント | Copilot のオーケストレーターとモデルに、独自の指示、ナレッジ、アクションを追加します。Microsoft 365 のセキュリティ、コンプライアンス、責任ある AI の要件を継承します。 | Microsoft 365 内のエンジンは Microsoft が実行します。エージェントを別途ホスティングする必要はありません。 | Agent Builder または Copilot Studio。サポートされているプロコード シナリオでは、現在 Work IQ Dev Tools が推奨されています。 |
| カスタム エンジン エージェント | 複雑なシナリオ、自律的なシナリオ、エージェント間のシナリオに合わせて、モデル、オーケストレーション、ナレッジ、スキルを選択できます。 | 選択したエンジンは、Copilot の組み込みオーケストレーションの外部で実行されます。カスタム ソリューションは Microsoft 365 の外部でホスティングする必要があります。Copilot Studio ではマネージド オプションを利用できます。 | Copilot Studio、Microsoft 365 Agents SDK/Toolkit、Microsoft Agent Framework。 |

エージェントが表示されるアプリだけで選ばないでください。Teams や Outlook で利用できるからといって、自動的に宣言型エージェントになるわけではありません。そのエクスペリエンスの背後で独自のモデルとオーケストレーションが必要なら、カスタム エンジン エージェントを検討してください。カスタム エンジンを使う場合は、ソリューションがセキュリティ、コンプライアンス、責任ある AI の要件を満たすようにする責任もあります。

### Microsoft Foundry Agent Service

Azure の Foundry Agent Service では、構成とコードという同様の選択肢があります。必要なものが指示、モデル、ツールで表現できる場合は、プロンプト エージェントを選びましょう。アプリケーション側でフレームワークとオーケストレーションを提供する必要がある場合は、ホステッド エージェントを選びましょう。

| 種類 | 概要 | 実行者 | 選択する状況 |
| --- | --- | --- | --- |
| プロンプト エージェント | モデル、指示、ツールをバージョン管理された構成として定義し、Responses API を通じて呼び出します。 | Foundry がオーケストレーションとランタイムを実行します。 | オーケストレーション コードをデプロイせずに、最も手早く始めたい場合。 |
| Microsoft Copilot harness を使用するプロンプト エージェント (プレビュー) | 同じプロンプト エージェントの種類で、任意のマネージド harness ランタイムを利用できます。 | Foundry が harness と分離されたワークスペースを実行します。 | 複数ステップのファイル、ツール、スキルの操作がサポートされており、プレビューの制限を受け入れられる場合。 |
| 音声ベースのプロンプト エージェント | Voice Live を介して接続するリアルタイム音声エージェント。 | Foundry が音声オーケストレーションを管理します。 | 音声オーケストレーションをホスティングせずに、音声による対話を実現したい場合。 |
| ホステッド エージェント | コンテナー内で実行する独自のコードとフレームワーク。たとえば Microsoft Agent Framework や LangGraph。 | エージェントのロジックは自分で管理し、Foundry はエンドポイント、ID、スケーリング、可観測性を提供します。 | 独自のフレームワーク、状態、ミドルウェア、またはマルチエージェント オーケストレーションが必要な場合。このコースの Agent Framework コードをデプロイするための方法です。 |

Foundry を呼び出すために、保存済みのエージェントは必要ありません。アプリケーションが各リクエストでモデル、指示、ツールを指定する場合は、Responses API を直接呼び出します。この方法は、保存済みのプロンプト エージェントとは区別してください。エージェントの定義は、バージョン管理された Foundry エージェント リソースではなく、アプリケーション内にあります。

> [!NOTE]
> Foundry の宣言型ワークフロー (プレビュー) は2026年12月1日に廃止されました。代わりに、Microsoft Agent Framework を使ったコードベースのオーケストレーションを使用してください。この廃止は、ホステッド エージェント内のコードベースのオーケストレーションには影響しません。詳しくは、 [ワークフローの移行ガイダンス](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — 新しいエージェントの種類ではなく、ランタイム

harness は、エージェントのループを実行する、モデルを取り巻くエンジンです。 **Microsoft Copilot harness (プレビュー)** は実行時に次のステップを決定し、ツールを呼び出し、スキルを適用し、サンドボックス内のファイルを扱い、サブエージェントにタスクを委任します。Microsoft がこのループとサンドボックスを実行し、あなたがナレッジ、スキル、ツールを提供します。

**Foundry で (パブリック プレビュー)**, として2026年10月28日に発表された harness は、プロンプト エージェント向けの任意のランタイムです。リソースはプロンプト エージェントのままで、引き続き Responses API を通じて呼び出します。このランタイムを選んでも、エージェントがホステッド エージェントに変わることはありません。

ファイル システム、シェル、Web 取得、サブエージェント用の組み込みツールに加えて、サポート対象の MCP ツールと、フォルダーとしてパッケージ化された再利用可能なスキルを追加します `SKILL.md`。会話ごとに、サンドボックス化された個別のワークスペースが割り当てられます。この考え方を [レッスン 12 のコンテキスト エンジニアリング](../12-context-engineering/README.md)につなげて考えてみましょう。スキルによって、エージェントは作業に必要な再利用可能な手順と補足コンテキストを利用できます。

**Copilot Studio では (プレビュー)**, の harness は、標準の harness に代わる選択肢です。明示的な会話トピックを作成する代わりに、自然言語でエージェントを記述します。プロンプト ツールはスキルに、トピックはフックに置き換わり、コード インタープリターが組み込まれています。メモリ (プレビュー) では以前の対話からコンテキストが追加されます。基礎となるメモリの概念については、 [レッスン 13](../13-agent-memory/README.md) を参照してください。こうしたエージェントの構築、テスト、評価、使用には、従量課金を通じて Copilot クレジットが消費される場合があります。

選択する前に、プレビューの制限を確認してください。Foundry では、エージェントの作成時にのみ harness を選択できます。既存のエージェントは切り替えられず、独自モデルの持ち込みもサポートされていません。Copilot Studio でも作成時に選択しますが、現在のドキュメントでは、標準 harness のエージェントから harness を利用するエージェントを作成する方法がサポートされています。元に戻すことはできません。2つのプラットフォームで移行方法が同じだと考えないでください。Microsoft は、本番ワークロードで Foundry harness のプレビューを使用することを推奨していません。

### どれを選べばよいでしょうか？

> Q: エージェントは Teams または Outlook で使い、すべて Microsoft に実行してほしい。
>
> A: Microsoft 365 Copilot のエンジンを使用する宣言型エージェントを選びましょう。

> Q: Azure で、ガバナンスが確保されたエージェントを最速で使い始めたい。
>
> A: まず Foundry プロンプト エージェントを使いましょう。

> Q: プロンプト エージェントで複数ステップのファイル、ツール、スキルの操作が必要で、プレビューでも問題ない。
>
> A: Microsoft Copilot harness を使用するプロンプト エージェントを検討しましょう (プレビュー).

> Q: 独自のフレームワーク、状態、ミドルウェア、またはマルチエージェント オーケストレーションが必要。
>
> A: Foundry ホステッド エージェントを選びましょう。

> Q: 独自のモデルとオーケストレーションが必要だが、ユーザーは Microsoft 365 Copilot でエージェントを利用する。
>
> A: カスタム エンジン エージェントを選びましょう。

目安： **エージェントの中枢を Microsoft に任せたいなら、宣言型エージェントまたはプロンプト エージェント。中枢を自分で管理する必要があるなら、カスタム エンジン エージェントまたはホステッド エージェント.** ここでいう「中枢」とは、単なるモデルの選択ではなく、オーケストレーションを指します。

### 理解度チェック

**1. Microsoft Copilot harness は新しいエージェントの種類ですか?**

<details>
<summary>回答</summary>

いいえ。これはランタイムの選択肢です。Foundry プロンプト エージェントは、引き続きプロンプト エージェントです。
</details>

**2. Microsoft Agent Framework のコードをデプロイする Foundry エージェントの種類はどれですか?**

<details>
<summary>回答</summary>

ホステッド エージェントです。
</details>

**3. Copilot 独自のオーケストレーターを使う Microsoft 365 エージェントの種類はどれですか?**

<details>
<summary>回答</summary>

宣言型エージェントです。
</details>

## 既存の Azure エコシステムのツールを直接統合できますか。それとも、単独のソリューションが必要ですか？

答えは「はい」です。特に Microsoft Foundry Agent Service では、他の Azure サービスとシームレスに連携するように構築されているため、既存の Azure エコシステムのツールを直接統合できます。たとえば、Bing、Azure AI Search、Azure Functions を統合できます。Microsoft Foundry との緊密な統合も備えています。

Microsoft Agent Framework も、次の機能を通じて Azure サービスと統合できます。 `FoundryChatClient` および Azure identity を使えば、エージェントのツールから Azure サービスを直接呼び出せます。

## サンプル コード

Foundry のノートブックについては、 [コースのセットアップとサインインの確認](../00-course-setup/README.md#verify-your-setup)を完了してください。別の Azure OpenAI ノートブックはモデルを直接呼び出しますが、そこで実行に成功しても、Foundry プロジェクトへのアクセスは確認されません。

- ポータル演習： [Microsoft Foundry でエージェントを作成する](./azure-ai-foundry-agent-creation.md)
- Python： [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python： [Copilot harness を使用して Foundry プロンプト エージェントを作成し、呼び出す (プレビュー)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python： [Agent Framework エージェントをホステッド エージェントとしてデプロイする](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python： [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET： [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI エージェント フレームワークについて、もっと知りたいことはありますか？

参加して [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 他の学習者と交流したり、オフィスアワーに参加したり、AI エージェントに関する質問の回答を得たりしましょう。

## 参考資料

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework の概要</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot の宣言型エージェントとカスタム エンジン エージェントの比較</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service の概要</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry のプロンプト エージェント</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">ホステッド エージェントのデプロイ</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework のホステッド エージェントのサンプル</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">プロンプト エージェントで Microsoft Copilot harness を使用する (プレビュー)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry における Microsoft Copilot harness の発表 (2026年10月28日)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio における Microsoft Copilot harness (プレビュー)</a>

## 前のレッスン

[AI エージェントとエージェントのユースケースの紹介](../01-intro-to-ai-agents/README.md)

## 次のレッスン

[エージェント設計パターンを理解する](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->