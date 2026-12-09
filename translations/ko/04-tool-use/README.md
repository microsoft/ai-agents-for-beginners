[![좋은 AI 에이전트 설계 방법](../../../translated_images/ko/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(위 이미지를 클릭하면 이 강의의 동영상을 볼 수 있습니다)_

# 도구 사용 설계 패턴

도구는 AI 에이전트가 더 폭넓은 역량을 갖추게 해 주므로 유용합니다. 에이전트가 수행할 수 있는 작업이 제한되어 있더라도 도구를 추가하면 다양한 작업을 수행할 수 있습니다. 이 장에서는 AI 에이전트가 특정 도구를 사용해 목표를 달성하는 방법을 설명하는 도구 사용 설계 패턴을 살펴봅니다.

## 소개

이번 강의에서는 다음 질문에 답해 보겠습니다.

- 도구 사용 설계 패턴이란 무엇인가요?
- 어떤 사용 사례에 적용할 수 있나요?
- 구성 요소는 무엇이며/설계 패턴을 구현하는 데 필요한 building block은 무엇인가요?
- 신뢰할 수 있는 AI 에이전트를 만들기 위해 도구 사용 설계 패턴을 사용할 때 특별히 고려해야 할 사항은 무엇인가요?

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.

- 도구 사용 설계 패턴과 그 목적을 정의합니다.
- 도구 사용 설계 패턴을 적용할 수 있는 사용 사례를 파악합니다.
- 설계 패턴을 구현하는 데 필요한 핵심 요소를 이해합니다.
- 이 설계 패턴을 사용하는 AI 에이전트의 신뢰성을 보장하기 위한 고려 사항을 파악합니다.

## 도구 사용 설계 패턴이란 무엇인가요?

이 **도구 사용 설계 패턴** 은 LLM이 특정 목표를 달성하기 위해 외부 도구와 상호작용할 수 있도록 하는 데 중점을 둡니다. 도구는 에이전트가 작업을 수행하도록 실행할 수 있는 코드입니다. 도구는 계산기처럼 간단한 함수일 수도 있고, 주가 조회나 일기 예보와 같은 타사 서비스의 API 호출일 수도 있습니다. AI 에이전트에서 도구는 다음에 대응하여 에이전트가 실행하도록 설계됩니다. **모델이 생성한 함수 호출**.

## 어떤 사용 사례에 적용할 수 있나요?

AI 에이전트는 도구를 활용해 복잡한 작업을 완료하고, 정보를 검색하거나, 의사 결정을 내릴 수 있습니다. 도구 사용 설계 패턴은 데이터베이스, 웹 서비스 또는 코드 인터프리터와 같은 외부 시스템과 동적으로 상호작용해야 하는 상황에서 자주 사용됩니다. 이 기능은 다음과 같은 다양한 사용 사례에 유용합니다.

- **동적 정보 검색:** 에이전트는 외부 API나 데이터베이스를 조회해 최신 데이터를 가져올 수 있습니다 (예: 데이터 분석을 위해 SQLite 데이터베이스를 조회하거나, 주가 또는 날씨 정보를 가져오기).
- **코드 실행 및 해석:** 에이전트는 코드를 실행해 수학 문제를 풀거나, 보고서를 생성하거나, 시뮬레이션을 수행할 수 있습니다.
- **워크플로 자동화:** 작업 스케줄러, 이메일 서비스 또는 데이터 파이프라인과 같은 도구를 통합해 반복 작업이나 여러 단계로 이루어진 워크플로를 자동화합니다.
- **고객 지원:** 에이전트는 CRM 시스템, 티켓 관리 플랫폼 또는 기술 자료와 상호작용해 사용자의 문의를 해결할 수 있습니다.
- **콘텐츠 생성 및 편집:** 에이전트는 문법 검사기, 텍스트 요약기 또는 콘텐츠 안전성 평가 도구를 활용해 콘텐츠 제작 작업을 지원할 수 있습니다.

## 구성 요소는 무엇이며/도구 사용 설계 패턴을 구현하는 데 필요한 building block은 무엇인가요?

이러한 building block을 통해 AI 에이전트는 다양한 작업을 수행할 수 있습니다. 도구 사용 설계 패턴을 구현하는 데 필요한 핵심 요소를 살펴보겠습니다.

- **함수/도구 스키마**: 함수 이름, 목적, 필수 매개 변수 및 예상 출력 등 사용 가능한 도구를 자세히 정의합니다. 이러한 스키마를 통해 LLM은 어떤 도구를 사용할 수 있는지, 유효한 요청을 어떻게 구성해야 하는지 파악할 수 있습니다.

- **함수 실행 로직**: 사용자의 의도와 대화 맥락에 따라 도구를 언제, 어떻게 호출할지 결정합니다. 여기에는 도구 사용을 동적으로 판단하는 플래너 모듈, 라우팅 메커니즘 또는 조건부 흐름이 포함될 수 있습니다.

- **메시지 처리 시스템**: 사용자 입력, LLM 응답, 도구 호출 및 도구 출력 간의 대화 흐름을 관리하는 구성 요소입니다.

- **도구 통합 프레임워크**: 간단한 함수부터 복잡한 외부 서비스까지 다양한 도구에 에이전트를 연결하는 인프라입니다.

- **오류 처리 및 유효성 검사**: 도구 실행 실패를 처리하고, 매개 변수를 검증하며, 예기치 않은 응답을 관리하는 메커니즘입니다.

- **상태 관리**: 여러 차례에 걸친 상호작용에서 일관성을 유지할 수 있도록 대화 맥락, 이전 도구 상호작용 및 지속성 데이터를 추적합니다.

이제 함수/도구 호출을 자세히 살펴보겠습니다.
 
### 함수/도구 호출

함수 호출은 대규모 언어 모델이 (LLM이) 도구와 상호작용할 수 있게 하는 주요 방법입니다. '함수'와 '도구'라는 용어는 흔히 서로 바꿔 쓰이는데, 이는 '함수'가 (재사용 가능한 코드 블록) 으로, 에이전트가 작업을 수행하는 데 사용하는 '도구'이기 때문입니다. 함수 코드를 호출하려면 LLM은 사용자의 요청을 함수 설명과 비교해야 합니다. 이를 위해 사용 가능한 모든 함수의 설명을 담은 스키마를 LLM에 전달합니다. 그런 다음 LLM은 작업에 가장 적합한 함수를 선택하고 이름과 인수를 반환합니다. 선택된 함수를 호출하고, 그 응답을 LLM에 다시 전달하면 LLM은 해당 정보를 사용해 사용자의 요청에 답합니다.

에이전트의 함수 호출을 구현하려면 다음이 필요합니다.

1. 함수 호출을 지원하는 LLM 모델
2. 함수 설명이 포함된 스키마
3. 설명된 각 함수의 코드

예를 들어 도시의 현재 시간을 알아보는 작업을 살펴보겠습니다.

1. **함수 호출을 지원하는 LLM 초기화:**

    모든 모델이 함수 호출을 지원하는 것은 아니므로 사용하는 LLM이 이를 지원하는지 확인해야 합니다.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> 는 함수 호출을 지원합니다. Azure OpenAI를 대상으로 OpenAI 클라이언트를 초기화하는 것부터 시작하겠습니다. **Responses API** (안정적인 `/openai/v1/` 엔드포인트이며 `api_version` 필요하지 않습니다). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **함수 스키마 만들기**:

    다음으로 함수 이름, 함수의 동작 설명, 함수 매개 변수의 이름과 설명이 포함된 JSON 스키마를 정의하겠습니다.
    그런 다음 이 스키마를 앞서 만든 클라이언트에 전달하고, 샌프란시스코의 시간을 알아보려는 사용자 요청도 함께 전달합니다. 여기서 중요한 점은 반환되는 것이 **도구 호출** 이라는 것입니다. <strong>아니라</strong> 질문에 대한 최종 답변입니다. 앞서 설명했듯이 LLM은 작업에 선택한 함수의 이름과 해당 함수에 전달할 인수를 반환합니다.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **작업 수행에 필요한 함수 코드:**

    이제 LLM이 실행할 함수를 선택했으므로 작업을 수행하는 코드를 구현하고 실행해야 합니다.
    Python으로 현재 시간을 가져오는 코드를 구현할 수 있습니다. 또한 다음에서 이름과 인수를 추출하는 코드도 작성해야 합니다. response_message 최종 결과를 얻기 위해.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

함수 호출은 대부분의, 아니 거의 모든 에이전트 도구 사용 설계의 핵심입니다. 하지만 처음부터 직접 구현하는 일은 때때로 어려울 수 있습니다.
에서 살펴본 것처럼, [강의 2](../../../02-explore-agentic-frameworks) 에이전트 프레임워크는 도구 사용을 구현하는 데 필요한 사전 제작 building block을 제공합니다.
 
## 에이전트 프레임워크를 활용한 도구 사용 예시

다양한 에이전트 프레임워크를 사용해 도구 사용 설계 패턴을 구현하는 방법을 살펴보겠습니다.

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> 는 AI 에이전트를 구축하기 위한 오픈 소스 AI 프레임워크입니다. 도구를 Python 함수로 정의할 수 있게 해 함수 호출 과정을 간소화하며, `@tool` 데코레이터를 사용합니다. 프레임워크가 모델과 코드 간의 왕복 통신을 처리합니다. 또한 `FoundryChatClient`.

Microsoft Agent Framework에서 함수 호출이 이루어지는 과정은 다음 다이어그램과 같습니다.

![함수 호출](../../../translated_images/ko/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework에서는 데코레이터가 적용된 함수로 도구를 정의합니다. 앞서 살펴본 `get_current_time` 함수를 도구로 바꾸려면 `@tool` 데코레이터를 사용하면 됩니다. 프레임워크는 함수와 매개 변수를 자동으로 직렬화해 LLM에 전달할 스키마를 생성합니다.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### MCP 서버의 도구

도구가 반드시 직접 작성한 코드의 함수일 필요는 없습니다. Model Context Protocol을 지원하는 서버는 (MCP는 [강의 11](../11-agentic-protocols/README.md)) 에서 다루며, 도구와 함께 해당 도구의 스키마를 게시합니다. 프레임워크는 데코레이터가 적용된 함수를 직렬화하는 것과 같은 방식으로 이러한 도구를 불러올 수 있습니다. `MCPStreamableHTTPTool` 은 HTTP를 통해 이러한 서버에 연결하고, 도구 스키마를 읽은 뒤 로컬 도구와 함께 모델에 제공합니다.

아래 예제에서는 다음이 호스팅하는 웹 검색 서버를 사용합니다. <a href="https://keenable.ai" target="_blank">Keenable</a>입니다. 계정이나 API 키 없이 무료로 사용할 수 있습니다 (요청은 IP별로 속도 제한이 적용되므로)필요한 인증 정보는 모델에 사용할 것뿐입니다. 다른 원격 도구와 마찬가지로 모델이 작성한 검색어는 해당 서버로 전송됩니다.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

서버는 두 가지 도구를 게시합니다. `search_web_pages` 및 `fetch_page_content`입니다. 최신 정보가 필요한 질문이 들어오면 모델은 `search_web_pages`를 호출해 제목, URL, 텍스트 발췌문을 받아 이를 바탕으로 답변을 작성합니다. 이는 앞서 살펴본 `get_current_time` 예제와 동일한 흐름입니다.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) 는 두 번째 에이전트 프레임워크가 아니라 관리형 서비스입니다. 도구가 어디에서 실행되는지가 중요합니다. Foundry는 Code Interpreter 같은 호스팅 도구를 실행하지만, 사용자 지정 함수 호출을 실행하고 그 결과를 반환하는 것은 애플리케이션의 몫입니다. 대화에는 여러 차례에 걸친 기록을 저장할 수 있으므로 기존 thread/run API는 필요하지 않습니다.

Contoso의 영업 분석가를 떠올려 보세요. 로컬 함수로 권한이 부여된 영업 수치를 가져올 수 있습니다. 그런 다음 호스팅 도구를 사용해 분석가의 워크스테이션에서 모델 생성 코드를 실행하지 않고도 해당 수치를 분석할 수 있습니다.

![실행 중인 Agentic Service](../../../translated_images/ko/agent-service-in-action.34fb465c9a84659e.webp)

다음 예제에서는 합성 데이터를 사용해 분석 단계를 따로 보여 줍니다. 영구 에이전트를 만들지 않고 프로젝트의 Responses API를 직접 호출합니다. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) 는 지원되는 모델 및 지역이 필요하며, 별도의 컨테이너 요금이 부과될 수 있습니다. 이는 <strong>필수</strong> 항목이 아니므로 강의 노트북을 실행하는 데 필요하지 않습니다.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## 신뢰할 수 있는 AI 에이전트를 만들기 위해 도구 사용 설계 패턴을 사용할 때 특별히 고려해야 할 사항은 무엇인가요?

LLM이 동적으로 생성하는 SQL과 관련해 흔히 우려되는 점은 보안이며, 특히 SQL 인젝션이나 데이터베이스 삭제 또는 변조와 같은 악의적인 작업의 위험이 있습니다. 이러한 우려는 타당하지만 데이터베이스 액세스 권한을 적절히 설정하면 효과적으로 완화할 수 있습니다. 대부분의 데이터베이스에서는 데이터베이스를 읽기 전용으로 구성하면 됩니다. PostgreSQL 또는 Azure SQL과 같은 데이터베이스 서비스에서는 앱에 읽기 전용 (SELECT) 역할을 할당해야 합니다.

앱을 안전한 환경에서 실행하면 보호 수준을 더욱 높일 수 있습니다. 엔터프라이즈 환경에서는 일반적으로 운영 시스템에서 데이터를 추출하고 변환해, 사용하기 쉬운 스키마를 갖춘 읽기 전용 데이터베이스나 데이터 웨어하우스에 저장합니다. 이렇게 하면 데이터를 안전하게 유지하고 성능과 접근성을 최적화하는 동시에, 앱의 액세스를 제한된 읽기 전용으로 설정할 수 있습니다.

## 샘플 코드

전체 [Foundry 노트북 설정](../00-course-setup/README.md#verify-your-setup)을 완료하세요. 이 Python 노트북은 로컬 도구 함수를 사용하므로 원격 도구 서버나 모델 API 키가 필요하지 않습니다.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## 도구 사용 설계 패턴에 대해 더 궁금한 점이 있나요?

에 참여해 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 다른 학습자와 만나고, 오피스 아워에 참여하고, AI 에이전트에 관한 질문에 답변을 받아 보세요.

## 추가 자료

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service 워크숍</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer 다중 에이전트 워크숍</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework 개요</a>

## 이 에이전트 스모크 테스트 (선택 사항)

에서 에이전트 배포 방법을 배운 후 [강의 16](../16-deploying-scalable-agents/README.md)이 강의의 에이전트를 스모크 테스트할 수 있습니다. `TravelToolAgent` (여전히 도구를 호출하고 답변을 제공하는지 확인하려면) 을 사용하세요 [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)실행 방법은 [`tests/README.md`](../tests/README.md) 을 참조하세요.

## 이전 강의

[에이전트 설계 패턴 이해하기](../03-agentic-design-patterns/README.md)

## 다음 강의

[에이전트 기반 RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->