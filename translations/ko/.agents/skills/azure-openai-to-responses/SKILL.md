---
name: azure-openai-to-responses
license: MIT
description: 'Azure OpenAI Chat Completions에서 Responses API로 Python 앱을 마이그레이션합니다.
  AzureOpenAI/AsyncAzureOpenAI 클라이언트를 v1 엔드포인트로 마이그레이션하는 방법, 스트리밍, 도구, 구조화된 출력, 다중
  턴, EntraID 인증, 모델 호환성 확인을 다룹니다. Python 중심이며 Azure OpenAI에 특화되어 있습니다. 다음과 같은 경우 사용:
  responses API로 마이그레이션, chat completions에서 전환, openai responses, openai SDK 업그레이드,
  responses API 마이그레이션, completions에서 responses로 이동, gpt-5 마이그레이션, Azure OpenAI Python
  마이그레이션, chat completions에서 responses로 전환, AzureOpenAI에서 OpenAI 클라이언트로 전환, Python
  Azure OpenAI 업그레이드. 다음과 같은 경우 사용하지 마세요: 처음부터 새 앱 만들기(responses를 바로 사용), Node/TypeScript/C#/Java/Go
  마이그레이션(이 스킬은 Python 전용), Azure 인프라 설정(azure-prepare 사용), 모델 배포(microsoft-foundry
  사용).'
---
# Azure OpenAI Chat Completions에서 Responses API로 Python 앱 마이그레이션

> **공식 지침 — 정확히 따르세요**
>
> 이 스킬은 Azure OpenAI Chat Completions를 사용하는 Python 코드베이스를
> 통합 Responses API로 마이그레이션합니다. 다음 지침을 정확히 따르세요.
> 매개변수 매핑을 임의로 하거나 API 형태를 지어내지 마세요.

---

## 호출 조건

사용자가 다음을 원할 때 이 스킬을 활성화하세요:
- Python 앱을 Azure OpenAI Chat Completions에서 Responses API로 마이그레이션
- Azure OpenAI에서 최신 API 형식을 사용하도록 Python OpenAI SDK 업그레이드
- Azure에서 Responses가 필요한 GPT-5 이상 모델에 맞게 Python 코드 준비
- 다음에서 전환 `AzureOpenAI`/`AsyncAzureOpenAI` 표준 `OpenAI`/`AsyncOpenAI` v1 엔드포인트를 사용하는 클라이언트로
- 다음과 관련된 사용 중단 경고 수정 `AzureOpenAI` 생성자 또는 `api_version`

---

## ⚠️ 모델 호환성 — 먼저 확인하세요

> **마이그레이션하기 전에 Azure OpenAI 배포가 Responses API를 지원하는지 확인하세요.**

### 1. 배포 스모크 테스트 (가장 빠른 방법)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> <strong>참고</strong>: `max_output_tokens` 에는 **최소 16개의** 토큰이 필요합니다. Azure OpenAI에서 16 미만의 값은 400 오류를 반환합니다. 스모크 테스트에는 50 이상을 사용하세요.

404가 반환되면 배포 모델이 아직 Responses를 지원하지 않는 것입니다. 아래 참고 자료를 확인하거나 지원되는 모델로 다시 배포하세요.

### 2. 해당 지역에서 사용 가능한 모델 확인 (권장)

기본 제공 모델 호환성 도구를 실행하여 해당 지역에서 Responses API를 지원하는 모델을 확인하세요:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Azure ARM을 실시간으로 조회하고 호환성 매트릭스(Responses, 구조화된 출력, 도구 등을 지원하는 모델)를 표시합니다. 결과를 좁히려면 `--filter gpt-5.1,gpt-5.2` 을 사용하거나 `--json` 스크립팅에 사용하세요.

### 3. 전체 모델 지원 참고 자료

