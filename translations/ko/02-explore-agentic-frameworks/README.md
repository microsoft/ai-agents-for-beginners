[![AI 에이전트 프레임워크 살펴보기](../../../translated_images/ko/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(위 이미지를 클릭하면 이 강의의 동영상을 볼 수 있습니다)_

# AI 에이전트 프레임워크 살펴보기

AI 에이전트 프레임워크는 AI 에이전트의 생성, 배포 및 관리를 간소화하도록 설계된 소프트웨어 플랫폼입니다. 이러한 프레임워크는 개발자에게 사전 구축된 구성 요소, 추상화 및 도구를 제공하여 복잡한 AI 시스템 개발을 간소화합니다.

이러한 프레임워크는 AI 에이전트 개발에서 흔히 겪는 문제에 표준화된 접근 방식을 제공하므로, 개발자는 애플리케이션만의 고유한 측면에 집중할 수 있습니다. 또한 AI 시스템 구축의 확장성, 접근성 및 효율성을 높여 줍니다.

## 소개 

이 강의에서 다룰 내용:

- AI 에이전트 프레임워크란 무엇이며, 개발자가 무엇을 할 수 있도록 지원할까요?
- 팀은 이를 활용해 에이전트의 기능을 빠르게 프로토타이핑하고, 반복적으로 개선하며, 향상할 수 있을까요?
- Microsoft에서 만든 프레임워크와 도구의 차이점은 무엇일까요? (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> 와 <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- 기존 Azure 생태계 도구를 직접 통합할 수 있을까요, 아니면 독립 실행형 솔루션이 필요할까요?
- Microsoft Foundry Agent Service란 무엇이며, 어떻게 도움이 될까요?
- 어떤 Microsoft 에이전트 유형이 요구 사항에 적합하며, Microsoft Copilot 하네스의 (프리뷰가) 런타임을 어떻게 바꿀까요?

## 학습 목표

이 강의의 목표는 다음 내용을 이해하도록 돕는 것입니다.

- AI 개발에서 AI 에이전트 프레임워크의 역할.
- AI 에이전트 프레임워크를 활용해 지능형 에이전트를 구축하는 방법.
- AI 에이전트 프레임워크가 제공하는 주요 기능.
- Microsoft Agent Framework와 Microsoft Foundry Agent Service의 차이점.
- 오케스트레이션과 런타임의 소유 주체를 기준으로 Microsoft 에이전트 유형을 선택하고, 에이전트 유형과 Microsoft Copilot 하네스를 구분하는 방법 (프리뷰).

## AI 에이전트 프레임워크란 무엇이며, 개발자가 무엇을 할 수 있도록 지원할까요?

기존 AI 프레임워크는 다음과 같은 방식으로 앱에 AI를 통합하고 앱을 개선하는 데 도움이 됩니다.

- <strong>개인화</strong>: AI는 사용자의 행동과 선호도를 분석해 맞춤형 추천, 콘텐츠 및 경험을 제공할 수 있습니다.
예: Netflix 같은 스트리밍 서비스는 시청 기록을 바탕으로 영화와 프로그램을 추천하여 사용자 참여도와 만족도를 높입니다.
- **자동화 및 효율성**: AI는 반복적인 작업을 자동화하고, 워크플로를 간소화하며, 운영 효율성을 개선할 수 있습니다.
예: 고객 서비스 앱은 AI 기반 챗봇으로 일반적인 문의를 처리하여 응답 시간을 단축하고, 사람이 더 복잡한 문제를 처리할 수 있도록 합니다.
- **향상된 사용자 경험**: AI는 음성 인식, 자연어 처리 및 예측 텍스트와 같은 지능형 기능을 제공하여 전반적인 사용자 경험을 개선할 수 있습니다.
예: Siri와 Google Assistant 같은 가상 비서는 AI를 사용해 음성 명령을 이해하고 응답하므로, 사용자는 기기와 더 쉽게 상호 작용할 수 있습니다.

### 정말 좋아 보이죠? 그렇다면 AI 에이전트 프레임워크가 왜 필요할까요?

AI 에이전트 프레임워크는 단순한 AI 프레임워크 이상의 기능을 제공합니다. 특정 목표를 달성하기 위해 사용자, 다른 에이전트 및 환경과 상호 작용할 수 있는 지능형 에이전트의 생성을 지원하도록 설계되었습니다. 이러한 에이전트는 자율적으로 행동하고, 의사 결정을 내리며, 변화하는 상황에 적응할 수 있습니다. AI 에이전트 프레임워크가 제공하는 주요 기능을 살펴보겠습니다.

- **에이전트 협업 및 조정**: 복잡한 작업을 해결하기 위해 함께 작업하고, 소통하며, 협력할 수 있는 여러 AI 에이전트를 만들 수 있습니다.
- **작업 자동화 및 관리**: 다단계 워크플로 자동화, 작업 위임 및 에이전트 간의 동적 작업 관리를 위한 메커니즘을 제공합니다.
- **맥락 이해 및 적응**: 에이전트가 맥락을 이해하고, 변화하는 환경에 적응하며, 실시간 정보를 바탕으로 의사 결정을 내릴 수 있도록 합니다.

요약하면, 에이전트를 활용하면 더 많은 일을 하고 자동화를 한 단계 발전시킬 수 있으며, 환경에 적응하고 학습할 수 있는 더욱 지능적인 시스템을 만들 수 있습니다.

## 에이전트의 기능을 빠르게 프로토타이핑하고, 반복적으로 개선하며, 향상하는 방법은 무엇일까요?

이 분야는 빠르게 발전하고 있지만, 대부분의 AI 에이전트 프레임워크에서 공통으로 제공되어 빠르게 프로토타이핑하고 반복적으로 개선하는 데 도움이 되는 요소들이 있습니다. 바로 모듈형 구성 요소, 협업 도구 및 실시간 학습입니다. 하나씩 살펴보겠습니다.

- **모듈형 구성 요소 활용**: AI SDK는 AI 및 메모리 커넥터, 자연어 또는 코드 플러그인을 사용한 함수 호출, 프롬프트 템플릿 등을 비롯한 사전 구축 구성 요소를 제공합니다.
- **협업 도구 활용**: 특정 역할과 작업을 수행하는 에이전트를 설계하여 협업 워크플로를 테스트하고 개선할 수 있습니다.
- **실시간 학습**: 에이전트가 상호 작용을 통해 학습하고 동적으로 동작을 조정하도록 피드백 루프를 구현합니다.

### 모듈형 구성 요소 활용

Microsoft Agent Framework와 같은 SDK는 AI 커넥터, 도구 정의 및 에이전트 관리 등의 사전 구축 구성 요소를 제공합니다.

**팀에서 활용하는 방법**: 팀은 이러한 구성 요소를 빠르게 조합해 처음부터 시작하지 않고도 작동하는 프로토타입을 만들 수 있으므로, 신속한 실험과 반복적인 개선이 가능합니다.

**실제 작동 방식**: 사전 구축된 파서를 사용해 사용자 입력에서 정보를 추출하고, 메모리 모듈로 데이터를 저장하고 검색하며, 프롬프트 생성기로 사용자와 상호 작용할 수 있습니다. 이러한 구성 요소를 처음부터 직접 만들 필요가 없습니다.

**코드 예제**. Microsoft Agent Framework를 `FoundryChatClient` 와 함께 사용하여 도구를 호출하는 모델이 사용자 입력에 응답하도록 하는 예제를 살펴보겠습니다.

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

이 예제에서는 사전 구축된 파서를 활용해 항공편 예약 요청에서 출발지, 도착지, 날짜와 같은 주요 정보를 추출하는 방법을 확인할 수 있습니다. 이 모듈식 접근 방식을 통해 상위 수준의 논리에 집중할 수 있습니다.

### 협업 도구 활용

Microsoft Agent Framework와 같은 프레임워크는 함께 작업할 수 있는 여러 에이전트를 만들도록 지원합니다.

**팀에서 활용하는 방법**: 팀은 특정 역할과 작업을 수행하는 에이전트를 설계하여 협업 워크플로를 테스트하고 개선하며 전체 시스템의 효율성을 높일 수 있습니다.

**실제 작동 방식**: 데이터 검색, 분석 또는 의사 결정처럼 각자 전문 기능을 가진 에이전트 팀을 만들 수 있습니다. 이러한 에이전트는 정보를 공유하고 서로 소통하여 사용자 질의에 답하거나 작업을 완료하는 등의 공동 목표를 달성할 수 있습니다.

**코드 예제 (Microsoft Agent Framework)**:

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

앞선 코드에서는 여러 에이전트가 함께 데이터를 분석하는 작업을 만드는 방법을 확인할 수 있습니다. 각 에이전트는 특정 기능을 수행하고, 원하는 결과를 얻도록 에이전트 간 작업을 조정해 작업을 실행합니다. 전문 역할을 맡은 전용 에이전트를 만들면 작업 효율성과 성능을 높일 수 있습니다.

### 실시간 학습

고급 프레임워크는 실시간 맥락 이해와 적응 기능을 제공합니다.

**팀에서 활용하는 방법**: 팀은 에이전트가 상호 작용을 통해 학습하고 동적으로 동작을 조정하도록 피드백 루프를 구현할 수 있으며, 이를 통해 기능을 지속적으로 개선하고 다듬을 수 있습니다.

**실제 작동 방식**: 에이전트는 사용자 피드백, 환경 데이터 및 작업 결과를 분석해 지식 기반을 업데이트하고, 의사 결정 알고리즘을 조정하며, 시간이 지남에 따라 성능을 개선할 수 있습니다. 이러한 반복 학습 과정 덕분에 에이전트는 변화하는 상황과 사용자 선호도에 적응하여 시스템의 전반적인 효율성을 높일 수 있습니다.

## Microsoft Agent Framework와 Microsoft Foundry Agent Service의 차이점은 무엇인가요?

두 접근 방식을 비교하는 방법은 다양하지만, 설계, 기능 및 대상 사용 사례 측면에서 주요 차이점을 살펴보겠습니다.

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework는 에이전트와 다중 에이전트 워크플로를 구축하기 위한 SDK를 제공합니다. `FoundryChatClient` 애플리케이션을 Foundry 프로젝트의 모델 배포에 연결합니다. Foundry에서 관리하는 에이전트를 만들거나 게시하지는 않습니다. 코드와 도구는 호출 프로세스에서 실행되며, Azure ID를 사용하면 키 없이 액세스할 수 있습니다.

**사용 사례**: 도구 사용, 다단계 워크플로 및 엔터프라이즈 통합 시나리오를 지원하는 프로덕션용 AI 에이전트 구축.

다음은 Microsoft Agent Framework의 주요 핵심 개념입니다.

- <strong>에이전트</strong>. `FoundryChatClient` 은 모델 클라이언트입니다. 이를 호출하면 `provider.as_agent()` 애플리케이션에 이름, 지침 및 도구를 설정한 Agent Framework 에이전트가 생성됩니다. 에이전트는 다음 작업을 수행할 수 있습니다.
  - **사용자 메시지 처리** 및 Foundry 프로젝트의 모델 배포를 사용한 응답 생성.
  - **도구 호출** 대화 맥락을 바탕으로 자동 호출.
  - **대화 이어가기** 애플리케이션에서 같은 스레드를 재사용하는 경우.

  다음은 에이전트를 만드는 코드 예제입니다.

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- <strong>도구</strong>. 이 프레임워크는 에이전트가 자동으로 호출할 수 있는 Python 함수로 도구를 정의하도록 지원합니다. 에이전트를 만들 때 도구를 등록합니다.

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

- **다중 에이전트 조정**. 전문 분야가 서로 다른 여러 에이전트를 만들어 작업을 조정할 수 있습니다.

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

- **Azure ID 통합**. 이 프레임워크는 `AzureCliCredential` (또는 `DefaultAzureCredential`) 를 사용해 안전한 키 없는 인증을 제공하므로, API 키를 직접 관리할 필요가 없습니다.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (이전 명칭은 Azure AI Agent Service) 는 에이전트를 구축, 배포 및 확장하기 위한 관리형 플랫폼입니다. Microsoft Foundry에서 지원하는 모델과 도구를 사용해 프롬프트 에이전트, 음성 기반 프롬프트 에이전트 및 호스팅 에이전트를 지원합니다.

Foundry는 ID, 확장성 및 관찰 가능성을 제공합니다. 에이전트 유형에 따라 Foundry가 오케스트레이션을 관리할지, 사용자의 에이전트 코드를 실행할지가 결정됩니다.

기본 Python 노트북은 커널에서 에이전트를 실행하고 프로젝트의 Responses API로 요청을 보냅니다. 대신 Foundry에서 에이전트를 실행하려면 관리형 프롬프트 에이전트를 만들거나 프레임워크 코드를 호스팅 에이전트로 배포하세요.

### 관리형 프롬프트 에이전트 만들기

와 달리 `provider.as_agent()`, `project.agents.create_version()` 는 프로젝트에 버전이 지정된 정의를 저장합니다. 이 예제는 [과정 설정](../00-course-setup/README.md)의 구성을 사용합니다. 메뉴 도우미에게 같은 대화에서 두 가지 질문을 한 다음, 생성한 대화와 버전을 삭제합니다.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Microsoft Copilot 하네스로 프롬프트 에이전트 만들기 (프리뷰)

하네스는 다음을 위한 선택적 런타임입니다. **새 프롬프트 에이전트**, 이며, 별도의 에이전트 유형은 아닙니다. 저장소 루트에서 [하네스 생성 및 호출 샘플](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) 을 실행하려면 먼저 [과정 설정](../00-course-setup/README.md)을 완료하세요. 이 샘플은 `.env`의 프로젝트 엔드포인트와 모델 배포를 사용해 고유한 이름의 프롬프트 에이전트를 만들고, 에이전트 범위의 Responses 클라이언트를 통해 호출한 다음 대화와 에이전트를 삭제합니다.

이 샘플에서는 하네스에 격리된 작업 공간에서 가상의 일정표를 만들고 읽도록 요청합니다. 기본 제공 작업 공간 도구는 기본적으로 활성화되어 있지만, 모델과 도구의 사용 가능 여부는 프로젝트 지역과 서비스 정책에 따라 다릅니다. 프로젝트에는 **Foundry 사용자**, 가 필요하며, 모델은 하네스를 지원하는 지역에서 추론과 도구 호출을 지원해야 합니다. 프리뷰 기능은 변경될 수 있으며, Microsoft는 프로덕션에서 Foundry 하네스 프리뷰를 사용하는 것을 권장하지 않습니다. 하네스에는 명시적 대화와 에이전트 범위의 엔드포인트가 필요합니다. 이를 프로젝트 수준의 Responses 엔드포인트나 `previous_response_id`.

### 호스팅 에이전트 배포

호스팅 에이전트는 Foundry에서 프레임워크 코드를 실행합니다. 위의 프롬프트 에이전트 예제와 달리 이 방식에서는 애플리케이션 코드를 패키징하고 배포해야 하며, 다음이 필요합니다. **Foundry 프로젝트 관리자** 역할, 호환되는 프로젝트/모델 및 Application Insights와 같은 호스팅 에이전트의 사전 요구 사항. 최신 엔드투엔드 생성, 배포, 호출 및 정리 워크플로는 [호스팅 에이전트 빠른 시작](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) 및 그에 포함된 [Microsoft Agent Framework Responses 샘플](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) 을 따르세요.

기존 [Lesson 14 LangGraph Responses 호스트](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 는 프레임워크 코드로 Responses 프로토콜을 로컬에서 제공하는 방법을 보여 줍니다. 그 자체로 Foundry 배포가 되는 것은 아닙니다. 자세한 내용은 [Lesson 16](../16-deploying-scalable-agents/README.md) 에서 프로덕션 배포 패턴을 확인하세요.

### 핵심 개념

- **에이전트 버전**: Foundry에 저장되는 모델, 지침 및 도구입니다. 에이전트를 이름으로 참조하면 서비스가 매 턴마다 해당 정의를 사용할 수 있습니다.
- <strong>대화</strong>: 두 호출이 공유하는 서비스 측 기록입니다. ID를 재사용하면 메뉴 도우미가 “그것”이 무엇을 가리키는지 이해할 수 있습니다.
- <strong>응답</strong>: 텍스트와 도구 호출을 포함할 수 있는 한 턴의 결과입니다. 텍스트 답변을 읽으려면 `output_text` 을 읽으세요.

자세한 내용은 [Microsoft Foundry 프롬프트 에이전트 빠른 시작](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) 에서 서비스 수명 주기와 다른 언어의 예제를 확인하세요.

**사용 사례**: Microsoft Foundry Agent Service는 안전하고 확장 가능하며 유연한 AI 에이전트 배포가 필요한 엔터프라이즈 애플리케이션을 위해 설계되었습니다.

## 이러한 접근 방식은 어떻게 다른가요?
 
두 접근 방식이 겹치는 부분이 있어 보이지만, 설계, 기능 및 대상 사용 사례 측면에서 몇 가지 주요 차이점이 있습니다.
 
- **Microsoft Agent Framework (MAF)**: 는 프로덕션용 AI 에이전트 구축을 위한 SDK입니다. 도구 호출, 대화 관리 및 Azure ID 통합을 지원하는 에이전트를 간편한 API로 만들 수 있습니다.
- **Microsoft Foundry Agent Service**: 는 Microsoft Foundry에서 에이전트를 위한 플랫폼이자 배포 서비스입니다. Azure OpenAI, Azure AI Search, Bing Search 및 코드 실행과 같은 서비스에 대한 기본 제공 연결을 제공합니다.
 
아직 어떤 것을 선택해야 할지 모르겠나요?

### 사용 사례
 
몇 가지 일반적인 사용 사례를 살펴보며 선택에 도움을 드리겠습니다.
 
> 질문: 프로덕션 AI 에이전트 애플리케이션을 구축 중이며 빠르게 시작하고 싶습니다
>

>답변: Microsoft Agent Framework를 추천합니다. 다음을 통해 간단하고 Python다운 API를 제공하므로 `FoundryChatClient` 몇 줄의 코드만으로 도구와 지침을 포함한 에이전트를 정의할 수 있습니다.

>질문: Search 및 코드 실행과 같은 Azure 통합을 포함하는 엔터프라이즈급 배포가 필요합니다
>
> A: Microsoft Foundry Agent Service가 가장 적합합니다. 여러 모델, Azure AI Search, Bing Search 및 Azure Functions를 위한 기본 제공 기능을 제공하는 플랫폼 서비스입니다. Foundry Portal에서 에이전트를 쉽게 빌드하고 대규모로 배포할 수 있습니다.
 
> Q: 아직도 헷갈립니다. 하나만 추천해 주세요.
>
> A: 먼저 Microsoft Agent Framework로 에이전트를 빌드한 다음, 프로덕션 환경에서 배포하고 확장해야 할 때 Microsoft Foundry Agent Service를 사용하세요. 이 접근 방식을 사용하면 에이전트 로직을 빠르게 반복 개선하면서 엔터프라이즈 배포를 위한 명확한 경로를 확보할 수 있습니다.
 
주요 차이점을 표로 요약해 보겠습니다:

| 프레임워크 | 중점 사항 | 핵심 개념 | 사용 사례 |
| --- | --- | --- | --- |
| Microsoft Agent Framework | 도구 호출을 지원하는 간소화된 에이전트 SDK | 에이전트, 도구, Azure Identity | AI 에이전트 빌드, 도구 사용, 다단계 워크플로 |
| Microsoft Foundry Agent Service | 유연한 모델, 엔터프라이즈 보안, 코드 생성, 도구 호출 | 모듈성, 협업, 프로세스 오케스트레이션 | 안전하고 확장 가능하며 유연한 AI 에이전트 배포 |

## Microsoft 에이전트 유형 한눈에 보기

Microsoft는 플랫폼별로 에이전트를 분류하므로, 같은 단어가 서로 다른 선택지를 가리킬 수 있습니다. 먼저 한 가지 질문을 생각해 보세요. **오케스트레이션과 런타임은 누가 소유하나요 — Microsoft인가요, 아니면 여러분인가요?** 오케스트레이션은 모델 호출, 도구 사용, 작업 위임 등 다음에 할 일을 결정하는 것을 의미합니다. 런타임은 이러한 단계를 실행하는 환경입니다.

이 질문을 Lesson 01에서 다룬 동작 기반 에이전트 유형과 분리해서 생각하세요. 목표 기반 여행 도우미는 여러 가지 Microsoft 플랫폼을 사용할 수 있습니다. 여기서는 목표를 바꾸는 것이 아니라 에이전트를 빌드하고 실행하는 방법을 선택합니다. 먼저 에이전트 실행의 어느 정도를 직접 소유해야 하는지 결정한 다음, 플랫폼 옵션을 비교하세요.

### Microsoft 365 Copilot

사용자가 Microsoft 365 Copilot에서 작업한다면, Copilot 자체 엔진을 확장할지 아니면 자체 엔진을 사용하는 에이전트를 연결할지 선택하세요. 두 접근 방식 모두 사용자가 작업하는 곳에 에이전트를 배치할 수 있습니다. 중요한 차이는 모델과 오케스트레이션을 누가 제어하는지입니다.

| 유형 | 설명 | 실행 주체 | 빌드 방법 |
| --- | --- | --- | --- |
| 선언형 에이전트 | 사용자의 지침, 지식, 작업을 Copilot의 오케스트레이터와 모델에 추가합니다. Microsoft 365 보안, 규정 준수 및 책임 있는 AI 요구 사항을 상속합니다. | Microsoft가 Microsoft 365에서 엔진을 실행합니다. 별도의 에이전트 호스팅은 필요하지 않습니다. | Agent Builder 또는 Copilot Studio. 지원되는 프로 코드 시나리오에는 Work IQ Dev Tools를 현재 권장합니다. |
| 사용자 지정 엔진 에이전트 | 복잡하거나 자율적인 시나리오 또는 에이전트 간 시나리오에 맞게 모델, 오케스트레이션, 지식, 기술을 선택할 수 있습니다. | 선택한 엔진은 Copilot의 기본 제공 오케스트레이션 외부에서 실행됩니다. 사용자 지정 솔루션은 Microsoft 365 외부에서 호스팅해야 합니다. Copilot Studio는 관리형 옵션을 제공합니다. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

에이전트가 표시되는 앱만 보고 선택하지 마세요. Teams 또는 Outlook 환경이라고 해서 자동으로 선언형 에이전트가 되는 것은 아닙니다. 해당 환경의 기반으로 자체 모델과 오케스트레이션이 필요하다면 사용자 지정 엔진 에이전트를 고려하세요. 사용자 지정 엔진을 사용하는 경우 솔루션이 보안, 규정 준수 및 책임 있는 AI 요구 사항을 충족하는지도 직접 확인해야 합니다.

### Microsoft Foundry Agent Service

Azure에서 Foundry Agent Service는 구성과 코드 중에서 비슷한 선택지를 제공합니다. 지침, 모델, 도구로 요구 사항을 충족할 수 있다면 프롬프트 에이전트를 선택하세요. 애플리케이션에서 프레임워크와 오케스트레이션을 제공해야 한다면 호스팅 에이전트를 선택하세요.

| 유형 | 설명 | 실행 주체 | 다음과 같은 경우 선택 |
| --- | --- | --- | --- |
| 프롬프트 에이전트 | Responses API를 통해 호출되는 모델, 지침, 도구의 버전 관리 구성입니다. | Foundry가 오케스트레이션과 런타임을 실행합니다. | 오케스트레이션 코드를 배포하지 않고 가장 빠르게 시작하고 싶은 경우 |
| Microsoft Copilot 하네스를 사용하는 프롬프트 에이전트(미리 보기) | 선택적 관리형 하네스 런타임을 사용하는 동일한 프롬프트 에이전트 유형입니다. | Foundry가 하네스와 격리된 작업 공간을 실행합니다. | 지원되는 다단계 파일, 도구 또는 기술 작업이 필요하고 미리 보기 제한 사항을 수용할 수 있는 경우 |
| 음성 기반 프롬프트 에이전트 | Voice Live를 통해 연결되는 실시간 음성 에이전트입니다. | Foundry가 음성 오케스트레이션을 관리합니다. | 음성 오케스트레이션을 호스팅하지 않고 음성 상호 작용을 구현하고 싶은 경우 |
| 호스팅 에이전트 | Microsoft Agent Framework 또는 LangGraph와 같은 프레임워크와 사용자의 코드가 컨테이너에서 실행됩니다. | 에이전트 로직은 사용자가 소유하고, Foundry는 엔드포인트, ID, 확장성, 관찰 가능성을 제공합니다. | 자체 프레임워크, 상태, 미들웨어 또는 다중 에이전트 오케스트레이션이 필요한 경우. 과정의 Agent Framework 코드에 사용하는 배포 경로입니다. |

Foundry를 호출할 때 저장된 에이전트가 반드시 필요한 것은 아닙니다. 애플리케이션에서 각 요청에 모델, 지침, 도구를 제공한다면 Responses API를 직접 호출하세요. 이 옵션은 저장된 프롬프트 에이전트와 구별해야 합니다. 에이전트 정의가 버전 관리되는 Foundry 에이전트 리소스가 아니라 애플리케이션에 있기 때문입니다.

> [!NOTE]
> Foundry 선언형 워크플로(미리 보기)는 2026년 12월 1일에 사용 중단되었습니다. 대신 Microsoft Agent Framework를 사용한 코드 기반 오케스트레이션을 사용하세요. 이 사용 중단은 호스팅 에이전트의 코드 기반 오케스트레이션에는 영향을 주지 않습니다. [워크플로 마이그레이션 지침](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code)을 참조하세요.

### Microsoft Copilot 하네스 — 새 에이전트 유형이 아닌 런타임

하네스는 에이전트 루프를 실행하는 모델 주변의 엔진입니다. <strong>Microsoft Copilot 하네스(미리 보기)</strong>는 런타임에 다음 단계를 결정하고, 도구를 호출하고, 기술을 적용하고, 샌드박스에서 파일을 처리하고, 하위 에이전트에 작업을 위임합니다. Microsoft가 해당 루프와 샌드박스를 실행하고, 사용자는 지식, 기술, 도구를 제공합니다.

<strong>Foundry(공개 미리 보기)</strong>에서는 2026년 10월 28일에 발표된 이 하네스가 프롬프트 에이전트의 선택적 런타임입니다. 리소스는 계속 프롬프트 에이전트로 유지되며, Responses API를 통해 계속 호출합니다. 이 런타임을 선택해도 에이전트가 호스팅 에이전트로 바뀌지 않습니다.

파일 시스템, 셸, 웹 가져오기, 하위 에이전트 도구를 기본 제공하며, 지원되는 MCP 도구와 `SKILL.md`가 포함된 폴더로 패키징된 재사용 가능한 기술도 함께 제공합니다. 각 대화에는 별도의 샌드박스 작업 공간이 할당됩니다. 이 개념을 [Lesson 12의 컨텍스트 엔지니어링](../12-context-engineering/README.md)과 연관 지어 보세요. 기술은 에이전트가 작업에 활용할 수 있는 재사용 가능한 절차와 보조 컨텍스트를 제공합니다.

<strong>Copilot Studio(미리 보기)</strong>에서 하네스는 표준 하네스의 대안입니다. 명시적인 대화 주제를 작성하는 대신 자연어로 에이전트를 설명하세요. 프롬프트 도구는 기술로 대체되고, 후크는 주제로 대체되며, 코드 인터프리터가 기본 제공됩니다. 메모리(미리 보기)는 이전 상호 작용의 컨텍스트를 추가합니다. 기본 메모리 개념은 [Lesson 13](../13-agent-memory/README.md)을 참조하세요. 이러한 에이전트를 빌드, 테스트, 평가, 사용하면 사용량 기반 청구에 따라 Copilot Credits가 소모될 수 있습니다.

선택하기 전에 미리 보기 제한 사항을 확인하세요. Foundry에서는 에이전트를 만들 때만 하네스를 선택할 수 있습니다. 기존 에이전트의 하네스를 변경할 수 없으며, 자체 모델 사용은 지원되지 않습니다. Copilot Studio에서도 에이전트를 만들 때 선택하지만, 현재 설명서에서는 표준 하네스 에이전트에서 하네스 기반 에이전트를 만드는 것을 지원합니다. 반대 방향으로 전환하는 것은 지원되지 않습니다. 두 플랫폼의 마이그레이션 옵션이 동일하다고 가정하지 마세요. Microsoft는 프로덕션 워크로드에 Foundry 하네스 미리 보기 사용을 권장하지 않습니다.

### 무엇을 선택해야 할까요?

> Q: 에이전트가 Teams 또는 Outlook에 있고, 모든 것을 Microsoft가 실행하기를 원합니다.
>
> A: Microsoft 365 Copilot의 엔진을 사용하는 선언형 에이전트를 선택하세요.

> Q: Azure에서 거버넌스가 적용되는 에이전트를 가장 빠르게 만들고 싶습니다.
>
> A: Foundry 프롬프트 에이전트로 시작하세요.

> Q: 프롬프트 에이전트에 다단계 파일, 도구, 기술 작업이 필요하고 미리 보기도 괜찮습니다.
>
> A: Microsoft Copilot 하네스(미리 보기)를 사용하는 프롬프트 에이전트를 고려하세요.

> Q: 자체 프레임워크, 상태, 미들웨어 또는 다중 에이전트 오케스트레이션이 필요합니다.
>
> A: Foundry 호스팅 에이전트를 선택하세요.

> Q: 자체 모델과 오케스트레이션이 필요하지만, 사용자가 Microsoft 365 Copilot에서 에이전트를 사용합니다.
>
> A: 사용자 지정 엔진 에이전트를 선택하세요.

경험 법칙: **Microsoft가 두뇌를 실행하기를 원하나요? 선언형 에이전트 또는 프롬프트 에이전트를 선택하세요. 두뇌를 직접 소유해야 하나요? 사용자 지정 엔진 또는 호스팅 에이전트를 선택하세요.** 여기서 "두뇌"는 단순히 모델 선택이 아니라 오케스트레이션을 의미합니다.

### 이해도 확인

**1. Microsoft Copilot 하네스는 새로운 에이전트 유형인가요?**

<details>
<summary>답변</summary>

아니요. 런타임 선택 사항입니다. Foundry 프롬프트 에이전트는 계속 프롬프트 에이전트로 유지됩니다.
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

네, 기존 Azure 에코시스템 도구를 특히 Microsoft Foundry Agent Service와 직접 통합할 수 있습니다. 이 서비스는 다른 Azure 서비스와 원활하게 작동하도록 구축되었습니다. 예를 들어 Bing, Azure AI Search, Azure Functions를 통합할 수 있습니다. Microsoft Foundry와도 긴밀하게 통합됩니다.

Microsoft Agent Framework도 `FoundryChatClient` 및 Azure ID를 통해 Azure 서비스와 통합되므로, 에이전트 도구에서 Azure 서비스를 직접 호출할 수 있습니다.

## 샘플 코드

Foundry 노트북을 사용하려면 [과정 설정 및 로그인 확인](../00-course-setup/README.md#verify-your-setup)을 완료하세요. 별도의 Azure OpenAI 노트북은 모델을 직접 호출합니다. 해당 노트북을 성공적으로 실행해도 Foundry 프로젝트에 대한 액세스가 확인되는 것은 아닙니다.

- 포털 실습: [Microsoft Foundry에서 에이전트 만들기](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot 하네스(미리 보기)를 사용하여 Foundry 프롬프트 에이전트 만들기 및 호출](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [호스팅 Agent Framework 에이전트 배포](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI 에이전트 프레임워크에 대해 더 궁금한 점이 있으신가요?

[Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)에 참여하여 다른 학습자를 만나고, 오피스 아워에 참석하고, AI 에이전트에 대한 질문의 답변을 받아 보세요.

## 참고 자료

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 개요</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot 선언형 에이전트와 사용자 지정 엔진 에이전트 비교</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 개요</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry의 프롬프트 에이전트</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">호스팅 에이전트 배포</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework 호스팅 에이전트 샘플</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">프롬프트 에이전트에서 Microsoft Copilot 하네스 사용(미리 보기)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry의 Microsoft Copilot 하네스 발표(2026년 10월 28일)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio의 Microsoft Copilot 하네스(미리 보기)</a>

## 이전 강의

[AI 에이전트 및 에이전트 사용 사례 소개](../01-intro-to-ai-agents/README.md)

## 다음 강의

[에이전트 설계 패턴 이해하기](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->