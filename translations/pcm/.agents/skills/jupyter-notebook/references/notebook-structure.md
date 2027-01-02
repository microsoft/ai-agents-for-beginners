# Structure of Notebook

Jupyter notebooks na JSON documents wey get dis high-level shape:

- `nbformat` and `nbformat_minor`
- `metadata`
- `cells` (one list of markdown and code cells)

When you dey edit `.ipynb` files with program:

- Keep `nbformat` and `nbformat_minor` from the template.
- Make sure say you keep `cells` as one ordered list; no rearrange am unless you mean to.
- For code cells, set `execution_count` to `null` when you no know am.
- For code cells, set `outputs` to an empty list when you dey scaffold.
- For markdown cells, keep `cell_type="markdown"` and `metadata={}`.

E better make you scaffold from the bundled templates or `new_notebook.py` (for example, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) instead of writing raw notebook JSON by hand.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->