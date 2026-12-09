[![規劃設計模式](../../../translated_images/zh-TW/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(點擊上方圖片觀看本課程影片)_

# 規劃設計

## 簡介

本課程將涵蓋

* 設定明確的整體目標，並將複雜任務拆解成容易管理的小任務。
* 善用結構化輸出，產生更可靠且機器可讀的回應。
* 採用事件驅動的方法來處理動態任務和非預期輸入。

## 學習目標

完成本課程後，您將了解：

* 如何為 AI 代理程式設定整體目標，確保其明確知道需要達成的目標。
* 如何將複雜任務分解成容易管理的子任務，並依照合理的順序安排。
* 如何為代理程式配備合適的工具（例如搜尋工具或資料分析工具）、決定使用時機與方式，並處理發生的非預期狀況。
* 如何評估子任務的結果、衡量成效，並反覆調整行動以改善最終輸出。

## 設定整體目標並拆解任務

![設定目標與任務](../../../translated_images/zh-TW/defining-goals-tasks.d70439e19e37c47a.webp)

大多數真實世界的任務都過於複雜，無法一步完成。AI 代理程式需要明確精簡的目標，才能據此規劃並採取行動。例如，請考慮以下目標：

    "Generate a 3-day travel itinerary."

雖然這個目標很容易表述，但仍需要進一步明確化。目標越明確，代理程式（以及任何協作者）就越能專注於達成正確的結果，例如製作一份完整的行程表，包含航班選項、飯店推薦和活動建議。

### 任務分解

將大型或複雜的任務拆分成較小、以目標為導向的子任務，就能讓任務更容易管理。
以旅遊行程為例，您可以將目標拆解為：

* 預訂航班
* 預訂飯店
* 租車
* 個人化安排

接著，可以交由專門的代理程式或流程來處理各個子任務。一個代理程式可能專門搜尋最優惠的航班，另一個則負責飯店預訂，依此類推。之後，負責協調的「下游」代理程式可以彙整這些結果，為使用者編排出一份完整連貫的行程。

這種模組化方法也能逐步擴充。例如，您可以新增專門提供美食推薦或當地活動建議的代理程式，並隨時間調整行程。

### 結構化輸出

大型語言模型（LLM）可以產生結構化輸出（例如 JSON），讓下游代理程式或服務更容易剖析和處理。在多代理程式情境中，這特別實用，因為我們可以在收到規劃輸出後執行這些任務。

以下 Python 程式碼片段示範一個簡易的規劃代理程式，如何將目標分解成子任務並產生結構化計畫：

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

### 具備多代理程式協作協調功能的規劃代理程式

在這個範例中，語意路由代理程式會收到使用者的請求（例如：「我需要為我的旅程規劃飯店。」）。

接著，規劃器會：

* 接收飯店規劃需求：規劃器會接收使用者的訊息，並根據系統提示（包含可用的代理程式詳細資訊）產生結構化的旅遊計畫。
* 列出代理程式及其工具：代理程式登錄檔會列出代理程式（例如負責航班、飯店、租車和活動的代理程式），以及它們提供的函式或工具。
* 將計畫路由至相應的代理程式：依據子任務的數量，規劃器會直接將訊息傳送給專門的代理程式（適用於單一任務情境），或透過群組聊天管理器協調多代理程式合作。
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

以下是前述程式碼的輸出，接著您可以使用這項結構化輸出將內容路由至 `assigned_agent`，並向使用者摘要旅遊計畫。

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

完成 [Foundry 筆記本設定](../00-course-setup/README.md#verify-your-setup)，然後執行[規劃筆記本](./code_samples/07-python-agent-framework.ipynb)。其中的預訂工具為模擬工具；不需要任何旅遊服務憑證。

### 反覆規劃

有些任務需要來回調整或重新規劃，其中一個子任務的結果會影響下一個子任務。例如，如果代理程式在預訂航班時發現非預期的資料格式，就可能需要先調整策略，再繼續預訂飯店。

此外，使用者回饋（例如使用者決定偏好較早的航班）也可能觸發部分重新規劃。這種動態、反覆調整的方法可確保最終方案符合真實世界的限制，以及不斷變化的使用者偏好。

例如，程式碼範例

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

如需更全面的規劃，請參閱 Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">部落格文章</a>，了解如何解決複雜任務。

## 摘要

本文透過範例說明如何建立規劃器，讓它能動態選擇已定義且可用的代理程式。規劃器的輸出會分解任務並指派代理程式，以便執行。我們假設代理程式可以使用執行任務所需的函式／工具。除了代理程式之外，您也可以加入反思、摘要器和循環聊天等其他模式，進一步自訂。

## 其他資源

Magentic One — 一套通用型多代理程式系統，旨在解決複雜任務，並在多項具挑戰性的代理程式基準測試中取得令人印象深刻的成果。參考資料：<a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>。在此實作中，協調器會建立特定任務的計畫，並將任務委派給可用的代理程式。除了規劃之外，協調器也會使用追蹤機制監控任務進度，並視需要重新規劃。

### 對規劃設計模式還有其他問題嗎？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者交流、參加線上答疑時段，並獲得 AI 代理程式相關問題的解答。

## 上一課

[打造值得信賴的 AI 代理程式](../06-building-trustworthy-agents/README.md)

## 下一課

[多代理程式設計模式](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->