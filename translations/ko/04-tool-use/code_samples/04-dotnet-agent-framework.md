# 🛠️ Microsoft Foundry(Responses API)를 사용한 고급 도구 활용(.NET)

## 📋 학습 목표

이 노트북에서는 Microsoft Foundry(Responses API)와 함께 .NET의 Microsoft Agent Framework를 사용하여 엔터프라이즈급 도구 통합 패턴을 살펴봅니다. C#의 강력한 형식 지정과 .NET의 엔터프라이즈 기능을 활용해 여러 전문 도구를 갖춘 정교한 에이전트를 만드는 방법을 배웁니다.

### 익히게 될 고급 도구 기능

- 🔧 **다중 도구 아키텍처**: 여러 전문 기능을 갖춘 에이전트 구축
- 🎯 **형식 안전 도구 실행**: C#의 컴파일 타임 유효성 검사를 활용
- 📊 **엔터프라이즈 도구 패턴**: 프로덕션 환경에 적합한 도구 설계 및 오류 처리
- 🔗 **도구 구성**: 복잡한 비즈니스 워크플로를 위해 도구 결합

## 🎯 .NET 도구 아키텍처의 이점

### 엔터프라이즈 도구 기능

- **컴파일 타임 유효성 검사**: 강력한 형식 지정을 통해 도구 매개 변수의 정확성 보장
- **종속성 주입**: 도구 관리를 위한 IoC 컨테이너 통합
- **비동기/대기 패턴**: 적절한 리소스 관리를 통한 논블로킹 도구 실행
- **구조화된 로깅**: 도구 실행 모니터링을 위한 기본 제공 로깅 통합

### 프로덕션 환경에 적합한 패턴

- **예외 처리**: 형식화된 예외를 통한 포괄적인 오류 관리
- **리소스 관리**: 적절한 해제 패턴 및 메모리 관리
- **성능 모니터링**: 기본 제공 메트릭 및 성능 카운터
- **구성 관리**: 유효성 검사를 포함한 형식 안전 구성

## 🔧 기술 아키텍처

### 핵심 .NET 도구 구성 요소

- **Microsoft.Extensions.AI**: 통합 도구 추상화 계층
- **Microsoft.Agents.AI**: 엔터프라이즈급 도구 오케스트레이션
- **Microsoft Foundry(Responses API)**: 연결 풀링을 지원하는 고성능 API 클라이언트

### 도구 실행 파이프라인

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ 도구 범주 및 패턴

### 1. **데이터 처리 도구**

- **입력 유효성 검사**: 데이터 주석을 사용한 강력한 형식 지정
- **변환 작업**: 형식 안전 데이터 변환 및 서식 지정
- **비즈니스 로직**: 도메인별 계산 및 분석 도구
- **출력 서식 지정**: 구조화된 응답 생성

### 2. **통합 도구** 

- **API 커넥터**: HttpClient를 사용한 RESTful 서비스 통합
- **데이터베이스 도구**: 데이터 액세스를 위한 Entity Framework 통합
- **파일 작업**: 유효성 검사를 포함한 안전한 파일 시스템 작업
- **외부 서비스**: 타사 서비스 통합 패턴

### 3. **유틸리티 도구**

- **텍스트 처리**: 문자열 조작 및 서식 지정 유틸리티
- **날짜/시간 작업**: 문화권을 고려한 날짜/시간 계산
- **수학 도구**: 정밀 계산 및 통계 작업
- **유효성 검사 도구**: 비즈니스 규칙 유효성 검사 및 데이터 확인

.NET에서 강력하고 형식 안전한 도구 기능을 갖춘 엔터프라이즈급 에이전트를 만들 준비가 되셨나요? 전문가 수준의 솔루션을 설계해 봅시다! 🏢⚡

## 🚀 시작하기

이 샘플의 에이전트는 프로세스 내에서 실행됩니다. 모델 추론을 위해 프로젝트 Responses API를 호출하며, Foundry에 등록된 에이전트 버전이 아닙니다. 고정된 SDK 패키지에서는 일부 Responses 및 도구 형식이 실험적이라고 표시되므로, 예제에서는 해당 진단을 명시적으로 허용합니다.

### 사전 요구 사항

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 이상
- Microsoft Foundry 프로젝트 및 Responses를 지원하는 모델 배포가 포함된 [Azure 구독](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login`을 사용하여 로그인

### 필수 환경 변수

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### 샘플 코드

코드 예제를 실행하려면 다음을 수행합니다.

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

또는 dotnet CLI를 사용합니다.

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

전체 코드는 [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs)을 참조하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->