# Structura notebookului

Notebookurile Jupyter sunt documente JSON cu următoarea structură de nivel înalt:

- `nbformat` și `nbformat_minor`
- `metadata`
- `cells` (o listă de celule Markdown și de cod)

Când editați `.ipynb` fișiere în mod programatic:

- Păstrați `nbformat` și `nbformat_minor` din șablon.
- Păstrați `cells` ca listă ordonată; nu schimbați ordinea decât dacă intenționați acest lucru.
- Pentru celulele de cod, setați `execution_count` la `null` atunci când este necunoscut.
- Pentru celulele de cod, setați `outputs` la o listă goală la crearea structurii inițiale.
- Pentru celulele Markdown, păstrați `cell_type="markdown"` și `metadata={}`.

Preferați să porniți de la șabloanele incluse sau `new_notebook.py` (de exemplu, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) în loc să creați manual JSON-ul brut al notebookului.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->