[![規劃設計模式](../../../translated_images/zh-HK/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(按一下上方圖片以觀看本課程影片)_

# 規劃設計

## 簡介

本課程將涵蓋

* 定義清晰的整體目標，並將複雜任務拆解成易於管理的子任務。
* 善用結構化輸出，讓回應更可靠，並方便機器讀取。
* 採用事件驅動方式處理動態任務和意料之外的輸入。

## 學習目標

完成本課程後，你將了解如何：

* 識別並設定 AI 代理程式的整體目標，確保它清楚知道需要達成甚麼。
* 將複雜任務拆解成易於管理的子任務，並按邏輯順序安排。
* 為代理程式配備合適的工具 (例如搜尋工具或數據分析工具)，決定何時及如何使用這些工具，並處理出現的意外情況。
* 評估子任務的結果、衡量效能，並反覆調整行動以改善最終輸出。

## 定義整體目標並拆解任務

![定義目標和任務](../../../translated_images/zh-HK/defining-goals-tasks.d70439e19e37c47a.webp)

大部分現實世界的任務都過於複雜，無法一步完成。AI 代理程式需要明確簡潔的目標，以指引其規劃和行動。舉例來說，以下是其中一個目標：

    "Generate a 3-day travel itinerary."

雖然這個目標簡單易明，但仍需進一步完善。目標越清晰，代理程式 (及任何協作的人員) 就越能專注於達成理想成果，例如建立一份全面的行程，當中包括航班選項、酒店推介和活動建議。

### 任務拆解

將大型或複雜的任務拆分成較小、以目標為導向的子任務，會更容易管理。
以旅遊行程為例，你可以將目標拆解為：

* 預訂機票
* 預訂酒店
* 租車
* 個人化

之後可由專責代理程式或流程處理各項子任務。一個代理程式可能專門搜尋最優惠的航班，另一個則負責預訂酒店，依此類推。接着，協調代理程式或「下游」代理程式可將這些結果整合成一份連貫的行程，交給最終使用者。

這種模組化方法亦便於逐步改進。例如，你可以加入專責代理程式，提供美食推介或本地活動建議，並隨時間逐步完善行程。

### 結構化輸出

大型語言模型 (LLM) 可以產生結構化輸出 (例如 JSON) 讓下游代理程式或服務更容易剖析和處理。這在多代理程式情境中特別有用，因為收到規劃輸出後，我們便可以執行這些任務。

以下 Python 程式碼範例展示一個簡單的規劃代理程式，如何將目標拆解成子任務並產生結構化計劃：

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

### 採用多代理程式協調的規劃代理程式

在這個例子中，Semantic Router Agent 會收到使用者要求 (例如：「我需要一份旅程酒店計劃。」).

接着，規劃器會：

* 接收酒店計劃：規劃器會接收使用者的訊息，並根據系統提示 (包括可用代理程式的詳細資料)，產生結構化的旅遊計劃。
* 列出代理程式及其工具：代理程式登錄表會列出代理程式 (例如負責航班、酒店、租車和活動的代理程式) 以及它們提供的函式或工具。
* 將計劃路由至相應的代理程式：視乎子任務的數量，規劃器會直接將訊息傳送至專責代理程式 (適用於單一任務的情況) ，或透過群組聊天管理器協調多代理程式合作。
* 總結結果：最後，規劃器會總結產生的計劃，讓內容更清晰。
以下 Python 程式碼範例展示這些步驟：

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

以下是上一段程式碼的輸出；你可以使用這些結構化輸出，將內容路由至 `assigned_agent` 並向最終使用者總結旅遊計劃。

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

完成 [Foundry notebook 設定](../00-course-setup/README.md#verify-your-setup)，然後執行 [規劃 notebook](./code_samples/07-python-agent-framework.ipynb)。當中的預訂工具是模擬工具，無需旅遊服務憑證。

### 反覆規劃

有些任務需要來回互動或重新規劃，因為其中一個子任務的結果會影響下一個子任務。例如，如果代理程式在預訂航班時發現意料之外的數據格式，可能就需要調整策略，然後才繼續預訂酒店。

此外，使用者的意見 (例如有人決定改乘較早的航班) 亦可觸發局部重新規劃。這種動態、反覆調整的方法，可確保最終方案符合現實限制及不斷變化的使用者偏好。

例如程式碼範例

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

如要了解更全面的規劃方法，請參閱 Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">網誌文章</a> 以解決複雜任務。

## 摘要

本文探討了一個例子，說明如何建立規劃器，讓它能動態選擇已定義的可用代理程式。規劃器的輸出會拆解任務並指派代理程式，讓它們執行任務。假設這些代理程式可以存取執行任務所需的函式/工具。除了代理程式之外，你亦可以加入反思、摘要器和輪流發言聊天等其他模式，進一步自訂系統。

## 其他資源

Magentic One 是一個通用型多代理程式系統，用於解決複雜任務，並在多項具挑戰性的代理程式基準測試中取得出色成果。參考資料： <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>。在此實作中，協調器會建立特定任務的計劃，並將任務委派給可用的代理程式。除了規劃之外，協調器亦會採用追蹤機制監察任務進度，並按需要重新規劃。

### 對規劃設計模式有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加辦公時間，並解答你對 AI 代理程式的疑問。

## 上一課

[建立可信賴的 AI 代理程式](../06-building-trustworthy-agents/README.md)

## 下一課

[多代理程式設計模式](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->