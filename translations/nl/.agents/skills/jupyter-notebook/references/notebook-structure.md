# Notebookstructuur

Jupyter-notebooks zijn JSON-documenten met deze globale structuur:

- `nbformat` en `nbformat_minor`
- `metadata`
- `cells` (een lijst met markdown- en codecellen)

Bij het programmatisch bewerken van `.ipynb` bestanden:

- Behoud `nbformat` en `nbformat_minor` uit de sjabloon.
- Houd `cells` als een geordende lijst; wijzig de volgorde niet tenzij dat de bedoeling is.
- Stel voor codecellen `execution_count` in op `null` als de waarde onbekend is.
- Stel voor codecellen `outputs` in op een lege lijst bij het opzetten van de structuur.
- Behoud voor markdowncellen `cell_type="markdown"` en `metadata={}`.

Gebruik bij voorkeur de meegeleverde sjablonen of `new_notebook.py` (bijvoorbeeld, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) in plaats van ruwe notebook-JSON zelf met de hand te schrijven.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->