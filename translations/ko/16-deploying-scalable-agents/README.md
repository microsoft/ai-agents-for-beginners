# Microsoft Foundry를 사용한 확장 가능한 에이전트 배포

![확장 가능한 에이전트 배포](../../../translated_images/ko/lesson-16-thumbnail.d78cace536bc5d50.webp)

이 과정의 지금까지 여러분은 노트북 안에서, 다음을 통해 실행되는 에이전트를 구축했습니다. `az login` 그리고 몇 가지 환경 변수만으로 구동됩니다. 이것은 학습하기에 정확히 올바른 방법입니다. 하지만 새벽 3시에 수천 명의 고객이 의존하는 에이전트를 운영하는 방법으로는 적절하지 않습니다.

이번 강의에서는 “내 컴퓨터에서는 작동해”와 “프로덕션 환경에서 안정적이고 합리적인 비용으로 작동해” 사이의 간극을 다룹니다. 다음을 사용해 그 간극을 메웁니다. **Microsoft Foundry** 와 **Microsoft Foundry Agent Service**, 그리고 도구, 검색 증강, 메모리, 평가 및 모니터링 기능을 갖춘 실제 고객 지원 에이전트를 구축합니다.

## 소개

이번 강의에서 다룰 내용:

- 다음 두 에이전트의 차이 **프로토타입 에이전트** 와 **배포된 에이전트**, 그리고 이러한 전환은 대부분 모델을 <em>둘러싼</em> 모든 것에 관한 이유.
- **에이전트 배포 패턴** 클라이언트 호스팅, 서비스 호스팅 (호스팅 에이전트), 워크플로 오케스트레이션 방식.
- Microsoft Foundry의 **에이전트 수명 주기** — 생성, 버전 관리, 배포, 평가, 관찰, 폐기.
- **확장 전략**: 모델 라우팅, 캐싱, 동시성, 무상태 설계.
- **관측 가능성** OpenTelemetry 및 Foundry 추적 기능을 사용합니다.
- **비용 최적화** 모델 선택, 라우팅, 평가 게이트를 통해 수행합니다.
- **엔터프라이즈 고려 사항**: 거버넌스, 사람의 승인, 프로덕션에서 MCP 서버를 안전하게 실행하는 방법.

## 학습 목표

이 강의를 마치면 다음을 수행하는 방법을 알게 됩니다.

- 주어진 에이전트 워크로드에 적합한 배포 패턴을 선택합니다.
- 에이전트를 Microsoft Foundry Agent Service에 배포하여 버전 관리, 거버넌스 및 관측이 가능하도록 합니다.
- 추적을 위해 에이전트를 계측하고 모든 릴리스 전에 실행되는 평가 파이프라인을 연결합니다.
- 모델 라우팅과 캐싱을 적용해 규모가 커져도 지연 시간과 비용을 제어합니다.
- 위험도가 높은 작업에 사람의 승인 게이트를 추가하고 프로덕션에 안전한 방식으로 MCP 서버를 통합합니다.

## 선수 조건

이 강의는 이전 강의를 완료했으며 다음 내용에 익숙하다고 가정합니다.

- 다음을 사용한 에이전트 구축 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14강).
- [도구 사용](../04-tool-use/README.md) (4강) 및 [에이전트 기반 RAG](../05-agentic-rag/README.md) (5강).
- [에이전트 메모리](../13-agent-memory/README.md) (13강) 및 [에이전트 프로토콜 / MCP](../11-agentic-protocols/README.md) (11강).
- [관측 가능성 및 평가](../10-ai-agents-production/README.md) (10강) — 이번 강의는 이 내용을 직접 바탕으로 합니다.

또한 다음이 필요합니다.

