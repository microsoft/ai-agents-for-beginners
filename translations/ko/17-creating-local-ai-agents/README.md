# Microsoft Foundry Local과 Qwen을 사용한 로컬 AI 에이전트 만들기

![로컬 AI 에이전트 만들기](../../../translated_images/ko/lesson-17-thumbnail.f86434c595a408fc.webp)

이전 강의에서는 에이전트를 <em>클라우드로</em> 확장했습니다. 이번 강의에서는 에이전트를 단일 머신으로 <em>가져옵니다</em> . 강의를 마치면 도구를 호출하고, 파일을 읽고, 문서를 검색하며 추론하는 엔지니어링 어시스턴트를 완성하게 됩니다. 그리고 **클라우드 추론을 단 한 번도 호출하지 않습니다.**

왜 이렇게 하고 싶을까요? 실제 엔지니어링 작업에서 자주 마주치는 이유 세 가지를 살펴보겠습니다.

- **개인정보 보호.** 코드와 문서는 머신 밖으로 나가지 않습니다. 프롬프트나 코드 조각, 고객 데이터가 네트워크 경계를 넘어가지 않습니다.
- **비용.** 로컬 추론에는 토큰당 요금이 없습니다. 전기 요금만으로 하루 종일 반복 작업을 할 수 있습니다.
- **오프라인.** 비행기 안이나 보안 시설, 또는 서비스 중단 상황에서도 에이전트는 계속 작동합니다.

다만 최첨단 클라우드 모델 대신 **소형 언어 모델 (SLM)** 을 CPU, GPU 또는 NPU에서 실행해야 합니다. 이 강의에서는 제약이 없는 척하는 대신, 그 제약 안에서 *잘 작동하는* 에이전트를 만드는 방법을 다룹니다.

## 소개

이 강의에서는 다음 내용을 다룹니다.

- **소형 언어 모델 (SLM)** — 무엇인지, 어떤 작업에 강하고 어떤 작업에 약한지 살펴봅니다.
- **Microsoft Foundry Local** — 기기에서 모델을 다운로드하고 제공하는 런타임으로, **OpenAI 호환 API**.
- **Qwen 함수 호출 모델** — 도구 호출을 안정적으로 생성하는 SLM으로, 이것이 로컬 <em>에이전트</em> (를 단순한 로컬 채팅이 아닌 것으로 만들어) 줍니다.
- **로컬 도구, 로컬 RAG, 로컬 MCP** — 클라우드 없이 에이전트에 기능을 제공합니다.
- **하이브리드 패턴** — 언제 로컬에서 처리하고 언제 클라우드를 사용할지 살펴봅니다.

## 학습 목표

이 강의를 마치면 다음 방법을 알게 됩니다.

- SLM의 장단점을 설명하고 적절한 로컬 에이전트 사용 사례를 선택합니다.
- Foundry Local로 Qwen 모델을 로컬에서 제공하고 OpenAI 호환 엔드포인트를 통해 연결합니다.
- 워크스테이션에서 완전히 실행되는 도구 호출 에이전트를 만듭니다.
- 로컬 벡터 데이터베이스를 사용해 자체 문서에 대한 로컬 RAG를 추가합니다 (Chroma).
- 에이전트를 로컬 MCP 서버에 연결하고 로컬 및/클라우드 설계를 함께 고려합니다.

## 사전 준비 사항

이 강의는 이전 강의를 마쳤고 다음 내용에 익숙하다고 가정합니다.

