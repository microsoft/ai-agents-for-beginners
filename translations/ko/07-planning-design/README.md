[![계획 설계 패턴](../../../translated_images/ko/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(이 강의 동영상을 보려면 위 이미지를 클릭하세요)_

# 계획 설계

## 소개

이 강의에서는 다음 내용을 다룹니다.

* 명확한 전체 목표를 정의하고 복잡한 작업을 관리 가능한 작업으로 나누기.
* 구조화된 출력을 활용하여 더욱 신뢰할 수 있고 기계가 읽을 수 있는 응답 생성하기.
* 이벤트 기반 접근 방식을 적용하여 동적인 작업과 예상치 못한 입력 처리하기.

## 학습 목표

이 강의를 마치면 다음 내용을 이해하게 됩니다.

* AI 에이전트의 전체 목표를 식별하고 설정하여 달성해야 할 내용을 명확히 알도록 합니다.
* 복잡한 작업을 관리 가능한 하위 작업으로 분해하고 논리적인 순서로 구성합니다.
* 에이전트에 적절한 도구(예: 검색 도구 또는 데이터 분석 도구)를 제공하고, 사용 시기와 방법을 결정하며, 발생하는 예상치 못한 상황을 처리합니다.
* 하위 작업의 결과를 평가하고, 성능을 측정하며, 최종 출력을 개선하기 위해 작업을 반복합니다.

## 전체 목표 정의 및 작업 분해

![목표 및 작업 정의](../../../translated_images/ko/defining-goals-tasks.d70439e19e37c47a.webp)

대부분의 실제 작업은 한 번에 처리하기에는 너무 복잡합니다. AI 에이전트가 계획과 작업을 이끌어 나가려면 간결한 목표가 필요합니다. 예를 들어 다음 목표를 생각해 보세요.

    "Generate a 3-day travel itinerary."

목표를 간단히 표현할 수는 있지만, 여전히 구체화가 필요합니다. 목표가 명확할수록 에이전트(및 협력하는 사람들)는 항공편 옵션, 호텔 추천, 활동 제안이 포함된 종합적인 여행 일정을 만드는 등 올바른 결과를 달성하는 데 더 집중할 수 있습니다.

### 작업 분해

크거나 복잡한 작업은 목표 지향적인 작은 하위 작업으로 나누면 더 쉽게 관리할 수 있습니다.
여행 일정의 예에서는 목표를 다음과 같이 분해할 수 있습니다.

* 항공편 예약
* 호텔 예약
* 차량 렌트
* 개인화

그런 다음 각 하위 작업을 전담 에이전트나 프로세스가 처리할 수 있습니다. 한 에이전트는 최적의 항공편 특가를 검색하고, 다른 에이전트는 호텔 예약에 집중하는 식입니다. 이후 조정 역할을 하는 "다운스트림" 에이전트가 이러한 결과를 취합하여 최종 사용자에게 일관된 하나의 여행 일정을 제공할 수 있습니다.

이 모듈식 접근 방식은 점진적인 개선도 가능하게 합니다. 예를 들어 음식 추천이나 현지 활동 제안을 위한 전문 에이전트를 추가하고 시간이 지나면서 일정을 다듬을 수 있습니다.

### 구조화된 출력

대규모 언어 모델(LLM)은 다운스트림 에이전트나 서비스가 더 쉽게 구문 분석하고 처리할 수 있는 구조화된 출력(예: JSON)을 생성할 수 있습니다. 이는 계획 출력이 수신된 후 작업을 실행할 수 있는 다중 에이전트 환경에서 특히 유용합니다.

다음 Python 코드 조각은 목표를 하위 작업으로 분해하고 구조화된 계획을 생성하는 간단한 계획 에이전트를 보여 줍니다.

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

### 다중 에이전트 오케스트레이션을 사용하는 계획 에이전트

이 예제에서 Semantic Router Agent는 사용자의 요청(예: "여행을 위한 호텔 계획이 필요해요.")을 받습니다.

그런 다음 계획 에이전트는 다음을 수행합니다.

* 호텔 계획 수신: 계획 에이전트는 사용자의 메시지를 받고, 사용 가능한 에이전트 세부 정보를 포함한 시스템 프롬프트를 바탕으로 구조화된 여행 계획을 생성합니다.
* 에이전트와 도구 목록 작성: 에이전트 레지스트리에는 에이전트(예: 항공편, 호텔, 차량 렌트, 활동 담당)와 각 에이전트가 제공하는 함수 또는 도구 목록이 포함되어 있습니다.
* 해당 에이전트로 계획 전달: 하위 작업 수에 따라 계획 에이전트는 단일 작업 시나리오에서는 메시지를 전담 에이전트에 직접 보내고, 다중 에이전트 협업에서는 그룹 채팅 관리자를 통해 조정합니다.
* 결과 요약: 마지막으로 계획 에이전트는 명확성을 위해 생성된 계획을 요약합니다.
다음 Python 코드 샘플은 이러한 단계를 보여 줍니다.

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

다음은 이전 코드의 출력입니다. 그런 다음 이 구조화된 출력을 사용하여 `assigned_agent`에 전달하고 최종 사용자에게 여행 계획을 요약할 수 있습니다.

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

[Foundry 노트북 설정](../00-course-setup/README.md#verify-your-setup)을 완료한 다음 [계획 노트북](./code_samples/07-python-agent-framework.ipynb)을 실행하세요. 예약 도구는 시뮬레이션되므로 여행 서비스 자격 증명이 필요하지 않습니다.

### 반복 계획

일부 작업은 주고받는 과정이나 재계획이 필요하며, 한 하위 작업의 결과가 다음 작업에 영향을 줍니다. 예를 들어 항공편을 예약하는 중에 예상치 못한 데이터 형식을 발견하면, 호텔 예약으로 넘어가기 전에 전략을 조정해야 할 수 있습니다.

또한 사용자 피드백(예: 사용자가 더 이른 항공편을 선호한다고 결정하는 경우)에 따라 부분적인 재계획이 시작될 수 있습니다. 이러한 동적이고 반복적인 접근 방식은 최종 해결책이 실제 제약 조건과 변화하는 사용자 선호에 부합하도록 합니다.

예: 샘플 코드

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

더욱 포괄적인 계획을 위해 복잡한 작업 해결 방법을 다룬 Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">블로그 게시물</a>을 확인하세요.

## 요약

이 문서에서는 사용 가능한 정의된 에이전트를 동적으로 선택할 수 있는 계획 에이전트를 만드는 방법의 예를 살펴보았습니다. 계획 에이전트의 출력은 작업을 분해하고 에이전트를 할당하여 실행할 수 있도록 합니다. 에이전트가 작업 수행에 필요한 함수/도구에 액세스할 수 있다고 가정합니다. 에이전트 외에도 성찰, 요약, 라운드 로빈 채팅과 같은 다른 패턴을 포함하여 추가로 사용자 지정할 수 있습니다.

## 추가 리소스

Magentic One은 복잡한 작업을 해결하기 위한 범용 다중 에이전트 시스템으로, 여러 까다로운 에이전트 벤치마크에서 인상적인 결과를 달성했습니다. 참고 자료: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. 이 구현에서 오케스트레이터는 작업별 계획을 만들고 이러한 작업을 사용 가능한 에이전트에 위임합니다. 오케스트레이터는 계획뿐 아니라 작업 진행 상황을 모니터링하고 필요에 따라 계획을 다시 세우는 추적 메커니즘도 사용합니다.

### 계획 설계 패턴에 대해 더 궁금한 점이 있나요?

[Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)에 참여하여 다른 학습자들을 만나고, 오피스 아워에 참석하고, AI 에이전트에 관한 질문에 대한 답변을 받아 보세요.

## 이전 강의

[신뢰할 수 있는 AI 에이전트 구축](../06-building-trustworthy-agents/README.md)

## 다음 강의

[다중 에이전트 설계 패턴](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->