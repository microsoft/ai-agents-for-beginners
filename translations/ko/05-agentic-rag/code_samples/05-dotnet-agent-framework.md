# 🔍 Microsoft Foundry를 활용한 엔터프라이즈 RAG (.NET)

## 📋 학습 목표

Microsoft Agent Framework와 버전이 지정된 Microsoft Foundry 에이전트를 사용하여 제공된 `document.md`.

- 문서를 업로드하고 벡터 저장소에서 인덱싱이 완료될 때까지 기다립니다.
- 해당 저장소로 범위가 제한된 File Search 도구를 에이전트에 제공합니다.
- 출처가 표시된 답변을 요청합니다. 관련 없는 질문도 해 보고 에이전트가 거부하라는 지침을 따르는지 확인합니다.
- 실습이 끝나면 업로드한 파일, 저장소, 에이전트 버전을 제거합니다.

## 🎯 엔터프라이즈 RAG 아키텍처

### 핵심 엔터프라이즈 구성 요소
- **Microsoft Foundry**: 보안 및 규정 준수 기능을 갖춘 관리형 엔터프라이즈 AI 플랫폼
- **버전이 지정된 에이전트**: 선언형 Foundry 에이전트 정의를 통해 File Search를 이번 실행의 벡터 저장소에 연결합니다.
- **벡터 저장소 관리**: 엔터프라이즈급 문서 인덱싱 및 검색
- **ID 통합**: Microsoft Entra ID 인증 및 역할 기반 액세스 제어

### .NET 엔터프라이즈 이점
- **형식 안전성**: RAG 작업 및 데이터 구조에 대한 컴파일 시점 유효성 검사
- **비동기 성능**: 문서 처리 및 검색 작업의 비차단 실행
- **메모리 관리**: 대규모 문서 컬렉션을 위한 효율적인 리소스 사용
- **통합 패턴**: 종속성 주입을 통한 Azure 서비스 네이티브 통합

## 🏗️ 기술 아키텍처

### 엔터프라이즈 RAG 파이프라인
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### 핵심 .NET 구성 요소
- **Azure.AI.Projects**: 버전이 지정된 에이전트를 만들고 프로젝트 범위의 파일, 벡터 저장소 및 Responses 클라이언트를 가져옵니다.
- **Azure.Identity**: 다음을 사용합니다 `AzureCliCredential` 이후에 `az login`.
- **Microsoft Agent Framework**: 버전에 바인딩된 Responses 클라이언트를 어댑터로 변환하고 질문을 `AIAgent` 에서 질문합니다 `AgentSession`.

## 🔧 엔터프라이즈 기능 및 이점

보안, 확장 및 배포 관련 섹션에서는 이 샘플을 확장할 때 고려할 사항을 설명하며, 데모에 구현된 제어 기능을 설명하는 것은 아닙니다.

### 보안 및 규정 준수
- **Microsoft Entra ID 통합**: 엔터프라이즈 ID 관리 및 인증
- **역할 기반 액세스**: 문서 액세스 및 작업에 대한 세분화된 권한
- **데이터 보호**: 민감한 문서의 저장 및 전송 중 암호화
- **감사 로깅**: 규정 준수 요건에 맞춘 포괄적인 활동 추적

### 성능 및 확장성
- **연결 풀링**: 효율적인 Azure 서비스 연결 관리
- **비동기 처리**: 고처리량 시나리오를 위한 비차단 작업
- **캐싱 전략**: 자주 액세스하는 문서를 위한 지능형 캐싱
- **로드 밸런싱**: 대규모 배포를 위한 분산 처리

### 관리 및 모니터링
- **상태 검사**: RAG 시스템 구성 요소를 위한 기본 제공 모니터링
- **성능 메트릭**: 검색 품질 및 응답 시간에 관한 상세 분석
- **오류 처리**: 재시도 정책을 포함한 포괄적인 예외 관리
- **구성 관리**: 유효성 검사를 포함한 환경별 설정

## ⚙️ 사전 요구 사항 및 설정

다음 위치에서 실행합니다 `05-agentic-rag/code_samples` 가 확인되도록 `document.md` 을 해석하려면 C# (.NET Interactive) 커널을 노트북에 사용합니다. 고정된 SDK 패키지의 일부 Responses 및 도구 형식은 실험적 상태로 표시되므로, 예제에서는 해당 진단을 명시적으로 허용합니다.

**개발 환경:**
- .NET 10 SDK 이상
- .NET 10을 지원하는 Visual Studio 또는 C가 포함된 VS Code# 확장
- Microsoft Foundry 액세스 권한이 있는 Azure 구독

