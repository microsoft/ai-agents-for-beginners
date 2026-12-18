# Struktura bilježnice

Jupyterove bilježnice JSON su dokumenti sljedećeg općeg oblika:

- `nbformat` i `nbformat_minor`
- `metadata`
- `cells` (popis ćelija Markdowna i koda)

Pri uređivanju `.ipynb` datoteka programski:

- Sačuvajte `nbformat` i `nbformat_minor` iz predloška.
- Zadržite `cells` kao uređeni popis; nemojte mijenjati redoslijed osim ako je to namjerno.
- Za ćelije koda postavite `execution_count` na `null` ako nije poznat.
- Za ćelije koda postavite `outputs` na prazan popis tijekom izrade početne strukture.
- Za ćelije Markdowna sačuvajte `cell_type="markdown"` i `metadata={}`.

Prednost dajte izradi početne strukture iz priloženih predložaka ili `new_notebook.py` (primjerice, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) umjesto ručnog pisanja sirovog JSON-a bilježnice.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->