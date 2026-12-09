# Microsoft Agent Framework 살펴보기

![Agent Framework](../../../translated_images/ko/lesson-14-thumbnail.90df0065b9d234ee.webp)

### 소개

이번 강의에서 다룰 내용:

- Microsoft Agent Framework 이해하기: 주요 기능과 가치  
- Microsoft Agent Framework의 핵심 개념 살펴보기
- 고급 MAF 패턴: 워크플로, 미들웨어, 메모리

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다:

- Microsoft Agent Framework를 사용해 프로덕션 환경에 적합한 AI 에이전트 구축하기
- Microsoft Agent Framework의 핵심 기능을 에이전트 사용 사례에 적용하기
- 워크플로, 미들웨어, 관측 가능성 등의 고급 패턴 사용하기

## 코드 샘플 

코드 샘플은 [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 이 저장소의 다음 위치에서 확인할 수 있습니다: `xx-python-agent-framework` 및 `xx-dotnet-agent-framework` 파일.

## Microsoft Agent Framework 이해하기

![Framework 소개](../../../translated_images/ko/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) 은 AI 에이전트 구축을 위한 Microsoft의 통합 프레임워크입니다. 프로덕션 환경과 연구 환경 모두에서 볼 수 있는 다양한 에이전트 사용 사례에 유연하게 대응할 수 있으며, 다음을 포함합니다:

- **순차 에이전트 오케스트레이션** 단계별 워크플로가 필요한 시나리오에 적합합니다.
- **동시 오케스트레이션** 에이전트들이 동시에 작업을 완료해야 하는 시나리오에 적합합니다.
- **그룹 채팅 오케스트레이션** 에이전트들이 하나의 작업을 함께 수행할 수 있는 시나리오에 적합합니다.
- **핸드오프 오케스트레이션** 하위 작업을 완료한 에이전트가 작업을 다른 에이전트에 넘기는 시나리오에 적합합니다.
- **매그네틱 오케스트레이션** 관리자 에이전트가 작업 목록을 만들고 수정하며, 하위 에이전트가 작업을 완료하도록 조율하는 시나리오에 적합합니다.

프로덕션 환경에 AI 에이전트를 제공하기 위해 MAF에는 다음 기능도 포함되어 있습니다:

- **관측 가능성** OpenTelemetry를 사용하여 AI 에이전트의 모든 작업을 추적합니다. 여기에는 도구 호출, 오케스트레이션 단계, 추론 흐름, Microsoft Foundry 대시보드를 통한 성능 모니터링이 포함됩니다.
- <strong>보안</strong> Microsoft Foundry에서 에이전트를 기본적으로 호스팅하여 역할 기반 액세스, 비공개 데이터 처리, 기본 제공 콘텐츠 안전성 등의 보안 제어 기능을 활용합니다.
- <strong>복원력</strong> 에이전트 스레드와 워크플로를 일시 중지하고, 다시 시작하고, 오류에서 복구할 수 있어 장시간 실행되는 프로세스를 지원합니다.
- <strong>제어</strong> 사람의 승인이 필요한 작업을 표시하는 휴먼 인 더 루프 워크플로를 지원합니다.

또한 Microsoft Agent Framework는 다음과 같은 방식으로 상호 운용성을 지원합니다:

- **클라우드에 종속되지 않음** - 에이전트를 컨테이너, 온프레미스 및 여러 클라우드에서 실행할 수 있습니다.
- **공급자에 종속되지 않음** - Azure OpenAI, OpenAI 등 원하는 SDK를 사용해 에이전트를 만들 수 있습니다.
- **개방형 표준 통합** - 에이전트 간(A2A) 및 모델 컨텍스트 프로토콜 (MCP) 같은 프로토콜을 사용하여 다른 에이전트와 도구를 검색하고 활용할 수 있습니다.
- **플러그인 및 커넥터** - Microsoft Fabric, SharePoint, Pinecone, Qdrant 등의 데이터 및 메모리 서비스에 연결할 수 있습니다.

이제 이러한 기능이 Microsoft Agent Framework의 핵심 개념에 어떻게 적용되는지 살펴보겠습니다.

Microsoft Agent Framework 코드를 로컬에서 실행하거나, Microsoft Foundry에 호스팅 에이전트로 배포하거나, Foundry 프롬프트 에이전트에 연결할 수 있습니다. 프롬프트 에이전트를 사용하면 Foundry가 해당 에이전트의 오케스트레이션을 실행하고, 호스팅 에이전트를 배포하면 코드가 오케스트레이션을 담당하며 Foundry가 호스팅을 관리합니다. 다음을 참고하세요: [강의 02의 Microsoft 에이전트 유형 한눈에 보기](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) 프레임워크 선택과 런타임 및 호스팅 선택을 구분해 보세요.

## Microsoft Agent Framework의 핵심 개념

### 에이전트

![Agent Framework](../../../translated_images/ko/agent-components.410a06daf87b4fef.webp)

**에이전트 만들기**

추론 서비스를 정의하여 에이전트를 만듭니다 (LLM 공급자),
AI 에이전트가 따를 지침 집합과 할당된 `name`.
예제를 실행하기 전에 강의 종속성을 설치하고 Microsoft Foundry 프로젝트를 구성하세요
다음을 사용하여 [강의 설정 가이드](../00-course-setup/README.md) 한 뒤 실행하세요
이 예제들을.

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

독립 실행형 Azure OpenAI 엔드포인트는 다음을 참고하세요: [강의 2 Azure OpenAI 샘플](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
OpenAI도 사용하는 경우 환경 변수에 `OPENAI_API_KEY` 를 설정하세요. `OpenAIChatClient`
는 Responses API를 사용하고 `OpenAIChatCompletionClient` 는 Chat Completions API를 사용합니다.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI 호환 Chat Completions 엔드포인트의 경우 기본 URL과 모델을 지정하세요.
이 [MiniMax](https://platform.minimaxi.com/) 예제에도 다음 설정이 필요합니다: `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A 프로토콜을 사용하는 원격 에이전트는 다음을 참고하세요: [강의 11 A2A 샘플](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**에이전트 실행**

다음을 사용하세요: `agent.run()` 완전한 응답을 받으려면. 도착하는 대로 업데이트를 받으려면
를 반복해 순회하세요. `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

각 에이전트 실행에는 다음과 같은 매개변수를 사용자 지정하는 옵션도 지정할 수 있습니다: `max_tokens` 에이전트가 사용하는 `tools` 해당 에이전트가 호출할 수 있는 `model` 및 에이전트에 사용되는 그 자체.

사용자 작업을 완료하는 데 특정 모델이나 도구가 필요한 경우에 유용합니다.

<strong>도구</strong>

에이전트를 정의할 때 도구를 정의할 수 있습니다:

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

또한 에이전트를 실행할 때도 도구를 정의할 수 있습니다:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**에이전트 세션**

다음을 사용하고 `agent.create_session()` 각 실행에 동일한 세션을 전달하여
턴 간 대화 상태를 유지하세요. 세션 없이 실행하면 이후 실행과 컨텍스트를 공유하지 않습니다
합니다.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

그런 다음 세션을 직렬화하여 나중에 사용할 수 있도록 저장할 수 있습니다:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**에이전트 미들웨어**

에이전트는 사용자 작업을 완료하기 위해 도구 및 LLM과 상호 작용합니다. 특정 시나리오에서는 이러한 상호 작용 사이에 작업을 실행하거나 추적해야 합니다. 에이전트 미들웨어를 사용하면 다음을 수행할 수 있습니다:

*함수 미들웨어*

이 미들웨어를 사용하면 에이전트와 호출할 함수/도구 사이에서 작업을 실행할 수 있습니다. 예를 들어 함수 호출을 기록하고 싶을 때 사용할 수 있습니다.

아래 코드에서 `next` 는 다음 미들웨어를 호출할지 실제 함수를 호출할지 결정합니다.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*채팅 미들웨어*

이 미들웨어를 사용하면 에이전트와 LLM 요청 사이에서 작업을 실행하거나 기록할 수 있습니다.

여기에는 AI 서비스로 전송되는 `messages` 등 중요한 정보가 포함됩니다.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**에이전트 메모리**

앞서 `Agentic Memory` 강의에서 다뤘듯이 메모리는 에이전트가 서로 다른 컨텍스트에서 작동하도록 하는 중요한 요소입니다. MAF는 여러 종류의 메모리를 제공합니다:

*메모리 내 저장소*

애플리케이션 런타임 중 세션에 저장되는 메모리입니다.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*영구 메시지*

서로 다른 세션 간의 대화 기록을 저장할 때 사용되는 메모리입니다. 다음을 사용해 정의합니다: `chat_message_store_factory` :

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*동적 메모리*

에이전트 실행 전에 컨텍스트에 추가되는 메모리입니다. 이러한 메모리는 mem0 같은 외부 서비스에 저장할 수 있습니다:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**에이전트 관측 가능성**

관측 가능성은 안정적이고 유지 관리가 용이한 에이전트 시스템을 구축하는 데 중요합니다. MAF는 OpenTelemetry와 통합되어 추적 및 미터를 제공함으로써 관측 가능성을 높입니다.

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

MAF는 작업을 완료하기 위한 사전 정의된 단계와 각 단계의 구성 요소로 AI 에이전트를 포함하는 워크플로를 제공합니다.

워크플로는 제어 흐름을 더 잘 관리할 수 있도록 다양한 구성 요소로 이루어집니다. 워크플로는 또한 **다중 에이전트 오케스트레이션** 및 <strong>체크포인트</strong> 를 통해 워크플로 상태를 저장할 수 있습니다.

워크플로의 핵심 구성 요소는 다음과 같습니다:

<strong>실행기</strong>

실행기는 입력 메시지를 받고 할당된 작업을 수행한 뒤 출력 메시지를 생성합니다. 이렇게 하면 더 큰 작업을 완료하는 방향으로 워크플로가 진행됩니다. 실행기는 AI 에이전트일 수도 있고 사용자 지정 로직일 수도 있습니다.

<strong>엣지</strong>

엣지는 워크플로에서 메시지의 흐름을 정의하는 데 사용됩니다. 종류는 다음과 같습니다:

*직접 엣지* - 실행기 간 단순한 일대일 연결:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*조건부 엣지* - 특정 조건이 충족되면 활성화됩니다. 예를 들어 호텔 객실을 이용할 수 없을 때 실행기가 다른 옵션을 제안할 수 있습니다.

*스위치 케이스 엣지* - 정의된 조건에 따라 메시지를 서로 다른 실행기로 라우팅합니다. 예를 들어 여행 고객에게 우선 이용 권한이 있으면 해당 작업을 다른 워크플로에서 처리할 수 있습니다.

*팬아웃 엣지* - 하나의 메시지를 여러 대상으로 보냅니다.

*팬인 엣지* - 여러 실행기의 메시지를 모아 하나의 대상으로 보냅니다.

<strong>이벤트</strong>

워크플로의 관측 가능성을 높이기 위해 MAF는 실행과 관련된 기본 제공 이벤트를 제공합니다. 예를 들면 다음과 같습니다:

- `WorkflowStartedEvent`  - 워크플로 실행 시작
- `WorkflowOutputEvent` - 워크플로에서 출력 생성
- `WorkflowErrorEvent` - 워크플로에서 오류 발생
- `ExecutorInvokeEvent`  - 실행기 처리 시작
- `ExecutorCompleteEvent`  - 실행기 처리 완료
- `RequestInfoEvent` - 요청 발행

## 고급 MAF 패턴

앞 섹션에서는 Microsoft Agent Framework의 핵심 개념을 다뤘습니다. 더 복잡한 에이전트를 구축할 때 고려할 만한 고급 패턴은 다음과 같습니다:

- **미들웨어 구성**: 여러 미들웨어 핸들러 연결 ((로깅, 인증, 요청 제한 등)) 함수 미들웨어와 채팅 미들웨어를 사용해 에이전트 동작을 세밀하게 제어합니다.
- **워크플로 체크포인팅**: 워크플로 이벤트와 직렬화를 사용해 장시간 실행되는 에이전트 프로세스를 저장하고 다시 시작합니다.
- **동적 도구 선택**: 도구 설명에 대한 RAG와 MAF의 도구 등록을 결합하여 쿼리별로 관련 도구만 제공합니다.
- **다중 에이전트 핸드오프**: 워크플로 엣지와 조건부 라우팅을 사용해 전문 에이전트 간 핸드오프를 오케스트레이션합니다.

## LangChain / 및 LangGraph 에이전트 호스팅

Microsoft Agent Framework는 **프레임워크 간 상호 운용이 가능합니다** — MAF로 작성한 에이전트만 사용할 수 있는 것은 아닙니다. 이미 **LangChain** 또는 **LangGraph**, 로 에이전트를 구축했다면 이를 **Microsoft Foundry 호스팅 에이전트** 로 실행할 수 있습니다. 그러면 Foundry가 런타임, 세션, 확장, ID 및 프로토콜 엔드포인트를 관리하고, 에이전트 로직은 LangGraph에 그대로 유지됩니다.

이 작업은 `langchain_azure_ai.agents.hosting` 패키지를 사용해 수행합니다. 이 패키지는 Foundry 호스팅 에이전트가 사용하는 것과 동일한 프로토콜을 통해 컴파일된 LangGraph 그래프를 노출합니다.

**1. 호스팅 추가 기능 설치:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

다음 `hosting` 추가 기능은 Foundry 프로토콜 라이브러리를 설치합니다: `azure-ai-agentserver-responses` (OpenAI 호환 `/responses` 엔드포인트와) 일반 `azure-ai-agentserver-invocations` (엔드포인트 `/invocations` 가 포함됩니다.).

**2. 호스팅 프로토콜 선택:**

| 프로토콜 | 호스트 클래스 | 엔드포인트 | 사용 사례 |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI 호환 채팅, 스트리밍, 응답 기록, 대화 스레딩이 필요할 때 사용합니다. 대화형 에이전트에 권장되는 기본 옵션입니다. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | 사용자 지정 JSON 형식, 웹훅 스타일 엔드포인트 또는 비대화형 처리가 필요할 때 사용합니다. |

Foundry에서 **Responses API가 에이전트 개발을 위한 기본 API이므로**, 대부분의 에이전트는 다음으로 시작하세요: `ResponsesHostServer` .

**3. 환경 변수 구성** (`az login` 먼저 `DefaultAzureCredential` 인증할 수 있도록):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

에이전트가 나중에 Foundry의 호스팅 에이전트로 실행되면 플랫폼이 다음을 자동으로 주입합니다: `FOUNDRY_PROJECT_ENDPOINT` .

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

다음을 사용해 로컬에서 실행한 다음 `python main.py`에 Responses 요청을 보내세요. `http://localhost:8088/responses`.

**주요 동작:**

- <strong>대화</strong>: 클라이언트는 다음을 전달하여 대화를 이어갑니다: `previous_response_id` 또는 `conversation` ID. 그래프를 LangGraph 체크포인터로 컴파일한 경우 Foundry는 체크포인트에 대화 상태를 연결합니다 (프로덕션에서는 영구 체크포인터를 사용하세요. 로컬 테스트에는 `MemorySaver` 를 사용하면 됩니다.).
- **휴먼 인 더 루프**: 그래프에서 LangGraph를 사용하는 경우 `interrupt()`, `ResponsesHostServer` 대기 중인 인터럽트를 Responses `function_call` / `mcp_approval_request` 항목으로 표시하고, 클라이언트는 일치하는 항목을 전달해 재개합니다: `function_call_output` / `mcp_approval_response`.
- **Foundry에 배포**: 이 로컬 `ResponsesHostServer` 예제만으로는 Foundry 배포 템플릿이 되지 않습니다. 실제 배포를 위해 최신 [호스팅 에이전트 빠른 시작 가이드](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)를 따르고 LangChain의/LangGraph 경로를 선택한 다음, 유지 관리되는 [Foundry 호스팅 에이전트 샘플](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)을 사용하세요. 배포에는 **Foundry Project Manager** 역할과 추가 프로젝트 사전 요구 사항이 필요합니다. 리소스를 프로비저닝하기 전에 템플릿을 확인하세요.

이 예제의 실행 가능한 로컬 버전은 [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)에 있습니다. Invocations 프로토콜, 사용자 지정 요청 스키마, 문제 해결을 포함한 전체 LangGraph 호스팅 안내는 [LangGraph 에이전트를 Foundry 호스팅 에이전트로 호스팅하기](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents)를 참조하세요.

## 코드 샘플 

Microsoft Agent Framework의 코드 샘플은 이 저장소의 `xx-python-agent-framework` 및 `xx-dotnet-agent-framework` 파일에서 찾을 수 있습니다.

## Microsoft Agent Framework에 대해 더 궁금한 점이 있으신가요?

[Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)에 참여하여 다른 학습자들과 만나고, 오피스 아워에 참석하고, AI 에이전트에 대한 질문의 답변을 받아 보세요.
## 이전 강의

[AI 에이전트를 위한 메모리](../13-agent-memory/README.md)

## 다음 강의

[컴퓨터 사용 에이전트(CUA) 빌드하기](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->