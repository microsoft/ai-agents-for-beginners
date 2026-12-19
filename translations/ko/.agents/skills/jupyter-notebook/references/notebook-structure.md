# 노트북 구조

Jupyter 노트북은 다음과 같은 상위 수준 구조를 갖는 JSON 문서입니다:

- `nbformat` 및 `nbformat_minor`
- `metadata`
- `cells` (Markdown 및 코드 셀의 목록)

프로그래밍 방식으로 `.ipynb` 파일을 편집할 때:

- 유지할 `nbformat` 및 `nbformat_minor` 을 템플릿에서 가져옵니다.
- 유지할 때 `cells` 는 순서가 있는 목록으로 두고, 의도적인 경우가 아니라면 순서를 바꾸지 마세요.
- 코드 셀에서는 `execution_count` 을 `null` 로 설정합니다(값을 알 수 없는 경우).
- 코드 셀에서는 `outputs` 을 스캐폴딩할 때는 빈 목록으로 설정합니다.
- Markdown 셀에서는 다음 항목을 유지합니다: `cell_type="markdown"` 및 `metadata={}`.

번들에 포함된 템플릿이나 `new_notebook.py` (예를 들어, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) 를 사용해 원시 노트북 JSON을 직접 작성하는 대신 스캐폴딩하는 것을 권장합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->