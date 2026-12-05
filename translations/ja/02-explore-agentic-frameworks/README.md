[![AIエージェントフレームワークの探求](../../../translated_images/ja/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(上の画像をクリックすると、このレッスンのビデオをご覧いただけます)_

# AIエージェントフレームワークを探る

AIエージェントフレームワークは、AIエージェントの作成、展開、および管理を簡素化するために設計されたソフトウェアプラットフォームです。これらのフレームワークは、開発者に複雑なAIシステムの開発を効率化するための事前構築済みコンポーネント、抽象化、およびツールを提供します。

これらのフレームワークは、AIエージェント開発における一般的な課題に対する標準化されたアプローチを提供することで、開発者がアプリケーションの独自の側面に集中できるように支援します。また、AIシステムの構築におけるスケーラビリティ、アクセス性、および効率性を向上させます。

## はじめに

このレッスンでは以下を取り扱います：

- AIエージェントフレームワークとは何か、開発者がそれを使って何を達成できるのか？
- チームがこれを使ってどのように迅速にプロトタイプを作成し、反復し、エージェントの能力を改善できるか？
- Microsoftが作成したフレームワークおよびツール(<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a>と<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)の違いは何ですか？
- 既存のAzureエコシステムツールを直接統合できますか、それともスタンドアロンのソリューションが必要ですか？
- Microsoft Foundry Agent Serviceとは何で、どのように役立ちますか？
- どのMicrosoftエージェントタイプがニーズに合い、Microsoft Copilot harness (プレビュー) がランタイムにどのような影響を与えるか？

## 学習目標

このレッスンの目標は以下の理解を助けることです：

- AI開発におけるAIエージェントフレームワークの役割。
- インテリジェントエージェントを構築するためのAIエージェントフレームワークの活用方法。
- AIエージェントフレームワークによって実現される主な機能。
- Microsoft Agent FrameworkとMicrosoft Foundry Agent Serviceの違い。
- オーケストレーションとランタイムの所有者によるMicrosoftエージェントタイプの選択方法と、Microsoft Copilot harness (プレビュー) との区別。

## AIエージェントフレームワークとは何で、開発者に何を可能にするのか？

従来のAIフレームワークは、AIをアプリに統合し、以下の点でアプリを向上させるのに役立ちます：

- <strong>パーソナライズ</strong>：AIはユーザーの行動や好みを分析し、個別の推奨、コンテンツ、体験を提供します。
例：Netflixなどのストリーミングサービスは、閲覧履歴に基づいて映画や番組を提案し、ユーザーのエンゲージメントと満足度を高めます。
- <strong>自動化と効率化</strong>：AIは反復作業を自動化し、ワークフローを合理化し、運用効率を向上させます。
例：カスタマーサービスアプリでは、AI搭載のチャットボットが一般的な問い合わせを対応し、応答時間を短縮し、複雑な問題には人間の担当者を割り当てられます。
- <strong>ユーザー体験の向上</strong>：音声認識、自然言語処理、予測テキストなどのインテリジェント機能により全体的なユーザー体験を向上させます。
例：SiriやGoogle Assistantなどのバーチャルアシスタントは、音声コマンドを理解して応答し、ユーザーがデバイスと簡単に操作できるようにします。

### それは素晴らしいことですが、なぜAIエージェントフレームワークが必要なのでしょうか？

AIエージェントフレームワークは単なるAIフレームワーク以上のものを表します。ユーザー、他のエージェント、環境と対話し、特定の目標を達成するインテリジェントエージェントの作成を可能にするよう設計されています。これらのエージェントは自律的な行動を示し、意思決定を行い、変化する条件に適応できます。AIエージェントフレームワークが可能にする主な機能を見てみましょう：

- <strong>エージェントの協力および調整</strong>：複数のAIエージェントが連携し、通信し、複雑なタスクを共同で解決できるようにします。
- <strong>タスクの自動化および管理</strong>：複数段階のワークフロー、自動タスク委任、動的タスク管理をエージェント間で実現するメカニズムを提供します。
- <strong>文脈理解と適応</strong>：エージェントに文脈を理解させ、変化する環境に適応し、リアルタイム情報に基づき意思決定を行う能力を備えます。

要約すると、エージェントはより多くのことを可能にし、自動化を次のレベルに引き上げ、環境から学習して適応できるよりインテリジェントなシステムを作成できます。

## エージェントの能力を素早くプロトタイプ、反復、改善するには？

この分野は急速に変化していますが、多くのAIエージェントフレームワークに共通する、モジュールコンポーネント、協調ツール、リアルタイム学習に関するいくつかの要素があります。これらを見ていきましょう：

- <strong>モジュラーコンポーネントを利用</strong>：AI SDKはAI・メモリ接続、自然言語やコードプラグインによる関数呼び出し、プロンプトテンプレートなどの事前構築コンポーネントを提供します。
- <strong>協調ツールを活用</strong>：特定の役割やタスクを持つエージェントを設計し、協調ワークフローのテストと改善を可能にします。
- <strong>リアルタイムで学習</strong>：エージェントが対話から学習し、動的に行動を調整するフィードバックループを実装します。

### モジュラーコンポーネントの利用

Microsoft Agent FrameworkのようなSDKは、AIコネクタ、ツール定義、エージェント管理などの事前構築コンポーネントを提供します。

<strong>チームでの利用方法</strong>：チームはこれらのコンポーネントを迅速に組み合わせて、ゼロから作成せずに機能的なプロトタイプを作り、素早い実験と反復を可能にします。

<strong>実際の使い方</strong>：事前構築されたパーサーを使ってユーザー入力から情報抽出し、メモリモジュールでデータ保存・取得、プロンプトジェネレータでユーザーと対話することが可能で、これらを一から作る必要がありません。

<strong>コード例</strong>。Microsoft Agent Frameworkと`FoundryChatClient`を使い、ツール呼び出しでモデルがユーザー入力に応答する例を見てみましょう：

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

この例から、事前構築されたパーサーを利用して、フライト予約リクエストの出発地、目的地、日付などの重要情報を抽出できることが分かります。このモジュラーアプローチにより、高レベルのロジックに集中できます。

### 協調ツールの活用

Microsoft Agent Framework のようなフレームワークは、複数のエージェントが共同で動作することを支援します。

<strong>チームでの利用方法</strong>：チームは特定の役割・タスクを持つエージェントを設計し、協調ワークフローのテストや改善を通じてシステム全体の効率を向上させます。

<strong>実際の使い方</strong>：データ取得、分析、意思決定などの専門機能を持つエージェントのチームを作り、情報を共有し協力して、ユーザーの質問に答えたりタスクを完了したりします。

**コード例（Microsoft Agent Framework）**：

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

先のコードでは、複数のエージェントが協調してデータ分析を行うタスクを作成する様子が示されています。各エージェントは特定の機能を果たし、望ましい結果を得るために協調してタスクを実行します。専門的な役割を持つエージェントを作ることで、タスクの効率と性能が向上します。

### リアルタイム学習

高度なフレームワークはリアルタイムの文脈理解と適応機能を提供します。

<strong>チームでの利用方法</strong>：チームは対話から学習し、行動を動的に調整するフィードバックループを実装し、能力の継続的な改善・洗練を促進します。

<strong>実際の使い方</strong>：エージェントはユーザーフィードバック、環境データ、タスク結果を分析し、知識ベースや意思決定アルゴリズムを更新し、時間経過で性能を向上させます。この反復学習により、変化する条件やユーザーの好みに適応し、システムの効果を高めます。

## Microsoft Agent FrameworkとMicrosoft Foundry Agent Serviceの違いは何ですか？

これらのアプローチを比較する方法は多くありますが、設計、機能、対象ユースケースの観点からいくつかの主要な違いを見てみましょう：

## Microsoft Agent Framework (MAF)

Microsoft Agent Frameworkは`FoundryChatClient`を使用してAIエージェントを構築するための簡潔なSDKを提供します。Azure OpenAIモデルを活用し、組み込みのツール呼び出し、会話管理、Azureアイデンティティによるエンタープライズグレードのセキュリティを備えたエージェントを開発者に提供します。

<strong>ユースケース</strong>：ツール利用、多段階ワークフロー、エンタープライズ統合シナリオを持つ本番環境向けAIエージェント構築。

Microsoft Agent Frameworkの重要なコア概念は以下の通りです：

- <strong>エージェント</strong>。エージェントは`FoundryChatClient`を通じて作成され、名前、指示、ツールで構成されます。エージェントは：
  - <strong>ユーザーメッセージを処理</strong>し、Azure OpenAIモデルを用いて応答を生成します。
  - <strong>会話コンテキストに基づきツールを自動呼び出し</strong>します。
  - <strong>複数のやり取りにわたり会話状態を維持</strong>します。

  以下はエージェント作成のコードスニペットです：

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

    response = await agent.run("Hello, World!")
    print(response)
    ```

- <strong>ツール</strong>。フレームワークはPython関数として定義され、エージェントが自動で呼び出せるツールをサポートします。ツールはエージェント作成時に登録されます：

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

- <strong>マルチエージェント調整</strong>。異なる専門領域を持つ複数のエージェントを作成し、その作業を調整できます：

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

- **Azureアイデンティティ統合**。`AzureCliCredential`(または`DefaultAzureCredential`)を使った安全でキー不要の認証を提供し、APIキーの直接管理を不要にします。

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service（旧称 Azure AI Agent Service）は、エージェントの構築、デプロイ、およびスケーリング向けのマネージドプラットフォームです。プロンプトエージェント、音声ベースのプロンプトエージェント、ホスト型エージェントをサポートし、Microsoft Foundryによるモデルやツールを備えています。

Foundryはアイデンティティ、スケーリング、監視を提供します。エージェントタイプの選択により、Foundryがオーケストレーションを管理するか、自身のエージェントコードを実行するかが決まります。

本コースではMicrosoft Agent FrameworkをFoundry Agent Service V2と共に使用します。Foundryが管理するホスティングを望む場合は、フレームワークコードをホスト型エージェントとしてデプロイします。

プレビューの状態は機能によります。Microsoft Copilot harness (プレビュー)はオプションのランタイムであり、サービス全体の状態ではありません。

以下のSDKコード例やスレッド/ラン概念は古いAgent Service APIを示しており、本コースのV2 Responses APIスタックではありません。[現在のプロンプトエージェントドキュメント](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)を参照してください。古い例ではユーザー定義ツール付きのエージェントを作成しています：

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### コア概念

Microsoft Foundry Agent Serviceのコア概念は以下のとおりです：

- <strong>エージェント</strong>。Microsoft Foundry Agent ServiceはMicrosoft Foundryと統合しています。Microsoft Foundry内でのAIエージェントは「スマート」なマイクロサービスとして機能し、質問応答（RAG）、アクション実行、またはワークフローの完全自動化に利用されます。これは、生成AIモデルの力とリアルワールドデータソースにアクセス・連携するためのツールの組み合わせによって実現されます。エージェントの例はこちら：

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    この例では、モデル`gpt-5-mini`、名前`my-agent`、指示`You are helpful agent`でエージェントが作成され、コード解釈タスクを実行するためのツールやリソースを備えています。

- <strong>スレッドとメッセージ</strong>。スレッドはエージェントとユーザー間の会話または対話を表す重要な概念です。スレッドは会話の進行を追跡し、文脈情報を保存し、対話の状態を管理します。スレッドの例はこちら：

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    上記コードでスレッドが作成され、その後スレッドにメッセージが送信されます。`create_and_process_run`を呼び出すことでエージェントにスレッド上で作業を行うよう指示します。最後にメッセージを取得・ログに出力してエージェントの応答を確認します。メッセージはテキスト、画像、ファイルなど多様なタイプがあり、例えば画像またはテキスト形式の応答が生成される場合があります。開発者はこれらの情報を基に応答をさらに処理したりユーザーに提示したりできます。

- **Microsoft Agent Frameworkとの統合**。Microsoft Foundry Agent ServiceはMicrosoft Agent Frameworkとシームレスに連携し、`FoundryChatClient`を使ってエージェントを構築し、Agent Serviceを通じて本番環境で展開可能です。

<strong>ユースケース</strong>：Microsoft Foundry Agent Serviceは安全でスケーラブルなAIエージェントの展開が必要なエンタープライズアプリケーション向けに設計されています。

## これらのアプローチの違いは？
 
重なる部分はありますが、設計、機能、ターゲットユースケースの点で重要な違いがあります：
 
- **Microsoft Agent Framework (MAF)**：ツール呼び出し、会話管理、Azureアイデンティティ統合を備えた本番環境向けのAIエージェント構築SDK。
- **Microsoft Foundry Agent Service**：Microsoft Foundry内のエージェント用プラットフォームおよび展開サービス。Azure OpenAI、Azure AI Search、Bing Search、コード実行などのサービスとビルトイン接続を提供。
 
どちらを選べばいいかまだ迷っていますか？

### ユースケース
 
よくあるユースケースを見て、選択の助けにしましょう：
 
> 質問：本番向けのAIエージェントアプリケーションをすぐに構築したいです
>

>回答：Microsoft Agent Frameworkが最適です。`FoundryChatClient`経由で簡単でPython的なAPIを提供し、わずか数行のコードでツール付きのエージェントを定義できます。

>質問：AzureのSearchやコード実行などを含むエンタープライズグレードの展開が必要です
>
>回答：Microsoft Foundry Agent Serviceが最適です。複数モデル、Azure AI Search、Bing Search、Azure Functionsのビルトイン機能を持つプラットフォームサービスで、Foundry Portalでエージェント構築・大規模展開が容易です。
 
> 質問：まだ迷っています。どちらか一つだけ教えてください
>
> 回答：まずはMicrosoft Agent Frameworkでエージェントを構築し、必要に応じてMicrosoft Foundry Agent Serviceで本番運用・スケーリングを行うことをお勧めします。この方法ならエージェントロジックの素早い反復とエンタープライズ展開への明確な道筋が確保できます。
 
表にして主要な違いをまとめましょう：

| フレームワーク | フォーカス | コア概念 | ユースケース |
| --- | --- | --- | --- |
| Microsoft Agent Framework | ツール呼び出しを備えた効率的なエージェントSDK | エージェント、ツール、Azure Identity | AIエージェントの構築、ツール利用、マルチステップワークフロー |
| Microsoft Foundry Agent Service | 柔軟なモデル、エンタープライズセキュリティ、コード生成、ツール呼び出し | モジュール性、コラボレーション、プロセスオーケストレーション | 安全かつスケーラブルで柔軟なAIエージェントの展開 |

## Microsoftのエージェントタイプの概要

Microsoftはプラットフォーム別にエージェントを分類するため、同じ用語が異なる選択肢を指すことがあります。最初に問うべきは：<strong>オーケストレーションとランタイムは誰が所有するのか—Microsoftかあなたか？</strong>オーケストレーションとは次に何をするかを決めること：モデルを呼ぶ、ツールを使う、もしくは作業を委任することです。ランタイムはそれらの手順を実行する環境です。

その質問はレッスン01の動作ベースのエージェントタイプとは分けて考えましょう。目的志向の旅行アシスタントは複数のMicrosoftプラットフォームを利用するかもしれません。ここでは、構築と実行方法を選ぶのであり、その目的は変えません。まずエージェントの実行のどの部分を所有する必要があるかを決め、その後プラットフォームの選択肢を比較します。

### Microsoft 365 Copilot

ユーザーがMicrosoft 365 Copilotで作業する場合、Copilot自身のエンジンを拡張するか、自分のエンジンを持つエージェントに接続するか選択します。どちらの方法でもエージェントを作業場所に配置できますが、重要な違いはモデルとオーケストレーションを誰が制御するかです。

| タイプ | 内容 | 誰が実行 | 使用ツール |
| --- | --- | --- | --- |
| 宣言型エージェント | Copilotのオーケストレーターとモデルに指示、知識、アクションを追加。Microsoft 365のセキュリティ、コンプライアンス、責任あるAI要件を継承。 | MicrosoftがMicrosoft 365内でエンジンを実行。追加のエージェントホスティング不要。 | Agent BuilderまたはCopilot Studio。サポートされるプロコードシナリオには現在Work IQ Dev Toolsが推奨。 |
| カスタムエンジンエージェント | 複雑で自律的、またはエージェント間シナリオ向けにモデルやオーケストレーション、知識、スキルを自由に選択可能。 | Copilot内蔵のオーケストレーション外で選択したエンジンが実行。カスタムソリューションはMicrosoft 365外でのホスティングが必要；Copilot Studioは管理オプションを提供。 | Copilot Studio、Microsoft 365 Agents SDK/Toolkit、Microsoft Agent Framework。 |

エージェントが表示されるアプリだけで選ばないでください。TeamsやOutlookの体験だからといって自動的に宣言型エージェントとは限りません。その体験の背後に独自のモデルとオーケストレーションが必要なら、カスタムエンジンエージェントを検討しましょう。カスタムエンジンの場合、セキュリティ、コンプライアンス、責任あるAI要件の遵守も自分で確保する必要があります。

### Microsoft Foundry Agent Service

Azureでは、Foundry Agent Serviceが設定ベースとコードベースの選択肢を提供します。指示、モデル、ツールで必要なものを説明する場合はプロンプトエージェントを選択してください。アプリがフレームワークとオーケストレーションを提供する際はホステッドエージェントを選択します。

| タイプ | 内容 | 誰が実行する | 選ぶ条件 |
| --- | --- | --- | --- |
| プロンプトエージェント | モデル、指示、ツールのバージョン管理された設定。Responses API経由で呼び出す。 | Foundryがオーケストレーションとランタイムを実行。 | オーケストレーションコードを展開せず最速の道を望む場合。 |
| 音声ベースのプロンプトエージェント | Voice Live経由で接続されるリアルタイム音声エージェント。 | Foundryが音声オーケストレーションを管理。 | 音声オーケストレーションをホストせずに音声対話が必要な場合。 |
| ホステッドエージェント | Microsoft Agent FrameworkやLangGraphなどのコードとフレームワークをコンテナで実行。 | エージェントロジックは自分で所有；Foundryはエンドポイント、ID管理、スケーリング、可観測性を提供。 | 独自のフレームワーク、状態管理、ミドルウェア、マルチエージェントオーケストレーションが必要な場合。コースのAgent Frameworkコードはこの展開経路を使用。 |

Foundry呼び出しに保存済みエージェントは不要です。アプリケーションがリクエストごとにモデル、指示、ツールを提供する場合はResponses APIを直接呼び出してください。この選択肢は保存されたプロンプトエージェントと区別してください：エージェント定義はバージョン管理されたFoundryエージェントリソースではなくアプリ内に存在します。

> [!NOTE]
> Foundry の宣言型ワークフロー (プレビュー) は 2026 年 12 月 1 日に廃止されました。代わりに Microsoft Agent Framework を使用したコードベースのオーケストレーションをご利用ください。この廃止はホストされたエージェントのコードベースのオーケストレーションには影響しません。[ワークフロー移行ガイダンス](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code) を参照してください。

### Microsoft Copilotハーネス — 新しいエージェントタイプではなくランタイム

ハーネスはエージェントループを実行するモデルのエンジンです。<strong>Microsoft Copilot ハーネス（プレビュー）</strong>は、実行時に次のステップを決定し、ツールを呼び出し、スキルを適用し、サンドボックス内でファイルを扱い、タスクをサブエージェントに委任します。Microsoft がそのループとサンドボックスを管理し、あなたは知識、スキル、およびツールを提供します。

<strong>Foundry（パブリックプレビュー）</strong>では（2026年10月28日発表）、ハーネスはプロンプトエージェント用のオプションのランタイムです。リソースは引き続きプロンプトエージェントのままで、Responses APIを通じて呼び出されます。このランタイムを選択しても、あなたのエージェントがホストされたエージェントになるわけではありません。

これには、組み込みのファイルシステム、シェル、ウェブ取得、サブエージェントツールに加え、サポートされるMCPツールや`SKILL.md`としてパッケージ化されたフォルダーで再利用可能なスキルが含まれます。各会話には個別のサンドボックス化された作業スペースが割り当てられます。この考え方は[レッスン12のコンテキストエンジニアリング](../12-context-engineering/README.md)に関連付けてください：スキルはエージェントに再利用可能な手順と作業に必要なコンテキストを提供します。

**Copilot Studio (プレビュー)** では、harness は標準 harness の代替手段です。明示的な会話トピックを作成するのではなく、自然言語でエージェントを記述します。スキルはプロンプトツールに置き換わり、フックはトピックに置き換わり、コードインタープリターが組み込まれています。メモリ (プレビュー) は前の対話からのコンテキストを追加します。基礎となるメモリの概念については [Lesson 13](../13-agent-memory/README.md) を参照してください。これらのエージェントの構築、テスト、評価、使用は、使用ベースの課金によって Copilot クレジットを消費する場合があります。

選択する前にプレビューの範囲を確認してください。Foundry では、エージェントを作成するときにのみ harness を選択します。既存のエージェントを切り替えることはできず、BYOM（Bring Your Own Model）はサポートされていません。Copilot Studio でも作成時に選択しますが、現在のドキュメントは標準 harness エージェントから harness パワードエージェントの作成をサポートしており、元に戻すことはサポートしていません。両プラットフォームが同一の移行オプションを持つとは限らないことに注意してください。Microsoft は Foundry harness プレビューを本番ワークロードには推奨していません。

### どちらを選べばいいですか？

> Q: 私のエージェントはTeamsやOutlookにあり、すべてをMicrosoftに任せたいです。
>
> A: Microsoft 365 Copilotのエンジンを使用した宣言型エージェントを選んでください。

> Q: Azureで最速のガバナンス付きエージェントが欲しいです。
>
> A: Foundryのプロンプトエージェントから始めてください。

> Q: 私のプロンプトエージェントは、複数ステップのファイル、ツール、スキルの処理が必要で、プレビューでも構いません。
>
> A: Microsoft Copilotハーネス（プレビュー）を使用するプロンプトエージェントを検討してください。

> Q: 自分のフレームワーク、状態管理、ミドルウェア、またはマルチエージェントのオーケストレーションが必要です。
>
> A: Foundryホステッドエージェントを選んでください。

> Q: 自分のモデルとオーケストレーションが必要ですが、ユーザーはMicrosoft 365 Copilotでエージェントに会います。
>
> A: カスタムエンジンエージェントを選択します。

経験則：**Microsoftにブレインを動かしてほしい？ 宣言的またはプロンプトエージェント。ブレインを自分で所有したい？ カスタムエンジンかホステッドエージェント。** ここでいう「ブレイン」とは、単なるモデル選択ではなくオーケストレーションを指します。

### 知識チェック

**1. Microsoft Copilotハーネスは新しいエージェントタイプですか？**

<details>
<summary>回答</summary>

いいえ。それは実行時の選択であり、Foundryのプロンプトエージェントはプロンプトエージェントのままです。
</details>

**2. どのFoundryエージェントタイプがMicrosoft Agent Frameworkのコードを展開しますか？**

<details>
<summary>回答</summary>

ホストされたエージェントです。
</details>

**3. どのMicrosoft 365エージェントタイプがCopilot独自のオーケストレーターを使用しますか？**

<details>
<summary>回答</summary>

宣言型エージェントです。
</details>

## 既存のAzureエコシステムツールを直接統合できますか、それともスタンドアロンのソリューションが必要ですか？

答えは「はい」です。特にMicrosoft Foundry Agent Serviceは他のAzureサービスとシームレスに連携するように構築されているため、既存のAzureエコシステムのツールを直接統合できます。例えば、Bing、Azure AI Search、Azure Functionsなどを統合することが可能です。また、Microsoft Foundryとの深い統合もあります。

Microsoft Agent Frameworkは`FoundryChatClient`とAzureのID管理を通じてAzureサービスと統合されており、エージェントツールからAzureサービスを直接呼び出せます。

## サンプルコード

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AIエージェントフレームワークについて他に質問はありますか？

他の学習者と交流し、オフィスアワーに参加し、AIエージェントの質問に答えてもらうには、[Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)に参加してください。

## 参考文献

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Frameworkの概要</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilotの宣言型エージェントとカスタムエンジンエージェントの比較</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Serviceの概要</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundryにおけるプロンプトエージェント</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">プロンプトエージェントと Microsoft Copilot ハーネスの使用 (プレビュー)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry での Microsoft Copilot ハーネス発表 (2026年10月28日)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio での Microsoft Copilot ハーネス (プレビュー)</a>

## 前のレッスン

[AIエージェントとエージェントのユースケースの紹介](../01-intro-to-ai-agents/README.md)

## 次のレッスン

[エージェント設計パターンの理解](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->