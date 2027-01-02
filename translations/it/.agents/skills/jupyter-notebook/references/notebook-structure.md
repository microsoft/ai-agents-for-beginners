# Struttura dei notebook

I notebook Jupyter sono documenti JSON con questa struttura generale:

- `nbformat` e `nbformat_minor`
- `metadata`
- `cells` (un elenco di celle Markdown e di codice)

Quando modifichi `.ipynb` file a livello programmatico:

- Mantieni `nbformat` e `nbformat_minor` dal modello.
- Mantieni `cells` come elenco ordinato; non riordinarlo, a meno che non sia intenzionale.
- Per le celle di codice, imposta `execution_count` su `null` quando è sconosciuto.
- Per le celle di codice, imposta `outputs` su un elenco vuoto durante la creazione della struttura.
- Per le celle Markdown, mantieni `cell_type="markdown"` e `metadata={}`.

Preferisci creare la struttura a partire dai modelli inclusi oppure `new_notebook.py` (ad esempio, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) anziché scrivere manualmente il JSON grezzo del notebook.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->