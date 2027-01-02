---
name: local-ai-agents
license: MIT
description: 'Microsoft Foundry Local 및 Qwen 함수 호출 모델을 사용해 개발자 워크스테이션에서 완전히 실행되는 로컬
  우선 AI 에이전트를 구축합니다. 소형 언어 모델(SLM), OpenAI 호환 로컬 엔드포인트, 샌드박스 처리된 로컬 도구, Chroma를 사용한
  로컬 RAG, 로컬 MCP 서버, 하이브리드 클라우드/로컬 라우팅, 개인정보 보호/비용/오프라인 사용 간의 절충점을 다룹니다. AI Agents
  for Beginners의 Lesson 17을 기반으로 합니다. 다음에 사용: 에이전트를 로컬에서 실행, 오프라인 에이전트, 온디바이스 에이전트,
  Foundry Local, Qwen 함수 호출, 로컬 도구 호출, 로컬 RAG, Chroma 벡터 데이터베이스, 로컬 MCP 서버, 개인정보 보호
  에이전트, 하이브리드 로컬 및 클라우드 에이전트, 소형 언어 모델 에이전트, 내 컴퓨터에서 실행하는 엔지니어링 도우미. 다음에는 사용하지 않음:
  에이전트를 대규모로 클라우드에 배포(자세한 내용은 deploying-scalable-agents / Lesson 16 참조), 첫 번째 에이전트
  개념 구축(Lesson 01), Foundry(클라우드) 호스팅 에이전트, GPU 클러스터 / 서버 측 추론 프로비저닝.'
---
# Foundry Local과 Qwen으로 로컬 AI 에이전트 만들기

> 다음 강의를 위한 보조 스킬: [강의 17 – 로컬 AI 에이전트 만들기](../../../17-creating-local-ai-agents/README.md).
> 학습자가 추론하고, 도구를 호출하고, 문서를 검색하는 에이전트를
> 클라우드 추론 없이 자신의 컴퓨터에서만 만들 수 있도록 도와주세요. 모든
> 권장 사항은 강의 내용과 실행 가능한 노트북에 근거해야 합니다.

## 활성화 조건

학습자가 다음을 원할 때 이 스킬을 활성화하세요:
- 에이전트를 실행 **완전히 온디바이스에서** 개인정보 보호, 비용 절감 또는 오프라인 사용을 위해.
- 모델을 로컬에서 제공하고 **Foundry Local** OpenAI 호환 엔드포인트를 통해 연결하기.
- 다음을 사용해 **Qwen 함수 호출** 모델로 안정적인 로컬 도구 호출을 수행하기.
- 다음을 추가하기 **로컬 RAG** (Chroma) 또는 **로컬 MCP 서버**.
- 다음과 같은 <strong>하이브리드</strong> 로컬/클라우드 라우팅 전략을 설계하기.

## 핵심 사고 모델

SLM은 개인정보 보호, 비용 절감, 오프라인 작동을 얻는 대신 폭넓은 지식을 포기합니다. 가장 좋은
전략은 다음과 같습니다: **SLM이 오케스트레이션을 맡고, 무거운 작업은 도구가 처리하게 하세요.** 모델은
코드베이스를 <em>알</em> 필요는 없습니다. 언제 호출해야 하는지만 알면 됩니다
`read_file` 그리고 `search_docs`. 이는 도구 선택과 같은 (범위가 제한된 의사 결정
과 같은 작업에는 강점을 활용하고) 다음과 같은 약점은 피하게 합니다 (폭넓은 지식, 여러 단계를 거치는 긴
추론).

## 이 특정 구성 요소를 선택한 이유

- **Foundry Local** 은 다음을 제공하므로 **OpenAI 호환 HTTP 엔드포인트**, 클라우드 에이전트 코드를 전환할 때 다음만 변경하면 됩니다 `base_url` (그리고 로컬용 플레이스홀더 API 키를 사용합니다). 또한 자동으로 가장 적합한 빌드를 선택합니다 (CPU/GPU/NPU) 컴퓨터에 맞춰 선택합니다.
- **Qwen** 모델은 함수 호출을 위해 학습되며 형식이 올바른 도구 호출을 일관되게 생성합니다. 이것이 로컬 <em>채팅</em> 모델을 로컬 <em>에이전트</em>.
- **Chroma** 는 프로세스 내에서 실행되고 벡터를 디스크에 저장하므로 전체 RAG 파이프라인이 (임베딩 → 저장 → 검색 → 추론) 로컬에 유지됩니다.
- **MCP** 는 전송 방식이지 클라우드 서비스가 아닙니다. MCP 서버는 로컬에서 다음을 통해 실행할 수 있습니다 `stdio`.

## 설정 필수 사항

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8GB RAM은 현실적인 최소 사양입니다. GPU/또는 NPU가 있으면 도움이 되지만 필수는 아닙니다.

## 재현할 핵심 패턴

학습자에게 노트북을 안내하세요
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **샌드박스 처리된 도구**: 모든 파일 도구는 경로를 확인하고 단일 프로젝트 루트 외부의 경로를 거부합니다. 로컬에서 실행되더라도 도구는 사용자의 권한으로 실행됩니다.
- **도구 호출 루프**: OpenAI 도구 스키마로 도구를 등록하고, 요청된 도구를 로컬에서 실행한 뒤 결과를 다시 전달합니다. 최종 답변이 나올 때까지 반복합니다.
- **로컬 RAG**: 문서를 Chroma 컬렉션에 추가합니다. `search_docs` 상위 k개 청크를 반환합니다.
- **로컬 MCP**: 다음을 통해 로컬 서버에 연결합니다 `stdio`; 프로젝트 디렉터리로 범위를 제한하고 출력을 검증합니다.

## 하이브리드 라우팅 (모델 중 하나로서의 로컬 모델)

| 상황 | 실행 위치 |
|-----------|---------------|
| 민감한 데이터 / 오프라인 | 로컬 SLM |
| 간단하고 범위가 제한된 작업 | 로컬 SLM (저렴하고 빠름) |
| 민감하지 않은 데이터에 대한 어려운 다단계 추론 | 클라우드 모델 |
| 클라우드 장애 | 로컬 SLM (정상적인 성능 저하) |

이는 강의 16의 모델 라우팅 아이디어를 반영하며, 워크스테이션을 라우트 중 하나로
포함합니다. 에이전트가 완전히 실패하는 대신
품질이 저하되는 방식으로 작동하도록 로컬 폴백을 우선하는 설계를 선택하세요.

## 어시스턴트를 위한 안전장치

- 모든 파일/도구 작업의 범위를 샌드박스 처리된 프로젝트 디렉터리로 제한하세요.
- 학습자가 개인정보 보호나 오프라인 사용을 목표로 명시했다면 코드나 데이터를 클라우드로 보내지/마세요. 전체 파이프라인을 로컬에 유지하세요.
- SLM 품질에 대한 현실적인 기대치를 설정하고, 모델의 암기 지식보다 도구와 RAG에 의존하세요.
- 강의 17에는 **없다는 점에 유의하세요:** Foundry Responses 엔드포인트가 없으므로 클라우드 스모크 테스트 작업은 적용되지 않습니다. 노트북을 로컬에서 실행하여 검증하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->