[![规划设计模式](../../../translated_images/zh-CN/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(点击上方图片观看本课视频)_

# 规划设计

## 简介

本课将介绍

* 定义清晰的总体目标，并将复杂任务拆解为易于管理的任务。
* 利用结构化输出，让响应更可靠且便于机器读取。
* 采用事件驱动的方法来处理动态任务和意外输入。

## 学习目标

完成本课后，你将了解：

* 为 AI 智能体确定并设定总体目标，确保它清楚需要实现什么。
* 将复杂任务拆解为易于管理的子任务，并按逻辑顺序组织这些任务。
* 为智能体配备合适的工具 (例如搜索工具或数据分析工具)，决定何时以及如何使用这些工具，并处理出现的意外情况。
* 评估子任务的结果、衡量性能，并通过迭代改进操作，以提升最终输出。

## 定义总体目标并拆解任务

![定义目标和任务](../../../translated_images/zh-CN/defining-goals-tasks.d70439e19e37c47a.webp)

大多数现实世界中的任务都过于复杂，无法一步完成。AI 智能体需要一个简洁的目标来指导其规划和行动。例如，考虑以下目标：

    "Generate a 3-day travel itinerary."

虽然这个目标表述起来很简单，但仍需进一步明确。目标越清晰，智能体 (及任何人类协作者) 就越能专注于实现正确的结果，例如制定一份全面的行程，包含航班选项、酒店推荐和活动建议。

### 任务分解

将大型或复杂的任务拆分为更小、以目标为导向的子任务，可以让任务更易于管理。
对于旅行行程示例，你可以将目标拆分为：

* 预订航班
* 预订酒店
* 租车
* 个性化定制

随后，可以由专门的智能体或流程来处理每个子任务。一个智能体可以专门搜索最优惠的航班，另一个则专注于酒店预订，依此类推。然后，协调智能体或“下游”智能体可以将这些结果汇总成一份连贯的行程，提供给最终用户。

这种模块化方法还支持逐步增强。例如，你可以添加专门负责餐饮推荐或本地活动建议的智能体，并随着时间推移不断完善行程。

### 结构化输出

大型语言模型 (LLM) 可以生成结构化输出 (例如 JSON) 这类输出更便于下游智能体或服务解析和处理。在多智能体场景中，这尤其有用，因为我们可以在收到规划输出后执行这些任务。

以下 Python 代码片段演示了一个简单的规划智能体如何将目标分解为子任务并生成结构化计划：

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

### 使用多智能体编排的规划智能体

在此示例中，语义路由智能体会接收用户请求 (例如，“我需要一份旅行酒店计划。”).

然后，规划器会：

* 接收酒店计划：规划器接收用户消息，并根据系统提示 (其中包含可用智能体的详细信息)生成结构化的旅行计划。
* 列出智能体及其工具：智能体注册表中保存着智能体列表 (例如，负责航班、酒店、租车和活动的智能体) 以及它们提供的函数或工具。
* 将计划路由到相应的智能体：根据子任务的数量，规划器可以将消息直接发送给专用智能体 (适用于单任务场景) 也可以通过群聊管理器协调多个智能体协作。
* 总结结果：最后，规划器会对生成的计划进行总结，使其更清晰易懂。
以下 Python 代码示例演示了这些步骤：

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

以下是前面代码的输出；你可以使用此结构化输出将内容路由给 `assigned_agent` 相应对象，并向最终用户总结旅行计划。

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

完成 [Foundry 笔记本设置](../00-course-setup/README.md#verify-your-setup)，然后运行 [规划笔记本](./code_samples/07-python-agent-framework.ipynb)。其中的预订工具为模拟工具；无需旅行服务凭据。

### 迭代规划

有些任务需要反复沟通或重新规划，因为一个子任务的结果会影响下一个子任务。例如，如果智能体在预订航班时发现意外的数据格式，它可能需要调整策略，然后再继续预订酒店。

此外，用户反馈 (例如，人类决定改乘更早的航班) 也可能触发局部重新规划。这种动态、迭代的方法能确保最终方案符合现实约束，并适应不断变化的用户偏好。

例如，示例代码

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

如需了解更全面的规划方案，请查看 Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">博客文章</a> ，了解如何解决复杂任务。

## 总结

本文通过一个示例介绍了如何创建一个规划器，使其能够动态选择已定义的可用智能体。规划器的输出会拆解任务并分配智能体，以便执行这些任务。假设这些智能体可以访问执行任务所需的函数/以及执行任务所需的工具。除了智能体之外，你还可以加入反思、总结器和轮询聊天等其他模式，以进一步自定义。

## 其他资源

Magentic One 是一个通用多智能体系统，用于解决复杂任务，并在多个具有挑战性的智能体基准测试中取得了令人瞩目的成果。参考： <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>。在此实现中，编排器会创建针对特定任务的计划，并将这些任务委派给可用的智能体。除了规划之外，编排器还会采用跟踪机制来监控任务进度，并根据需要重新规划。

### 对规划设计模式还有其他疑问？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 与其他学习者交流、参加答疑时段，并获取 AI 智能体相关问题的解答。

## 上一课

[构建可信赖的 AI 智能体](../06-building-trustworthy-agents/README.md)

## 下一课

[多智能体设计模式](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->