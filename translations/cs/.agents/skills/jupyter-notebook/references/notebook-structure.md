# Struktura notebooku

Notebooky Jupyter jsou dokumenty JSON s touto základní strukturou:

- `nbformat` a `nbformat_minor`
- `metadata`
- `cells` (seznam markdownových a kódových buněk)

Při úpravách `.ipynb` souborů programově:

- Zachovejte `nbformat` a `nbformat_minor` z šablony.
- Udržujte `cells` jako uspořádaný seznam; neměňte pořadí, pokud to není záměr.
- U kódových buněk nastavte `execution_count` na `null` pokud není známo.
- U kódových buněk nastavte `outputs` na prázdný seznam při vytváření kostry.
- U markdownových buněk zachovejte `cell_type="markdown"` a `metadata={}`.

Upřednostňujte vytvoření základní struktury pomocí přibalených šablon nebo `new_notebook.py` (například `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) místo ručního vytváření surového JSON notebooku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->