# 筆記本結構

Jupyter 筆記本是具有以下高層結構的 JSON 文件：

- `nbformat` 及 `nbformat_minor`
- `metadata`
- `cells` (Markdown 和程式碼儲存格的清單)

以程式方式編輯 `.ipynb` 檔案時：

- 保留 `nbformat` 和 `nbformat_minor` 範本中的設定。
- 將 `cells` 保持為有序清單；除非有意為之，否則不要重新排序。
- 對於程式碼儲存格，請將 `execution_count` 設為 `null` 未知時
- 對於程式碼儲存格，請將 `outputs` 設為空清單
- 對於 Markdown 儲存格，請保留 `cell_type="markdown"` 和 `metadata={}`.

優先使用隨附範本建立骨架，或使用 `new_notebook.py` (例如， `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) 而不要手動編寫原始 notebook JSON。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->