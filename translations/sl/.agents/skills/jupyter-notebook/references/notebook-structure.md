# Struktura zvezka

Zvezki Jupyter so dokumenti JSON s to splošno strukturo:

- `nbformat` in `nbformat_minor`
- `metadata`
- `cells` (seznam celic Markdown in celic s kodo)

Pri programskem urejanju `.ipynb` datotek:

- Ohranite `nbformat` in `nbformat_minor` iz predloge.
- Ohranite `cells` kot urejen seznam; vrstnega reda ne spreminjajte, razen če je to namerno.
- Za celice s kodo nastavite `execution_count` na `null` če vrednost ni znana.
- Za celice s kodo nastavite `outputs` na prazen seznam pri pripravi ogrodja.
- Za celice Markdown ohranite `cell_type="markdown"` in `metadata={}`.

Pri pripravi ogrodja raje uporabite priložene predloge ali `new_notebook.py` (na primer, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) namesto da ročno ustvarjate surovi JSON zvezka.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->