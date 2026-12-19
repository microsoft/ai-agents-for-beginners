[![計画設計パターン](../../../translated_images/ja/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(上の画像をクリックすると、このレッスンの動画を視聴できます)_

# 計画の設計

## はじめに

このレッスンでは、次の内容を取り上げます

* 明確な全体目標を定め、複雑なタスクを管理しやすいタスクに分解する。
* 構造化出力を活用して、より信頼性が高く機械可読な応答を生成する。
* イベント駆動型のアプローチを適用し、動的なタスクや予期しない入力に対応する。

## 学習目標

このレッスンを終えると、次の内容を理解できるようになります。

* AIエージェントが達成すべきことを明確に把握できるよう、全体目標を特定して設定する。
* 複雑なタスクを管理しやすいサブタスクに分解し、論理的な順序に整理する。
* エージェントに適切なツールを用意し (例：検索ツールやデータ分析ツール)それらをいつ、どのように使うかを決め、発生する予期しない状況にも対処する。
* サブタスクの成果を評価し、パフォーマンスを測定して、最終出力を改善するためにアクションを繰り返し見直す。

## 全体目標の設定とタスクの分解

![目標とタスクの定義](../../../translated_images/ja/defining-goals-tasks.d70439e19e37c47a.webp)

現実世界のタスクの多くは、1つのステップだけで取り組むには複雑すぎます。AIエージェントが計画や行動を進めるには、簡潔な目標が必要です。たとえば、次の目標を考えてみましょう。

    "Generate a 3-day travel itinerary."

簡潔に述べるのは簡単ですが、さらに明確にする必要があります。目標が明確であればあるほど、エージェントは (人間の協力者とともに) 適切な成果を達成することに集中できます。たとえば、フライトの選択肢、ホテルのおすすめ、アクティビティの提案を含む包括的な旅程を作成できます。

### タスクの分解

大規模または複雑なタスクは、目標指向の小さなサブタスクに分割すると、より管理しやすくなります。
旅行の旅程の例では、目標を次のように分解できます。

* フライトの予約
* ホテルの予約
* レンタカーの手配
* 個人に合わせた提案

それぞれのサブタスクは、専用のエージェントやプロセスで処理できます。あるエージェントは最安のフライトを探すことに特化し、別のエージェントはホテルの予約を担当する、といった具合です。その後、調整役となる「下流」のエージェントが、これらの結果をまとめて、エンドユーザー向けの一貫した旅程を作成できます。

このモジュール型のアプローチでは、段階的な機能強化も可能です。たとえば、食事のおすすめや現地のアクティビティの提案を専門とするエージェントを追加し、時間をかけて旅程を改善できます。

### 構造化出力

大規模言語モデル (LLM) は構造化出力を生成でき (例：JSON) そのため、後続のエージェントやサービスで解析・処理しやすくなります。これは、計画の出力を受け取った後にこれらのタスクを実行できるマルチエージェントの環境で特に役立ちます。

次のPythonコードは、目標をサブタスクに分解し、構造化された計画を生成するシンプルな計画エージェントの例です。

```python
from pydantic import BaseModel
from enum import Enum
from typing import List, Optional, Union
import json
import os
from typing import Optional
from pprint import pprint
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model
class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum  # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Define the user message
system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Provide your response in JSON format with the following structure:
{'main_task': 'Plan a family trip from Singapore to Melbourne.',
 'subtasks': [{'assigned_agent': 'flight_booking',
               'task_details': 'Book round-trip flights from Singapore to '
                               'Melbourne.'}
    Below are the available agents specialised in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text
pprint(json.loads(response_content))
```

### マルチエージェントオーケストレーションを備えた計画エージェント

この例では、Semantic Router Agentがユーザーのリクエストを受け取ります (例：「旅行のホテルプランが必要です。」).

次に、プランナーは以下を行います。

* ホテルプランを受け取る：プランナーはユーザーのメッセージを受け取り、システムプロンプトに基づいて (利用可能なエージェントの詳細を含む)構造化された旅行プランを生成します。
* エージェントとそのツールを一覧表示する：エージェントレジストリには、エージェントの一覧が登録されています (例：フライト、ホテル、レンタカー、アクティビティを担当するエージェント) および各エージェントが提供する関数やツールも登録されています。
* プランを各エージェントに振り分ける：サブタスクの数に応じて、プランナーはメッセージを専用エージェントに直接送信するか (単一タスクの場合) マルチエージェントでの協調作業には、グループチャットマネージャーを介して調整します。
* 結果を要約する：最後に、プランナーは生成されたプランをわかりやすく要約します。
次のPythonコードの例は、これらの手順を示しています。

```python

from pydantic import BaseModel

from enum import Enum
from typing import List, Optional, Union

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model

class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool
import json
import os
from typing import Optional

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the client

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

from pprint import pprint

# Define the user message

system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text

# Print the response content after loading it as JSON

pprint(json.loads(response_content))
```

以下は前のコードの出力です。この構造化出力を使って、 `assigned_agent` エンドユーザー向けの旅行プランを振り分け、要約できます。

```json
{
    "is_greeting": "False",
    "main_task": "Plan a family trip from Singapore to Melbourne.",
    "subtasks": [
        {
            "assigned_agent": "flight_booking",
            "task_details": "Book round-trip flights from Singapore to Melbourne."
        },
        {
            "assigned_agent": "hotel_booking",
            "task_details": "Find family-friendly hotels in Melbourne."
        },
        {
            "assigned_agent": "car_rental",
            "task_details": "Arrange a car rental suitable for a family of four in Melbourne."
        },
        {
            "assigned_agent": "activities_booking",
            "task_details": "List family-friendly activities in Melbourne."
        },
        {
            "assigned_agent": "destination_info",
            "task_details": "Provide information about Melbourne as a travel destination."
        }
    ]
}
```

次の手順を完了してください： [Foundryノートブックのセットアップ](../00-course-setup/README.md#verify-your-setup)を完了してから、 [計画ノートブック](./code_samples/07-python-agent-framework.ipynb)を実行してください。予約ツールはシミュレーションであり、旅行サービスの認証情報は必要ありません。

### 反復的な計画

タスクによっては、やり取りを繰り返したり、計画を立て直したりする必要があります。あるサブタスクの結果が次のタスクに影響するためです。たとえば、フライトの予約中にエージェントが予期しないデータ形式を検出した場合、ホテルの予約に進む前に戦略を変更する必要があるかもしれません。

また、ユーザーからのフィードバックも (例：人間がより早い便を希望すると判断した場合) 部分的な計画の立て直しにつながることがあります。このような動的で反復的なアプローチにより、最終的な解決策を現実世界の制約や変化するユーザーの好みに合わせることができます。

コード例

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
#.. same as previous code and pass on the user history, current plan

system_prompt = """You are a planner agent to optimize the
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(
    input=user_message,
    instructions=system_prompt,
    context=f"Previous travel plan - {TravelPlan}",
)
# .. re-plan and send the tasks to respective agents
```

より包括的な計画については、ぜひこちらをご覧ください：Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">ブログ記事</a> 複雑なタスクの解決に関する内容です。

## まとめ

この記事では、利用可能なエージェントを動的に選択できるプランナーを作成する例を見てきました。プランナーの出力はタスクを分解し、実行できるようエージェントを割り当てます。エージェントはタスクの実行に必要な関数にアクセスできることを前提としています。/ツールに加えて、リフレクション、要約、ラウンドロビンチャットなどのパターンも取り入れて、さらにカスタマイズできます。

## その他のリソース

Magentic Oneは、複雑なタスクの解決を目的とする汎用マルチエージェントシステムで、複数の難易度の高いエージェントベンチマークで優れた結果を達成しています。参照先： <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>この実装では、オーケストレーターがタスクごとの計画を作成し、利用可能なエージェントにタスクを委任します。計画に加えて、タスクの進捗状況を追跡し、必要に応じて計画を立て直す仕組みも備えています。

### 計画設計パターンについて、さらに質問がありますか？

ぜひご参加ください： [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 他の学習者と交流したり、オフィスアワーに参加したり、AIエージェントに関する質問への回答を得たりできます。

## 前のレッスン

[信頼できるAIエージェントの構築](../06-building-trustworthy-agents/README.md)

## 次のレッスン

[マルチエージェント設計パターン](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->