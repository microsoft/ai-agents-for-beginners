# Microsoft Foundry에서 에이전트 만들기

이 실습에서는 Microsoft Foundry 프로젝트에서 프롬프트 에이전트를 만들고 가상의 항공편 정보를 사용해 테스트합니다. Foundry는 모델 버전, 지침 및 도구를 저장한 다음, 프롬프트 에이전트를 호출하면 해당 루프를 실행합니다. 이 실습은 실제 항공사에 연결하거나 항공편을 예약하지 않습니다.

## 필수 조건

- Azure 구독 및 배포된 채팅 모델이 있는 Microsoft Foundry 프로젝트.
- 프로젝트의 **Foundry User** 역할. 다음을 따라 [과정 설정](../00-course-setup/README.md) 로그인하고 액세스 권한을 확인하세요.
- 프로젝트 지역에서 사용할 수 있는 모델 배포. 모델 호출에는 요금이 발생할 수 있습니다.

## 프롬프트 에이전트 만들기

1. 다음을 엽니다. [Microsoft Foundry](https://ai.azure.com) 프로젝트를 선택합니다.
2. 프로젝트 홈 페이지의 **에이전트 빌드**, 아래에서 **에이전트 만들기**.
3. 고유한 에이전트 이름을 입력합니다. 예: `flight-assistant-demo`.
4. 배포된 모델을 선택합니다.
5. 다음과 같은 지침을 추가합니다.

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. 다음을 선택합니다. <strong>만들기</strong> 를 선택해 에이전트 플레이그라운드를 엽니다. 메시지가 표시되면 에이전트 정의를 검토하고 저장합니다.

## 여러 차례 대화 테스트하기

1. 다음과 같이 질문합니다. `What time does Northstar 204 depart?`
2. 후속 질문을 합니다. `Which cities does it connect?`
3. 에이전트가 가상의 지침을 바탕으로 답변하고 같은 대화에서 후속 질문을 이해하는지 확인합니다.

이 에이전트에는 실시간 항공편 데이터가 없습니다. 답변은 지침을 기반으로 하는 프롬프트 에이전트의 작동 방식을 보여 주기 위한 것이며, 여행 정보가 아닙니다.

## Microsoft Copilot 하네스 미리 보기 사용해 보기

Microsoft Copilot 하네스는 다음을 위한 선택적 런타임입니다. **새 프롬프트 에이전트**, 별도의 에이전트 유형이 아닙니다. 포털에서 사용해 보려면 프롬프트 에이전트를 하나 더 만들고 생성 중에 다음을 선택합니다. **Microsoft Copilot 하네스 사용** 현재 미리 보기에서는 기존 에이전트를 이 런타임으로 전환할 수 없습니다.

프로젝트는 지원되는 지역에 있어야 하며 추론 및 도구 호출을 지원하는 모델을 사용해야 합니다. 미리 보기에서는 서비스 및 조직 정책에 따라 격리된 작업 영역 도구가 기본적으로 사용 설정됩니다. 가상 데이터를 사용해 테스트하고, 다음에서 미리 보기 제한 사항을 확인하세요. [Copilot 하네스 가이드](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)이 미리 보기를 프로덕션 워크로드에 사용하지 마세요.

SDK 경로는 실행 가능한 다음 샘플을 참조하세요. [프롬프트 에이전트 하네스 샘플](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)이 샘플은 고유한 이름의 에이전트를 만들고, 에이전트 범위의 Responses 엔드포인트를 통해 호출한 다음 대화와 에이전트를 삭제합니다.

## 자체 코드가 필요한 경우 호스팅 에이전트 선택하기

호스팅 에이전트는 다른 배포 경로입니다. 애플리케이션 코드와 프레임워크를 제공하면 Foundry가 결과 서비스를 실행합니다. 배포하려면 추가 프로젝트 권한과 서비스 설정이 필요합니다. 프롬프트 에이전트 정의나 로컬 `ResponsesHostServer` 만으로는 코드를 배포할 수 없습니다.

현재 [호스팅 에이전트 빠른 시작](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) 및 해당 [Microsoft Agent Framework Responses 샘플](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)을 따르세요. 프로젝트 권한, 모델 및 추적 필수 조건, 배포, 호출 및 정리 방법을 설명합니다. 로컬 프레임워크 에이전트와 배포된 에이전트의 차이는 다음을 참조하세요. [강의 16](../16-deploying-scalable-agents/README.md).

## 정리

더 이상 필요하지 않은 경우 직접 만든 데모 에이전트만 삭제하세요. 다른 강의나 학습자가 공유 프로젝트와 모델 배포를 사용하는 경우에는 그대로 두세요. SDK 하네스 샘플은 생성한 버전과 대화를 자동으로 삭제합니다.

## 추가 읽을거리

- [프롬프트 에이전트 만들기](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry의 프롬프트 에이전트](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [프롬프트 에이전트에서 Microsoft Copilot 하네스 사용 (미리 보기)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [호스팅 에이전트 배포](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry 역할 기반 액세스 제어](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->