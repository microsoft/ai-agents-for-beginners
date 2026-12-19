# 과정 설정

## 소개

이 강의에서는 코드 샘플을 실행하는 방법을 다룹니다.

## 다른 학습자와 함께하고 도움받기

저장소를 복제하기 전에 다음 채널에 참여하세요. [AI Agents For Beginners Discord 채널](https://aka.ms/ai-agents/discord) 설정 관련 도움을 받고, 강의에 대해 질문하거나, 다른 학습자와 교류할 수 있습니다.

## 이 저장소 복제 또는 포크하기

시작하려면 GitHub 저장소를 복제하거나 포크하세요. 그러면 강의 자료의 개인 버전을 만들어 코드를 실행하고, 테스트하고, 수정할 수 있습니다.!

다음 링크를 클릭하면 됩니다. <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">저장소 포크하기</a>

이제 다음 링크에서 이 과정의 포크 버전을 확인할 수 있습니다.

![포크한 저장소](../../../translated_images/ko/forked-repo.33f27ca1901baa6a.webp)

### 얕은 복제 (워크숍에 권장 / Codespaces)

  >전체 저장소는 용량이 클 수 있습니다 (~3GB) 전체 기록과 모든 파일을 다운로드하는 경우 그렇습니다. 워크숍에만 참여하거나 몇 개의 강의 폴더만 필요한 경우 얕은 복제를 사용하면 (또는 부분 복제를 사용하면) 다운로드 용량을 크게 줄일 수 있습니다.

#### 빠른 얕은 복제 — 최소한의 기록, 모든 파일

바꾸세요 `<your-username>` 아래 명령에서 포크 URL로 (또는 원하는 경우 업스트림 URL로).

최신 커밋 기록만 복제하려면 (다운로드 용량이 작음):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

특정 브랜치를 복제하려면:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### 부분 (희소) 복제 — 최소한의 블롭과 선택한 폴더만

부분 복제와 희소 체크아웃을 사용합니다 (Git 2.25 이상이 필요하며, 부분 복제를 지원하는 최신 Git을 권장합니다):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

저장소 폴더로 이동합니다:

```bash
cd ai-agents-for-beginners
```

그런 다음 원하는 폴더를 지정합니다 (아래 예에는 두 개의 폴더가 있습니다):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

복제하고 파일을 확인한 후, 파일만 필요하고 공간을 확보하려면 (Git 기록 없이), 저장소 메타데이터를 삭제하세요 (💀되돌릴 수 없습니다 — 모든 Git 기능을 사용할 수 없게 됩니다):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces 사용 (로컬에 대용량 파일을 다운로드하지 않도록 권장)

- 다음을 통해 이 저장소의 새 Codespace를 만드세요. [GitHub UI](https://github.com/codespaces).  

- 새로 만든 Codespace의 터미널에서 얕은 복제 명령 또는 위의/희소 복제 명령 중 하나를 실행해 필요한 강의 폴더만 Codespace 작업 공간으로 가져옵니다.
- 선택 사항: Codespaces에서 복제한 후 .git을 삭제해 추가 공간 확보 (위의 삭제 명령 참고).
- 참고: 저장소를 추가로 복제하지 않고 Codespaces에서 직접 열려면 (추가 복제 없이), Codespaces가 devcontainer 환경을 구성하므로 필요 이상으로 많은 리소스가 프로비저닝될 수 있습니다.

#### 팁

- 수정 사항을 커밋하려면 복제 URL을 항상 포크 URL로 바꾸세요/커밋하려면.
- 나중에 기록이나 파일이 더 필요하면 가져오거나 희소 체크아웃을 조정해 폴더를 추가할 수 있습니다.

## 코드 실행

이 과정에서는 AI 에이전트 구축을 직접 경험할 수 있도록 실행 가능한 Jupyter 노트북을 제공합니다.

Foundry 노트북은 **Microsoft Agent Framework (MAF)**. `FoundryChatClient` 요청을 다음으로 전송합니다. **Foundry 프로젝트의 Responses API**. 에이전트와 Python 도구는 커널에서 실행됩니다. 호출해도 `as_agent()` 호스팅된 에이전트가 게시되지는 않습니다.

아래 지침은 `*-python-agent-framework.ipynb` 노트북에 적용됩니다. 별도의 Azure OpenAI 및 로컬 모델 노트북을 포함한 다른 Python 샘플에는 각각 별도의 사전 요구 사항이 있습니다.

## 요구 사항

- Python 3.12 이상
  - <strong>참고</strong>: Python 3.12가 설치되어 있지 않다면 설치하세요. 그런 다음 python3.12를 사용해 가상 환경을 만들어 requirements.txt 파일에 명시된 올바른 버전이 설치되도록 하세요.
  
    >예시

    Python 가상 환경 디렉터리 만들기:

    ```bash
    python -m venv venv
    ```

    그런 다음 다음 환경에 대해 가상 환경을 활성화합니다:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 이상: .NET을 사용하는 샘플 코드를 실행하려면 [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 이상 버전을 설치하세요. 그런 다음 설치된 .NET SDK 버전을 확인합니다:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — 인증에 필요합니다. 다음에서 설치하세요: [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure 구독** — Microsoft Foundry 및 Microsoft Foundry Agent Service에 액세스하는 데 필요합니다.
- **Microsoft Foundry 프로젝트** — 모델이 배포된 프로젝트 (예: `gpt-5-mini`). 다음을 참고하세요. [1단계](#step-1-create-a-microsoft-foundry-project) 아래.

저장소 루트에 다음을 포함하는 `requirements.txt` 코드 샘플 실행에 필요한 모든 Python 패키지가 들어 있는 파일이 있습니다.

저장소 루트의 터미널에서 다음 명령을 실행해 패키지를 설치할 수 있습니다:

```bash
pip install -r requirements.txt
```

충돌과 문제를 방지하려면 Python 가상 환경을 만드는 것이 좋습니다.

## VSCode 설정

VSCode에서 올바른 버전의 Python을 사용하고 있는지 확인하세요.

![이미지](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry 및 Microsoft Foundry Agent Service 설정

### 1단계: Microsoft Foundry 프로젝트 만들기

노트북을 실행하려면 배포된 모델이 있는 Microsoft Foundry <strong>프로젝트가</strong> 필요합니다. 이미 프로젝트에 액세스할 수 있다면 2단계로 건너뛰세요. 그렇지 않다면 현재 Microsoft Foundry 환경에서 프로젝트를 만드세요. 허브는 필요하지 않습니다.

1. 이동: [ai.azure.com](https://ai.azure.com) Azure 계정으로 로그인합니다.
2. 선택합니다: **프로젝트 만들기** 안내에 따라 프로젝트를 만듭니다.
3. 프로젝트에서 다음으로 이동합니다. <strong>빌드</strong> → <strong>모델</strong>, 지원되는 모델을 선택해 배포합니다.

### 2단계: 프로젝트 엔드포인트 및 모델 배포 이름 가져오기

Microsoft Foundry 포털의 프로젝트에서:

- **프로젝트 엔드포인트** — 다음으로 이동합니다. <strong>개요</strong> 페이지에서 엔드포인트 URL을 복사합니다.

![프로젝트 연결 문자열](../../../translated_images/ko/project-endpoint.8cf04c9975bbfbf1.webp)

- **모델 배포 이름** — 다음으로 이동합니다. <strong>빌드</strong> → <strong>모델</strong>, 배포된 모델을 선택하고 배포 이름을 기록합니다.

### 3단계: Azure에 로그인 `az login`

실행합니다. `az login` 터미널에서 **Jupyter 커널을 실행하는 컴퓨터 또는 Codespace에서**. 1단계의 프로젝트가 포함된 구독을 선택합니다.

#### 개인 Microsoft 계정

개인 Microsoft 계정은 (예를 들어 `@hotmail.com` 또는 `@outlook.com`) Azure 무료 구독이나 종량제 구독으로 이 노트북을 사용할 수 있습니다. 다음 계정은 필요 **없습니다.** 회사 또는 학교 계정이나 새 테넌트가 필요하지 않습니다. 구독은 이미 Microsoft Entra 테넌트와 연결되어 있으며, 이 테넌트는 흔히 **기본 디렉터리**. 라고 합니다. 사용 가능한 모델 배포와 할당량은 여전히 필요하며, 모델 호출에는 요금이 부과될 수 있습니다.

Azure 포털에서 구독이 포함된 디렉터리로 전환한 후 다음을 복사합니다. **Microsoft Entra ID → 개요 → 테넌트 ID**. CLI에서 이미 올바른 구독이 선택되어 있다면 `az account show --query tenantId -o tsv` 도 같은 ID를 반환합니다. 아래 자리 표시자를 바꾸세요 (꺾쇠괄호를 포함해):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **이유 `az login`?** 이 노트북은 `AzureCliCredential` 을 사용하므로 다른 계정이 편집기에 캐시되어 있더라도 선택한 CLI ID를 사용합니다. 모델 API 키는 필요하지 않습니다. 일반적으로 다음을 전달 <strong>하지</strong> 않습니다 `--scope`: SDK가 서비스용 토큰을 요청합니다. CLI에서 Foundry 대상에 대해 다시 로그인하라는 메시지가 명시적으로 표시되면 다음을 사용하세요. `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. 접두사는 `https://` 그대로 유지하세요.

#### 학습자에게 프로젝트 액세스 권한 부여

기존 배포를 대상으로 이 노트북을 실행하려면 다음 역할을 사용하세요. **Foundry 사용자** (이전 이름은 **Azure AI 사용자**) 입니다. 다음 항목에서 **Foundry 프로젝트**, 또는 상위 리소스에서 상속된 동등한 데이터 평면 권한을 부여할 수 있습니다. 이 역할은 프로젝트 추론과 에이전트 구축을 지원합니다. Azure 리소스를 보거나 관리할 권한만으로는 데이터 평면 액세스 권한이 부여되지 않습니다. 1단계의 프로젝트 만들기와 모델 배포는 별도의 관리 작업입니다.

프로젝트의 **액세스 제어 (IAM)**, 에서 역할을 추가하기 전에 학습자의 액세스 권한을 확인하세요. 필요한 경우 해당 범위에서 역할을 할당할 권한이 있는 사람에게 요청하세요 (예를 들어 <strong>소유자</strong> 권한이 있는 사람에게) 다음 명령을 실행하도록 요청합니다. 학습자의 **프로젝트 테넌트에 있는 사용자 개체 ID**, 를 사용하세요. 이메일, 테넌트 ID 또는 구독 ID가 아닙니다. 학습자는 로그인한 후 다음을 실행해 ID를 확인할 수 있습니다. `az ad signed-in-user show --query id -o tsv`. 프로젝트의 전체 Azure **리소스 ID** (는 다음으로 끝납니다. `/accounts/<account>/projects/<project>`) 이는 포털 속성에서 확인할 수 있으며 **HTTPS 엔드포인트가** 아닙니다.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

안정적인 역할 ID이며 다음에서 권장합니다. [Microsoft Learn: Foundry의 역할 기반 액세스 제어](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). 새 역할 할당이 적용되기까지 몇 분 정도 기다리세요.

### 4단계: 파일 만들기 `.env` 파일

예제 파일을 복사합니다:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

파일을 열어 `.env` 다음 두 값을 입력합니다:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| 변수 | 확인 위치 |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry 포털 → 프로젝트 → <strong>개요</strong> 페이지 |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry 포털 → <strong>빌드</strong> → <strong>모델</strong> → 배포된 모델의 배포 이름 |
| `AZURE_TENANT_ID` (선택 사항) | 토큰 요청을 프로젝트의 디렉터리로 고정하려면 3단계의 테넌트 ID로 설정합니다. 현재 CLI 디렉터리를 사용하려면 설정하지 않은 채로 둡니다. |

대부분의 강의는 여기까지 설정하면 됩니다! 노트북은 다음을 통해 자동으로 인증합니다. `az login` 세션

### 5단계: Python 종속성 설치

```bash
pip install -r requirements.txt
```

앞서 만든 가상 환경에서 실행한 다음, 해당 환경을 노트북의 Jupyter 커널로 선택합니다.

### 설정 확인

- [ ] 실행합니다. `az account show` 커널 환경에서 실행합니다. 다음을 확인하세요. `tenantId` 및 구독 `id` 이 Azure 포털의 Foundry 프로젝트에 표시된 디렉터리 및 구독과 일치하는지 확인합니다.
- [ ] 실행합니다. `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. 타임스탬프가 표시되면 Entra에서 Foundry 토큰을 발급한 것입니다. 이 쿼리는 토큰 자체를 출력하지 않습니다. 단, 프로젝트 권한을 <strong>테스트하지는</strong> 않습니다.
- [ ] 해당 구독의 Foundry 리소스와 프로젝트를 엽니다. 다음을 비교합니다. **개요 → 프로젝트 엔드포인트** 와 `AZURE_AI_PROJECT_ENDPOINT` 의 값을 `.env`에서 비교합니다. 계정 호스트 이름과 `/api/projects/<project-name>`도 포함해 확인하세요. 같은 프로젝트에서 배포 이름도 확인합니다. URL만으로는 구독이나 테넌트를 식별할 수 없습니다.
- [ ] 다음 작업 후 `az login`, `az account set` 또는 `.env` 수정을 마친 뒤 Jupyter 커널을 다시 시작하고 첫 번째 셀부터 노트북을 실행합니다. 사전 검사는 구성과 토큰 획득을 확인하고, 첫 번째 에이전트 실행은 서비스 액세스를 확인합니다. 도움을 요청할 때 토큰이나 계정 정보가 가려지지 않은 출력을 공유하지 마세요.

## 선택적 설정: Foundry IQ (Azure AI Search; 5강 및 16강)

5강과 16강은 기본적으로 **메모리 내 지식 베이스를** 사용합니다. 5강에서는 Search 서비스에 연결하지 않습니다. 16강에서는 **다음 두 값이** `AZURE_SEARCH_SERVICE_ENDPOINT` 모두 `AZURE_SEARCH_API_KEY` 설정된 경우에만 기존 인덱스로 전환합니다. 인덱스를 쿼리하기만 하므로 **쿼리 키를**, 사용하고 관리자 키는 사용하지 마세요. 인덱스 필드는 다음을 참고하세요. [16강 사전 요구 사항](../16-deploying-scalable-agents/README.md#prerequisites) .

아래 RBAC 단계는 별도의 인덱스 생성 가이드와 사용자 코드에 적용됩니다. 강의 노트북에는 필요하지 않으므로 건너뛰세요. 이 단계로 16강에서 키 없이 Search를 사용할 수 있는 것은 아닙니다.

1. **역할 기반 액세스 사용** Search 서비스에서:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **필요한 역할 할당** (만들기/인덱스 로드 및 쿼리):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **엔드포인트 추가** 다음 항목에 `.env` 파일:

| 변수 | 확인 위치 |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure 포털 → **Azure AI Search** 리소스 → <strong>개요</strong> → URL |
| `AZURE_SEARCH_API_KEY` | 선택적 16강 통합의 경우: Azure 포털 → Search 서비스 → <strong>설정</strong> → <strong>키</strong> → **쿼리 키 관리** |

> **키를 사용하지 않는 이유?** 관리자 키는 Search 서비스에 대한 전체 쓰기 권한을 부여하며 다음을 통해 유출될 수 있습니다. `.env` 파일. RBAC를 사용하면 대신 `az login` ID를 사용합니다. 이는 강의 노트북에서 사용하는 것과 동일한 키 없는 Entra ID 방식입니다. (다음을 통해 `AzureCliCredential` / `DefaultAzureCredential`). 자세한 내용은 다음을 참고하세요. [역할을 사용하여 Azure AI Search에 연결](https://learn.microsoft.com/azure/search/search-security-rbac).

전체 인덱스 생성 예제(Python 및 .NET)는 다음을 참고하세요. [Azure AI Search 설정 가이드](./AzureSearch.md) .

## Azure OpenAI를 직접 호출하는 노트북을 위한 추가 설정

Lesson 2의 Azure OpenAI 변형과 Lesson 6의 시스템 메시지 노트북은 **Azure OpenAI** 를 Foundry 프로젝트를 거치지 않고 직접 호출합니다. 다음 변수는 이를 사용하는 샘플에만 설정하세요. 이 변수들은 `*-python-agent-framework.ipynb`.

| 변수 | 확인 위치 |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure 포털 → 해당 **Azure OpenAI** 리소스 → **키 및 엔드포인트** → 엔드포인트 (예: `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | 배포된 모델의 이름 (예: `gpt-5-mini`) Responses API를 지원하는 |
| `AZURE_OPENAI_API_KEY` | 선택 사항 — 다음을 사용하는 대신 키 기반 인증을 사용할 경우에만 설정 `az login` / Entra ID |

> Responses API는 안정적인 `/openai/v1/` 엔드포인트를 사용하므로 `api-version` 이 필요하지 않습니다. 다음으로 로그인하면 `az login` 키 없이 Entra ID 인증을 사용할 수 있습니다.

## 대체 공급자: MiniMax (OpenAI 호환)

[MiniMax](https://platform.minimaxi.com/) 는 대규모 컨텍스트 모델을 제공합니다 (최대 204K 토큰) OpenAI 호환 API를 통해 제공합니다. Microsoft Agent Framework의 `OpenAIChatClient` 는 OpenAI 호환 엔드포인트라면 무엇이든 사용할 수 있으므로, 다음을 사용하는 강의에서 MiniMax를 대체재로 바로 사용할 수 있습니다 `OpenAIChatClient`.

다음 변수를 `.env` 파일에 추가하세요:

| 변수 | 확인 위치 |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax 플랫폼](https://platform.minimaxi.com/) → API 키 |
| `MINIMAX_BASE_URL` | 다음을 사용하세요 `https://api.minimax.io/v1` (기본값) |
| `MINIMAX_MODEL_ID` | 사용할 모델 이름 (예: `MiniMax-M3`) |

**예시 모델**: `MiniMax-M3` (권장), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (더 빠른 응답). 모델 이름과 사용 가능 여부는 시간이 지나면서 변경될 수 있으며, 특정 모델에 대한 접근 권한은 계정에 따라 달라질 수 있습니다.

다음을 사용하는 코드 샘플 `OpenAIChatClient` (예: Lesson 14 호텔 예약 워크플로) 가 자동으로 MiniMax 구성을 감지하고 사용합니다. 단, 다음이 `MINIMAX_API_KEY` 설정되어 있어야 합니다.

## 대체 공급자: Novita AI (OpenAI 호환)

[Novita AI](https://novita.ai/llm-api) 는 오픈 소스 및 최신 LLM을 위한 OpenAI 호환 API를 제공합니다 (DeepSeek, Llama, Qwen 등). Microsoft Agent Framework의 `OpenAIChatClient` 는 OpenAI 호환 엔드포인트라면 무엇이든 사용할 수 있으므로, Novita AI를 Azure OpenAI 또는 OpenAI의 대체재로 바로 사용할 수 있습니다.

다음 변수를 `.env` 파일에 추가하세요:

| 변수 | 확인 위치 |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI 대시보드](https://novita.ai/settings/key-management) → API 키 |
| `NOVITA_BASE_URL` | 다음을 사용하세요 `https://api.novita.ai/openai/v1` (기본값) |
| `NOVITA_MODEL_ID` | 사용할 모델 이름 (예: `moonshotai/kimi-k3`) |

**예시 모델**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI는 다른 여러 오픈 소스 모델 계열도 호스팅합니다 (Llama, Qwen, GLM 등) — 최신 목록은 다음에서 확인하세요 [Novita AI 모델 라이브러리](https://novita.ai/llm-api) 에서 현재 사용 가능한 모델과 모델 ID를 확인하세요.

현재 샘플은 다음을 자동으로 사용하지 않습니다 `NOVITA_*` 변수. Novita AI를 사용하려면 실행 중인 샘플에서 다음을 구성할 때 값을 명시적으로 전달하세요 `OpenAIChatClient` .

## 대체 공급자: Foundry Local (모델을 디바이스에서 실행)

[Foundry Local](https://foundrylocal.ai) 은 언어 모델을 다운로드하고 관리하며 제공하는 경량 런타임입니다 **전적으로 자신의 컴퓨터에서** OpenAI 호환 API를 통해 실행되므로 클라우드가 필요하지 않습니다.

Microsoft Agent Framework의 `OpenAIChatClient` 는 OpenAI 호환 엔드포인트라면 무엇이든 사용할 수 있으므로, Foundry Local은 Azure OpenAI를 대신해 바로 사용할 수 있는 로컬 대안입니다.

**1. Foundry Local 설치**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. 모델 다운로드 및 실행** (이 단계에서 로컬 서비스도 시작됩니다):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Python SDK 설치** 모델을 로드하고 로컬 엔드포인트를 시작하는 데 사용됩니다:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Microsoft Agent Framework가 로컬 모델을 사용하도록 설정:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **참고:** Foundry Local은 OpenAI 호환 **Chat Completions** 엔드포인트를 제공합니다. 로컬 개발 및 오프라인 환경에서 사용하세요. 완전한 **Responses API** 기능 (상태를 유지하는 대화 등)을 사용하려면 Azure OpenAI 또는 Microsoft Foundry 프로젝트를 사용하세요.

## Lesson 8 추가 설정 (Bing Grounding 워크플로)

Lesson 8의 조건부 워크플로 샘플은 다음을 사용합니다 **Bing Search를 사용한 Grounding**. 이를 사용하려면 Foundry 프로젝트에 연결된 별도의 유료 Bing 리소스와 이 도구를 지원하는 모델 배포가 필요합니다. 프로젝트 관리자에게 리소스를 프로비저닝하고 연결해 달라고 요청하세요. 일반 노트북 사용자는 기존 프로젝트 연결을 사용할 권한만 있으면 됩니다. 자세한 내용은 다음을 참조하세요 [Bing Search 도구를 사용한 Grounding 에이전트](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) 최신 설정 단계를 확인하세요.

샘플을 실행하려면 `.env` 에서 이 변수를 설정하세요:

| 변수 | 확인 위치 |
|----------|-----------------|
| `BING_CONNECTION_ID` | Foundry 프로젝트에서 <strong>연결</strong>, 을 열고 Bing Search 연결을 선택한 다음 전체 프로젝트 연결 ID를 복사하세요. 자세한 내용은 다음을 참조하세요 [Bing Search 설정 가이드](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## 문제 해결

### “테넌트 인증에 실패했습니다” 또는 AADSTS 오류

프로젝트의 디렉터리를 확인한 다음 `az login --tenant "<tenant-id>"` 을 실행하고 해당 구독을 다시 선택하세요. 다음을 설정했다면 `AZURE_TENANT_ID`값이 일치해야 합니다. 대화형 MFA 또는 동의 요청을 완료하세요. 오류가 계속되면 해당 AADSTS 코드로 원인을 진단하세요. 새 디렉터리를 만들어도 기존 프로젝트에 대한 액세스 권한은 부여되지 않습니다.

### 401 또는 403 PermissionDenied

일반적으로 **401** 서비스에서 토큰을 허용하지 않았다는 뜻입니다. 다음에서 로그인, 테넌트, 프로젝트 엔드포인트 및 토큰 대상 그룹을 확인하세요 [설정 확인](#verify-your-setup). **403** 토큰을 성공적으로 획득한 뒤에도 발생하는 경우, 로그인한 주체에 해당 프로젝트의 **Foundry 사용자** 역할이 없다는 뜻일 수 있습니다. 다시 시도하기 전에 유효한 할당, 범위 및 전파 시간을 확인하세요. Azure OpenAI 모델을 직접 성공적으로 호출했다고 해서 Foundry Agent Service에 대한 액세스 권한이 증명되는 것은 아닙니다.

### 터미널에서는 작동하지만 노트북에서는 작동하지 않음

VS Code에서 **커널 선택** 을 사용하여 설치한 Python 환경을 선택하세요 `requirements.txt`. 확실하지 않으면 노트북에서 `import sys; print(sys.executable)` 을 확인하세요. 로컬 터미널, 원격 커널, Codespace는 각각 서로 다른 CLI 세션을 사용할 수 있습니다. 커널이 실행되는 환경에서 로그인하고, 다음을 재정의하는 오래된 셸 변수가 있는지 확인하세요 `.env`. 커널을 다시 시작한 다음 첫 번째 셀부터 다시 실행하세요. VS Code Azure 계정은 `az account show`과 다를 수 있습니다. 이 노트북은 의도적으로 후자를 사용합니다.

다른 샘플에서 다음을 사용하는 경우 `DefaultAzureCredential`, [자격 증명 체인](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) 은 CLI보다 먼저 환경에 구성된 서비스 주체, 관리 ID 또는 캐시된 VS Code ID를 선택할 수 있습니다. 어떤 ID에 프로젝트 역할이 있는지 확인하세요. 로컬 CLI 기반 연습에서는 다음을 사용하세요 `AzureCliCredential` 의도하지 않은 ID에 권한을 할당하지 마세요.

### Windows에서 로그인 창이 실패하거나 원격 환경에서 열리지 않음

Windows Web Account Manager (WAM) 오류가 발생하면 브라우저 로그인을 시도하세요. 다음을 실행하세요 `az config set core.enable_broker_on_windows=false`, 그런 다음 `az login --tenant "<tenant-id>"`. WAM을 복원하려면 옵션을 다시 `true` 으로 설정하세요. Codespaces, SSH 또는 브라우저가 없는 다른 환경에서는 원격 터미널에서 `az login --tenant "<tenant-id>" --use-device-code` **을 실행하고** 안내를 따르세요. 자세한 내용은 다음을 참조하세요 [대화형 Azure CLI 로그인](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS에서 SSL 인증서 확인 오류

macOS를 사용 중이며 다음과 같은 오류가 발생하는 경우:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

이는 macOS의 Python에서 시스템 SSL 인증서를 자동으로 신뢰하지 않는 알려진 문제입니다. 다음 해결 방법을 순서대로 시도해 보세요:

**옵션 1: Python의 Install Certificates 스크립트 실행 (권장)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**옵션 2: 다음 설치 및 사용 `truststore`**

```bash
pip install truststore
```

그런 다음 네트워크 호출을 하기 전에 노트북이나 스크립트의 맨 위에 다음을 추가하세요:

```python
import truststore
truststore.inject_into_ssl()
```

## 어려움을 겪고 계신가요?

이 설정을 실행하는 데 문제가 있으면 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> 에 참여하거나 <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">이슈를 생성하세요</a>.

## 다음 강의

이제 이 과정의 코드를 실행할 준비가 되었습니다. AI 에이전트의 세계에 대해 더 많이 알아 가는 즐거운 시간이 되길 바랍니다! 

[AI 에이전트 소개 및 에이전트 활용 사례](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->