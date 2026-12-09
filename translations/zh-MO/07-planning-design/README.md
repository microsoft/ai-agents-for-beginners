[![規劃設計模式](../../../translated_images/zh-MO/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(點擊上方圖片觀看本課程影片)_

# 規劃設計

## 簡介

本課程將涵蓋

* 訂立清晰的整體目標，並將複雜任務拆分為易於管理的任務。
* 利用結構化輸出，令回應更可靠且便於機器讀取。
* 採用事件驅動的方式，處理動態任務和意料之外的輸入。

## 學習目標

完成本課程後，你將了解如何：

* 為 AI 代理識別並設定整體目標，確保它清楚知道需要達成甚麼。
* 將複雜任務分解為易於管理的子任務，並將它們整理成合乎邏輯的順序。
* 為代理配備合適的工具（例如搜尋工具或數據分析工具），決定使用工具的時機和方式，並處理出現的意外情況。
* 評估子任務的結果、衡量效能，並反覆調整行動以改善最終輸出。

## 訂立整體目標並分解任務

![訂立目標和任務](../../../translated_images/zh-MO/defining-goals-tasks.d70439e19e37c47a.webp)

大多數現實世界的任務都過於複雜，無法一步完成。AI 代理需要一個簡潔的目標來指引其規劃和行動。例如，請考慮以下目標：

    "Generate a 3-day travel itinerary."

雖然這個目標表述簡單，但仍需要進一步完善。目標越清晰，代理（以及任何人類協作者）就越能專注於達成理想成果，例如建立一份內容全面的行程表，包含航班選項、酒店推薦和活動建議。

### 任務分解

將大型或複雜的任務拆分為較小、以目標為導向的子任務，會更易於管理。
以旅遊行程為例，你可以將目標分解為：

* 預訂航班
* 預訂酒店
* 租車
* 個人化安排

之後可由專門的代理或流程處理各個子任務。一個代理可以專門搜尋最優惠的機票，另一個則負責預訂酒店，以此類推。接着，協調代理或「下游」代理可以將這些結果整合成一份連貫的行程，交付給最終用戶。

這種模組化方式亦能逐步改善方案。例如，你可以加入專門提供美食推薦或本地活動建議的代理，並隨時間完善行程。

### 結構化輸出

大型語言模型（LLM）可以產生結構化輸出（例如 JSON），讓下游代理或服務更容易解析和處理。這在多代理環境中特別有用，因為我們可以在收到規劃輸出後執行這些任務。

以下 Python 程式碼片段示範一個簡單的規劃代理，如何將目標分解為子任務並產生結構化計劃：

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

### 使用多代理協調的規劃代理

在此範例中，語義路由代理會收到用戶請求（例如：「我需要為這次旅程安排酒店。」）。

規劃器接着會：

* 接收酒店計劃：規劃器會接收用戶訊息，並根據系統提示（包括可用代理的詳細資料）產生結構化的旅遊計劃。
* 列出代理及其工具：代理登錄表會列出各個代理（例如負責航班、酒店、租車和活動的代理），以及它們提供的函數或工具。
* 將計劃路由至相應代理：視乎子任務數量，規劃器會將訊息直接傳送給專責代理（適用於單一任務情況），或透過群組聊天管理器協調多代理協作。
* 概述結果：最後，規劃器會概述所產生的計劃，讓內容更清晰。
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

以下是前述程式碼的輸出，然後你可以使用此結構化輸出將內容路由至 `assigned_agent`，並向最終用戶概述旅遊計劃。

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

完成 [Foundry notebook 設定](../00-course-setup/README.md#verify-your-setup)，然後執行 [規劃 notebook](./code_samples/07-python-agent-framework.ipynb)。其預訂工具為模擬工具；無需旅遊服務憑證。

### 迭代規劃

有些任務需要反覆溝通或重新規劃，因為一個子任務的結果會影響下一個子任務。例如，如果代理在預訂航班時發現意料之外的數據格式，可能需要調整策略，然後才繼續預訂酒店。

此外，用戶回饋（例如有人決定想改乘較早的航班）亦可能觸發部分重新規劃。這種動態、迭代的方式可確保最終方案符合現實限制和不斷變化的用戶偏好。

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

如要進行更全面的規劃，請查看 Magnetic One 的<a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">網誌文章</a>，了解如何解決複雜任務。

## 摘要

在本文中，我們透過一個範例了解如何建立規劃器，讓它能動態選擇已定義的可用代理。規劃器的輸出會分解任務並指派代理，以便執行。這假設代理能存取執行任務所需的函數／工具。除了代理外，你亦可以加入反思、摘要器和輪流聊天等其他模式，進一步自訂方案。

## 其他資源

Magentic One - 一個用於解決複雜任務的通用多代理系統，並在多項具挑戰性的代理基準測試中取得令人印象深刻的成績。參考資料：<a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>。在此實作中，協調器會建立特定任務的計劃，並將這些任務委派給可用代理。除了規劃外，協調器亦會使用追蹤機制監察任務進度，並按需要重新規劃。

### 對規劃設計模式有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學習者交流、參加辦公時間，並解答你對 AI 代理的疑問。

## 上一課

[建立可信賴的 AI 代理](../06-building-trustworthy-agents/README.md)

## 下一課

[多代理設計模式](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->