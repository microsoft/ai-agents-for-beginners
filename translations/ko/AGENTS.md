# AGENTS.md

## 프로젝트 개요

이 저장소에는 AI 에이전트 구축에 필요한 모든 내용을 가르치는 종합 교육 과정인 "초보자를 위한 AI 에이전트"가 포함되어 있습니다. 이 과정은 총 18개 강의로 구성되어 있으며 (00~18로 번호가 매겨져 있고) 기초, 설계 패턴, 프레임워크, 프로덕션 배포, 로컬/온디바이스 에이전트, AI 에이전트 보안을 다룹니다.

**주요 기술:**
- Python 3.12 이상
- 대화형 학습을 위한 Jupyter 노트북
- AI 프레임워크: Microsoft Agent Framework (MAF)
- 클라우드 플랫폼: Microsoft Foundry 및 Microsoft Foundry Agent Service

**아키텍처:**
- 강의 기반 구조 (00~18 디렉터리)
- 각 강의에는 README 문서, 코드 샘플, (Jupyter 노트북)및 이미지가 포함됩니다
- 자동 번역 시스템을 통한 다국어 지원
- 강의 전반에 걸친 Python 노트북. 클라우드 예제에는 주로 Microsoft Agent Framework를 사용하며, 공급자별 예제와 로컬 런타임 예외가 있습니다

## 설정 명령

### 사전 요구 사항
- Python 3.12 이상
- Azure 구독 (Microsoft Foundry용)
- Azure CLI를 설치하고 인증 완료 (`az login`)

### 초기 설정

1. **저장소 복제 또는 포크:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python 가상 환경 생성 및 활성화:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **종속성 설치:**
   ```bash
   pip install -r requirements.txt
   ```

4. **환경 변수 설정:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### 필수 환경 변수

다음의 경우 **Microsoft Foundry** (필수):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry 프로젝트 엔드포인트
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - 모델 배포 이름 (예: gpt-5-mini)

다음의 경우 **강의 16의 선택적 검색 통합**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) 서비스 엔드포인트
- `AZURE_SEARCH_API_KEY` - 기존 인덱스의 쿼리 키. 강의 05 Python 노트북은 메모리 내 데이터를 사용합니다.

인증: 실행 `az login` 노트북을 실행하기 전에 (사용합니다 `AzureCliCredential`).

## 개발 워크플로

### Jupyter 노트북 실행

각 강의에는 다양한 프레임워크를 위한 Jupyter 노트북이 여러 개 포함되어 있습니다:

1. **Jupyter 시작:**
   ```bash
   jupyter notebook
   ```

2. **강의 디렉터리로 이동** (예: `01-intro-to-ai-agents/code_samples/`)

