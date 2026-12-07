# Microsoft Foundry Local과 Qwen을 사용한 로컬 AI 에이전트 만들기

![로컬 AI 에이전트 만들기](../../../translated_images/ko/lesson-17-thumbnail.f86434c595a408fc.webp)

이전 강의에서는 에이전트를 <em>확장해</em> 클라우드로 옮겼습니다. 이번 강의에서는 에이전트를 <em>내려</em> 한 대의 컴퓨터에서 실행합니다. 강의를 마치면 추론하고, 도구를 호출하고, 파일을 읽고, 문서를 검색하는 실용적인 엔지니어링 어시스턴트를 갖게 됩니다. — **클라우드 추론을 단 한 번도 호출하지 않고.**

이런 환경이 왜 필요할까요? 실제 엔지니어링 작업에서 자주 거론되는 세 가지 이유가 있습니다.

- **개인정보 보호.** 코드와 문서는 컴퓨터 밖으로 나가지 않습니다. 프롬프트, 코드 조각, 고객 데이터가 네트워크 경계를 넘어가지 않습니다.
- **비용.** 로컬 추론에는 토큰별 요금이 없습니다. 전기 요금만으로 하루 종일 반복해서 작업할 수 있습니다.
- **오프라인.** 비행기 안이나 보안 시설, 또는 장애가 발생한 상황에서도 에이전트는 계속 작동합니다.

다만 최첨단 클라우드 모델 대신 **소형 언어 모델 (SLM)** 을 CPU, GPU 또는 NPU에서 실행해야 합니다. 이 강의에서는 그런 제약이 없는 척하는 대신, 그 제약 안에서도 *잘 작동하는* 에이전트를 만드는 방법을 다룹니다.

## 소개

이 강의에서는 다음 내용을 다룹니다.

- **소형 언어 모델 (SLM)** 이란 무엇이고, 어떤 작업에 강하며, 어떤 작업에는 약한지 알아봅니다.
- **Microsoft Foundry Local** — OpenAI 호환 API를 통해 모델을 다운로드하고 기기에서 제공하는 런타임입니다. **OpenAI 호환 API**.
- **Qwen 함수 호출 모델** — 도구 호출을 안정적으로 생성하는 SLM입니다. 이를 통해 로컬 <em>에이전트</em> (가 단순한 로컬 채팅을 넘어) 가능해집니다.
- **로컬 도구, 로컬 RAG, 로컬 MCP** — 클라우드 없이 에이전트에 기능을 추가합니다.
- **하이브리드 패턴** — 로컬에서 처리할 작업과 클라우드를 이용할 작업을 구분합니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.

- SLM의 장단점을 설명하고 적절한 로컬 에이전트 활용 사례를 선택합니다.
- Foundry Local로 Qwen 모델을 로컬에서 실행하고 OpenAI 호환 엔드포인트에 연결합니다.
- 워크스테이션에서 완전히 실행되는 도구 호출 에이전트를 만듭니다.
- 로컬 벡터 데이터베이스를 사용해 개인 문서에 대한 로컬 RAG를 추가합니다. (Chroma).
- 에이전트를 로컬 MCP 서버에 연결하고 로컬/클라우드 하이브리드 설계를 검토합니다.

## 선수 조건

이 강의는 앞선 강의를 수료했고 다음 내용에 익숙하다고 가정합니다.