- [도구 사용](../04-tool-use/README.md) (강의 4) 및 [에이전틱 RAG](../05-agentic-rag/README.md) (강의 5).
- [에이전틱 프로토콜 / MCP](../11-agentic-protocols/README.md) (강의 11).
- Microsoft Agent Framework [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (강의 14).

또한 다음이 필요합니다.

- 개발자용 워크스테이션. **현실적인 최소 사양은 RAM 8GB**; 16GB 이상이면 여유롭습니다. GPU나 NPU가 있으면 도움이 되지만 필수는 아닙니다.
- **Microsoft Foundry Local** 설치 (아래 설정 섹션 참고).
- Python 3.12 이상 및 저장소에 포함된 패키지 [`requirements.txt`](../../../requirements.txt)와 `foundry-local-sdk` (2.x), `openai`그리고 `chromadb` 이 강의에 필요한 항목입니다.

## 소형 언어 모델: 로컬 작업에 적합한 도구

최첨단 클라우드 모델에는 수천억 개의 매개변수와 데이터 센터가 뒷받침됩니다. SLM에는 수십억 개의 매개변수만 있으며 노트북의 RAM에 들어가야 합니다. 이 차이에 따라 기대치를 분명히 해야 합니다.

**SLM은 다음 작업에 강합니다:**

- 구조화된 제한적 작업 — 분류, 정보 추출, 특정 문서 요약.
- **도구 호출** — 어떤 함수를 어떤 인수와 함께 호출할지 결정하는 작업입니다.
- 자체 데이터를 빠르고 저렴하게 비공개로 반복 처리하는 작업.

**SLM은 다음 작업에는 약합니다:**

- 방대한 문맥을 넘나드는 개방형 다단계 추론.
- 폭넓은 세상에 대한 지식 (학습한 내용이 적고 더 많이 잊습니다).

따라서 로컬 에이전트에서 성공적인 전략은 다음과 같습니다. **SLM이 오케스트레이션을 맡고, 어려운 작업은 도구에 맡깁니다.** 모델은 코드베이스를 <em>알</em> 필요가 없습니다. 언제 `read_file` 을 호출할지 알면 됩니다. 이는 `search_docs`SLM의 강점을 직접 활용하는 방법입니다.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** 은 머신에서 완전히 모델을 다운로드하고 관리하며 제공하는 경량 런타임입니다. 여기서 가장 중요한 기능은 **OpenAI 호환 HTTP 엔드포인트** 를 제공한다는 점입니다. 따라서 OpenAI SDK와 Microsoft Agent Framework의 OpenAI 클라이언트는 `base_url`만 바꾸면 그대로 작동합니다. 에이전트 구축에 관해 배운 내용은 모두 그대로 적용되며, 엔드포인트만 클라우드에서 로컬로 바뀝니다. `localhost`.

또한 Foundry Local은 CPU 빌드, CUDA/GPU 빌드 또는 NPU 빌드 중 하드웨어에 가장 적합한 모델 버전을 자동으로 선택하므로, 머신마다 직접 최적화할 필요가 없습니다.

### 설정

Foundry Local을 설치합니다 (자세한 내용은 [문서](https://learn.microsoft.com/azure/foundry-local/get-started) 에서 OS에 맞는 정보를 확인한 다음)정상 작동하는지 확인합니다.

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

서비스가 실행되면 로컬 OpenAI 호환 엔드포인트를 사용할 수 있습니다 (일반적으로 `http://localhost:PORT/v1`). 노트북에서는 `foundry-local-sdk` 을 사용해 모델을 다운로드하고 로드한 뒤 엔드포인트를 시작합니다. 그런 다음 SDK에서 URL을 읽어오므로 포트를 하드 코딩할 필요가 없습니다.

## Qwen 함수 호출: 중요한 이유

도구를 호출할 수 있어야 에이전트라고 할 수 있습니다. 많은 SLM이 채팅은 할 수 있지만, 도구 호출을 안정적으로 생성하지 못하거나 형식이 잘못된 호출을 생성합니다. **Qwen** 모델은 함수 호출을 위해 학습되었으며 일관되게 올바른 형식의 도구 호출 구조를 출력합니다. 이것이 바로 로컬 채팅 모델을 로컬 <em>에이전트</em>.

로 만드는 요소입니다. 흐름은 이미 알고 있는 표준 도구 호출 루프와 같고, 기기에서 실행된다는 점만 다릅니다.

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## 로컬 RAG

문서 검색은 로컬 에이전트가 진가를 발휘하는 영역입니다. SLM이 프레임워크 문서를 기억하기를 기대하는 대신, 해당 문서를 **로컬 벡터 데이터베이스** 에 임베딩한 다음 필요할 때 에이전트가 관련 청크를 검색하도록 합니다.

여기서는 **Chroma**, 를 사용합니다. 이는 관리할 서버 없이 프로세스 내부에서 실행되는 임베디드 벡터 저장소입니다. 파이프라인은 완전히 로컬에서 실행됩니다. 로컬 임베딩 모델 → 로컬 벡터 → 로컬 검색 → 로컬 SLM입니다.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

이는 강의 5에서 다룬 에이전틱 RAG 패턴과 동일하며, 모든 구성 요소가 머신에서 실행된다는 점만 다릅니다.

## 로컬 MCP 서버

[MCP](../11-agentic-protocols/README.md) 는 전송 프로토콜이지 클라우드 서비스가 아닙니다. MCP 서버는 다음에서 로컬 프로세스로 실행될 수 있으며 `stdio`표준 프로토콜을 통해 에이전트에 도구를 제공합니다. 이를 통해 파일 시스템 액세스, Git 작업, 데이터베이스 쿼리 등 계속 확장되는 MCP 서버 생태계를 완전히 오프라인으로 재사용할 수 있습니다.

보안 상태는 클라우드와 다르지만, 보안이 불필요한 것은 아닙니다. 로컬 MCP 서버도 사용자 권한으로 실행되므로 접근 범위를 제한해야 합니다 (예를 들어 전체 홈 폴더가 아니라 프로젝트 디렉터리만 허용합니다) 그리고 서버 출력을 검증할 입력으로 취급합니다.

## 클라우드 및 로컬 하이브리드 패턴

로컬 우선이 로컬 전용을 뜻하지는 않습니다. 성숙한 시스템은 민감도와 난이도에 따라 요청을 라우팅합니다.

| 상황 | 실행 위치 |
| --- | --- |
| 민감한 코드 / 데이터 또는 오프라인 | **로컬 SLM** |
| 간단하고 범위가 제한된 작업 | **로컬 SLM** (저렴하고 빠름) |
| 민감하지 않은 데이터에 대한 어려운 다단계 추론 | **클라우드 모델** |
| 서비스 중단 중 모든 작업 | **로컬 SLM** (점진적 성능 저하) |

이는 강의 16에서 다룬 **모델 라우팅** 아이디어와 비슷합니다. 단, 이제 '모델' 중 하나는 바로 사용자 머신입니다. 견고한 설계는 클라우드를 사용할 수 없을 때 로컬 처리로 전환하므로, 에이전트는 완전히 실패하는 대신 품질이 낮아진 상태로 계속 작동합니다.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## 실습: 로컬 엔지니어링 어시스턴트

파일을 엽니다 [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) 그리고 실습을 진행합니다. 다음 기능을 갖춘 **로컬 엔지니어링 어시스턴트** 를 워크스테이션에서 완전히 실행되도록 만듭니다.

1. **도구 호출** — Foundry Local을 통한 Qwen 함수 호출을 사용합니다.
2. **로컬 파일 작업 수행** — 프로젝트 디렉터리의 파일을 나열하고 읽습니다.
3. **코드 분석** — 소스 파일의 기본 지표를 보고합니다.
4. **문서 검색** — Chroma를 사용해 문서 폴더에서 로컬 RAG를 수행합니다.
5. **MCP 사용** — 로컬 MCP 서버에 연결합니다 (서버가 설정되지 않은 경우에도 오류 없이 건너뜁니다).

어느 단계에서도 클라우드 추론을 사용하지 않습니다.

### 실습 안내

어시스턴트는 OpenAI 호환 엔드포인트를 통해 Foundry Local에 연결하므로 에이전트 코드는 클라우드 강의에서 다룬 코드와 거의 동일하며, 클라이언트만 바뀝니다.

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

도구는 프로젝트 디렉터리로 범위를 제한한 일반 Python 함수입니다.

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

샌드박스 검사를 확인하세요. 로컬에서도 임의의 경로를 읽는 도구는 위험합니다. 노트북에서는 모든 도구의 범위를 단일 프로젝트 루트로 제한합니다.

## 이해도 확인

과제로 넘어가기 전에 이해한 내용을 확인해 보세요.

**1. 클라우드 대신 로컬에서 에이전트를 실행하는 구체적인 이유 두 가지를 제시하세요.**

<details>
<summary>답변</summary>

다음 중 두 가지를 들 수 있습니다. **개인정보 보호** (코드와 데이터가 머신 밖으로 나가지 않음), <strong>비용</strong> (토큰당 추론 요금이 없음)그리고 **오프라인 기능** (네트워크가 없어도 작동함 — 비행기 안이나 보안 시설, 서비스 중단 상황에서도 사용 가능). 규정/기기 밖으로 데이터를 보내지 못하게 하는 규정 준수 제약은 개인정보 보호를 중시하는 일반적인 이유입니다.
</details>

**2. 로컬 에이전트에서 SLM과 도구 간에 권장되는 역할 분담은 무엇이며, 그 이유는 무엇인가요?**

<details>
<summary>답변</summary>

SLM이 **오케스트레이션을 맡아** (호출할 도구와 인수를 결정하고) 나머지 작업은 **도구가 처리하도록 합니다** (파일 읽기, 문서 검색, 결과 계산 등입니다). SLM은 도구 선택처럼 범위가 제한된 판단에는 강하지만 폭넓은 지식과 긴 다단계 추론에는 약하므로, 도구에 의존하는 것이 SLM의 강점을 살리는 방법입니다.
</details>

**Foundry Local에서 클라우드 에이전트 코드를 재사용할 수 있는 이유는 무엇인가요?**

<details>
<summary>답변</summary>

Foundry Local은 **OpenAI 호환 HTTP 엔드포인트**. 를 제공합니다. OpenAI SDK와 Agent Framework의 OpenAI 클라이언트는 `base_url` (만 변경하고 로컬 플레이스홀더 API 키를 사용하면 작동합니다). 에이전트 코드의 나머지 부분은 모두 그대로 유지됩니다.
</details>

**4. 다른 SLM이 아니라 Qwen 함수 호출 모델을 특별히 사용하는 이유는 무엇인가요?**

<details>
<summary>답변</summary>

에이전트는 신뢰할 수 있고 올바른 형식의 **도구 호출**. 을 생성해야 하기 때문입니다. 많은 SLM이 채팅은 할 수 있지만 형식이 잘못되거나 일관되지 않은 도구 호출 구조를 출력합니다. Qwen 모델은 함수 호출을 위해 학습되었으며 일관된 도구 호출을 생성합니다. 이것이 로컬 채팅 모델을 제대로 작동하는 로컬 에이전트로 만드는 요소입니다.
</details>

**5. 로컬 RAG 파이프라인에서 머신에서 실행되는 구성 요소는 무엇인가요?**

<details>
<summary>답변</summary>

모든 구성 요소입니다. 임베딩 모델, 벡터 데이터베이스 (디스크에 저장되는 Chroma), 검색 단계, SLM이 모두 해당됩니다. 문서는 로컬에서 임베딩되고 저장 및 검색되며, 로컬 모델이 추론합니다. 어떤 구성 요소도 클라우드에 연결되지 않습니다.
</details>

**6. 로컬 MCP 서버는 머신에서 실행됩니다. 그러면 자동으로 안전한가요? 그래도 취해야 할 예방 조치는 무엇인가요?**

<details>
<summary>답변</summary>

아니요. 로컬 MCP 서버는 사용자의 권한으로 실행되므로 사용자가 접근할 수 있는 모든 항목에 접근할 수 있습니다. 필요한 항목으로 범위를 제한하세요 (예를 들어 전체 홈 폴더가 아니라 단일 프로젝트 디렉터리만 허용합니다) 그리고 서버 출력은 실제 작업에 사용하기 전에 검증할 입력으로 취급하세요.
</details>

**7. 로컬 모델을 포함하는 합리적인 하이브리드 라우팅 규칙을 설명하세요.**

<details>
<summary>답변</summary>

민감한 요청이나 오프라인 요청은 로컬 SLM으로 라우팅하고, 간단하고 범위가 제한된 작업도 속도와 비용을 위해 로컬 SLM으로 라우팅합니다. 민감하지 않은 데이터에 대한 어려운 다단계 추론은 클라우드 모델로 라우팅하고, 클라우드를 사용할 수 없으면 로컬 SLM으로 전환해 완전히 실패하는 대신 점진적으로 성능을 낮춥니다. 이것은 강의 (강의 16) 에서 다룬 모델 라우팅에 로컬 머신을 모델 중 하나로 포함한 방식입니다.
</details>

**8. 이 강의의 로컬 에이전트를 실행하는 데 현실적인 최소 RAM 용량은 얼마이며, RAM이 더 많으면 어떤 이점이 있나요?**

<details>
<summary>답변</summary>

약 **8GB** 가 현실적인 최소 사양이며, 16GB 이상이면 여유롭습니다. RAM이 많을수록 더 크고 성능이 뛰어난 모델을 실행하고 더 많은 문맥을 메모리에 유지할 수 있습니다. GPU나 NPU는 추론 속도를 높여 주지만 필수는 아닙니다. 가속기를 사용할 수 없으면 Foundry Local이 CPU 빌드를 선택합니다.
</details>

## 과제

로컬 엔지니어링 어시스턴트를 확장해 **로컬 문서 검토기** 를 원하는 소규모 프로젝트에 맞게 만드세요 (원한다면 이 저장소의 강의 폴더 중 하나를 사용해도 됩니다).

제출물에는 다음 내용이 포함되어야 합니다.

1. **실제 문서/코드 폴더** 를 Chroma에 색인합니다 (최소 5개 파일).
2. **추가하세요 `find_todos` 도구를** 프로젝트에서 `TODO`/`FIXME` 주석을 검색하고 파일명과 줄 번호와 함께 반환하는 — 다음과 동일한 샌드박스 검사를 유지하면서 `read_file`.
3. **에이전트에게 세 가지 질문을 하세요** 도구를 결합해야 답할 수 있는 질문으로 구성하세요. 순수 RAG 질문 하나, 특정 파일을 읽어야 하는 질문 하나, TODO를 찾아야 하는 질문 하나입니다.
4. <strong>측정하세요</strong>: 세 가지 응답 각각의 시간을 재고 마크다운 셀에 기록하세요. 의도한 워크플로에 지연 시간이 적절한지도 평가하세요.

그런 다음 다음 사항에 대해 짧은 단락을 작성하세요. **이 검토자를 위해 무엇을 클라우드로 옮기고 무엇을 로컬에 둘 것인지** 그리고 그 이유를 설명하세요. 평가는 로컬 구성 요소가 올바르게 연결되어 있는지, 하이브리드 추론이 타당한지를 기준으로 하며 모델 품질은 평가 대상이 아닙니다.

## 요약

이번 단원에서는 전적으로 자신의 컴퓨터에서 실행되는 에이전트를 구축했습니다.

- **소형 언어 모델(SLM)은** 프라이버시, 비용, 오프라인 작동을 위해 폭넓은 기능을 일부 포기하며, **도구를 오케스트레이션할 때** 모든 지식을 직접 담기보다는 특히 강점을 발휘합니다.
- **Foundry Local은** 기기에서 모델을 제공하며, **OpenAI 호환 엔드포인트**, 를 통해 클라우드 에이전트 코드를 한 줄만 바꾸면 그대로 이전해 사용할 수 있습니다.
- **Qwen 함수 호출 모델은** 안정적인 로컬 도구 호출을 가능하게 하므로 로컬 <em>에이전트</em> 도 가능해집니다.
- **로컬 RAG는** (Chroma) 와 **로컬 MCP** 를 통해 에이전트에 기능을 제공하면서도 컴퓨터 밖으로 데이터가 나가지 않게 합니다.
- **하이브리드 패턴을 사용하면** 민감도와 난이도에 따라 처리 경로를 지정하고, 로컬을 유연한 대안으로 활용할 수 있습니다.

이로써 배포 과정의 흐름이 완성됩니다. 16단원에서는 에이전트를 Microsoft Foundry로 확장했고, 이번 단원에서는 에이전트를 단일 워크스테이션으로 축소했습니다. 다음 단원에서는 배포된 에이전트의 보안을 유지하는 방법을 살펴봅니다.

## 추가 자료

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local 설명서</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 설명서</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen 함수 호출 설명서</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma 벡터 데이터베이스</a>

## 이전 단원

[확장 가능한 에이전트 배포](../16-deploying-scalable-agents/README.md)

## 다음 단원

[AI 에이전트 보안](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->