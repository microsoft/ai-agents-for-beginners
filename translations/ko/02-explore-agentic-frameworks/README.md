[![AI 에이전트 프레임워크 탐구](../../../translated_images/ko/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(위 이미지 클릭 시 이 수업의 비디오를 볼 수 있습니다)_

# AI 에이전트 프레임워크 탐구

AI 에이전트 프레임워크는 AI 에이전트의 생성, 배포 및 관리를 간소화하기 위해 설계된 소프트웨어 플랫폼입니다. 이 프레임워크들은 개발자에게 미리 구축된 구성 요소, 추상화 및 도구를 제공하여 복잡한 AI 시스템 개발을 효율적으로 만듭니다.

이러한 프레임워크는 AI 에이전트 개발의 공통 과제에 표준화된 접근 방식을 제공하여 개발자가 애플리케이션의 고유한 측면에 집중할 수 있도록 돕습니다. 또한 AI 시스템 구축 시 확장성, 접근성 및 효율성을 향상시킵니다.

## 소개

이 수업에서 다룰 내용은 다음과 같습니다:

- AI 에이전트 프레임워크는 무엇이며, 개발자가 달성할 수 있는 것은 무엇인가?
- 팀들이 이를 사용하여 에이전트의 능력을 빠르게 프로토타입, 반복, 개선하는 방법은?
- Microsoft가 만든 프레임워크 및 도구들(<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> 및 <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)의 차이점은 무엇인가?
- 기존 Azure 생태계 도구를 직접 통합할 수 있나요, 아니면 독립형 솔루션이 필요한가요?
- Microsoft Foundry Agent Service란 무엇이며, 이것이 어떻게 도움을 주나요?
- 어떤 Microsoft 에이전트 유형이 귀하의 요구에 맞으며, Microsoft Copilot 하니스(미리보기)는 런타임을 어떻게 변화시키나요?

## 학습 목표

이 수업의 목표는 다음을 이해할 수 있도록 돕는 것입니다:

- AI 개발에서 AI 에이전트 프레임워크의 역할.
- AI 에이전트 프레임워크를 활용하여 지능형 에이전트를 만드는 방법.
- AI 에이전트 프레임워크가 제공하는 주요 기능.
- Microsoft Agent Framework와 Microsoft Foundry Agent Service의 차이점.
- 오케스트레이션과 런타임 소유자 기준으로 Microsoft 에이전트 유형을 선택하는 방법, 그리고 Microsoft Copilot 하니스(미리보기)와 에이전트 유형 구분법.

## AI 에이전트 프레임워크란 무엇이며, 개발자가 무엇을 할 수 있게 하나?

전통적인 AI 프레임워크는 AI를 앱에 통합하여 다음과 같이 앱을 개선할 수 있도록 도와줍니다:

- <strong>개인화</strong>: AI는 사용자 행동과 선호를 분석하여 맞춤형 추천, 콘텐츠, 경험을 제공합니다.
예: Netflix 같은 스트리밍 서비스는 시청 기록 기반으로 영화와 프로그램을 추천해 사용자 참여도와 만족도를 높입니다.
- **자동화 및 효율성**: AI는 반복 작업을 자동화하고 워크플로우를 간소화하며 운영 효율성을 개선합니다.
예: 고객 서비스 앱은 AI 채팅봇을 사용해 일반 문의를 처리하여 대응 시간을 줄이고 인간 상담원이 더 복잡한 이슈에 집중할 수 있게 합니다.
- **향상된 사용자 경험**: AI는 음성 인식, 자연어 처리, 예측 텍스트 등 지능형 기능을 제공해 전반적인 사용자 경험을 개선합니다.
예: Siri, 구글 어시스턴트 같은 가상비서는 음성 명령을 이해하고 대응해 사용자가 기기와 더 쉽게 상호작용하도록 돕습니다.

### 모두 멋지게 들리는데, 왜 AI 에이전트 프레임워크가 필요한가요?

AI 에이전트 프레임워크는 단순한 AI 프레임워크 그 이상을 의미합니다. 이는 사용자는 물론 다른 에이전트, 환경과 상호작용하며 특정 목표를 달성할 수 있는 지능형 에이전트를 생성할 수 있도록 설계되었습니다. 이 에이전트는 자율적 행동을 보이고 의사 결정을 하며 변화하는 조건에 적응할 수 있습니다. AI 에이전트 프레임워크가 제공하는 주요 기능은 다음과 같습니다:

- **에이전트 협력 및 조정**: 여러 AI 에이전트가 협력하고 소통하며 복잡한 작업을 해결할 수 있도록 합니다.
- **작업 자동화 및 관리**: 다단계 워크플로우 자동화, 작업 위임 및 동적 작업 관리를 지원합니다.
- **상황 인식 및 적응**: 에이전트가 상황을 이해하고 변화하는 환경에 적응하며 실시간 정보를 기반으로 의사 결정을 할 수 있도록 합니다.

요약하면, 에이전트는 더 많은 일을 할 수 있게 하며, 자동화를 한 단계 끌어올리고, 환경에서 학습하고 적응할 수 있는 더 지능적인 시스템을 생성할 수 있습니다.

## 에이전트 능력을 빠르게 프로토타입, 반복, 개선하는 방법은?

이 분야는 빠르게 변화하지만, 대부분의 AI 에이전트 프레임워크에서 공통으로 사용되는 모듈형 구성 요소, 협업 도구, 실시간 학습이 빠른 프로토타입과 반복에 도움이 됩니다. 자세히 살펴보겠습니다:

- **모듈형 구성 요소 활용**: AI SDK는 AI 및 메모리 커넥터, 자연어 및 코드 플러그인을 이용한 함수 호출, 프롬프트 템플릿 등 미리 구축된 구성 요소를 제공합니다.
- **협업 도구 활용**: 특정 역할과 작업을 가진 에이전트를 설계해 협력 워크플로우를 테스트하고 개선할 수 있습니다.
- **실시간 학습**: 에이전트가 상호작용에서 학습하고 행동을 동적으로 조정하는 피드백 루프를 구현합니다.

### 모듈형 구성 요소 활용하기

Microsoft Agent Framework 같은 SDK는 AI 커넥터, 도구 정의, 에이전트 관리 같은 미리 구축된 구성 요소를 제공합니다.

**팀이 사용하는 방법**: 팀은 이러한 구성 요소를 신속하게 조립해 기능 프로토타입을 만들어 빠른 실험과 반복을 가능하게 합니다.

**실제 작동 방식**: 미리 구축된 파서를 사용해 사용자 입력에서 정보를 추출하고, 메모리 모듈로 데이터를 저장 및 검색하며, 프롬프트 생성기로 사용자와 상호작용하는 등, 모든 것을 처음부터 개발할 필요 없이 수행할 수 있습니다.

**예제 코드**: Microsoft Agent Framework를 `FoundryChatClient`와 함께 사용하여 모델이 도구 호출로 사용자 입력에 응답하는 예제를 보겠습니다:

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

이 예제에서 볼 수 있듯이, 미리 구축된 파서를 활용해 항공편 예약 요청의 출발지, 목적지, 날짜 등 핵심 정보를 사용자 입력에서 추출할 수 있습니다. 이런 모듈형 접근법은 상위 수준 로직에 집중할 수 있게 합니다.

### 협업 도구 활용하기

Microsoft Agent Framework 같은 프레임워크는 여러 에이전트가 함께 작동할 수 있도록 지원합니다.

**팀이 사용하는 방법**: 팀은 특정 역할과 작업을 가진 에이전트를 설계해 협업 워크플로우를 테스트하고 개선하며 시스템 효율성을 높일 수 있습니다.

**실제 작동 방식**: 데이터 검색, 분석, 의사 결정 등 각기 특화된 기능을 가진 에이전트 팀을 구성할 수 있습니다. 이 에이전트들은 소통하고 정보를 공유해 사용자 문의에 응답하거나 작업을 완료하는 등의 공통 목표를 달성합니다.

**예제 코드 (Microsoft Agent Framework)**:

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

이전 코드에서 볼 수 있듯, 여러 에이전트가 협력해 데이터를 분석하는 작업을 생성할 수 있습니다. 각 에이전트는 특정 기능을 수행하며, 작업은 에이전트들의 협조로 실행됩니다. 특화된 역할을 가진 에이전트를 만들어 작업 효율성과 성능을 개선할 수 있습니다.

### 실시간 학습하기

고급 프레임워크는 실시간 상황 이해와 적응 기능을 제공합니다.

**팀이 사용하는 방법**: 팀은 에이전트가 상호작용에서 학습하고 행동을 동적으로 조정하는 피드백 루프를 구현해 지속적으로 기능을 개선하고 정교화할 수 있습니다.

**실제 작동 방식**: 에이전트는 사용자 피드백, 환경 데이터, 작업 결과를 분석해 지식 기반을 업데이트하고 의사 결정 알고리즘을 조정하며 성능을 향상시킵니다. 이 반복 학습 과정은 에이전트가 환경과 사용자 선호에 적응해 시스템 전반 효율을 높입니다.

## Microsoft Agent Framework와 Microsoft Foundry Agent Service의 차이점은 무엇인가?

여러 비교 방법이 있지만, 설계, 기능 및 대상 사용 사례 측면에서 주요 차이점을 살펴보겠습니다:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework는 `FoundryChatClient`를 사용해 AI 에이전트를 빌드할 수 있는 간소화된 SDK를 제공합니다. Azure OpenAI 모델을 활용해 도구 호출, 대화 관리, Azure ID를 통한 엔터프라이즈급 보안을 지원하는 에이전트를 만들 수 있습니다.

**사용 사례**: 도구 사용, 다단계 워크플로우, 엔터프라이즈 통합 시나리오에서 프로덕션 준비가 된 AI 에이전트를 구축하는 데 적합합니다.

Microsoft Agent Framework의 중요한 핵심 개념들:

- <strong>에이전트</strong>: 에이전트는 `FoundryChatClient`를 통해 생성되며 이름, 지침, 도구로 구성됩니다. 에이전트는 다음을 수행할 수 있습니다:
  - **사용자 메시지 처리** 및 Azure OpenAI 모델을 이용한 응답 생성.
  - **대화 맥락에 따른 도구 자동 호출**.
  - **다중 상호작용에 걸친 대화 상태 유지**.

아래 코드 스니펫은 에이전트 생성 방법을 보여줍니다:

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

- <strong>도구</strong>: 에이전트가 자동으로 호출할 수 있는 Python 함수로 도구를 정의할 수 있습니다. 도구는 에이전트 생성 시 등록됩니다:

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

- **다중 에이전트 조정**: 다양한 전문화를 가진 여러 에이전트를 생성하고 작업을 조정할 수 있습니다:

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

- **Azure ID 통합**: 프레임워크는 안전하고 키 없이 인증할 수 있도록 `AzureCliCredential` (또는 `DefaultAzureCredential`)를 사용해 API 키 관리를 없앴습니다.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service(이전 Azure AI Agent Service)는 에이전트 구축, 배포 및 확장을 위한 관리형 플랫폼입니다. 프롬프트 에이전트, 음성 기반 프롬프트 에이전트, 호스팅된 에이전트를 지원하며, Microsoft Foundry 모델과 도구를 제공합니다.

Foundry는 ID, 확장성, 가시성을 제공합니다. 에이전트 유형 선택에 따라 Foundry가 오케스트레이션을 관리하거나 직접 에이전트 코드를 실행합니다.

본 강좌는 Microsoft Agent Framework와 Foundry Agent Service V2를 함께 사용합니다. Foundry가 관리하는 호스팅이 필요할 때는 프레임워크 코드를 호스팅된 에이전트로 배포하세요.

미리보기 상태는 기능에 따라 다릅니다. Microsoft Copilot 하니스(미리보기)는 전체 서비스 상태가 아닌 선택적 런타임입니다.

아래 SDK 스니펫과 스레드/런 개념은 구버전 Agent Service API를 보여주며, 본 강좌의 V2 Responses API 스택이 아닙니다. 최신 모델은 링크된 [현재 프롬프트-에이전트 문서](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)를 참고하세요. 아래 예제는 사용자 정의 도구로 에이전트를 생성합니다:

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

### 핵심 개념

Microsoft Foundry Agent Service는 다음 핵심 개념을 포함합니다:

- <strong>에이전트</strong>: Microsoft Foundry Agent Service는 Microsoft Foundry와 통합됩니다. Microsoft Foundry 내에서 AI 에이전트는 질문 응답(RAG), 작업 수행, 워크플로우 완전 자동화가 가능한 "스마트" 마이크로서비스 역할을 합니다. 생성형 AI 모델과 실제 데이터 소스에 접근 및 상호작용할 수 있는 도구의 결합으로 이를 달성합니다. 예제 에이전트:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    이 예제에서는 모델 `gpt-5-mini`, 이름 `my-agent`, 지침 `You are helpful agent`와 함께 에이전트를 생성합니다. 에이전트는 코드 해석 작업을 수행할 도구와 리소스를 갖추고 있습니다.

- **스레드와 메시지**: 스레드는 에이전트와 사용자 간 대화나 상호작용을 나타내는 중요한 개념입니다. 스레드를 사용해 대화 진행 상황을 추적하고, 컨텍스트 정보를 저장하며, 상태를 관리할 수 있습니다. 스레드 예제:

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

    이전 코드에서 스레드를 생성한 후 메시지를 해당 스레드로 보냈습니다. `create_and_process_run`를 호출해 에이전트에게 스레드 작업을 요청했습니다. 마지막으로 메시지를 가져와 에이전트 응답을 기록합니다. 메시지는 사용자와 에이전트 간 대화 진행 상황을 나타냅니다. 메시지는 텍스트, 이미지, 파일 등 다양한 유형이 될 수 있으며, 이는 에이전트의 작업 결과로 예를 들어 이미지나 텍스트 응답이 생성되었음을 의미합니다. 개발자는 이 정보를 활용해 응답을 후처리하거나 사용자에게 표시할 수 있습니다.

- **Microsoft Agent Framework와 통합**: Microsoft Foundry Agent Service는 Microsoft Agent Framework와 원활히 작동하여 `FoundryChatClient`를 사용해 에이전트를 만들고 Agent Service를 통해 프로덕션 환경에 배포할 수 있습니다.

**사용 사례**: Microsoft Foundry Agent Service는 안전하고 확장 가능하며 유연한 AI 에이전트 배포가 필요한 엔터프라이즈 애플리케이션을 대상으로 합니다.

## 이 두 접근법의 차이점은 무엇인가?
 
겹치는 부분도 있지만 설계, 기능, 대상 사용 사례에 주요 차이점이 있습니다:
 
- **Microsoft Agent Framework (MAF)**: 도구 호출, 대화 관리, Azure ID 통합을 지원하는 프로덕션 준비 SDK입니다.
- **Microsoft Foundry Agent Service**: Microsoft Foundry 내 에이전트용 플랫폼 및 배포 서비스입니다. Azure OpenAI, Azure AI Search, Bing Search, 코드 실행 등 서비스와 내장 연결을 제공합니다.
 
아직 어떤 것을 선택할지 모르시겠나요?

### 사용 사례
 
몇 가지 일반적인 사용 사례를 살펴보며 도와드리겠습니다:
 
> 질문: 프로덕션 AI 에이전트 애플리케이션을 빠르게 시작하고 싶습니다.
>

>답변: Microsoft Agent Framework가 좋습니다. `FoundryChatClient`를 통해 간단하고 파이썬 스타일의 API를 제공하여 몇 줄의 코드만으로 도구와 지침을 가진 에이전트를 정의할 수 있습니다.

>질문: Azure 통합(Search, 코드 실행 등)과 같은 엔터프라이즈급 배포가 필요합니다.
>
> 답변: Microsoft Foundry Agent Service가 적합합니다. 여러 모델, Azure AI Search, Bing Search, Azure Functions를 내장한 플랫폼 서비스로 Foundry 포털에서 쉽게 에이전트를 구축하고 대규모로 배포할 수 있습니다.
 
> 질문: 아직 헷갈리니 한 가지만 추천해 주세요.
>
> 답변: Microsoft Agent Framework로 에이전트를 먼저 구축하고, 프로덕션 환경에 배포하고 확장할 때 Microsoft Foundry Agent Service를 사용하세요. 이렇게 하면 에이전트 로직을 빠르게 반복하면서도 엔터프라이즈 배포 경로를 확보할 수 있습니다.
 
주요 차이점을 표로 정리해 봅시다:

| 프레임워크 | 초점 | 핵심 개념 | 사용 사례 |
| --- | --- | --- | --- |
| Microsoft Agent Framework | 도구 호출이 포함된 간소화된 에이전트 SDK | 에이전트, 도구, Azure Identity | AI 에이전트 구축, 도구 사용, 다중 단계 워크플로우 |
| Microsoft Foundry Agent Service | 유연한 모델, 엔터프라이즈 보안, 코드 생성, 도구 호출 | 모듈성, 협업, 프로세스 오케스트레이션 | 안전하고 확장 가능하며 유연한 AI 에이전트 배포 |

## Microsoft 에이전트 유형 한눈에 보기

Microsoft는 플랫폼별로 에이전트를 분류하므로 동일한 단어가 다른 선택을 설명할 수 있습니다. 한 가지 질문으로 시작하세요: **오케스트레이션과 런타임을 누가 소유합니까 — Microsoft입니까 아니면 당신입니까?** 오케스트레이션은 다음에 무엇을 할지 결정하는 것을 의미합니다: 모델 호출, 도구 사용 혹은 작업 위임. 런타임은 그 단계를 수행하는 환경입니다.

그 질문을 1과에서 다루는 행동 기반 에이전트 유형과는 별개로 유지하세요. 목표 기반 여행 보조 에이전트는 여러 Microsoft 플랫폼을 사용할 수 있습니다. 여기에서는 에이전트를 어떻게 구축하고 실행할지 선택하는 것이며, 목표를 변경하는 것이 아닙니다. 먼저 에이전트 실행의 어느 정도를 소유할지 결정한 다음 플랫폼 옵션을 비교하세요.

### Microsoft 365 Copilot

사용자가 Microsoft 365 Copilot에서 작업한다면 Copilot 자체 엔진을 확장하는 방법과 별도의 엔진을 가진 에이전트를 연결하는 방법 중에서 선택하세요. 두 접근 방식 모두 에이전트를 사용자가 작업하는 위치에 둘 수 있습니다; 중요한 차이는 누가 그 모델과 오케스트레이션을 제어하느냐입니다.

| 유형 | 무엇인가 | 누가 실행하나 | 빌드 도구 |
| --- | --- | --- | --- |
| 선언형 에이전트 | Copilot의 오케스트레이터와 모델에 사용자의 명령, 지식, 동작을 추가합니다. Microsoft 365 보안, 컴플라이언스, 책임 있는 AI 요구사항을 물려받습니다. | Microsoft가 Microsoft 365에서 엔진을 실행합니다. 에이전트 호스팅이 추가로 필요 없습니다. | Agent Builder 또는 Copilot Studio; 지원되는 프로 코드 시나리오에는 현재 Work IQ Dev Tools를 권장합니다. |
| 맞춤형 엔진 에이전트 | 복잡하고 자율적이며 에이전트 간 시나리오를 위해 모델, 오케스트레이션, 지식, 스킬을 선택할 수 있습니다. | 선택한 엔진이 Copilot 내장 오케스트레이션 외부에서 실행됩니다. 맞춤 솔루션은 Microsoft 365 외부에서 호스팅이 필요하며, Copilot Studio가 관리 옵션을 제공합니다. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

에이전트가 표시되는 앱만 보고 선택하지 마세요. Teams 또는 Outlook 경험이 자동으로 선언형 에이전트를 의미하지는 않습니다. 해당 경험 뒤에 자신만의 모델과 오케스트레이션이 필요하다면 맞춤형 엔진 에이전트를 고려하세요. 맞춤형 엔진을 사용하면 솔루션이 보안, 컴플라이언스, 책임 있는 AI 요구사항을 충족하도록 보장하는 책임도 사용자가 집니다.

### Microsoft Foundry Agent Service

Azure에서는 Foundry Agent Service가 구성과 코드 사이에서 유사한 선택을 제공합니다. 명령어, 모델, 도구가 필요를 설명할 때 프롬프트 에이전트를 선택하세요. 애플리케이션이 프레임워크와 오케스트레이션을 제공해야 할 때는 호스팅 에이전트를 선택하세요.

| 유형 | 무엇인가 | 누가 실행하나 | 어떤 경우 선택하나 |
| --- | --- | --- | --- |
| 프롬프트 에이전트 | 모델, 명령어, 도구 버전이 명세된 구성으로 Responses API를 통해 호출됩니다. | Foundry가 오케스트레이션과 런타임을 실행합니다. | 오케스트레이션 코드를 배포하지 않고 가장 빠른 경로를 원할 때. |
| 음성 기반 프롬프트 에이전트 | Voice Live를 통해 연결되는 실시간 음성 에이전트입니다. | Foundry가 음성 오케스트레이션을 관리합니다. | 음성 오케스트레이션을 호스팅하지 않고 음성 상호작용이 필요할 때. |
| 호스팅 에이전트 | 컨테이너에서 실행되는 Microsoft Agent Framework 또는 LangGraph 같은 코드 및 프레임워크. | 에이전트 로직은 사용자가 소유하며, Foundry가 엔드포인트, 아이덴티티, 스케일링, 관찰 가능성을 제공합니다. | 자신만의 프레임워크, 상태, 미들웨어 또는 다중 에이전트 오케스트레이션이 필요할 때. 이 경로는 본 강의의 Agent Framework 코드 배포 경로입니다. |

Foundry 호출은 저장된 에이전트를 필요로 하지 않습니다. 애플리케이션이 각 요청에 모델, 명령어, 도구를 제공한다면 Responses API를 직접 호출하세요. 이 옵션은 저장된 프롬프트 에이전트와 구분하세요: 에이전트 정의가 버전 관리된 Foundry 에이전트 리소스가 아닌 애플리케이션에 존재합니다.

> [!NOTE]
> Foundry 선언형 워크플로우(미리보기)는 2026년 12월 1일에 종료되었습니다. 대신 Microsoft Agent Framework로 코드 기반 오케스트레이션을 사용하세요. 이 종료는 호스팅 에이전트의 코드 기반 오케스트레이션에는 영향을 주지 않습니다. 자세한 내용은 [워크플로우 이전 가이드](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code)를 참조하세요.

### Microsoft Copilot 하니스 — 새로운 에이전트 유형이 아니라 런타임

하니스는 에이전트 루프를 실행하는 모델 주변 엔진입니다. <strong>Microsoft Copilot 하니스(미리보기)</strong>는 런타임에서 다음 단계를 결정하고, 도구를 호출하며, 스킬을 적용하고, 샌드박스 내 파일을 다루고, 하위 에이전트에 작업을 위임합니다. Microsoft가 루프와 샌드박스를 실행하며, 사용자는 지식, 스킬, 도구를 제공합니다.

<strong>Foundry(퍼블릭 미리보기)</strong>에서는 하니스가 프롬프트 에이전트를 위한 선택적 런타임입니다. 리소스는 여전히 프롬프트 에이전트이며 Responses API를 통해 호출합니다. 이 런타임을 선택해도 에이전트가 호스팅 에이전트로 전환되지는 않습니다.

내장 파일 시스템, 셸, 웹 페치, 하위 에이전트 도구와 지원되는 MCP 도구, 그리고 `SKILL.md`로 패키징된 재사용 가능한 스킬을 추가합니다. 각 대화는 별도의 격리된 작업 공간을 가집니다. 이 개념은 [12과 문맥 엔지니어링](../12-context-engineering/README.md)와 연결할 수 있습니다: 스킬은 에이전트에 재사용 가능한 절차와 작업에 필요한 문맥을 제공합니다.

<strong>Copilot Studio(미리보기)</strong>에서는 하니스가 표준 하니스의 대안입니다. 명시적인 대화 주제를 작성하는 대신 자연어로 에이전트를 설명합니다. 스킬은 프롬프트 도구를 대체하고, 훅이 주제를 대체하며, 코드 인터프리터가 내장되어 있습니다. 메모리(미리보기)는 이전 상호작용에서 문맥을 추가합니다; 기본 메모리 개념은 [13과](../13-agent-memory/README.md)를 참조하세요. 이러한 에이전트를 구축, 테스트, 평가 및 사용하는 데는 사용 기반 요금제로 Copilot 크레딧이 소모될 수 있습니다.

선택하기 전에 미리보기 범위를 확인하세요. Foundry에서는 에이전트를 만들 때만 하니스를 선택할 수 있으며 기존 에이전트를 전환할 수 없고, 자체 모델 사용은 지원되지 않습니다. Copilot Studio에서는 생성 시 선택하지만 현재 문서는 표준 하니스 에이전트에서 하니스 지원 에이전트로 생성하는 경우만 지원하며, 다시 이전 상태로는 전환할 수 없습니다. 두 플랫폼의 이전 옵션이 같다고 가정하지 마세요. Microsoft는 Foundry 하니스 미리보기를 프로덕션 워크로드에 권장하지 않습니다.

### 무엇을 선택해야 할까요?

> Q: 제 에이전트가 Teams나 Outlook에 있고, Microsoft가 모든 것을 실행하길 원합니다.
>
> A: Microsoft 365 Copilot의 엔진을 사용하는 선언형 에이전트를 선택하세요.

> Q: Azure에서 가장 빠른 관리형 에이전트를 원합니다.
>
> A: Foundry 프롬프트 에이전트로 시작하세요.

> Q: 제 프롬프트 에이전트에 다단계 파일, 도구, 스킬 작업이 필요하고 미리보기 사용도 괜찮습니다.
>
> A: Microsoft Copilot 하니스(미리보기)와 함께하는 프롬프트 에이전트를 고려하세요.

> Q: 제게는 자체 프레임워크, 상태, 미들웨어 또는 다중 에이전트 오케스트레이션이 필요합니다.
>
> A: Foundry 호스팅 에이전트를 선택하세요.

> Q: 제게는 자체 모델과 오케스트레이션이 필요하지만, 사용자는 Microsoft 365 Copilot에서 에이전트를 만납니다.
>
> A: 맞춤형 엔진 에이전트를 선택하세요.

경험법칙: **Microsoft가 뇌를 운영하길 원하세요? 선언형 또는 프롬프트 에이전트. 뇌를 직접 소유하길 원하세요? 맞춤형 엔진 또는 호스팅 에이전트.** 여기서 "뇌"란 오케스트레이션을 의미하며 단순한 모델 선택만은 아닙니다.

### 이해 점검

**1. Microsoft Copilot 하니스는 새로운 에이전트 유형인가요?**

<details>
<summary>답변</summary>

아닙니다. 런타임 선택이며, Foundry 프롬프트 에이전트는 여전히 프롬프트 에이전트로 남습니다.
</details>

**2. 어떤 Foundry 에이전트 유형이 Microsoft Agent Framework 코드를 배포하나요?**

<details>
<summary>답변</summary>

호스팅 에이전트입니다.
</details>

**3. 어떤 Microsoft 365 에이전트 유형이 Copilot 자체 오케스트레이터를 사용하나요?**

<details>
<summary>답변</summary>

선언형 에이전트입니다.
</details>

## 기존 Azure 에코시스템 도구를 직접 통합할 수 있나요, 아니면 독립형 솔루션이 필요한가요?

답은 '예'입니다. 특히 Microsoft Foundry Agent Service는 다른 Azure 서비스와 원활히 작동하도록 구축되어 있어 기존 Azure 에코시스템 도구를 직접 통합할 수 있습니다. 예를 들어 Bing, Azure AI Search, Azure Functions를 통합할 수 있습니다. 또한 Microsoft Foundry와도 깊은 통합이 있습니다.

Microsoft Agent Framework는 `FoundryChatClient`와 Azure 아이덴티티를 통해 Azure 서비스와 통합하여 에이전트 도구에서 Azure 서비스를 직접 호출할 수 있게 합니다.

## 샘플 코드

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI 에이전트 프레임워크에 대해 더 궁금한 점이 있나요?

다른 학습자들과 만나고, 오피스 아워에 참석하며 AI 에이전트 관련 질문에 대한 답변을 받으려면 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)에 가입하세요.

## 참고 자료

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 개요</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot 선언적 및 맞춤형 엔진 에이전트 비교</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 개요</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry의 프롬프트 에이전트</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">프롬프트 에이전트와 함께 Microsoft Copilot 하니스 사용하기(미리보기)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry에서의 Microsoft Copilot 하니스 발표 (2026년 10월 28일)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio의 Microsoft Copilot 하니스 (미리보기)</a>

## 이전 수업

[AI 에이전트 소개 및 에이전트 사용 사례](../01-intro-to-ai-agents/README.md)

## 다음 수업

[에이전틱 디자인 패턴 이해하기](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->