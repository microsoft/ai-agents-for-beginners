# Microsoft Foundry를 사용한 확장 가능한 에이전트 배포

![확장 가능한 에이전트 배포](../../../translated_images/ko/lesson-16-thumbnail.d78cace536bc5d50.webp)

지금까지 이 과정에서는 노트북에서 실행되는 에이전트를 만들었으며, 구동 방식은 `az login` 와 몇 개의 환경 변수입니다. 학습에는 바로 이것이 올바른 방법입니다. 하지만 새벽 3시에 수천 명의 고객이 의존하는 에이전트를 운영하기에는 적합하지 않습니다.

이 강의에서는 “내 컴퓨터에서는 잘 작동해”와 “프로덕션 환경에서 안정적이고 경제적으로 작동해” 사이의 간극을 다룹니다. 이 간극을 **Microsoft Foundry** 와 **Microsoft Foundry Agent Service**, 를 사용해 도구, 검색 증강, 메모리, 평가, 모니터링 기능을 갖춘 실제 고객 지원 에이전트를 구축함으로써 좁혀 보겠습니다.

## 소개

이 강의에서는 다음 내용을 다룹니다.

- 차이점: **프로토타입 에이전트** 와 **배포된 에이전트**, 의 차이와, 전환 과정에서 주로 달라지는 것이 모델 <em>주변의</em> 모든 것인 이유.
- **에이전트 배포 패턴** 클라이언트 호스팅, 서비스 호스팅 (호스팅 에이전트)및 워크플로 오케스트레이션.
- Microsoft Foundry의 **에이전트 수명 주기** — 생성, 버전 관리, 배포, 평가, 관찰, 폐기.
- **확장 전략**: 모델 라우팅, 캐싱, 동시성, 무상태 설계.
- **관찰 가능성** OpenTelemetry 및 Foundry 추적을 사용한 관찰 가능성.
- **비용 최적화** 모델 선택, 라우팅, 평가 게이트를 통한 비용 최적화.
- **엔터프라이즈 고려 사항**: 거버넌스, 사람의 승인, 프로덕션 환경에서 MCP 서버를 안전하게 실행하는 방법.

## 학습 목표

이 강의를 마치면 다음을 수행할 수 있습니다.

- 주어진 에이전트 워크로드에 적합한 배포 패턴을 선택합니다.
- 에이전트를 Microsoft Foundry Agent Service에 배포하여 버전 관리, 거버넌스, 관찰 가능성을 확보합니다.
- 에이전트에 추적 기능을 계측하고, 모든 릴리스 전에 실행되는 평가 파이프라인을 연결합니다.
- 모델 라우팅과 캐싱을 적용해 대규모 환경에서도 지연 시간과 비용을 관리합니다.
- 위험도가 높은 작업에 사람의 승인 단계를 추가하고 MCP 서버를 프로덕션에 안전한 방식으로 통합합니다.

## 사전 요구 사항

이 강의에서는 앞선 강의들을 완료했으며 다음 내용에 익숙하다고 가정합니다.

- 다음을 사용한 에이전트 구축: [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14강).
- [도구 사용](../04-tool-use/README.md) (4강) 및 [에이전트형 RAG](../05-agentic-rag/README.md) (5강).
- [에이전트 메모리](../13-agent-memory/README.md) (13강) 및 [에이전트형 프로토콜 / MCP](../11-agentic-protocols/README.md) (11강).
- [관찰 가능성 및 평가](../10-ai-agents-production/README.md) (10강) — 이 강의는 해당 내용을 직접 바탕으로 합니다.

또한 다음이 필요합니다.