- **실시간 조회**: `python migrate.py models` (위 내용 참고 — 지역별 정보이며 항상 최신 상태)
- **가용성 둘러보기**: [모델 요약 표 및 지역별 가용성](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **빠른 시작 및 지침**: **https://aka.ms/openai/start**

### ⚠️ 이전 모델의 제한 사항

> <strong>경고</strong>: 이전 모델 (즉, `gpt-4.1`) 이전 모델은 Responses API의 모든 기능을 완전히 지원하지 않을 수 있습니다.
>
> 이전 모델에서 알려진 제한 사항:
> - **`reasoning` 매개변수**: 추론 모델이 아닌 다수의 모델에서 지원되지 않습니다. 원래 코드에 이미 포함되어 있던 경우에만 `reasoning` 마이그레이션하세요.
> - **`seed` 매개변수**: Responses API에서 전혀 지원되지 않으므로 모든 요청에서 제거하세요.
> - **을 통한 구조화된 출력 `text.format`**: 이전 모델은 `strict: true` JSON 스키마를 안정적으로 적용하지 못할 수 있습니다.
> - **도구 오케스트레이션**: GPT-5 이상은 내부 추론의 일부로 도구 호출을 오케스트레이션합니다. Responses를 사용하는 이전 모델도 작동하지만 이러한 긴밀한 통합은 제공하지 않습니다.
> - **Temperature 제약**: 로 마이그레이션할 때 temperature는 생략하거나 `gpt-5`로 설정해야 합니다. `1`이전 모델에는 이러한 제약이 없습니다.

### O 시리즈 추론 모델 (o1, o3-mini, o3, o4-mini)

O 시리즈 모델에는 고유한 매개변수 제약이 있습니다. O 시리즈 모델을 대상으로 하는 앱을 마이그레이션할 때는 다음 사항에 유의하세요:

- **`temperature`**: 반드시 `1` (이거나 생략해야 합니다). O 시리즈 모델은 다른 값을 허용하지 않습니다.
- **`max_completion_tokens` → `max_output_tokens`**: Azure 전용 `max_completion_tokens` 을 사용하는 앱은 다음으로 전환해야 합니다 `max_output_tokens`. 높은 값을 설정하세요 (4096+) 추론 토큰도 한도에 포함되기 때문입니다.
- **`reasoning_effort`**: 앱에서 `reasoning_effort` (low/medium/high)를 사용한다면 그대로 유지하세요. Responses API는 O 시리즈 모델에서 이 매개변수를 지원합니다.
- **스트리밍 동작**: O 시리즈 모델은 텍스트 델타 이벤트를 내보내기 전에 추론이 완료될 때까지 출력을 버퍼링할 수 있습니다. 스트리밍은 계속 작동하지만 첫 `response.output_text.delta` 는 GPT 모델보다 더 오래 지연된 후 도착할 수 있습니다.
- **`top_p`**: O 시리즈에서는 지원되지 않으므로 사용 중이면 제거하세요.
- **도구 사용**: O 시리즈 모델은 GPT 모델과 마찬가지로 Responses API를 통해 도구를 지원하지만 도구 호출 오케스트레이션 품질은 모델마다 다릅니다.

**조치 — 사전 모델 안내**: 검사 단계에서 앱이 대상으로 하는 모델을 확인하세요 (배포 이름, 환경 변수, 구성). 모델이 `gpt-4.1` (gpt-4.1 이상이 아닌 경우)사용자에게 사전에 다음을 안내하세요:
- 현재 모델에서도 기본 텍스트, 채팅, 스트리밍 및 도구 기능은 마이그레이션 후 작동합니다.
- 최신 모델은 (`gpt-5.1`, `gpt-5.2`) 더 나은 도구 오케스트레이션, 구조화된 출력 적용, 추론 및 지역 간 가용성을 제공합니다.
- 준비가 되면 배포 업그레이드를 고려하도록 안내하세요. 마이그레이션을 막는 요인은 아닙니다.

모델 버전을 이유로 마이그레이션을 막거나 거부하지 마세요. 이 안내는 정보 제공용입니다.

### GitHub Models는 Responses API를 지원하지 않습니다

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) 는 Responses API를 지원하지 않습니다.**

