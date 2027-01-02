# 변경 로그

의 모든 주요 변경 사항은 **초보자를 위한 AI 에이전트** 과정에 대해 이 파일에 기록되어 있습니다.

## [Released] — 2026-12-07

### 추가됨

- **개인 계정 Azure 로그인 안내** 위치: [과정 설정](./00-course-setup/README.md), 테넌트 선택, 선택적 테넌트 고정, Foundry 프로젝트 액세스, 설정 확인 및 인증 문제 해결을 포함합니다.
- **실행 가능한 Foundry 프롬프트 에이전트 및 Copilot 하네스 예제** Lesson 02에 추가했으며, 프롬프트, 호스팅 및 기타 Microsoft 에이전트 유형을 비교하는 안내도 함께 제공합니다.
- **선택적 원격 A2A 종속성** 을 [Lesson 11](./11-agentic-protocols/README.md)에 추가하고 기본 과정 설치와 분리했습니다. 워크플로 노트북은 프로세스 내 협업을 보여 줍니다.
- **Lesson 08의 동시 여행 예제를 수정했습니다** 플래너가 독립적으로 작동하고, 스트리밍되는 각 답변에 실행기 ID가 표시되며, 가이드가 노트북의 팬아웃 그래프와 일치하고 순차 종속성을 사용할 시점을 설명하도록 했습니다.

### 변경됨

