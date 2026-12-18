---
name: jupyter-notebook
---
# Jupyter Notebook 技能

建立整潔、可重現的 Jupyter Notebook，適用於兩種主要模式：

- 實驗及探索性分析
- 教學及以教學為導向的逐步講解

優先使用隨附的範本和輔助指令碼，以保持結構一致並減少 JSON 錯誤。

## 使用時機
- 建立新的 `.ipynb` 從頭開始。
- 將粗略筆記或指令碼轉換成結構化的筆記本。
- 重構現有筆記本，令其更具可重現性且更易瀏覽。
- 建立供他人閱讀或重新執行的實驗或教學內容。

## 判斷流程
- 如果要求屬於探索性、分析性或以假設為導向，請選擇 `experiment`.
- 如果要求屬於教學性、按步驟進行或針對特定受眾，請選擇 `tutorial`.
- 如果要編輯現有筆記本，請將其視為重構：保留原意並改善結構。

## 技能路徑 (設定一次)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

使用者層級的技能會安裝於 `$CODEX_HOME/skills` (預設： `~/.codex/skills`).

## 工作流程
1. 確定意圖。
識別筆記本類型： `experiment` 或 `tutorial`.
記錄目標、受眾，以及怎樣才算「完成」。

2. 以範本建立基本架構。
使用輔助指令碼，避免手動撰寫原始筆記本 JSON。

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

3. 以小步驟填寫筆記本，並確保每步都可執行。
讓每個程式碼儲存格專注於一個步驟。
加入簡短的 Markdown 儲存格，說明目的和預期結果。
若簡短摘要已足夠，請避免產生大量冗長輸出。

4. 套用合適的模式。
對於實驗，請遵循 `references/experiment-patterns.md`.
對於教學內容，請遵循 `references/tutorial-patterns.md`.

5. 安全地編輯現有筆記本。
保留筆記本結構；除非有助於呈現由上而下的脈絡，否則避免重新排列儲存格。
優先進行有針對性的編輯，而非全面重寫。
如必須編輯原始 JSON，請先查閱 `references/notebook-structure.md` 。

6. 驗證結果。
在環境允許時，由上而下執行筆記本。
如果無法執行，請明確說明，並指出如何在本機驗證。
使用 `references/quality-checklist.md`.

## 範本及輔助指令碼
- 範本位於 `assets/experiment-template.ipynb` 及 `assets/tutorial-template.ipynb`.
- 輔助指令碼會載入範本、更新標題儲存格，並寫入筆記本。

指令碼路徑：
- `$JUPYTER_NOTEBOOK_CLI` (已安裝時的預設值： `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## 暫存檔及輸出慣例
- 使用 `tmp/jupyter-notebook/` 作為中間檔案；完成後請刪除。
- 在此儲存庫中工作時，將最終成果寫入 `output/jupyter-notebook/` 之下。
- 使用穩定且具描述性的檔名 (例如， `ablation-temperature.ipynb`).

## 相依項目 (只在需要時安裝)
優先使用 `uv` 進行相依性管理。

可選用於在本機執行筆記本的 Python 套件：

```bash
uv pip install jupyterlab ipykernel
```

隨附的基本架構指令碼僅使用 Python 標準程式庫，不需要額外的相依項目。

## 環境
沒有必需的環境變數。

## 參考資料索引
- `references/experiment-patterns.md`：實驗結構及啟發式方法。
- `references/tutorial-patterns.md`：教學結構及教學流程。
- `references/notebook-structure.md`：筆記本 JSON 結構及安全編輯規則。
- `references/quality-checklist.md`：最終驗證清單。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->