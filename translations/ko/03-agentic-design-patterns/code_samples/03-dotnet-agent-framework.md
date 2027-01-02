# 🎨 Microsoft Foundry를 사용한 에이전틱 디자인 패턴 (Responses API) (.NET)

## 📋 학습 목표

이 예제에서는 Microsoft Foundry의 (Responses API) 와 통합해 .NET에서 Microsoft Agent Framework로 지능형 에이전트를 구축하는 엔터프라이즈급 디자인 패턴을 살펴봅니다. 에이전트를 프로덕션 환경에 바로 적용할 수 있고, 유지 관리와 확장이 쉽도록 하는 전문적인 패턴과 아키텍처 접근 방식을 알아봅니다.

### 엔터프라이즈 디자인 패턴

- 🏭 **팩토리 패턴**: 의존성 주입을 사용한 표준화된 에이전트 생성
- 🔧 **빌더 패턴**: 유창한 에이전트 구성 및 설정
- 🧵 **스레드 안전 패턴**: 동시 대화 관리
- 📋 **리포지토리 패턴**: 체계적인 도구 및 기능 관리

## 🎯 .NET에 특화된 아키텍처 이점

### 엔터프라이즈 기능

- **강력한 형식 지정**: 컴파일 시 유효성 검사 및 IntelliSense 지원
- **의존성 주입**: 기본 제공 DI 컨테이너 통합
- **구성 관리**: IConfiguration 및 Options 패턴
- **비동기/대기**: 일류 비동기 프로그래밍 지원

### 프로덕션 환경에 적합한 패턴

- **로깅 통합**: ILogger 및 구조화된 로깅 지원
- **상태 검사**: 기본 제공 모니터링 및 진단
- **구성 유효성 검사**: 데이터 주석을 사용한 강력한 형식 지정
- **오류 처리**: 구조화된 예외 관리

## 🔧 기술 아키텍처

### .NET 핵심 구성 요소

- **Microsoft.Extensions.AI**: 통합 AI 서비스 추상화
- **Microsoft.Agents.AI**: 엔터프라이즈 에이전트 오케스트레이션 프레임워크
- **Microsoft Foundry (Responses API)**: 고성능 API 클라이언트 패턴
- **구성 시스템**: appsettings.json 및 환경 통합

### 디자인 패턴 구현

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ 시연된 엔터프라이즈 패턴

### 1. **생성 패턴**

- **에이전트 팩토리**: 일관된 구성을 적용하는 중앙 집중식 에이전트 생성
- **빌더 패턴**: 복잡한 에이전트 구성을 위한 유창한 API
- **싱글턴 패턴**: 공유 리소스 및 구성 관리
- **의존성 주입**: 느슨한 결합 및 테스트 용이성

### 2. **행동 패턴**

- **전략 패턴**: 교체 가능한 도구 실행 전략
- **명령 패턴**: 실행 취소 기능을 포함해 캡슐화된 에이전트 작업/다시 실행
- **옵서버 패턴**: 이벤트 기반 에이전트 수명 주기 관리
- **템플릿 메서드**: 표준화된 에이전트 실행 워크플로

### 3. **구조 패턴**

- **어댑터 패턴**: Microsoft Foundry (Responses API) 통합 계층
- **데코레이터 패턴**: 에이전트 기능 향상
- **파사드 패턴**: 간소화된 에이전트 상호 작용 인터페이스
- **프록시 패턴**: 성능 향상을 위한 지연 로드 및 캐싱

## 📚 .NET 디자인 원칙

### SOLID 원칙

- **단일 책임**: 각 구성 요소에는 명확한 목적이 하나씩 있습니다
- **개방/폐쇄**: 수정 없이 확장 가능
- **리스코프 치환**: 인터페이스 기반 도구 구현
- **인터페이스 분리**: 목적이 명확하고 응집력 있는 인터페이스
- **의존성 역전**: 구체적인 구현이 아닌 추상화에 의존

### 클린 아키텍처

- **도메인 계층**: 핵심 에이전트 및 도구 추상화
- **애플리케이션 계층**: 에이전트 오케스트레이션 및 워크플로
- **인프라 계층**: Microsoft Foundry (Responses API) 통합 및 외부 서비스
- **프레젠테이션 계층**: 사용자 상호 작용 및 응답 형식 지정

## 🔒 엔터프라이즈 고려 사항

### 보안

- **자격 증명 관리**: IConfiguration을 사용한 안전한 API 키 처리
- **입력 유효성 검사**: 강력한 형식 지정 및 데이터 주석 유효성 검사
- **출력 정제**: 안전한 응답 처리 및 필터링
- **감사 로깅**: 포괄적인 작업 추적

### 성능

- **비동기 패턴**: 비차단 I/O 작업
- **연결 풀링**: 효율적인 HTTP 클라이언트 관리
- <strong>캐싱</strong>: 성능 향상을 위한 응답 캐싱
- **리소스 관리**: 적절한 해제 및 정리 패턴

### 확장성

- **스레드 안전성**: 동시 에이전트 실행 지원
- **리소스 풀링**: 효율적인 리소스 활용
- **부하 관리**: 속도 제한 및 백프레셔 처리
- <strong>모니터링</strong>: 성능 메트릭 및 상태 검사

## 🚀 프로덕션 배포

- **구성 관리**: 환경별 설정
- **로깅 전략**: 상관 관계 ID를 포함한 구조화된 로깅
- **오류 처리**: 적절한 복구를 포함한 전역 예외 처리
- <strong>모니터링</strong>: Application Insights 및 성능 카운터
- <strong>테스트</strong>: 단위 테스트, 통합 테스트 및 부하 테스트 패턴

.NET으로 엔터프라이즈급 지능형 에이전트를 구축할 준비가 되셨나요? 견고한 아키텍처를 함께 설계해 보세요! 🏢✨

## 🚀 시작하기

이 샘플의 에이전트는 프로세스 내에서 실행됩니다. 모델 추론에는 프로젝트의 Responses API를 호출하며, Foundry에 등록된 에이전트 버전이 아닙니다. 고정된 SDK 패키지 중 일부 Responses 및 도구 형식은 실험적 기능으로 표시되어 있습니다. 예제에서는 이러한 진단을 명시적으로 허용합니다.

### 필수 조건

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 이상
- Microsoft Foundry 프로젝트 및 Responses를 지원하는 모델 배포가 포함된 [Azure 구독](https://azure.microsoft.com/free/) 이 필요합니다
- 그리고 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 다음 명령으로 로그인합니다: `az login`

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

코드 예제를 실행하려면

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

또는 dotnet CLI를 사용하려면:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

전체 코드는 [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) 에서 확인하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->