- **과정 개요 및 학습 안내 새로 고침** 기본 README 및 [학습 가이드](./STUDY_GUIDE.md)에서 Foundry, 직접 Azure OpenAI 및 로컬 공급자 경로를 명확히 설명하고 강의 필수 조건을 연결했습니다.
- **Foundry 기반 Python Agent Framework 노트북의 인증 표준화** 선택적 테넌트 지정 및 실행 가능한 사전 점검을 지원하는 Azure CLI 자격 증명을 사용하도록 했습니다. 실시간 Azure 설정이나 자격 증명은 포함되지 않습니다.
- **기본 SDK 종속성 버전 고정 업데이트** 및 선택적 A2A 어댑터와 SDK를 `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Lesson 11 MCP 서버를 MCP SDK 2.x로 마이그레이션 `MCPServer` API**, 에 맞게 직접 클라이언트를 새로 고치고 `streamable_http_client`Chainlit 데모의 MCP 1.x 종속성 집합을 분리했습니다. 프로토콜 예제는 사용 중단된 서버 시작 샘플링 또는 로깅 알림 없이 진행 상황과 정보 요청을 보여 줍니다.
- **스모크 테스트 권한 부여 안내 수정** 개발자의 Foundry User 역할 대신 워크로드 ID에 Foundry Agent Consumer를 사용하도록 했습니다.

### 검증 및 제한 사항

- 현재 루트 및 분리된 Chainlit 종속성 집합이 다음을 사용해 성공적으로 해결되었습니다: `pip install --dry-run`; 게시된 패키지 인덱스에서 고정된 Agent Framework, Azure 및 MCP 버전이 최신임을 확인했습니다.
- MCP 이벤트 저장소 테스트 6개가 통과했습니다. MCP SDK 2.3.0에서 루프백 통합 실행을 통해 도구 목록 조회, 정보 요청 수락, 서버 도구 3개 실행 및 진행 상황 콜백 수신을 확인했습니다. 동시 여행 그래프도 로컬 테스트 에이전트를 사용해 Agent Framework Core 1.26.0에서 통과했습니다.
- 이전 실시간 검증에서는 핵심 Python Agent Framework 노트북 10개와 Lesson 02의 프롬프트 에이전트 및 하네스 예제를 다뤘으며, 집중 인증 테스트 5개가 통과했습니다. 이 검증은 현재 종속성 새로 고침 이전에 수행되었으므로, 현재 버전 고정 상태에서 모든 노트북이 통과한다고 입증하지는 않습니다.
- 선택적 A2A 패키지 쌍은 종속성 검사와 로컬 클라이언트 구성 테스트를 통과했습니다. 원격 A2A 상호 운용성은 테스트하지 않았습니다.
- 개인 계정 로그인, 호스팅된 Foundry 실행, Azure 기반 노트북 실행, Lesson 08 Bing 연결 워크플로 및 호스팅 에이전트 배포는 실시간으로 테스트하지 않았습니다. Lesson 08의 워크플로는 로컬 테스트 에이전트로 실행했습니다.
- 실시간 프로젝트 설정이나 자격 증명은 추가하지 않았으며, 번역 파일도 변경하지 않았습니다.

## [Released] — 2026-12-02

### 추가됨

- **Microsoft 에이전트 유형 개요** 위치: [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot 선언형/사용자 지정 엔진 에이전트와 Microsoft Foundry 프롬프트, 음성 기반 프롬프트 및 호스팅 에이전트를 비교하는 표, Microsoft Copilot 하네스 (미리 보기) 런타임 안내, 선택 가이드 및 지식 확인 질문 3개.
- **상호 연결** 다음에서 [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md)및 [Lesson 16](./16-deploying-scalable-agents/README.md)으로 연결하고, Lesson 12 및 13의 컨텍스트 엔지니어링과 메모리도 연결했습니다.

### 변경됨

- **Lesson 02 서비스 안내** 이제 Microsoft Foundry Agent Service를 사용합니다 (이전 명칭은 Azure AI Agent Service)이며, 일괄적인 공개 미리 보기 설명을 삭제하고 과정의 V2 스택과 레거시 스레드/실행 SDK 예제를 구분하며 최신 문서로 연결합니다.
- **Lesson 16 호스팅 안내** 에서는 호스팅 에이전트의 오케스트레이션 소유와 Foundry 관리 프롬프트 에이전트의 오케스트레이션을 구분합니다. Microsoft Copilot 하네스 미리 보기는 프로덕션 워크로드에 권장되지 않습니다.
- **최신 원본 기준 수정 사항** 에는 지원되는 Microsoft 365 선언형 에이전트 시나리오에 권장되는 프로 코드 경로인 Work IQ Dev Tools와 표준 하네스 에이전트에서 하네스 기반 에이전트를 만드는 Copilot Studio의 옵션이 포함됩니다.

### 참고 및 알려진 제한 사항

- Foundry 선언형 워크플로 미리 보기 (미리 보기) 가 사용 중단된 날짜: **2026년 12월 1일**; 개요에서는 Microsoft Agent Framework의 코드 기반 오케스트레이션 및 마이그레이션 안내를 가리킵니다.
- 확인한 출처 날짜: **2026년 12월 2일**. 코드 샘플, 노트북, 종속성 및 CI는 변경되지 않았습니다. 병합 후 번역 파일과 번역된 이미지는 Co-op Translator에 맡깁니다.

## [Released] — 2026-07-14

이번 릴리스에서는 새롭게 사용 중단된 모델 두 개를 과정에서 제거하고, 나머지 Lesson 노트북을 안정적인 Microsoft Agent Framework API로 마이그레이션했으며, 실시간 Microsoft Foundry 배포를 기준으로 Python 노트북을 검증했습니다.

### 변경됨

- **사용 중단된 모델에서 전환 (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** 두 모델 모두 `gpt-4.1` 및 `gpt-4.1-mini` 이제 사용 중단되었습니다 (게시된 사용 중단 날짜: **2026년 10월 14일**). 과정의 모든 참조를 교체했습니다 (문서, `.env.example`, Python/.NET 노트북 및 샘플) 을 사용 중단되지 않은 모델로 바꿨습니다 `gpt-5-mini`. Lesson 16의 모델 라우팅 예제는/작은 모델과 큰 모델의 대비를 유지하며 `gpt-5-nano` (소형 모델) 및 `gpt-5-mini` (대형 모델)을 사용합니다. 벤더링된 타사 파일 ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), 과거 GitHub Models 텍스트 및 `azure-openai-to-responses` skill의 기능 설명은 의도적으로 변경하지 않았습니다.
- **Lesson 14 핸드오프 노트북을 안정적인 API로 마이그레이션.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) 은 이제 `agent_framework.orchestrations.HandoffBuilder` 기반 스트리밍을 사용하며 `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`을 사용하고, `FoundryChatClient` (제거된 1.0 이전 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` 기호를 대체합니다).
- **Lesson 14 휴먼 인 더 루프 노트북을 안정적인 API로 마이그레이션.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) 은 이제 다음을 통해 일시 중지하고 `ctx.request_info(...)` + `@response_handler` (제거된 `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)을 대체하며, 다음으로 빌드합니다 `WorkflowBuilder(start_executor=..., output_executors=[...])`, 구조화된 출력을 다음을 통해 처리하고 `default_options={"response_format": ...}`, 스크립트로 작성된 답변을 사용해 노트북이 무인 실행되도록 합니다 (차단 없이 `input()`).
- **환경 구성** ([.env.example](../../.env.example)): 모델 배포 이름을 다음과 같이 변경했습니다 `gpt-5-mini`; 다음을 추가했습니다 `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16 라우팅) 및 이전에 누락된 `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15 브라우저 사용).
- <strong>종속성</strong> ([requirements.txt](../../requirements.txt)): 고정했습니다 `agent-framework`, `agent-framework-foundry`, 그리고 `agent-framework-openai` 다음으로 `~=1.10.0` 일관되고 검증된 집합으로 구성했습니다 (1.11.0은 이 Lesson에서 사용하는 표면에 실험적인 호환성 파괴 변경 사항을 포함합니다).

### 참고 및 알려진 제한 사항

- **실시간 Microsoft Foundry를 기준으로 검증됨.** Python 노트북은 헤드리스 방식으로 실행했습니다 `nbconvert` Microsoft Foundry 프로젝트에서 다음을 사용해 `gpt-5-mini` (및 `gpt-5-nano` Lesson 16 라우팅용). 사용자의 프로젝트에 이에 상응하는, 사용 중단되지 않은 모델을 배포하세요. 노트북은 배포 이름을 다음에서 읽습니다 `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **일부 Lesson에는 여전히 추가 리소스가 필요함.** Lesson 05에는 Azure AI Search가 필요합니다. Lesson 08의 Bing 기반 정보 검색 워크플로에는 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) Bing 연결 및 Microsoft Foundry Agent Service 호스팅 도구가 필요하며, Lesson 13의 (Cognee) 와 Lesson 17의 (Foundry Local) 에는 각각 자체 런타임이 필요합니다.

