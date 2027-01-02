# Jupyteri märkmiku struktuur

Jupyteri märkmikud on JSON-dokumendid, mille üldine kuju on järgmine:

- `nbformat` ja `nbformat_minor`
- `metadata`
- `cells` (markdown- ja koodilahtrite loend)

Kui muudate `.ipynb` faile programmiliselt:

- Säilitage `nbformat` ja `nbformat_minor` mallist.
- Hoidke `cells` järjestatud loendina; ärge muutke järjekorda, kui see pole tahtlik.
- Koodilahtrite puhul määrake `execution_count` väärtuseks `null` kui väärtus pole teada.
- Koodilahtrite puhul määrake `outputs` skeleti loomisel tühjaks loendiks.
- Markdown-lahtrite puhul säilitage `cell_type="markdown"` ja `metadata={}`.

Eelistage kasutada kaasasolevaid malle või `new_notebook.py` (näiteks, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) selle asemel, et kirjutada toorest märkmiku JSON-i käsitsi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->