# Štruktúra notebooku

Notebooky Jupyter sú dokumenty JSON s touto základnou štruktúrou:

- `nbformat` a `nbformat_minor`
- `metadata`
- `cells` (zoznam buniek Markdown a kódu)

Pri programovej úprave `.ipynb` súborov:

- Zachovajte `nbformat` a `nbformat_minor` zo šablóny.
- Zachovajte `cells` ako usporiadaný zoznam; jeho poradie nemeňte, pokiaľ to nie je zámerné.
- Pri bunkách s kódom nastavte `execution_count` na `null` ak nie je známy.
- Pri bunkách s kódom nastavte `outputs` na prázdny zoznam pri vytváraní kostry.
- V bunkách Markdown zachovajte `cell_type="markdown"` a `metadata={}`.

Uprednostnite vytvorenie kostry pomocou pribalených šablón alebo `new_notebook.py` (napríklad `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) namiesto ručného písania surového JSON-u notebooku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->