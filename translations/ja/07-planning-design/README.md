[![計画設計パターン](../../../translated_images/ja/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(上の画像をクリックすると、このレッスンの動画を視聴できます)_

# 計画設計

## はじめに

このレッスンでは、次の内容を扱います

* 明確な全体目標を定義し、複雑なタスクを管理しやすいタスクに分割する。
* 構造化出力を活用して、より信頼性が高く、機械で読み取りやすい応答を実現する。
* イベント駆動型のアプローチを適用し、動的なタスクや予期しない入力に対処する。

## 学習目標

このレッスンを完了すると、次のことを理解できるようになります。

* AI エージェントの全体目標を特定して設定し、達成すべき内容を明確に把握できるようにする。
* 複雑なタスクを管理しやすいサブタスクに分解し、論理的な順序に整理する。
* エージェントに適切なツール（検索ツールやデータ分析ツールなど）を用意し、それらをいつ、どのように使用するかを決定し、発生する予期しない状況に対処する。
* サブタスクの結果を評価し、パフォーマンスを測定し、最終的な出力を改善するためにアクションを繰り返し見直す。

## 全体目標の定義とタスクの分解

![目標とタスクの定義](../../../translated_images/ja/defining-goals-tasks.d70439e19e37c47a.webp)

現実世界のほとんどのタスクは、1 つのステップで取り組むには複雑すぎます。AI エージェントの計画と行動を導くには、簡潔な目標が必要です。たとえば、次の目標を考えてみましょう。

    "Generate a 3-day travel itinerary."

目標を述べるのは簡単ですが、それでも明確化が必要です。目標が明確であればあるほど、エージェント（および人間の協力者）は、フライトの選択肢、ホテルのおすすめ、アクティビティの提案を含む包括的な旅程の作成など、適切な成果の実現に集中できます。

### タスクの分解

大規模または複雑なタスクは、目標指向の小さなサブタスクに分割すると、より管理しやすくなります。
旅行の旅程の例では、目標を次のように分解できます。

* フライトの予約
* ホテルの予約
* レンタカー
* パーソナライズ

その後、各サブタスクを専用のエージェントやプロセスで処理できます。あるエージェントは最適な航空券の検索に特化し、別のエージェントはホテルの予約を担当する、といった具合です。調整役または「下流」のエージェントは、これらの結果をまとめて、エンドユーザーに一貫した旅程を提示できます。

このモジュール型のアプローチでは、段階的な拡張も可能です。たとえば、食事のおすすめや現地のアクティビティの提案を担当する専門エージェントを追加し、時間をかけて旅程を改善できます。

### 構造化出力

大規模言語モデル（LLM）は、下流のエージェントやサービスが解析・処理しやすい構造化出力（例: JSON）を生成できます。これは、計画の出力を受け取った後にこれらのタスクを実行できるマルチエージェントのコンテキストで特に役立ちます。

次の Python スニペットでは、目標をサブタスクに分解し、構造化された計画を生成するシンプルな計画エージェントを示します。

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

### マルチエージェントのオーケストレーションを使用する計画エージェント

この例では、セマンティックルーターエージェントがユーザーのリクエスト（例: 「旅行のホテルの計画が必要です。」）を受け取ります。

次に、プランナーは以下を行います。

* ホテルの計画を受け取る: プランナーはユーザーのメッセージを受け取り、システムプロンプト（利用可能なエージェントの詳細を含む）に基づいて、構造化された旅行計画を生成します。
* エージェントとそのツールを一覧表示する: エージェントレジストリには、エージェント（フライト、ホテル、レンタカー、アクティビティなどを担当）と、それらが提供する関数やツールの一覧が含まれています。
* 計画を該当するエージェントにルーティングする: サブタスクの数に応じて、プランナーはメッセージを専用のエージェントに直接送信する（単一タスクのシナリオの場合）か、グループチャットマネージャーを介して調整する（マルチエージェントの協働の場合）かを決定します。
* 結果を要約する: 最後に、プランナーは生成された計画をわかりやすく要約します。
次の Python コードサンプルでは、これらの手順を示します。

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

以下は前のコードの出力です。この構造化出力を使用して、`assigned_agent` にルーティングし、エンドユーザー向けに旅行計画を要約できます。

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

[Foundry ノートブックのセットアップ](../00-course-setup/README.md#verify-your-setup)を完了し、[計画ノートブック](./code_samples/07-python-agent-framework.ipynb)を実行してください。予約ツールはシミュレートされているため、旅行サービスの認証情報は必要ありません。

### 反復的な計画

タスクによっては、やり取りや再計画が必要になる場合があり、あるサブタスクの結果が次のサブタスクに影響します。たとえば、フライトの予約中に予期しないデータ形式をエージェントが検出した場合、ホテルの予約に進む前に戦略を調整する必要があるかもしれません。

さらに、ユーザーからのフィードバック（たとえば、人がより早い便を希望すると決めること）が部分的な再計画のきっかけになる場合があります。この動的かつ反復的なアプローチにより、最終的な解決策が現実世界の制約や変化するユーザーの好みに合致することが保証されます。

例: サンプルコード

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

より包括的な計画については、複雑なタスクを解決するための Magnetic One の<a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">ブログ記事</a>をご覧ください。

## まとめ

この記事では、定義済みの利用可能なエージェントを動的に選択できるプランナーを作成する方法の例を見てきました。プランナーの出力はタスクを分解し、エージェントに割り当てて実行できるようにします。エージェントは、タスクの実行に必要な関数やツールにアクセスできることを前提としています。エージェントに加えて、リフレクション、要約、ラウンドロビンチャットなどの他のパターンを組み込んで、さらにカスタマイズすることもできます。

## 追加リソース

Magentic One - 複雑なタスクを解決するための汎用マルチエージェントシステムで、複数の難易度の高いエージェントベンチマークで優れた成果を上げています。参考資料: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>。この実装では、オーケストレーターがタスク固有の計画を作成し、利用可能なエージェントにタスクを委任します。計画に加えて、オーケストレーターはタスクの進捗を監視し、必要に応じて計画を立て直す追跡メカニズムも使用します。

### 計画設計パターンについてさらに質問がありますか？

[Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) に参加して、他の学習者と交流し、オフィスアワーに参加して、AI エージェントに関する質問への回答を得ましょう。

## 前のレッスン

[信頼できる AI エージェントの構築](../06-building-trustworthy-agents/README.md)

## 次のレッスン

[マルチエージェント設計パターン](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->