코드베이스에 GitHub Models 코드 경로가 있다면 (을 찾아 `base_url` 을 가리키는지 확인하고 `models.github.ai` 또는 `models.inference.ai.azure.com`), **마이그레이션 중 완전히 제거하세요** . Responses API를 사용하려면 Azure OpenAI, OpenAI 또는 호환되는 로컬 엔드포인트가 필요합니다 (예: Responses를 지원하는 Ollama).

검사 중 조치:
- 제거할 GitHub Models 코드 경로가 있는지 표시하세요.

---

## 프레임워크 마이그레이션

많은 앱은 OpenAI 위에 고수준 프레임워크를 사용합니다. 이러한 앱을 마이그레이션할 때는 기반 OpenAI 호출뿐 아니라 프레임워크 자체 API도 변경됩니다.

### Microsoft Agent Framework (MAF)

**먼저 MAF 버전을 확인하세요** — 마이그레이션 방법은 MAF 1.0.0 이상을 사용하는지, 1.0.0 이전 베타 버전을 사용하는지에 따라 달라집니다/rc.

#### MAF 1.0.0 이상 (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **은 이미 Responses API를 사용합니다** — 마이그레이션이 필요하지 않습니다. 코드베이스에서 다음 레거시를 사용한다면 `OpenAIChatCompletionClient` (은 다음을 사용하므로 `chat.completions.create`)이것으로 교체하세요 `OpenAIChatClient`.

| 이전 | 이후 |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

버전을 확인하려면: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0 이전 (베타/rc 릴리스)

MAF 1.0.0 이전 버전에서는 `OpenAIChatClient` 이 Chat Completions를 사용했습니다. 다음 버전으로 업그레이드하세요 `agent-framework-openai>=1.0.0` 에서는 `OpenAIChatClient` 기본적으로 Responses API를 사용합니다.

다른 변경은 필요하지 않습니다. `Agent` 및 도구 API는 그대로 유지됩니다.

### LangChain (`langchain-openai`)

추가 `use_responses_api=True` 을 다음에 `ChatOpenAI()`. 또한 응답 접근 방식을 다음에서 변경하세요 `.content` 로 `.text`.

| 이전 | 이후 |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

전체 이전/이후 코드 예시는 [cheat-sheet.md](./references/cheat-sheet.md).

---

## 프런트엔드 마이그레이션 지침

> **Responses API는 서버 측에서 처리해야 합니다.** Python 백엔드를 마이그레이션하고 프런트엔드의 HTTP 계약은 변경하지 마세요. 단, 백엔드가 단순 전달 계층이라면 Responses 요청 형식을 채택해 변환 계층을 없애는 방안을 고려하세요. 프런트엔드가 클라이언트 측 키로 OpenAI를 직접 호출한다면 먼저 해당 호출을 백엔드로 옮기세요.

### `@microsoft/ai-chat-protocol` 사용 중단

해당 `@microsoft/ai-chat-protocol` npm 패키지는 사용이 중단되었으며 다음으로 교체해야 합니다 [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). 프런트엔드에서 이를 발견하면:

1. CDN 스크립트 태그를 교체하세요:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. 다음 항목을 제거하세요 `AIChatProtocolClient` 인스턴스화 (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. 다음을 다음으로 교체하세요 `client.getStreamedCompletion(messages)` 백엔드 스트리밍 엔드포인트를 직접 `fetch()` 호출하도록 하세요
4. 다음을 다음으로 교체하세요 `for await (const response of result)` 로 `for await (const chunk of readNDJSONStream(response.body))`.
5. 속성 접근을 다음에서 업데이트하세요 `response.delta.content` / `response.error` 로 `chunk.delta.content` / `chunk.error`.

---

## 목표

- Azure OpenAI에서 Chat Completions 또는 레거시 Completions를 사용하는 모든 Python 호출 지점을 파악합니다.
- Python 코드베이스의 마이그레이션 계획과 진행 순서를 제안합니다.
- Responses API로 전환하기 위해 안전하고 최소한의 수정을 적용합니다.
- 호출자가 Responses 출력 스키마를 사용하도록 업데이트합니다. 하위 호환 래퍼는 사용하지 않습니다.
- 테스트 실행/및 린트 실행; 마이그레이션으로 발생한 사소한 문제를 수정합니다.
- 검토하기 쉬운 작은 변경 세트를 준비하고 diff와 함께 최종 요약을 제공합니다 (커밋하지 마세요).

---

## 보호 지침

- git 작업 공간 내의 파일만 수정하세요. 외부에는 절대 쓰지 마세요.
- 하위 호환성 우회 코드를 유지하지 말고 새 API 형식으로 코드를 마이그레이션하세요.
- 흔적만 남은/전환 주석이나 백업 파일을 남기지 마세요.
- 이전에 스트리밍을 사용했다면 스트리밍 의미를 보존하고, 그렇지 않으면 비스트리밍을 사용하세요.
- 승인 모드인 경우 명령이나 네트워크 호출을 실행하기 전에 승인을 요청하세요.
- 실행하지 마세요 `git add`/`git commit`/`git push`; 작업 트리만 수정하세요.

---

## 0단계: Azure OpenAI 클라이언트 마이그레이션 (필수 조건)

코드베이스에서 다음을 사용한다면 `AzureOpenAI` 또는 `AsyncAzureOpenAI` 생성자를 사용하는 경우 먼저 표준 `OpenAI` / `AsyncOpenAI` 생성자로 마이그레이션하세요. Azure 전용 생성자는 다음에서 사용 중단되었습니다 `openai>=1.108.1`.

### v1 API 경로를 사용하는 이유

새 `/openai/v1` 엔드포인트는 다음 표준 `OpenAI()` 클라이언트를 사용하며 `AzureOpenAI()`이 필요 없고 `api_version` OpenAI와 Azure OpenAI에서 동일하게 작동합니다. 동일한 클라이언트 코드는 이후 버전에도 사용할 수 있으며 버전 관리가 필요하지 않습니다.

### 주요 변경 사항

| 이전 | 이후 |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | 완전히 제거 |

### 정리 체크리스트

- 제거 `api_version` 클라이언트 생성 시 사용하는 인수입니다.
- 제거 `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` 환경 변수를 다음에서 `.env`, 앱 설정 및 Bicep 인프라 파일에서 제거하세요./인프라 파일에서 제거하세요.
- 이름 변경 `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` 에서 `.env`, 앱 설정, Bicep 인프라 및 테스트 픽스처에서/인프라 및 테스트 픽스처에서 (표준 Azure Identity SDK 규칙).
- 확인 `openai>=1.108.1` 에서 `requirements.txt` 또는 `pyproject.toml`.

### 환경 변수 마이그레이션

| 이전 환경 변수 | 조치 | 참고 |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | <strong>제거</strong> | 아니요 `api_version` v1 엔드포인트에서는 필요하지 않음 |
| `AZURE_OPENAI_API_VERSION` | <strong>제거</strong> | 위와 동일 |
| `AZURE_OPENAI_CLIENT_ID` | **이름 변경** → `AZURE_CLIENT_ID` | 표준 Azure Identity SDK 규칙: `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | <strong>유지</strong> | 다음 생성에 여전히 필요함 `base_url` 구성 |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | <strong>유지</strong> | 다음으로 사용됨 `model` 매개변수로 `responses.create` |
| `AZURE_OPENAI_API_KEY` | <strong>유지</strong> | 다음으로 사용됨 `api_key` 키 기반 인증용 |

클라이언트 설정 코드 예시는 (동기, 비동기, EntraID, API 키, 다중 테넌트)에 대한 내용은 [cheat-sheet.md](./references/cheat-sheet.md).

---

## 1단계: 레거시 호출 지점 감지

다음을 실행하세요 [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) 마이그레이션이 필요한 모든 호출 지점을 찾는 스크립트:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

또는 다음 검색을 수동으로 실행하세요. 일치하는 항목은 모두 마이그레이션 대상입니다:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### 휴리스틱 (감지 및 재작성)

- **Chat Completions 클라이언트**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure 클라이언트 생성자**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- <strong>도구</strong>: 중첩 형식의 함수 호출 도구 정의를 변환 (`{"type": "function", "function": {"name": ...}}`) 하여 Responses의 평면 형식으로 변경 (`{"type": "function", "name": ...}`); 다음 사용 `tool_choice`; 도구 결과는 다음으로 반환 `{"type": "function_call_output", "call_id": ..., "output": ...}` 항목 (아님 `{"role": "tool", ...}`).
- **도구 왕복 호출**: 모델이 함수 호출을 반환하면 다음 항목을 추가합니다 `response.output` 대화에 항목을 추가합니다 (수동 `{"role": "assistant", "tool_calls": [...]}` dict), 그런 다음 추가합니다 `function_call_output` 각 결과에 해당하는 항목을 추가합니다.
- **퓨샷 도구 예제**: 대화에 하드코딩된 도구 호출 예제가 포함되어 있으면 이를 다음으로 변환합니다 `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` 항목. ID는 다음으로 시작해야 합니다 `fc_`.
- **`pydantic_function_tool()`**: 이 헬퍼는 여전히 이전의 중첩 형식을 생성하며 **호환되지 않습니다** 와 `responses.create()`. 수동 도구 정의나 평탄화 래퍼로 교체하세요.
- **다중 턴**: 앱에서 대화 기록을 유지하고 이전 턴을 다음을 통해 전달합니다 `input` 항목.
- **형식 지정**: Chat의 최상위 항목을 `response_format` 로 `text.format` Responses에서 교체합니다. 표준 형식: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **콘텐츠 항목**: Chat `content[].type: "text"` 을 Responses로 교체합니다 `content[].type: "input_text"` 사용자 및/시스템 턴에 사용합니다.
- **이미지 콘텐츠 항목**: Chat `content[].type: "image_url"` 을 Responses로 교체합니다 `content[].type: "input_image"`. 이때 `image_url` 필드가 중첩 객체에서 `{"url": "..."}` 평면 문자열로 바뀝니다. 이전 및/이후 예시는 치트 시트를 참조하세요.
- **추론 노력**: **다음 경우에만 마이그레이션합니다 `reasoning` 원래 코드에 이미 있는 경우**.
- **콘텐츠 필터 오류 처리**: 오류 본문 구조가 변경되었습니다. Chat Completions는 다음을 사용했지만 `error.body["innererror"]["content_filter_result"]` (단수형)Responses API는 다음을 사용합니다 `error.body["content_filters"][0]["content_filter_results"]` (배열 내부의 복수형). 다음에 접근하는 코드는 `innererror` 오류가 발생합니다 `KeyError`. 새 경로를 사용하도록 수정하세요.
- **원시 HTTP 호출**: 앱에서 Azure OpenAI REST API를 직접 호출하는 경우 (다음을 통해 `requests`, `httpx`등) 을 사용해 `/openai/deployments/{name}/chat/completions?api-version=...`을 사용하도록 수정합니다 `/openai/v1/responses`. 요청 본문이 변경됩니다: `messages` → `input`을 추가하고 `max_output_tokens` 및 `store: false`을 제거합니다 `api-version` 쿼리 매개변수. 응답 본문이 변경됩니다: `choices[0].message.content` → `output[0].content[0].text` (참고: `output_text` 는 SDK 편의 속성이며 원시 REST JSON에는 없습니다).

---

## 2단계: 마이그레이션 적용

### 마이그레이션 참고 사항 (Chat Completions → Responses)

- **마이그레이션해야 하는 이유**: Responses는 텍스트, 도구 및 스트리밍을 위한 통합 API이며, Chat Completions는 레거시입니다. GPT-5에서 최상의 성능을 얻으려면 Responses를 사용해야 합니다.
- **HTTP**: Azure 엔드포인트가 다음에서 `/openai/deployments/{name}/chat/completions` 으로 변경됩니다 `/openai/v1/responses`.
- <strong>필드</strong>: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` 은 그대로 유지됩니다.
- **형식 지정**: `response_format` → `text.format` 올바른 객체 형식으로
- **콘텐츠 항목**: Chat `content[].type: "text"` 을 Responses로 교체합니다 `content[].type: "input_text"` 시스템 및/사용자 턴에 사용합니다.
- **이미지 콘텐츠 항목**: Chat `content[].type: "image_url"` 을 Responses로 교체합니다 `content[].type: "input_image"`. 다음의 `image_url` 필드를 `{"image_url": {"url": "..."}}` 에서 `{"image_url": "..."}` (HTTPS URL 또는 `data:image/...;base64,...` 데이터 URI 중 하나인 일반 문자열로 평탄화합니다).

### 매개변수 매핑 참조

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (항목 배열) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (객체) |
| `temperature` | `temperature` (변경 없음) |
| `stop` | `stop` (변경 없음) |
| `frequency_penalty` | `frequency_penalty` (변경 없음) |
| `presence_penalty` | `presence_penalty` (변경 없음) |
| `tools` / 함수 호출 | `tools` (변경 없음) |
| `seed` | <strong>제거</strong> (지원되지 않음) |
| `store` | `store` (다음으로 설정 `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (평면 문자열) |

완전한 이전 및/이후 코드 예제는 다음을 참조하세요 [cheat-sheet.md](./references/cheat-sheet.md).

테스트 인프라 마이그레이션의 경우 (모의 객체, 스냅샷, 어설션)은 다음을 참조하세요 [test-migration.md](./references/test-migration.md).

오류 및 주의 사항의 문제 해결 방법은 다음을 참조하세요 [troubleshooting.md](./references/troubleshooting.md).

---

## 데이터 보존 및 상태

- 다음을 설정합니다 `store: false` 모든 Responses 요청에서.
- 이전 메시지 ID나 서버 저장 컨텍스트에 의존하지 마세요. 상태는 클라이언트에서 관리하고 메타데이터를 최소화하세요.

---

## 수락 기준

### 코드 수준 검사 항목 (모두 통과해야 합니다)

- [ ] 다음과 일치하는 항목이 없어야 합니다 `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` 마이그레이션된 파일에서.
- [ ] 다음과 일치하는 항목이 없어야 합니다 `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — 모든 생성자는 다음을 사용해야 합니다 `OpenAI`/`AsyncOpenAI` v1 엔드포인트와 함께.
- [ ] 다음과 일치하는 항목이 없어야 합니다 `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models 코드 경로를 제거했습니다.
- [ ] 다음과 일치하는 항목이 없어야 합니다 `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ 코드는 다음을 사용합니다 `OpenAIChatClient` (Responses API를 사용하는). 1.0.0 이전 버전에서는 다음으로 업그레이드합니다 `agent-framework-openai>=1.0.0`.
- [ ] 모든 `ChatOpenAI(...)` 호출에 다음이 포함되어야 합니다 `use_responses_api=True`.
- [ ] 다음과 일치하는 항목이 없어야 합니다 `rg "choices\[0\]"` — 모든 응답 접근에서 다음을 사용합니다 `resp.output_text` 또는 Responses 출력 스키마.
- [ ] 최상위 수준에 다음이 없어야 합니다 `response_format` 모든 구조화된 출력은 다음을 사용합니다 `text={"format": {...}}`.
- [ ] `openai>=1.108.1` 및 `azure-identity` 다음 중 하나에서 `requirements.txt` 또는 `pyproject.toml`; 종속성을 다시 설치했습니다.
- [ ] `store=False` 모든 `responses.create` 호출에 설정되어야 합니다.
- [ ] 클라이언트 생성 시 다음이 없어야 합니다 `api_version` 환경 파일과 인프라에서 제거했습니다. `AZURE_OPENAI_API_VERSION` 환경 파일과 인프라에서 제거했습니다.

### 테스트 인프라 검사 항목 (모두 통과해야 합니다)

- [ ] 다음과 일치하는 항목이 없어야 합니다 `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] 다음과 일치하는 항목이 없어야 합니다 `rg "_azure_ad_token_provider" tests/` — 어설션을 업데이트하여 다음을 확인합니다 `isinstance(client, AsyncOpenAI)` 또는 `base_url`.
- [ ] 다음과 일치하는 항목이 없어야 합니다 `rg "prompt_filter_results|content_filter_results" tests/` — Azure 전용 필터 모의 객체를 제거했습니다.
- [ ] 모의 픽스처는 다음을 사용합니다 `kwargs.get("input")` 대신 `kwargs.get("messages")`.
- [ ] 스냅샷 / 골든 파일을 Responses 스트리밍 형식에 맞게 업데이트했습니다 (다음이 없어야 합니다 `choices[0]`, `function_call`, `logprobs`등).
- [ ] `pytest` 모든 테스트 업데이트 후 실패 없이 통과합니다.

### 동작 검사 항목 (수동 또는 테스트 하네스를 통해 확인합니다)

- [ ] **기본 완료**: 비스트리밍 `responses.create` 비어 있지 않은 결과를 반환합니다 `output_text`.
- [ ] **스트림 동등성**: 원래 코드가 스트리밍을 사용했다면 마이그레이션된 코드도 스트리밍하며 다음을 생성합니다 `response.output_text.delta` 비어 있지 않은 델타가 포함된 이벤트.
- [ ] **구조화된 출력**: 다음을 사용하는 경우 `text.format` 을 사용하여 `json_schema`, `json.loads(resp.output_text)` 성공하고 스키마와 일치합니다.
- [ ] **도구 호출 루프**: 도구를 사용하는 경우 모델이 도구 호출을 생성하고, 앱이 이를 실행하며, 후속 요청이 최종 결과를 반환합니다 `output_text` (무한 루프가 없어야 합니다).
- [ ] **비동기 동등성**: 을 사용했다면 `AsyncAzureOpenAI` 다음이 `AsyncOpenAI` 와 동등하게 작동합니다 `await`.
- [ ] <strong>오류율</strong>: 새로운 400 또는/401/마이그레이션 전 기준선과 비교해 404 오류가 없어야 합니다.

### 산출물

- 요약에는 수정된 파일, 레거시 호출 위치의 이전 및/이후 개수, 다음 단계가 포함됩니다.
- 변경 사항은 작업 트리 편집 내용으로만 구성됩니다 (커밋하지 않음).

---

## SDK 버전 요구 사항

| 패키지 | 최소 버전 |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | 최신 버전 (EntraID 인증용) |

---

## 참고 자료

- [치트 시트 — 모든 코드 조각](./references/cheat-sheet.md)
- [테스트 마이그레이션 — 모의 객체, 스냅샷, 어설션](./references/test-migration.md)
- [문제 해결 — 오류, 위험 표, 주의 사항](./references/troubleshooting.md)
- [detect_legacy.py — 자동 스캐너](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI 스타터 키트](https://aka.ms/openai/start)
- [Azure OpenAI Responses API 문서](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API 버전 수명 주기](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API 참조](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->