- 다음이 있는 **Azure 구독** 및 **Microsoft Foundry 프로젝트** — 배포된 채팅 모델이 하나 이상 있어야 합니다.
- 프로젝트 디렉터리에 로그인된 **Azure CLI** 와 프로젝트에 대한 **Foundry 사용자** 역할이 필요합니다. 다음을 참조하세요. [과정 설정 및 로그인 확인](../00-course-setup/README.md#verify-your-setup).
- Python 3.12 이상 및 리포지토리에 포함된 패키지 [`requirements.txt`](../../../requirements.txt).

노트북 전체를 실행하는 데는 배포 하나와 메모리 내 정책 데이터만 있으면 됩니다. 라우팅 계층을 두 개 사용해 보려면 다음을 설정하세요. `AZURE_AI_SMALL_MODEL` 및 `AZURE_AI_LARGE_MODEL` 를 동일 프로젝트의 실제 배포 이름으로 지정합니다. 예를 들면 `gpt-6-luna` 은 소형 계층용, `gpt-5-mini` 은 대형 계층용으로 설정할 수 있습니다. 선택하기 전에 [Foundry 모델 지원 종료 일정을](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 확인하세요. 선택 사항인 Azure AI Search를 사용하려면 다음과 `AZURE_SEARCH_SERVICE_ENDPOINT` 읽기 전용 쿼리 키를 `AZURE_SEARCH_API_KEY`에 제공하세요. 기존 인덱스 (`contoso-policies`또는 `AZURE_SEARCH_INDEX_NAME`) 에는 검색 가능한 정책 텍스트가 포함되어 있어야 하며, 이를 검색 가능한 `content` 필드에 반환해야 합니다. 노트북은 인덱스를 쿼리할 뿐, 인덱스를 생성하거나 채우지는 않습니다.

## 프로토타입에서 프로덕션으로: 실제로 달라지는 점

프로토타입 에이전트와 프로덕션 에이전트는 추론, 도구 호출, 응답이라는 동일한 핵심 루프를 공유합니다. 달라지는 것은 그 루프를 둘러싼 모든 것입니다. 프로덕션 에이전트에서 모델은 아마 20%에 불과하고 나머지 80%는 운영을 위한 골격입니다.

| 고려 사항 | 프로토타입 | 프로덕션 |
| --- | --- | --- |
| <strong>호스팅</strong> | 노트북에서 실행 | 버전 관리 및 단계적 배포가 가능한 호스팅 서비스로 실행 |
| **ID** | 사용자 `az login` 토큰 | 범위가 지정된 RBAC를 사용하는 관리 ID |
| <strong>상태</strong> | 메모리에 저장되어 재시작 시 손실 | 외부화 (스레드 저장소, 메모리 서비스) |
| <strong>오류</strong> | 스택 추적을 직접 확인 | 재시도, 대체 처리, 배달 못 한 메시지 처리, 경고 |
| <strong>비용</strong> | “몇 센트 정도야” | 요청별 추적, 라우팅, 캐싱, 예산 관리 |
| <strong>품질</strong> | 출력을 직접 확인 | 모든 릴리스 전에 자동 평가 |
| <strong>신뢰</strong> | 모든 작업을 직접 승인 | 정책 및 위험 작업에 대한 사람 개입 |

이 표를 기억해 두세요. 아래 각 절은 이 표의 행 중 하나에 해당합니다.

## 에이전트 배포 패턴

흔히 조합해서 사용하는 세 가지 패턴이 있습니다.

프로덕션 런타임을 선택하기 전에 다음을 비교하세요. [2강의 Microsoft 에이전트 유형 한눈에 보기](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)미리 보기 (미리 보기) 를 선택하세요. 모델, 지침, 도구만으로 충분하다면 Foundry 프롬프트 에이전트를, 자체 프레임워크, 상태, 미들웨어 또는 다중 에이전트 오케스트레이션이 필요하다면 호스팅 에이전트를 선택하세요. Microsoft Copilot 하네스를 사용하는 프롬프트 에이전트는

### 1. 클라이언트 호스팅 에이전트

에이전트 객체는 <em>사용자의</em> 애플리케이션 프로세스 안에 있습니다. 코드가 모델 공급자를 직접 호출하고 추론 루프는 서비스에서 실행됩니다. 이전 강의에서 모두 이 방식을 사용했습니다.

- **다음과 같은 경우 사용** 루프를 완전히 제어해야 하거나, 사용자 지정 미들웨어가 필요하거나, 기존 백엔드에 에이전트를 포함하는 경우.
- <strong>장단점</strong>: 확장, 상태, 복원력을 직접 책임져야 합니다.

### 2. 호스팅 에이전트 (Foundry Agent Service)

자체 에이전트 코드와 프레임워크를 컨테이너로 패키징합니다. 코드가 추론 루프와 오케스트레이션을 담당하고, Foundry는 컨테이너를 실행하며 엔드포인트, ID, 확장, 관찰 가능성을 제공합니다. Foundry가 오케스트레이션까지 담당하는 프롬프트 에이전트와는 다릅니다.

- **다음과 같은 경우 사용** 자체 프레임워크, 상태, 미들웨어 또는 다중 에이전트 오케스트레이션이 필요하고 호스팅은 Foundry가 관리하는 경우.
- <strong>장단점</strong>: Foundry가 호스팅을 관리하더라도 에이전트 로직과 종속성은 계속 직접 유지 관리해야 합니다.

### 3. 에이전트 워크플로

여러 에이전트 (와 도구) 를 명시적 제어 흐름을 갖춘 그래프로 구성합니다. 여기에는 순차 단계, 분기, 사람의 승인 노드, 일시 중지 및 재개가 가능한 영속 체크포인트가 포함됩니다. 이는 Microsoft Agent Framework의 <strong>워크플로</strong> 기능을 대규모 배포에 적용한 것입니다.

- **다음과 같은 경우 사용** 하나의 작업이 여러 전문 에이전트에 걸쳐 있거나 중간에 승인 단계가 필요한 경우.
- <strong>장단점</strong>: 구성 요소가 더 많으며 오케스트레이션 수준의 관찰 가능성이 필요합니다.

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

## Microsoft Foundry의 에이전트 수명 주기

에이전트 배포는 일회성 `push`이 아닙니다. 소프트웨어 릴리스 주기와 매우 비슷한 반복 과정이며, 실제로도 그렇습니다.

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

10강에서 이어지는 핵심 아이디어는 [10강](../10-ai-agents-production/README.md): **오프라인 평가가 사후 고려 사항이 아니라 게이트라는 것입니다..** 평가 임계값을 통과하지 못한 새 에이전트 버전은 배포되지 않습니다. 온라인 관찰을 통해 실제 실패 사례를 오프라인 테스트 세트에 반영합니다. 이것이 전체 반복 과정입니다.

## 확장 전략

에이전트 확장은 무상태 웹 API의 확장과 다릅니다. 각 요청이 비용이 많이 드는 모델 및 도구 호출을 여러 번 발생시킬 수 있기 때문입니다. 네 가지 기법으로 대부분의 부하를 처리할 수 있습니다.

**무상태 요청 처리.** 프로세스 메모리에 사용자별 상태를 저장하지 마세요. 대화 스레드를 Foundry 스레드 저장소나 메모리 서비스에 저장하면 어떤 인스턴스든 어떤 요청이든 처리할 수 있습니다. 인스턴스를 추가하고 고정 세션을 사용하지 않는 수평 확장이 가능해집니다.

**모델 라우팅.** 모든 요청에 가장 강력하고 (가장 비싼) 모델이 필요한 것은 아닙니다. 의도 분류나 짧은 사실 확인 답변처럼 간단한 요청은 작고 빠른 모델로 라우팅하고, 실제 추론이 필요한 경우에만 대형 모델을 사용하세요. Foundry의 **Model Router** 를 사용하거나 간단한 분류기를 직접 구현할 수 있습니다. 실습에서는 직접 구현하는 버전을 만들어 봅니다.

**응답 캐싱.** 많은 지원 문의는 거의 중복됩니다. (“비밀번호를 어떻게 재설정하나요?”)와 같은 자주 묻는 질문의 답변을 캐시하면 모델을 전혀 호출하지 않고 응답할 수 있습니다. 캐시 적중률이 조금만 높아도 비용과 지연 시간이 크게 줄어듭니다.

**동시성 및 백프레셔.** 모델 공급자에는 요청 속도 제한이 있습니다. 동시성을 제한하고 지수 백오프를 적용한 재시도를 사용하며, 정상적으로 실패하도록 처리하세요. (대기 중이라는 응답을 보내는 편이 500 오류를 반환하는 것보다 낫습니다.).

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

## 프로덕션 환경의 관찰 가능성

볼 수 없는 것은 운영할 수 없습니다. 10강에서 다룬 것처럼 Microsoft Agent Framework는 네이티브하게 **OpenTelemetry** 추적을 내보냅니다. 모든 모델 호출, 도구 호출, 오케스트레이션 단계가 스팬이 됩니다. 프로덕션에서는 이 스팬을 Microsoft Foundry (또는 OTel 호환 백엔드) 로 내보내 다음을 수행할 수 있습니다.

- 모든 모델 및 도구 호출에 걸쳐 고객의 불만 사항 하나를 처음부터 끝까지 추적합니다.
- 시간 경과에 따른 p50/p95 지연 시간과 요청당 비용을 확인합니다.
- 사용자나 (재무팀이) 알아차리기 전에 오류율 급증 및 비용 이상을 경고합니다.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

와 같은 속성을 사용하면 `customer.tier` 및 `routed.model` 추적 로그가 가득한 화면에서 답을 얻을 수 있는 질문을 만들 수 있습니다. (“엔터프라이즈 고객이 소형 모델로 너무 자주 라우팅되고 있나요?”).

## 비용 최적화

프로덕션 에이전트의 비용은 대부분 토큰에서 발생합니다. 효과가 큰 순서대로 세 가지 조정 수단이 있습니다.

1. **모델을 적정 규모로 선택.** 평가 게이트를 통과하는 소형 모델은 대형 모델도 통과하는 경우보다 거의 항상 비용이 저렴합니다. 평가를 사용해 소형 모델이 충분히 우수함을 *입증한 뒤* 주의를 이유로 무조건 가장 큰 모델을 선택하지 마세요.
2. **복잡도에 따라 라우팅.** 앞서 설명한 대로, 대형 모델의 추론이 필요한 요청에만 대형 모델 요금을 지불합니다.
3. **적극적으로 캐싱.** 가장 저렴한 모델 호출은 애초에 하지 않는 호출입니다.

평가 게이트와 비용 관리는 같은 원칙을 두 가지 관점에서 본 것입니다. 평가는 *품질 하한선*, 을 알려 주고, 라우팅과 캐싱은 가능한 한 그 하한선에 가까운 <em>비용을</em> 유지해 줍니다.

## 엔터프라이즈 배포 고려 사항

**거버넌스.** 호스팅 에이전트는 Foundry의 RBAC, 콘텐츠 안전 기능, 감사 로깅을 상속합니다. 각 에이전트에 필요한 최소 권한만 부여하는 관리 ID를 할당하세요. 지식 베이스에는 읽기 전용으로 접근하고, 티켓 API에는 범위를 제한해 접근하도록 하며, 그 외에는 아무 권한도 부여하지 마세요.

**사람 개입.** 환불 처리, 계정 삭제, 법무팀으로 에스컬레이션처럼 결과가 중대한 작업은 완전히 자동화하기에 부적절합니다. Microsoft Agent Framework는 **승인 필수** 도구를 지원합니다. 에이전트가 작업을 제안하면 실행이 일시 중지되고, 사람이 승인하거나 거부한 뒤 워크플로가 재개됩니다. 6강에서 기본 요소를 살펴봤고, [6강](../06-building-trustworthy-agents/README.md)여기서는 이를 배포합니다.

**프로덕션 환경의 MCP.** [MCP](../11-agentic-protocols/README.md) 를 사용하면 표준 인터페이스를 통해 에이전트가 외부 도구를 사용할 수 있습니다. 프로덕션에서는 모든 MCP 서버를 신뢰할 수 없는 경계로 취급하세요. 서버 버전을 고정하고, 범위가 지정된 ID로 실행하고, 출력을 검증하며, 비밀 정보를 절대 노출하지 마세요. MCP 서버는 종속성이므로 패치와 감사를 수행하고 요청 속도를 제한해야 합니다.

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

개발, 배포, 런타임을 나타내는 세 가지 다이어그램은 수명 주기의 서로 다른 세 단계에 있는 동일한 에이전트입니다. 이어지는 실습에서 에이전트 구축 과정을 안내합니다.

## 실습: 프로덕션에 바로 사용할 수 있는 고객 지원 에이전트

노트북을 [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 열고 처음부터 끝까지 따라 해 보세요. 다음 기능이 모두 연결된 **Contoso 고객 지원 에이전트** 를 구성합니다.

1. **도구 호출** — 주문 상태 조회 및 지원 티켓 생성.
2. **RAG** — 지식 베이스에서 정책 관련 질문에 답변 (Azure AI Search를 사용하며, 노트북이 Search 리소스 없이 실행되도록 메모리 내 대체 기능 제공).
3. <strong>메모리</strong> — 대화의 여러 차례에 걸쳐 고객을 기억.
4. **모델 라우팅** — 복잡도 분류기가 각 요청을 소형 또는 대형 모델로 라우팅.
5. **응답 캐싱** — 반복되는 질문에 캐시된 응답 제공.
6. **사람의 승인** — 모든 환불은 결정을 기다리며 일시 중지되고, 임계값을 초과하는 환불은 담당자의 최종 승인을 받습니다.
7. **평가 파이프라인** — 소규모 오프라인 테스트 세트로 에이전트를 평가하고 릴리스 게이트 역할을 합니다.
8. **관찰 가능성** — 모든 요청에 OpenTelemetry 추적 적용.

### 안내

노트북은 각 프로덕션 고려 사항이 독립적으로 실행 가능한 섹션이 되도록 구성되어 있습니다. 핵심은 라우팅과 캐싱을 결합한 요청 처리기입니다.

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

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

모든 줄을 살펴보세요. 노트북에서는 어떤 부분도 프레임워크 호출 뒤에 숨지 않도록 기본 구성 요소를 의도적으로 간결하게 유지합니다.

## 배포된 에이전트 스모크 테스트로 검증하기

위의 평가 게이트는 <em>오프라인에서</em> 에이전트 객체를 대상으로 실행됩니다. 에이전트를 Hosted Agent로 배포한 뒤에는 비용이 더 적게 드는 확인 절차를 하나 더 수행해야 합니다. **배포된 엔드포인트가 실제로 응답하는지?**

배포가 “성공적으로” 완료되었다는 것은 컨트롤 플레인이 정의를 수락했다는 뜻일 뿐, 에이전트가 응답한다는 뜻은 아닙니다. 누락된 종속성, 잘못된 모델 라우팅 또는 만료된 연결로 인해 배포 상태는 정상으로 표시되지만 아무것도 반환하지 않을 수 있습니다. **스모크 테스트** 를 사용하면 전체 평가에 드는 비용 없이 모든 배포에서 몇 초 만에 이를 확인할 수 있습니다.

이 저장소에는 다음을 기반으로 바로 사용할 수 있는 스모크 테스트 파이프라인이 포함되어 있습니다. [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action입니다.

- <strong>카탈로그에는</strong> — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) Contoso 지원 에이전트를 위한 프롬프트와 어설션이 들어 있습니다. (정책에 근거한 답변, 주문 조회, 주제 유지, 여러 차례 대화에 걸친 스레드 연속성)입니다. 다른 레슨 에이전트용 카탈로그도 함께 있습니다. 자세한 내용은 [`tests/README.md`](../tests/README.md).
- <strong>워크플로는</strong> — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) Azure OIDC로 로그인한 뒤 각 프롬프트를 에이전트의 Responses 엔드포인트로 POST하고, 어설션이 하나라도 충족되지 않으면 작업을 실패 처리합니다.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

에이전트를 배포한 뒤 **Actions** 탭에서 실행하고 Foundry 프로젝트 엔드포인트와 에이전트 이름을 지정하세요. 페더레이션된 ID는 에이전트를 수정하지 않고 엔드포인트를 호출합니다. 해당 ID에 에이전트의 **Foundry Agent Consumer** 역할을 부여하거나, 여러 에이전트를 테스트하려면 프로젝트에 이 역할을 부여하세요. 각 계층을 피라미드로 생각해 보세요. 스모크 테스트는 (접근 가능하고 응답하는가?) 를 확인하며 모든 배포에서 실행됩니다. 오프라인 평가는 (배포하기에 충분히 좋은가?) 를 확인하며 승격 전에 실행되고, 온라인 평가는 (실제 환경에서 어떻게 작동하는가?) 를 지속적으로 확인합니다.

## 이해도 확인

과제를 시작하기 전에 이해한 내용을 확인해 보세요.

**1. 프로덕션 에이전트에서 “모델”은 대략 어느 정도를 차지하며, 나머지는 무엇일까요?**

<details>
<summary>답변</summary>

모델은 시스템에서 작은 부분을 차지하며, 흔히 약 20%라고 합니다. 나머지는 운영을 위한 골격입니다. 호스팅과 버전 관리, ID 및 RBAC, 외부화된 상태, 오류 처리, 비용 추적, 평가, 그리고 사람의 개입을 포함하는 제어 기능이 여기에 해당합니다. 프로덕션으로 전환하는 일은 대부분 추론 루프 <em>주변의</em> 모든 요소를 구축하는 것입니다.
</details>

**2. 클라이언트 호스팅 에이전트보다 Hosted Agent를 선택해야 하는 경우는 언제인가요?**

<details>
<summary>답변</summary>

자체 프레임워크와 추론 루프는 유지하면서 Foundry가 컨테이너 호스팅, 엔드포인트, 확장, ID 및 관측 가능성을 관리하길 원한다면 Hosted Agent를 선택하세요. 코드와 종속성은 계속 직접 관리해야 합니다. 코드가 자체 애플리케이션 프로세스 안에 있어야 한다면 클라이언트 호스팅을 선택하고, 오케스트레이션까지 Foundry가 담당하길 원한다면 프롬프트 에이전트를 선택하세요.
</details>

**3. 확장 가능한 에이전트는 왜 자체 프로세스 메모리에서 상태를 유지하지 않아야 하나요?**

<details>
<summary>답변</summary>

모든 인스턴스가 모든 요청을 처리할 수 있어야 고정 세션 없이 수평 확장이 가능하기 때문입니다. 사용자별 대화 상태는 스레드 저장소나 메모리 서비스에 외부화합니다. 상태를 프로세스 메모리에 저장하면 재시작 시 상태를 잃고 부하를 자유롭게 분산할 수 없습니다.
</details>

**4. 모델 라우팅은 어떤 문제를 해결하며 평가와는 어떤 관계가 있나요?**

<details>
<summary>답변</summary>

라우팅은 간단한 요청을 작고 저렴하며 빠른 모델로 보내고, 실제 추론이 필요한 경우에만 대형 모델을 사용하도록 하여 지연 시간과 비용을 모두 제어합니다. 평가와 관련이 있는 이유는 평가를 통해 *입증할 수 있기* 때문입니다. 평가 없이 라우팅하는 것은 추측에 불과합니다.
</details>

**5. “평가 게이트”란 무엇이며 수명 주기의 어느 단계에 있나요?**

<details>
<summary>답변</summary>

평가 게이트는 새 에이전트 버전을 오프라인 테스트 세트로 검증하고, 통과율이 기준을 넘지 못하면 배포를 차단합니다. 수명 주기에서 “버전 관리”와 “배포” 사이에 위치하므로, 품질을 배포 후 확인하는 것이 아니라 릴리스의 전제 조건으로 삼습니다.
</details>

**6. 프로덕션에서 MCP 서버를 신뢰할 수 없는 경계로 취급해야 하는 이유는 무엇인가요?**

<details>
<summary>답변</summary>

에이전트가 호출하는 외부 종속성이기 때문입니다. 버전을 고정하고, 범위가 제한된 ID로 실행하며, 출력을 검증하고, 호출 빈도를 제한해야 합니다. 또한 다른 타사 종속성과 마찬가지로 비밀 정보를 노출해서는 안 됩니다. MCP 서버의 출력은 에이전트의 추론에 반영되므로 검증되지 않은 신뢰는 보안 위험입니다.
</details>

**7. 프로덕션 에이전트 비용에 가장 큰 영향을 주는 단일 변경 사항은 보통 무엇이며, 그 이유는 무엇인가요?**

<details>
<summary>답변</summary>

평가 게이트를 통과하는 가장 작은 모델을 사용하는 등 모델 크기를 적절히 선택하는 것입니다. 비용은 토큰이 좌우하며, 품질 기준을 충족하는 더 작은 모델은 거의 항상 더 큰 모델보다 저렴합니다. 캐싱과 라우팅으로 비용을 더 줄일 수 있지만, 적절한 기본 모델을 선택하는 것이 가장 큰 일차적 효과를 냅니다.
</details>

**다음과 같은 span 속성은 `customer.tier` 그리고 `routed.model` 관측 가능성에서 어떤 역할을 하나요?**

<details>
<summary>답변</summary>

원시 트레이스를 답할 수 있는 비즈니스 질문으로 바꿔 줍니다. 속성이 없으면 span이 빼곡한 화면만 보이지만, 속성이 있으면 “엔터프라이즈 고객이 소형 모델로 너무 자주 라우팅되고 있는가?” 또는 “가장 느린 요청을 처리하는 모델은 무엇인가?”와 같은 질문을 할 수 있습니다. 속성을 사용하면 운영에 중요한 차원별로 텔레메트리를 분석할 수 있습니다.
</details>

## 과제

실습에서 만든 고객 지원 에이전트를 다음과 같은 구체적인 시나리오에 맞게 강화하세요. **SaaS 기업의 구독 요금 청구 지원 에이전트.**

제출물에는 다음이 포함되어야 합니다.

1. **도구를 교체하여** 요금 청구와 관련된 도구를 사용하세요. `get_subscription_status`, `get_invoice`그리고 `issue_credit` (크레딧이 $50을 초과하면 사람의 승인이 필요합니다).
2. **RAG 문서 3개를 추가하세요.** 회사 환불 정책, 청구 주기 및 구독 취소 정책을 다루어야 합니다.
3. **평가 세트를 확장하여** 최소 8개의 사례를 포함하고, 그중 최소 2개는 *사람의 승인을* 요청하도록 설정한 다음 평가 게이트가 올바르게 통과 또는 실패하는지 확인하세요.
4. **비용 보고서 하나를 추가하세요.**: 에이전트에 혼합 쿼리 10개를 실행한 뒤 소형 모델로 처리한 쿼리 수, 대형 모델로 처리한 쿼리 수, 캐시에서 제공한 쿼리 수를 출력하세요.

짧은 단락을 작성하여 (Markdown 셀에) 선택한 모델 라우팅 규칙과 실제 트래픽으로 이를 검증할 방법을 설명하세요. 정답은 하나로 정해져 있지 않습니다. 프로덕션 관련 요소를 일관성 있게 연결했는지를 평가합니다.

## 요약

이 레슨에서는 Microsoft Foundry를 사용해 에이전트를 프로토타입에서 프로덕션으로 발전시켰습니다.

- 프로덕션으로 전환하는 일은 대부분 모델을 둘러싼 **운영 골격** —호스팅, ID, 상태, 오류 처리, 비용, 품질 및 신뢰—을 마련하는 것입니다.
- 세 가지 **배포 패턴** 인 클라이언트 호스팅, Hosted Agents, Agent Workflows를 배우고 각각이 적합한 상황도 살펴봤습니다.
- 살펴본 **에이전트 수명 주기에서는**, 오프라인 **평가가 릴리스 게이트 역할을 하고** 온라인 관측 가능성이 실패 사례를 테스트 세트에 다시 반영합니다.
- 다음과 같은 **확장 전략** —상태 비저장 설계, 모델 라우팅, 캐싱 및 제한된 동시성—을 적용하고 이를 **비용 최적화**.
- 와 연결했습니다. **엔터프라이즈 제어 기능**: 으로 RBAC, 사람의 개입을 통한 승인, 프로덕션에 안전한 MCP 통합을 구성했습니다.
- 실행 가능한 코드로 이러한 고려 사항을 모두 연결하는 **프로덕션에 바로 사용할 수 있는 고객 지원 에이전트** 를 만들었습니다.

다음 레슨에서는 반대 방향으로 진행합니다. 에이전트를 클라우드에서 확장하는 대신, 에이전트를 <em>축소하여</em> 개발자 컴퓨터 한 대에서 완전히 로컬로 실행합니다.

## 추가 자료

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 설명서</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 개요</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft Foundry의 Model Router</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## 배포할 준비가 되셨나요?

프로덕션 에이전트를 둘러싼 운영 골격, 즉 배포 패턴, 평가 게이트, 관측 가능성, 비용 제어 및 엔터프라이즈 보호 기능을 살펴봤습니다. 17~18강에서는 로컬 에이전트와 에이전트 보안을 이어서 다룹니다. 이러한 실무를 하나의 에이전트에 적용하는 별도의 엔드 투 엔드 프로덕션 과정을 살펴보려면 다음 자료를 확인하세요.

**[처음부터 프로덕션까지 AI 에이전트 구축하기](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** 이 과정은 하나의 예제를 사용해 순서대로 진행하도록 구성되어 있습니다. **개발자 온보딩 에이전트**. 를 전체 수명 주기에 걸쳐 다룹니다.

- <strong>설계</strong>, 한 다음 <strong>구현하고</strong> Microsoft Agent Framework를 사용합니다.
- <strong>평가하고</strong> 이번 레슨에서 사용한 것과 동일한 릴리스 게이트 아이디어를 Microsoft Foundry에서 적용합니다.
- <strong>배포하여</strong> 호스팅 에이전트로 운영하고 거버넌스, 메모리, MCP 기반 도구 모음 및 A2A를 포함해 프로덕션에 대비합니다.

이 과정은 에이전트 하나의 전체 수명 주기를 통해 이곳에서 다룬 프로덕션 관련 사항을 연결합니다.

## 이전 레슨

[컴퓨터 사용 에이전트 구축 (CUA)](../15-browser-use/README.md)

## 다음 레슨

[로컬 AI 에이전트 만들기](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->