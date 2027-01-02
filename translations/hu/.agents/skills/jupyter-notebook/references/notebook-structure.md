# A notebook szerkezete

A Jupyter-notebookok JSON-dokumentumok, amelyek magas szintű szerkezete a következő:

- `nbformat` és `nbformat_minor`
- `metadata`
- `cells` (markdown- és kódcellák listája)

A `.ipynb` fájlok programozott szerkesztésekor:

- Őrizze meg `nbformat` és `nbformat_minor` a sablonból származó értékeket.
- Tartsa meg `cells` rendezett listaként; csak szándékosan rendezze át.
- Kódcellák esetén állítsa be a(z) `execution_count` értékét `null` ha nem ismert.
- Kódcellák esetén állítsa be a(z) `outputs` üres listára, amikor vázat hoz létre.
- Markdowncellák esetén tartsa meg a(z) `cell_type="markdown"` és a(z) `metadata={}`.

Inkább a mellékelt sablonokból vagy `new_notebook.py` (például `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) kiindulva hozzon létre vázat a nyers notebook-JSON kézi megírása helyett.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->