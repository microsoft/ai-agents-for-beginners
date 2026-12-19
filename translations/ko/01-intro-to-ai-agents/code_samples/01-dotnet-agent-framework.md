# 🌍 Microsoft Agent Framework를 활용한 AI 여행 에이전트 (.NET)

## 📋 시나리오 개요

이 예제에서는 Microsoft Agent Framework for .NET을 사용해 지능형 여행 계획 에이전트를 만드는 방법을 보여줍니다. 에이전트는 전 세계의 무작위 여행지를 선택해 맞춤형 당일 여행 일정을 자동으로 생성할 수 있습니다.

### 주요 기능:

- 🎲 **무작위 여행지 선택**: 사용자 지정 도구를 사용해 휴가지 선택
- 🗺️ **지능형 여행 계획**: 상세한 일별 일정 생성
- 🔄 **실시간 스트리밍**: 즉시 응답과 스트리밍 응답 모두 지원
- 🛠️ **사용자 지정 도구 통합**: 에이전트 기능을 확장하는 방법을 보여 줌

## 🔧 기술 아키텍처

### 핵심 기술

- **Microsoft Agent Framework**: .NET에서 AI 에이전트를 개발하기 위한 최신 구현
- **Microsoft Foundry (Responses API)**: 모델 추론에 Microsoft Foundry Responses API 사용
- **Azure Identity**: 안전한 로그인에 사용 `AzureCliCredential` (`az login`)
- **보안 구성**: 환경 변수를 기반으로 엔드포인트 관리

### 주요 구성 요소

1. **AIAgent**: 대화 흐름을 처리하는 기본 에이전트 오케스트레이터
2. **사용자 지정 도구**: `GetRandomDestination()` 에이전트에서 사용할 수 있는 함수
3. **Responses 클라이언트**: Microsoft Foundry Responses 기반 대화 인터페이스
4. **스트리밍 지원**: 실시간 응답 생성 기능

### 통합 패턴

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 시작하기

이 샘플의 에이전트는 프로세스 내에서 실행됩니다. 모델 추론을 위해 프로젝트의 Responses API를 호출하며, Foundry에 등록된 에이전트 버전은 아닙니다. 고정된 SDK 패키지에서 일부 Responses 및 도구 형식은 실험적 기능으로 표시되므로, 예제에서는 해당 진단을 명시적으로 허용합니다.

### 사전 요구 사항

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 이상
- 다음 [Azure 구독](https://azure.microsoft.com/free/) 이 필요하며, Microsoft Foundry 프로젝트와 Responses를 지원하는 모델 배포가 포함되어야 합니다
- 다음 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 다음 명령으로 로그인: `az login`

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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

또는 dotnet CLI를 사용하는 경우:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

전체 코드는 [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) 에서 확인하세요.

## 🎓 핵심 요점

1. **에이전트 아키텍처**: Microsoft Agent Framework는 .NET에서 AI 에이전트를 빌드할 수 있도록 깔끔하고 형식 안전성이 높은 접근 방식을 제공합니다
2. **도구 통합**: 다음 특성으로 데코레이트된 함수는 `[Description]` 에이전트가 사용할 수 있는 도구가 됩니다
3. **구성 관리**: 환경 변수와 안전한 자격 증명 처리는 .NET 모범 사례를 따릅니다
4. **Microsoft Foundry Responses API**: 에이전트는 Azure.AI.Projects SDK를 통해 Microsoft Foundry Responses API를 사용합니다

## 🔗 추가 리소스

- [Microsoft Agent Framework 설명서](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET 단일 파일 앱](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->