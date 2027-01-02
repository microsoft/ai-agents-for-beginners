# Microsoft Agent Framework 살펴보기

![Agent Framework](../../../translated_images/ko/lesson-14-thumbnail.90df0065b9d234ee.webp)

### 소개

이 강의에서 다룰 내용:

- Microsoft Agent Framework 이해하기: 주요 기능과 가치  
- Microsoft Agent Framework의 핵심 개념 살펴보기
- 고급 MAF 패턴: 워크플로, 미들웨어, 메모리

## 학습 목표

이 강의를 마치면 다음을 수행할 수 있습니다.

- Microsoft Agent Framework를 사용해 프로덕션용 AI 에이전트 구축하기
- 에이전트 활용 사례에 Microsoft Agent Framework의 핵심 기능 적용하기
- 워크플로, 미들웨어, 관측 가능성을 비롯한 고급 패턴 사용하기

## 코드 샘플 

다음의 코드 샘플은 [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 저장소의 다음 경로에서 확인할 수 있습니다. `xx-python-agent-framework` 및 `xx-dotnet-agent-framework` 파일.

## Microsoft Agent Framework 이해하기

![Framework 소개](../../../translated_images/ko/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 는 AI 에이전트 구축을 위한 Microsoft의 통합 프레임워크입니다. 프로덕션 및 연구 환경에서 볼 수 있는 다양한 에이전트 활용 사례에 대응할 수 있는 유연성을 제공하며, 다음을 포함합니다.

- **순차 에이전트 오케스트레이션** 단계별 워크플로가 필요한 시나리오에 적합합니다.
- **동시 오케스트레이션** 에이전트가 동시에 작업을 완료해야 하는 시나리오에 적합합니다.
- **그룹 채팅 오케스트레이션** 에이전트가 하나의 작업에서 함께 협업할 수 있는 시나리오에 적합합니다.
- **핸드오프 오케스트레이션** 하위 작업이 완료되면 에이전트가 서로 작업을 넘기는 시나리오에 적합합니다.
- **매그네틱 오케스트레이션** 관리자 에이전트가 작업 목록을 만들고 수정하며, 하위 에이전트가 작업을 완료하도록 조정하는 시나리오에 적합합니다.

프로덕션 환경에서 AI 에이전트를 제공하기 위해 MAF에는 다음과 같은 기능도 포함되어 있습니다.

- **관측 가능성** OpenTelemetry를 사용해 AI 에이전트의 모든 동작을 추적합니다. 여기에는 도구 호출, 오케스트레이션 단계, 추론 흐름 및 Microsoft Foundry 대시보드를 통한 성능 모니터링이 포함됩니다.
- <strong>보안</strong> Microsoft Foundry에서 에이전트를 기본적으로 호스팅하여 역할 기반 액세스, 비공개 데이터 처리, 기본 제공 콘텐츠 안전 기능 등의 보안 제어를 제공합니다.
- <strong>복원력</strong> 에이전트 스레드와 워크플로를 일시 중지하고, 다시 시작하며, 오류에서 복구할 수 있어 장시간 실행되는 프로세스를 지원합니다.
- <strong>제어</strong> 사람이 개입하는 워크플로를 지원하여 사람의 승인이 필요한 작업을 표시할 수 있습니다.

Microsoft Agent Framework는 다음과 같은 상호 운용성도 중시합니다.

- **클라우드에 종속되지 않음** - 에이전트는 컨테이너, 온-프레미스 및 다양한 클라우드에서 실행할 수 있습니다.
- **공급자에 종속되지 않음** - Azure OpenAI 및 OpenAI를 비롯해 원하는 SDK로 에이전트를 만들 수 있습니다.
- **개방형 표준 통합** - 에이전트 간(A2A) 및 모델 컨텍스트 프로토콜 (MCP) 등의 프로토콜을 사용해 다른 에이전트와 도구를 검색하고 사용할 수 있습니다.
- **플러그인 및 커넥터** - Microsoft Fabric, SharePoint, Pinecone, Qdrant와 같은 데이터 및 메모리 서비스에 연결할 수 있습니다.

이제 이러한 기능이 Microsoft Agent Framework의 핵심 개념에 어떻게 적용되는지 살펴보겠습니다.

Microsoft Agent Framework 코드를 로컬에서 실행하거나, 호스팅 에이전트로 Microsoft Foundry에 배포하거나, Foundry 프롬프트 에이전트에 연결할 수 있습니다. 프롬프트 에이전트를 사용하면 Foundry가 해당 에이전트의 오케스트레이션을 실행합니다. 호스팅 에이전트를 배포하면 코드는 오케스트레이션을 담당하고 Foundry는 호스팅을 관리합니다. 다음을 참조하세요. [강의 02의 Microsoft 에이전트 유형 한눈에 보기](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) 프레임워크 선택을 런타임 및 호스팅 선택과 구분해 이해하세요.

## Microsoft Agent Framework의 핵심 개념

### 에이전트

![Agent Framework](../../../translated_images/ko/agent-components.410a06daf87b4fef.webp)

**에이전트 만들기**

에이전트를 만들려면 추론 서비스를 정의하고 (LLM 공급자)와 AI 에이전트가 따라야 할
지침 집합 및 할당된 항목을 지정합니다. `name`.
강의 종속성을 설치하고 Microsoft Foundry 프로젝트를 구성하세요.
다음 [강의 설정 가이드](../00-course-setup/README.md) 를 참조한 후
이 예제를 실행하세요.

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

독립 실행형 Azure OpenAI 엔드포인트는 다음을 참조하세요. [강의 2 Azure OpenAI 샘플](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework에는 OpenAI 클라이언트도 두 가지 포함되어 있습니다. 차이점은 호출하는
API입니다.

• **`OpenAIChatClient`**: Responses API를 사용합니다. 이 강의에서 에이전트와 도구에 사용하는 최신 API입니다.

• **`OpenAIChatCompletionClient`**: Chat Completions API를 사용합니다. 기존 앱에서 여전히 많이 사용하는, 메시지를 보내고 응답을 받는 방식의 이전 API입니다.

이 강의에서 두 클라이언트 모두 Microsoft Foundry의 모델 배포에 연결합니다. 다음 값을 전달하세요.
두 클라이언트에 `azure_endpoint` 및 `credential`를 사용합니다. 다음의 `AZURE_OPENAI_ENDPOINT` 및
`AZURE_OPENAI_DEPLOYMENT` 값은 [강의 설정 가이드](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

어느 것을 선택할지 잘 모르겠다면 `OpenAIChatClient`를 선택하세요. 여기서 `model` 값은 Foundry 배포의
이름이므로, OpenAI가 아니라
[Foundry 모델 사용 중단 일정](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
을 따릅니다.

OpenAI 호환 Chat Completions 엔드포인트의 경우 기본 URL과 모델을 지정하세요.
이 [MiniMax](https://platform.minimaxi.com/) 예제에는 다음도 필요합니다. `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A 프로토콜을 사용하는 원격 에이전트는 다음을 참조하세요. [강의 11 A2A 샘플](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**에이전트 실행**

를 사용하면 전체 응답을 받을 수 있습니다. 업데이트가 도착하는 대로 받으려면 `agent.run()` 를 사용하세요.
를 반복합니다. `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

각 에이전트 실행에는 다음과 같은 매개 변수를 사용자 지정하는 옵션도 포함될 수 있습니다. `max_tokens` 에이전트가 사용하는 `tools` 에이전트가 호출할 수 있는 도구, 그리고 에이전트에 사용되는 `model` 자체도 지정할 수 있습니다.

이는 사용자의 작업을 완료하는 데 특정 모델이나 도구가 필요한 경우 유용합니다.

<strong>도구</strong>

에이전트를 정의할 때 도구를 지정할 수 있습니다.

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

에이전트를 실행할 때도 지정할 수 있습니다.

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**에이전트 세션**

를 사용하고 각 실행에 동일한 세션을 전달하면 `agent.create_session()` 대화 차례 간 대화 상태를 유지할 수 있습니다.
세션 없이 실행하면 이후 실행과 컨텍스트를 공유하지
않습니다.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

그런 다음 세션을 직렬화해 나중에 사용하도록 저장할 수 있습니다.

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**에이전트 미들웨어**

에이전트는 사용자 작업을 완료하기 위해 도구 및 LLM과 상호 작용합니다. 특정 시나리오에서는 이러한 상호 작용 사이에 작업을 실행하거나 추적하고자 할 수 있습니다. 에이전트 미들웨어를 사용하면 다음을 통해 이를 수행할 수 있습니다.

*함수 미들웨어*

이 미들웨어를 사용하면 에이전트와 호출할 함수 도구 사이에서 작업을 실행할 수 있습니다./예를 들어 함수 호출을 기록하려는 경우에 사용할 수 있습니다.

아래 코드에서 `next` 는 다음 미들웨어 또는 실제 함수를 호출할지 결정합니다.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*채팅 미들웨어*

이 미들웨어를 사용하면 에이전트와 LLM 요청 사이에서 작업을 실행하거나 기록할 수 있습니다.

여기에는 AI 서비스로 전송되는 `messages` 등의 중요한 정보가 포함됩니다.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**에이전트 메모리**

의 [에이전트 메모리 강의](../13-agent-memory/README.md)에서 메모리가 중요한 이유를 살펴봤습니다.
메모리를 사용하면 에이전트가 이전에 알려준 내용을 기억하므로 같은 말을 반복할 필요가 없습니다.
Microsoft Agent Framework는 메모리를 위한 세 가지 구성 요소를 제공하며, 각 구성 요소는
이전 구성 요소를 기반으로 합니다. 세 가지를 한꺼번에 사용할 필요는 없습니다. 세션부터 시작하고
에이전트에 필요할 때 나머지를 추가하세요.

*세션을 사용한 단기 메모리*

하나의 <strong>세션은</strong> 대화 기록을 보관합니다. 대화 중 에이전트가 사용하는 메모장이라고
생각하면 됩니다. 위의 에이전트 세션 섹션에서 세션을 살펴봤습니다.

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

별도로 설정할 것은 없습니다. Agent Framework는 세션에 메시지를 저장해
줍니다. 이때 기본 제공되는 **기록 공급자** ((메시지를 로드하고 저장하는 구성 요소))
를 `InMemoryHistoryProvider`사용합니다. 이 메모장은 프로그램이 실행되는 동안에만 유지됩니다.

*나중에 사용할 대화 저장하기*

앱을 다시 시작한 후에도 대화를 이어가려면 세션을 저장한 뒤 다시 로드하세요.
`to_dict()` 는 기록을 포함한 세션을 저장 가능한 일반 데이터로 변환합니다.

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

복원된 세션에 이전
메시지가 남아 있으므로 에이전트는 "리스본"이라고 답할 수 있습니다. 실제 앱에서는 보통 로컬 파일이 아니라 데이터베이스에 사용자별로 저장된 세션을 사용합니다.
합니다.

*컨텍스트 공급자를 사용한 장기 메모리*

때로는 에이전트가 다음과 같이 *서로 다른* 대화에서도 특정 정보를 기억해야 합니다. 예를 들어
여행자가 선호하는 좌석이 있습니다. 이를 처리하는 것이 **컨텍스트 공급자** 입니다. Agent Framework가 각 실행에서 호출하는
두 가지 훅이 있는 작은 클래스입니다.

• **`before_run`**: 모델을 호출하기 전에 실행됩니다. "이 여행자는 창가 좌석을 선호합니다"처럼 에이전트가 기억해야 할 내용을 추가하는 데 사용하세요.

• **`after_run`**: 모델이 응답한 후 실행됩니다. 기억해 둘 만한 새로운 정보를 찾는 데 사용하세요.

다음은 한 가지 유형의 선호를 기억하는 간단한 공급자입니다.

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

사용하려면 공급자를 다음 항목에 전달하세요. `as_agent()` 동일한 `client` 강의
시작 부분에서 만든

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

두 번째 실행은 새 세션으로 시작하므로 첫 번째 대화를 볼 수 없습니다. 하지만
가 저장된 선호를 `before_run` 지침에 추가했기 때문에
에이전트는 여전히 창가 좌석을 제안합니다. 세션도 이전처럼 계속 작동합니다. 사용자 지정 공급자를 지정하지 않으면 Agent Framework가 기본 제공 기록 공급자를 자동으로 추가합니다.
합니다.

이 예제에서는 모든 사용자의 선호를 메모리에 저장합니다. 학습용으로는 괜찮습니다.
실제 앱에서는 데이터베이스에 사용자별로 저장해야 합니다. 바로 사용할 수 있는 메모리 서비스도 같은 방식으로 연결됩니다. 예를 들어 선택 사항인
패키지는 `agent-framework-mem0` 작성 시점에 (프리릴리스였으며
다음을) 제공합니다. `Mem0ContextProvider`메모리를 저장하는
[Mem0를](../13-agent-memory/README.md#mem0).

**사용합니다.**

안정적이고 유지 관리하기 쉬운 에이전트 시스템을 구축하려면 관측 가능성이 중요합니다. MAF는 OpenTelemetry와 통합되어 더 나은 관측 가능성을 위한 추적 및 측정 지표를 제공합니다.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### 워크플로

MAF는 작업을 완료하기 위해 미리 정의된 단계를 제공하는 워크플로를 지원하며, 해당 단계의 구성 요소로 AI 에이전트를 포함할 수 있습니다.

워크플로는 제어 흐름을 더 잘 관리할 수 있는 여러 구성 요소로 이루어집니다. 또한 워크플로는 **다중 에이전트 오케스트레이션** 및 <strong>체크포인팅</strong> 을 지원하여 워크플로 상태를 저장할 수 있습니다.

워크플로의 핵심 구성 요소는 다음과 같습니다.

<strong>실행기</strong>

실행기는 입력 메시지를 받고 할당된 작업을 수행한 다음 출력 메시지를 생성합니다. 이로써 워크플로가 진행되어 더 큰 작업을 완료하게 됩니다. 실행기는 AI 에이전트이거나 사용자 지정 로직일 수 있습니다.

<strong>엣지</strong>

엣지는 워크플로의 메시지 흐름을 정의하는 데 사용됩니다. 다음과 같은 유형이 있습니다.

*직접 엣지* - 실행기를 일대일로 연결합니다.

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*조건부 엣지* - 특정 조건이 충족된 후 활성화됩니다. 예를 들어 호텔 객실을 이용할 수 없는 경우 실행기가 다른 선택지를 제안할 수 있습니다.

*스위치 케이스 엣지* - 정의된 조건에 따라 메시지를 서로 다른 실행기로 라우팅합니다. 예를 들어 여행 고객에게 우선 이용 권한이 있으면 해당 작업을 다른 워크플로에서 처리할 수 있습니다.

*팬아웃 엣지* - 하나의 메시지를 여러 대상으로 보냅니다.

*팬인 엣지* - 여러 실행기의 메시지를 모아 하나의 대상으로 보냅니다.

<strong>이벤트</strong>

각 `event.type` 에서 `WorkflowEvent` 무슨 일이 있었는지 확인하세요.

- `started` - 워크플로 실행이 시작됩니다.
- `output` - 워크플로가 다음 위치에서 출력을 생성합니다. `event.data`
- `failed` - 워크플로가 오류와 함께 종료됩니다.
- `executor_invoked` - 실행기가 처리를 시작합니다.
- `executor_completed` - 실행기가 처리를 완료합니다.
- `request_info` - 실행기가 입력을 요청합니다. 다음을 사용해 `event.request_id` 응답을 보내세요.

## 고급 MAF 패턴

위 섹션에서는 Microsoft Agent Framework의 핵심 개념을 다뤘습니다. 더 복잡한 에이전트를 구축할 때 고려할 만한 고급 패턴은 다음과 같습니다.

- **미들웨어 구성**: 여러 미들웨어 핸들러를 연결합니다. (로깅, 인증, 속도 제한) 함수 및 채팅 미들웨어를 사용해 에이전트 동작을 세밀하게 제어합니다.
- **워크플로 체크포인팅**: 워크플로 이벤트와 직렬화를 사용해 장기 실행 에이전트 프로세스를 저장하고 다시 시작합니다.
- **동적 도구 선택**: 도구 설명에 대한 RAG와 MAF의 도구 등록을 결합해 쿼리마다 관련 도구만 제공합니다.
- **다중 에이전트 핸드오프**: 워크플로 엣지와 조건부 라우팅을 사용해 전문 에이전트 간의 작업 전달을 조율합니다.

## LangChain 에이전트 / 를 Microsoft Foundry에서 호스팅하기

Microsoft Agent Framework는 **프레임워크 간 상호 운용성을 지원하므로** MAF로 작성된 에이전트만 사용할 수 있는 것은 아닙니다. 이미 **LangChain** 또는 **LangGraph**, 를 **Microsoft Foundry 호스팅 에이전트** 로 실행할 수 있습니다. 그러면 에이전트 로직은 LangGraph에 그대로 유지되고 Foundry가 런타임, 세션, 확장, ID 및 프로토콜 엔드포인트를 관리합니다.

이는 `langchain_azure_ai.agents.hosting` 패키지를 통해 수행됩니다. 이 패키지는 Foundry 호스팅 에이전트가 사용하는 것과 동일한 프로토콜을 통해 컴파일된 LangGraph 그래프를 노출합니다.

**1. 호스팅 추가 기능 설치:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

이 `hosting` 추가 기능은 Foundry 프로토콜 라이브러리를 설치합니다: `azure-ai-agentserver-responses` (OpenAI와 호환되는 `/responses` 엔드포인트) 및 `azure-ai-agentserver-invocations` (범용 `/invocations` 엔드포인트).

**2. 호스팅 프로토콜 선택:**

| 프로토콜 | 호스트 클래스 | 엔드포인트 | 사용 시기 |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI 호환 채팅, 스트리밍, 응답 기록 및 대화 스레드 기능이 필요할 때 사용하세요. 대화형 에이전트에 권장되는 기본 옵션입니다. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | 사용자 지정 JSON 형식, 웹훅 스타일 엔드포인트 또는 대화형이 아닌 처리가 필요할 때 사용하세요. |

왜냐하면 **Responses API는 Foundry에서 에이전트 개발을 위한 기본 API이므로**, 대부분의 에이전트는 `ResponsesHostServer` 로 시작하세요.

**3. 환경 변수 구성** (`az login` 을 먼저 설정하면 `DefaultAzureCredential` 가 인증할 수 있습니다):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

나중에 에이전트가 Foundry에서 호스팅 에이전트로 실행되면 플랫폼이 `FOUNDRY_PROJECT_ENDPOINT` 을 자동으로 주입합니다.

**4. Responses 프로토콜을 통해 LangGraph 에이전트 노출:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

다음 명령으로 로컬에서 실행한 다음 `python main.py`, Responses 요청을 `http://localhost:8088/responses`.

**주요 동작:**

- <strong>대화</strong>: 클라이언트는 다음을 전달하여 대화를 이어갑니다 `previous_response_id` 또는 `conversation` ID. 그래프가 LangGraph 체크포인터로 컴파일된 경우 Foundry는 대화 상태를 체크포인트에 연결합니다 (프로덕션 환경에서는 영구 체크포인터를 사용하세요. `MemorySaver` 는 로컬 테스트에 적합합니다).
- **휴먼 인 더 루프**: 그래프에서 LangGraph의 `interrupt()`, `ResponsesHostServer` 대기 중인 인터럽트를 Responses `function_call` / `mcp_approval_request` 항목으로 표시하며, 클라이언트는 이에 일치하는 항목으로 작업을 재개합니다 `function_call_output` / `mcp_approval_response`.
- **Foundry에 배포**: 이 로컬 `ResponsesHostServer` 예제 자체는 Foundry 배포 템플릿이 아닙니다. 실제로 배포하려면 최신 [호스팅 에이전트 빠른 시작 가이드](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), 해당 LangChain/LangGraph 경로를 선택하고 유지 관리되는 [Foundry 호스팅 에이전트 샘플](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)을 사용하세요. 배포에는 **Foundry Project Manager** 역할과 추가 프로젝트 사전 요건이 필요합니다. 리소스를 프로비저닝하기 전에 템플릿을 검토하세요.

이 예제의 로컬에서 실행 가능한 버전은 [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)에 있습니다. Invocations 프로토콜, 사용자 지정 요청 스키마 및 문제 해결을 포함한 LangGraph 호스팅 전체 안내는 다음을 참조하세요: [LangGraph 에이전트를 Foundry 호스팅 에이전트로 호스팅하기](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## 코드 샘플 

Microsoft Agent Framework의 코드 샘플은 이 저장소의 `xx-python-agent-framework` 및 `xx-dotnet-agent-framework` 파일에서 확인할 수 있습니다.

## Microsoft Agent Framework에 대해 더 궁금한 점이 있으신가요?

참여하세요: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 에 참여해 다른 학습자들을 만나고, 오피스 아워에 참석하며 AI 에이전트에 관한 질문의 답변을 받아 보세요.
## 이전 강의

[AI 에이전트의 메모리](../13-agent-memory/README.md)

## 다음 강의

[컴퓨터 사용 에이전트 구축 (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->