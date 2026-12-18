[![規劃設計模式](../../../translated_images/zh-TW/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(點擊上方圖片觀看本課程影片)_

# 規劃設計

## 簡介

本課程將介紹

* 定義明確的整體目標，並將複雜任務拆解為易於管理的子任務。
* 善用結構化輸出，讓回應更可靠且易於機器讀取。
* 採用事件驅動的方法，處理動態任務和意外輸入。

## 學習目標

完成本課程後，你將了解如何：

* 為 AI 代理程式識別並設定整體目標，確保它清楚知道需要達成什麼。
* 將複雜任務拆解為易於管理的子任務，並依照合理的順序排列。
* 為代理程式配備合適的工具 (例如搜尋工具或資料分析工具)，決定何時及如何使用這些工具，並處理隨之而來的意外情況。
* 評估子任務的結果、衡量成效，並反覆調整行動以改善最終輸出。

## 定義整體目標並拆解任務

![定義目標與任務](../../../translated_images/zh-TW/defining-goals-tasks.d70439e19e37c47a.webp)

大多數現實世界的任務都過於複雜，無法一步完成。AI 代理程式需要一個簡潔的目標，來引導規劃和行動。舉例來說，請考慮以下目標：

    "Generate a 3-day travel itinerary."

雖然這個目標很容易陳述，但仍需要進一步明確化。目標越清楚，代理程式 (及任何人類協作者) 就越能專注於達成正確的結果，例如建立一份完整的行程，包含航班選項、飯店推薦和活動建議。

### 任務拆解

將大型或複雜的任務拆分為較小且以目標為導向的子任務，就能讓任務更易於管理。
以旅遊行程為例，你可以將目標拆解為：

* 預訂航班
* 預訂飯店
* 租車
* 個人化

接著，可以交由專門的代理程式或流程處理各個子任務。一個代理程式可能專門搜尋最優惠的航班，另一個則負責預訂飯店，以此類推。接著，協調代理程式或「下游」代理程式可以將這些結果整合成一份完整的行程，提供給終端使用者。

這種模組化方法也能逐步擴充。例如，你可以新增專門提供餐飲推薦或當地活動建議的代理程式，並隨著時間不斷完善行程。

### 結構化輸出

大型語言模型 (LLM) 可以產生結構化輸出 (例如 JSON) 讓下游代理程式或服務更容易剖析和處理。這在多代理程式情境中特別實用，因為我們可以在收到規劃輸出後，據此執行這些任務。

以下 Python 程式碼片段示範簡單的規劃代理程式如何將目標拆解為子任務，並產生結構化計畫：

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

在這個範例中，Semantic Router Agent 會接收使用者的請求 (例如：「我需要為旅程規劃飯店。」).

接著，規劃器會：

* 接收飯店計畫：規劃器會接收使用者的訊息，並根據系統提示 (其中包含可用代理程式的詳細資訊)，產生結構化的旅遊計畫。
* 列出代理程式及其工具：代理程式登錄表會保存代理程式清單 (例如負責航班、飯店、租車和活動的代理程式) 以及這些代理程式提供的函式或工具。
* 將計畫路由至相應的代理程式：根據子任務的數量，規劃器可以直接將訊息傳送給專責代理程式 (適用於單一任務情境) ，或透過群組聊天管理器進行協調，以支援多代理程式協作。
* 摘要結果：最後，規劃器會摘要產生的計畫，讓內容更清楚。
以下 Python 程式碼範例說明這些步驟：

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

以下是前述程式碼的輸出，接著你可以使用這項結構化輸出，將內容路由至 `assigned_agent` ，並向終端使用者摘要旅遊計畫。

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

完成 [Foundry 筆記本設定](../00-course-setup/README.md#verify-your-setup)，然後執行 [規劃筆記本](./code_samples/07-python-agent-framework.ipynb)。其中的預訂工具為模擬工具，不需要任何旅遊服務憑證。

### 反覆規劃

有些任務需要來回調整或重新規劃，其中一個子任務的結果會影響下一個子任務。例如，若代理程式在預訂航班時發現意料之外的資料格式，就可能需要調整策略，再繼續處理飯店預訂。

此外，使用者回饋 (例如使用者決定偏好較早的航班) 也可能觸發局部重新規劃。這種動態且反覆調整的方法，可確保最終解決方案符合現實條件和不斷變化的使用者偏好。

範例程式碼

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

如需更全面的規劃，請參閱 Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">部落格文章</a> 了解如何解決複雜任務。

## 摘要

本文透過範例說明如何建立規劃器，讓它能動態選取已定義且可用的代理程式。規劃器的輸出會拆解任務並指派代理程式，以便執行。假設這些代理程式可以使用執行任務所需的函式/和工具。除了代理程式之外，你還可以加入反思、摘要器和循環聊天等其他模式，進一步自訂系統。

## 其他資源

Magentic One——用於解決複雜任務的通用多代理程式系統，並在多項具挑戰性的代理程式基準測試中取得亮眼成果。參考資料： <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>。在此實作中，協調器會建立特定任務的計畫，並將這些任務委派給可用的代理程式。除了規劃之外，協調器也會採用追蹤機制監控任務進度，並視需要重新規劃。

### 對規劃設計模式有更多疑問嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 與其他學習者交流、參加辦公時間，並獲得 AI 代理程式相關問題的解答。

## 上一課

[打造可信任的 AI 代理程式](../06-building-trustworthy-agents/README.md)

## 下一課

[多代理程式設計模式](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->