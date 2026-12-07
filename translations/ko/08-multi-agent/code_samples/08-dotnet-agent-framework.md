# 🤝 엔터프라이즈 다중 에이전트 워크플로 시스템 (.NET)

## 📋 학습 목표

이 노트북은 Microsoft Foundry를 사용하는 .NET 환경에서 Microsoft Agent Framework로 정교한 엔터프라이즈급 다중 에이전트 시스템을 구축하는 방법을 보여줍니다 (Responses API). 구조화된 워크플로를 통해 함께 작업하는 여러 전문 에이전트를 조율하고, .NET의 엔터프라이즈 기능을 활용하여 프로덕션에 바로 사용할 수 있는 솔루션을 만드는 방법을 배웁니다.

**구축할 엔터프라이즈 다중 에이전트 기능:**
- 👥 **에이전트 협업**: 컴파일 시간 검증을 통한 형식 안전 에이전트 조정
- 🔄 **워크플로 오케스트레이션**: .NET의 비동기 패턴을 활용한 선언적 워크플로 정의
- 🎭 **역할 전문화**: 강력한 형식의 에이전트 성격과 전문 분야
- 🏢 **엔터프라이즈 통합**: 모니터링과 오류 처리를 갖춘 프로덕션용 패턴

## ⚙️ 필수 조건 및 설정

이 샘플의 에이전트는 프로세스 내에서 실행됩니다. 모델 추론을 위해 프로젝트의 Responses API를 호출하며, Foundry에 등록된 에이전트 버전은 아닙니다. 고정된 버전의 SDK 패키지는 일부 Responses 및 도구 형식을 실험적 기능으로 표시하며, 예제에서는 해당 진단을 명시적으로 허용합니다.

**개발 환경:**
- .NET 10 SDK 이상
- .NET 10을 지원하는 Visual Studio 또는 C# 확장 프로그램이 설치된 VS Code
- Responses를 지원하는 모델이 배포된 Microsoft Foundry 프로젝트; 다음을 사용하여 로그인하세요: `az login`

**필수 NuGet 패키지:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**환경 구성** (셸 변수 또는 추적되지 않는 `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## 코드 샘플

이 강의의 실행 가능한 전체 코드는 함께 제공되는 C# 파일에서 확인할 수 있습니다: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

샘플을 실행하려면:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

또는 .NET CLI 사용:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## 이 샘플에서 보여주는 내용

이 다중 에이전트 워크플로 시스템은 두 전문 에이전트를 사용하여 호텔 여행 추천 서비스를 만듭니다:

1. **FrontDesk 에이전트**: 활동과 장소를 추천하는 여행 에이전트
2. **Concierge 에이전트**: 관광객 위주가 아닌 현지의 진정한 경험을 제공하도록 추천 내용을 검토합니다

에이전트는 다음과 같은 워크플로에서 함께 작업합니다:
- FrontDesk 에이전트가 최초 여행 요청을 받습니다
- Concierge 에이전트가 추천 내용을 검토하고 개선합니다
- 워크플로가 응답을 실시간으로 스트리밍합니다

## 핵심 개념

### 에이전트 조정
이 샘플은 Microsoft Agent Framework를 사용하여 컴파일 시간 검증을 통해 형식 안전하게 에이전트를 조정하는 방법을 보여줍니다.

### 워크플로 오케스트레이션
.NET의 비동기 패턴을 활용한 선언적 워크플로 정의를 사용하여 여러 에이전트를 파이프라인으로 연결합니다.

### 응답 스트리밍
비동기 열거형과 이벤트 기반 아키텍처를 사용하여 에이전트 응답의 실시간 스트리밍을 구현합니다.

### 엔터프라이즈 통합
다음과 같은 프로덕션용 패턴을 보여줍니다:
- 환경 변수 구성
- 안전한 자격 증명 관리
- 오류 처리
- 비동기 이벤트 처리

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->