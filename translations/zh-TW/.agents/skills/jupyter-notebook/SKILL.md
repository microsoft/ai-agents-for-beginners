---
name: jupyter-notebook
---
# Jupyter Notebook 技能

為以下兩種主要用途建立整潔、可重現的 Jupyter Notebook：

- 實驗與探索性分析
- 教學與教學導向的逐步指南

優先使用隨附的範本和輔助指令碼，以維持一致的結構並減少 JSON 錯誤。

## 使用時機
- 從頭 `.ipynb` 建立新的筆記本。
- 將粗略筆記或指令碼轉換成結構化的筆記本。
- 重構現有筆記本，讓它更具可重現性且易於瀏覽。
- 建立供他人閱讀或重新執行的實驗或教學內容。

## 決策樹
- 如果需求是探索性、分析性或以假設為導向，請選擇 `experiment`.
- 如果需求是教學性、循序漸進或針對特定受眾，請選擇 `tutorial`.
- 如果是編輯現有筆記本，請將其視為重構：保留原意並改善結構。

## 技能路徑 (設定一次)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

使用者範圍的技能會安裝於 `$CODEX_HOME/skills` (預設： `~/.codex/skills`).

## 工作流程
1. 明確界定目的。
判斷筆記本類型： `experiment` 或 `tutorial`.
說明目標、受眾，以及如何判定「完成」。

2. 使用範本建立架構。
使用輔助指令碼，以避免手動撰寫原始筆記本 JSON。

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

3. 將筆記本內容拆分為小型、可執行的步驟。
讓每個程式碼儲存格專注於一個步驟。
加入簡短的 Markdown 儲存格，說明目的與預期結果。
若簡短摘要已足夠，就避免產生龐大且雜亂的輸出。

4. 套用合適的模式。
實驗請遵循 `references/experiment-patterns.md`.
教學請遵循 `references/tutorial-patterns.md`.

5. 安全地編輯現有筆記本。
保留筆記本結構；除非調整儲存格順序能改善由上而下的敘述脈絡，否則不要調整順序。
盡量採用針對性編輯，而非全面改寫。
若必須直接編輯原始 JSON，請檢視 `references/notebook-structure.md` 再進行。

6. 驗證結果。
若環境允許，請從頭到尾執行筆記本。
若無法執行，請明確說明，並指出如何在本機驗證。
使用 `references/quality-checklist.md`.

## 範本與輔助指令碼
- 範本位於 `assets/experiment-template.ipynb` 以及 `assets/tutorial-template.ipynb`.
- 輔助指令碼會載入範本、更新標題儲存格，並寫入筆記本。

指令碼路徑：
- `$JUPYTER_NOTEBOOK_CLI` (預設安裝位置： `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## 暫存與輸出慣例
- 使用 `tmp/jupyter-notebook/` 作為中間檔案的存放位置；完成後請刪除。
- 將最終產出寫入 `output/jupyter-notebook/` 在此儲存庫中工作時。
- 使用穩定且具描述性的檔名 (例如， `ablation-temperature.ipynb`).

## 相依性 (僅在需要時安裝)
優先使用 `uv` 管理相依性。

用於在本機執行筆記本的選用 Python 套件：

```bash
uv pip install jupyterlab ipykernel
```

隨附的架構建立指令碼僅使用 Python 標準函式庫，不需要額外相依性。

## 環境
沒有必要的環境變數。

## 參考資料索引
- `references/experiment-patterns.md`：實驗結構與啟發式指南。
- `references/tutorial-patterns.md`：教學結構與教學流程。
- `references/notebook-structure.md`：筆記本 JSON 結構與安全編輯規則。
- `references/quality-checklist.md`：最終驗證檢查清單。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->