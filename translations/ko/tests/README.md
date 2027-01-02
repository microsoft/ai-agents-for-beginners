# 에이전트 스모크 테스트

## 노트북 실행기 회귀 검사

실행 `python -m unittest discover -s tests -p test_validate_notebooks.py` 을 사용해
PowerShell (`pwsh`) 이 PATH에 있어야 합니다. 이 오프라인 검사에서는 스텁 인터프리터와
임시 노트북을 사용합니다. 노트북 셀을 실행하거나 Azure 자격 증명을 사용하지 않으며
과정에 필요한 종속성도 필요하지 않습니다. 이 검사는 실행에 명시적인
신뢰와 선택이 필요하지만 `-List` Python은 시작하지 않음을 확인합니다. 실시간 노트북 실행은
별도로 진행하며, 먼저 실행기와 선택한 노트북을 검토해야 합니다. 자세한 내용은
다음 [검증 가이드](../.agents/skills/testing-course-samples/SKILL.md).

## 호스팅 에이전트 스모크 테스트

이 폴더에는 과정에서 빌드하는 에이전트용 **스모크 테스트 카탈로그** 가 들어 있습니다.
스모크 테스트는 **배포된 Microsoft Foundry 호스팅
에이전트가** 연결 가능하고 응답하며 가장 기본적인 프롬프트
기대 사항을 따르는지 빠르고 저렴하게 확인하는 검사입니다. 첫 번째 관문이지, 학습할
전체 평가 [10과](../10-ai-agents-production/README.md) 에서 다루는 파이프라인을
[16과](../16-deploying-scalable-agents/README.md).

대체하는 것은 아닙니다. 카탈로그는 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action에서 다음 [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
워크플로를 통해 사용합니다.

## 실행 방법

1. **강의의 에이전트를 배포합니다** Microsoft Foundry에 호스팅 에이전트로 (자세한 내용은
   배포 워크플로는 16강을 참조하세요). 다음을 기록해 두세요: **에이전트 이름** 및
   **Foundry 프로젝트 엔드포인트**.
2. 이 저장소 시크릿을 추가합니다 (설정 → 시크릿 및 변수 → 작업):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. 페더레이션
   ID는 배포된 에이전트를 호출할 뿐입니다. 다음 역할을 할당하세요: **Foundry Agent Consumer**
   에이전트 범위에서, 여러 에이전트를 테스트하는 경우에는 프로젝트 범위에서 할당할 수 있습니다. 개발자의
   역할은 필요하지 않습니다. **Foundry User** 역할. 자세한 내용은 [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. 탭에서 <strong>작업</strong> 을 실행하고 **호스팅 에이전트 스모크 테스트** 를 선택합니다. 그런 다음 해당 강의에 맞는
   `tests_file` 값을 입력하고, 일치하는 `agent_name` 항목과
   `project_endpoint`.

## 카탈로그 → 강의 → 에이전트 이름

| 카탈로그 | 강의 | 에이전트 배포 위치 |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – AI 에이전트 소개](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – 도구 사용](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – 에이전트 RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – 확장 가능한 에이전트 배포](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## 어떤 강의에 스모크 테스트가 있나요?

스모크 테스트는 다음 조건을 만족하는 강의에 적용됩니다. 해당 강의에서 **에이전트를 배포하며** 텍스트 응답을 알려진 콘텐츠와 대조해
검증할 수 있습니다. 개념을 다루거나 로컬에서만 실행하거나
비결정적인 창작 결과를 생성하는 강의는 의도적으로 제외됩니다.

- **17강 (로컬 AI 에이전트 만들기)** 는 전적으로 사용자 워크스테이션에서
  Foundry Local을 사용해 실행되며 **Foundry Responses 엔드포인트를** 노출하지 않으므로 이
  작업은 적용되지 않습니다. 노트북을 로컬에서 실행해 검증하세요.
- 설계 패턴 및 이론 강의 (02, 03, 06, 07, 09, 12) 에는 스모크 테스트할 배포 가능한 단일
  에이전트가 포함되어 있지 않습니다.

## 카탈로그 스키마 (빠른 참조)

각 카탈로그는 최상위 항목에 `tests` 배열이 있는 JSON 문서입니다. 각 항목은
프롬프트 하나를 POST하고 응답을 검증합니다:

| 필드 | 의미 |
|-------|---------|
| `id` | 로그에 출력되는 고유한 단계 식별자입니다. |
| `description` | 사람이 읽을 수 있는 목적입니다. |
| `prompt` | 에이전트에 전송되는 메시지입니다. |
| `assertions.status` | 예상 HTTP 상태 코드입니다. (기본값은 200입니다). |
| `assertions.contains_any` | 응답에 다음 하위 문자열 중 하나라도 포함되면 통과합니다. |
| `assertions.contains_all` | 응답에 모든 하위 문자열이 포함되면 통과합니다. |
| `assertions.contains_none` | 응답에 다음 하위 문자열이 하나도 포함되지 않으면 통과합니다. |
| `save_response_id_as` | 나중의 다중 턴 단계에서 사용할 응답 ID를 저장합니다. |
| `use_previous_response_id` | 저장된 응답 ID에 연결해 이 턴을 전송합니다. |

검증은 대소문자를 구분하지 않는 하위 문자열 확인입니다. 자세한 내용은
[작업 문서](https://github.com/marketplace/actions/ai-smoke-test) 에서
Foundry에서 관리하는 대화 리소스를 포함한 전체 스키마를 확인하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->