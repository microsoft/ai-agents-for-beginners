# Struktur for notatbøker

Jupyter-notatbøker er JSON-dokumenter med denne overordnede strukturen:

- `nbformat` og `nbformat_minor`
- `metadata`
- `cells` (en liste med markdown- og kodeceller)

Når du redigerer `.ipynb` filer programmatisk:

- Bevar `nbformat` og `nbformat_minor` fra malen.
- Behold `cells` som en ordnet liste; ikke endre rekkefølgen med mindre det er tilsiktet.
- For kodeceller angir du `execution_count` til `null` når verdien er ukjent.
- For kodeceller angir du `outputs` til en tom liste når du lager et skjelett.
- For markdown-celler beholder du `cell_type="markdown"` og `metadata={}`.

Foretrekk å lage et skjelett fra de medfølgende malene eller `new_notebook.py` (for eksempel, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) i stedet for å skrive rå JSON for notatbøker for hånd.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->