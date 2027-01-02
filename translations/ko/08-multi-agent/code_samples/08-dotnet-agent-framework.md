# 🤝 엔터프라이즈 멀티 에이전트 워크플로 시스템 (.NET)

## 📋 학습 목표

이 노트북에서는 Microsoft Agent Framework와 Microsoft Foundry를 사용해 .NET에서 엔터프라이즈급 멀티 에이전트 시스템을 구축하는 방법을 보여 줍니다 (Responses API). 구조화된 워크플로를 통해 여러 전문 에이전트가 함께 작업하도록 조율하고, .NET의 엔터프라이즈 기능을 활용해 프로덕션 환경에 바로 적용할 수 있는 솔루션을 만드는 방법을 배웁니다.

**구현할 엔터프라이즈 멀티 에이전트 기능:**
- 👥 **에이전트 협업**: 컴파일 시간 검증을 지원하는 형식 안전 에이전트 조정
- 🔄 **워크플로 오케스트레이션**: .NET의 비동기 패턴을 사용한 선언적 워크플로 정의
- 🎭 **역할 전문화**: 강력한 형식 지정으로 정의하는 에이전트의 성격 및 전문 분야
- 🏢 **엔터프라이즈 통합**: 모니터링 및 오류 처리를 포함한 프로덕션 준비 패턴

## ⚙️ 사전 요구 사항 및 설정

이 샘플의 에이전트는 프로세스 내에서 실행됩니다. 모델 추론에는 프로젝트 Responses API를 호출하며, Foundry에 등록된 에이전트 버전이 아닙니다. 고정된 SDK 패키지의 일부 Responses 및 도구 형식은 실험적 기능으로 표시되어 있으며, 예제에서는 해당 진단을 명시적으로 허용합니다.

**개발 환경:**
- .NET 10 SDK 이상
- .NET 10을 지원하는 Visual Studio 또는 C가 포함된 VS Code# 확장
- Responses를 지원하는 모델 배포가 포함된 Microsoft Foundry 프로젝트. 다음으로 로그인하세요 `az login`

**필수 NuGet 패키지:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**환경 구성** (셸 변수 또는 버전 관리 대상에서 제외된 `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## 코드 샘플

이 강의의 전체 작동 코드는 함께 제공되는 C# 파일: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

샘플을 실행하려면 다음을 수행하세요:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

또는 .NET CLI를 사용하세요:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## 이 샘플의 내용

이 멀티 에이전트 워크플로 시스템은 두 개의 전문 에이전트를 사용해 호텔 여행 추천 서비스를 만듭니다:

1. **FrontDesk 에이전트**: 액티비티 및 장소를 추천하는 여행 에이전트
2. **Concierge 에이전트**: 추천 내용을 검토해 진정성 있고 관광객 위주가 아닌 경험을 제공하는지 확인합니다

에이전트는 다음과 같은 워크플로에서 함께 작업합니다:
- FrontDesk 에이전트가 초기 여행 요청을 받습니다
- Concierge 에이전트가 추천 내용을 검토하고 다듬습니다
- 워크플로가 실시간으로 응답을 스트리밍합니다

## 핵심 개념

### 에이전트 조정
이 샘플은 컴파일 시간 검증을 지원하는 Microsoft Agent Framework를 사용해 형식 안전한 에이전트 조정을 보여 줍니다.

### 워크플로 오케스트레이션
.NET의 비동기 패턴을 사용한 선언적 워크플로 정의로 여러 에이전트를 파이프라인에 연결합니다.

### 응답 스트리밍
비동기 열거 가능 항목과 이벤트 기반 아키텍처를 사용해 에이전트 응답을 실시간으로 스트리밍합니다.

### 엔터프라이즈 통합
다음과 같은 프로덕션 준비 패턴을 보여 줍니다:
- 환경 변수 구성
- 보안 자격 증명 관리
- 오류 처리
- 비동기 이벤트 처리

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->