3. **노트북을 열고 실행:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Framework 사용 (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Framework 사용 (.NET)

### Microsoft Agent Framework 사용

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure 구독 필요
- 사용 `FoundryChatClient` 프로젝트 Responses API용; `as_agent()` 포털 리소스가 아니라 프로세스 내 에이전트를 생성합니다.
- 관측 기능이 기본 제공되는 프로덕션용
- 파일 패턴: `*-python-agent-framework.ipynb`

## 테스트 지침

이 저장소는 자동화된 테스트가 있는 프로덕션 코드가 아니라 예제 코드가 포함된 교육용 저장소입니다. 설정과 변경 사항을 확인하려면 다음을 수행하세요:

### 수동 테스트

1. **Python 환경 테스트:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **노트북 실행 테스트:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **환경 변수 확인:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### 개별 노트북 실행

Jupyter에서 노트북을 열고 셀을 순서대로 실행합니다. 각 노트북은 독립적으로 사용할 수 있으며 다음이 포함됩니다:
- 가져오기 구문
- 구성 로드
- 에이전트 구현 예제
- 마크다운 셀의 예상 출력

### 배포된 에이전트 스모크 테스트

에이전트를 Microsoft Foundry 호스팅 에이전트로 배포하는 강의의 경우 (01, 04, 05, 16)저장소에는 다음 경로에 스모크 테스트 카탈로그가 제공되며 `tests/` 이 카탈로그는 다음에서 실행됩니다 `.github/workflows/smoke-test.yml` 워크플로를 통해 [AI 스모크 테스트](https://github.com/marketplace/actions/ai-smoke-test) 작업. 이는 배포 후 수행하는 간단한 검사 단계로 (에이전트에 연결할 수 있고 기본적인 프롬프트 기대 사항을 따르는지 확인합니다.)강의 10과 16의 평가 파이프라인을 보완합니다. 다음을 참조하세요 [tests/README.md](./tests/README.md) 에서 카탈로그-강의-에이전트 간 매핑을 확인하세요. 강의 17은 Foundry Local을 사용해 로컬에서 실행되며 호스팅 엔드포인트가 없으므로, 노트북을 직접 실행해 검증합니다.

## 코드 스타일

### Python 규칙

- **Python 버전**: 3.12+
- **코드 스타일**: 표준 Python PEP 8 규칙을 따릅니다
- <strong>노트북</strong>: 개념을 설명하는 명확한 마크다운 셀을 사용합니다
- <strong>가져오기</strong>: 표준 라이브러리, 타사 라이브러리, 로컬 가져오기를 그룹화합니다

### Jupyter 노트북 규칙

- 코드 셀 앞에 설명이 잘 드러나는 마크다운 셀을 포함합니다
- 참고할 수 있도록 노트북에 출력 예제를 추가합니다
- 강의 개념에 맞는 명확한 변수 이름을 사용합니다
- 노트북 실행 순서를 선형으로 유지합니다 (셀 1 → 2 → 3...)

### 파일 구성

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## 빌드 및 배포

### 문서 빌드

이 저장소는 문서에 Markdown을 사용합니다:
- 각 강의 폴더의 README.md 파일
- 저장소 루트의 기본 README.md
- GitHub Actions를 통한 자동 번역 시스템

### CI/CD 파이프라인

위치: `.github/workflows/`:

1. **co-op-translator.yml** - 50개 이상의 언어로 자동 번역
2. **welcome-issue.yml** - 새 이슈 작성자를 환영합니다
3. **welcome-pr.yml** - 새 풀 리퀘스트 기여자를 환영합니다

### 배포

교육용 저장소이므로 배포 절차가 없습니다. 사용자는 다음을 수행할 수 있습니다:
1. 저장소를 포크하거나 복제
2. 로컬 또는 GitHub Codespaces에서 노트북 실행
3. 예제를 수정하고 실험하며 학습

## 풀 리퀘스트 지침

### 제출 전

1. **변경 사항 테스트:**
   - 영향을 받는 노트북을 끝까지 실행합니다
   - 모든 셀이 오류 없이 실행되는지 확인합니다
   - 출력이 적절한지 확인합니다

2. **문서 업데이트:**
   - 새 개념을 추가하는 경우 README.md를 업데이트합니다
   - 복잡한 코드에는 노트북에 주석을 추가합니다
   - 마크다운 셀에서 목적을 설명하도록 합니다

3. **파일 변경:**
   - 커밋하지 마세요 `.env` 파일 (사용하세요 `.env.example`)
   - 커밋하지 마세요 `venv/` 또는 `__pycache__/` 디렉터리
   - 개념을 보여 주는 노트북 출력은 유지합니다
   - 임시 파일과 백업 노트북을 제거합니다 (`*-backup.ipynb`)

### PR 제목 형식

내용이 분명한 제목을 사용합니다:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### 필수 확인 사항

- 노트북이 오류 없이 실행되어야 합니다
- README 파일은 명확하고 정확해야 합니다
- 저장소의 기존 코드 패턴을 따릅니다
- 다른 강의와 일관성을 유지합니다

## 추가 참고 사항

### 자주 발생하는 문제

1. **Python 버전 불일치:**
   - Python 3.12 이상을 사용해야 합니다
   - 일부 패키지는 이전 버전에서 작동하지 않을 수 있습니다
   - 다음을 사용하여 `python3 -m venv` Python 버전을 명시적으로 지정합니다

2. **환경 변수:**
   - 항상 다음을 생성합니다 `.env` 다음으로부터 `.env.example`
   - 커밋하지 마세요 `.env` 파일 (다음 경로에 있습니다 `.gitignore`)
   - 다음으로 로그인 `az login` 키 없이 Entra ID 인증

3. **패키지 충돌:**
   - 새 가상 환경을 사용합니다
   - 다음에서 설치합니다 `requirements.txt` 개별 패키지 대신
   - 일부 노트북에는 마크다운 셀에 언급된 추가 패키지가 필요할 수 있습니다

4. **Azure 서비스:**
   - Azure AI 서비스를 사용하려면 활성 구독이 필요합니다
   - 일부 기능은 지역에 따라 다릅니다
   - Azure OpenAI 모델 배포가 Responses API를 지원하는지 확인합니다

### 학습 경로

권장 강의 진행 순서:
1. **00-course-setup** - 환경 설정을 위해 여기서 시작합니다
2. **01-intro-to-ai-agents** - AI 에이전트의 기본 개념을 이해합니다
3. **02-explore-agentic-frameworks** - 다양한 프레임워크에 대해 알아봅니다
4. **03-agentic-design-patterns** - 핵심 설계 패턴
5. 번호가 매겨진 강의를 순서대로 계속 진행합니다

### 프레임워크 선택

목표에 따라 프레임워크와 런타임을 선택합니다:
- **대부분의 클라우드 Python 예제**: Microsoft Agent Framework (MAF) 와 함께 사용하면 `FoundryChatClient`; `as_agent()` 프로세스 내 에이전트를 생성합니다.
- <strong>예외</strong>: 일부 샘플은 Azure OpenAI를 직접 호출하고, 강의 17에서는 Foundry Local을 사용합니다. 사전 요구 사항은 해당 강의 README를 확인하세요.
- **서버 측 프롬프트 에이전트** 명시적인 에이전트 버전 생성 호출이 필요합니다. 프레임워크 코드를 호스팅하는 작업은 별도의 배포 단계입니다. 강의 02와 16을 참조하세요.

### 도움 받기

- 참여하기: [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- 구체적인 지침은 강의 README 파일을 확인하세요
- 기본 [README.md](./README.md) 에서 과정 개요를 확인하세요
- 다음을 참조하세요: [과정 설정](./00-course-setup/README.md) 에서 자세한 설정 지침을 확인하세요

### 기여

이 프로젝트는 누구나 참여할 수 있는 교육 프로젝트입니다. 다음과 같은 기여를 환영합니다:
- 코드 예제 개선
- 오타나 오류 수정
- 설명을 돕는 주석 추가
- 새 강의 주제 제안
- 다른 언어로 번역

다음을 확인하세요: [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) 에서 현재 필요한 작업을 확인할 수 있습니다.

## 프로젝트별 참고 사항

### 다국어 지원

이 저장소는 자동 번역 시스템을 사용합니다:
- 50개 이상의 언어 지원
- 번역은 다음에 저장됩니다: `/translations/<lang-code>/` 디렉터리
- GitHub Actions 워크플로에서 번역 업데이트를 처리합니다
- 원본 파일은 저장소 루트의 영어 파일입니다

### 강의 구성

각 강의는 일관된 형식을 따릅니다:
1. 링크가 포함된 동영상 썸네일
2. 강의 내용 (README.md)
3. 여러 프레임워크의 코드 샘플
4. 학습 목표 및 사전 요구 사항
5. 링크가 포함된 추가 학습 자료

### 코드 샘플 이름 지정

형식: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - 강의 1, MAF Python
- `14-sequential.ipynb` - 강의 14, MAF 고급 패턴
- `16-python-agent-framework.ipynb` - 강의 16, 프로덕션 고객 지원 에이전트
- `17-local-agent-foundry-local.ipynb` - 강의 17, Foundry Local + Qwen을 사용하는 로컬 에이전트

### 특수 디렉터리

- `translated_images/` - 번역된 콘텐츠의 현지화 이미지
- `images/` - 영어 콘텐츠의 원본 이미지
- `.devcontainer/` - VS Code 개발 컨테이너 구성
- `.github/` - GitHub Actions 워크플로 및 템플릿

### 종속성

주요 패키지 출처: `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework 및 과정 통합
- `azure-ai-projects` - Microsoft Foundry 프로젝트 및 에이전트 버전
- `azure-identity` - Azure 인증 (AzureCliCredential)
- `azure-search-documents` - Azure AI Search 통합
- `mcp[cli]` - Model Context Protocol 지원

선택적 원격 A2A 클라이언트는 다음을 사용합니다: `agent-framework-a2a` 및 `a2a-sdk`별도로 버전이 고정된 `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->