**필수 NuGet 패키지:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**환경 및 권한:** 다음을 사용하여 로그인합니다 `az login`. 사용자의 ID에는 에이전트 버전을 만들고 File Search를 사용할 수 있도록 프로젝트에 **Foundry User** 역할이 필요합니다. 다음을 참조하세요 [과정 설정](../../00-course-setup/README.md) 프로젝트 액세스 권한을 확인합니다. 이러한 셸 변수를 설정하거나 추적되지 않는 파일에 저장합니다 `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

배포에서 Responses 및 File Search를 지원해야 합니다. 앱은 제공된 파일만 업로드하고 `document.md`에서 인덱싱을 기다린 다음 자신이 만든 버전을 쿼리합니다. 앱은 해당 버전, 벡터 저장소 및 업로드한 파일을 삭제하려고 시도합니다 `finally`. 실행이 중단되면 프로젝트에 남은 항목이 있는지 확인합니다.

## 📊 엔터프라이즈 RAG 패턴

### 문서 관리 패턴
- **일괄 업로드**: 대규모 문서 컬렉션의 효율적인 처리
- **증분 업데이트**: 문서의 실시간 추가 및 수정
- **버전 관리**: 문서 버전 관리 및 변경 내용 추적
- **메타데이터 관리**: 풍부한 문서 속성 및 분류 체계

### 검색 및 검색 결과 가져오기 패턴
- **하이브리드 검색**: 최적의 결과를 위한 시맨틱 검색과 키워드 검색의 결합
- **패싯 검색**: 다차원 필터링 및 분류
- **관련성 조정**: 도메인별 요구에 맞춘 사용자 지정 점수 알고리즘
- **결과 순위 지정**: 비즈니스 로직 통합을 통한 고급 순위 지정

### 보안 패턴
- **문서 수준 보안**: 문서별 세분화된 액세스 제어
- **데이터 분류**: 자동 민감도 레이블 지정 및 보호
- **감사 추적**: 모든 RAG 작업의 포괄적인 로깅
- **개인 정보 보호**: 개인 식별 정보(PII) 탐지 및 삭제 기능

## 🔒 엔터프라이즈 보안 기능

### 인증 및 권한 부여
`AIProjectClient` 는 Azure CLI ID를 사용합니다. 에이전트를 만들거나 업로드한 파일을 읽을 수 있는 사용자는 프롬프트의 지침이 아니라 프로젝트 역할 할당으로 제어됩니다.

### 데이터 보호
- <strong>암호화</strong>: 문서 및 검색 인덱스의 종단 간 암호화
- **액세스 제어**: 사용자 및 그룹 권한을 위한 Microsoft Entra ID 통합
- **데이터 상주**: 규정 준수를 위한 지리적 데이터 위치 제어
- **백업 및 복구**: 자동화된 백업 및 재해 복구 기능

## 📈 성능 최적화

### 비동기 처리 패턴
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### 메모리 관리
- **스트리밍 처리**: 메모리 문제 없이 대용량 문서 처리
- **리소스 풀링**: 비용이 많이 드는 리소스의 효율적인 재사용
- **가비지 컬렉션**: 최적화된 메모리 할당 패턴
- **연결 관리**: 적절한 Azure 서비스 연결 수명 주기 관리

### 캐싱 전략
- **쿼리 캐싱**: 자주 실행되는 검색 캐싱
- **문서 캐싱**: 자주 사용되는 문서를 위한 인메모리 캐싱
- **인덱스 캐싱**: 최적화된 벡터 인덱스 캐싱
- **결과 캐싱**: 생성된 응답의 지능형 캐싱

## 📊 엔터프라이즈 사용 사례

### 지식 관리
- **기업 위키**: 회사 지식 기반 전체에서 지능형 검색
- **정책 및 절차**: 자동화된 규정 준수 및 절차 안내
- **교육 자료**: 지능형 학습 및 개발 지원
- **연구 데이터베이스**: 학술 논문 및 연구 논문 분석 시스템

### 고객 지원
- **지원 지식 기반**: 자동화된 고객 서비스 응답
- **제품 문서**: 지능형 제품 정보 검색
- **문제 해결 가이드**: 맥락에 맞는 문제 해결 지원
- **FAQ 시스템**: 문서 컬렉션에서 동적 FAQ 생성

### 규정 준수
- **법률 문서 분석**: 계약서 및 법률 문서 인텔리전스
- **규정 준수 모니터링**: 자동화된 규정 준수 확인
- **위험 평가**: 문서 기반 위험 분석 및 보고
- **감사 지원**: 감사를 위한 지능형 문서 검색

## 🚀 프로덕션 배포

### 모니터링 및 관찰 가능성
- **Application Insights**: 상세한 원격 분석 및 성능 모니터링
- **사용자 지정 메트릭**: 비즈니스별 KPI 추적 및 경고
- **분산 추적**: 서비스 전반의 엔드투엔드 요청 추적
- **상태 대시보드**: 시스템 상태 및 성능을 실시간으로 시각화

### 확장성 및 안정성
- **자동 확장**: 부하 및 성능 메트릭에 기반한 자동 확장
- <strong>고가용성</strong>: 장애 조치 기능을 갖춘 다중 지역 배포
- **부하 테스트**: 엔터프라이즈 부하 조건에서의 성능 검증
- **재해 복구**: 자동화된 백업 및 복구 절차

민감한 문서를 대규모로 처리할 수 있는 엔터프라이즈급 RAG 시스템을 구축할 준비가 되셨나요? 엔터프라이즈를 위한 지능형 지식 시스템을 설계해 보세요! 🏢📖✨

## 코드 구현

[노트북 버전](./05-dotnet-agent-framework.ipynb) · [파일 기반 앱](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

예제를 실행하려면 다음을 수행합니다:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

또는 `dotnet run` 을 바로 사용합니다:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

이 코드에서는 다음을 보여 줍니다:

1. **패키지 설치**: Azure AI Agents에 필요한 NuGet 패키지 설치
2. **환경 구성**: Microsoft Foundry 엔드포인트 및 모델 설정 로드
3. **문서 업로드**: RAG 처리를 위한 문서 업로드
4. **벡터 저장소 만들기**: 시맨틱 검색을 위한 벡터 저장소 만들기
5. **에이전트 구성**: 파일 검색 기능을 갖춘 AI 에이전트 설정
6. **쿼리 실행**: 업로드한 문서에 대한 쿼리 실행

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->