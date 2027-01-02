---
name: jupyter-notebook
---
# Jupyter Notebook 스킬

두 가지 주요 모드에 맞춰 깔끔하고 재현 가능한 Jupyter 노트북을 만듭니다:

- 실험 및 탐색적 분석
- 튜토리얼 및 교육용 단계별 안내

일관된 구조를 유지하고 JSON 오류를 줄이려면 포함된 템플릿과 헬퍼 스크립트를 우선 사용하세요.

## 사용 시점
- 새 `.ipynb` 노트북을 처음부터 만듭니다.
- 거친 메모나 스크립트를 구조화된 노트북으로 변환합니다.
- 기존 노트북을 재현성과 훑어보기 쉬운 구조로 리팩터링합니다.
- 다른 사람이 읽거나 다시 실행할 실험 또는 튜토리얼을 만듭니다.

## 의사 결정 트리
- 요청이 탐색적, 분석적 또는 가설 중심인 경우 다음을 선택합니다 `experiment`.
- 요청이 교육용, 단계별 또는 특정 대상에 맞춘 경우 다음을 선택합니다 `tutorial`.
- 기존 노트북을 편집하는 경우 리팩터링으로 간주하고, 의도를 보존하면서 구조를 개선합니다.

## 스킬 경로 (한 번 설정)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

사용자 범위 스킬은 다음 위치에 설치됩니다 `$CODEX_HOME/skills` (기본값: `~/.codex/skills`).

## 워크플로
1. 의도를 확정합니다.
노트북 유형을 파악합니다: `experiment` 또는 `tutorial`.
목표, 대상 독자, 그리고 "완료"의 기준을 정합니다.

2. 템플릿에서 기본 골격을 만듭니다.
원시 노트북 JSON을 직접 작성하지 않도록 헬퍼 스크립트를 사용합니다.

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind experiment \
  --title "Compare prompt variants" \
  --out output/jupyter-notebook/compare-prompt-variants.ipynb
```

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind tutorial \
  --title "Intro to embeddings" \
  --out output/jupyter-notebook/intro-to-embeddings.ipynb
```

3. 작고 실행 가능한 단계들로 노트북을 채웁니다.
각 코드 셀은 한 단계에 집중하도록 합니다.
목적과 예상 결과를 설명하는 짧은 마크다운 셀을 추가합니다.
짧은 요약으로 충분하다면 크고 불필요한 출력을 피합니다.

4. 적절한 패턴을 적용합니다.
실험의 경우 다음을 따릅니다 `references/experiment-patterns.md`.
튜토리얼의 경우 다음을 따릅니다 `references/tutorial-patterns.md`.

5. 기존 노트북을 안전하게 편집합니다.
노트북 구조를 보존하고, 처음부터 끝까지의 흐름을 개선하는 경우가 아니라면 셀 순서를 바꾸지 않습니다.
전체를 다시 쓰기보다 필요한 부분만 수정합니다.
원시 JSON을 직접 편집해야 한다면 먼저 검토할 항목은 `references/notebook-structure.md` 입니다.

6. 결과를 검증합니다.
환경이 허용하는 경우 노트북을 처음부터 끝까지 실행합니다.
실행할 수 없는 경우 그 사실을 명확히 밝히고 로컬에서 검증하는 방법을 안내합니다.
최종 점검 목록을 사용합니다 `references/quality-checklist.md`.

## 템플릿 및 헬퍼 스크립트
- 템플릿 위치: `assets/experiment-template.ipynb` 및 `assets/tutorial-template.ipynb`.
- 헬퍼 스크립트는 템플릿을 불러오고, 제목 셀을 업데이트한 다음 노트북을 저장합니다.

스크립트 경로:
- `$JUPYTER_NOTEBOOK_CLI` (기본 설치 위치: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## 임시 파일 및 출력 규칙
- 사용합니다 `tmp/jupyter-notebook/` 중간 파일에 사용하고, 완료 후 삭제합니다.
- 최종 산출물은 다음 위치에 저장합니다 `output/jupyter-notebook/` 이 저장소에서 작업할 때.
- 안정적이고 설명적인 파일 이름을 사용합니다 (예를 들어, `ablation-temperature.ipynb`).

## 종속성 (필요한 경우에만 설치)
우선 사용합니다 `uv` 종속성 관리에 사용합니다.

로컬 노트북 실행을 위한 선택적 Python 패키지:

```bash
uv pip install jupyterlab ipykernel
```

포함된 기본 골격 생성 스크립트는 Python 표준 라이브러리만 사용하며 추가 종속성이 필요하지 않습니다.

## 환경
필수 환경 변수는 없습니다.

## 참조 안내
- `references/experiment-patterns.md`: 실험 구조 및 휴리스틱.
- `references/tutorial-patterns.md`: 튜토리얼 구조 및 교육 흐름.
- `references/notebook-structure.md`: 노트북 JSON 형식 및 안전한 편집 규칙.
- `references/quality-checklist.md`: 최종 검증 체크리스트.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->