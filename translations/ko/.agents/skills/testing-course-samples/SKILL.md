---
name: testing-course-samples
---
# 강의 샘플 테스트

강의 노트북과 코드 샘플이 라이브
Microsoft Foundry / Azure OpenAI 설정에서 실행되는지 검증합니다. 저장소에는 다음 위치에 실행기가 제공됩니다
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) 이 실행기는
모든 Python 노트북을 헤드리스 방식으로 실행하고 PASS/FAIL 매트릭스를 출력합니다.

## 사용 시기
- "내 Azure 구독에서 모든 노트북 / 샘플을 검증하고 싶을 때."
- "패키지를 업그레이드하거나 모델을 변경한 후 강의를 스모크 테스트하고 싶을 때."
- "라이브 환경에서 어떤 강의가 통과하고 / 실패하는지 알고 싶을 때."

이 기능을 사용하지 <strong>마세요</strong> 배포된 (에이전트를 검증하는 *GitHub Actions의 AI Smoke Test*
를 확인하세요 [`tests/README.md`](../../../tests/README.md)). 이 스킬은
노트북을 로컬에서 실행합니다.

## 필수 조건 (먼저 확인)
Python을 시작하거나 종속 항목을 설치하기 전에 실행기와 실행할 모든 노트북의
내용을 검토하세요. 다음을 사용하면 `-List` Python을 시작하지 않고 실행할 항목을 미리 볼 수 있습니다
. 검토하지 않은 PR 브랜치나 변조된 복제본은 자격 증명이 있는 환경에서 실행하지 마세요
.

1. **Python 3.12+** 및 강의 종속 항목: `python -m pip install -r requirements.txt`
   그리고 실행기: `python -m pip install nbconvert ipykernel`.
2. **`.env` 저장소 루트에** (복사하세요 [`.env.example`](../../../../../.env.example)) 최소한 다음 항목을 포함해야 합니다:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry 프로젝트 엔드포인트
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — 더 이상 사용되지 않는 배포가 아닌 배포 (예: `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) 그리고 `AZURE_OPENAI_DEPLOYMENT`
     Azure OpenAI를 직접 호출하는 강의의 경우 (Lesson 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** 완료 — 샘플은 다음을 사용해 인증합니다 `AzureCliCredential` (Entra ID, 키 없이).
4. 모델 배포가 존재하는지 확인하세요:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## 검증 실행
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
다음 항목이 없으면 실행이 안전하게 중단됩니다 `-TrustSelectedNotebooks` 및 선택 항목
(`-Filter`, `-Only`, 또는 `-All`). `-All` 선택 필터와 함께 사용할 수 없습니다.
필터는 편의상 사용하는 선택기이지 보안 경계가 아닙니다. 와일드카드 범위가 넓으면
새로 추가된 노트북이 포함될 수 있습니다. 파일 이름만 보지 말고 선택된 내용을 검토하세요.

신뢰 확인 문구는 **샌드박스도 아니고**, 서명 검사도 아니며, 다음을 보장하지도 않습니다.
노트북이 안전하다는 점입니다. 노트북 코드는 사용자 권한으로 실행되며, 다음에 접근할 수 있습니다.
읽을 수 있는 파일 (다음도 포함됩니다 `.env`), 상속된 환경 변수, 네트워크
리소스 및 사용 가능한 Azure 자격 증명. 노트북이 Git에 추적되고 있거나 Git 트리가 깨끗하다고 해서
신뢰할 수 있는 것은 아닙니다. 악의적으로 수정된 실행기는 자체 차단 장치를 제거할 수 있습니다.
정말 신뢰할 수 없는 코드를 검사하거나 실행해야 한다면, 자격 증명이나
민감한 마운트가 없는 별도의 강제 격리 환경에서 신뢰할 수 있는 실행기를 사용하세요.

스크립트는 실행된 복사본, 노트북별 로그 및 `results.json` 를 다음 위치에 기록하고
`$env:TEMP\aiab-nbval` 실패 횟수를 종료 코드로 반환합니다.

일시적인 실패 (공유 구독의 HTTP 429 속도 제한, 간헐적인
`AzureCliCredential` 토큰 오류 또는 시간 초과) 는 자동으로 재시도합니다
(`-Retries`, 기본값은 2회이며 `-RetryDelaySeconds` 대기 시간은 기본 20초입니다). 만약
모델 배포에서 429 오류가 자주 발생한다면 구독의 GlobalStandard
TPM 할당량을 확인하세요 (`az cognitiveservices usage list -l <region>`) — 단일
배포의 용량을 늘려도 <em>구독</em> 할당량이 소진된 경우에는 도움이 되지 않습니다.

## 결과 해석
- `PASS` — 노트북이 셀 오류 없이 처음부터 끝까지 실행되었습니다.
- `FAIL` — 첫 번째 `*Error` / `*Exception` 줄이 표시됩니다. 전체 트레이스백은 출력 디렉터리의 해당
  `log_*.txt` 파일을 열어 확인하세요.
- 단일 노트북의 실패는 셀당 `-Timeout` (제한 시간)으로 제한되므로, 멈춘
  human-in-the-loop 셀은 `StdinNotImplementedError` 상태로 표시되며 계속 대기하지 않습니다.

## 추가 리소스가 필요한 강의 (해당 리소스가 없으면 실패할 것으로 예상됨)
| 강의 | 추가 요구 사항 |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, 키) — 메모리 내 대체 경로가 있습니다 |
| 11 MCP / GitHub | GitHub MCP 서버 + PAT |
| 13 memory (cognee) | `cognee` 모델 공급자로 구성됨 |
| 15 browser-use | Playwright 브라우저 설치됨 (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local 런타임 + 다운로드한 Qwen 모델 (온디바이스, 클라우드 사용 안 함) |
| `*-dotnet-*` 노트북 | .NET Interactive 커널 (기본적으로 제외됨. 다음을 사용하세요 `-IncludeDotnet`) |

## 결과 보고
강의별로 그룹화한 PASS/FAIL 표로 요약하세요. 실제 회귀 버그와
(코드/구성 버그는 수정 대상으로 분류하고) 환경 부족은 별도로 구분하세요 (Search 누락/Foundry Local/PAT),
그리고 실제 실패마다 실패한 `log_*.txt` 항목을 제시하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->