---
name: jupyter-notebook
---
# Jupyter Notebook 技能

為兩種主要用途建立整潔、可重現的 Jupyter Notebook：

- 實驗及探索性分析
- 教學及以教學為主的逐步講解

優先使用隨附的範本和輔助指令碼，以確保結構一致並減少 JSON 錯誤。

## 適用時機
- 建立新的 `.ipynb` Notebook，從零開始。
- 將零散筆記或指令碼整理成結構化的 Notebook。
- 重構現有的 Notebook，令其更可重現、更易瀏覽。
- 建立供其他人閱讀或重新執行的實驗或教學內容。

## 決策樹
- 如果要求屬於探索性、分析性或以假設為導向，請選擇 `experiment`.
- 如果要求屬於教學性、循序漸進或針對特定受眾，請選擇 `tutorial`.
- 如果要編輯現有的 Notebook，請將其視為重構：保留原意並改善結構。

## 技能路徑 (只需設定一次)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

使用者範圍的技能會安裝在 `$CODEX_HOME/skills` (預設值： `~/.codex/skills`).

## 工作流程
1. 確定意圖。
識別 Notebook 類型： `experiment` 或 `tutorial`.
記下目標、受眾，以及怎樣才算「完成」。

2. 從範本建立基本架構。
使用輔助指令碼，避免手動編寫原始 Notebook JSON。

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

3. 以小而可執行的步驟填寫 Notebook。
每個程式碼儲存格只專注處理一個步驟。
加入簡短的 Markdown 儲存格，說明用途和預期結果。
如簡短摘要已足夠，就避免產生大量冗長輸出。

4. 套用合適的模式。
實驗請遵循 `references/experiment-patterns.md`.
教學請遵循 `references/tutorial-patterns.md`.

5. 編輯現有 Notebook 時要安全操作。
保留 Notebook 結構；除非有助改善由上而下的敘事流程，否則避免重新排列儲存格。
優先進行針對性編輯，而非全面重寫。
如必須編輯原始 JSON，請先檢查 `references/notebook-structure.md` 。

6. 驗證結果。
在環境允許的情況下，從頭到尾執行 Notebook。
如果無法執行，請明確說明，並指出如何在本機驗證。
使用以下的最終檢查清單 `references/quality-checklist.md`.

## 範本及輔助指令碼
- 範本位於 `assets/experiment-template.ipynb` 及 `assets/tutorial-template.ipynb`.
- 輔助指令碼會載入範本、更新標題儲存格，並寫入 Notebook。

指令碼路徑：
- `$JUPYTER_NOTEBOOK_CLI` (預設安裝位置： `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## 暫存檔及輸出慣例
- 使用 `tmp/jupyter-notebook/` 作為中間檔案；完成後刪除。
- 在此專案中工作時，請將最終產物寫入 `output/jupyter-notebook/` 。
- 使用穩定且具描述性的檔名 (例如， `ablation-temperature.ipynb`).

## 依賴項 (只在需要時安裝)
優先使用 `uv` 管理依賴項。

本機執行 Notebook 時可選用的 Python 套件：

```bash
uv pip install jupyterlab ipykernel
```

隨附的基本架構指令碼只使用 Python 標準程式庫，毋須額外依賴項。

## 環境
沒有必需的環境變數。

## 參考資料索引
- `references/experiment-patterns.md`：實驗結構及啟發式方法。
- `references/tutorial-patterns.md`：教學結構及教學流程。
- `references/notebook-structure.md`：Notebook JSON 結構及安全編輯規則。
- `references/quality-checklist.md`：最終驗證檢查清單。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->