## [Released] — 2026-07-13

이번 릴리스에서는 Microsoft Foundry로 에이전트를 확장하고 단일 워크스테이션으로 축소하는 배포 과정을 완성하는 새 Lesson 두 개를 추가했습니다. 스모크 테스트 파이프라인, 새로워진 과정 탐색 기능, 학습자 스킬 및 업데이트된 브랜딩도 포함됩니다.

### 추가됨

- **Lesson 16 — Microsoft Foundry로 확장 가능한 에이전트 배포.** 새 Lesson [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) 및 실행 가능한 노트북 [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) 프로덕션 고객 지원 에이전트를 구축합니다 (도구, RAG, 메모리, 모델 라우팅, 응답 캐싱, 사람의 승인, 평가 게이트 및 OpenTelemetry 추적)을 개발/배포/런타임 Mermaid 다이어그램, 지식 확인, 과제 및 도전 과제와 함께 제공합니다.
- **Lesson 17 — Foundry Local과 Qwen으로 로컬 AI 에이전트 만들기.** 새 Lesson [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) 및 노트북 [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) 완전히 기기 내에서 작동하는 엔지니어링 도우미를 구축합니다 (Foundry Local을 통한 Qwen 함수 호출, 샌드박스 파일 도구, Chroma를 사용한 로컬 RAG, 선택적 로컬 MCP)를 비롯해 로컬 전용 / 로컬 RAG / 도구 호출 다이어그램, 지식 확인, 과제 및 도전 과제를 제공합니다.
- **스모크 테스트 파이프라인.** 새 [AI 스모크 테스트](https://github.com/marketplace/actions/ai-smoke-test) 워크플로 [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) 및 다음 위치의 Lesson별 카탈로그 [tests/](./tests/README.md) 를 추가했습니다. Lesson 01, 04, 05 및 16의 배포 가능한 에이전트를 위한 카탈로그이며, 각 카탈로그를 해당 Lesson 및 호스팅 에이전트 이름에 연결하는 색인 README도 포함합니다. Lesson 16에는 "스모크 테스트로 배포된 에이전트 검증" 섹션이 추가되고, Lesson 01/04/및 05에는 선택적 스모크 테스트 안내가 추가됩니다.
- **학습자 스킬.** 다음 위치에 새 Agent Skills 추가 `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (에서 Lesson 16 및 17 안내를 패키징하고)및 [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (에서 실시간 Microsoft Foundry를 기준으로 노트북 샘플을 검증하는 방법을 제공합니다 / Azure OpenAI 설정).
- **노트북 검증 실행기.** 새 [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) 를 추가했습니다. 모든 Python 노트북을 다음을 사용해 헤드리스 방식으로 실행합니다 `nbconvert` 및 PASS/FAIL 결과표 (와 함께 `results.json`)를 표시합니다. 저장소 루트와 Python을 자동 감지하고, 과정 외부 노트북을 제외합니다 (`.venv`, `site-packages`, `translations`, 스킬 템플릿 자산) 및 `.NET` 노트북은 기본적으로 제외하며, 다음을 지원합니다 `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, 그리고 `-Python`.
- **과정 탐색.** 이전 및/Lesson 11–15로 연결되는 다음 Lesson 링크 (이전에 누락되었던) 를 추가하여 전체 과정이 양방향으로 00 → 18 순서로 연결되도록 했습니다.
- **새 썸네일.** Lesson 16 및 17의 Lesson 썸네일과 새로 고친 저장소 소셜 이미지 [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (가 두 새 Lesson과 `aka.ms/ai-agents-beginners` URL).
- <strong>종속성</strong> ([requirements.txt](../../requirements.txt)): 다음을 추가했습니다 `foundry-local-sdk` 및 `chromadb` Lesson 17용으로 추가했습니다.

### 변경됨

- **기본 [README.md](./README.md)** 의 Lesson 표: 이제 Lesson 16 및 17이 해당 콘텐츠로 연결됩니다 (이전에는 "출시 예정"이었습니다); 저장소 이미지가 다음으로 교체되었습니다 `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: 에는 Lesson별 가이드와 학습 경로에 Lesson 16 및 17을 추가하고, "배포된 에이전트의 스모크 테스트 검증" 섹션을 추가했습니다.
- **[AGENTS.md](./AGENTS.md)**: 에서는 Lesson 수를 업데이트하고/설명 (00–18)을 수정했으며, 스모크 테스트 검증 섹션과 Lesson 16/및 17 샘플 이름 지정 예제를 추가했습니다.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "이전 Lesson"은 이제 Lesson 17을 가리킵니다 (이전에는 Lesson 15였습니다), 이에 따라 연결이 완성되었습니다.
- **더 이상 사용되지 않는 모델을 기준으로 모델 참조 표준화.** 모든 `gpt-4o` / `gpt-4o-mini` 과정 전반의 참조를 교체했습니다 (문서 `.env.example`Python/.NET 노트북 및 샘플) 을 사용하도록 `gpt-4.1-mini` — `gpt-4o` (모든 버전) 은 2026년에 지원이 종료됩니다. 16과의 모델 라우팅 예제에서는 small/large 대비를 유지하면서 `gpt-4.1-mini` (small) 및 `gpt-4.1` (large)를 사용합니다. 이제 Python 노트북은 모델 이름을 하드 코딩하는 대신 환경 변수에서 모델을 선택합니다 (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) .

### 참고 사항 및 알려진 제한 사항

- **스모크 테스트 권한 부여.** Azure OIDC 비밀을 구성하고 (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) 워크로드 ID에 **Foundry Agent Consumer** 를 각 대상 에이전트에 할당하거나, 여러 에이전트를 테스트할 때는 프로젝트 범위에 할당합니다. 워크플로 ID에는 개발자의 **Foundry User** 역할이 필요하지 않습니다. 참조: [테스트/README.md](./tests/README.md).
- **17과는 로컬 전용입니다.** Foundry Responses 엔드포인트가 없으므로 스모크 테스트 작업을 적용할 수 없습니다. 워크스테이션에서 노트북을 실행하여 확인하세요.

## [Released] — 2026-07-06

이번 릴리스에서는 과정을 **Azure OpenAI Responses API**, 제품 이름을 **Microsoft Foundry** 및 **Microsoft Agent Framework (MAF)**, 로 표준화하고, GitHub Models를 더 이상 사용하지 않도록 하고, SDK 버전을 업데이트하며, 로컬 모델 및 Foundry에서 다른 프레임워크를 호스팅하는 새 콘텐츠를 추가합니다.

### 추가됨

- **마이그레이션 스킬** — 다음을 설치했습니다: [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (출처: [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) 아래 `.agents/skills/`(참조 자료 및 스캐너 스크립트 포함).
- **Foundry Local (모델을 장치에서 실행)** — [00-course-setup/README.md](./00-course-setup/README.md) 설치 방법, (`winget` / `brew`), `foundry model run`및 `foundry-local-sdk`구성 방법을 다루는 "대체 공급자: Foundry Local" 섹션을 새로 추가했습니다 `FoundryLocalManager` 을 통해 Microsoft Agent Framework에 연결하는 방법도 포함합니다 `OpenAIChatClient`.
- **LangChain 에이전트 호스팅 / Microsoft Foundry의 LangGraph 에이전트** — [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) 에서 새 섹션을 추가하고 실행 가능한 샘플 [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 을 사용합니다 `langchain-azure-ai[hosting]` 및 `ResponsesHostServer` (의 `/responses` 프로토콜)을 기반으로 하며, 출처는 [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — [15-browser-use/README.md](./15-browser-use/README.md) 에 "실제 사례: Microsoft Project Opal" 섹션을 새로 추가해 Opal을 엔터프라이즈 컴퓨터 사용 에이전트로 소개하고 과정의 개념과 연결했습니다 (휴먼 인 더 루프, 신뢰/보안, 계획, Skills).
- **두 번째 Lesson 02 Python 샘플** — 다음을 추가했습니다: [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (「변경됨」 참조 — 이전 Semantic Kernel 노트북에서 마이그레이션) 하고 강의 README에 링크했습니다.
- **모델 및 공급자** 섹션을 추가했습니다: [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### 변경됨

- **Chat Completions에서 Responses API로 마이그레이션 (Python).** 모델을 직접 호출하던 샘플을 Chat Completions에서 Responses API로 마이그레이션했습니다 (`client.responses.create(input=..., store=False)`, `resp.output_text`)안정 버전의 Azure OpenAI를 사용하는 `OpenAI` 클라이언트 `/openai/v1/` 엔드포인트에 연결하며 (아니요 `api_version`). 영향을 받은 샘플은 다음과 같습니다:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — 전체 함수 호출 안내 (도구 스키마를 Responses 형식으로 평탄화하고, 도구 결과는 다음과 같이 반환합니다: `function_call_output`, `max_output_tokens`등.).
- **GitHub Models에서 Azure OpenAI로 마이그레이션.** GitHub Models는 더 이상 사용되지 않습니다 (지원 종료 시점은 **2026년 7월**) 이며 Responses API를 지원하지 않습니다. 모든 GitHub Models 코드 경로를 Azure OpenAI로 변환했습니다 / Python 및 .NET 샘플 전반에서 Microsoft Foundry를 사용합니다:
  - Python: Lesson 08 워크플로 노트북 (`01`–`03`), Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + 관련 `.md` 문서 및 Lesson 08 dotNET 워크플로 노트북/`.md` (`01`–`03`) 이제 다음을 사용합니다: `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` 및 `AzureCliCredential`.
- **Semantic Kernel에서 Microsoft Agent Framework로 마이그레이션.** 기존 `02-semantic-kernel.ipynb` 은 Azure OpenAI (Responses API) 를 사용하는 Microsoft Agent Framework 방식으로 다시 작성하고 이름을 변경했습니다: `02-python-agent-framework-azure-openai.ipynb`.
- **다음 패턴을 표준으로 사용 `FoundryChatClient` + `as_agent`.** 을 참조하는 README 및 노트북 코드는 `AzureAIProjectAgentProvider` Lesson 01 및 프레임워크 자체 샘플에서 사용된 표준 패턴으로 통일했습니다: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` 을 사용합니다 `provider.as_agent(...)`Lesson 02~14의 README 및 노트북 전반을 업데이트했습니다 (예: Lesson 13 메모리, Lesson 14의 모든 노트북, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **제품 이름.** 영문 콘텐츠 전체에서 다음과 같이 이름을 변경했습니다:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (변경되지 않음: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" 및 환경 변수 이름.)
- <strong>종속성</strong> ([requirements.txt](../../requirements.txt)):
  - 버전을 고정했습니다: `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - 버전을 고정했습니다: `openai>=1.108.1` (Responses API에 필요한 최소 버전).
  - 다음을 제거했습니다: `azure-ai-inference` (GitHub Models에서 마이그레이션한 샘플에서만 사용되었습니다).
- **환경 구성** ([.env.example](../../.env.example)): GitHub Models 변수를 제거했습니다 (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)다음을 추가했습니다: `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`및 선택적 `AZURE_OPENAI_API_KEY`; 이름을 Microsoft Foundry로 업데이트했습니다.
- <strong>문서</strong> — 업데이트했습니다: [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)및 [STUDY_GUIDE.md](./STUDY_GUIDE.md) 위 내용을 반영하여 (설정 환경 변수, 확인 코드 조각, 공급자 안내, 이름 지정).

### 제거됨

- 설정 문서에서 GitHub Models 온보딩 단계 및 환경 변수를 제거했습니다 (Azure OpenAI로 대체됨 / Microsoft Foundry).

### 보안 / 개인 정보 보호 (공개 공유 정리)

- 실제 **Azure 구독 ID**, 리소스 그룹 / 리소스 이름 및 Bing 연결 ID와 개발자 **로컬 파일 경로 및 사용자 이름이 노출된 Jupyter 노트북 실행 출력을 삭제했습니다**, 다음 위치에서:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- 추적 중인 영문 콘텐츠에 API 키, 토큰, 구독 ID 또는 개인 경로가 남아 있지 않은지 확인했습니다 (다음 `GITHUB_TOKEN` 남아 있는 참조는 워크플로의 GitHub Actions 토큰과 Lesson 11 설정의 GitHub MCP 서버 PAT뿐이며, 둘 다 정당한 용도이고 GitHub Models와는 관련이 없습니다).

### 참고 사항 및 알려진 제한 사항

- **실행되지 않음/컴파일되지 않음.** API 사용 방법을 설명하기 위해 업데이트된 교육용 샘플입니다/이름을 올바르게 지정했습니다. 실제 Azure 리소스를 대상으로 실행하지 않았으며, 이 환경에서 .NET 샘플을 컴파일하지 않았습니다. 사용 중인 Microsoft Foundry / Azure OpenAI 배포를 기준으로 검증하세요.
- **모델 배포는 Responses API를 지원해야 합니다.** 다음과 같은 배포를 사용하세요: `gpt-4.1-mini`, `gpt-4.1`또는 `gpt-5.x` 모델. 이전 모델은 Responses의 핵심 기능을 지원하지만 모든 기능을 지원하지는 않습니다.
- **에이전트 프레임워크 버전.** 샘플은 최신 MAF를 대상으로 합니다 (`>=1.10.0`). 표준 에이전트 생성 호출은 다음과 같습니다: `client.as_agent(...)`; API는 프레임워크에서 게시한 문서와 설치된 빌드를 기준으로 확인했습니다. 다른 버전을 고정한다면 메서드 사용 가능 여부를 확인하세요 (`as_agent` 대 `create_agent`).
- **Lesson 08 워크플로 노트북 04** 의도적으로 `AzureAIAgentClient` (을 유지합니다 `agent-framework-azure-ai`) Microsoft Foundry Agent Service의 호스팅 도구를 사용하기 때문입니다 (Bing grounding, code interpreter); 이미 Responses 기반입니다.
- **..NET 기본 배포.** 이전에 특정 모델을 하드 코딩했던 Lesson 08 dotNET 워크플로 샘플 두 개는 이제 기본값으로 다음을 사용합니다: `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). 샘플이 멀티모달/비전 입력에 의존하는 경우 `AZURE_OPENAI_DEPLOYMENT` 을 적합한 모델로 설정하세요.
- **Foundry Local** 은 OpenAI 호환 **Chat Completions** 엔드포인트를 제공하며 로컬 개발용입니다. 전체 Responses API 기능을 사용하려면 Azure OpenAI / Microsoft Foundry를 사용하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->