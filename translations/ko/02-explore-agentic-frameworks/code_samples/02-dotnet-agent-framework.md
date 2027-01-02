# 🔍 Microsoft Agent Framework 살펴보기 - 기본 에이전트 (.NET)

## 📋 학습 목표

이 예제에서는 .NET의 기본 에이전트 구현을 통해 Microsoft Agent Framework의 핵심 개념을 살펴봅니다. 핵심 에이전트 패턴을 배우고 C#을 사용해 지능형 에이전트가 내부적으로 작동하는 방식을 이해합니다.# 와 .NET 생태계.

### 살펴볼 내용

- 🏗️ **에이전트 아키텍처**: .NET에서 AI 에이전트의 기본 구조 이해
- 🛠️ **도구 통합**: 에이전트가 외부 함수를 사용해 기능을 확장하는 방법  
- 💬 **대화 흐름**: 세션 관리를 통해 여러 차례에 걸친 대화와 컨텍스트 관리
- 🔧 **구성 패턴**: .NET에서 에이전트를 설정하고 관리하는 모범 사례

## 🎯 다룰 핵심 개념

### 에이전트 기반 프레임워크 원칙

- <strong>자율성</strong>: .NET AI 추상화를 사용해 에이전트가 독립적으로 결정을 내리는 방식
- <strong>반응성</strong>: 환경 변화와 사용자 입력에 대응
- <strong>주도성</strong>: 목표와 컨텍스트를 바탕으로 주도적으로 행동
- **사회적 능력**: 에이전트 세션을 통해 자연어로 상호작용

### 기술 구성 요소

- **AIAgent**: 핵심 에이전트 오케스트레이션 및 대화 관리 (.NET)
- **도구 함수**: C#을 사용해 에이전트 기능 확장# 메서드 및 특성
- **Microsoft Foundry 통합**: Microsoft Foundry Responses API를 통해 언어 모델 활용
- **보안 구성**: 환경 기반 엔드포인트 관리

## 🔧 기술 스택

### 핵심 기술

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) 통합
- Azure.AI.Projects 클라이언트 패턴
- 프로세스 환경에서 가져오는 환경 기반 구성

### 에이전트 기능

- 자연어 이해 및 생성
- C#을 사용한 함수 호출 및 도구 사용# 특성
- 대화 세션을 통한 컨텍스트 인식 응답
- 종속성 주입 패턴을 활용한 확장 가능한 아키텍처

## 📚 프레임워크 비교

이 예제에서는 Microsoft Agent Framework 방식과 다른 에이전트 기반 프레임워크를 비교해 보여 줍니다.

| 기능 | Microsoft Agent Framework | 기타 프레임워크 |
|---------|-------------------------|------------------|
| <strong>통합</strong> | Microsoft 생태계에 기본 통합 | 호환성은 다양함 |
| <strong>간결성</strong> | 깔끔하고 직관적인 API | 설정이 복잡한 경우가 많음 |
| <strong>확장성</strong> | 간편한 도구 통합 | 프레임워크에 따라 다름 |
| **엔터프라이즈 지원** | 프로덕션용으로 설계 | 프레임워크에 따라 다름 |

## 🚀 시작하기

이 샘플의 에이전트는 프로세스 내에서 실행됩니다. 모델 추론에는 프로젝트 Responses API를 호출하며, Foundry에 등록된 에이전트 버전은 아닙니다. 고정된 SDK 패키지의 일부 Responses 및 도구 유형은 실험적 상태로 표시되어 있습니다. 예제에서는 해당 진단을 명시적으로 허용합니다.

### 필수 조건

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 이상
- 다음 [Azure 구독](https://azure.microsoft.com/free/) Microsoft Foundry 프로젝트 및 Responses를 지원하는 모델 배포가 포함된
- 다음 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 로그인하려면 `az login`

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

코드 예제를 실행하려면,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

또는 dotnet CLI를 사용하는 경우:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

참조하세요 [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) 전체 코드를 확인할 수 있습니다.

## 🎓 핵심 요점

1. **에이전트 아키텍처**: Microsoft Agent Framework는 .NET에서 AI 에이전트를 구축하기 위한 깔끔하고 형식 안전한 접근 방식을 제공합니다.
2. **도구 통합**: 다음 특성이 지정된 함수는 `[Description]` 특성을 통해 에이전트가 사용할 수 있는 도구가 됩니다.
3. **대화 컨텍스트**: 세션 관리를 통해 컨텍스트를 완전히 인식하는 다중 턴 대화가 가능합니다.
4. **구성 관리**: 환경 변수와 보안 자격 증명 처리는 .NET 모범 사례를 따릅니다.
5. **Microsoft Foundry Responses API**: 에이전트는 Azure.AI.Projects SDK를 통해 Microsoft Foundry Responses API를 사용합니다.

## 🔗 추가 리소스

- [Microsoft Agent Framework 문서](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET 단일 파일 앱](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->