- 다음이 필요합니다. **Azure 구독** 및 **Microsoft Foundry 프로젝트** 배포된 채팅 모델이 하나 이상 포함된.
- 다음 **Azure CLI** 프로젝트 디렉터리에 로그인되어 있고 **Foundry 사용자** 프로젝트에 대한 역할이 있어야 합니다. 다음을 따르세요. [과정 설정 및 로그인 확인](../00-course-setup/README.md#verify-your-setup).
- Python 3.12 이상 및 저장소에 포함된 패키지 [`requirements.txt`](../../../requirements.txt).

노트북 전체를 실행하는 데는 배포 하나와 메모리 내 정책 데이터만 있으면 됩니다. 두 가지 라우팅 계층을 시험해 보려면 다음을 설정하세요. `AZURE_AI_SMALL_MODEL` 그리고 `AZURE_AI_LARGE_MODEL` 같은 프로젝트의 실제 배포 이름으로 지정합니다. 선택 사항인 Azure AI Search를 사용하려면 다음 두 가지를 제공하세요. `AZURE_SEARCH_SERVICE_ENDPOINT` 그리고 읽기 전용 쿼리 키를 지정하세요. `AZURE_SEARCH_API_KEY`기존 인덱스 (`contoso-policies`또는 `AZURE_SEARCH_INDEX_NAME`) 에는 검색 가능한 정책 텍스트가 있어야 하며, 검색 결과에 이 텍스트가 반환되어야 합니다. `content` 필드. 노트북은 인덱스를 쿼리하지만, 인덱스를 생성하거나 채우지는 않습니다.

## 프로토타입에서 프로덕션까지: 실제로 달라지는 점

프로토타입 에이전트와 프로덕션 에이전트는 추론, 도구 호출, 응답이라는 동일한 핵심 루프를 공유합니다. 달라지는 것은 그 루프를 둘러싼 모든 것입니다. 프로덕션 에이전트에서 모델이 차지하는 비중은 아마 20%이고, 나머지 80%는 운영을 위한 골격입니다.

| 고려 사항 | 프로토타입 | 프로덕션 |
| --- | --- | --- |
| <strong>호스팅</strong> | 노트북에서 실행 | 버전 관리 및 단계적 배포를 거치는 호스팅 서비스로 실행 |
| **ID** | 사용자의 `az login` 토큰 | 범위가 지정된 RBAC를 사용하는 관리 ID |
| <strong>상태</strong> | 메모리에 저장되며 다시 시작하면 사라짐 | 외부에 저장 (스레드 저장소, 메모리 서비스) |
| <strong>오류</strong> | 스택 추적을 직접 확인 | 재시도, 대체 경로, 배달 못한 메시지, 경고 |
| <strong>비용</strong> | “몇 센트면 돼” | 요청별 추적, 라우팅, 캐싱, 예산 관리 |
| <strong>품질</strong> | 출력을 직접 눈으로 확인 | 모든 릴리스 전에 자동 평가 |
| <strong>신뢰</strong> | 모든 작업을 직접 승인 | 위험 작업에는 정책 및 사람 개입 적용 |

이 표를 기억하세요. 아래의 각 절은 이 표의 행 하나에 대응합니다.

## 에이전트 배포 패턴

흔히 조합해서 사용하는 패턴은 세 가지입니다.

프로덕션 런타임을 선택하기 전에 다음을 비교해 보세요. [2강의 Microsoft 에이전트 유형 한눈에 보기](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). 모델, 지침, 도구만 있으면 Foundry 프롬프트 에이전트를 선택하고, 자체 프레임워크, 상태, 미들웨어 또는 다중 에이전트 오케스트레이션이 필요하면 호스팅 에이전트를 선택하세요. Microsoft Copilot 하네스를 사용하는 프롬프트 에이전트는 (미리 보기) 를 통해 파일, 도구 및 스킬을 사용하는 다단계 작업을 관리형으로 수행할 수 있지만, Microsoft는 이 미리 보기 기능을 프로덕션 워크로드에 권장하지 않습니다. 이 하네스는 프롬프트 에이전트의 런타임 선택 사항이지, 별도의 에이전트 유형이 아닙니다.

### 1. 클라이언트 호스팅 에이전트

에이전트 객체는 다음 내부에 있습니다. <em>여러분의</em> 애플리케이션 프로세스. 코드가 모델 공급자를 직접 호출하고, 추론 루프는 서비스에서 실행됩니다. 이전 강의에서 모두 사용했던 방식입니다.

- **다음과 같은 경우에 사용** 추론 루프를 완전히 제어하거나 사용자 지정 미들웨어가 필요하거나, 기존 백엔드에 에이전트를 내장하는 경우.
- <strong>장단점</strong>: 확장, 상태 및 복원력을 직접 관리해야 합니다.

### 2. 호스팅 에이전트 (Foundry Agent Service)

자체 에이전트 코드와 프레임워크를 컨테이너에 패키징합니다. 추론 루프와 오케스트레이션은 자체 코드가 담당하고, Foundry는 컨테이너를 실행하면서 엔드포인트, ID, 확장 및 관측 기능을 제공합니다. Foundry가 오케스트레이션까지 담당하는 프롬프트 에이전트와는 다릅니다.

- **다음과 같은 경우에 사용** Foundry가 관리하는 호스팅 환경에서 자체 프레임워크, 상태, 미들웨어 또는 다중 에이전트 오케스트레이션이 필요한 경우.
- <strong>장단점</strong>: Foundry가 호스팅을 관리하더라도 에이전트 로직과 종속성은 계속 유지 관리해야 합니다.

### 3. 에이전트 워크플로

여러 에이전트 (와 도구) 를 명시적 제어 흐름으로 구성된 그래프로 조합합니다. 여기에는 순차 단계, 분기, 사람 승인 노드, 일시 중지 및 재개가 가능한 내구성 있는 체크포인트가 포함됩니다. 이는 Microsoft Agent Framework의 <strong>워크플로</strong> 기능을 대규모 배포에 적용한 것입니다.

- **다음과 같은 경우에 사용** 하나의 작업에 여러 전문 에이전트가 관여하거나 중간에 승인 단계가 필요한 경우.
- <strong>장단점</strong>: 구성 요소가 늘어나며 오케스트레이션 수준의 관측 가능성이 필요합니다.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## Microsoft Foundry에서의 에이전트 수명 주기

에이전트 배포는 일회성 `push`작업이 아닙니다. 소프트웨어 릴리스 주기와 매우 비슷한 반복 과정입니다. 실제로 소프트웨어 릴리스 주기와 같은 것이기 때문입니다.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

10강에서 이어지는 핵심 개념은 [10강](../10-ai-agents-production/README.md): **오프라인 평가가 사후 고려 사항이 아니라 게이트라는 점입니다..** 새 에이전트 버전은 평가 기준을 통과하지 못하면 출시되지 않습니다. 이후 온라인 관측을 통해 실제 오류를 오프라인 테스트 세트에 반영합니다. 이것이 전체 반복 과정입니다.

## 확장 전략

에이전트 확장은 무상태 웹 API의 확장과 다릅니다. 각 요청이 비용이 많이 드는 모델 및 도구 호출을 여러 번 유발할 수 있기 때문입니다. 네 가지 기법이 대부분의 부하를 감당합니다.

**무상태 요청 처리.** 프로세스 메모리에 사용자별 상태를 저장하지 마세요. 대화 스레드를 Foundry 스레드 저장소나 메모리 서비스에 영속화하면 어떤 인스턴스든 어떤 요청이든 처리할 수 있습니다. 이것이 수평 확장을 가능하게 합니다. 인스턴스를 추가해도 고정 세션이 필요 없습니다.

**모델 라우팅.** 모든 요청에 가장 뛰어나고 (가장 비싼) 모델이 필요한 것은 아닙니다. 의도 분류나 짧은 사실 답변 같은 간단한 요청은 작고 빠른 모델로 라우팅하고, 진정한 추론이 필요한 경우에만 대형 모델을 사용하세요. Foundry의 **Model Router** 를 이용하거나, 간단한 분류기를 직접 구현할 수 있습니다. 실습에서 직접 구현하는 방식을 만들어 봅니다.

**응답 캐싱.** 고객 지원 문의 중 상당수는 거의 중복됩니다. (“비밀번호는 어떻게 재설정하나요?”). 자주 묻는 질문의 답변을 캐시해 모델을 전혀 호출하지 않고 제공하세요. 캐시 적중률이 그리 높지 않더라도 비용과 지연 시간을 의미 있게 줄일 수 있습니다.

**동시성 및 백프레셔.** 모델 공급자에는 속도 제한이 있습니다. 동시 요청 수를 제한하고, 지수 백오프 방식으로 재시도하며, 우아하게 실패 처리하세요. (대기열에 넣고 “처리 중입니다”라고 응답하는 편이 500 오류보다 낫습니다.).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## 프로덕션에서의 관측 가능성

볼 수 없는 것은 운영할 수 없습니다. 10강에서 다룬 것처럼 Microsoft Agent Framework는 기본적으로 **OpenTelemetry** 추적을 내보냅니다. 모든 모델 호출, 도구 호출 및 오케스트레이션 단계가 스팬이 됩니다. 프로덕션에서는 이러한 스팬을 Microsoft Foundry로 내보내거나 (OTel 호환 백엔드로 내보내) 다음 작업을 할 수 있습니다.

- 모든 모델 및 도구 호출을 거쳐 고객 불만 하나를 처음부터 끝까지 추적합니다.
- 시간 경과에 따른 p50/p95 지연 시간 및 요청당 비용을 확인합니다.
- 사용자나 (재무팀이) 알아차리기 전에 오류율 급증과 비용 이상을 감지하도록 경고를 설정합니다.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

다음과 같은 속성 `customer.tier` 및 `routed.model` 을 사용하면 수많은 추적 정보에서 답을 찾을 수 있는 질문을 만들 수 있습니다. (“엔터프라이즈 고객이 소형 모델로 너무 자주 라우팅되고 있나요?”).

## 비용 최적화

프로덕션 에이전트의 비용은 대부분 토큰에서 발생합니다. 효과가 큰 순서대로 세 가지 방법을 소개합니다.

1. **적절한 모델 크기 선택.** 평가 게이트를 통과하는 소형 모델은 거의 항상 같은 게이트를 통과하는 대형 모델보다 저렴합니다. 평가를 사용해 <em>입증하세요</em> 주의를 기울인다는 이유로 가장 큰 모델을 기본 선택하기보다, 소형 모델로도 충분한지 입증하세요.
2. **복잡도에 따라 라우팅.** 앞서 설명한 것처럼, 대형 모델의 추론이 필요한 요청에만 대형 모델 가격을 지불합니다.
3. **적극적으로 캐싱.** 가장 저렴한 모델 호출은 애초에 호출하지 않는 것입니다.

평가 게이트와 비용 관리는 같은 원칙을 서로 다른 관점에서 본 것입니다. 평가는 *품질의 하한선*, 을 알려 주고, 라우팅과 캐싱은 가능한 한 그 하한선의 <em>비용</em> 에 가깝게 유지해 줍니다.

## 엔터프라이즈 배포 고려 사항

**거버넌스.** 호스팅 에이전트는 Foundry의 RBAC, 콘텐츠 안전 및 감사 로깅을 상속합니다. 각 에이전트에 필요한 최소 권한만 가진 관리 ID를 부여하세요. 지식 기반에는 읽기 전용으로 접근하고, 티켓 API에는 범위를 제한해 접근하며, 그 이상은 허용하지 마세요.

**사람 개입.** 환불 지급, 계정 삭제, 법무팀으로 에스컬레이션 등 일부 작업은 완전히 자동화하기에는 영향이 너무 큽니다. Microsoft Agent Framework는 **승인 필요** 도구를 지원합니다. 에이전트가 작업을 제안하면 실행이 일시 중지되고, 사람이 승인하거나 거부한 뒤 워크플로가 재개됩니다. 이 기본 기능은 [6강](../06-building-trustworthy-agents/README.md)에서 살펴봤으며, 여기서는 이를 배포합니다.

**프로덕션에서 MCP 사용.** [MCP](../11-agentic-protocols/README.md) 를 사용하면 표준 인터페이스를 통해 외부 도구를 에이전트가 사용할 수 있습니다. 프로덕션에서는 모든 MCP 서버를 신뢰할 수 없는 경계로 취급하세요. 서버 버전을 고정하고, 범위가 제한된 ID로 실행하며, 출력을 검증하고, 비밀 정보를 노출하지 마세요. MCP 서버는 종속성이므로 패치, 감사 및 속도 제한이 필요합니다.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

앞의 세 다이어그램, 즉 개발, 배포, 런타임은 수명 주기의 세 단계에 있는 동일한 에이전트를 보여 줍니다. 이어지는 실습에서는 이 에이전트를 구축하는 과정을 안내합니다.

## 실습: 프로덕션에 바로 사용할 수 있는 고객 지원 에이전트

다음을 엽니다. [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 끝까지 따라 해 보세요. 다음을 구성합니다. **Contoso 고객 지원 에이전트** 프로덕션에 필요한 모든 고려 사항을 연결합니다.

1. **도구 호출** — 주문 상태를 조회하고 지원 티켓을 엽니다.
2. **RAG** — 지식 기반에서 정책 관련 질문에 답변합니다. (Azure AI Search를 사용하며, Search 리소스 없이도 노트북을 실행할 수 있도록 메모리 내 대체 기능을 제공합니다.).
3. <strong>메모리</strong> — 대화가 이어지는 동안 고객 정보를 기억합니다.
4. **모델 라우팅** — 복잡도 분류기가 각 요청을 소형 또는 대형 모델로 라우팅합니다.
5. **응답 캐싱** — 반복되는 질문에 캐시된 답변을 제공합니다.
6. **사람의 승인** — 기준 금액을 초과하는 환불은 사람의 승인을 위해 일시 중지됩니다.
7. **평가 파이프라인** — 소규모 오프라인 테스트 세트로 에이전트를 평가하고 릴리스 게이트로 사용합니다.
8. **관측 가능성** — 모든 요청을 OpenTelemetry로 추적합니다.

### 따라 하기

노트북은 각 프로덕션 고려 사항을 독립적으로 실행할 수 있는 섹션으로 구성되어 있습니다. 핵심은 라우팅과 캐싱을 결합한 요청 처리기입니다.

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

릴리스를 보호하는 평가 게이트는 다음과 같습니다.

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

모든 줄을 읽어 보세요. 프레임워크 호출 뒤에 숨겨지는 내용이 없도록 노트북의 기본 구성 요소는 의도적으로 간결하게 유지했습니다.

## 스모크 테스트로 배포된 에이전트 검증하기

위의 평가 게이트는 <em>오프라인으로</em> 에이전트 객체를 대상으로 실행됩니다. 에이전트를 호스팅 에이전트로 배포한 후에는 비용이 더 적게 드는 확인 절차가 하나 더 필요합니다. **배포된 엔드포인트가 실제로 응답하고 있나요??**

배포가 “성공적으로” 완료됐다는 것은 제어 영역이 정의를 수락했다는 사실만 증명할 뿐, 에이전트가 응답한다는 뜻은 아닙니다. 종속성 누락, 잘못된 모델 라우팅 또는 만료된 연결로 인해 배포 상태는 녹색으로 표시되지만 아무것도 반환하지 않을 수 있습니다. 정식 평가를 수행하는 비용을 들이지 않고도 모든 배포에서 몇 초 만에 이를 포착하는 **스모크 테스트** 를 실행하면 됩니다.

이 저장소에는 다음을 기반으로 바로 사용할 수 있는 스모크 테스트 파이프라인이 포함되어 있습니다: [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- <strong>카탈로그</strong> — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) 에는 Contoso 지원 에이전트를 위한 프롬프트와 어설션이 포함되어 있습니다 (정책에 근거한 답변, 주문 조회, 주제 유지, 그리고 여러 차례 대화에 걸친 스레드 연속성). 다른 레슨의 에이전트를 위한 카탈로그도 함께 있습니다. 자세한 내용은 [`tests/README.md`](../tests/README.md).
- <strong>워크플로</strong> — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) 는 Azure OIDC로 로그인하고 각 프롬프트를 에이전트의 Responses 엔드포인트에 POST하며, 어설션이 하나라도 충족되지 않으면 작업을 실패 처리합니다.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

에이전트가 배포된 후 **Actions** 탭에서 실행하고 Foundry 프로젝트 엔드포인트와 에이전트 이름을 입력하세요. 페더레이션된 ID는 에이전트를 수정하지 않고 엔드포인트를 호출합니다. 에이전트에 **Foundry Agent Consumer** 를 부여하거나, 여러 에이전트를 테스트하려면 프로젝트에 부여하세요. 각 계층을 피라미드로 생각해 보세요. 스모크 테스트는 (도달 가능하고 응답하는가?) 를 모든 배포에서 실행하고, 오프라인 평가는 (출시해도 충분히 좋은가?) 를 승격 전에 실행하며, 온라인 평가는 (실제 환경에서 어떻게 작동하는가?) 를 지속적으로 확인합니다.

## 이해도 확인

과제를 시작하기 전에 이해한 내용을 확인하세요.

**1. 프로덕션 에이전트에서 “모델”이 차지하는 비중은 대략 어느 정도이며, 나머지는 무엇인가요?**

<details>
<summary>답변</summary>

모델은 시스템에서 작은 부분에 불과하며, 흔히 약 20% 정도라고 합니다. 나머지는 운영을 위한 뼈대입니다. 호스팅과 버전 관리, ID 및 RBAC, 외부화된 상태, 오류 처리, 비용 추적, 평가, 그리고 사람 개입 제어가 여기에 해당합니다. 프로덕션으로 전환하는 일은 대부분 추론 루프를 <em>둘러싼</em> 모든 요소를 구축하는 것입니다.
</details>

**2. 클라이언트 호스팅 에이전트 대신 Hosted Agent를 선택해야 하는 경우는 언제인가요?**

<details>
<summary>답변</summary>

자체 프레임워크와 추론 루프는 유지하면서 Foundry가 컨테이너 호스팅, 엔드포인트, 확장, ID 및 관찰 가능성을 관리하기를 원한다면 Hosted Agent를 선택하세요. 코드는 물론 종속성도 직접 관리해야 합니다. 코드가 자체 애플리케이션 프로세스 안에 있어야 한다면 클라이언트 호스팅을, 오케스트레이션까지 Foundry가 맡기를 원한다면 프롬프트 에이전트를 선택하세요.
</details>

**3. 확장 가능한 에이전트는 왜 자체 프로세스 메모리에서 상태를 유지하지 않아야 하나요?**

<details>
<summary>답변</summary>

어떤 인스턴스든 어떤 요청이든 처리할 수 있어야 고정 세션 없이 수평 확장이 가능하기 때문입니다. 사용자별 대화 상태는 스레드 저장소나 메모리 서비스에 외부화합니다. 상태가 프로세스 메모리에 있다면 재시작 시 상태를 잃고 부하를 자유롭게 분산할 수 없습니다.
</details>

**4. 모델 라우팅은 어떤 문제를 해결하며, 평가와는 어떤 관련이 있나요?**

<details>
<summary>답변</summary>

라우팅은 간단한 요청을 작고 저렴하며 빠른 모델로 보내고, 실제 추론이 필요한 경우에만 대형 모델을 사용하여 지연 시간과 비용을 모두 제어합니다. 평가와 관련이 있는 이유는 평가를 통해서야 *입증할 수 있기* 때문입니다. 즉, 특정 요청 유형에 작은 모델이 충분히 우수한지 확인할 수 있습니다. 평가 없이 라우팅하는 것은 추측에 불과합니다.
</details>

**5. “평가 게이트”란 무엇이며, 수명 주기의 어느 단계에 위치하나요?**

<details>
<summary>답변</summary>

평가 게이트는 새 에이전트 버전에 오프라인 테스트 세트를 실행하고 통과율이 기준을 넘지 못하면 배포를 차단합니다. 수명 주기에서 “버전 관리”와 “배포” 사이에 위치하며, 출시 후에 확인하는 대신 품질을 출시의 전제 조건으로 삼습니다.
</details>

**6. 프로덕션에서 MCP 서버를 신뢰할 수 없는 경계로 취급해야 하는 이유는 무엇인가요?**

<details>
<summary>답변</summary>

에이전트가 호출하는 외부 종속성이기 때문입니다. 버전을 고정하고, 범위가 제한된 ID로 실행하며, 출력을 검증하고, 요청 속도를 제한해야 합니다. 또한 타사 종속성에 적용하는 것과 같은 원칙으로 비밀 정보를 절대 노출하지 않아야 합니다. MCP 서버의 출력은 에이전트의 추론에 반영되므로 검증 없이 신뢰하는 것은 보안 위험입니다.
</details>

**7. 프로덕션 에이전트 비용에 가장 큰 영향을 주는 단일 변경 사항은 보통 무엇이며, 그 이유는 무엇인가요?**

<details>
<summary>답변</summary>

모델의 적정 규모를 선택하는 것, 즉 평가 게이트를 통과하는 가장 작은 모델을 사용하는 것입니다. 비용은 토큰 수가 좌우하므로 품질 기준을 충족하는 작은 모델은 거의 항상 큰 모델보다 저렴합니다. 캐싱과 라우팅으로 비용을 더 줄일 수 있지만, 적절한 기본 모델을 선택하는 것이 가장 큰 일차적 효과를 냅니다.
</details>

**8. 다음과 같은 스팬 속성은 `customer.tier` 및 `routed.model` 관찰 가능성에서 어떤 역할을 하나요?**

<details>
<summary>답변</summary>

원시 트레이스를 비즈니스 관련 질문에 답할 수 있는 데이터로 바꿔 줍니다. 속성이 없으면 스팬만 가득한 화면을 보게 되지만, 속성이 있으면 “엔터프라이즈 고객이 작은 모델로 너무 자주 라우팅되고 있는가?” 또는 “가장 느린 요청을 처리하는 모델은 무엇인가?”라고 물을 수 있습니다. 속성은 운영에 중요한 차원을 기준으로 원격 측정 데이터를 분류하는 방법입니다.
</details>

## 과제

실습에서 만든 고객 지원 에이전트를 가져와 다음 특정 시나리오에 맞게 강화하세요: **SaaS 회사의 구독 결제 지원 에이전트.**

제출물에는 다음이 포함되어야 합니다:

1. **도구를 교체하여** 결제 관련 도구를 사용하세요: `get_subscription_status`, `get_invoice`및 `issue_credit` (크레딧이 다음 금액을 초과하면 $50달러, 사람의 승인을 받도록 하세요).
2. **RAG 문서 3개를 추가하여** 회사의 환불 정책, 결제 주기, 취소 정책을 다루세요.
3. **평가 세트를 확장하여** 최소 8개의 사례를 포함하고, 그중 최소 2개는 <em>반드시</em> 사람의 승인 경로를 트리거하도록 한 다음, 평가 게이트가 올바르게 통과 또는 실패하는지 확인하세요.
4. **비용 보고서를 하나 추가하여**: 에이전트에 여러 쿼리 10개를 실행한 뒤 작은 모델로 처리된 쿼리 수, 큰 모델로 처리된 쿼리 수, 캐시에서 제공된 쿼리 수를 출력하세요.

짧은 단락을 작성하여 (Markdown 셀에) 선택한 모델 라우팅 규칙과 실제 트래픽으로 이를 검증할 방법을 설명하세요. 정답은 하나가 아닙니다. 프로덕션 관련 고려 사항을 일관성 있게 연결했는지를 평가합니다.

## 요약

이 레슨에서는 Microsoft Foundry를 사용해 에이전트를 프로토타입에서 프로덕션으로 전환했습니다:

- 프로덕션으로의 전환은 대부분 모델을 둘러싼 **운영 뼈대** 를 마련하는 일입니다. 호스팅, ID, 상태, 오류 처리, 비용, 품질, 신뢰가 여기에 포함됩니다.
- 세 가지 **배포 패턴** 인 클라이언트 호스팅, Hosted Agents, Agent Workflows와 각각의 적합한 사용 시점을 배웠습니다.
- 다음과 같은 **에이전트 수명 주기**, 를 살펴보고, 오프라인 **평가가 출시 게이트 역할을 하며** 온라인 관찰 가능성이 오류를 테스트 세트에 반영하는 방식을 확인했습니다.
- 다음과 같은 **확장 전략** — 상태 비저장 설계, 모델 라우팅, 캐싱, 제한된 동시성 —을 적용하고 이를 **비용 최적화**.
- 와 연결했습니다. **엔터프라이즈 제어 기능**: 인 RBAC, 사람 개입 승인, 프로덕션에 안전한 MCP 통합을 구성했습니다.
- 다음과 같은 **프로덕션 환경에 바로 사용할 수 있는 고객 지원 에이전트** 를 구축하여 이러한 고려 사항을 모두 실행 가능한 코드로 연결했습니다.

다음 레슨에서는 반대 방향의 여정을 다룹니다. 에이전트를 클라우드에서 확장하는 대신, 에이전트를 <em>축소해</em> 단일 개발자 컴퓨터에서 완전히 로컬로 실행합니다.

## 추가 자료

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 설명서</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 개요</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft Foundry의 Model Router</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## 출시할 준비가 되셨나요?

프로덕션 에이전트를 둘러싼 운영 뼈대, 즉 배포 패턴, 평가 게이트, 관찰 가능성, 비용 제어, 엔터프라이즈 보호 기능을 살펴보았습니다. 17강과 18강에서는 이 과정의 다음 주제로 로컬 에이전트와 에이전트 보안을 다룹니다. 이러한 방법을 하나의 에이전트에 적용해 처음부터 끝까지 프로덕션으로 전환하는 별도의 여정을 원한다면 다음 자료를 살펴보세요:

**[AI 에이전트 구축: 제로에서 프로덕션까지](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** 하나의 예제를 사용해 순서대로 진행하도록 설계되었습니다. 예제는 다음과 같은 **개발자 온보딩 에이전트**. 이며, 이 에이전트를 전체 수명 주기에 걸쳐 다룹니다:

- <strong>설계</strong>, 후 **Microsoft Agent Framework로** 빌드합니다.
- <strong>평가</strong> 는 이 레슨에서 사용한 것과 동일한 출시 게이트 개념으로 Microsoft Foundry에서 수행합니다.
- <strong>배포</strong> 하여 호스팅 에이전트로 만들고 거버넌스, 메모리, MCP를 통한 도구 모음, A2A 등 프로덕션에 필요한 준비를 갖춥니다.

이 과정은 에이전트 하나의 전체 수명 주기를 통해 여기서 다룬 프로덕션 관련 고려 사항을 연결합니다.

## 이전 레슨

[컴퓨터 사용 에이전트 구축 (CUA)](../15-browser-use/README.md)

## 다음 레슨

[로컬 AI 에이전트 만들기](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->