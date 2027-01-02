---
name: microsoft-docs
description: Azure, .NET, Agent Framework, Aspire, VS Code, GitHub 등에서 개념, 자습서, 코드
  예제를 찾기 위해 Microsoft 공식 문서를 검색합니다. 기본적으로 Microsoft Learn MCP를 사용하고, learn.microsoft.com
  외부에 있는 콘텐츠에는 Context7 및 Aspire MCP를 사용합니다.
---
# Microsoft 문서

Microsoft 기술 생태계를 위한 리서치 스킬. learn.microsoft.com 및 그 외부에 있는 문서를 다룹니다 (VS Code, GitHub, Aspire, Agent Framework 저장소).

---

## 기본값: Microsoft Learn MCP

다음 도구를 사용하여 **learn.microsoft.com의 모든 내용을 확인하세요** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows 등. 대부분의 Microsoft 문서 관련 질문에는 이 도구가 기본 도구입니다.

| 도구 | 용도 |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.com 검색 — 개념, 가이드, 튜토리얼, 구성 |
| `microsoft_code_sample_search` | Learn 문서에서 실제 작동하는 코드 스니펫을 찾습니다. 다음을 전달합니다 `language` (`python`, `csharp`등) 최상의 결과를 얻으려면 |
| `microsoft_docs_fetch` | 특정 URL의 전체 페이지 콘텐츠 가져오기 (검색 결과 발췌문만으로 충분하지 않을 때) |

사용 `microsoft_docs_fetch` 검색 후 전체 튜토리얼이나 모든 구성 옵션이 필요하거나 검색 결과 발췌문이 잘린 경우 사용하세요.

---

## 예외: 다른 도구를 사용하는 경우

다음 범주는 **외부에 있습니다** learn.microsoft.com의 범주입니다. 대신 지정된 도구를 사용하세요.

### Aspire — Aspire MCP Server 사용 (권장) 또는 Context7

Aspire 문서는 **aspire.dev**, 에 있으며 Learn에는 없습니다. 가장 적합한 도구는 Aspire CLI 버전에 따라 다릅니다:

**CLI 13.2+** (권장) — Aspire MCP 서버에는 내장 문서 검색 도구가 포함되어 있습니다:

| MCP 도구 | 설명 |
|----------|-------------|
| `list_docs` | aspire.dev에서 사용 가능한 모든 문서 목록 표시 |
| `search_docs` | aspire.dev 콘텐츠 전체를 대상으로 가중치가 적용된 어휘 검색 |
| `get_doc` | 슬러그로 특정 문서 가져오기 |

이 기능은 Aspire CLI 13.2에 포함되어 있습니다 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). 업데이트하려면: `aspire update --self --channel daily`.

**CLI 13.1** — MCP 서버는 통합 조회 기능을 제공합니다 (`list_integrations`, `get_integration_docs`) 하지만 **제공하지는 않습니다** 문서 검색은 제공하지 않습니다. 대신 Context7을 사용하세요:

| 라이브러리 ID | 용도 |
|---|---|
| `/microsoft/aspire.dev` | 기본 — 가이드, 통합, CLI 참조, 배포 |
| `/microsoft/aspire` | 런타임 소스 — API 내부 구조, 구현 세부 정보 |
| `/communitytoolkit/aspire` | 커뮤니티 통합 — Go, Java, Node.js, Ollama |

### VS Code — Context7 사용

VS Code 문서는 **code.visualstudio.com**, 에 있으며 Learn에는 없습니다.

| 라이브러리 ID | 용도 |
|---|---|
| `/websites/code_visualstudio` | 사용자 문서 — 설정, 기능, 디버깅, 원격 개발 |
| `/websites/code_visualstudio_api` | 확장 API — 웹뷰, TreeView, 명령, 기여 지점 |

### GitHub — Context7 사용

GitHub 문서는 **docs.github.com** 및 **cli.github.com**.

| 라이브러리 ID | 용도 |
|---|---|
| `/websites/github_en` | Actions, API, 저장소, 보안, 관리, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) 명령 및 플래그 |

### Agent Framework — Learn MCP와 Context7 사용

Agent Framework 튜토리얼은 learn.microsoft.com에 있습니다 (사용하세요 `microsoft_docs_search`)하지만 **GitHub 저장소에는** API 수준의 세부 정보가 있으며, 이는 게시된 문서보다 앞서 있는 경우가 많습니다. 특히 DevUI REST API 참조, CLI 옵션, .NET 통합이 그렇습니다.

| 라이브러리 ID | 용도 |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | 튜토리얼 — DevUI 가이드, 추적, 워크플로 오케스트레이션 |
| `/microsoft/agent-framework` | API 세부 정보 — DevUI REST 엔드포인트, CLI 플래그, 인증, .NET `AddDevUI`/`MapDevUI` |

**DevUI 팁:** 사용 방법 가이드는 Learn 웹사이트 소스에서 검색하고, API 수준의 세부 정보는 저장소 소스에서 검색하세요 (엔드포인트 스키마, 프록시 구성, 인증 토큰).

---

## Context7 설정

Context7을 쿼리할 때는 먼저 라이브러리 ID를 확인하세요 (세션당 한 번):

1. 호출하세요 `mcp_context7_resolve-library-id` 기술 이름을 사용하여
2. 호출하세요 `mcp_context7_query-docs` 반환된 라이브러리 ID와 구체적인 쿼리를 사용하여

---

## 효과적인 쿼리 작성

구체적으로 작성하세요 — 버전, 의도, 언어를 포함합니다:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

컨텍스트를 포함하세요:
- <strong>버전</strong> 관련 있는 경우 (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **작업 의도** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- <strong>언어</strong> 다국어 문서의 경우 (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->