[![規劃設計模式](../../../translated_images/zh-HK/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(按一下上方圖片以觀看本課程的影片)_

# 規劃設計

## 簡介

本課程將涵蓋

* 定義清晰的整體目標，並將複雜任務分解成可管理的任務。
* 善用結構化輸出，以取得更可靠且機器可讀的回應。
* 採用事件驅動的方法，處理動態任務及意外輸入。

## 學習目標

完成本課程後，你將了解：

* 為 AI 代理識別及設定整體目標，確保它清楚知道需要達成甚麼。
* 將複雜任務分解成可管理的子任務，並按邏輯順序排列。
* 為代理配備合適的工具（例如搜尋工具或數據分析工具），決定何時及如何使用這些工具，並處理出現的意外情況。
* 評估子任務成果、衡量表現，並反覆改進行動，以改善最終輸出。

## 定義整體目標及拆解任務

![定義目標和任務](../../../translated_images/zh-HK/defining-goals-tasks.d70439e19e37c47a.webp)

大多數現實世界的任務都過於複雜，無法一步完成。AI 代理需要一個簡潔的目標，以指引其規劃和行動。例如，請考慮以下目標：

    "Generate a 3-day travel itinerary."

雖然這個目標簡單易述，但仍需要進一步完善。目標越清晰，代理（以及任何人類協作者）就越能專注於達成合適的成果，例如制定一份詳盡的行程表，包含航班選項、酒店推薦及活動建議。

### 任務分解

將大型或複雜的任務拆分成較小、以目標為導向的子任務，便會更容易管理。
以旅遊行程為例，你可以將目標分解為：

* 預訂機票
* 預訂酒店
* 租車
* 個人化設定

然後可由專門的代理或程序處理每項子任務。一個代理可以專門搜尋最優惠的機票，另一個則專注於酒店預訂，依此類推。之後，協調代理或「下游」代理可以將這些結果整合成一份連貫的行程，提供給最終使用者。

這種模組化方法亦有助逐步完善。例如，你可以加入專門提供美食推薦或本地活動建議的代理，並隨時間推移完善行程。

### 結構化輸出

大型語言模型（LLM）可以產生結構化輸出（例如 JSON），方便下游代理或服務剖析及處理。這在多代理情境中特別有用，因為收到規劃輸出後，我們便可以執行這些任務。

以下 Python 程式碼片段展示一個簡單的規劃代理如何將目標分解成子任務，並產生結構化計劃：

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

### 採用多代理協調的規劃代理

在此例中，語義路由器代理會收到使用者的請求（例如：「我需要為我的旅程安排酒店。」）。

規劃器接着會：

* 接收酒店計劃：規劃器會接收使用者的訊息，並根據系統提示（包括可用代理的詳細資料）產生結構化的旅遊計劃。
* 列出代理及其工具：代理登錄表會列出各個代理（例如負責航班、酒店、租車及活動的代理），以及它們提供的函式或工具。
* 將計劃路由至相應代理：視乎子任務的數量，規劃器會將訊息直接傳送至專責代理（適用於單一任務情境），或透過群組聊天管理器協調多代理協作。
* 概述結果：最後，規劃器會概述產生的計劃，讓內容更清晰。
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

以下是執行上述程式碼後的輸出，你可以接着使用這項結構化輸出將內容路由至 `assigned_agent`，並向最終使用者概述旅遊計劃。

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

完成 [Foundry 筆記本設定](../00-course-setup/README.md#verify-your-setup)，然後執行[規劃筆記本](./code_samples/07-python-agent-framework.ipynb)。其預訂工具是模擬工具；無需旅遊服務憑證。

### 反覆規劃

有些任務需要來回溝通或重新規劃，因為一項子任務的結果會影響下一項任務。例如，如果代理在預訂航班時發現意料之外的數據格式，可能需要調整策略，然後才繼續預訂酒店。

此外，使用者的意見（例如有人決定較喜歡較早的航班）亦可能觸發局部重新規劃。這種動態、反覆進行的方法可確保最終方案符合現實限制及不斷變化的使用者偏好。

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

如要進行更全面的規劃，請參閱 Magnetic One 的<a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">網誌文章</a>，了解如何解決複雜任務。

## 摘要

在本文中，我們探討了一個範例，說明如何建立規劃器，動態選取已定義的可用代理。規劃器的輸出會分解任務並指派代理，以便執行這些任務。本文假設代理可以存取執行任務所需的函式／工具。除了代理之外，你還可以加入反思、摘要器及循環聊天等其他模式，進一步自訂流程。

## 其他資源

Magentic One 是一個通用多代理系統，用於解決複雜任務，並在多個具挑戰性的代理基準測試中取得出色成果。參考資料：<a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>。在此實作中，協調器會建立特定任務的計劃，並將這些任務委派給可用代理。除了規劃之外，協調器亦會採用追蹤機制監察任務進度，並按需要重新規劃。

### 對規劃設計模式有更多疑問？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，與其他學員交流、參加辦公時間，並獲得 AI 代理相關問題的解答。

## 上一課

[建立值得信賴的 AI 代理](../06-building-trustworthy-agents/README.md)

## 下一課

[多代理設計模式](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->