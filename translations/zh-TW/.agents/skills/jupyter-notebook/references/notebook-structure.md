# Notebook 結構

Jupyter notebook 是具有以下高階結構的 JSON 文件：

- `nbformat` 以及 `nbformat_minor`
- `metadata`
- `cells` (Markdown 和程式碼儲存格的清單)

以程式方式編輯 `.ipynb` 檔案時：

- 保留 `nbformat` 以及 `nbformat_minor` 範本中的內容。
- 將 `cells` 保留為有順序的清單；除非有意為之，否則不要重新排序。
- 對於程式碼儲存格，將 `execution_count` 設為 `null` （若未知）。
- 對於程式碼儲存格，將 `outputs` 設為空清單，以建立初始架構。
- 對於 Markdown 儲存格，保留 `cell_type="markdown"` 以及 `metadata={}`.

優先使用隨附範本或 `new_notebook.py` (例如， `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) 來建立初始架構，而不是手動編寫原始 notebook JSON。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->