# Notebook-Struktur

Jupyter-Notebooks sind JSON-Dokumente mit folgender grundlegender Struktur:

- `nbformat` und `nbformat_minor`
- `metadata`
- `cells` (eine Liste mit Markdown- und Codezellen)

Beim programmgesteuerten Bearbeiten `.ipynb` von Dateien:

- Bewahre `nbformat` und `nbformat_minor` aus der Vorlage.
- Behalte `cells` als geordnete Liste bei; ändere die Reihenfolge nur, wenn dies beabsichtigt ist.
- Setze bei Codezellen `execution_count` auf `null` wenn der Wert unbekannt ist.
- Setze bei Codezellen `outputs` beim Erstellen des Grundgerüsts auf eine leere Liste.
- Behalte bei Markdownzellen `cell_type="markdown"` und `metadata={}`.

Verwende vorzugsweise die Grundgerüste aus den mitgelieferten Vorlagen oder `new_notebook.py` (zum Beispiel `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) anstatt rohes Notebook-JSON von Hand zu erstellen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->