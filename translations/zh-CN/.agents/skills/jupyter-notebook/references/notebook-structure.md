# 笔记本结构

Jupyter 笔记本是 JSON 文档，其高层结构如下：

- `nbformat` 和 `nbformat_minor`
- `metadata`
- `cells` (Markdown 和代码单元格的列表)

以编程方式编辑 `.ipynb` 文件时：

- 保留 `nbformat` 和 `nbformat_minor` （来自模板）。
- 将 `cells` 保留为有序列表；除非有意为之，否则不要重新排序。
- 对于代码单元格，将 `execution_count` 设为 `null` （未知时）。
- 对于代码单元格，将 `outputs` 设为空列表，以便搭建框架。
- 对于 Markdown 单元格，保留 `cell_type="markdown"` 和 `metadata={}`.

最好使用随附模板进行搭建，或 `new_notebook.py` (例如， `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) 而不是手动编写原始 notebook JSON。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->