- [도구 사용](../04-tool-use/README.md) (4강) 및 [에이전틱 RAG](../05-agentic-rag/README.md) (5강).
- [에이전틱 프로토콜 / MCP](../11-agentic-protocols/README.md) (11강).
- Microsoft Agent Framework [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (14강).

다음 항목도 필요합니다.

- 개발자 워크스테이션. **8GB RAM이 현실적인 최소 사양**; 16GB 이상이면 넉넉합니다. GPU나 NPU가 있으면 도움이 되지만 필수는 아닙니다.
- **Microsoft Foundry Local** 설치 (아래 설치 섹션을 참조하세요).
- Python 3.12 이상과 저장소에 있는 패키지 [`requirements.txt`](../../../requirements.txt)와 `foundry-local-sdk` (2.x), `openai`및 `chromadb` 이번 강의에 필요한 항목입니다.

## 소형 언어 모델: 로컬 작업에 적합한 도구

최첨단 클라우드 모델은 수천억 개의 매개변수와 데이터 센터를 기반으로 합니다. SLM은 수십억 개의 매개변수만 가지고 있으며 노트북의 RAM에 들어가야 합니다. 이 차이에 따라 현실적인 기대치를 정해야 합니다.

**SLM은 다음 작업에 강합니다:**

- 범위가 명확하고 구조화된 작업 — 분류, 추출, 특정 문서 요약.
- **도구 호출** — 어떤 함수를 어떤 인수로 호출할지 결정합니다.
- 자체 데이터로 빠르고 저렴하게, 비공개로 반복 작업을 할 수 있습니다.

**SLM은 다음 작업에 약합니다:**

- 개방형 다단계 추론과 긴 문맥에 걸친 추론.
- 폭넓은 세상 지식 (학습한 내용이 적고 더 많이 잊습니다).

따라서 로컬 에이전트의 가장 좋은 전략은 다음과 같습니다. **SLM이 작업을 조율하고, 도구가 힘든 작업을 맡도록 합니다.** 모델이 여러분의 코드베이스를 <em>알</em> 필요는 없습니다. 도구를 언제 호출할지 알면 됩니다. `read_file` 그리고 `search_docs`라는 SLM의 강점을 제대로 활용하는 방식입니다.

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

**Microsoft Foundry Local** 은 모델을 컴퓨터에서 직접 다운로드하고 관리하며 제공하는 경량 런타임입니다. 여기서 가장 중요한 특징은 **OpenAI 호환 HTTP 엔드포인트** 를 제공한다는 점입니다. 따라서 OpenAI SDK와 Microsoft Agent Framework의 OpenAI 클라이언트를 사용할 수 있으며, 바꾸는 것은 `base_url`뿐입니다. 에이전트 구축에 관해 배운 내용은 모두 그대로 적용됩니다. 달라지는 것은 엔드포인트가 클라우드에서 로컬로 옮겨진다는 점뿐입니다. `localhost`.

Foundry Local은 하드웨어에 가장 적합한 모델 빌드도 자동으로 선택합니다. CPU 빌드, CUDA/GPU 빌드 또는 NPU 빌드 중에서 선택하므로 컴퓨터마다 직접 최적화할 필요가 없습니다.

### 설정

Foundry Local 설치 (사용 중인 OS에 해당하는 [문서](https://learn.microsoft.com/azure/foundry-local/get-started) 를 참조하세요)그런 다음 제대로 작동하는지 확인합니다.

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

서비스가 실행되면 로컬 OpenAI 호환 엔드포인트를 사용할 수 있습니다 (일반적으로 `http://localhost:PORT/v1`)노트북은 이를 사용해 모델을 다운로드하고 로드한 다음 엔드포인트를 직접 시작합니다. 그런 다음 SDK에서 URL을 읽으므로 포트를 코드에 직접 지정할 필요가 없습니다. `foundry-local-sdk` 를 통해

## Qwen 함수 호출: 중요한 이유

도구를 호출할 수 있어야 에이전트라고 할 수 있습니다. 많은 SLM이 채팅은 할 수 있지만, 도구 호출을 안정적으로 생성하지 못하거나 형식이 잘못된 호출을 생성합니다. **Qwen** 모델은 함수 호출을 위해 학습되어 형식이 올바른 도구 호출 구조를 일관되게 출력합니다. 이것이 로컬 채팅 모델을 로컬 <em>에이전트</em>.

로 바꾸는 핵심입니다. 흐름은 이미 알고 있는 일반적인 도구 호출 루프와 같고, 기기에서 실행된다는 점만 다릅니다.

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

문서 검색은 로컬 에이전트가 진가를 발휘하는 작업입니다. SLM이 프레임워크 문서를 기억하기를 기대하는 대신, 문서를 **로컬 벡터 데이터베이스** 에 임베딩하고 에이전트가 필요할 때 관련 청크를 검색하도록 합니다.

여기서는 **Chroma**, 를 사용합니다. 서버를 관리할 필요 없이 프로세스 안에서 실행되는 임베디드 벡터 저장소입니다. 파이프라인은 전부 로컬에서 실행됩니다. 로컬 임베딩 모델 → 로컬 벡터 → 로컬 검색 → 로컬 SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

이는 5강의 에이전틱 RAG 패턴과 동일하며, 달라진 점은 모든 구성 요소가 컴퓨터에서 실행된다는 것뿐입니다.

## 로컬 MCP 서버

[MCP](../11-agentic-protocols/README.md) 는 전송 프로토콜이지 클라우드 서비스가 아닙니다. MCP 서버는 로컬 프로세스로 실행될 수 있으며, 표준 프로토콜을 통해 에이전트에 도구를 제공할 수 있습니다. 이를 통해 파일 시스템 접근, git 작업, 데이터베이스 쿼리 등 점점 늘어나는 MCP 서버 생태계를 오프라인에서도 모두 활용할 수 있습니다. `stdio`에서

보안 방식은 클라우드와 다르지만 보안이 필요 없다는 뜻은 아닙니다. 로컬 MCP 서버도 사용자 권한으로 실행되므로 접근할 수 있는 범위를 제한하세요. (집 폴더 전체가 아닌 프로젝트 디렉터리로 제한하고) 그 출력을 검증할 입력으로 취급하세요.

## 클라우드와 로컬의 하이브리드 패턴

로컬 우선이라고 해서 로컬만 사용한다는 뜻은 아닙니다. 잘 설계된 시스템은 민감도와 난이도에 따라 요청을 분배합니다.

| 상황 | 실행 위치 |
| --- | --- |
| 민감한 코드 / 데이터 또는 오프라인 상태 | **로컬 SLM** |
| 단순하고 범위가 명확한 작업 | **로컬 SLM** (저렴하고 빠름) |
| 민감하지 않은 데이터에 대한 어려운 다단계 추론 | **클라우드 모델** |
| 장애 발생 중 모든 작업 | **로컬 SLM** (우아한 성능 저하) |

이는 16강에서 다룬 **모델 라우팅** 방식을 반영합니다. 다만 이제 ‘모델’ 중 하나가 여러분의 컴퓨터라는 점이 다릅니다. 견고한 설계는 클라우드를 사용할 수 없을 때 로컬로 전환하므로 에이전트가 완전히 실패하는 대신 성능이 저하되는 데 그칩니다.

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

을 열고 [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) 따라서 실습을 진행하세요. 워크스테이션에서 완전히 실행되는 다음 기능을 갖춘 **로컬 엔지니어링 어시스턴트** 를 만들게 됩니다.

1. **도구 호출** — Foundry Local을 통해 Qwen 함수 호출을 사용합니다.
2. **로컬 파일 작업 수행** — 프로젝트 디렉터리의 파일을 나열하고 읽습니다.
3. **코드 분석** — 소스 파일의 기본 지표를 보고합니다.
4. **문서 검색** — Chroma를 사용해 문서 폴더에서 로컬 RAG를 수행합니다.
5. **MCP 사용** — 로컬 MCP 서버에 연결합니다 (서버가 설정되지 않은 경우 정상적으로 건너뜁니다).

어떤 단계에서도 클라우드 추론을 사용하지 않습니다.

### 따라 하기

어시스턴트는 OpenAI 호환 엔드포인트를 통해 Foundry Local에 연결되므로 에이전트 코드는 클라우드 관련 강의와 거의 같습니다. 클라이언트만 달라집니다.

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

도구는 프로젝트 디렉터리로 범위가 제한된 일반 Python 함수입니다.

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

샌드박스 검사를 확인하세요. 로컬에서도 임의의 경로를 읽는 도구는 위험 요소입니다. 노트북에서는 모든 도구의 범위를 단일 프로젝트 루트로 제한합니다.

## 이해도 확인

과제를 시작하기 전에 이해한 내용을 확인해 보세요.

**1. 클라우드 대신 로컬에서 에이전트를 실행할 구체적인 이유 두 가지를 말해 보세요.**

<details>
<summary>답변</summary>

다음 중 두 가지를 들면 됩니다. **개인정보 보호** (코드와 데이터가 컴퓨터 밖으로 나가지 않음), <strong>비용</strong> (토큰별 추론 요금이 없음)그리고 **오프라인 기능** (네트워크가 없어도 작동함 — 비행기 안, 보안 시설 또는 장애 발생 중에도 사용 가능)규제/기기 밖으로 데이터를 보내는 것을 금지하는 규정 준수 제약도 개인정보 보호가 필요한 일반적인 이유입니다.
</details>

**2. 로컬 에이전트에서 SLM과 도구 간에 권장되는 역할 분담은 무엇이며, 그 이유는 무엇인가요?**

<details>
<summary>답변</summary>

SLM이 **작업을 조율하고** (호출할 도구와 인수를 결정하게 하며) 도구가 **힘든 작업을 맡도록** (합니다. 예를 들어 파일 읽기, 문서 검색, 결과 계산이 있습니다. SLM은 도구 선택과 같은 범위가 명확한 결정에는 강하지만 폭넓은 지식과 긴 다단계 추론에는 약하므로, 도구에 의존하면 SLM의 강점을 활용할 수 있습니다.)입니다.
</details>

**3. Foundry Local에서 클라우드 에이전트 코드를 재사용할 수 있는 이유는 무엇인가요?**

<details>
<summary>답변</summary>

Foundry Local은 **OpenAI 호환 HTTP 엔드포인트**. 를 제공합니다. OpenAI SDK와 Agent Framework의 OpenAI 클라이언트는 `base_url` (와 로컬용 임시 API 키만 바꾸면 이를 사용할 수 있습니다.)에이전트 코드의 나머지 부분은 그대로 유지됩니다.
</details>

**4. 아무 SLM이나 사용하지 않고 특별히 Qwen 함수 호출 모델을 사용하는 이유는 무엇인가요?**

<details>
<summary>답변</summary>

에이전트는 안정적이고 형식이 올바른 **도구 호출**. 을 생성해야 하기 때문입니다. 많은 SLM은 채팅은 할 수 있지만 형식이 잘못되거나 일관성이 없는 도구 호출 구조를 출력합니다. Qwen 모델은 함수 호출을 위해 학습되어 일관된 도구 호출을 생성하며, 이 덕분에 로컬 채팅 모델을 제대로 작동하는 로컬 에이전트로 만들 수 있습니다.
</details>

**5. 로컬 RAG 파이프라인에서 어떤 구성 요소가 컴퓨터에서 실행되나요?**

<details>
<summary>답변</summary>

모든 구성 요소입니다. 임베딩 모델, 벡터 데이터베이스 (디스크에 저장되는 Chroma)검색 단계와 SLM이 모두 로컬에서 실행됩니다. 문서는 로컬에서 임베딩되고 저장되며 검색되고, 로컬 모델이 이를 추론에 사용합니다. 클라우드에 연결되는 구성 요소는 없습니다.
</details>

**6. 로컬 MCP 서버가 컴퓨터에서 실행됩니다. 그러면 자동으로 안전한가요? 그래도 취해야 할 예방 조치는 무엇인가요?**

<details>
<summary>답변</summary>

아닙니다. 로컬 MCP 서버는 사용자 권한으로 실행되므로 여러분이 접근할 수 있는 모든 항목에 접근할 수 있습니다. 필요한 범위로 제한하세요. (예를 들어 집 폴더 전체가 아닌 단일 프로젝트 디렉터리로 제한합니다.) 또한 출력을 실행 전에 검증할 입력으로 취급하세요.
</details>

**7. 로컬 모델을 포함하는 합리적인 하이브리드 라우팅 규칙을 설명해 보세요.**

<details>
<summary>답변</summary>

민감한 요청이나 오프라인 요청은 로컬 SLM으로 라우팅하고, 단순하고 범위가 명확한 작업은 속도와 비용을 위해 로컬 SLM으로 라우팅합니다. 민감하지 않은 데이터에 대한 어려운 다단계 추론은 클라우드 모델로 라우팅하고, 클라우드를 사용할 수 없으면 로컬 SLM으로 대체해 에이전트가 완전히 실패하는 대신 정상적으로 성능이 저하되도록 합니다. 이것이 모델 라우팅입니다. (16강) 로컬 컴퓨터를 모델 중 하나로 사용하는 방식입니다.
</details>

**8. 이번 강의의 로컬 에이전트를 실행하는 데 현실적인 최소 RAM 용량은 얼마이며, RAM이 더 많으면 어떤 이점이 있나요?**

<details>
<summary>답변</summary>

약 **8GB** 가 현실적인 최소 사양이고, 16GB 이상이면 넉넉합니다. RAM이 많으면 더 크고 성능이 뛰어난 모델을 실행하고 더 많은 문맥을 메모리에 유지할 수 있습니다. GPU나 NPU는 추론 속도를 높여 주지만 필수는 아닙니다. 가속기가 없으면 Foundry Local은 CPU 빌드를 선택합니다.
</details>

## 과제

로컬 엔지니어링 어시스턴트를 확장해 **로컬 문서 검토 도구** 를 원하는 소규모 프로젝트에 맞게 만드세요 (원한다면 이 저장소의 강의 폴더를 사용해도 됩니다).

제출물에는 다음이 포함되어야 합니다.

1. **실제 문서/코드 폴더를** Chroma에 인덱싱합니다 (파일을 최소 5개 이상).
2. **`find_todos` 도구 추가**: 프로젝트에서 `TODO`/`FIXME` 주석을 검색하고 파일 및 줄 번호와 함께 반환하도록 합니다. `read_file`과 동일한 샌드박스 검사도 유지합니다.
3. **에이전트에게 세 가지 질문하기**: 도구를 결합해야 하는 질문을 합니다. 순수 RAG 질문 하나, 특정 파일을 읽어야 하는 질문 하나, TODO를 찾아야 하는 질문 하나입니다.
4. <strong>측정하기</strong>: 세 가지 응답 각각의 시간을 측정하고 마크다운 셀에 기록합니다. 의도한 워크플로에 비추어 지연 시간이 허용 가능한지 설명합니다.

그런 다음 이 리뷰어를 위해 **클라우드로 옮길 항목과 로컬에 유지할 항목** 및 그 이유를 짧은 문단으로 작성합니다. 평가는 로컬 구성 요소들이 올바르게 연결되었는지, 하이브리드 추론이 타당한지를 기준으로 하며 모델 품질은 평가하지 않습니다.

## 요약

이 강의에서는 온전히 자신의 컴퓨터에서 실행되는 에이전트를 만들었습니다.

- <strong>SLM</strong>은 폭넓은 기능 대신 개인정보 보호, 비용, 오프라인 작동을 택하며, 모든 지식을 자체적으로 담기보다는 <strong>도구를 오케스트레이션</strong>할 때 강점을 발휘합니다.
- <strong>Foundry Local</strong>은 <strong>OpenAI 호환 엔드포인트</strong>를 통해 온디바이스에서 모델을 제공하므로, 클라우드 에이전트 코드는 한 줄만 변경하면 그대로 사용할 수 있습니다.
- <strong>Qwen 함수 호출 모델</strong>은 신뢰할 수 있는 로컬 도구 호출을 가능하게 하며, 따라서 로컬 <em>에이전트</em>도 구현할 수 있게 합니다.
- **로컬 RAG**(Chroma)와 <strong>로컬 MCP</strong>는 에이전트가 컴퓨터 밖으로 나가지 않고도 기능을 갖추게 합니다.
- <strong>하이브리드 패턴</strong>을 사용하면 민감도와 난이도에 따라 요청을 라우팅하고, 로컬을 원활한 대체 수단으로 사용할 수 있습니다.

이로써 배포 과정의 큰 흐름이 완성됩니다. 16강에서는 에이전트를 Microsoft Foundry로 확장했고, 이번 강의에서는 단일 워크스테이션에서 실행되도록 축소했습니다. 다음 강의에서는 배포된 에이전트를 안전하게 유지하는 방법을 살펴봅니다.

## 추가 자료

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local 설명서</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 설명서</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen 함수 호출 설명서</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">모델 컨텍스트 프로토콜(MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma 벡터 데이터베이스</a>

## 이전 강의

[확장 가능한 에이전트 배포하기](../16-deploying-scalable-agents/README.md)

## 다음 강의

[AI 에이전트 보안 강화하기](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->