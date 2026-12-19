# Anteckningsbokens struktur

Jupyter-anteckningsböcker är JSON-dokument med följande övergripande struktur:

- `nbformat` och `nbformat_minor`
- `metadata`
- `cells` (en lista med Markdown- och kodceller)

När du redigerar `.ipynb` filer programmatiskt:

- Bevara `nbformat` och `nbformat_minor` från mallen.
- Behåll `cells` som en ordnad lista; ändra inte ordningen om det inte är avsiktligt.
- För kodceller, ange `execution_count` till `null` när värdet är okänt.
- För kodceller, ange `outputs` till en tom lista när du skapar grundstrukturen.
- För Markdown-celler, behåll `cell_type="markdown"` och `metadata={}`.

Utgå helst från de medföljande mallarna eller `new_notebook.py` (till exempel, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) i stället för att skriva rå JSON för anteckningsböcker för hand.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->