# Notebookstruktur

Jupyter-notesbøger er JSON-dokumenter med denne overordnede struktur:

- `nbformat` og `nbformat_minor`
- `metadata`
- `cells` (en liste over markdown- og kodeceller)

Når du redigerer `.ipynb` filer programmatisk:

- Bevar `nbformat` og `nbformat_minor` fra skabelonen.
- Behold `cells` som en ordnet liste; omarranger den ikke, medmindre det er tilsigtet.
- For kodeceller skal du sætte `execution_count` til `null` når den er ukendt.
- For kodeceller skal du sætte `outputs` til en tom liste, når du opretter grundstrukturen.
- For markdownceller skal du bevare `cell_type="markdown"` og `metadata={}`.

Foretræk at oprette grundstrukturen ud fra de medfølgende skabeloner eller `new_notebook.py` (for eksempel `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) i stedet for at skrive rå notebook-JSON i hånden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->