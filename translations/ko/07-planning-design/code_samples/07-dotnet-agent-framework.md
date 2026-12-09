# 🎯 Microsoft Foundry를 활용한 계획 수립 및 설계 패턴 (Responses API) (.NET)

## 📋 학습 목표

이 노트북에서는 Microsoft Foundry와 .NET의 Microsoft Agent Framework를 사용해 지능형 에이전트를 구축하는 엔터프라이즈급 계획 수립 및 설계 패턴을 보여 줍니다 (Responses API). 복잡한 문제를 세분화하고, 여러 단계로 구성된 솔루션을 계획하며, .NET의 엔터프라이즈 기능으로 정교한 워크플로를 실행하는 에이전트를 만드는 방법을 배웁니다.

## ⚙️ 사전 요구 사항 및 설정

이 샘플의 에이전트는 프로세스 내에서 실행됩니다. 모델 추론에는 프로젝트 Responses API를 호출하며, Foundry에 등록된 에이전트 버전은 아닙니다. 고정된 SDK 패키지에서 일부 Responses 및 도구 유형은 실험적 상태로 표시되어 있습니다. 예제에서는 해당 진단에 명시적으로 동의합니다.

**개발 환경:**
- .NET 10 SDK 이상
- Visual Studio(.NET 10 지원) 또는 VS Code용 C# 확장 프로그램
- Microsoft Foundry 프로젝트와 Responses를 지원하는 모델 배포가 포함된 Azure 구독
- Azure CLI — 다음 명령으로 로그인합니다 `az login`

**필수 종속성:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**환경 구성 (.env 파일):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## 코드 실행

이 강의에는 .NET 단일 파일 앱 구현이 포함되어 있습니다. 실행하려면 다음을 수행합니다:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

또는 dotnet run 명령을 사용합니다:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## 코드 구현

전체 구현은 다음에 있습니다 `07-dotnet-agent-framework.cs`, 다음을 보여 줍니다:

- DotNetEnv를 사용한 환경 구성 로드
- Microsoft Foundry 클라이언트 구성 및 다음을 사용한 AI 에이전트 생성 `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- 구조화된 데이터 모델 정의 (Plan 및 TravelPlan) 과 JSON 직렬화
- JSON 스키마를 사용해 구조화된 출력을 생성하는 AI 에이전트 만들기
- 형식 안전 응답으로 계획 요청 실행

## 핵심 개념

### 형식 안전 모델을 사용한 구조화된 계획 수립

에이전트는 C# 클래스를 사용하여 계획 출력의 구조를 정의합니다:

```csharp
public class Plan
{
    [JsonPropertyName("assigned_agent")]
    public string? Assigned_agent { get; set; }

    [JsonPropertyName("task_details")]
    public string? Task_details { get; set; }
}

public class TravelPlan
{
    [JsonPropertyName("main_task")]
    public string? Main_task { get; set; }

    [JsonPropertyName("subtasks")]
    public IList<Plan> Subtasks { get; set; }
}
```

### 구조화된 출력을 위한 JSON 스키마

에이전트는 TravelPlan 스키마와 일치하는 응답을 반환하도록 구성됩니다:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan), inferenceOptions: new()
            {
                TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
            }),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### 계획 에이전트 지침

플래너는 다음을 통해 라우팅 지침을 전달받고 `ChatOptions.Instructions` 이를 사용해 아래에 나열된 에이전트에 하위 작업을 할당합니다.

- FlightBooking: 항공편 예약 및 항공편 정보 제공
- HotelBooking: 호텔 예약 및 호텔 정보 제공
- CarRental: 자동차 예약 및 렌터카 정보 제공
- ActivitiesBooking: 액티비티 예약 및 액티비티 정보 제공
- DestinationInfo: 여행지 정보 제공
- DefaultAgent: 일반 요청 처리

## 예상 출력

여행 계획 요청으로 에이전트를 실행하면 요청을 분석하고, TravelPlan 스키마를 따르는 JSON 형식으로 적절한 작업을 전문 에이전트에 할당한 구조화된 계획을 생성합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->